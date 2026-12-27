# Package of the task `l1-fpga-trigger`, version 1.0.1

`task.md` explains the task; `SCORING.md` defines the scoring completely; `HARDWARE-RUN.md` describes the run with Vivado. Python 3.9 or newer.

```
python3 -m venv env && . env/bin/activate          # any environment with the two packages will do
pip install -r requirements.txt                    # numpy and pyarrow
python -I download.py raw                          # 4.42 GB, SHA-256 checked;  --parts valid test  (3.06 GB) is enough for scoring
python -I prepare.py raw data                      # canonical arrays, 4 GB, checked against reference/data_hashes.json
python -I example/train.py data --seed 1 --out my_model1.json         # numpy only
python -I example/validate.py data my_model1.json                     # choice part only, no test event
python -I example/predict.py data my_submission example/model_seed1.json example/model_seed2.json example/model_seed3.json
python -I check.py my_submission data --choice                        # the declared seed, from the choice part alone: seed 3
python -I check.py my_submission data --report report.json            # a claim; add  --rerun all  to recompute every score
```

A model that you train yourself has other weights and similar performance; the published weights belong to the reference.

**First try: sample mode.** The same steps on every 20th event; it gives no level. It needs the same two archives (3.06 GB), but only 0.2 GB for the arrays:

```
python -I download.py raw --parts valid test
python -I prepare.py raw sample --sample
python -I example/predict.py sample my_sample example/model_seed1.json example/model_seed2.json example/model_seed3.json
python -I check.py my_sample sample --sample --rerun all
```

Expected: `score` 0.99199, `physics part: no level`, `verification` 0, "no difference" for 630,217 recomputed events. The declared seed is 2 in the sample and 3 in the full data. The message also says that a stability limit is broken: the sample has only 20 allowed events, so its rates fluctuate.

**Own submission.** Start from the folder that `example/predict.py` writes, and from `statement_template.md`. `task.md`, section 12, lists all paths. Score files are `.npy` files with dtype `uint16`. `model/predict.py` of the submission is started by the checker:
read foreign code first and run the checker in a container without network, with all folders mounted read-only (`SCORING.md`, section 3.1).

**Memory and time**, measured in a Linux arm64 container on a busy laptop, archives already downloaded. Every step below finished with the container limited to 2 GB, without swap.
The peak includes mapped file pages, so with more memory it can look larger.

| Step | Peak | Time |
|---|---|---|
| `prepare.py raw sample --sample` | 1.3 GB | 9 minutes |
| `prepare.py raw data` | 1.3 GB (1.9 GB with `--all-signals`, `--hash-only`) | 5 minutes |
| `prepare.py raw data --parts train`, measured with `--hash-only`, so without writing the arrays | 1.5 GB | 2 minutes |
| `example/train.py`, one seed | 1.2 GB | 1.5 minutes (3 on another machine) |
| `example/validate.py`, two models | 2.0 GB | 1.5 minutes |
| `example/predict.py`, three seeds | 0.9 GB | 2 minutes |
| `check.py` | 1.1 GB | under 1 minute |
| `check.py --rerun all`, three seeds with `model.json` | 2.0 GB, measured before the 8 signal files of `valid` were added | 1 to 3 minutes |
| `split_check.py data` | 0.8 GB | under 1 minute (with `--raw raw`, on another machine without a memory limit: 2.5 GB, 11 minutes) |
| `hardware/vectors.py make` | 2.0 GB | 8 minutes |

The times depend mainly on the disk: another machine needed 30 minutes for `prepare.py raw data`, and 35 minutes for the download.

**The example shows the format. It is not a result and not a record.** A rule fixes the declared seed from the choice part (`SCORING.md`, section 7). For the example it gives **seed 3**, by a margin of only 0.000003 over seed 2, which is reference R4 itself. The rule was written down before its result was computed, and was not changed afterwards, but its author had seen the test numbers of all three seeds.

**Expected result of the example:** `claimed, not verified; physics part: L2`, `score` 0.99507, `claim` and `milestone` null because there is no hardware evidence. With `--rerun all`: `verification` 1.

**Exit codes of `check.py`:** 0 valid, 1 refused, 2 error of the installation (data or reference missing or damaged; no verdict).

**Disk:** archives 4.4 GB (3.1 GB without `train.tar`), arrays 4 GB, `--parts train` 4 GB more, one submission of three seeds 0.08 GB, test vectors for the hardware 6 GB.

| File | Purpose |
|---|---|
| `check.py`, `rerun.py`, `split_check.py`, `l1data.py` | checker, recomputation of the scores, overlap check of the parts, data reader |
| `new_events.py` | for the evaluator: the added rate on events that no score file contains (`SCORING.md`, section 6.1) |
| `CHANGES.md` | changes since the public draft 0.5 |
| `statement_template.md` | the signed statement to fill in |
| `make_reference.py`, `reference/` | reference counts, data hashes and their SHA-256 |
| `example/` | integer network 46-32-16-1: training, validation, prediction, weights of three seeds; `hardware_seed3/`: core, Vivado reports and simulation results of the official build; `new_events.json`: its test with new events |
| `hardware/` | fixed top module, Verilog test bench, Vivado script, test vectors, report parser, Verilog generator for the example network (`gen_core.py`), cleaner for the output of HLS tools (`clean_rtl.py`), scripts for the simulation of the RTL (`simulate.sh`) and of the routed netlist (`simulate_netlist.sh`). Simulated with Verilator and Icarus; built and simulated with the official Vivado 2025.1 |
| `HARDWARE-RUN.md` | the Vivado run, step by step: commands, pass criteria, failures, files to return |
| `conformance/` | `cases.json` and `run.py`, for implementations in any language (`SCORING.md`, section 9) |
| `tests/` | `run_tests.py` (synthetic data, no download), `mutate.py`, `brute.py` (oracle: second implementation by the same author, source of all expected answers of `conformance/`), `fixtures/real/` (excerpts of published Vivado reports) |

**Hardware evidence** is needed for one declared seed. The scores on the choice part fix it, not the participant; see `SCORING.md`, section 7, and `HARDWARE-RUN.md`. `python -I hardware/parse_reports.py --core CORE_DIR` checks the text rules for your source files.
**HLS tools** (hls4ml, da4ml and others) write lines for simulation only. `python -I hardware/clean_rtl.py HLS_VERILOG_DIR CORE_DIR` writes a clean copy or stops with file and line. Write a module `l1_core` around the top module first and put it in the same folder. Simulate, build and submit the clean copy.

**Tests without data:** `python -I conformance/run.py`, `python -I conformance/run.py --brute`, `python -I tests/run_tests.py`, `python -I tests/mutate.py`. The last three lines of output must report 0 differences, 0 failed and
0 not detected.

**Licences:** texts CC BY 4.0, code Apache-2.0. The data of the CMS Collaboration are CC0-1.0 and are not part of this package.
