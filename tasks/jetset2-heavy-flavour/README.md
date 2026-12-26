# JetSet2 heavy-flavour tagging: how to run it

Version 1.2, 2026-12-25. Physics Commons problem PC-90822 (issue #6308). `task.md` describes the task. `SCORING.md` is the exact definition of the scoring. This page gives the commands. Run everything from the directory that holds this file.

It is made for Linux and macOS. Sections 2 and 3 have been run on macOS (arm64) and on Linux (arm64, Debian in a container). On Linux with amd64 (NERSC Perlmutter),
version 1.2 has run the tests, `finish` and `check.py` on the full test set, and part of the scan by XRootD. The sample path and `tn25_autocast.py` (NVIDIA A100) ran there with version 1.1.

## 1. Install

The package needs Python 3.11 or newer. The `python3` that comes with macOS is older, and some Linux systems have an older one too. The tool
[uv](https://docs.astral.sh/uv/) fetches a suitable Python without administrator rights:

A slim Linux image may lack `curl`; install it first, for example with `apt-get update && apt-get install -y curl ca-certificates` as root on Debian or Ubuntu.

```sh
command -v uv || { curl -LsSf https://astral.sh/uv/install.sh | sh; export PATH="$HOME/.local/bin:$PATH"; }
uv venv --python 3.12 --seed venv
. venv/bin/activate
pip install -r requirements.txt
```

Without uv, use your own Python in place of the first two lines: `python3.12 -m venv venv`. If that command fails, the Python installation is damaged or lacks
the `venv` package; use uv.

## 2. The whole path on a laptop: sample mode

The sample is the first rows of 9 files: 60,000 training and 70,000 test jets, with the released layout. Its size says nothing about the task: **results on the sample are a pipeline
test, not a score.**

```sh
python download.py sample --out sample
python reference.py scan   --index sample/files.json --source sample --work work
python reference.py finish --work work
python example/train.py --data sample --out submission
python strip_inputs.py --index sample/files.json --source sample --out stripped
python run_model.py --model submission/model --seed 1 --inputs stripped --out submission/seed_1
python run_model.py --model submission/model --seed 2 --inputs stripped --out submission/seed_2
python run_model.py --model submission/model --seed 3 --inputs stripped --out submission/seed_3
python make_manifest.py --submission submission
python check.py --reference work --submission submission --report report.json
```

`download.py` compares the values with `sample_sha256.json` and ends with `sample complete, hashes match`. The last line of `check.py` must be:

```
{"valid": true, "level": "Self-reported", "verification": 0, "milestone": null, "score": null, "improves_record": false, "rule": null, "message": "pipeline test, no score"}
```

The example reaches E of about 0.3 on this sample; the exact value may differ between machines, because the training is not bit-reproducible.

Optional:

```sh
python split_check.py --index sample/files.json --source sample --state split_sample.json
python timing.py --model submission/model --inputs stripped --hardware "name of your CPU"
python run_model.py --model submission/model --seed 1 --inputs stripped --out shuffled/seed_1 --shuffle 7 --batch 3000
python check.py --reference work --submission submission --preview shuffled
```

Cost of the sample path: 0.2 GB for the sample (12 minutes in our Linux test at 0.3 MB/s, 2 to 3 minutes on a fast line) and about 0.2 GB for the Python packages, 3 to 6 minutes of computing on a laptop CPU (13 minutes on a very busy one), 0.6 GB of disk and 1 GB of memory. No GPU.

## 3. Tests

```sh
python -m pytest -q tests            # 2 to 7 minutes; the last line must report no failure
python conformance/run.py            # less than 1 minute; must end with: 348 of 348 cases passed
python conformance/mutate.py         # 8 to 30 minutes, longer in an emulator; must end with: 164 of 164 mutations noticed
```

`run.py` compares the reference implementation with `conformance/vectors.json`. `mutate.py` changes one rule of the code at a time and checks that the vectors notice it.

A second implementation, a C++ program written from `SCORING.md`, reproduced all 348 test vectors at its first run on the present definition of the scoring. Its author had seen earlier vectors. A later repair of rounding in `scoring.py` changed no expected value.

## 4. Full data

`FULL-RUNS.md` lists the runs on all files, with commands, measured cost, pass criteria and what is still to be done.

```sh
python download.py full --what test  --out data        # 1.59 TB
python download.py full --what train --out data        # 14.19 TB
python download.py full --what train --out data --match full_0.h5      # one training file, 72 GB
```

Repeat a command after an interruption; it resumes. Each file is checked against its Adler-32 value from the record. `python download.py verify --what test --out data` checks files that
you already have and records their SHA-256 values.

**HTTPS or XRootD.** The programs read CERN Open Data by HTTPS. If that is slow, install one more package and add `--source xrootd`, which reads the same files at `root://eospublic.cern.ch:1094`, the address in the record:

```sh
pip install -r requirements-xrootd.txt
python reference.py scan --work work_full --source xrootd
```

It works with all programs that read the data: `download.py`, `reference.py scan`, `split_check.py`, `strip_inputs.py`, `tn25_rerun.py` and `tn25_autocast.py`. The checks are the same for both ways: the length of every answer, the checksum of every compressed
chunk, the file size, the Adler-32 of whole files, and the SHA-256 of the per-jet codes. Port 1094 must be open for outgoing connections. Measured speeds in MB/s:

| Place | Simultaneous connections or clients | HTTPS | XRootD |
|---|---|---|---|
| one node of NERSC Perlmutter | 1 / 4 / 8 / 16 | 0.14 / 0.62 / 1.24 / 1.82 | 22 / 92 / 182 / 358 |
| laptop, one block of `scan` (225 MB), one trial each | up to 32 (HTTPS), 8 (XRootD) | 1.2 | 3.9 |

`--connections N` limits the simultaneous requests of one process (default 32). Use it if a firewall or the server objects to many connections.

**Reference values.** They are in `reference/reference.json`, with its SHA-256 in `reference/reference.json.sha256`. This command checks the hash and prints the values and the limits of all levels. It needs no data:

```sh
python reference.py show
```

To score predictions on the full test set, `check.py` also needs label, pT, η and event group of each jet. One scan of the public files collects them; the test files need not be downloaded:

```sh
python reference.py scan --work work_full              # reads from CERN Open Data; or --source data
```

`check.py --reference work_full` then uses the published values, after it has compared the SHA-256 of the jet codes in `work_full` with the published one. `python reference.py finish --work work_full` computes the reference values again. That is not needed for scoring; it ends
with `same reference values as published`, or with an error.

The directory given with `--source` must have the layout of the record: `train/<file>` and `test/<process>/<file>`. Files that you already have can be linked into this layout.

The scan reads 145 GB (measured) and keeps about 27 GB. The time is set by the network: 24 minutes in 8 processes by XRootD on a Perlmutter node (measured), about
4 hours at 10 MB/s, 2 to 6 days at the 0.3 to 0.9 MB/s that we also saw by HTTPS. It works in 551 blocks, resumes after an interruption, and can be split
between machines with `--part I/N` (`FULL-RUNS.md`). `finish` needs about 35 GB of free scratch space
(`--scratch`), a few GB of memory and 1.8 hours in one process (measured on all files). `check.py` needs about 40 minutes per
seed (measured: 1.8 hours for three, including the export of the scores). No GPU is used.

**A submission.** Train on `eventNumber % 10` from 0 to 7, choose on 8. Copy `example/manifest-template.json` to
`my_submission/manifest.json` and replace every `<...>` and every `null` by your answer. Then, for each seed, and with `make_manifest.py` last:

```sh
python strip_inputs.py --source data --out stripped_full
python run_model.py --model my_submission/model --seed 1 --inputs stripped_full --out my_submission/seed_1 --device cuda
python make_manifest.py --submission my_submission
python check.py --reference work_full --submission my_submission --report report.json
```

Add `--verification 1` when the evaluator made the predictions, and `--record R` to compare with the current record; R is the `score_exact` of its report, a fraction `a/b`. For a single very large training, put the small runs in
`my_submission/small_1`, `small_2`, `small_3`; they need only the `ttbar` files (`--match ttbar`).

Stress tests (metric M9), for one `ttbar` file and for P1, P2 and P3:

```sh
python strip_inputs.py --source data --match test_ttbar_0 --perturb P1 --out stripped_P1
python run_model.py --model my_submission/model --seed 1 --inputs stripped_P1 --out stress/P1
python check.py --reference work_full --submission my_submission --stress stress
```

The directory may hold only `manifest.json`, `model/`, `seed_<k>/` and `small_<k>/`; anything else is refused, and so are files that changed after `make_manifest.py`. Links are refused too: they are not followed, so copy large files into the directory. Look out for hidden files that
your system adds, such as `.DS_Store`. Two seeds with the same predictions
are refused unless the manifest explains them in `equal_runs_explained`. The exit code of `check.py` is 0 for a scored submission, 1 for a refused one and 2 for a wrong call or if there is no verdict (no reference, or a calibration fit that does not converge). For a refused one, `rule` in the last line is the
number of the rule in `SCORING.md`: 2.7 is rule 7 of section 2. A warning `check row order and column order` means that a probability separates its class much worse than GN2 does in the same rows. It changes no verdict, but
look for shifted, shuffled or exchanged predictions before you go on.

`run_model.py` and `strip_inputs.py` keep finished files when a command is repeated, and lose at most the file in progress after an interruption. They stop if a finished file was made with another model, seed,
input or setting. So predictions of a test run on the sample are never taken for real ones.

**What needs a GPU.** Nothing in this package, except the diagnosis `tn25_autocast.py` with many jets. A competitive model does: see section 10 of `task.md` for the scale.

## 5. Model interface

The evaluator calls `run_model.py`. The directory given to `--model` holds `model.py` with

```python
def load(seed: int, device: str): ...            # returns an object with predict(batch)
def predict(self, batch) -> numpy.ndarray: ...   # float32, shape (n, 4): probabilities of b, c, light, tau
```

`batch` is a dict of numpy structured arrays with n rows: `jets` (n,), `tracks` (n, 40), `electrons` (n, 10), `flows` (n, 50). They hold exactly the fields of `whitelist.json`, as stored
(momenta in MeV). `valid` marks real tracks, electrons and flow objects. The model gets no file name, row number or label, and must treat each row on its own. `example/model/model.py` is a working example. Weights and other files go in the same
directory. List extra Python packages in a `requirements.txt` there.

Only run models you trust: `model.py` is executed, and weights stored with `pickle` can run code. The evaluator uses an isolated machine without network and without the labels.

## 6. Files

| File | Purpose |
|---|---|
| `SCORING.md`, `conformance/` | definition of the scoring, and test vectors for any implementation |
| `scoring.py`, `evaluate.py`, `check.py` | reference implementation |
| `conformance/oracle.py` | independent calibration fit with 40 digits; gives the expected values of the calibration vectors |
| `reference/reference.json` | published reference values on the full test set |
| `reference.py` | shows them, or computes them again from the public scores |
| `FULL-RUNS.md` | the runs on the full data: results, commands and what is still to be done |
| `tn25_autocast.py`, `requirements-autocast.txt` | rerun of the public TN25-86M checkpoint in 16-bit precision, as a diagnosis |
| `tn25_rerun.py`, `requirements-rerun.txt` | the same with the ONNX file in `float32` |
| `guard_scatter.py` | scatter of the guards between trainings, from a report of `check.py` (`FULL-RUNS.md`, run 7) |
| `split_check.py` | residues of the event numbers in every file |
| `download.py`, `remote.py`, `requirements-xrootd.txt`, `files.json`, `sample_sha256.json`, `make_index.py` | data access; list of files with sizes, rows and checksums |
| `strip_inputs.py`, `whitelist.json`, `run_model.py`, `timing.py` | evaluation of a model |
| `make_manifest.py` | writes the SHA-256 of all submitted files into the manifest |
| `example/` | complete example; `manifest-template.json` is the template for a submission |
| `CHANGES.md` | changes since version 1.0 |
