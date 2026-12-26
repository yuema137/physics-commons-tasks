# Runs on the full data

Runs 2, 3, 4 and 6 have been done on all the data and run 5a on 1,000,000 jets, on NERSC Perlmutter with the programs of version 1.1. Their results are in the package. **Still to be done: run 7, which is needed before the first L3 result is accepted, and run 1**, which only records
SHA-256 values. The commands of the finished runs are kept so that anyone can repeat them. Use `bash` or `zsh`. Install as in `README.md`, section 1, and first run its section 2 on your machine. Stop there if it does not end as described.

Times marked "measured" are from Perlmutter: one node with two AMD EPYC 7763, data read by XRootD, and one NVIDIA A100 for run 5a. All other times, and all memory and disk sizes, are **estimates**, scaled from small runs. No command needs a GPU, except the preferred form of run 5.
Every command can be repeated after an interruption and continues, except `finish`, which starts again.

| Run | Status | Needs | Reads | Time | Memory | Disk |
|---|---|---|---|---|---|---|
| 1. Hash check | open | downloaded files | 1.59 TB test, 14.19 TB train | 1 core; 2 to 4 h test, 20 to 40 h train at 100 to 200 MB/s | 0.2 GB | the files |
| 2. Scan and spectrum histograms | done | nothing | 145 GB (measured) | 24 min in 8 processes (measured); 4 h at 10 MB/s | 4 GB | 27 GB |
| 3. Reference values | done | run 2 | output of run 2 | 1.8 h, 1 process (measured) | 8 GB | 35 GB scratch |
| 4. Self-test on all jets | done | run 2 | output of run 2 | 1.8 h, 1 process (measured) | 8 GB | 53 GB, 35 GB scratch |
| 5a. Rerun of TN25-86M in 16-bit precision (preferred) | done | GPU | about 2 GB for 1 million jets | inference 4 min with `bfloat16`, 19 min with `float32` (measured), plus reading | 8 GB; GPU: 10 GB | 0.8 GB |
| 5b. The same in `float32` | not needed after 5a | nothing | about 2 GB for 1 million jets | about 30 core hours (0.1 core seconds per jet, measured on 300 jets) | plan 2 GB per worker, so 64 GB for 32 (measured peak 0.6 GB for one) | 0.5 GB |
| 6. Event split of the training files | done | nothing | about 1.25 TB (127 bytes per jet on the first 2 million rows) | 2.2 h in 8 processes (measured); 35 h at 10 MB/s | 4 GB | small |
| 7. Scatter of the guards | **open** | run 2, training files | training data of your choice; test files 1.59 TB | three trainings: see run 7; scoring about 40 min per seed | 8 GB for scoring | 53 GB for predictions, 35 GB scratch |

**Slow links.** By HTTPS we also saw only 0.3 to 0.9 MB/s for one machine. At that rate run 2 takes 2 to 6 days and run 6 takes 16 to 48 days. Measure your rate with the first blocks (`scan` prints
the time and size of each block). If it is slow, read by XRootD: `pip install -r requirements-xrootd.txt`, and add `--source xrootd` to runs 1 (`full`), 2, 5, 6 and 7 (`strip_inputs.py`). From one Perlmutter node HTTPS gave 0.14 to 1.82 MB/s and XRootD 22 to 358 MB/s (`README.md`, section 4).
`--connections N` limits the simultaneous requests of one process.

**If you already have the files.** Below, `data` is the directory with the files. It must have the layout of the record:

```
data/train/jetset2-release_v1.pp_output_train-full_0.h5        ... 198 files
data/test/ttbar/pp_output_test_ttbar_0.h5                      ... 111 files in test/<process>/
```

`files.json` lists all names. If your files lie elsewhere, make this layout with symbolic links. Add `--source data` to runs 2, 5 and 6. Without it the programs read the needed columns from CERN Open Data. If a file is missing, a program stops with
its name and `does not exist`; add the file and repeat the command. Finished blocks are kept.

**Several machines, or several processes on one.** Runs 2 and 6 take `--part I/N`: process I of N does its share, and no block is read twice. Containers may share one directory. Use the same N everywhere. Each run says below how to join the shares.

## Run 1: hash check

```sh
python download.py full   --what test --out data                         # skip this if you have the files
python download.py verify --what test --out data --report hashes_test.json
```

The same with `--what train` and `hashes_train.json` for the training files. `data` must have the layout of the record (`test/ttbar/...`, `train/...`).

- **Pass:** the last line is `111 ok, 0 failed, 0 missing of 111` (training: `198 ok, ...`), exit code 0.
- **If it fails:** delete the files marked `FAIL` and run `full` again. If a fresh copy fails again, do not go on with that file; return the report.
- **Return:** `hashes_test.json`, `hashes_train.json`. They hold SHA-256 values, which the record does not give.
- **Tested here:** on small files from a local server, with an interrupted download, a changed byte and a missing file (`tests/`). Not on a real file: the smallest has 3.8 GB.

## Run 2: scan and spectrum histograms

**Done:** 551 blocks, 1,096,231,479 rows, all event numbers end in 9, `codes_sha256` 07a5e6a4ad44e73fc04df48ac4037381aaf927317a78e158156aac8ea53c31c3. Whoever wants to score predictions repeats `scan`; `histograms` is not needed for that.

```sh
python reference.py scan       --work work_full
python reference.py histograms --work work_full
```

- **Pass:** `scan` ends without an error, and a second call prints `0 of 551 blocks to do`. `histograms` prints `1096231479 rows`, and the b, c, light and tau jets of region M are all present (no zero
  among the six flavours). `codes_sha256` must be the value above.
- **If it fails:** after a network error, repeat the command. The messages `an event number does not end in 9` and `rows, expected` mean that the data differ from the task text: stop and return the message.
- **On N machines:** run `python reference.py scan --work work_full --part 1/N` on the first, `--part 2/N` on the second, and so on. With a shared disk, use the same `--work` directory. Without one, copy all `work_full/blocks/*.npz` into one
  `work_full/blocks`; the names do not collide. Then run `scan` once **without** `--part` on the joined directory. It must print `0 of 551 blocks to do`; if not, it reads what is missing. Only then run `histograms`.
- **Return:** `work_full/histograms.json` and the last printed line with `codes_sha256`. Keep `work_full`.

## Run 3: reference values

**Done:** the result is `reference/reference.json`. All criteria below were fulfilled. Repeat this run only to check it.

```sh
set -o pipefail                    # otherwise tee hides a failure
mkdir -p scratch
python reference.py finish --work work_full --scratch scratch | tee finish.log
```

- **Pass:** the command ends with exit code 0 (`echo $?` right after it), and the last line is `same reference values as published`. All integers must be equal; the fitted NLL may differ by 1e-9. The ECE is not compared.
  Before the values were published, these criteria were used, with numbers from partial samples. They still hold.
  1. E of TN25 in region M is printed as 77.000% to 77.010%, for `nat` and `com` (the summary has three decimals).
  2. E of GN3 and GN2 in region M (`nat`) is within 1 point of 73.8% and 64.3%.
  3. For TN25, `M:b70:c` is within 5% of 131.4, `M:b70:light` within 15% of 7,920, `M:b77:c` within 5% of 36.1 and `M:b77:light` within 10% of 1,954. These come from 3.85 million jets. The full values are 129.1, 7,577, 35.8 and 1,891.
  4. The number of guards is above zero.
- **If it fails:** a full disk is the most likely cause; choose another `--scratch` and repeat. If it ends with `DIFFERENT from the published reference values`, do not adjust anything; return the files.
- **Return:** `work_full/reference.json`, `finish.log`. The NLL, ECE and constants under `calibration` may differ in the last digits, even on the
  same machine, so the files need not be equal byte for byte. The command prints what it is doing and the seconds since its start.

## Run 4: self-test on all jets

**Done:** valid, L2, score 0.7700000007 (124885574/162189057), L3 not reached. TN25-86M misses 26 of the 70 guards of L3, all where GN3EPCLV01 is the reference.

The released TN25-86M scores are put into the submission format and checked like any submission. This tests the checker; it is not an entry.

```sh
mkdir -p self
cp example/manifest-selftest.json self/manifest.json
for s in 1 2 3; do python reference.py export --work work_full --tagger TN25 --out self/seed_$s; done
python make_manifest.py --submission self
python check.py --reference work_full --submission self --scratch scratch --report self_report.json
```

- **Pass:** the last line has `"valid": true`, `"milestone": "L2"` and a `score` from 0.770 to 0.7701, says that L3 is not reached, and says that some runs hold equal
  predictions, explained in the manifest (the three runs are the same scores on purpose).
- **If it fails:** return `self_report.json` and the last line.
- **Return:** `self_report.json`, the last line.

## Run 5: rerun of TN25-86M

**Done (5a):** on the first 1,000,000 jets of `ttbar_0`, on one A100 with batches of 1000.

| Precision | Standard deviation of the difference in D_b | E_nat (released scores: 77.0007%) |
|---|---|---|
| `bfloat16` autocast | 0.0225 | 77.0094% |
| `float32` | 0.1384 | 77.0424% |

**16-bit arithmetic explains most of the difference, not all of it.** The cause of the rest is not known.

This is a diagnosis and changes no reference value: the released scores define the reference. On a CPU, 300 jets gave 0.036 with `bfloat16` and 0.14 with `float32`.

**5a, preferred: 16-bit autocast on a GPU.** Needs an NVIDIA GPU with native `bfloat16`, such as an A100. If your CUDA version needs another build of PyTorch, follow the instructions on pytorch.org; note the version.

PyTorch gets **its own environment**, because it changes the version of `mpmath`, which the scoring uses. The download is large: 3.3 GB on Linux with the default CUDA build.

```sh
uv venv --python 3.12 --seed venv_tn25
. venv_tn25/bin/activate
pip install -r requirements.txt
pip install -r requirements-autocast.txt
python tn25_autocast.py get    --files tn25
python tn25_autocast.py run    --files tn25 --out rerun_bf16 --rows 0:1000000 --device cuda
python tn25_autocast.py report --out rerun_bf16
python tn25_autocast.py run    --files tn25 --out rerun_f32 --rows 0:1000000 --device cuda --precision float32
python tn25_autocast.py report --out rerun_f32
```

For a test on a CPU, install the small build (0.2 GB on Linux) instead of the last `pip` line: `pip install --index-url https://download.pytorch.org/whl/cpu torch==2.16.0`, and use `--device cpu --rows 0:300 --batch 25`.
Go back to the first environment (`. venv/bin/activate`) for all other runs.

- **Pass:** `get` prints `files complete, SHA-256 matches`, all 100 blocks of each run are finished, and `report` prints a result. The standard deviation of the difference in D_b decides what we conclude:

  | `rerun_bf16` | Conclusion |
  |---|---|
  | at most 0.01 | the released scores are explained completely |
  | above 0.01, at most 0.05 | 16-bit arithmetic explains most of the difference, as on the CPU |
  | above 0.05 | the CPU result does not hold on the GPU; return the files, and we look for the cause |

  The limit 0.05 is the CPU value 0.036 with room for other jets; 0.01 is our choice. `rerun_f32` should give about 0.14 (0.12 to 0.16). `E_rerun` and `E_released` in `region_M_natural` give the effect on E. No limit was set for it.
- **If it fails:** with a memory error on the GPU, use `--batch 250` and another `--out`. If `rerun_f32` is outside its range, there is probably an input or version error: return the report before you do more.
- **Return:** both `report.json` files, the versions of PyTorch and CUDA, the GPU and the batch size.

**5b, without a GPU: the ONNX file in `float32`.** It shows the effect of `float32` on E, but cannot explain the released scores.

```sh
pip install -r requirements-rerun.txt
python tn25_rerun.py get --model TN25-86M.onnx
python tn25_rerun.py run --model TN25-86M.onnx --out rerun --rows 0:1000000 --workers 32
python tn25_rerun.py report --out rerun
```

Set `--workers` to the number of cores, but not above the memory in GB divided by 2. Several machines can share the work with disjoint `--rows` ranges, each starting at a multiple of 1000; copy the `.npz` files into one directory before `report`.

- **Pass:** `get` prints `SHA-256 matches`, all 1000 blocks are finished, and `report` prints a result. The first 300 jets alone (`--rows 0:300`, another `--out`) must give a standard deviation of 0.140 ± 0.005.
- **If it fails:** a wrong SHA-256 means a broken download; delete the file and repeat. If the 300 jets give another value, return that report before you start the long run.
- **Return:** `rerun/report.json`, the 300-jet report, the version of onnxruntime and the hardware.
- **Tested here:** `get`, `run` on 300 jets and `report`. The long run was not done; 5a has answered the question with the checkpoint.

## Run 6: event split of the training files

```sh
python split_check.py --state split_full.json --only train
```

**Done:** `split check: passed` on all 9,859,015,723 rows. No event number ends in 9. Files 0 to 175 hold last digits 0 to 7, files 176 to 197 only 8.

The test files are checked during run 2, which refuses any event number that does not end in 9.

- **Pass:** the last line is `split check: passed`, not `passed on the rows read so far`.
- **If it fails:** a line with `FAIL` names the file and its last digits of the event number. A 9 in a training file means that training and test events overlap: stop and return the state file. The message
  `validation rows are not where task.md says` affects only the advice on validation files.
- **On N machines:** add `--part 1/N`, `--part 2/N` and so on, each with its own `--state split_1.json`, `split_2.json`, and so on. Each share alone ends with `passed on the rows read so far`. Join them with one command,
  which reads no data and must end with `split check: passed`. If a share is missing or not finished, it says `blocks are missing in the merged files` and ends with exit code 1:
  `python split_check.py --state split_full.json --only train --merge split_1.json split_2.json`
- **Return:** `split_full.json` and the printed output.

## Run 7: scatter of the guards between trainings

The guards at L3 allow a loss of 5%. If the tagged background of a guard varies by more than about 3 to 4% from one training to the next, an honest model as good as the reference can fail them (`task.md`, section 9). Nobody has measured this
scatter for these guards. Train **one network three times**, with the same code, data and settings and only another random seed (initial weights and order of the jets). It need not beat TN25-86M, but it should be a serious tagger: the scatter of a
weak model says little. A model of the size of GN3 (about 12 million parameters, 350 million jets) is a sensible lower end. `example/` is not suitable. Choose the settings on validation data only, and do not repeat a seed because its result looks bad.

```sh
python strip_inputs.py --source data --out stripped_full
for s in 1 2 3; do python run_model.py --model reference_training/model --seed $s --inputs stripped_full --out reference_training/seed_$s --device cuda; done
python make_manifest.py --submission reference_training
python check.py --reference work_full --submission reference_training --scratch scratch --report reference_training_report.json
python guard_scatter.py reference_training_report.json --out guard_scatter.json
```

`reference_training` is a normal submission directory (`README.md`, sections 4 and 5), with a manifest of your own.

- **Cost (estimate):** at the rate of `task.md`, section 10, a model of 12 million parameters needs about 12 A100 GPU-hours for one pass over 350 million jets, and as much for the predictions of one seed on the test set. With 10 passes that is about 130 GPU-hours per seed.
  Your rate may be several times lower for a small model or slow file reading. The predictions take about 18 GB per seed.
- **Pass:** the last line of `check.py` has `"valid": true`, with any milestone, and `guard_scatter.py` lists all guards on rejections. There is no good or bad value: the run is a measurement.
- **What we do with it:** `honest_model_passes` for L3 is the probability that a model as good as the reference passes all guards with the measured scatter. If both numbers are at least 0.95, the limits stay. If not, we review the L3 limits, once, before
  any L3 result is accepted. (0.95 is our choice, fixed before the measurement.) A scatter from three trainings is itself uncertain by about half for a single guard, so the review looks at `scatter_rms` over all guards first.
- **If it fails:** a refused submission names the broken rule. If two seeds give equal predictions, the seed had no effect on the training: correct that and train again.
- **Return:** `reference_training_report.json`, `guard_scatter.json`, `reference_training/manifest.json`, the training code and settings, the three logs, GPU-hours and hardware. Keep the weights and the predictions.
- **Tested here:** `guard_scatter.py` on simulated reports only, the other commands on the sample. No training of this size was done.
