# belle2-flavour-tagging: how to run it

The task is in `task.md`; the exact scoring rules are in `SCORING.md`. Everything here runs on macOS (Apple silicon) and on Linux with glibc 2.28 or newer
(x86-64 or arm64), with Python 3.11.
Run all commands from this folder.

| Step | Download | Disk | Memory | Time | GPU |
|---|---|---|---|---|---|
| Sample path (section 1) | 0.25 GB | 1 GB with the environment | 3 GB | 8 minutes for us, mostly download | no |
| Checker on the full test file | 0.98 GB | 1 GB | 2 GB | 10 s for 6 files | no |
| Full data (section 2) | 11.6 GB | 13 GB | 3 GB | depends on the connection | no |
| One reference network (section 3) | full data | 2 GB more | 17 GB | 9 to 10 hours for us on one NVIDIA A100, with early stopping; at most about 25 hours for 200 epochs | yes |

The times and the memory of the reference network were measured on NERSC Perlmutter; other times without a source on a laptop (Apple silicon, 10 cores).

## 1. From an empty machine to a verdict, on a small sample

```bash
python3.11 -m venv .venv            # if this fails: delete .venv, then uv venv --seed -p 3.11 .venv
source .venv/bin/activate
pip install -r requirements.txt

python tests/test_check.py          # tests of the checker, about a minute
python download.py --sample         # the last row group of each file, checked by a hash of the values
python split_check.py data/sample --sample
python example/logistic.py --data data/sample --out submission/example --signed-by "$(whoami)"
python check.py submission/example --truth data/sample/TFlaT_test_samples.parquet --report report.json
```

Expected end of the output of the last command:

```
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": null, "improves_record": false, "message": "pipeline test, no score: the truth file is not the official test file"}
```

It may be followed by a warning in `message`. The exit code is 0; a refused submission gives 3 and an undecided one 4; 5 is only used for reruns (`SCORING.md`). Put your real name in place of `$(whoami)` for a real submission.
The lines before it list every metric. On the sample, `score` in this list is about 0.054 (the last digits depend on the machine, because the
fit does; the checker does not). This is a pipeline test and not a result.

## 2. Full data

```bash
python download.py                  # 11.6 GB; run it again to continue after an interruption
python split_check.py data/full 2>&1 | tee split_check.log
python example/logistic.py --data data/full --out submission/logistic --signed-by "$(whoami)" 2>&1 | tee logistic.log
python check.py submission/logistic --truth data/full/TFlaT_test_samples.parquet --report logistic_report.json 2>&1 | tee logistic_check.log
```

To score existing predictions, `python download.py --only test` is enough. Section 5 lists what these steps must give.

## 3. Reference method (public TFlaT code)

Use a second environment. Training needs a GPU. We ran this step on an NVIDIA A100 in a container (podman-hpc), not with `venv` as below.

```bash
python3.11 -m venv .venv-tflat
source .venv-tflat/bin/activate
pip install -r reference/requirements.txt
pip install "tensorflow[and-cuda]==2.21.0"      # only on Linux with an NVIDIA GPU
python reference/gpu.py             # must list a GPU; stops with exit code 1 if there is none

# installation test on 4096 events, about 5 minutes on an idle machine
python tests/test_run_tflat.py                           # a few seconds, needs no GPU
CUDA_VISIBLE_DEVICES=-1 python tests/test_resume.py      # on the CPU on purpose: it compares results bit by bit
python reference/run_tflat.py --data data/sample --work runs/smoke --out runs/smoke_out --prefix predictions --smoke

# the real reference: seeds 1, 2, 3, about 10 hours each on an NVIDIA A100. We have done this; the result is in reference/standard
python reference/run_tflat.py --data data/full --work runs/reference --out submission/reference --prefix predictions --seeds 1 2 3
```

- **Interruption:** run the same command again. Finished networks are kept, and the current one continues after its last complete epoch. A run of several
  seeds can also be split, with one `--work` and `--out` folder and different `--seeds` per GPU; then run the full command once at the end.
- **Output:** `predictions_seed<k>.parquet`, `predictions_training.json` (loss curves, best step, ε on the validation file; the script never reads the test labels), and `manifest.json`. Add
  `statement.txt`, and complete the cost figures in the manifest.
- **As the matched reference of your submission:** use `--prefix reference` and `--out submission/mine`. This writes `reference_seed<k>.parquet` and fills in the
  `reference` entry of the manifest there. If your result uses M networks per seed and B training events per seed, add `--networks M --budget B`. It then also writes the M single networks of every seed, `single_seed<k>_net<m>.parquet`; all of them must be in the submission. The script
  applies the rule for longer training of `task.md` section 9. Only networks that have processed fewer than B/M events are trained again. Finished networks in the same `--work` folder are reused.
- **GPU libraries:** TensorFlow 2.21.0 does not find all CUDA libraries that pip installs. The two programs in `reference/` add their folders to `LD_LIBRARY_PATH` by themselves. For your own programs, set it before Python starts.
- The script stops if TensorFlow finds no GPU, also with `--smoke`; to use the CPU on purpose, for example on a Mac, add `--allow-cpu`. It warns if the data are not the full official files, and refuses a `--work` folder that holds a run with other settings.

Then check it:

```bash
source .venv/bin/activate
python check.py submission/reference --truth data/full/TFlaT_test_samples.parquet --report report.json
```

## 4. Your own submission

A folder with

- `predictions_seed1.parquet`, `predictions_seed2.parquet`, `predictions_seed3.parquet`, … : columns `row` (int64) and `qr` (float64);
- `reference_seed1.parquet`, … : the matched reference;
- only if the reference has M > 1 networks per seed: `single_seed<k>_net<m>.parquet`, exactly M files for every reference seed. `reference_seed<k>.parquet` must be the average of their `qr`, within 10⁻⁶ in every event. They must be separately trained networks; the checker excludes networks that are too similar;
- `manifest.json` and `statement.txt`: start from the two files the example writes, and fill in the `reference` entry.

No other `*.parquet` file may be in the folder. `SCORING.md` sections 2 and 3 define these files. Then:

```bash
python check.py submission/mine --write-hashes      # after the last change of a prediction file
python check.py submission/mine --truth data/full/TFlaT_test_samples.parquet --standard reference/standard --report report.json
```

`reference/standard` is the standard reference (ε = 0.4304; `task.md` section 10). It is our own training of the public TFlaT code and stands at L2 ("matches the best reproducible method"). L2 needs a mean ε of at least 0.97 times this value, 0.4175 at present; `check.py` takes the unrounded mean from these files. Always give this folder to `--standard`, not your own reference: with other files, or without `--standard`, no level above L1 is given on the official test file. Do not use its predictions for the test file in any training. Its networks can be downloaded from the address in its README. A level from this command is a claim; `task.md` section 12 says how they are verified. Keep the weights, seeds and settings of all networks, of the submission and of the reference, for this.

To compare a rerun of the saved networks with the submission, copy the folder, put the rerun predictions into the copy, write its hashes, and add `--rerun <copy>` to the second command. Exit code 0 means that the rerun agrees, 5 that it does not (`SCORING.md` section 11).

## 5. Steps on the full data

We ran all three steps on 2026-12-25 and 26. The table says what each step must give.

| | 1. Full split check | 2. Example on the full data | 3. Reference, seeds 1–3 |
|---|---|---|---|
| Command | section 2, `split_check.py` | section 2, `logistic.py`, then `check.py` | section 3, "the real reference", then `check.py` |
| Time | 2.5 minutes for us, with the hashes of the files | 6 minutes for us | 9 to 10 hours per seed for us on an NVIDIA A100, at most about 25 hours. Seeds can run on different GPUs |
| Memory | 2 GB | 4 GB | 17 GB of RAM; 8 GB of GPU memory (authors' figure) |
| Disk, besides the data | none | 0.1 GB | about 1 GB |
| Passed if | the last line is `all checks passed` | the validation loss is printed for 5 passes, and `check.py` ends with `"valid": true`, a number for `score`, and exit code 0. The value itself has no target; we got 0.05794 | `check.py` ends with `"valid": true`; in `predictions_training.json` every run has `"stopped_early": true`, or 200 epochs. ε should be close to 0.430: we got 0.43075, 0.42996 and 0.43061 |
| If it fails | keep the log. A line `FAIL ... events in common` or `repeated events` is a finding about the data, not an error of yours: send it and go on. For a wrong count, run `download.py` again, which checks the checksums | run section 1 first; if that works, send `logistic.log` | run the same command again; it continues. If it stops at the same place twice, send the last 100 lines. If the loss is not finite, do not change settings; send `curves.csv` |
| Files to return | `split_check.log` | `logistic.log`, `logistic_check.log`, `logistic_report.json` | the whole `submission/reference` folder, `report.json`, each `net<k>/ckpt/checkpoint.model.keras` and `summary.json` from `runs/reference`, and `pip freeze` and `nvidia-smi` output |

To use one GPU per seed, start the command of section 3 once per GPU with `CUDA_VISIBLE_DEVICES=0 ... --seeds 1`, `CUDA_VISIBLE_DEVICES=1 ... --seeds 2`, and so on, and the same `--work` and `--out`. When all have
finished, run it once more with `--seeds 1 2 3`; this trains nothing and writes the complete manifest. Do not start the same seed twice at the same time.

With `--standard reference/standard`, `check.py` tests your own networks of step 3 for L2. Copies of our three files prove nothing.

`example/baselines.py` holds the two simple methods behind the value of L1, boosted trees and a dense network. It needs `lightgbm==4.6.0` or `torch==2.9.1` in addition and about 35 GB of memory for the full data; its first lines give the commands. On the full data we got ε = 0.3407 and 0.3369.

## 6. Another implementation of the scoring

Write it from `SCORING.md`, then compare its output with `conformance/` (SCORING.md section 10). `python conformance/run.py` does this for `check.py`, and
`python tests/mutation.py` confirms that changing any one rule of `check.py` makes a case fail (about 10 minutes).
The committed conformance files are authoritative; do not regenerate them to check an implementation. `conformance/generate.py` and `conformance/oracle.py`
only show how they were made (they also need `pip install mpmath==1.3.0`).

## Licences

Data: CC BY 4.0, cite doi:10.5281/zenodo.19632131. TFlaT code: MIT, fetched from its repository and not copied here.
