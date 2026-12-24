# Sources for `task.md`

Version 1.1, 2026-12-24. All sources were read on 2026-12-23 or 2026-12-24.

**"Pre-publication test"** marks our own calculations on part of the released files, mostly on the public score columns, in part with the public model files.

Abbreviations: REPO = https://gitlab.cern.ch/atlas/open-data/jetset2-open-data (current commit `b49a3f5d`,
2026-09-28). NOTE = https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PUBNOTES/ATL-SOFT-PUB-2026-002/ . The NOTE PDF
(https://cds.cern.ch/record/2953659) was **not read**: CDS showed a bot check. NOTE statements come from its public
abstract, captions and figures.

## Data

| Item | Source and place |
|---|---|
| 309 files; 15,781,638,659,434 bytes; 10,955,247,202 jets; CC0-1.0; DOI; Adler-32 checksums | https://opendata.cern.ch/api/records/atlas-160006, `metadata.distribution`, `license`, `doi`, `_file_indices` |
| 14,190,227,850,197 bytes of training files | same, `_file_indices`, `training_files.json` |
| Record updated 2026-10-09 | same, top-level `updated` |
| 9,859,015,723 train and 1,096,231,479 test jets | same, `abstract`; REPO `README.md`, "Dataset contents" |
| Jets per process, DSIDs, generators | REPO `docs/samples.md`, "Process overview" and "Sample table"; `samples.yaml` |
| Split 0–8 train, 9 test; `== 8` suggested for validation | REPO `README.md`, "Train and test splits"; `docs/dataset-layout.md` |
| Original split 0–7 / 8 / 9, validation merged into train | REPO `preprocessing/simple-split.yaml`; `docs/preprocessing.md` at commit `a12ee7ae`, "Split" and "Validation fold" (file later removed) |
| Field lists and truth warnings; no such warning on truth-jet matching fields | REPO `docs/variables.md` |
| pT > 5 GeV hadron; ghost and cone labels agree for over 99% of jets | REPO `docs/variables.md`, `HadronGhostTruthLabelID`; `README.md`, "Reference tagger scores" |
| Repository licence is a placeholder | REPO `LICENSE` |
| Citation, acknowledgement, no endorsement | https://opendata.atlas.cern/docs/documentation/ethical_legal/citation_policy |
| HTTPS read without login | our partial reads of `test/ttbar/pp_output_test_ttbar_0.h5` and `test/VHcc/pp_output_test_VHcc_0.h5` |

## TN25-86M, GN3 and GN2

| Item | Source and place |
|---|---|
| 86,200,887 parameters; 8 layers, width 1024, 8 heads | REPO `models/README.md` at commit `9ceb02ec`, "Provenance and validation" (removed from the current version) |
| File sizes 343,992,051 (ONNX) and 343,713,130 (checkpoint) bytes | Git LFS pointer files of `models/TN25-86M.onnx` and `.ckpt`, `size` line |
| Both model files reproduce the released scores (statement by ATLAS) | REPO `models/README.md`, last paragraph; at commit `9ceb02ec`, "to the f16 storage precision" for the checkpoint |
| Input list: 2 jet, 24 track, 5 flow, 28 electron variables; one jet per ONNX call | REPO `models/README.md`, "Running the ONNX"; `training/TN25-86M.yaml`, `variables` |
| f_c = 0.2, f_tau = 0.1 for GN3 and TN25-86M | REPO `README.md`, "Reference tagger scores" |
| f_b = 0.3, f_tau = 0.01 for c-tagging with GN2 | arXiv:2505.19689, definition of D_c |
| Training in mixed 16-bit precision (`precision: bf16-mixed`) | REPO `training/TN25-86M.yaml`, `trainer` |
| Network code used for the rerun in `tn25_autocast.py` | package `salt-ml` 0.13.0, MIT licence, https://pypi.org/project/salt-ml/ |
| Region 20–250 GeV, \|η\| < 2.5 | REPO `plotting/plot_roc.py`; NOTE Fig. 8 |
| About 7.7B unique jets, several passes, stopped on validation loss; GN3 about 12M parameters, 350M unique jets | arXiv:2610.06784, Sec. 9 (p. 20) and Sec. 8.3 (p. 19) |
| 12M-parameter comparison model | NOTE Fig. 8 caption |
| Gains over the 12M model at 77%: about 1.4 (c) and 1.45 (light) | NOTE Fig. 8a ratio panels, **read by eye** |

## Physics case, scaling and compute

| Item | Source and place |
|---|---|
| Up to 30% better projected HL-LHC sensitivity (Higgs pairs, charm Yukawa), GN2 against DL1d | arXiv:2505.19689, introduction, citing arXiv:2504.00672 (not opened) |
| Taggers not at the performance limit; call for data, model scaling and inference infrastructure | NOTE abstract |
| Gains may change after calibration | https://ep-news-wp.web.cern.ch/atlas-scales-ai-jet-physics-and-reveals-flavour-tagging-scaling-laws/ , closing paragraphs |
| Neural-network inference is "negligible" next to tracking in the Run 3 trigger | arXiv:2306.09738, abstract |
| Trained models below TN25-86M; projection near it at 10²⁰ FLOPs | arXiv:2610.06784 Fig. 33 (p. 29), **read by eye** |
| 42.6 tokens per jet; training FLOPs = 6 × parameters × tokens | arXiv:2610.06784, Sec. 2 "Dataset", Eq. (1) |
| 8.4 × 10²¹ FLOPs in 92k A100 GPU-hours | arXiv:2610.06784, Table 5 (p. 20) |

## Pre-publication tests

| Check | Result |
|---|---|
| First 50,000 rows of `pp_output_test_ttbar_0.h5` | all have `eventNumber % 10 == 9`; 42 fields in `jets`; labels b 17,986, c 4,950, s 4,013, u/d 11,069, g 10,531, tau 1,451; neighbouring rows share a label at the chance rate (24.2% against 24.0%) |
| First 2,000,000 TN25-86M scores of the same file | all values exactly representable in `bfloat16`; sum of the four between 0.9968 and 1.0033 |
| Rejections of TN25-86M and GN3 (section 10) | first 2,000,000 rows each of `ttbar_0` and `ttbar_23`; 3,851,761 jets in region M. Tagged jets at 70% for TN25-86M: 2,980 c, 244 light, 70 tau |
| Where GN3 is better | same sample: R_c at 90% 1.048 ± 0.003, R_tau at 90% 1.45 ± 0.01, R_tau at ε_c = 30% 1.60 ± 0.02. Partial `Zprime` and `qcd` samples, R_c / R_light at 70%: `Zprime` 1500–2500 GeV 1.07 / 1.30; `qcd` 1000–1500 GeV 1.58 / 1.26; `qcd` 1500–2500 GeV 1.58 / 1.66 (errors 0.01 to 0.12) |
| Spectrum only | log of the pT–η histogram per flavour. Alone, at 70%: R_c 1.6, R_light 2.1. Added to TN25-86M, R_light at 77% times 1.133 ± 0.021; with equal spectra times 0.91 ± 0.02 |
| Location of the validation rows | sampled rows of training files 0, 1, 60, 120, 160, 174, 175 (residues 0–7) and 176, 180, 190, 196, 197 (residue 8) |
| JetSet v1 overlap | of 435,659 test jets of sample 601589 matched to a truth jet, 26,565 share event number and truth-jet pT with a jet in a 1.2M-jet subset of JetSet v1. With shifted event numbers: none |
| ONNX file in `float32` on 300 `ttbar` jets | D_b differs from the released scores with standard deviation 0.14. Input names, order and shapes were compared with the ATLAS instructions, and no error was found |
| Checkpoint of TN25-86M on a CPU, first 300 jets of `ttbar_0`, two programs written separately | `bfloat16` autocast: standard deviation 0.036 in both. `float32`: 0.140 on 300 jets in one, 0.14 on 100 jets in the other. `tn25_autocast.py` on Linux, 300 jets: 0.0358 and 0.1395. In `float32` the checkpoint and the ONNX file agree within 1.4 × 10⁻⁵ per probability. Not tested: GPU, larger batches, effect on E |
| Averaging networks | 6 seeds of a small track-only network, about 58,000 training jets, far weaker than GN2: R_light 1.29 and 1.31 times the mean single seed at two working points. The size does not carry over to TN25-86M |
| Loss difference visible with 10M jets per side | about 0.2%, estimated from the spread of loss(TN25-86M) − loss(GN3): 7.8M jets needed |

### Efficiency at fixed rejection (sections 7.2 and 9)

Released scores only, read on 2026-12-23. `ttbar`: first 1,500,000 rows of `pp_output_test_ttbar_0.h5`, 1,444,329 jets in region M
(531,603 b, 146,593 c, 723,613 light, 42,520 tau). `Zprime`: first 500,000 rows of `pp_output_test_Zprime_5.h5`, `DSID` 800030:
66,053 jets at 250–1000 GeV and 84,242 at 1000–2500 GeV. Errors leave out one of 50 event groups at a time.

| Sample | R_c*, R_light* | E GN3 | E GN2 |
|---|---|---|---|
| region M, natural | 36.1, 1,945 | 73.78 ± 0.21% (c alone 76.0%) | 64.31 ± 0.90% (c alone 71.1%) |
| region M, common spectrum | 18.4, 898 | 73.78 ± 0.25% | 67.26 ± 0.25% |
| `Zprime` 250–1000 GeV | 10.7, 241 | 76.62 ± 0.54% | 64.1 ± 1.3% |
| `Zprime` 1000–2500 GeV | 3.2, 14 | 78.46 ± 0.29% | 66.7 ± 0.4% |

- TN25-86M plus the log of the pT–η spectrum per flavour: 77.14 ± 0.06% natural, 76.59 ± 0.16% common.
- Rescaling p_c by 0.7, 0.8, 0.9, 1.1, 1.25 and 1.5: E of TN25-86M between 76.4 and 76.9%. For GN3, factors of 0.4 to 1 give 75.3 to
  73.8%.
- TN25-86M at 78.86% (82.22%) efficiency has R_c 25.5 (14.3) and R_light 1,283 (580). The ratios to the targets give the factors
  1.4 and 1.5 (2.5 and 3.4) quoted in section 9.
- The reweighting cap of 20 affected fewer than one jet in a million.

## Speed requirement: searched, none usable

- arXiv:2306.09738: neural-network inference is negligible next to tracking in the ATLAS Run 3 trigger.
- L. Bezio, CHIPP Winter School, 2025-01-21 (indico.cern.ch/event/1463355): mean trigger time per event of 929 ms with fastGN2 and
  1,164 ms with fastDIPS. This is the whole trigger chain, not tagger inference.
- arXiv:2603.21326 quotes a high-level-trigger requirement of under 1 ms per jet; the passage we read gives no source for it.

## Derived by us

- Inference FLOPs of TN25-86M: 2 × 86.2M × 42.6 ≈ 7.3 × 10⁹ per jet; times 1.096 × 10⁹ test jets ≈ 8 × 10¹⁸, or about 90 A100
  GPU-hours at the training rate below.
- Simulation of the guards (section 9): 108 guards, z = 3.31, three trainings, 20,000 trials per value, normal statistical error of 0.3% or 1%, normal or log-normal scatter between trainings. In the table for a scatter of 3% to 10%, the scatter
  is independent between guards or half of its variance is common to all. The errors and the scatter are assumptions, not measurements. A second simulation, written separately, with 60 guards gives the same picture.
- Cost of run 7 in `FULL-RUNS.md`: 6 × 12M parameters × 42.6 tokens × 350M jets ≈ 1.1 × 10¹⁸ FLOPs per pass, about 12 A100 GPU-hours at the rate below. Inference: 2 × 12M × 42.6 × 1.096 × 10⁹ ≈ 1.1 × 10¹⁸.
- About 110 guards: 20 in region M, 88 in pT bins and processes before merging, 1 for calibration. One-sided normal quantile for
  5%/110: 3.3. With 10,000 tagged jets on each side the counting error of a ratio is at most 1.4%, and 3.3 × 1.4% ≈ 5%.
- 77% × 1.10^¼ = 78.86%; 77% × 1.30^¼ = 82.22%; (76.5/77)⁴ = 0.974.
- If files 176–197 are the validation set, training files 0–175 hold 175 × 50M + 20.5M = 8.77B jets, which is 8/9 of the
  train-plus-validation total, as expected.
- GPU-hours per 10²⁰ training FLOPs: 92,000 / 84 ≈ 1,100.

## Search for newer results (2026-12-23)

- INSPIRE: one paper cites arXiv:2610.06784, namely arXiv:2612.16455. It uses the older JetSet record (10.7483/OPENDATA.ATLAS.QG8W.TO8P).
- INSPIRE full-text and title searches for "JetSet2", and title searches for flavour tagging since August 2026: no other result on
  JetSet2.

## Choices made for this task, not published values

The 10% and 30% steps, the 0.5-point tolerance of L2, the guard limits 0.90, 0.95 and 1.02, the bounds 0.05 and 1.04 on the ratio itself, the range of 1/T and the strength 10⁻⁶ of the pull in the calibration fit, the 5% error rate of the guards, the 0.95 that decides about the L3 guard limits, the limits 0.6 and 0.2 of the order warning, the limits 0.01 and 0.05 of run 5a, the minimum counts, the pT bins, the
reweighting cap and the agreement limits of section 8.

## Not verified

- Which `eventNumber` values TN25-86M was trained on.
- Licence of the model files.
- Published inference timing or FLOPs of TN25-86M: none found.
- Exact rejections, and E, of any tagger on the full test set.
- Residues of all rows in all training files.
- Cause of the rest of the difference between released and recomputed TN25-86M scores (0.036 in D_b), and its effect on E.
- Scatter of the guards between trainings.
- Discriminant constants ATLAS used for c-tagging with TN25-86M.
- Number of jets in each high-pT bin.
