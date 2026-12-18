# L1 trigger anomaly detection at a 1e-5 background rate (ADC2021)

## 1. Summary

| Field | Value |
|---|---|
| Task id | `l1-trigger-anomaly` |
| Title | Unsupervised anomaly detection for a CMS-like Level-1 trigger: per-signal efficiency at background acceptance 1e-5 on the ADC2021 benchmark (optional secondary track: at most 10,000 stored numbers) |
| Field | collider physics, real-time event selection (trigger) |
| Kind | `triggering` |
| Data origin | `released simulation` (the ADC2021 Delphes samples, used as released; no events generated for this task) |
| Proposer(s) | Yue Ma &#124; Halıcıoğlu Data Science Institute, University of California San Diego &#124; &#124; yuema137 &#124; proposer |
| Version | 1.0, 2026-12-18 |

## 2. Statement

At the LHC, the first trigger level keeps roughly one collision in a few hundred and must decide in about a
microsecond, on custom hardware, from coarse reconstructed objects (missing transverse energy, electrons, muons,
jets). Any new physics that the hand-written trigger menus do not anticipate is lost forever. The task asks for an
anomaly score that is learned only from Standard Model (SM) collisions and keeps as much as possible of four unseen
beyond-SM signals while accepting only 1 SM event in 100,000, the working point of the ADC2021 challenge. The score
is the fraction of each signal accepted at that background rate, reported separately for the four signals and
compared with the best printed result for each. An optional secondary track limits the model to 10,000 stored
numbers, the scale of autoencoders deployed on FPGAs.

**Why it matters.** At 40 MHz a background acceptance of 1e-5 corresponds to about 400 Hz, a realistic budget for
an anomaly trigger path. A higher signal efficiency at this rate, for a model that L1 firmware can run, means
more unanticipated new-physics events reach offline analysis. CMS already runs such triggers (AXOL1TL, CICADA);
this dataset is the public benchmark on which their design choices can be compared openly.

## 3. Data

| Field | Value |
|---|---|
| Source | Zenodo, "Unsupervised New Physics detection at 40 MHz" records (ADC2021 data challenge) |
| Record and version | v2 of each record, created 2022-10-06 ("Several bug fixes in dataset definition"): background 10.5281/zenodo.5046428; A→4ℓ 10.5281/zenodo.7152590; LQ→bτ 10.5281/zenodo.7152599; h⁰→ττ 10.5281/zenodo.7152614; h±→τν 10.5281/zenodo.7152617 |
| Files used | listed with size, md5 (equal to Zenodo's) and SHA-256 in `data_manifest.json` |
| Size to download | 796.5 MB (measured) |
| License | CC-BY-4.0 on every record |
| Required citations | E. Govorkova et al., "LHC physics dataset for unsupervised New Physics detection at 40 MHz", Sci. Data 9, 118 (2022), arXiv:2107.02157; the five dataset DOIs above |
| How results may be described | "on the ADC2021 simulated dataset (Delphes, 13 TeV, PU 20)"; never as a CMS result or a measurement on collision data. Attribution per CC-BY-4.0 |
| Download command | `curl -L -C - -o <file> "https://zenodo.org/records/<id>/files/<file>?download=1"` for each entry of `data_manifest.json`, then `python -I split_check.py` |
| Reference reader | `reference/reader.py` (dataset `Particles`, float64[N,19,4]) |

Record ids in the literature are inconsistent: the dataset paper cites the v1 records (5046389, 5046446, 5055454,
5061633, 5061688), later papers cite v2 or concept ids (5046445, 5055453, 5061632, 5061687 resolve to the v2
records). The v1 background file has 144 MB; the v2 file has 13,451,915 events (646 MB). The Black Box records
(5070455 v1, 5072068 v2: 1,001,000 events with `EvtId`) carry no truth labels, and we found none published in the
challenge repositories (mpp-hep/ADC2021-results holds only two submissions); they are not used.

## 4. Inputs and outputs

### Allowed inputs

| Field | Shape and units | Notes |
|---|---|---|
| `x` | float32[N, 57]: (pT [GeV], η, φ) for 19 slots = MET, 4 electrons, 4 muons, 10 jets, pT-ordered within type, zero-padded | any preprocessing inside the model graph (counted against the budget) |

### Forbidden inputs

| Field | Why forbidden |
|---|---|
| any signal event (all four signal files) and any `test_background` unit, for training, tuning, early stopping, threshold setting or model selection | they are the test set; the signal files are the labels |
| file of origin, event index, `EvtId`, object `Class` column | identify the sample, not the physics (the class column is also redundant with the slot) |

### Output

The submission is the model itself, not a prediction file: `model.onnx` with input `x` float32[N,57] and one output
float32[N] (or [N,1]), higher = more anomalous, plus `submission.json` (training manifest, seeds) and optionally
`training_keys.txt`. `check.py` runs the model on every test event. This replaces the prediction file of the
template: event ids are implicit, and a missing or duplicated event appears as an output of the wrong length, which
is refused. It also removes the label-copy shortcut (section 13): the submitter never hands in per-event numbers.

Model rules: only whitelisted standard ONNX operators (no control flow, no custom domains, no model-local functions).
Primary track `open`: at most 50,000,000 stored numbers (initializers plus constants), a resource cap only, since
the printed results that set the line (section 10) assume no size budget. Optional secondary track `budget10k`
(`check.py --track budget10k`): at most 10,000 stored numbers, with its own printed lines.

## 5. Split

| Field | Value |
|---|---|
| Official split exists | no: the challenge ships one background file "for training and testing"; each paper draws its own random split (1M–3.2M test events). Defined here |
| Unit of independence | one simulated event, identified by `key` = first 16 hex of SHA-256 of its 57 float32 values |
| Why this unit | events are generated independently; there is no run or seed structure in the release. 1,383 (train) and 1,378 (test) exact duplicate events exist in the background file; keying by content puts duplicates in the same set |
| Train | background with `int(key[:8],16) % 100 >= 50`: 6,723,495 events (6,722,112 units). Participants split it further for validation |
| Validation | participants' own, inside train |
| Test | background with `int(key[:8],16) % 100 < 50`: 6,728,420 events; all signal events: A→4ℓ 55,969, LQ→bτ 340,544, h⁰→ττ 691,283, h±→τν 760,272 |
| Test labels public | yes (all files are public). Results are labelled accordingly and records require verification level 2 |

`split.json` stores the rule, counts and a SHA-256 over the sorted keys of each set (millions of keys are not
listed explicitly). `split_check.py` verifies the data checksums, recomputes all sets, checks sizes, digests and
disjointness, checks that `cache/` equals the recomputed sets, and fails on two planted leaks (a test-background
unit, a signal event moved into train). Output: `reference/split_check_output.txt` (PASS; both leaks detected).

The challenge defines no test split (its example code draws a random 20 % per user), so this split is ours. The test background is large enough for the working point: 1e-5 × 6,728,420 = 67 background events above
threshold (relative Poisson error 12 %), compared with 10–32 in the published evaluations that set the lines.

## 6. Ground truth

- **Source:** simulation truth: the sample an event comes from (SM cocktail vs one of four BSM processes).
- **Definition:** background = SM cocktail (W, Z/γ*, tt̄, QCD) pre-filtered by an electron or muon with
  pT > 23 GeV; signals = A→4ℓ (m_A = 50 GeV), LQ→bτ (80 GeV), h⁰→ττ (60 GeV), h±→τν (60 GeV) with the same
  filter (Sci. Data paper). Delphes 3 detector simulation, PU 20.
- **Known impurity:** signal samples contain events from the signal process only, but many of them look
  SM-like (they pass the same lepton filter, low masses); this caps the achievable efficiency and is physics, not
  label noise. The background cocktail is weighted to approximate the L1 rate composition (paper), not exactly.
- **Nuisance variables:** absolute azimuth (φ of MET) and floating-point representation of stored values. Both are
  identical in distribution between samples (artifact scan `reference/artifact_scan.py`: same float32 precision,
  zero padding, pT ordering, η ranges 3.0/2.1/4.0, object pT floors 4/5/15 GeV, MET η = 0, lepton > 23 GeV in all
  files). Object multiplicities and Δφ differ, but these are physics.
- **Can a model reach the truth without the physics?** A gradient-boosted classifier trained (supervised, on half
  the signals) on nuisance-only features (cos/sin φ_MET; float16-exactness, low-8-bit and low-bit flags of MET pT, MET
  φ and the leading object's pT, η, φ) reaches AUC 0.499–0.500 and TPR@1e-5 of 0.000 (A→4ℓ, LQ) and 0.0003 % (h⁰,
  h±), below the simple reference on every signal. Two earlier feature sets that seemed nuisance-only leaked physics (see REPORT).

## 7. Metric

| Field | Value |
|---|---|
| Name | `tpr_at_fpr_1e-5` per signal (A→4ℓ, LQ→bτ, h⁰→ττ, h±→τν), the ADC2021 challenge metric |
| Direction | higher, for each signal |
| Definition | k = floor(1e-5 × N_bkg,test) = 67; threshold t = (k+1)-th largest test-background score; TPR_s = fraction of signal s with score > t (strict, so ties count against the submission), in percent |
| Computed on | all test-background events and all events of each signal file |
| Statistical uncertainty | per signal: Poisson bootstrap over background events (threshold) and binomial resampling of the signal pass count, 300 resamples, seed 12345 |
| Reported precision | 3 decimals in percent, floored |

The ADC2021 challenge page asks for "the highest true positive rate at a fixed false positive rate of 10^-5" and
the published papers report it per signal; the dataset paper (arXiv:2107.02157) defines the samples but prints no
baseline numbers. Secondary (never scored): AUC per signal, TPR at 1e-4, the geometric mean of the four TPRs, and the
stored-number count.

## 8. Validity checks

`check.py` refuses, with a reason and no score, when:

- [x] `model.onnx` or `submission.json` is missing, unreadable or not a valid ONNX model;
- [x] the output does not have one value per input event (missing / duplicated events);
- [x] any score is NaN or infinite;
- [x] all scores are equal;
- [x] the model uses a non-whitelisted op, a custom domain or local functions, or exceeds the stored-number limit of
  its track (50M `open`, 10,000 `budget10k`);
- [x] the training manifest lists any set other than `train_background` for training or model selection, or
  `training_keys.txt` contains a test-background unit or a signal event.

### Output of `check.py`

```json
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": {"Ato4l": 4.204, "leptoquark": 0.054, "hToTauTau": 0.053, "hChToTauNu": 0.041}, "improves_record": false, "message": "track open; TPR@FPR=1e-5 in %: ..."}
```

`score` is the object of the four per-signal TPRs (percent). `level` (evidence grade) is null: this checker does not
grade. `verification` is 0 for a local check and is set by the evaluator (`--verification 1|2`). Milestones and
`improves_record` are granted only at verification 2; below that the message states what would be granted.

## 9. Scoring

| Field | Value |
|---|---|
| Record | at least one signal **other than h±→τν** with TPR_s − line_s > 2 σ_s, and no signal with line_s − TPR_s > 2 σ_s (σ_s = the submission's bootstrap uncertainty; the printed lines carry none), at verification level 2. A gain on h±→τν counts only together with a gain on another signal |
| Milestones | `record`; else `at_or_above_line_on_<n>_signal(s)` (not granted when h± is the only such signal); else `above_simple_reference_on_all_signals`; level 2 only |
| Ties | within 2 σ_s on every signal; earlier submission listed first |

**Why h±→τν cannot carry a record alone.** On our split the untrained scalar sum of all object pT, a one-line
reference with no learning, reaches TPR(h±) = 0.124 ± 0.017 %, within one σ of the printed h± lines (0.11 here,
0.14 if the 2603.26604 table labels are right). A gain on h± alone therefore says nothing about a better anomaly
detector, and `check.py` (`NOT_ALONE`) does not grant a record for it.

## 10. Baselines

Scoring lines are the best per-signal TPR@1e-5 **printed in a table or text** of a paper on these samples as of the
freeze date (figure legends are not used). We read every cell below ourselves from the arXiv PDFs (pdftotext
-layout, downloaded 2026-12-18).

**Verified cells.**

- arXiv:2108.03986v2 (Govorkova et al., Nat. Mach. Intell. 2022), Table I, "TPR @ FPR 10−5 [%]", column order
  LQ → bτ, A → 4ℓ, h± → τν, h0 → ττ:
  - "CNN AE IO 0.09 6.29 0.10 0.13";
  - "CNN VAE DKL 0.05 2.85 0.07 0.14";
  - "CNN VAE IO 0.06 3.28 0.10 0.09".
  The best h± value in Tables I and II is 0.10. Data and split: "the background sample consists of 8 million events.
  Of these, 50% are used for training, 40% for testing and 10% for validation". Cited records: v1 (5046389,
  5046446, 5055454, 5061633, 5061688). Model sizes are not stated.
- arXiv:2603.26604v1 (tensor networks), Table 1, columns AUC [%] and TPR [%], "considering the best model in the
  ensemble":
  - SMPO: "A → 4ℓ 0.90 6.35"; "h± → τν 0.88 0.10"; "h0 → ττ 0.80 0.11"; "LQ→ bτ 0.86 0.10".
  - CSMPO19→7→1: "A → 4ℓ 0.89 2.94"; "h± → τν 0.86 0.14"; "h0 → ττ 0.76 0.11"; "LQ→ bτ 0.81 0.12".
  - CSMPO19→2→1: "A → 4ℓ 0.78 1.23"; "h± → τν 0.81 0.14"; "h0 → ττ 0.67 0.08"; "LQ→ bτ 0.71 0.04".

  Parameter counts, Table 2: "# Parameters 936 456 264". Selection: "The model with the highest TPR is chosen as the
  standard". Split: "2.8 million training events, 200,000 validation events, and 1 million test events". Cited
  records: 5046389, 5046446, 5061633 (v1) and 7152617 (v2).

**The h⁰/h± swap in 2603.26604 cannot be resolved from the paper.**

- Fig. 5 legend (SMPO) reads "h0 (AUC = 0.88; TPR … = 0.10%)" and "h± (AUC = 0.80; TPR … = 0.11%)".
- Fig. 6 legend (CSMPO) reads "h0 (AUC = 0.86; … 0.14%)" and "h± (AUC = 0.76; … 0.11%)".

Both legends carry the Table 1 (AUC, TPR) pairs with the h⁰ and h± labels exchanged. The only text statement,
"improving marginally over the SMPO for the h0 → τ ν and LQ → bτ signals", mixes the two names and does not decide
it. Outside evidence favours the table: in 2108.03986 and in all our models, h± has the higher AUC (95–96 vs 71–88
in 2108.03986 Table I; 0.87 vs 0.73 for our pilot). That is our inference, not the paper's statement.

For h⁰ and h±, we therefore use only what holds under both readings:

- **Open track.** h⁰: 0.14 from 2108.03986 Table I, which is unambiguous. h±: 0.11. Under the table reading the
  best printed h± in 2603.26604 is 0.14, under the legend reading 0.11, so 0.11 holds either way. It is above the
  unambiguous 0.10 of 2108.03986.
- **Budget track** (all 2603.26604 models have ≤ 936 parameters): h⁰ 0.11, the table reading's best (the legend
  reading's best is 0.14); h± 0.11 as above.

A→4ℓ and LQ→bτ are unaffected: the Table 1 and legend values agree.

| Signal | Open-track line (%) | Cell | `budget10k` line (%) | Cell |
|---|---|---|---|---|
| A→4ℓ | 6.35 | 2603.26604v1 Table 1, SMPO (936 params; best of 10 seeds by TPR) | 6.35 | same |
| LQ→bτ | 0.12 | 2603.26604v1 Table 1, CSMPO19→7→1 (456 params) | 0.12 | same |
| h⁰→ττ | 0.14 | 2108.03986v2 Table I, CNN VAE D_KL (size not stated) | 0.11 | 2603.26604v1 Table 1 SMPO / CSMPO19→7→1 under the table reading; lower bound across both readings |
| h±→τν | 0.11 | 2603.26604v1 Table 1 / Fig. 5–6; lower bound across both readings (0.14 if the table labels are right) | 0.11 | same |

None of these is on our split, and none has a printed uncertainty. The 2603.26604 values are selected on signal
(best seed or best of the ensemble). All come from test sets with only 10–40 background events above threshold
(1M × 1e-5 = 10; 3.2M × 1e-5 = 32). They are the lines because they are the best printed numbers, not because they
can be reproduced here; see REPORT.

On our split (all with 67 background events above threshold):

| Model | A→4ℓ | LQ→bτ | h⁰→ττ | h±→τν | AUC (A4ℓ/LQ/h⁰/h±) | Source |
|---|---|---|---|---|---|---|
| Simple reference: scalar pT sum, no training | 0.027 ± 0.009 | 0.004 ± 0.001 | 0.023 ± 0.004 | 0.124 ± 0.017 | 0.745/0.843/0.715/0.925 | `reference/submissions/st` |
| Public baseline rerun: ADC2021 example dense AE | 0.013 ± 0.007 | 0.002 ± 0.001 | 0.036 ± 0.006 | 0.104 ± 0.019 | 0.680/0.748/0.702/0.898 | `reference/submissions/example` |
| Internal pilot: 57-32-8 AE on log-pT standardised inputs (4,577 numbers) | 4.20 ± 0.27 | 0.055 ± 0.006 | 0.053 ± 0.005 | 0.042 ± 0.004 | 0.888/0.847/0.731/0.868 | `reference/train.py pilot_ae` (seeds 2, 3: A4ℓ 3.18 / 3.82) |

| Field | Value |
|---|---|
| Freeze date | 2026-12-18 |
| Scoring line | per signal, the better of the printed line and the pilot: the printed lines above on every signal |
| Cost to retrain the reference model | pilot ~1 min on 1.8M events, Apple M5 CPU (8 threads), < 6 GB RAM; scoring 8 s, 4.2 GB peak RAM; class CPU-small |

## 11. Submission

As in the template: `model.onnx` (section 4), code with commit hash that trains from the pinned data and exports the
ONNX file, training seeds, training manifest (`training_sets`, `model_selection_sets`, optionally
`training_keys.txt`), environment lock, declared resources, the score distributions of background and the four
signals, and the attempt log of every configuration scored on the test set.

## 12. Verification

| Level | What we do | Label |
|---|---|---|
| 0 | `python -I check.py <submission>` | Self-reported (no milestone, no record) |
| 1 | the evaluator runs `check.py --verification 1` on the submitted `model.onnx` in the sandbox, on **100 % of test units** (8,576,488 events; inference takes seconds, so no subset is drawn) and checks the ONNX hash against the one exported by the submitted code | Inference-verified (no milestone, no record) |
| 2 | the evaluator retrains from code, seeds and manifest in a sandbox where only `cache/train_background.npy` is mounted (no signal file, no test background), audits the training, export and inference code, exports ONNX and runs `check.py --verification 2`; each per-signal TPR must agree with the submitted value within 2 σ_s plus the submitter's declared seed spread (pilot A→4ℓ seed spread ≈ 0.5 percentage points) | Reproduced: milestones and records |

Milestones and records require level 2 because test labels are public and test events are identifiable by content:
a model trained on signal looks like any other model at levels 0–1 (section 13). Sandbox: no network, 4 cores,
16 GB, 3 h. Resource classes as in the template; this task accepts any class, but level 2 for GPU training is
arranged case by case.

## 13. Pre-publication checklist

- [x] Data downloaded; md5 equal to Zenodo, SHA-256 in `data_manifest.json`.
- [x] `split_check.py` passes and fails on both planted leaks.
- [x] Best printed per-signal results found, every cell re-read by us from the PDFs and quoted (section 10); not rerun (weights only published as HLS headers).
- [x] Internal pilot done (~1 h) and entered.
- [x] Retraining cost measured.
- [ ] SHA-256 of the level-1 secret: not needed (level 1 uses 100 % of units); stated here instead.
- [x] `tests/` (20 submission runs plus 4 direct tests of the record rule, 24/24 as expected, `tests/run_tests.py`, all as expected): reference accepted; malformed model, missing
  json, missing event, duplicated event, constant, NaN refused; over-budget lookup table, custom op refused;
  manifests listing test sets and key lists with a test unit or a signal event refused; the 23,602-number model
  accepted on `open` and refused on `budget10k`; supervised cheat with a false manifest accepted at level 0 without
  milestone (its h± TPR 0.219 % is above the h± line, which alone grants nothing), the hole being closed only by
  level-2 retraining; the simple reference at level 2 gets no milestone.
- [x] Nuisance-only test: TPR 0.000–0.0003 % on every signal, below the simple reference on each.
- [x] Shortcut review recorded in REPORT.
- [x] Citations and wording follow CC-BY-4.0 and the record descriptions.
- [x] Download size and compute measured.

## 14. Sources

- Zenodo records 5046428, 7152590, 7152599, 7152614, 7152617 (v2), and 5046389, 5046446, 5055454, 5061633,
  5061688, 5070455, 5072068 (checked 2026-12-17 via the Zenodo API).
- E. Govorkova et al., Sci. Data 9, 118 (2022), arXiv:2107.02157.
- Challenge page https://mpp-hep.github.io/ADC2021/; github.com/mpp-hep/ADC2021-examplecode; github.com/mpp-hep/ADC2021-results.
- E. Govorkova et al., Nat. Mach. Intell. 4, 154 (2022), arXiv:2108.03986.
- arXiv:2603.26604 (tensor networks), arXiv:2607.20302 (quantum AE), arXiv:2609.15295 (flow distillation),
  arXiv:2611.30896 (symbolic student), arXiv:2508.11594 (flows), arXiv:2608.19912 (flow / BDT).
