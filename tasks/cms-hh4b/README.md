# CMS Higgs pairs to four b quarks: how to run it

Version 1.2.2, 2026-12-27. `task.md` describes the task, `SCORING.md` is the exact definition of the scoring. This page gives the commands. Run everything from the directory that holds this file.
Tested on macOS (arm64) and in the container below on Linux (arm64 for everything, amd64 only in an emulator and without the training). Not yet tested on a real amd64 machine.

## 1. Install

Python 3.12 and four packages. LightGBM needs the OpenMP library: `libgomp1` on Debian and Ubuntu, `brew install libomp` on macOS.

```sh
python3.12 -m venv venv && . venv/bin/activate && pip install -r requirements.txt
```

Or with Docker, without network access for everything except the download:

```sh
docker build -t cms-hh4b .
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/package:ro" -v "/abs/path/work:/work" cms-hh4b python download.py --out /work/raw
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$PWD:/package:ro" -v "/abs/path/work:/work" cms-hh4b python prepare.py --raw /work/raw --out /work/prep
```

## 2. Tests (no data needed)

```sh
python -m pytest -q tests          # 78 passed, 2 skipped; with HH4B_PREP=/path/to/prep: 80 passed
python conformance/run.py          # 93 of 93 cases passed
python conformance/mutate.py       # 81 of 81 mutations noticed
```

`mutate.py` changes one rule of the code at a time and checks that the test vectors notice it. A second implementation, written by another author from `SCORING.md` alone, is in `second/`. It agreed with
all expected values and all array hashes at its first run, also after the changes of version 1.1. For version 1.2 it was extended by level 4, and for version 1.2.2 by the cuts of section 4, from the text alone; it agrees again. Its author listed unclear places in the text; they are corrected.

```sh
node second/second.mjs conformance/vectors.json answers.json && python conformance/run.py answers.json     # needs Node.js
python second/prep2.py raw arrays2.json                                                                    # must end with: same arrays as arrays.json
python second/real.py prep submission /tmp                                                                 # a real submission of 3 runs, both programs
```

## 3. Data

```sh
python download.py --out raw                    # 117 files, 3.41 GB; ends with: download complete, checksums match
python prepare.py --raw raw --out prep          # ends with: prepared arrays match arrays.json
```

The download took 16 minutes on one day and 45 to 50 minutes on another (both measured, shared lines). It resumes after a break. The preparation takes 5 seconds and makes 0.23 GB. `raw` can be deleted afterwards.

| Directory | Content | For whom |
|---|---|---|
| `prep/public` | `train_`, `val_`: `jets`, `njet`, `label`, `weight`; `test_`: only `jets` and `njet` | training and prediction |
| `prep/truth` | labels, weights and groups of validation and test events | only the checker |

Labels: 0 three-tag data, 1 top, 2 signal, 3 mixed data (test only). Weights are integers in units of 2⁻²⁴ events.

## 4. The example, from training to verdict

```sh
python example/training/train.py --public prep/public --out submission
cp example/manifest.json submission/
for k in 1 2 3; do python run_model.py --model submission/model --seed $k --public prep/public --out submission/seed_$k; done
python make_manifest.py --submission submission
python check.py --prep prep --submission submission --report report.json
```

One minute of training on a laptop, 1 GB of memory, no GPU (measured). The last line must be valid with milestone `Entry` and a score of 5.44. The line `data equivalent` says how much data the result is worth compared with our reference, with statistical errors only.

## 5. Your own model

`model/model.py` must have

```python
def load(seed: int, device: str): ...               # returns an object with predict(jets, njet)
def predict(self, jets, njet) -> numpy.ndarray: ... # jets float32 (n, 10, 4), njet int32 (n,)  ->  n scores, higher = more signal-like
```

`jets` holds pT, η, φ and mass (GeV) of the four Higgs candidate jets and up to six others; missing jets are zeros. Each event must be scored on its own: the result may not depend on the other events of the batch. Weights go in the same directory; list extra packages in a `requirements.txt` there.

The submission also needs `training/` with the full training code and `log.txt`, and `manifest.json`, made from `example/manifest-template.json`. Replace every `<...>` and every `null`. Exactly three runs are needed, `seed_1` to `seed_3`; `load(seed, device)` gets the seed. The training code must accept **any positive integer** as seed, because the evaluator repeats it with new ones. Run `make_manifest.py` last. Hidden files such as `.DS_Store` are refused.

**Evaluator.** Run submitted code only on an isolated machine, without network and without `prep/truth`. First repeat the predictions with `run_model.py`, also once with `--shuffle 7 --batch 1000`, then `check.py --verification 1`. For a level, first delete all shipped weights, predictions and derived data files; then repeat the training with a new seed that is not 1, 2 or 3 (`--verification 2 --repeat DIR`, with `DIR` the predictions of the new run); for L3, L4 and records train three runs with new seeds and score them in a new submission directory (`SCORING.md`, section 8). `task.md`, section 7, gives the allowed differences.

Exit code of `check.py`: 0 scored, 1 refused (`rule` is the number in section 3 of `SCORING.md`), 2 no verdict.

## 6. Files

| File | Purpose |
|---|---|
| `task.md`, `SCORING.md`, `sources.md` | task, exact scoring, origin of every number |
| `files.json`, `download.py`, `prepare.py`, `arrays.json` | public files with checksums; preparation; split counts and hashes of the arrays |
| `scoring.py`, `check.py`, `levels.json` | reference implementation and limits |
| `run_model.py`, `make_manifest.py` | predictions of a submitted model; file list with SHA-256 |
| `conformance/`, `second/`, `tests/` | test vectors, second implementation, tests |
| `example/` | complete example submission and manifest template |
| `reference/results.json`, `reference/attention-log.txt` | our reference results; training log of the 27 networks |
