# supercdms-position: interaction position at unseen source locations in a SuperCDMS prototype detector

## 1. Summary

| Field | Value |
|---|---|
| Task id | `supercdms-position` |
| Title | Reconstruct the interaction position along a radial source scan of a SuperCDMS prototype from phonon-pulse timing features, at source positions never seen in training |
| Field | Cryogenic dark-matter direct detection (detector calibration, position reconstruction) |
| Kind | `regression` |
| Data origin | `experimental`: real test-facility data. An Am-241 source on a movable stage was scanned along one radius of a SuperCDMS SNOLAB HV prototype germanium detector at the University of Minnesota; five phonon channels (A, B, C, D, F; channel E not operational) were read out. The released file holds 19 pulse-timing and pulse-shape features per event, already extracted and cleaned by the authors (arXiv:2404.10971v1 Sec. 3.1-3.3). No simulation is used. |
| Proposer(s) | Yue Ma &#124; Halıcıoğlu Data Science Institute, University of California San Diego &#124; &#124; yuema137 &#124; proposer |
| Version | 1.1, 2026-12-27 (statement about the scoring line corrected, 1.772 mm withdrawn; scoring line, split, metric, checker and scores unchanged; section 15); 1.0, 2026-12-18 |

## 2. Statement

A radioactive source was placed at 13 known positions along a radius of a SuperCDMS germanium detector, and for each
recorded interaction the arrival times and shapes of the phonon pulses in five sensor channels were measured. The task
is to predict, event by event, where along that radius the interaction happened, using a model trained only on 10 of
the positions and evaluated on the other 3 (the published FAIR-UMN protocol). The score is the root-mean-square error
in millimetres. Note that the target is one coordinate (position along the scan line, 0 to -41.9 mm), not (x, y).

**Why it matters.** SuperCDMS rejects surface and edge backgrounds and corrects position-dependent energy response by
reconstructing where each interaction happened from pulse timing and shape. A calibration source can only be placed at
a few points, so the reconstruction must work between calibration positions, and slightly outside them. This dataset is
a public test case for that: generalization to source positions absent from training. Two of the three test positions lie
between training positions; the third, -41.9 mm, lies 0.89 mm outside the training range. A lower error at unseen
positions means less reliance on dense calibration scans.

## 3. Data

| Field | Value |
|---|---|
| Source | Zenodo |
| Record and version | record 10525884, version v1 (published 2024-01-18; concept record 10525883). The record's DOI field holds the Kaggle DOI 10.34740/kaggle/dsv/2660709 |
| Files used | `archive.zip` (377,737 bytes; Zenodo md5 ed06f942a41c5e0ce1be2401f9cff59d) containing `CDMS_Dataset.csv` (7,151 rows, 21 columns); SHA-256 in `data_manifest.json` |
| Size to download | 0.38 MB (measured) |
| License | CC BY 4.0 (as stated on the Zenodo record) |
| Required citations | Dataset: B. Joshi (creator), T. Li (data collector), P. Cushman (contact), "Identifying Interaction Location in SuperCDMS Detectors", Zenodo record 10525884 v1, DOI 10.34740/kaggle/dsv/2660709 (this is how arXiv:2404.10971v1 ref. [3] cites it). Paper: P. B. Cushman, M. C. Fritts, A. D. Chambers, A. Roy, T. Li, "Strategies for Machine Learning Applied to Noisy HEP Datasets: Modular Solid State Detectors from SuperCDMS", arXiv:2404.10971v1 (2024). Protocol document: FAIR-UMN, "FAIR Document - Identifying Interaction Location in SuperCDMS Detectors" (PDF dated 2021-10-03) in github.com/FAIR-UMN/FAIR-UMN-CDMS (MIT license), commit 3502132. |
| How results may be described | CC BY 4.0 requires attribution only. Describe results as "using the public FAIR-UMN SuperCDMS test-facility dataset (University of Minnesota)", never as a SuperCDMS collaboration result or measurement |
| Download command | `curl -L -o data/zenodo/archive.zip https://zenodo.org/api/records/10525884/files/archive.zip/content && unzip data/zenodo/archive.zip -d data/zenodo/extracted` |
| Reference reader | `reference/common.py` (`load()`, `split_sets()`, `X()`; features converted from seconds to microseconds) |

The Zenodo CSV is byte-identical to `data/reduced_dataset/reduced_data.csv` in the GitHub repository (verified). The
repository also holds an 85-feature "extended" file (`full_data.csv`, with amplitudes) used for some results in
arXiv:2404.10971; it is not part of the Zenodo record and is not an allowed input here (section 4).

### 3a. New simulation

None. No events are generated.

## 4. Inputs and outputs

### Allowed inputs

| Field | Shape and units | Notes |
|---|---|---|
| `P[B,C,D,F]start` | float, s | time at 20 % of peak relative to channel A |
| `P[A,B,C,D,F]rise` | float, s | 20 % to 50 % rise time |
| `P[A,B,C,D,F]fall` | float, s | 40 % to 20 % fall time |
| `P[A,B,C,D,F]width` | float, s | width at 80 % of pulse height |
| `y` of MLS events only | float, mm | training labels |

**MLS-only rule.** All preprocessing (scaling, normalization, PCA or any fitted transform), feature selection, model
selection and hyperparameter tuning must use MLS events only. HOS is touched once, for the final predictions. The rule is
declared in `declaration.json` (section 4, Output), checked by `check.py` as declared, and verified by the level-2 code
audit (section 12).

### Forbidden inputs

| Field | Why forbidden |
|---|---|
| `y` of HOS events | the truth |
| `Row` | event number inside the original acquisition files, not unique; a non-physics identifier (nuisance) |
| HOS features for fitting anything (scalers, feature selection, clustering, transductive methods) | the protocol asks for generalization to unseen positions; using the test set's structure is not physics. Each prediction must be a function of that event's features and of MLS-trained parameters only |
| The HOS position values {-12.502, -29.5, -41.9} or the fact that HOS events come in three groups | printed in the papers; snapping or shrinking predictions toward them reaches RMSE about 0.6 mm without any physics (section 13) |
| `full_data.csv` (extended 85-feature set, GitHub) | not part of the pinned record; contains amplitudes the authors flag as miscalibrated |

### Output

`predictions.csv`, exactly one row per HOS event:

| Column | Type | Meaning |
|---|---|---|
| `event_id` | int | 0-based data-line index in `CDMS_Dataset.csv` (as in `split.json`) |
| `y_pred` | float | predicted position along the scan line, mm |

plus, in one folder:

- `training_manifest.txt`: one MLS `event_id` per line, every event used for training, preprocessing, feature
  selection, model selection or hyperparameter tuning;
- `declaration.json` (template: `reference/declaration_template.json`), which must read exactly:

```json
{"preprocessing_fit_on": "MLS", "feature_selection_on": "MLS", "model_selection_on": "MLS",
 "hyperparameter_tuning_on": "MLS", "uses_hos_features": false, "uses_hos_position_values": false,
 "uses_hos_labels": false}
```

A missing declaration or any other value refuses the submission. A false declaration is caught at level 2.

## 5. Split

| Field | Value |
|---|---|
| Official split exists | yes: MLS / HOS of the FAIR-UMN document (Sec. 3.1, Table 1) and arXiv:2404.10971v1 (Sec. 3.3, Table 1); reproduced exactly here (the GitHub `dnn_dataset/hos.csv` matches our test set event for event) |
| Unit of independence | source position (13 positions) |
| Why this unit | all events at one position share the source location, the collimator spot and the acquisition period (gain drifts) |
| Train | MLS: 10 positions {0.0, -3.969, -9.988, -17.992, -19.700, -21.034, -24.077, -36.116, -39.400, -41.010}, 5,636 events. The paper splits MLS 4:1 into training and validation at random; here that division is the participant's choice |
| Test | HOS: 3 positions {-12.502, -29.500, -41.900}, 1,515 events (395, 634, 486) |
| Test labels public | yes (in the released file and printed in the papers). Results are therefore labelled per section 12; milestones and records only at verification level 2 |

`split_check.py` checks sizes, unit disjointness, the published HOS unit set, the data checksum, and fails on a planted
leak (position -29.5 copied into train). Note: -41.9 lies 0.89 mm beyond the outermost MLS position, so one HOS
position is a slight extrapolation.

## 6. Ground truth

- **Source:** physics-defined: the known source position along the scan line for each acquisition (released labels).
- **Definition:** `y` in mm, one of 13 values.
- **Known impurity:** the collimator spreads the true interaction point around the nominal source position with a
  standard deviation of 0.47 mm in x and in y (Monte Carlo, arXiv:2404.10971v1 Sec. 3.2). An event-by-event predictor
  that does not know the label set cannot reach an RMSE far below about 0.47 mm; `check.py` refuses RMSE < 0.47 mm.
  The authors also note that background interactions were removed by cuts (Sec. 3.2, items 1-4); residual background
  contamination is not quantified in the paper (unknown).
- **Nuisance variables:** acquisition identity (`Row`), time-dependent gain drifts (amplitudes were removed from the
  release for this reason), and the source position itself. The truth populations differ in acquisition by construction
  (one acquisition per position), which is why the split is by position.
- **Can a model reach the truth without the physics?** A model seeing only `Row` scores HOS RMSE 13.59 mm, far worse
  than the simple reference (2.00 mm) and close to a constant MLS mean (14.49 mm). The remaining shortcuts come from the
  public test labels and the printed HOS positions, see section 13.

## 7. Metric

| Field | Value |
|---|---|
| Name | `hos_rmse_mm` (as in FAIR document Table 2 and arXiv:2404.10971v1 Tables 4, 5) |
| Direction | lower |
| Definition | sqrt(mean over all 1,515 HOS events of (y_pred - y)^2), events pooled (positions weighted by event count, as published) |
| Computed on | the 1,515 HOS events in `split.json["test"]` |
| Statistical uncertainty | event bootstrap stratified by position (event count per position fixed), 2,000 resamples, seed 20261218; for comparisons, paired bootstrap of the difference to the rerun of the printed line (`reference/line_sr_eq12`) |
| Reported precision | 3 decimals, rounded up |

Secondary, not scored: RMSE per HOS position. Typical numbers: sigma_event about 0.03 mm for the RMSE, paired sigma of
a difference 0.02-0.04 mm.

**Is the test set large enough?** The test set has 1,515 events but only 3 independent source positions. A record on
this protocol is a statement about these 3 positions, not a demonstrated improvement in generalization to unseen
positions. For event statistics the size is adequate: 1,515 events give sigma about 0.03 mm, so differences of
about 0.07 mm are resolved. For the physics claim (better generalization to unseen positions), no: the test set has
only 3 independent units. The RMSE is dominated by three per-position biases (0.6 to 1.9 mm for the printed line and
our models), which change sign and size unpredictably from position to position. Across our 13 pilot configurations,
leave-one-position-out RMSE inside MLS and HOS RMSE are uncorrelated (Spearman -0.16, Pearson 0.05). A HOS record is
therefore a statement about these 3 positions only, and the threshold below adds a per-position condition.

## 8. Validity checks

`check.py` refuses, with a reason and no score, when:

- [x] the prediction file is missing, unreadable, or has the wrong header or columns;
- [x] an `event_id` is missing, duplicated, or not in HOS;
- [x] any prediction is NaN or infinite;
- [x] the predictions take a single value;
- [x] the training manifest is missing, lists any HOS event, or lists ids outside MLS;
- [x] `declaration.json` is missing, unreadable, or declares that any preprocessing, feature selection, model
  selection or hyperparameter tuning used anything other than MLS, or that HOS features, labels or position values
  were used;
- [x] the RMSE is below the truth-impurity floor of 0.47 mm (copied labels);
- [x] the pinned data file is missing or its checksum differs.

Warning (recorded, not refused): within-position prediction spread below 0.3 mm (reference models 0.8-1.4 mm), a sign
of test-set clustering.

### Output of `check.py`

`{"valid", "level", "verification", "milestone", "score", "improves_record", "message"}`; `level` is null (this checker
does not grade evidence); `verification` is the `--verification` value set by the evaluator (default 0).

## 9. Scoring

| Field | Value |
|---|---|
| Points | 0 at the scoring line 1.393 mm, 100 at the strong target 1.0 mm, linear in RMSE, clipped to [0, 100] |
| Improvement threshold | `improves_record` only if (i) 1.393 - RMSE > 2 x sigma_paired (paired stratified bootstrap against the rerun of the printed line), (ii) the per-position RMSE is not worse than the printed line's at each of the 3 HOS positions, and (iii) verification level 2 |
| Milestones | `below-printed-sr-line-1.393`, `below-printed-extended-ridge-1.296`, `strong-target-1.0`; only at verification 2 |
| Ties | differences inside the threshold are ties; the earlier submission is listed first |

Condition (ii) is our addition for honesty given 3 units; it is not part of the published protocol and does not change
the published metric. Example: OLS on the 3-feature subset printed in arXiv:2404.10971 (Cstart, Arise, Fstart) scores
1.292 mm, 0.10 mm (about 4 sigma_paired) below the line, but is worse than the line at -29.5 mm (1.438 vs 1.188), and
that subset was chosen by correlation computed on all 13 positions (section 10); it would not count as a record.

## 10. Baselines

All numbers on this split (MLS train, HOS test) and the 19-feature reduced dataset unless stated.

| Baseline | HOS RMSE [mm] | Source |
|---|---|---|
| Best printed result, reduced dataset (scoring line) | **1.393** | arXiv:2404.10971v1 (2024-04-17), Table 4 (4 inputs Bstart, Cstart, Dstart, Fwidth: Val. RMSE 1.767, HOS RMSE 1.393) and Table 5 ("Symbolic Regression, 4-Param. Fit", 1.393); formula Eq. (12). Rerun here: 1.3952 ± 0.032, with features standardized over all 7,151 events, see note |
| Printed, reduced dataset, L1ES LargeDNN | 1.440 ± 0.120 (mean ± sd over 50 initializations) | arXiv:2404.10971v1 Table 5 |
| Printed, reduced dataset, SR 3 inputs (Cstart, Arise, Fstart) | 1.393 | arXiv:2404.10971v1 Table 4 |
| Printed, FAIR document, DNN-2 / DNN-5 / DNN-10 | 1.741 / 5.179 / 7.072 (single runs) | FAIR document (2021-10-03) Table 2 (text table in the PDF, not an image) |
| Printed, single-parameter sinh fit on Cstart | 2.125 | arXiv:2404.10971v1 Table 5 |
| Context only: extended dataset without amplitudes (X-nA), Ridge | 1.296 ± 0.031 | arXiv:2404.10971v1 Table 5; different inputs (85-feature GitHub file), not comparable |
| Context only: X-nA dropout DNN-2 | 1.555 ± 0.252 | arXiv:2404.10971v1 Table 5 |
| Simple reference: OLS on 19 standardized features (scaler on MLS) | 1.996 ± 0.038 | `reference/pilot.py`, `reference/simple_reference/` |
| Internal pilot (selection by leave-one-position-out on MLS, 13 configurations) | 2.232 ± 0.027 (selected: degree-2 polynomial ridge on the 4 start times) | `reference/pilot.py`, `reference/attempt_log.json`, `reference/pilot/` |
| Eq. (12) with its 3 additive constants refitted on MLS, scaler on MLS | 1.496 | `reference/eq12_refit.py`, see note |
| Eq. (12) with 6 constants refitted on MLS, scaler on MLS | 1.406 (1.40 to 1.93 for other choices of the 6 constants) | `reference/eq12_refit.py`, see note |
| Strong target | 1.0 | about 0.4 mm below the line and below the best extended-feature number (1.296), still above the 0.47 mm truth floor |

**Note on the line (corrected in v1.1).** The features entering Eq. (12) were standardized over all 7,151 events, HOS
included. The paper does not say so; we infer it, because only this choice reproduces the printed 1.393 (we get 1.3952; the
residual comes from 3-decimal constants). So the printed line used HOS features, not HOS labels, for scaling.

Version 1.0 said that the line may be hard to reach with an MLS-only pipeline, because the printed formula gives 1.772 mm
with a scaler fitted on MLS. **That value is withdrawn.** It came from using the printed constants with a scaler they were not
fitted for, which breaks the formula: its error on the *training* positions rises as well, from 1.772 to 2.916 mm. It says
nothing about leakage. The fair comparison refits the constants on MLS for each scaler (`reference/eq12_refit.py`):

| Constants of Eq. (12) | Scaler on all events: MLS / HOS RMSE [mm] | Scaler on MLS only: MLS / HOS RMSE [mm] |
|---|---|---|
| as printed | 1.772 / 1.395 | 2.916 / 1.772 (withdrawn as a baseline) |
| 3 additive constants refitted | 1.696 / 1.501 | 1.710 / 1.496 |
| 6 constants refitted: the 3 above and a, b, w in a sin(b Bstart + w Fwidth) | 1.607 / 1.423 | 1.623 / 1.406 |

- For these refits the choice of scaler changes the HOS RMSE by less than 0.02 mm. We have no evidence that the scaling
  made the line better than an MLS-only pipeline could be.
- 1.406 is level with the line (event error about 0.03 mm), but it is not a clean result. The formula has seven possible
  multipliers, and freeing three of them can be done in 35 ways. These give 1.40 to 1.93 mm on HOS (median 1.55), none below
  1.393, and the choice with the lowest MLS error gives 1.74. The value 1.406 is among the best only as seen on HOS.
- Whether an MLS-only pipeline can beat the line is open.

Two further observations of v1.0 concern other models, not Eq. (12). (a) The input subset (Cstart, Arise, Fstart) of the
three-input formula (Eq. 11), also printed with 1.393, matches the top-3 |correlation| with position over all 13 positions;
over MLS alone the third feature is Frise. (b) The published CNN/L1ES notebook (`Exercises/09-CDMS-CNN-FAIR.ipynb`) fits its
`StandardScaler` on the full dataset and keeps the model with the lowest test RMSE.

The line stays at the printed value. Participants must fit every scaler on MLS (section 4).

**Pilot vs line.** The best HOS value among our 13 pilot configurations was 1.609 (OLS on the 4 start times), and the
LOPO-selected pilot gives 2.232. The pilot does not raise the line.

| Field | Value |
|---|---|
| Freeze date | 2026-12-18 |
| Scoring line | 1.393 mm (printed, arXiv:2404.10971v1 Tables 4 and 5) |
| Cost to retrain the reference model | full pilot sweep (13 configurations, 8-fold LOPO each, plus references) 10 s wall on an Apple M5 laptop CPU, < 1 GB RAM; class CPU-small |

Literature search (as of 2026-12-18): arXiv listing and full text of 2404.10971 (only v1 exists), the FAIR-UMN GitHub
repository and project page, the FAIR document, the Zenodo record. We found no later paper or leaderboard reporting HOS
RMSE on this dataset; a Kaggle page for the dataset exists (DOI 10.34740/kaggle/dsv/2660709), its notebooks were not
checked (needs an account; unverified).

## 11. Submission

| Item | Requirement |
|---|---|
| Predictions | `predictions.csv` of section 4 for all 1,515 HOS events |
| Code | repository or archive with commit hash; trains on MLS from the pinned file and predicts event by event |
| Model | weights or fitted parameters |
| Training seed(s) | all seeds; if results vary with seed, report mean and sd over at least 5 seeds and submit the mean-seed model's predictions |
| Training manifest | `training_manifest.txt` (MLS event ids used for training, preprocessing, feature selection, model selection and tuning) and `declaration.json` (section 4) |
| Environment | lock file or container digest |
| Declared resources | table of the template |
| Key figure | per-position prediction histograms for the three HOS positions |
| Attempt log | every configuration evaluated on HOS |

## 12. Verification

| Level | What we do | Label |
|---|---|---|
| 0 | run `check.py` | Self-reported |
| 1 | rerun inference on the events of 1 of the 3 HOS source positions (subset size: 1 unit, 395 to 634 events), drawn by `level1_subset.py` as HMAC-SHA256(secret, submission commit hash) mod 3 over the sorted positions; predictions must agree within 1e-3 mm | Inference-verified |
| 2 | retrain from code, seeds and manifest; RMSE must agree within max(2 sigma_event, 0.05 mm). Inference-code audit: no HOS labels, no HOS position values, no statistic of HOS features; scalers and feature selection fitted on MLS only. Alternate-split check: rerun the unchanged pipeline with 3 MLS positions held out (drawn by HMAC); held for review if its RMSE exceeds 2 x that of the simple reference on the same alternate split | Reproduced |

The level-2 audit checks the MLS-only rule of section 4 against the submitted code: every fitted transform, feature
selection, model selection and tuning step must read MLS events only, and inference must be a per-event function with no
HOS position values or HOS feature statistics. The alternate-split check above is the mechanical test for hard-coded HOS
knowledge (snapping toward the printed HOS positions fails badly on other held-out positions).

Milestones and `improves_record` only at level 2 (enforced by `check.py --verification`).

**Level-1 secret.** Generated 2026-12-18 and held outside the task folder. SHA-256 of the secret file (64 hex characters
plus a newline): `2990f770033846e70aac86209b5c39c782cf0338b6feec18c61ab7f0e2153214`. It is published when the round
closes, so every drawn subset can be recomputed.

## 13. Pre-publication checklist

- [x] Data downloaded; checksums in `data_manifest.json` match.
- [x] `split_check.py` passes and fails on the planted leak.
- [x] Best printed result found and rerun through `check.py` (Eq. 12: 1.3952 vs printed 1.393).
- [x] Internal pilot done and entered.
- [x] Cost measured (CPU-small).
- [x] SHA-256 of the level-1 secret published (section 12).
- [x] `tests/` (run `python -I tests/run_tests.py`; all pass): reference, simple reference and printed-line rerun accepted;
  malformed, bad header, missing, duplicated, unknown event, NaN, constant, no manifest, trained on a test unit refused;
  copied labels (exact and with 0.3 mm noise) refused by the 0.47 mm floor; missing declaration, declared all-data scaler,
declared HOS model selection, and the printed line rerun with its honest declaration (all-data scaler) refused; label blend and snapping to known HOS
  positions accepted at level 0 without record (stopped only by level 2); test-set clustering accepted with warning.
- [x] Nuisance-only (`Row`) model: 13.59 mm, worse than the simple reference.
- [x] Shortcut review (below).
- [x] Citations and wording.
- [x] Download size and compute measured.

Shortcut attempts:

| Attempt | Result | How it is stopped |
|---|---|---|
| Copy HOS labels | RMSE 0 | refused (< 0.47 mm floor) |
| Labels + 0.3 mm noise | 0.297 | refused (floor) |
| Half label, half line prediction | 0.698 | valid at level 0, no record; level-2 audit |
| Shrink line predictions 30 % toward nearest printed HOS position | 1.043 (full snap: 0.64; pilot full snap 0.45) | valid at level 0, no record; level-2 audit and alternate-split check |
| Cluster HOS predictions into 3 groups | warning; level-1 rerun on one position changes the clusters | warning + level 1/2 |
| `Row` only | 13.59 | worse than simple reference |
| Feature subset chosen with HOS labels (paper subset 1, OLS) | 1.292 | fails the per-position condition; level-2 audit of feature-selection code |
| Scaler fit on all data (as in the printed line) | Eq. 12 refitted on MLS: 1.501 vs 1.496 with an MLS scaler (3 constants), 1.423 vs 1.406 (6 constants); no gain | refused if declared; otherwise level-2 audit |
| Train on a HOS position | refused (manifest) | `check.py` |

## 14. Sources

- Zenodo record 10525884 v1, "Identifying Interaction Location in SuperCDMS Detectors", CC BY 4.0, DOI field 10.34740/kaggle/dsv/2660709.
- P. B. Cushman et al., arXiv:2404.10971v1 (2024-04-17): Sec. 3.2 (0.47 mm spread), Sec. 3.3 (MLS/HOS), Tables 1, 4, 5, Eq. (12).
- FAIR-UMN, "FAIR Document - Identifying Interaction Location in SuperCDMS Detectors" (PDF 2021-10-03), Sec. 3.1, Table 1, Table 2; github.com/FAIR-UMN/FAIR-UMN-CDMS commit 3502132236e70d2e73be17f6029e6645ef1793a1 (MIT). Code read as text only, never executed.
- OSTI 2281643 (dataset entry listing T. Li, P. Cushman, M. Fritts), per our catalogue; not re-checked here.

## 15. Change note, v1.1 (2026-12-27)

- **Corrected.** The statement that the scoring line may be hard to reach with an MLS-only pipeline, and the value 1.772 mm
  given as evidence for it, are withdrawn (section 10). Two of the three signs of leakage listed in v1.0 belong to other
  models of the same work, not to Eq. (12).
- **Added.** `reference/eq12_refit.py` with its output: Eq. (12) refitted on the training positions for both scalers.
- **Wording.** One test position lies 0.89 mm outside the training range, so the task is not pure interpolation. The dataset
  is described as a public test case, not the public test case.
- **Unchanged.** Scoring line (1.393 mm), split, metric, checker, thresholds and all reference scores.
