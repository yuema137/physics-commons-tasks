# MicroBooNE electron-neutrino selection: how to run it

Version 1.1, frozen 2026-12-28. `task.md` describes the task, `SCORING.md` defines the scoring, this page gives the commands. Run everything from the directory that holds this file, on Linux or macOS.

**Reference result:** [three-run test report](reference/report.json), self-reported L2 (M = 0.252240, F = 0.179138). The report contains aggregate results and a manifest, not weights or event predictions. The [training record](sources.md) describes the separate validation procedure used to set the levels.

**The open files hold less than MicroBooNE itself used:** no wire signals, no Wire-Cell reconstruction or cosmic-ray tag, no real beam-off recordings, no detector variations. L2 matches our own reference on these files; L3 reaches the published Wire-Cell level from this smaller input. The full list, with what is easier here, is in `task.md`, section 1.

## 1. Install

Python 3.11 or newer; the pinned packages were tested with 3.12.

```sh
python3.12 -m venv venv && . venv/bin/activate && pip install -r requirements.txt
```

On macOS LightGBM may also need `brew install libomp`. Or use Docker: `docker build -t microboone-nue . && docker run --rm --network none microboone-nue`. This runs all tests.

## 2. Tests

```sh
python -m pytest -q tests          # about 2 minutes; includes the whole path on small artificial files
python conformance/run.py          # must end with: 503 of 503 cases passed
python conformance/mutate.py       # must end with: 107 of 107 mutations noticed
sh conformance/second/run.sh       # second implementation; must end with: 503 of 503 cases passed
```

## 3. Small test with real data

One electron-neutrino file (0.87 GB). Results on a part of the data are a **pipeline test and give no score**.

```sh
python prepare.py download --source data --files nue_NoWire_17
python prepare.py truth  --source data --work work --files nue_NoWire_17
python prepare.py inputs --source data --work work --files nue_NoWire_17
python prepare.py merge  --work work --out inputs
```

With `--source zenodo` in place of a folder, the files are read directly from Zenodo by byte ranges. Only the needed columns are transferred. Zenodo is slow (about 1 MB/s for one transfer, M; preparing one inclusive file this way took 40 to 50 minutes, M) and allows 133 requests per minute.

## 4. Full data

The short way reads only the needed columns from Zenodo and stores no public file. Run it file by file; a finished file is not made again after an interruption.

```sh
python prepare.py truth  --source zenodo --work WORK      # last line must be: truth table matches the published one
python prepare.py inputs --source zenodo --work WORK --out INPUTS      # one file after the other; may run in 2 or 3 processes with different --files
python prepare.py merge  --work WORK --out INPUTS --delete-parts
python prepare.py labels --work WORK --out INPUTS
```

| Step | Volume | Memory | Time |
|---|---|---|---|
| `truth` | reads about 0.4 GB (M); writes 24 MB | below 1 GB | about 40 minutes (M) |
| `inputs` | reads about half of 228 GB (E); writes about 130 GB of parts (E, from 6.6 GB for one inclusive file, M) | about 0.8 GB (M) | 40 to 50 minutes for one inclusive file (M), so about 15 to 20 hours for all files in one process (E) |
| `merge` | about 125 GB (E). With `--delete-parts` the parts go away while the result grows | about 1 GB (M, three files; it does not grow with the number of files) | about 1.5 hours in one process (E, from 180 events per second, M) |

**Plan 160 GB of disk.** An interrupted merge goes on after the last finished shard. `--delete-parts` deletes nothing until all 38 files are prepared; before that it stops with a list of the missing files. When everything is merged, the parts are gone, and `inputs` with the same `--out` has nothing left to do. If you want the public files themselves, for example for truth beyond the labels: `python prepare.py download --source DATA --files NAME`, then `--source DATA`. All files need 228 GB more.

`WORK/truth.csv` is for the evaluator. **A solver must not use it**, because it holds the test labels. `INPUTS/labels.csv` holds the labels of training and validation events only.

## 5. Input format and model interface

`INPUTS/<train|val|test>/<0 to f>.h5` holds the events whose key begins with this digit, sorted by key.

- `key`: unsigned 64-bit integer; written with 16 hexadecimal digits it is the key of the prediction files.
- For each of the groups `hit`, `slice`, `pfp`, `flash`, `pmt`: `<group>_offset` with one more entry than there are events, and the columns `<group>/<field>`. Event i owns the rows `offset[i]` to `offset[i+1] - 1`.

The evaluator calls `run_model.py`. `--model` holds `model.py` with

```python
def load(seed: int, device: str): ...        # returns an object with predict(batch)
def predict(self, batch): ...                # returns (score, energy in MeV), one value for each event of the batch
```

`batch` is a dict with the offsets (starting at 0) and the groups as dicts of numpy arrays. The model runs in its own process and gets the batches through a pipe. It is not given a key, file name, path or label. This is no protection against a program that searches the disk, so the evaluator runs it on a machine without the truth table. It must judge each event alone. `example/model/model.py` is a working example.

The model directory also holds the training code. `sh MODEL/train.sh INPUTS OUT SEED`, started in the package directory, repeats one training from `INPUTS/train`, `INPUTS/val` and `INPUTS/labels.csv`. `SEED` is any integer from 0 to 2147483647, and `load` gets the same number. It is required for three runs, and the evaluator uses it for L3 and L4.

These commands work as printed, in a clean copy of the package, after you have filled in the manifest:

```sh
CACHE=cache sh example/model/train.sh INPUTS submission/model 1             # for L3 and L4 also seeds 2 and 3, with run_2 and run_3
python run_model.py --model submission/model --seed 1 --inputs INPUTS --split val  --out submission/run_1 --workers 8
python run_model.py --model submission/model --seed 1 --inputs INPUTS --split test --out submission/run_1 --workers 8
for s in S1 S2 S3; do python run_model.py --model submission/model --seed 1 --inputs INPUTS --split test --shift $s --out submission/run_1 --workers 8; done     # needed for L4 only; leave out all three or none
cp example/manifest-template.json submission/manifest.json      # replace every <...> and null
python make_manifest.py --submission submission
python check.py --truth WORK/truth.csv --submission submission --report report.json
```

`CACHE` is optional. It keeps the computed features for the next training with the same `INPUTS`; it must lie outside `submission`. Remove `__pycache__` from `submission/model` before `make_manifest.py`, if your own program has made one. Exit code of `check.py`: 0 scored, 1 refused (`rule` is the number in `SCORING.md`), 2 no verdict (for example a damaged truth table). `conditions_met` is what the numbers reach; `milestone` is at most L2 until the check runs with `--verification 2` on new trainings by the evaluator.

**For the evaluator: retraining for L3 and L4** (`task.md`, section 12). Record the SHA-256 of the submitted `manifest.json`. Then draw and record three new seeds, before the first training:

```sh
shasum -a 256 submission/manifest.json
python -c "import secrets; print(*[secrets.randbelow(2**31) for _ in range(3)])"
```

Copy only the source code from `submission/model` to `RETRAINED/model`, with no weights and no other data. Give the training an input directory that holds only `train`, `val` and `labels.csv`, then run the commands above for each new seed, with the submitted `manifest.json` in place of the template. The first seed gives `run_1`, the second `run_2`, the third `run_3`. Check the result with `--verification 2`.

Only run models you trust: `model.py` is executed. The evaluator uses an isolated machine without network and without the truth table.

## 6. Files

| File | Purpose |
|---|---|
| `task.md`, `SCORING.md`, `sources.md`, `CHANGES.md`, `NOTICE.md` | description, exact scoring, origin of every number, changes, licence of the data |
| `prepare.py`, `remote.py`, `files.json`, `split.json` | data preparation; list of files with size and MD5; runs of each split |
| `scoring.py`, `check.py` | reference implementation |
| `run_model.py`, `make_manifest.py`, `example/` | running a model; example with boosted trees |
| `reference_model/model/` | two-stage reference used to set L2 on validation events; training history in `sources.md` |
| `conformance/` | test vectors, mutation test, second implementation |
| `reference/` | constants, published counts and hash of the truth table, derivation from the Wire-Cell figures |
| `tests/`, `Dockerfile` | tests |
