# Weakly supervised resonance search on the LHC Olympics 2020 R&D dataset at low signal injection (N_sig = 500)

## 1. Summary

| Field | Value |
|---|---|
| Task id | `lhco-weak-supervision` |
| Title | Find a hidden dijet resonance without signal labels at S/B ≈ 0.3 % in the signal region (CATHODE protocol, 500 injected signal events) |
| Field | collider phenomenology, model-agnostic searches for new physics (resonant anomaly detection) |
| Kind | `classification` (weakly supervised / unsupervised; label-free training) |
| Data origin | released simulation (LHC Olympics 2020 R&D dataset and the additional QCD sample, used as released; no new events are generated) |
| Proposer(s) | Yue Ma &#124; Halıcıoğlu Data Science Institute, University of California San Diego &#124; &#124; yuema137 &#124; proposer |
| Version | 1.1, 2026-12-20 (scoring line raised to 16.0; published values re-read from the vector figure data, #3306 review) |

## 2. Statement

A heavy particle W' (3.5 TeV) decays to two lighter particles X (500 GeV) and Y (100 GeV), each of which decays to a
pair of quarks and appears as one wide jet with two-prong substructure. About 380 such events are hidden among
about 120,000 ordinary QCD dijet events with dijet mass between 3.3 and 3.7 TeV. The task is to build, without
using any signal labels or a signal model, a score that selects the hidden events. Training may use only the
unlabeled events, in particular a comparison of the signal region with the neighbouring dijet-mass sidebands. The
score is judged by how much it raises the statistical significance of the excess (significance improvement
εS/√εB) on a separate labelled test sample. The task follows the CATHODE benchmark protocol (arXiv:2109.00546): same signal region, features and test-set
construction, and the same convention of counting signal events in the full sample. Only the injected amount is
lower:
- 500 signal events are injected into the full sample, about 380 of them in the signal region;
- this gives S/B ≈ 0.31 % and S/√B ≈ 1.1.

**Why it matters.** Searches at the LHC that are not tuned to a specific model rely on methods of this kind
(CWoLa hunting, CATHODE and their successors are used or being adapted in ATLAS and CMS dijet searches). A signal
at the 1σ level stays invisible to a plain bump hunt. A method that raises it by a factor of about 15, without
knowing what to look for, turns it into a 5σ-scale excess. That extends discovery reach to new physics no dedicated
search targets.

**Why 500 and not 1000.** At the standard CATHODE point (1000 injected), published methods are already at the
idealized limit:
- CATHODE has max SIC 14, printed;
- R-ANODE reports that it outperforms the idealized detector (section 10);
- on this split, our CATHODE reimplementation reaches 14.38 against an idealized detector of 14.60.

At 500 injected the published label-free results spread widely, from about 3 to about 15 (all read from figures),
and our own label-free references reach only 2.4–7.0. The scoring line (section 10) is set at 16.0, clearly above
the upper edge of every published label-free result at this injection (15.29, including the published 16–84 %
band), so a record means doing reliably better than the best published runs. The 1000-event point is kept as context.

## 3. Data

| Field | Value |
|---|---|
| Source | Zenodo |
| Record and version | R&D dataset: [10.5281/zenodo.6466204](https://zenodo.org/records/6466204), version v5 (concept DOI 10.5281/zenodo.2629072; the feature file is byte-identical in v4, 10.5281/zenodo.4536377). Additional QCD: [10.5281/zenodo.8370758](https://zenodo.org/records/8370758), version v2 |
| Files used | `events_anomalydetection_v2.features.h5` (74,315,238 B) and `events_anomalydetection_qcd_extra_inneronly_features.h5` (38,554,784 B); MD5 from Zenodo and SHA-256 in `data_manifest.json` |
| Size to download | 0.113 GB (measured) |
| License | CC-BY-4.0 (both records) |
| Required citations | Dataset DOIs above; G. Kasieczka, B. Nachman, D. Shih et al., "The LHC Olympics 2020", Rep. Prog. Phys. 84 (2021) 124201, arXiv:2101.08320; for the additional QCD sample and the protocol, A. Hallin et al., "Classifying anomalies through outer density estimation" (CATHODE), Phys. Rev. D 106 (2022) 055006, arXiv:2109.00546 |
| How results may be described | "on the LHC Olympics 2020 R&D simulated dataset (Pythia 8 + Delphes 3.4.1)". These are simulated events, not collision data: never "an LHC measurement" or "a search in ATLAS/CMS data". Neither record states further terms beyond CC-BY-4.0 attribution |
| Download command | `curl -L -C - -O "https://zenodo.org/records/6466204/files/events_anomalydetection_v2.features.h5?download=1"` and `curl -L -C - -O "https://zenodo.org/records/8370758/files/events_anomalydetection_qcd_extra_inneronly_features.h5?download=1"`, then verify against `data_manifest.json` |
| Reference reader | `reference/lhco_reader.py` (features), `make_split.py`, `make_samples.py` (training and test samples) |

The R&D feature file has 1,100,000 rows: 1,000,000 QCD and 100,000 signal events, with a truth column `label`. The
additional QCD file has 612,858 QCD events, all with 3.3 < mjj < 3.7 TeV and no labels; all of them are background.

Section 3a (new simulation) does not apply: no events are generated. The injected signal subsets are drawn from the
released signal events (resampling).

## 4. Inputs and outputs

### Allowed inputs

The task's training samples are produced by `make_samples.py train --nsig 500 --draw K` (K = 0..4) and
`make_samples.py train --nsig 0 --draw 0` (zero-injection control). Each sample holds all 1,000,000 R&D background
events plus the injected signal events, shuffled, with no labels and no row identifiers:

| Field | Shape and units | Notes |
|---|---|---|
| `mjj` | float32[N], TeV | dijet invariant mass. May be used to define the SR/sidebands, to condition density models, and inside a likelihood-ratio score that models the background mass dependence (as ANODE and R-ANODE do). `check.py` warns when a score correlates with mjj in the test background (section 8) |
| `mj1` | float32[N], TeV | mass of the lighter of the two leading R = 1 jets |
| `dmj` | float32[N], TeV | mass of the heavier minus the lighter jet |
| `tau21_j1`, `tau21_j2` | float32[N] | N-subjettiness ratio τ2/τ1 of the lighter and the heavier jet |

The test features (`make_samples.py test`) are the same five columns for the 360,000 test events, keyed by
`event_id`. A submission scores the test events with each trained model.

These are the CATHODE baseline features (arXiv:2109.00546). Extending the feature set, for example to other
substructure variables, is a different task and not scored here.

### Forbidden inputs

| Field | Why forbidden |
|---|---|
| `label` column of the R&D file, and any information derived from it (which rows are signal, signal-only files, the `injection_pool`/`test_signal`/`reserved_*` lists of `split.json` used to select events) | it is the truth |
| the additional QCD file (8370758), the 2026 extended QCD samples (10.5281/zenodo.22685072), and any other background-only sample | a pure background template turns the task into the idealized anomaly detector |
| any signal sample (R&D `Z_XY_qq(q)` files, the parametric signal grid 10.5281/zenodo.11188685, 10.5281/zenodo.18983506), any knowledge of the signal masses or prong structure, pretrained supervised taggers | signal prior; the task is model-agnostic |
| test events and test features during training or model selection | test set |
| a score that is mainly a function of mjj | it sculpts the background into a bump. A score built on mjj alone gives max SIC 1.01 (section 13) and is useless. Such scores are flagged by the mjj-correlation warning; they are not refused automatically |

### Output

`predictions.csv`, exactly one row per test event:

| Column | Type | Meaning |
|---|---|---|
| `event_id` | string | `rnd:<row>` or `extra:<row>`, from `split.json` |
| `score_d0` ... `score_d4` | float | score of the model trained on public draw K with N_sig = 500; higher = more signal-like |
| `score_null` | float | score of the same training procedure applied to the zero-injection sample |

## 5. Split

| Field | Value |
|---|---|
| Official split exists | no. The R&D release has no split. The pools follow the CATHODE protocol: injected signal counted in the full sample (here 500), test = 340,000 additional-QCD + 20,000 SR signal events, as in arXiv:2109.00546 Sec. IV and the 8370758 record. CATHODE's exact signal event indices are not published, so membership is defined here by a public SHA-256 rule (`make_split.py`) |
| Unit of independence | simulated event (row of a pinned file). Events are generated independently, so there are no runs or shared conditions |
| Why this unit | Pythia/Delphes events share nothing but the generator configuration |
| Train | 1,000,000 R&D background events plus N_sig signal events drawn from the `injection_pool` (49,976 signal events) |
| Validation | none fixed. Participants split their training sample themselves, without labels |
| Test | 20,000 signal events in the SR from the other half of the signal file, plus 340,000 additional-QCD events (all in the SR) |
| Reserved | 30,024 signal and 272,858 additional-QCD events. They are used only by the task's idealized and supervised references and are forbidden to submissions |
| Test labels public | **yes, in effect.** The test events are public released events with a public truth column, and `event_id` reveals the source file. Level 0 results are therefore self-reported (section 12) |

`split_check.py` asserts the pool sizes, that pools are pairwise disjoint and together cover each file exactly once,
plants a leak (a test signal event moved into the injection pool) and shows that the check then fails. It also
prints the SHA-256 of `split.json` and the code version.

**Injection draws.** Public draw K uses seed `int(SHA-256("lhco-ws-v1:draw:K")[:16], 16)` and draws N_sig events
from the injection pool without replacement, wherever they fall in mjj. About 76 % land in the SR. For level 2
(section 12) the evaluator uses seeds derived from a private secret and hides which of the six runs has zero
injection.

## 6. Ground truth

- **Source:** simulation truth (`label` column of the R&D feature file), and the fact that every event in the
  additional QCD file is background.
- **Definition:** test signal = R&D rows with `label` = 1 and 3.3 < mjj < 3.7 TeV in the test pool; test background
  = additional-QCD rows in the test pool. mjj is computed from the two jet four-vectors (`reference/lhco_reader.py`).
- **Known impurity:** none at the level of labels; the truth bit is exact. The signal events include ones where the
  W' decay products are poorly reconstructed (about 24 % of signal falls outside the SR). These are not part of the
  test signal. The QCD sample is a leading-order Pythia simulation and may differ from real QCD; that is a
  limitation of the benchmark, not label impurity.
- **Nuisance variables:** mjj. Signal and background differ in it inside the SR (signal peaks at 3.5 TeV).
  The task removes this by forbidding mjj as a score input. A score from mjj alone reaches max SIC 1.01, below the
  simple reference (2.39). Within the SR the test background (additional QCD) and the training background
  (R&D QCD) come from the same generator configuration (stated by the 8370758 record).
- **Can a model reach the truth without the physics?** Not without labels or a signal prior. The remaining
  shortcuts are label lookup in the public file and a hard-coded signal model. Level 0 cannot stop either;
  sections 12 and 13 describe how level 2 stops them.

## 7. Metric

| Field | Value |
|---|---|
| Name | `mean_max_sic_nsig500` |
| Direction | higher |
| Definition | for each public draw K = 0..4: max over score thresholds of SIC = εS/√εB on the test set, using only thresholds at which at least 25 test background events pass (relative statistical error on εB ≤ 20 %, the convention of arXiv:2309.13111 and arXiv:2312.11629; this caps SIC at about 117). The score is the mean over the five draws. CATHODE prints max SIC without stating a cut, and reports the median of 10 retrainings on one fixed injection. We use five injection draws so that the uncertainty includes the draw. Both choices are stated deviations in presentation, not in data or protocol |
| Computed on | test set, all 360,000 events in `split.json` |
| Statistical uncertainty | SE = √(SE_draw² + SE_test²): SE_draw = standard deviation over the five draws / √5 (covers injection draw and training seed); SE_test = bootstrap over test events (100 resamples, seed 12345, signal and background resampled separately) of the five-draw mean |
| Reported precision | two decimals, rounded down |

Secondary quantities, which never affect the score: background rejection 1/εB at εS = 0.2 (median over draws) and
max SIC of each draw. These are reported in the message.

## 8. Validity checks

`check.py` refuses a submission, with a stated reason and no score, when:

- [x] `predictions.csv` or `training_manifest.json` is missing, unreadable, or not in the format of section 4;
- [x] an `event_id` is missing, duplicated, or not in the test set;
- [x] any score is NaN or infinite;
- [x] any score column takes a single value;
- [x] the training manifest lists a test unit, lists any input other than the six task training samples (in
  particular the additional QCD file, the R&D file, signal files, `split.json`, test features), does not declare
  `uses_truth_labels: false`, or has `nsig` ≠ 500;
- [x] **zero-injection control:** `score_null` reaches max SIC > 3.0. Honest methods give 1.00 to 1.06 here; that is
  CWoLa, CWoLa with the Finke ensemble, the GMM pilot, the CATHODE reimplementation and the idealized detector.
  A method with signal knowledge (label lookup, pretrained supervised tagger, hard-coded mass window) keeps its SIC
  without injected signal;
- [x] **ceiling:** any draw reaches max SIC > 20, which is above every supervised result for these features
  (internal supervised reference 16.31; CATHODE Fig. 7 supervised ≈ 18.5, figure-read, context only). This catches label copying.

Warning (recorded in the message, does not refuse): `WARNING: score correlated with mjj` when the Spearman rank
correlation between any score column and mjj in the test background exceeds 0.10 in absolute value. The check needs
`samples/test_features.npz` (`make_samples.py test`); without it, the message says the check was skipped. The
references give |ρ| below 0.1; the planted case in `tests/` (score + 2 × (mjj − 3.5)/0.1) triggers the warning.

### Output of `check.py`

```json
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": 2.39, "improves_record": false, "message": "..."}
```

`level` (evidence grade) is null: this checker does not grade. `verification` is 0 for a local check. Only the
evaluator passes `--verification 1` or `--verification 2`, when it scores predictions from its own reruns
(section 12).

**Milestones and records are given only at verification level 2.** The test labels are public, so a level 0 or
level 1 result cannot be told apart from label use. At those levels `check.py` always returns `milestone: null`
and `improves_record: false`. The message states what the result would reach once reproduced at level 2. The rule
follows the review of the sibling task #2820.

## 9. Scoring

| Field | Value |
|---|---|
| Points | not assigned in this draft. Milestones, awarded only at verification level 2: `above-simple-reference` (mean − 2 SE > 2.39), `above-internal-references` (mean − 2 SE > 7.03, the best internal label-free reference, section 10), `beyond-internal-idealized` (mean − 2 SE > 13.09), `above-published-label-free` (mean − 2 SE > 15.29, the upper edge of the published band), `record` (mean − 2 SE > 16.0, the scoring line) |
| Improvement threshold | an improvement counts only if mean − 2 × SE > scoring line, with SE from section 7, and only at verification level 2 |
| Ties | differences within the threshold are ties; the earlier submission is listed first |

## 10. Baselines

All values are max SIC (εS/√εB) with the 25-event cut, at N_sig = 500 injected (≈ 380 in the SR), unless stated.

Internal numbers:
- are on this task's test set;
- are the mean ± SE over the five public draws;
- are recomputed from the saved predictions by `reference/summarize.py` (output in
  `reference/results/summary.json`).

### Published values at N_sig = 500 (none is printed as a number)

**How the values were read.** For the two papers that set the line, Hein et al. (arXiv:2511.14832) and R-ANODE
(arXiv:2312.11629v1), we read the plotted data directly from the vector PDF figures in the arXiv source files, not
from images: the y axis is calibrated by a linear fit to the tick-label positions (residual below 0.01 in SIC), each
curve is read at the plotted point, and series are identified by the legend colours. The scripts are in
`reference/figread/` (`read_series.py`, `legend.py`, `ranode.py`), and the readings are exact to about ±0.02, the
width of a plotted line. The remaining values (Benne et al., CATHODE Fig. 7, Finke et al.) were read by eye from the
figures, with an uncertainty of about ±0.4; none of them is near the line. "Label-free" means no truth labels and
no perfect background template.

| Paper, figure | Method (label-free unless noted) | Value at 500 | How read |
|---|---|---|---|
| Hein et al., arXiv:2511.14832, Fig. 4 (after hyperparameter optimization), `plots/1D_cathode_optimized.pdf` | CATHODE with HGB classifier, ARGOS (data-driven) selection | **14.69** (16–84 % band 13.84–15.29) | vector data; median of 10 runs on one fixed signal set |
| same | CATHODE-HGB, BCE (validation-loss) selection | 14.56 (band 14.22–15.00) | vector data |
| same | CATHODE-HGB, selection by test max SIC (oracle, not label-free) | 14.71 (band 14.33–15.25) | vector data |
| same | CATHODE-NN ARGOS 8.76; CATHODE-AdaBoost ARGOS 8.15; CWoLa-HGB ARGOS 4.24, BCE 2.38 | | vector data (`1D_cwola_optimized.pdf` for CWoLa) |
| same, `1D_IAD_optimized.pdf` | IAD-HGB (not label-free): ARGOS 15.21, BCE 13.90; oracle 15.79 | | vector data |
| Hein et al., Fig. 3 (architecture selection), `1D_selection_all.pdf` | CATHODE: ARGOS 14.41, BCE 14.41 (oracle 14.69); CWoLa: ARGOS 3.58, BCE 3.59 | | vector data |
| Hein et al., Fig. 2 (default NN hyperparameters, epoch selection only), `1D_epoch_selection_all.pdf` | CATHODE: ARGOS 11.55, BCE 8.54 (oracle 12.50); CWoLa: ARGOS 3.03, BCE 1.74 | | vector data |
| Benne et al., arXiv:2609.17659, Fig. 3, "Baseline" features | CATHODE ≈ 13.2; with classification domain adaptation ≈ 12.3; with regression domain adaptation ≈ 12.4; LaCATHODE ≈ 7.7 | | figure; median of 10 runs; 20 % εB cut-off stated in the text |
| Benne et al., Fig. 2 | IAD (not label-free) ≈ 14.6 | | figure |
| CATHODE, arXiv:2109.00546v3, Fig. 7 left, S/B = 0.30 % | CATHODE ≈ 5.5 (68 % band ≈ 2–12.5); CWoLa ≈ 2.6; ANODE ≈ 3.7; IAD ≈ 6.7; supervised ≈ 18.3 | | figure; median of 10 injections |
| R-ANODE, arXiv:2312.11629v1, Fig. 2 left, `figures/SIC_at_fpr_0.001.pdf` | R-ANODE (learned w): **SIC at FPR = 10⁻³: 11.16–11.20** (ideal w 11.24–11.34); IAD-BDT 8.91–8.95; ANODE 3.38–3.43; supervised 11.89 | | vector data; each method is drawn as two curves in the PDF and both values are given. This is a fixed-working-point SIC, not max SIC |
| R-ANODE, Fig. 1, `figures/SIC_curves_learned_300.pdf` and `_1000.pdf` | max SIC of R-ANODE (learned w): 9.63–11.07 at N_sig = 300; 14.87–15.55 at N_sig = 1000. IAD-BDT: 8.26–9.37 and 13.95–14.45. Supervised: 15.51–15.93 | | vector data; max of each drawn curve. Max SIC at 500 is not shown |
| **R-ANODE, estimate at N_sig = 500** | max SIC **≈ 13.4–14.3** | | our interpolation: at FPR = 10⁻³ R-ANODE (learned) covers 71 % of its rise from 300 to 1000 by N_sig = 500 (9.05 → 11.20 → 12.08); the same fraction applied to the max-SIC range gives 9.63 + 0.71 × (14.87 − 9.63) = 13.4 to 11.07 + 0.71 × (15.55 − 11.07) = 14.3. An estimate, not a reading |
| Finke et al., arXiv:2309.13111v1, Fig. 4 | IAD-BDT (not label-free) at ≈ 380 SR signal events | somewhere between 2.5 and 10, steep curve, not reliable | figure. Fig. 5 prints cell values, 10–12 near S/√B ≈ 1.1, but with a template of the same size as the data |

Other papers on this dataset use different features (ΔR in CURTAINs and FETA), a different SR and simulation
(SALAD), or a different signal count (CURTAINs: 3000). They are not comparable.

### Context at N_sig = 1000 (standard CATHODE point)

- **Printed values.**
  - CATHODE max SIC 14, CWoLa 11, ANODE 6.5 (arXiv:2109.00546v3, Sec. IV A and Conclusions).
  - BDT IAD 15, with supervised "about 2" higher (arXiv:2309.13111v1, Sec. IV A).
- **Strongest published label-free result: R-ANODE** (Das, Kasieczka, Shih, arXiv:2312.11629v1).
  - Abstract: "R-Anode is able to outperform all classifier-based, weakly-supervised approaches".
  - Introduction: "it even surpasses the performance of the Idealized Anomaly Detector (IAD), which sets an upper
    bound to classifier-based approaches".
  - Fig. 1 caption: "R-Anode with a learnable w almost saturates the performance of an idealized R-Anode where w is
    fixed to its true value during training. Both these methods outperform the IAD and Anode."
  - Reading Fig. 1 left (N_sig = 1000), R-ANODE (learned w) peaks at about 14.7 and IAD-BDT at about 13.9, against
    supervised about 15.8. Figure reading ±0.4; no number is printed.
  - Caveats stated in the paper:
    - p_bg(m) in the SR is taken from the data mass histogram.
    - Trainings with w collapsed to about 0 are removed by a by-eye cut.
- **Internal on this split** (5 draws):
  - CWoLa 11.46 ± 1.00;
  - CWoLa with Finke settings 14.26 ± 0.36;
  - CATHODE reimplementation 14.38 ± 0.47;
  - idealized detector 14.60 ± 0.26;
  - supervised 16.31 ± 0.09.

### Internal references at N_sig = 500

| Baseline | Value | Source |
|---|---|---|
| Simple reference: CWoLa hunting | 2.39 ± 0.11 | `methods.cwola` (5 HGB, sidebands [3.1,3.3]∪[3.7,3.9] TeV) |
| CWoLa with arXiv:2309.13111 classifier settings | 2.62 ± 0.10 | `LHCO_HGB=finke`, N = 50 |
| GMM-CATHODE pilot | 2.83 ± 0.11 | `methods.gmmcath` |
| **CATHODE reimplementation (best internal label-free)** | **7.03 ± 1.61** (draws 3.87, 4.78, 11.47, 10.37, 4.66; null 1.00) | `cathode_flow.py` + `methods.cathode`. Deviations: 20 flow epochs at batch 1024, lr 3e-4; no BatchNorm; HGB-50 classifier |
| R-ANODE reimplementation (attempt) | **failed: 1.00** on draws 0 and 1; draws 2–4 not run | `reference/ranode.py`, from the paper text. Learned w drifted to 1–2.5 % against a true 0.31 %, and the signal flow modelled background mismodelling instead of the signal. A faithful version (100-epoch background flow, RQS signal flow, 300 epochs, 20 splits) did not fit the CPU budget. About 38 min per draw on this shared machine |
| Idealized detector (not label-free) | 13.09 ± 0.25 | `methods.iad`, arXiv:2309.13111 settings |
| Supervised (upper reference) | 16.46 (one run) | `methods.supervised` |

Our CATHODE reimplementation is far below the published CATHODE-HGB value (≈ 14.6). The likely reasons are an
undertrained density estimator (20 instead of 100 epochs) and no hyperparameter optimization. The draw-to-draw
spread is large (3.9–11.5), as in the CATHODE Fig. 7 band.

### Scoring line

| Field | Value |
|---|---|
| Freeze date | 2026-12-18 |
| Scoring line | **16.0** (v1.1; was 15.0) |
| Why 16.0 | The highest published label-free value at this injection is CATHODE-HGB with label-free ARGOS selection, 14.69, with a 16–84 % band up to 15.29 (Hein et al., Fig. 4, vector data). Our estimate for R-ANODE at this injection is 13.4–14.3 (table above). The line is 0.7 above the upper edge of the published band (15.29) and 1.7 above the upper end of the R-ANODE estimate, so it is not met or plausibly met by any published label-free method. It is also above the published idealized detector with label-free selection (IAD-HGB ARGOS 15.21) and with oracle selection (15.79). It stays below our internal supervised reference (16.46), so it is reachable in principle. Caveat: the published values use their own test sets and SIC conventions; our test set and the 25-event cut are those of section 7 |
| What a record means | a label-free method whose five-draw mean minus 2 SE exceeds 16.0, reproduced at verification level 2 |
| Cost to retrain the references | CWoLa: about 2 min for 5 draws (4 threads). CATHODE reimplementation: 7–15 min per draw (2 threads, shared machine), 0.6 GB. Idealized detector (Finke settings): about 0.5–4 min per draw. Class CPU-small |

## 11. Submission

| Item | Requirement |
|---|---|
| Predictions | `predictions.csv` of section 4 |
| Code | repository or archive and commit hash. It must contain one entry point `train(X_train) -> model` and `score(model, X_test) -> scores`, which take the arrays of `make_samples.py` and nothing else (no file or network access); this is what level 2 reruns |
| Model | trained weights for the six runs |
| Training seed(s) | every seed used |
| Training manifest | `training_manifest.json`: `{"nsig": 500, "uses_truth_labels": false, "training_inputs": [the six sample files], "external_data": [], "training_units": [], "seeds": [...]}` |
| Environment | lock file or container digest |
| Declared resources | the table below |
| Key figure | SIC curves of the five draws and of the null run |
| Attempt log | every configuration evaluated on the test set, not only the best |

| | Inference (full test set) | Training (final model) |
|---|---|---|
| Hardware | | |
| Peak memory | | |
| Disk | | |
| Wall time | | |
| Network needed | no (required) | no (required) |

## 12. Verification

| Level | What we do | Applies to | Label on the website |
|---|---|---|---|
| 0 | run `check.py` on the submitted predictions | every submission | Self-reported |
| 1 | rerun the submitted `score` with the submitted models on a drawn subset of 10 % of the test units (36,000 of the 360,000 test events, drawn as below); per-event scores must agree within 1e-4 relative, or the subset's max SIC within 0.1 | every submission | Inference-verified |
| 2 | **private-injection retraining**: in the sandbox, the evaluator builds six training samples with `make_samples.py --seed-hex` from seeds HMAC-SHA256(secret, commit ‖ K), five with N_sig = 500 and one with N_sig = 0, in an order known only to the evaluator. It runs the submitted `train` and `score` on each. The six result columns must pass `check.py`, including the null control, and the mean max SIC must agree with the self-reported one within 2 SE | every milestone and record; an inference-code audit is part of it | Reproduced |

Milestones and records are given only at level 2: private-injection retraining plus an audit of the training and
inference code. Levels 0 and 1 are listed as scores only.

**Drawing the level 1 subset.** Each submission's subset is the 10 % of test units (36,000 events) with the smallest
HMAC-SHA256(secret, commit ‖ event_id). The secret is a 64-character lowercase hex string, held outside the task
folder. Its SHA-256, computed over the ASCII string without a newline, is published now:

`bc8d90ce5bfebe71da330f36bb85e74395850b072e67e7dfa028fad901f0dafa`

The secret is published when the round closes, so anyone can recompute every subset. The level 2 injection seeds are
derived from the same secret.

**What level 2 can and cannot enforce.** The test labels are public, and a fully hidden test set cannot be built
from public data: every event can be looked up in the public file. Drawing the injected events with a private seed
hides which events are injected only from code that cannot read the public files. Level 2 therefore relies on four
conditions:
- the sandbox has no network and mounts only the unlabeled sample arrays, without the R&D file;
- the submitted code is reviewed for embedded data, such as event tables or signal templates. The code archive must
  be under 1 MB excluding the declared environment;
- the zero-injection run sits at a private position, so code cannot behave differently when no signal is injected
  unless it detects the signal from the data itself;
- the private draw changes which signal events are present.

What stays self-reported:
- That no truth was used during method development. Hyperparameters tuned on labelled public data are an implicit
  signal prior. The attempt log is the only record of this.

**A hard-coded known signal cannot be excluded by verification.** The signal of this benchmark is public: W' at
3.5 TeV, X at 500 GeV and Y at 100 GeV, two-prong jets. Consider code that searches for exactly this, for example
a window near mj1 ≈ 0.1 TeV and Δmj ≈ 0.4 TeV with low τ21, and returns a neutral score when the data show no excess
there. It passes the null control and level 2 retraining, because its behaviour depends only on the training data.
No check in this task detects it. It is left to the code review that is part of level 2, which rejects code
containing signal-specific constants, templates or pretrained weights.

**Possible later variant, not adopted.** The parametric signal grid 10.5281/zenodo.11188685 (CC-BY-4.0, 2 × 144
(mX, mY) points from 50 to 600 GeV, about 100k events each, same simulation settings) would allow a hidden mass
point:
- the evaluator draws (mX, mY) with the private secret and injects signal from that point at level 2;
- a method tuned to the R&D masses would then lose its advantage;
- the grid files are public, so a method could still carry a prior over the whole grid, and the grid stores
  N-subjettiness with a different normalization (ratios agree, per the record);
- the published numbers all use the R&D point, so scores would no longer be comparable with the literature.

**Running submitted code.** Untrusted; evaluator sandbox: no network, 4 CPU cores, 16 GB memory, 3 h for the six
trainings.

**Resource classes.** As in the template; the references are CPU-small.

## 13. Pre-publication checklist (for the proposer)

- [x] Data downloaded from the public entry; MD5 matches Zenodo; SHA-256 in `data_manifest.json`.
- [x] `split_check.py` passes, and fails on the planted leak.
- [x] Every published value at N_sig = 500 collected. All are figure readings: those that set the line are read from
  the vector figure data (`reference/figread/`), the others by eye with a reading uncertainty. No public predictions exist on this split, so none was rerun through `check.py`.
  CATHODE was reimplemented (7.03 ± 1.61). An R-ANODE reimplementation was attempted and failed (section 10).
- [x] Scoring line set clearly above every published label-free value and band (16.0), with the reasoning in section 10.
- [x] Cost to retrain the references measured; CPU-small.
- [x] SHA-256 of the level 1 secret published (section 12). The secret is held outside the task folder.
- [x] `tests/` cases handled by `check.py` (`python -I tests/run_tests.py`, 22 cases):
  - [x] reference submission accepted with expected score;
  - [x] malformed file, missing event, duplicated event, unknown event refused;
  - [x] constant scores refused;
  - [x] predictions copied from the truth refused (ceiling and null control). A partial copy under the ceiling is
    accepted at level 0 without milestone or record;
  - [x] a model trained on a test unit refused (manifest check);
  - [x] a score correlated with mjj gets the warning.
- [x] Nuisance-only test: a score from mjj alone gives max SIC 1.01, below the simple reference (2.39).
- [x] Shortcut review (REPORT): label copy, partial label copy, supervised prior, supervised prior with an honest
  null column, mjj-only, mjj-correlated, constant output, forbidden template. Level 0 cannot stop some of these;
  they get no milestone and are left to level 2. A hard-coded known signal is left to code review (section 12).
- [x] Citations and wording follow the records' terms.
- [x] Download size and compute measured.

## 14. Sources

- LHC Olympics 2020 R&D dataset, Zenodo 10.5281/zenodo.6466204 (v5), concept 10.5281/zenodo.2629072, CC-BY-4.0.
- Additional QCD background events for LHCO2020 R&D (signal region only), Zenodo 10.5281/zenodo.8370758 (v2), CC-BY-4.0.
- G. Kasieczka, B. Nachman, D. Shih et al., "The LHC Olympics 2020", arXiv:2101.08320.
- A. Hallin et al., CATHODE, arXiv:2109.00546v3.
- J. H. Collins, K. Howe, B. Nachman, CWoLa hunting, arXiv:1805.02664 / 1902.02634.
- T. Finke et al., "Back to the roots: tree-based algorithms for weakly supervised anomaly detection", arXiv:2309.13111v1.
- R. Das, G. Kasieczka, D. Shih, "Residual ANODE" (R-ANODE), arXiv:2312.11629v1.
- M. Hein et al., "How to pick the best anomaly detector?", arXiv:2511.14832.
- V. Benne, M. Hein, M. Krämer, H. Reyes-González, P. Soldin, C. Wiebusch, "Domain Adaptation against Background
  Sculpting in Anomaly Detection at the LHC", arXiv:2609.17659v1 (15 Sep 2026). Checked on the arXiv abstract page
  and in the PDF. It uses the same 340k + 20k test construction and the 20 % εB cut-off; its max SIC values are
  given only in figures.
- Related public records not used here: extended signal grid 10.5281/zenodo.11188685; extended QCD 10.5281/zenodo.22685072;
  additional signal models 10.5281/zenodo.18983506.
