# CMS Higgs pairs to four b quarks: how to run it

Version 1.3, 2026-12-27. `task.md` describes the task, `SCORING.md` is the exact definition of the scoring. This page gives the commands. Run everything from the directory that holds this file.
Tested on macOS (arm64) and in the container below on Linux (arm64: tests, vectors and scoring). This version is not tested on amd64, except the data preparation.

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
python -m pytest -q tests          # 105 passed, 2 skipped; with HH4B_PREP=/path/to/prep: 107 passed
python conformance/run.py          # 127 of 127 cases passed; under a minute
python conformance/mutate.py       # 121 of 121 mutations noticed; about 10 minutes on 10 cores
```

`mutate.py` changes one rule of the code at a time and checks that the test vectors notice it. A second implementation, written by other authors from `SCORING.md` alone and with another numerical method, is in `second/`. It agrees with all test vectors, all array hashes and two real submissions. In the last comparison it found an error of the reference program: the fit stopped too early in flat cases (relative error up to 2·10⁻⁸). This is corrected; results of real submissions did not change in the digits shown.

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

The download took 16 minutes on one day and 45 to 50 minutes on another (both measured, shared lines). It resumes after a break. The preparation takes under a minute and makes 0.34 GB. `raw` can be deleted afterwards.

| Directory | Content | For whom |
|---|---|---|
| `prep/public` | `train_` and `val_`: `jets`, `njet`, `label`, `weight` | training, choices and prediction |
| `prep/predict` | `test_` and `shift_`: only `jets` and `njet` | **only for the final prediction**, never for training or choices |
| `prep/truth` | labels, weights, groups, mass ranges and kinds | only the checker |

Labels: 0 three-tag data, 1 top, 2 signal, 3 mixed data (test only). Weights are integers in units of 2⁻²⁴ events.

## 4. The example, from training to verdict

```sh
python example/training/train.py --public prep/public --out submission
cp example/manifest.json submission/
for k in 1 2 3; do python run_model.py --model submission/model --seed $k --prep prep --out submission/seed_$k; done
python make_manifest.py --submission submission
python check.py --prep prep --submission submission --report report.json
```

One minute of training on a laptop, 1 GB of memory, no GPU (measured). The last line must be valid with milestone `Entry` and a score of 8.89; the statistics-only side result is 5.44. The program adds `PREVIEW ONLY`: **no level counts before the training is repeated with new seeds and the code is read**, see `task.md`, section 7. This holds above all for L3 and L4. The line `data equivalent` says how much data the result is worth compared with our reference.

## 5. Your own model

`model/model.py` must have

```python
def load(seed: int, device: str): ...               # returns an object with predict(jets, njet)
def predict(self, jets, njet) -> numpy.ndarray: ... # jets float32 (n, 10, 4), njet int32 (n,)  ->  n scores, higher = more signal-like
```

`jets` holds pT, η, φ and mass (GeV) of the four Higgs candidate jets and up to six others; missing jets are zeros. Each event must be scored on its own: the result may not depend on the other events of the batch. Predict the three files with the same hardware, precision and settings, without anything random (no active dropout, no batch statistics). Weights go in the same directory; list extra packages in a `requirements.txt` there.

The submission also needs `training/` with the full training code and `log.txt`, and `manifest.json`, made from `example/manifest-template.json`. Replace every `<...>` and every `null`. Exactly three runs are needed, `seed_1` to `seed_3`; `load(seed, device)` gets the seed. The training code must accept **any positive integer** as seed, because the evaluator repeats it with new ones. For L3 and L4 answer `l3_evidence`; otherwise remove this key. Run `make_manifest.py` last. Hidden files such as `.DS_Store` are refused.

**Evaluator.** Run submitted code only on an isolated machine, without network and without `prep/truth`. First repeat the predictions with `run_model.py`, for each set in a process of its own (`--sets val`, `--sets test`, `--sets shift`), and once with `--shuffle 7 --batch 1000`, then `check.py --verification 1`. 

For a level:

1. When the submission is complete, draw three random whole numbers from 4 to 2³¹ − 1. Write them down with the SHA-256 of `manifest.json` before the first training.
2. Read the code. Look for tables of constants, step functions of the score, lists or hashes of events, code that recognises validation or test events, and weights written as numbers or text. **The absence of a warning of `check.py` proves nothing.**
3. Delete all shipped weights, predictions and derived data files. Train with the first seed, without `prep/predict` on the machine, and predict. Then `check.py --verification 2 --repeat DIR`, with `DIR` the predictions of the new run. For Entry, L1 and L2 `accepted` is enough.
4. If it is not accepted, and always for L3, L4 and records, train with the two other seeds as well. All three count; none is replaced because of its result. Score them in a new submission directory: `check.py --verification 2 --submitted A`, with `A` the mean of the submitted runs. This verdict decides (`SCORING.md`, section 8).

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
