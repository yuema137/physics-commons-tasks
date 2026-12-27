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
| Version | 1.1, 2026-12-27 (change note in section 15) |

## 2. Statement

At the LHC, the first trigger level keeps roughly one collision in a few hundred and must decide in about a
microsecond, on custom hardware, from coarse reconstructed objects (missing transverse energy, electrons, muons,
jets). Any new physics that the hand-written trigger menus do not anticipate is lost forever. The task asks for an
anomaly score that is learned only from Standard Model (SM) collisions and keeps as much as possible of four unseen
beyond-SM signals while accepting only 1 SM event in 100,000, the working point of the ADC2021 challenge. The score
is the fraction of each signal accepted at that background rate, reported separately for the four signals and
compared with the best printed result for each. An optional secondary track limits the model to 10,000 stored
numbers, the scale of autoencoders deployed on FPGAs.

**Why it matters.** An anomaly trigger path has a small rate budget, so the background acceptance must be very low.
The background sample is already pre-selected (an electron or muon above 23 GeV), so 1e-5 of it is not 1e-5 of the
40 MHz collision rate. The benchmark's authors quote about 1000 background events per month at this working point
(arXiv:2108.03986, results section). A higher signal efficiency at this rate, for a model that L1 firmware can run, means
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
records). The two versions of the background are different samples. The v1 file has 4,000,000 events (144 MB); the v2
file has 13,451,915 events (646 MB), and about twice as many jets per event (1.17 against 0.53 on average, first 1M
v2 events against all of v1). The signal files have the same event counts in both versions. **This task uses v2 only.
Results on v1 are not comparable** (section 10). The Black Box records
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
published models have no common size budget. Optional secondary track `budget10k`
(`check.py --track budget10k`): at most 10,000 stored numbers. The lines are the same, because the
line models fit in this budget (section 10).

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
threshold (relative Poisson error 12 %). The published evaluations that set the lines have about 20 (2611.30896) and
about 67 (2608.19912).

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
  h±), below the simple reference on every signal. Two earlier feature
  sets that seemed nuisance-only leaked physics: fractions over all objects encoded the object multiplicity (AUC up to
  0.89), and the azimuth of the leading object together with φ_MET gave their physical difference (AUC 0.63 on A→4ℓ).
  See `reference/shortcuts/shortcut_probes.py`.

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
| Record | at least one signal **other than h±→τν** with a significant gain, and no signal with line_s − TPR_s > 2 σ_s, at verification level 2. σ_s is the submission's bootstrap uncertainty. A gain is significant if TPR_s exceeds both (a) the printed line and (b) the best untrained score of section 10, each by more than 2 √(σ_s² + σ_ref²), where σ_ref is the printed training spread for (a) and the bootstrap error for (b). A gain on h±→τν counts only together with a gain on another signal |
| Milestones | `record`; else `at_or_above_line_on_<n>_signal(s)` (TPR_s at least the line and the untrained score; not granted when h± is the only such signal); else `above_simple_reference_on_all_signals`; level 2 only |
| Ties | within 2 σ_s on every signal; earlier submission listed first |

**Why h±→τν cannot carry a record alone.** On our split the untrained scalar sum of all object pT, a one-line
reference with no learning, reaches TPR(h±) = 0.124 ± 0.017 %, about twice the printed h± line (0.063). A gain on h± alone therefore says nothing about a better anomaly
detector, and `check.py` (`NOT_ALONE`) does not grant a record for it.

**Why a gain must also beat untrained scores.** Counting leptons alone gives TPR(h⁰) = 0.130 ± 0.012 %, above the
printed h⁰ line (0.10). Section 10 lists the best of 153 untrained formulas for each signal (`UNTRAINED` in
`check.py`). None of these formulas passes the loss test, because all of them are too weak on A→4ℓ.

**Training spread.** One trained model is scored. State the four TPRs for at least 3 training seeds, and choose the
submitted seed in advance or by a background-only quantity. For our pilot, A→4ℓ varies from 3.18 to 4.20 over 3 seeds,
more than the bootstrap error (0.27).

## 10. Baselines

Scoring lines are the best per-signal TPR@1e-5 **printed in a table** of a paper whose background sample is
version 2, as of the freeze date. We read every cell below in the arXiv PDFs (2026-12-27).

| Signal | Line (%), both tracks | Printed training spread | Source | Background data |
|---|---|---|---|---|
| A→4ℓ | 5.691 | ± 1.431 | arXiv:2611.30896, Table 4, symbolic student | v2 |
| LQ→bτ | 0.073 | ± 0.012 | same | v2 |
| h⁰→ττ | 0.10 | none printed | arXiv:2608.19912, Table 1, flow; the distilled BDT also has 0.10 | v2 by event count |
| h±→τν | 0.063 | ± 0.006 | arXiv:2611.30896, Table 4, symbolic student | v2 |

**Which data version each paper used.**

| Paper | Background record cited | Events stated | Version |
|---|---|---|---|
| 2611.30896 (symbolic student) and 2609.15295 (its teacher and MLP student) | 5046428 (v2) | 2.8M + 0.7M + 2M; 2611.30896 also uses 7.95M further events, in total 13.45M | v2, by record and by count |
| 2608.19912 (flow, BDT, DNN) | 5046389 (v1) | 13.5M | v2 by count: the v1 file has 4.0M events |
| 2508.11594 (continuous flow) | v1 records | 3.5M + 2M | more than v1 has, so v2 by count |
| 2603.26604 (tensor networks) | 5046389 (v1) | 2.8M + 0.2M + 1M = 4.0M | v1 |
| 2607.20302 (quantum autoencoder) | 5046389 (v1) | 4M | v1 |
| 2108.03986 (autoencoders on FPGAs) | 5046389 (v1) | 8M, which fits neither file | not v2: the paper is from August 2021, v2 from October 2022 |

**Conditions of the lines.** All use the same metric (TPR at background rate 1e-5) and the four signals of this task.
- 2611.30896: 2M test events (20 above threshold). The value is the nominal training, not the best of several; the ±
  is the RMS deviation of four other seeds from it. All training, checkpoint and size choices use background only.
- 2608.19912: split 40-10-50, so about 6.7M test events. One value, two decimals, no uncertainty; how the training was
  chosen is not stated. The students are trained without signal events.
- Neither is on our split, and neither was rerun here.

**Size of the line models.** Both fit in 10,000 stored numbers, so `budget10k` has the same lines.
- Symbolic student: 577 operations on 30 of the 57 inputs. With at most two constants per operation and 114 numbers for
  the input scaling, it stores fewer than 1,300 numbers.
- BDT of 2608.19912 (h⁰ 0.10): at most 100 trees of depth 3, so at most about 2,200 numbers (7 thresholds, 7 feature
  indices and 8 leaves per tree). The flow itself has 1.3M parameters.

**Other v2 results** (A→4ℓ / LQ / h⁰ / h±, none above the lines): RealNVP teacher 4.07 / 0.054 / 0.068 / 0.051 and its
MLP student 3.10 / 0.037 / 0.054 / 0.050 (2609.15295, 2611.30896 Table 4); 8-bit MLP student 4.03 / 0.06 / 0.05 / 0.04
(2609.15295 Table 5); continuous flow 3.8 / 0.04 / 0.06 / 0.05, best of its versions (2508.11594).

**Data version not stated.** arXiv:2606.14857 shows ROC curves for the same signals. It does not state the data
version, and its test sample has only 2 background events above the 1e-5 threshold. Its values are therefore not used
(best h± about 0.31 %, read from the figure).

**Results on v1, not comparable with this task.** These were the lines of version 1.0, or are higher:

| Source | A→4ℓ | LQ→bτ | h⁰→ττ | h±→τν | Note |
|---|---|---|---|---|---|
| 2603.26604v1, Table 1, best per signal | 6.35 | 0.12 | 0.11 | 0.14 | best of 10 seeds by TPR, with the loss parameters tuned on TPR; the figure legends exchange the h⁰ and h± labels of the table |
| 2108.03986v2, Table I, best per signal | 6.29 | 0.09 | 0.14 | 0.10 | |
| 2607.20302, Fig. 5 legends, best per signal | 7.19 | 0.11 | 0.12 | 0.11 | values printed only in the figure |
| Our pilot (same ONNX file, trained on v2) scored on all of v1 | 5.99 | 0.095 | 0.106 | 0.084 | seeds 2 and 3: A→4ℓ 4.68 and 5.26 |
| Our pilot scored on v2 (test set of this task) | 4.20 | 0.055 | 0.053 | 0.042 | |

The same model scores 1.4 to 2 times higher on v1, so most of the gap between the pilot and the old lines came from the
data version.

**Best untrained scores on our split** (`reference/untrained_scores.py`; nothing is trained, but the formula is chosen
with the signals visible, so these are not valid submissions):

| Signal | TPR (%) | Formula |
|---|---|---|
| A→4ℓ | 4.10 ± 0.60 | number of muons, ties by muon pT |
| LQ→bτ | 0.078 ± 0.012 | n_μ + 0.7 n_e + 0.1 n_jet |
| h⁰→ττ | 0.197 ± 0.016 | n_μ + n_e + 0.25 n_jet + 0.2 [log(1+pT,μ) + log(1+pT,e)] |
| h±→τν | 0.400 ± 0.060 | missing transverse energy × number of leptons |

On our split (all with 67 background events above threshold):

| Model | A→4ℓ | LQ→bτ | h⁰→ττ | h±→τν | AUC (A4ℓ/LQ/h⁰/h±) | Source |
|---|---|---|---|---|---|---|
| Simple reference: scalar pT sum, no training | 0.027 ± 0.009 | 0.004 ± 0.001 | 0.023 ± 0.004 | 0.124 ± 0.017 | 0.745/0.843/0.715/0.925 | `reference/submissions/st` |
| Public baseline rerun: ADC2021 example dense AE | 0.013 ± 0.007 | 0.002 ± 0.001 | 0.036 ± 0.006 | 0.104 ± 0.019 | 0.680/0.748/0.702/0.898 | `reference/submissions/example` |
| Internal pilot: 57-32-8 AE on log-pT standardised inputs (4,577 numbers) | 4.20 ± 0.27 | 0.055 ± 0.006 | 0.053 ± 0.005 | 0.042 ± 0.004 | 0.888/0.847/0.731/0.868 | `reference/train.py pilot_ae` (seeds 2, 3: A4ℓ 3.18 / 3.82) |

| Field | Value |
|---|---|
| Freeze date | 2026-12-18 |
| Scoring line | per signal, the better of the printed v2 line and the pilot: the printed lines above on every signal |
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
- [x] Best printed per-signal results found, every cell re-read by us from the PDFs and quoted (section 10); not rerun here.
- [x] Internal pilot done (~1 h) and entered.
- [x] Retraining cost measured.
- [ ] SHA-256 of the level-1 secret: not needed (level 1 uses 100 % of units); stated here instead.
- [x] `tests/` (22 submission runs plus 10 direct tests of the record rule, 32/32 as expected, `tests/run_tests.py`): reference accepted; malformed model, missing
  json, missing event, duplicated event, constant, NaN refused; over-budget lookup table, custom op refused;
  manifests listing test sets and key lists with a test unit or a signal event refused; the 23,602-number model
  accepted on `open` and refused on `budget10k`; supervised cheat with a false manifest accepted at level 0 without
  milestone (its h± TPR 0.219 % is above the printed h± line but below the untrained score), the hole being closed only by
  level-2 retraining; the simple reference, the pilot and an untrained lepton count get no milestone at level 2.
- [x] Nuisance-only test: TPR 0.000–0.0003 % on every signal, below the simple reference on each.
- [x] Shortcut review. Stopped by `check.py`: label copies (no prediction file is accepted), a lookup table over the
  size limit, constant or NaN output, wrong output length, custom operators, manifests that name test or signal events.
  Not detectable from the model: supervised training on the signal files; only level 2 stops it (section 12).
- [x] Citations and wording follow CC-BY-4.0 and the record descriptions.
- [x] Download size and compute measured.

## 14. Sources

- Zenodo records 5046428, 7152590, 7152599, 7152614, 7152617 (v2), and 5046389, 5046446, 5055454, 5061633,
  5061688, 5070455, 5072068 (checked 2026-12-17 via the Zenodo API).
- E. Govorkova et al., Sci. Data 9, 118 (2022), arXiv:2107.02157.
- Challenge page https://mpp-hep.github.io/ADC2021/; github.com/mpp-hep/ADC2021-examplecode; github.com/mpp-hep/ADC2021-results.
- E. Govorkova et al., Nat. Mach. Intell. 4, 154 (2022), arXiv:2108.03986.
- arXiv:2603.26604 (tensor networks), arXiv:2607.20302 (quantum AE), arXiv:2609.15295 (flow distillation),
  arXiv:2611.30896 (symbolic student), arXiv:2508.11594 (flows), arXiv:2608.19912 (flow / BDT),
  arXiv:2606.14857 (chopped and distilled autoencoders).

## 15. Change note

**1.1 (2026-12-27).** Correction of the scoring lines.
- The lines of version 1.0 (6.35 / 0.12 / 0.14 / 0.11 for A→4ℓ / LQ→bτ / h⁰→ττ / h±→τν; 0.11 for h⁰ in `budget10k`)
  came from papers that used version 1 of the background file. The task scores version 2, which is a different sample.
  The lines are now the best printed values on version 2: 5.691 / 0.073 / 0.10 / 0.063, for both tracks.
- The record rule now includes the printed training spread of the lines. A gain must also exceed the best untrained
  score, because some untrained scores are above the printed lines.
- The statement that 1e-5 corresponds to about 400 Hz was wrong and is replaced.
- References to a report that is not in this package are replaced by the information itself.
- Data, split, metric and all TPR values are unchanged. No submission in the package changes its milestone or record
  status.
