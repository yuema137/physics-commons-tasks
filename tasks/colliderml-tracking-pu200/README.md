# Track finding at pileup 200 on ColliderML: package

| File | Content |
|---|---|
| `task.md` | the task, its rules and levels |
| `SCORING.md`, `conformance/` | exact definition of the scoring, and test values for any other implementation |
| `download.py`, `make_inputs.py` | get the data; build the input files |
| `check.py`, `split_check.py` | score a submission; check the training manifest |
| `verify_ckf.py` | compare the scoring with published counts, using the released tracks |
| `example/` | a weak but complete CPU track finder, submission templates, timing script |
| `reference/` | published methods, track fit, merge; `reference/joined/`: both published methods as one program from hits to tracks |

You need Python 3.12 or newer on Linux or macOS. No login, no GPU for anything on this page except the published methods (section 6) and
a result on the Speed track. Run all commands from this directory.

## 1. Install (1 minute, 0.4 GB)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python tests/run_tests.py
```

`python3 --version` must show 3.12 or newer. The tests need no data and take about a minute. The last line must be `298 of 298 tests passed`.

## 2. Sample run: five events, from download to verdict (about 3 minutes)

About 0.1 GB of download, 0.12 GB of disk, 1.5 GB of memory.

```bash
python download.py sample
python make_inputs.py --data sample-data --split sample --out inputs-sample
python example/run_finder.py --inputs inputs-sample --out submission-sample
python check.py submission-sample --inputs inputs-sample --data sample-data --out metrics-sample.json
```

Expected:

- `sample OK: events [90000, 90001, 90002, 90003, 90004], value hashes equal data_manifest.json`
- `inputs_sha256 045c5e787dfec74c6338b559fc0df4d08d61aaf0fc801352eb40a3e351fb4fad`
- a table of metrics. The example finder is weak: `eff_T_50` 34.6505, `eff_T_90` 4.8901, `fake_rate` 0.4981
- two notes that files still hold the example text of the templates
- `{"valid": true, ... "score": null, ... "message": "pipeline test, no score; ..."}`

Sections 1 and 2 were run in new environments (Python 3.12) on macOS arm64, Linux arm64 and emulated Linux x86-64 on 2026-12-23: same predictions and same metrics.
The final programs were run again on both Linux platforms with these results, using the sample already downloaded, and the tests on all three. Version 1.1.3 also gave the same results, and passed all tests, on a native Linux x86-64 machine (Python 3.12, 2026-12-27). On a busy machine the timing step can take several minutes.

**This is a pipeline test and gives no score.** To see good tracks go through the same path, score the released Kalman-filter tracks
(`eff_T_50` 95.8, `eff_T_90` 83.4):

```bash
mkdir submission-ckf && cp example/templates/*.json submission-ckf/
python reference/ckf_predictions.py --data sample-data --inputs inputs-sample --out submission-ckf/run0.parquet
python check.py submission-ckf --inputs inputs-sample --data sample-data --out metrics-ckf.json
```

The timing path, also as a pipeline test. The timing script does not change an accuracy submission, so work on a copy and set the track there:

```bash
cp -R submission-sample submission-speed
sed -i.bak 's/"accuracy"/"speed"/' submission-speed/submission.json
python example/time_it.py --inputs inputs-sample --submission submission-speed --card "my laptop"
python check.py submission-speed --inputs inputs-sample --data sample-data --out metrics-speed.json
```

## 3. Your own method

Write a module with `init(artifact_dir)` and `predict(events) -> tracks`, as in `example/finder.py`, or write the Parquet file of `task.md` section 4 with any
other program. Replace the texts in the four JSON files; a scored submission that still holds an example text anywhere is refused.
Set `trained` to true if any number of your method was chosen by a program using data, including a grid search or a fit; then at least three runs and a training manifest are needed. A grid search or a threshold choice on
validation events is allowed; list these events with `use` = `choose`. Only `fit` (optimising the parameters of a model) on validation events is refused. All fields are listed in `SCORING.md` section 2. **Read the anti-reward-hacking rules at the top of `task.md` first.**

To train, use any `ttbar_pu200` event that is not in `split.json`:

```bash
python download.py full --shards 0-9        # 1,000 events, 15 GB; checksums, and resume after an interruption
```

## 4. Full scoring

| Step | Command | Needs |
|---|---|---|
| Data | `python download.py full --trim` | 1.51 TB of transfer, about 240 GB of disk (1.51 TB without `--trim`) |
| Validation inputs | `python make_inputs.py --data data --split validation --out inputs-val` | 8 GB of disk |
| Test inputs | `python make_inputs.py --data data --split test --out inputs-test` | 40 GB of disk |
| Score | `python check.py my-submission --inputs inputs-test --data data --jobs 3` | about 15 minutes per run and process, 1 to 2 GB of memory per process |

These numbers are estimates from small samples; **the full scoring has not been run**. The largest test is 1,000 of the 9,998 events, with the released checkpoints (section 6). For Speed, first run on the named card:

```bash
python example/time_it.py --module my_module --artifacts weights --inputs inputs-test --warmup inputs-val \
    --submission my-submission --batch 8 --card "NVIDIA H100 NVL"
```

**The speed depends on the card.** Submissions are timed on one NVIDIA H100 NVL, so that they can be compared; we do not convert rates between cards. A worked reference
example: joined programs of the published methods reached 4.37 (GNN) and 1.78 (GraphMF-kNN) events per second on one A100 with 80 GB, at batch size 1, on 1,000 test
events and on a shared node (`task.md` section 10). These numbers carry no level.

The submission must have `"track": "speed"` before you time it. The verdict is the last line, one JSON object. The level is `achieved=` in its `message`, and `achieved_level`
in the file of `--out` (default `metrics.json`). `level` and `milestone` in the verdict line are always null; they belong to the format of the physics-commons platform. Exit code 1 means refused, with the reason in `message`; exit code 2 means
that the checker could not run, for example because of a wrong path or because the file of `--out` cannot be written.

## 5. Check the checker

```bash
python conformance/run.py                                # 925 of 925 conformance checks passed (646 cases; a case can hold several checks)
python split_check.py                                    # split lists, with a planted error
python verify_ckf.py --remote --shards 625 --out ckf     # 20 test events, about 0.6 GB of transfer
python verify_ckf.py --remote --shards 0-999 --out ckf   # all 9,998 events, about 0.57 TB; resumes
```

The last command must end with `RESULT: all published counts reproduced`. Our own full count took about four hours with seven processes; it used version 1.1 of this program and a separate program for the ties. This version does both in one pass, and agrees with them on 10 files. To use several processes, give them
different `--shards` and the same `--out`, then run the last command to add up the results. A result file written by version 1.1 is not used; its file is counted again, with a message.

The program counts with two rules for one rare case, a track with exactly half of its hits from each of two particles. ACTS, which made the published counts, takes the particle that it meets
first in the hit list. With this rule all 15 counts are equal. Our scoring takes the smaller particle id, so that the order of the rows has no effect; then 10 of the 15 counts are equal, and
the other five differ by at most 190 (`task.md` section 8). Both are printed next to each other. `check.py` uses our rule only.

## 6. Published methods and the track fit

This part needs `git`.

```bash
git clone --depth 1 -b v1.2.1-paper https://github.com/OpenDataDetector/Track-And-Field-Public work/taf
pip install -r reference/requirements-fit.txt            # ACTS 48.5.0: only Linux x86-64 (glibc 2.34) and macOS 26 arm64
python reference/fit_tracks.py --taf work/taf --data sample-data --inputs inputs-sample \
    --predictions submission-ckf/run0.parquet --out fits.parquet
```

This takes about two minutes and prints `7461 tracks, 7461 fitted, 4815 passed`; the efficiency after the fit is 94.02%.

`reference/run_references.sh` gets the public code and checkpoints of arXiv:2612.25133, runs GraphMF-kNN and the GNN on a GPU, converts their output,
fits and merges the tracks, and scores all three. **It builds its graphs from the original files, so the methods see the hit order, which this task
forbids as input.** Use it to compare with the published numbers. For results with allowed inputs only, use `reference/joined/`: it reads the shuffled inputs of this task.
GraphMF-kNN loses 0.3 to 0.5 points of ε(T, 0.9) that way, and the GNN 0.06 (`task.md` section 10). The script declares the released checkpoints as public weights, so level 1 is the most it can reach. It reads the files of `download.py`.
It needs Linux x86-64, an NVIDIA GPU, CVMFS and a container program; see its first lines. Start with eight validation events:

```bash
python download.py full --shards 900 --trim              # about 1.5 GB
python make_inputs.py --data data --split validation --max-events 8 --out inputs-val8
bash reference/run_references.sh prepare                 # needs the internet, no GPU
INPUTS=inputs-val8 DATA=data bash reference/run_references.sh run      # needs the GPU, no internet
```

The full test set runs in the same way with `INPUTS=inputs-test`. From our run on 1,000 events we estimate 0.5 TB of disk (trimmed data 0.22, graphs, scores and fits 0.22, inputs 0.04, software 0.03),
about 10 GPU-hours on an A100 and about 4.5 hours on a node with 128 CPU cores, mostly for the track fit. Set `FIT_JOBS` to run several fits at once. After a crash, run the same command again; finished steps are skipped.
**Tested on 1,000 test events with one A100**, before the last edits of the script: it reproduces the published values of both methods (`task.md` section 10). This version adds the separate stages `gpu` and `cpu`, the call
outside Slurm that the public tool needs, and parallel fits. The version in this package has not been run again from start to end, and the full test set has not been run.
`paper_split.py` (needs PyTorch) rebuilds the paper's training list.

## 7. Overlap search: how the forbidden training events were found

You do not need to run this. `overlap_forbidden.json` in this package is the result of the complete search (`task.md` section 5): 444 `ttbar_pu200` events may not be used for training, and all `ttbar_pu0` events may. To repeat it, first the control, then the search:

```bash
python overlap_search.py --control --out overlap-control   # must end with CONTROL PASSED
python overlap_search.py --out overlap --jobs 8            # all 2,000 files; the same command resumes
cmp overlap/overlap_forbidden.json overlap_forbidden.json   # must be equal
```

| | Control | Full search |
|---|---|---|
| Transfer | 0.22 GB | 94 GB (four columns of the `particles` files: 73 MB per `ttbar_pu200` file, 22 MB per `ttbar_pu0` file) |
| Disk in `--out` | 0.3 GB | 19 GB |
| Memory | 1.3 GB per process | 3.5 GB, or 1.7 GB + 1.3 GB per process if that is more: 12 GB with 8 processes |
| Time | about 1 minute | about 40 core-hours for the comparison, plus the transfer: about 6 hours with 8 processes (estimate) |

We ran the full search with 48 processes on a node with 128 CPU cores; the comparison took 50 minutes. No GPU is needed. With 48 processes Hugging Face refused some downloads (HTTP 429, too many requests); 6 processes worked. Files that failed are read again by the next call.

- The control compares two files of `pileup_only_pu0`, which is known to share collisions with `ttbar_pu200`, with two files of `ttbar_pu200`. It expects 4,926 of 7,738 collisions in 32 events for files 500 and 900, and 3,707 of 7,725 in 24 events for files 42 and 414.
  These numbers come from `tests/overlap_brute_force.py`, a literal program that shares no code with the search (same author). `task.md` section 5 has the rule, the files and the events.
- Every finished file is kept. After an interruption or a network error, run the same command again. Exit code 0 means complete, 1 means run again, 3 means that only a part was asked for (`--pu200 0-9 --pu0 0-9`) and that no list was written.
- Files that are already on disk are used with `--data DATA`; the program looks for `DATA/data/ttbar_pu200_particles/train-00000-of-01000.parquet` and so on. It does not compute their checksums; `download.py` does. Files trimmed by `download.py --trim` are not used, because they lack the other events.
- `overlap_report.txt` has the counts, `overlap_report.json` also every matching pair. Check that the report says `COMPLETE`, 12000 of 12000 validation and test events, 100000 events of `ttbar_pu200` and 1000000 of `ttbar_pu0`.

## Data and citation

ColliderML Release 1, CC BY 4.0, DOI 10.57967/hf/7269. Cite it with arXiv:2512.15230 and arXiv:2612.25133.
