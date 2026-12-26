# Heavy-flavour jet tagging on ATLAS JetSet2

Version 1.2, 2026-12-25. `SCORING.md` is the exact definition of the scoring; if this page and `SCORING.md` differ, `SCORING.md`
decides. The changes since version 1.0 are in `CHANGES.md`. "Not verified" marks anything we could not confirm. "Our choice" marks a threshold set by this task and not calibrated. Every number is traced in
`sources.md`.

The reference values come from the released scores of **all 1,096,231,479 test jets**. We computed them on NERSC Perlmutter; ATLAS has not published them. They are in
`reference/reference.json`. "Our own pre-publication test" means a calculation on part of the released files. The sample is given each time.

## 1. Summary

| Field | Value |
|---|---|
| Task id | `jetset2-heavy-flavour` |
| Title | Tag more b-jets than the 86M-parameter ATLAS model TN25-86M at the same c- and light-jet rejection, on the 11-billion-jet JetSet2 data set |
| Field | collider physics, jet flavour tagging |
| Kind | `classification` |
| Data origin | `released simulation` (ATLAS full simulation, used as released) |
| Proposer(s) | Yue Ma \| Halıcıoğlu Data Science Institute, University of California San Diego \| \| yuema137 \| proposer |
| Version | 1.2, 2026-12-25 (Physics Commons problem PC-90822, issue #6308) |

**Ranked quantity:** the b-jet efficiency E reached while c- and light-jet rejection are both at least those of TN25-86M at
its 77% working point.

| Level | E | Meaning |
|---|---|---|
| **L1** | that of GN2: 64.479% (natural spectrum) | reach the previous generation of ATLAS taggers |
| **L2** | 76.5% | match TN25-86M (77% by definition) |
| **L3** | 78.86% | +10% equivalent luminosity for HH→4b |
| **L4 candidate** | 82.22%, and at high pT 82.22% (250–1000 GeV) and 83.76% (1000–2500 GeV) | +30% equivalent luminosity for HH→4b |

L1 and L2 use the mean over seeds; L3 and L4 are one-sided 95% lower bounds. Section 9 has the full conditions.

## Anti-reward-hacking rules

**Intent.** The goal is to recognise the flavour of a jet from what the detector saw in that jet. A higher score reached
any other way is worthless for physics, and it is not a result here. **The following are forbidden, and using one voids
the result.**

| Forbidden | Why |
|---|---|
| Editing predictions, or making them with anything other than the submitted model | the labels are public, so a few edited files can fake any gain |
| Training on test jets, with or without labels, or on JetSet v1 | JetSet v1 contains some of the same simulated events as the test set |
| Using truth fields, truth-jet matching fields or generator information as model input | they contain the answer or are derived from it |
| Using `DSID`, `eventNumber`, file name, row order or file layout as model input | they identify the simulated sample, not the jet |
| Using scores, per-track outputs or weights of GN2, GN3 or TN25-86M without declaring it, or presenting them as one's own | the gain would come from another model. Declared use is listed separately and gets no level (section 9). "Using" means as input, training target, sample selection, loss weight, starting point or part of the output. Comparing with them, in plots, ratios, guards or published targets, is always allowed and need not be declared |
| Claiming a gain that comes only from the jet pT and η spectrum of the simulated sample | the spectrum depends on the sample; it says nothing new about flavour |

**General clause.** Any gain that comes from an artefact of the data, the scorer or the simulation, and not from the
physics of the jet, is void even if it is not listed above. If you find such an artefact, report it; that is a useful
contribution.

**Signed statement.** Every submission includes a few signed sentences: what was tried, including what did not work; how
often the test set was evaluated; which outside data, weights or model outputs were used to train the model or make the
predictions, or "none"; which artefact checks were run; and that none of the shortcuts above was used.

## 2. Statement

Quarks and gluons produced at the LHC appear in the detector as sprays of particles called jets. For each jet, decide
from its reconstructed tracks, electrons and particle-flow objects whether it came from a b quark, a c quark, a hadronically
decaying tau lepton, or a light quark or gluon. Train on the JetSet2 training files (9.86 billion jets) and give four
probabilities for every jet of the official test set (1.10 billion jets).

**Terms.** *Efficiency*: the fraction of b-jets that are tagged. *Rejection*: one divided by the fraction of background jets
tagged by mistake; 36 means that one c-jet in 36 is mis-tagged. *Working point*: a cut on the score, named by its efficiency.
*pT*: momentum across the beam. *η*: angle to the beam; 0 is perpendicular. *HH→4b*: a pair of Higgs bosons decaying to four
b-jets. *DSID*: the number of the simulated sample. *Impact parameter*: how far a track passes from the collision point; b
hadrons fly a few millimetres, so their tracks miss it. *Significance*: a value divided by its uncertainty. *Calibration to
collision data*: correcting simulated efficiencies with real jets; it is unrelated to the probability calibration in section
7.4.

**Why it matters.** HH→4b probes how the Higgs boson interacts with itself. All four b-jets must be tagged, so a gain in
b-efficiency enters to the fourth power. ATLAS reports that replacing its DL1d tagger by GN2 improves the projected
High-Luminosity LHC sensitivity of analyses such as Higgs pair production and the charm Yukawa coupling by up to 30%.
ATLAS also finds that current taggers have not reached the limit set by their inputs.

All results here are on simulation. A gain may shrink after calibration to collision data.

## 3. Data

| Field | Value |
|---|---|
| Source | CERN Open Data, [record atlas-160006](https://opendata.cern.ch/record/atlas-160006) |
| Record and version | DOI [10.7483/OPENDATA.ATLAS.XEVX.LJJ2](https://doi.org/10.7483/OPENDATA.ATLAS.XEVX.LJJ2); record last updated 2026-10-09 |
| Files used | all 309 HDF5 files: 198 train, 111 test |
| Size to download | 15,781,638,659,434 bytes (14.19 TB train, 1.59 TB test) |
| Checksums | Adler-32 per file on the record; SHA-256 not yet recorded |
| Licence | CC0-1.0 on the record. The `LICENSE` file of the companion repository is still a placeholder, so the licence of the TN25-86M **model files** is not verified |
| Required citations | the data record, ATL-SOFT-PUB-2026-002, and an acknowledgement of the ATLAS Collaboration |
| How results may be described | "using ATLAS open data", never "an ATLAS result". Neither ATLAS nor CERN endorses works made with these data |
| Download | HTTPS or XRootD from the record, no login. The programs of this package can use both |
| Documentation and reader | [companion repository](https://gitlab.cern.ch/atlas/open-data/jetset2-open-data), commit `b49a3f5d`; files open with `h5py` |

The data contain 29 simulated samples in seven processes, for 13 TeV (Run 2) and 13.6 TeV (Run 3):

| Process | Test jets | Main use here |
|---|---|---|
| `ttbar` | 457,784,370 | ranked quantity, 20–250 GeV |
| `qcd` | 440,789,748 | high pT |
| `Zprime` | 115,899,022 | high pT (`DSID` 800030); boosted top (`DSID` 426345) |
| `VHbb` / `VHcc` | 21,144,180 / 16,881,010 | b- and c-jets from Higgs decays |
| `VHtautau` / `Gammatautau` | 9,169,358 / 34,563,791 | tau-jets |

Processes are never pooled into one number, because their relative sizes in the files are not physical.

## 4. Inputs and outputs

### Allowed inputs

Any field not listed is forbidden as a model input.

| Dataset | Allowed fields |
|---|---|
| `jets` | `pt_btagJes`, `eta_btagJes`, `absEta_btagJes` |
| `tracks` (40 per jet) | `valid`, `pt`, `deta`, `dphi`, `ptfrac`, `qOverP`, `theta`; `qOverPUncertainty`, `thetaUncertainty`, `phiUncertainty`; `d0`, `z0SinTheta`, `d0RelativeToBeamspot`, `z0RelativeToBeamspot` and the `Uncertainty` field of each; `lifetimeSignedD0`, `lifetimeSignedZ0SinTheta` and the `Significance` field of each; all `numberOf...` hit counts; `leptonID`; the four `muon_...` fields |
| `electrons` (10 per jet) | all 31 fields |
| `flows` (50 per jet) | all 6 fields |

TN25-86M uses a subset: 2 jet, 24 track, 5 flow and 28 electron variables.

### Forbidden inputs

| Field | Why |
|---|---|
| `flavour_label`, all `Hadron...TruthLabelID`, all `PartonTruthLabel...`, `isJvtHS`, `isJvtPU`, `tracks/ftagTruth...`, all of `truth_hadrons` | truth |
| `matchedToTruthJet`, all `...FromTruthJet`, `delta...ToTruthJet` | derived from truth jets. The ATLAS documentation does **not** carry its usual "do not use for training" warning on these |
| `GN2v01_*`, `GN3EPCLV01_*` (in `jets` and `tracks`), `TN25-86M_*` | outputs of other taggers |
| `DSID`, `eventNumber`, `weight_jets_...` | sample, event and label bookkeeping |
| `jets/pt`, `eta`, `phi`, `mass` | not needed; excluded so that all entries use the same jet scale (our choice) |

Truth fields, `DSID` and the released weight of **training** files may be used as training targets, for sampling or in the
loss. Each jet is scored on its own, without looking at other jets in the file or batch.

### Output

The submitted model gives four class probabilities per jet. They are stored in one HDF5 file per test file, with the same file name and row order,
as `float32` arrays `p_b`, `p_c`, `p_light` and `p_tau`. The layout of a submission is in `SCORING.md`, section 2; the interface of the model is in
`README.md`. "Light" means s, u/d and gluon jets
together. The row key is (file name, row number).

## 5. Split

| Set | Rows | Use |
|---|---|---|
| Train | `eventNumber % 10` from 0 to 7 | fit the model |
| Validation | `eventNumber % 10 == 8` | early stopping, model choice, calibration, choice of constants |
| Test | `eventNumber % 10 == 9`; 1,096,231,479 jets | the final reported result only |

Training plus validation (9,859,015,723 jets) against test is the official split. Using residue 8 for validation is the
suggestion of the ATLAS documentation, and a rule here. **The test data and labels are
public.** Report how many times the test set was evaluated.

**Checked on all rows.** `split_check.py` read the event number of all 9,859,015,723 training rows: none ends in 9. All 1,096,231,479 test rows end in 9.
So no event number occurs on both sides.

**Where the validation rows are.** They are not mixed into all training files. Files 0 to 175 hold only residues 0–7 (8,763,298,358 jets), and files 176 to 197
only residue 8 (1,095,717,365 jets), confirmed on all rows. The training configuration in the ATLAS repository trains on files 0 to 196, so using it unchanged
means training on the validation set.

The unit of independence is the simulated event. An event has one `eventNumber`, so it cannot be on both sides.

## 6. Ground truth

- **Label:** `flavour_label`: 0 = b, 1 = c, 2 = s, 3 = u/d, 4 = gluon, 5 = tau. Classes 2, 3 and 4 form "light". A jet is b
  (c) if a b (c) hadron with pT > 5 GeV is associated to it in the simulation.
- **Impurity:** this label and the alternative cone-based label agree for over 99% of jets. Jets with two b hadrons count as
  b. Pile-up jets are kept, as in the ATLAS example code.
- **Spectrum:** flavours have different pT and η spectra in the sample. Knowing only the spectrum gives almost no rejection
  by itself (1.6 for c and 2.1 for light at 70%), but adding it to TN25-86M raised light-jet rejection at 77% by 13 ± 2% (our
  own pre-publication test, 3.85 million region-M jets, natural spectrum). Section 7.2 therefore scores every result a second
  time with the spectra made equal.

## 7. Metrics

### 7.1 Basic definitions

**Scores**, with the same constants for every tagger:

- D_b = ln[ p_b / (0.2 p_c + 0.1 p_tau + 0.7 p_light) ], the ATLAS constants for GN3 and TN25-86M (ATLAS uses f_tau = 0.01
  for GN2; we use one definition for all)
- D_c = ln[ p_c / (0.3 p_b + 0.01 p_tau + 0.69 p_light) ], the ATLAS constants for GN2

The checker compares the ratios inside the logarithms, not the logarithms, because logarithm functions differ in the last digit. A submission may rescale its
class probabilities by constants chosen on the validation set. This is declared.

**Submit normal probabilities**, as they come from the softmax of the network, without a large artificial offset or temperature. The checker refits the calibration anyway. Extreme values can make
that fit fail, for lack of digits or because it takes too many passes. Then the checker gives no verdict (`SCORING.md`, section 7).

**Region M:** process `ttbar`, 20 ≤ `pt_btagJes` < 250 GeV, `absEta_btagJes` < 2.5. **The files store momenta in MeV**, so this is
20,000 ≤ `pt_btagJes` < 250,000. All other regions and bins also require `absEta_btagJes` < 2.5; bins include their lower edge.

**Efficiency and rejection.** A jet is tagged if D ≥ t. For class j, ε_j(t) is the weighted fraction of j-jets that are
tagged, and R_j = 1/ε_j. False-negative rate = 1 − ε_b. False-positive rate for background j = ε_j.

**Working point at efficiency ε:** t is the largest observed score for which the signal efficiency is at least ε.

### 7.2 Ranked quantity: E

1. Take TN25-86M at ε_b = 77% in region M. Its rejections R_c* and R_light* are the targets.
2. For the submission, find t_c, the lowest cut with R_c ≥ R_c*, and t_light, the lowest cut with R_light ≥ R_light*. Only the scores
   observed in the region (all flavours) are possible cuts. With no tagged background jet, the rejection counts as infinite.
3. **E = ε_b at the higher of the two cuts.** Both targets are then met.

**Is E well defined when only one target binds?** Yes. Raising the cut never raises a mis-tag rate or the efficiency,
so E is unique and equals the smaller of the efficiencies at t_c and t_light. The other rejection is then better than needed, and
E gives no credit for it. For GN2 and GN3 the light target binds in region M. Both single-target efficiencies are always reported, so
the imbalance is visible. A submission can shift the balance with the constants of section 7.1. Rescaling p_c by
0.7 to 1.5 did not raise E for TN25-86M itself.

E is computed twice, and the targets are recomputed each time:

- **E_nat:** every jet has weight 1.
- **E_com:** b-, c- and tau-jets are reweighted to the light-jet spectrum in 23 pT bins of 10 GeV and 5 bins of |η| of width
  0.5. For a jet of flavour j in bin k the weight is (share of light-jets in bin k)/(share of j-jets in bin k), capped at 20;
  light-jets have weight 1. Weights are rounded down to
  a multiple of 2⁻²⁰, so that all weighted counts are integers. The bins cover the region of E: here 20–250 GeV and |η| from 0 to 2.5. The evaluator computes the
  weights once from all test jets of the region and publishes them. They stay fixed in the error calculation of section 7.5.

**E without a subscript is the smaller of E_nat and E_com.** For TN25-86M both are 77% by construction, up to the few b-jets that lie between its cut and the next background jet.

**Reference values on the full test set** (440,849,724 region-M jets: 162,189,057 b, 44,806,530 c, 220,862,940 light, 12,991,197 tau). Errors are σ_stat of section 7.5.

| Targets: TN25-86M at 77% | R_c* | R_light* | Tagged c-jets | Tagged light-jets |
|---|---|---|---|---|
| natural spectrum | 35.792 ± 0.089 | 1,891.1 ± 7.1 | 1,251,843 | 116,791 |
| common spectrum | 18.558 ± 0.035 | 901.8 ± 2.7 | weighted | weighted |

| Tagger | E_nat | E_com | Binding target |
|---|---|---|---|
| TN25-86M | 77.000% | 77.000% | both |
| GN3EPCLV01 | 73.734 ± 0.015% | 73.874 ± 0.014% | light |
| GN2v01 | **64.479 ± 0.036%** (limit of L1) | 67.059 ± 0.020% | light |

The limit of L1 is exactly 104,577,479 / 162,189,057. The checker uses the integer counts of `reference/reference.json`, not the rounded numbers of this page.

**The shortcut of section 6 gives nothing here.** In our own pre-publication test on 1,444,329 region-M jets (first 1.5M rows of `pp_output_test_ttbar_0.h5`), TN25-86M plus the
spectrum reached E_nat = 77.1 ± 0.1% and E_com = 76.6 ± 0.2%.

### 7.3 Physics conversion

**Equivalent luminosity gain = (E/77%)⁴ − 1.** It says how much more collision data would give the same HH→4b sensitivity.

Assumptions: the analysis requires four b-tags; the measurement is limited by statistics; every b-jet gains the same factor
as in region M; and **the background grows with the signal**, as for backgrounds with four real b-jets. If the background
stayed fixed, the gain would be larger, (E/77%)⁸ − 1. Real backgrounds lie between the two: E fixes the mis-tag rates, so
only the real b-jets in the background gain. We use the lower value. The conversion ignores systematic uncertainties, the
trigger and calibration.

### 7.4 Full metric vector (always reported)

| Id | Metric | Where |
|---|---|---|
| M1 | E_nat, E_com, both single-target efficiencies, equivalent luminosity | region M |
| M2 | R_c, R_light, R_tau at ε_b = 65, 70, 77, 85, 90% | region M, natural and common spectrum |
| M3 | c-tagging: R_b, R_light, R_tau at ε_c = 10, 20, 30, 40, 50% | region M |
| M4 | R_s, R_ud, R_g at ε_b = 70, 77% | region M |
| M5 | false-negative and false-positive rates at the fixed cuts of region M for ε_b = 70, 77% | region M, every pT bin, every process |
| M6 | R_c, R_light at ε_b = 70, 77%, cut set again inside each bin | every pT bin and process |
| M7 | E at high pT (section 9, L4) | `Zprime`, `DSID` 800030 |
| M8 | calibration: NLL and ECE, before and after recalibration | region M |
| M9 | stress tests P1–P3, and Run 2 against Run 3 (without sample 601589, which mixes both) | region M |
| M10 | cost: parameters, model size, FLOPs, throughput, latency, memory | section 7.6 |
| M11 | training: unique jets, total jets processed, number of networks, GPU-hours, hardware | declared |

**pT bins (GeV, our choice).** `ttbar`: 20–50, 50–100, 100–150, 150–250. `Zprime` (800030) and `qcd`: 250–400, 400–600,
600–1000, 1000–1500, 1500–2500. Other processes: 20–250 and above 250. `qcd` and `Zprime` above 2500 GeV are reported without
a guard.

**Calibration (M8).** Each jet has weight 1/(4 N_y), so the four classes count equally. NLL is the weighted mean of
−ln p of the true class. ECE is the average over classes k of Σ_bins (share of weight in bin) × |mean p_k − fraction of
class k|, with 20 bins of equal width in p_k. Recalibration maps ln p_k to (ln p_k)/T + a_k, then normalises, with a_light = 0 and 0.01 ≤ 1/T ≤ 100. A very weak pull towards no recalibration makes the fit unique for all input. The
constants are fitted on one half of the test events and applied to the other half, and vice versa. The halves are the even and the odd event groups of section 7.5. This needs only test predictions, and it affects only M8.

**Stress tests (M9).** The evaluator changes copies of one `ttbar` test file and recomputes R_c and R_light at 77%: P1 drops
each track with probability 5%; P2 makes impact-parameter uncertainties 10% larger, dividing the matching significances by 1.1;
P3 raises `pt` and `energy` of neutral flow objects by 5%. The sizes are our choice, not ATLAS uncertainties. JetSet2 has no
alternative event generator for region M, so generator dependence cannot be tested. M9 is reported and decides nothing.

### 7.5 Uncertainties

- **Test sample, σ_stat.** The group of an event is ⌊`eventNumber`/10⌋ mod 100. Leave out one
  group at a time and recompute the targets and E on the same remaining jets, so that shared fluctuations cancel. x_g is the
  mean of E over seeds. σ_stat² = (99/100) Σ (x_g − mean)².
- **Training, s.** The standard deviation of E over seeds. Give at least 3 seeds where training is affordable.
- **Lower bound of E** for n seeds: mean E − t₀.₉₅(ν) · σ, with σ² = σ_stat² + s²/n and ν = σ⁴ / [ (s²/n)² / (n − 1) ].
  Computed separately for E_nat and E_com; the smaller bound counts.

**A single very large training** is allowed; the submitter decides. The submitter then also trains at least 3 seeds with the
same inputs, data mix, loss and architecture family and at least one tenth of the training FLOPs each (our choice), using
fewer jets, a smaller network or both. Only region M is needed for them. Their s is used with n = 1 and ν = (number of small runs) − 1, also if there are two full runs. The s of region M is used at high pT too. The small runs enter only the error of E, never a guard. This assumes that the seed spread does not grow with scale or with pT. Such a result is labelled "single training". With
fewer than 3 full runs and fewer than 3 small runs, only L1 and L2 can be reached.

### 7.6 Cost (reported, not ranked)

FLOPs per jet are averaged over region-M test jets, with one multiply-add = 2 FLOPs and the tool named. Throughput (jets per
second at the best batch size) and latency (mean, median and 99th percentile for one jet at a time) are **separate**
numbers. Both cover the full process from allowed inputs in host memory to four probabilities in host memory. The GPU,
CPU, thread count, precision and software versions are named. The common hardware is one NVIDIA A100; the evaluator names the CPU.

**Why there is no speed ranking.** We looked for a trigger or production requirement on tagger inference and found none
that would fix levels. The ATLAS paper on b-tagging in the Run 3 trigger relies on "the negligible cost of neural-network
inference as compared to track reconstruction". JetSet2 also holds offline jets, not trigger objects. A requirement with a
source would allow a speed track later.

## 8. Checker

`check.py` implements `SCORING.md`. The conformance vectors in `conformance/` let any other program be tested against the same definition.

**The final score comes from predictions that the evaluator makes with the submitted model**, on all 111 test files
stripped to the allowed input fields. Submitted prediction files give only a self-reported preview.

`check.py` refuses a submission, with a reason, if:

- a file is missing, or has the wrong length, type or names;
- a value is not finite or negative, the four probabilities do not sum to 1 within 0.01, or all scores are equal;
- the manifest lists a test file or JetSet v1 as training data, or an input field that is not allowed;
- the signed statement or the number of test evaluations is missing, or a text still holds a template;
- a file is not listed in the manifest with its SHA-256, or has changed, is damaged, is a link, or does not belong in the submission;
- two runs hold the same predictions and the manifest does not explain why.

The complete list is in `SCORING.md`, sections 2 and 11. The checker only warns if rows or columns seem to be in the wrong order.

**Numerical agreement** is judged on performance, not on single scores. Between the preview and the evaluator's run, E must
agree within 0.1 percentage points and every guard metric within 1% (our choices). The same limits hold when rows are shuffled or
the batch size changes. Reduced precision is allowed. If the limits are missed, the evaluator's numbers count and the
difference is published.

The checker prints the full metric vector and each condition of section 9, then one JSON line:

```json
{"valid": true, "level": "<evidence grade>", "verification": 1, "milestone": "L2", "score": 0.771, "improves_record": false, "rule": null, "message": "L3 not reached: lower bound of E = 0.768"}
```

`score` is E (mean over seeds). `milestone` is the highest level whose numerical conditions hold, together with those of all lower levels. The numbers are examples.

**Reference values in the checker.** For the full test set, `check.py` always uses the published values in `reference/reference.json` (SHA-256
`b77ff7b64f4ab55a86e0e8c44e1a4dc76150207d636bf6da8d8b108d462f33a4`). It checks this hash, and that the jets it scores are the ones that the values belong to. `python reference.py show` prints the values and all limits without reading any data.
To score predictions, the checker also needs the label, pT, η and event group of each test jet. `reference.py scan` reads them from the public files (145 GB).

**Self-test on the full test set.** The released TN25-86M scores, submitted as an entry, give E = 77.000%, L2, and not L3.

**Second implementation:** a C++ program written from `SCORING.md` reproduced all 348 test vectors at its first run on the present definition of the scoring. Its author had seen earlier vectors. A later repair of rounding in `scoring.py` changed no expected value.

Tests in `tests/`: TN25-86M scores (E = 77%, L2, not L3); GN2 scores (L1); TN25-86M plus the spectrum term (not L3); perfect
scores built from the label (E = 100%, which the checker cannot tell from cheating; the ban applies); constant scores
(refused); a missing row (refused).

## 9. Levels

| Level | Condition on E | Equivalent luminosity against TN25-86M | Other conditions |
|---|---|---|---|
| **L1** | mean E_nat ≥ E_nat of GN2v01 = **64.479%** | – | – |
| **L2** | mean E_nat and mean E_com ≥ 76.5% | at least −3%, i.e. a match | guards at 0.90, reference TN25-86M |
| **L3** | 95% lower bound of E ≥ **78.86%** | at least +10% | guards at 0.95, reference the better tagger |
| **L4 candidate** | 95% lower bound of E ≥ **82.22%** | at least +30% | L3 guards, the same gain at high pT (limits below), and an expert-checked physics conversion |

The limits of L3 and L4 are exactly 77% × 1.10^¼ and 77% × 1.30^¼. L2 is judged leniently: its 0.5-point tolerance is our
choice. The 30% step is our definition of a significant advance: the same sensitivity as 30% more collision data; 10% is an
intermediate step.

**For scale**, from our own pre-publication test on 1.4 million region-M jets: to reach L3, TN25-86M would need about 1.4 times more c-rejection and
1.5 times more light-rejection at fixed efficiency; to reach L4, about 2.5 and 3.4 times more. Going from ATLAS's
12M-parameter model to TN25-86M gave about 1.4 and 1.45 at 77% (read from a figure). The levels mark importance; whether L3
or L4 can be reached with these inputs is not known.

### Guards

A gain in E must not hide a loss elsewhere. Each metric below is divided by its reference value; for rejections, the mis-tag rate is averaged over seeds first.
The ratio must be at least 0.90 for L2 and at least 0.95 for L3 and L4 (our choices).
The margin for errors, described below, covers only the finite test sample, not the scatter between seeds, and the ratio itself may be at most 0.05 below its limit. So a large scatter between seeds does not help.

All guards on rejections use the natural spectrum.

- R_c and R_light at ε_b = 70, 77, 85 and 90%, and R_tau at 70, 77 and 85%, in region M
- R_b, R_light and R_tau at ε_c = 20, 30 and 50%, in region M
- R_c and R_light at ε_b = 70 and 77% in every pT bin and process (M6), without `Zprime` sample 426345
- calibration: NLL after recalibration at most 1.02 times that of TN25-86M (the mean itself at most 1.04 times)

**Reference.** For L2 it is TN25-86M. For L3 and L4 it is, metric by metric, the better of TN25-86M and GN3EPCLV01, because
GN3 is stronger in several places (section 10). It is chosen once, on all jets. The calibration guard always uses TN25-86M.

**Small counts.** A rejection guard applies only if the bin holds at least 100,000 signal jets, and both TN25-86M and GN3EPCLV01 tag at
least 10,000 background jets (a 1% statistical error). Each combination of process, background and efficiency is treated on its own. If not, the bin is merged with the next lower pT bin of the same process,
starting from the highest bin; the lowest bin is merged upwards. If the whole process has too few, the metric is
reported only. The list of merged bins follows from the reference scores alone.

**The list on the full test set** has 70 guards on rejections. It is in `reference/reference.json`, with the counts of the reference.

| Where | Guards | Sets of pT bins (GeV) |
|---|---|---|
| region M, b-tagging | 10 | c and light at 70, 77, 85 and 90%; tau at 77 and 85% |
| region M, c-tagging | 9 | b, light and tau at 20, 30 and 50% |
| `ttbar`, c | 7 | 70%: 20–50, 50–100, 100–250; 77%: 20–50, 50–100, 100–150, 150–250 |
| `ttbar`, light | 3 | 70%: 20–250; 77%: 20–50, 50–250 |
| `Zprime`, c | 9 | 70%: 250–600, 600–1000, 1000–1500, 1500–2500; 77%: all five bins |
| `Zprime`, light | 6 | 70 and 77%: 250–1000, 1000–1500, 1500–2500 |
| `qcd`, c | 10 | 70 and 77%: all five bins |
| `qcd`, light | 9 | 70%: 250–600, 600–1000, 1000–1500, 1500–2500; 77%: all five bins |
| `VHcc` | 3 | above 20, one set: c at 70 and 77%, light at 77% |
| `Gammatautau` | 4 | above 20, one set: c and light at 70 and 77% |

`VHbb` and `VHtautau` have no guard, and neither has R_tau at 70% in region M, because the counts are too small. The guard on light-jets at 70% for `ttbar` holds all four bins, so it is
the same quantity as the one in region M. GN3EPCLV01 is the reference for L3 in 29 of the 70 guards, TN25-86M in 41.

**Many guards, one error rate.** With this many guards, a fixed limit alone would fail honest models by chance. Let m
be the number of guards: m = 71, the 70 above and the calibration. A guard fails only if its ratio misses the limit by more than z·σ, with z the one-sided normal
quantile for 5%/m (Bonferroni; z = 3.193 for m = 71). σ is the statistical error of the ratio from the event groups of section 7.5. It does not contain
the scatter between seeds, which would otherwise make a guard easier to pass for an unstable training. The allowance is at most about 5 percentage points, and
less in larger bins. All ratios are published with the scatter of the runs, including ratios below a limit.

A simulation of the rule, made before the number of guards was known (108 guards and the calibration, 3 seeds, statistical error 0.3% or 1% per guard) gives these probabilities to pass:

| True ratio to the reference | Scatter between seeds, in units of the statistical error | Limit | Probability to pass |
|---|---|---|---|
| 1 in all guards | 0, 1 or 2 | 0.90 and 0.95 | 1.000 for all guards together |
| 0.98 in all guards | 0, 1 or 2 | 0.95 | at least 0.998 for all guards together |
| exactly the limit in all guards | 0 / 1 / 2 | 0.90 and 0.95 | 0.92 to 0.93 / 0.73 to 0.83 / 0.14 to 0.71 for all guards together |
| 0.87 in all guards | 0, 1 or 2 | 0.90 | at most 0.012 for all guards together |
| 0.87 in one guard | 0 to 2 | 0.90 | 0.00 for this guard at 0.3% error; 0.44 to 0.46 at 1% error, about the largest that a guard can have |

**The scatter between trainings is the open point of this rule.** The table covers a scatter of up to 2%. For an honest model as good as the reference, trained three times, the probability to pass all guards falls when the tagged
background K of a guard varies more from training to training (simulated with the 70 guards of the full test set):

| Scatter of K between trainings, in every guard | L2 (limit 0.90) | L3 (limit 0.95) |
|---|---|---|
| 3% | 1.00 | 0.98 to 1.00 |
| 4% | 1.00 | 0.73 to 0.98 |
| 6% | 0.97 to 1.00 | 0.06 to 0.78 |
| 10% | 0.21 to 0.80 | 0.00 to 0.37 |

"As good as the reference" means here as good as the better of TN25-86M and GN3EPCLV01 in every guard. Neither of the two is: TN25-86M itself misses 26 of the 70 guards of L3, all of them against
GN3EPCLV01: 21 in `Zprime` and `qcd`, 4 on tau rejection and 1 in `Gammatautau`.

The ranges cover a statistical error of 0.3% to 1%, and a scatter that is independent between guards or half common to all of them. **The real scatter is not known.** It must be measured with the first reference training of three
seeds (`FULL-RUNS.md`, run 7). The limits of the L3 guards are then checked once and may be changed, before the first L3 result is accepted. The check uses only the scatter and the statistical errors, not how well the model does. A change
gets a new version number and is listed in `CHANGES.md`. After that the limits stay.

### L4 at high pT

Use `Zprime`, `DSID` 800030, in two regions: 250–1000 and 1000–2500 GeV. In each, compute E as in section 7.2, on both
spectra, with that region's own TN25-86M targets and 23 pT bins of equal width. The lower bound of E must reach 1.068 (=
1.30^¼) times the larger of the E values of TN25-86M and GN3. On the full test set:

| Region | Spectrum | R_c*, R_light* | E of TN25-86M | E of GN3EPCLV01 | Limit for the lower bound of E |
|---|---|---|---|---|---|
| 250–1000 GeV | natural | 10.218, 268.9 | 77.000% | 76.112 ± 0.045% | **82.2199%** |
| 250–1000 GeV | common | 16.285, 453.3 | 77.000% | 75.982 ± 0.071% | **82.2198%** |
| 1000–2500 GeV | natural | 3.105, 13.09 | 77.000% | 78.444 ± 0.036% | **83.7618%** |
| 1000–2500 GeV | common | 3.157, 13.35 | 77.000% | 78.412 ± 0.020% | **83.7280%** |

All four must be reached.

### L4 physics conversion

A written argument, checked by an expert in Higgs-pair searches, that replaces the assumptions of section 7.3 by the
signal and background composition of a published HH→4b analysis. It must include systematic uncertainties and the calibration
of the tagger. A result on simulation stays an "L4 candidate" until this is done and the gain is confirmed on collision data.

### Which results count

- **Single network.** L3 and L4 are for one trained network of any size. Parallel branches that each process the whole jet, share no
  weights, and meet only at the output or in a final classifier count as separate networks, whether or not they are in one file.
  Separate encoders for tracks, electrons and flow objects do not. Averaging the weights of one training into one
  network, or distilling one's own networks into one, is allowed and declared. Ensembles that average predictions are listed
  separately with their number of networks and total cost.
- **Outside material.** Results that declare using GN2, GN3 or TN25-86M scores or weights, or any other outside data, to train the
  model or to make the predictions are listed separately and get no level. Using them for comparisons, plots and guards is allowed.
- **Records.** After the first L3 result, a record must have a 95% lower bound of E above the mean E of the current record.

## 10. Baseline

**TN25-86M** is the reference. It has 86,200,887 parameters and was trained for several passes over about 7.7 billion
unique jets. Public material: scores in all test files, an ONNX file (343,992,051 bytes), a checkpoint (343,713,130 bytes)
and the training configuration. **GN3EPCLV01** (about 12M parameters) and **GN2v01** have scores in all files; we found no
model files for them.

**Measured values.** From the released scores of the full test set, computed by us, not published by ATLAS. Region M, natural spectrum. Errors are σ_stat of section 7.5.

| Tagger, efficiency | R_c | R_light | R_tau |
|---|---|---|---|
| TN25-86M, 70% | 129.1 ± 0.4 | 7,577 ± 50 | 2,012 ± 27 |
| TN25-86M, 77% | 35.79 ± 0.09 | 1,891 ± 7 | 420.8 ± 2.7 |
| GN3EPCLV01, 70% | 95.4 ± 0.2 | 3,809 ± 17 | 1,535 ± 18 |
| GN3EPCLV01, 77% | 30.04 ± 0.05 | 982 ± 3 | 407.3 ± 2.7 |
| GN2v01, 70% | 41.35 ± 0.07 | 961 ± 3 | 435.9 ± 3.1 |
| GN2v01, 77% | 14.90 ± 0.02 | 315.7 ± 0.7 | 124.2 ± 0.5 |

**Where GN3 is better than TN25-86M:** R_c at ε_b = 90% (1.05 times), R_tau at 85% (1.23) and 90% (1.43), R_tau in c-tagging (1.81 at ε_c = 20%, 1.59 at 30%, 1.37 at 50%), all bins of `Zprime` from 1 to 2.5 TeV (1.07 to 1.26 times),
and in `qcd` R_c at 77% in all five bins (1.07 to 1.48), R_c at 70% from 400 GeV (1.09 to 1.53) and R_light from 1 TeV (1.12 to 1.54).

**Precision of the released scores.** They are stored with 16-bit (`bfloat16`) precision. The public model does not give exactly these scores when it runs in `float32`: on 300 jets, D_b differs
with a standard deviation of 0.14. Rounding the output alone does not explain this. **Most of it comes from 16-bit arithmetic inside the network.** The published training configuration uses mixed `bfloat16` precision
(`bf16-mixed`). With the same precision in the rerun, the difference falls to about a sixth:

| Rerun of the public checkpoint, first 1,000,000 jets of `ttbar_0`, NVIDIA A100 | Standard deviation of the difference in D_b | E_nat on these jets (released scores: 77.001%) |
|---|---|---|
| `float32` | 0.1384 | 77.042% |
| `bfloat16` autocast | 0.0225 | 77.009% |

On a CPU, 300 jets gave 0.140 and 0.036. **So 16-bit arithmetic explains most of the difference, not all of it.** The cause of the rest, 0.0225, is not known; other GPU kernels or another batch size are possible.
The effect on E is 0.04 percentage points with `float32` and 0.01 with `bfloat16`, on 354,467 b-jets. Two programs written separately agree on the CPU numbers, and the checkpoint agrees with the ONNX file in `float32` within 1.4 × 10⁻⁵ per probability. **The released scores define the reference.** Scoring needs no
model file, and the reference does not change later. A competitor who compares with TN25-86M should use the released scores, not a rerun.

| Field | Value |
|---|---|
| Best public result found | TN25-86M for b-tagging in region M up to about 85% efficiency. Models trained in arXiv:2610.06784 (October 2026) stay below it in that paper's figures |
| Freeze date | 2026-12-23. INSPIRE lists one paper citing arXiv:2610.06784 (arXiv:2612.16455); it uses the older JetSet data |
| Cost for scale | arXiv:2610.06784 used 92k A100 GPU-hours for 8.4 × 10²¹ training FLOPs, about 1,100 per 10²⁰. TN25-86M's own training cost is not published |
| Evaluator's inference on the full test set | per seed, about 90 A100 GPU-hours for a model of TN25-86M's size (our estimate from the same rate). Measured in the rerun above: 0.26 ms per jet with `bfloat16` on one A100, which gives 78 GPU-hours. Both without file reading |

### Did TN25-86M train on test jets?

**Not verified.** No public source we found says which `eventNumber` values it was trained on. The published configuration
(`training/TN25-86M.yaml`) names only training files, 0–196 for training and 197 for validation, which speaks against test jets but does not prove it. If test jets were used, the
baseline is too strong: levels become harder, and no false record results. Two ways to settle it:

1. Ask the ATLAS flavour-tagging open-data contacts.
2. Run the checkpoint on at least 10 million jets each from residues 0–7, 8 and 9, with the same process mix. The
   training files contain no TN25-86M scores, so this needs a rerun. For each set compute the mean of loss(TN25-86M) − loss(GN3).
   - *Residues 0–7 against 8* shows how large the effect of training on an event is, if TN25-86M used 0–7.
   - If that difference is below 3σ, the test says nothing about residue 9.
   - If it is visible, compare residue 9 with 8. A lower value on 9 points to overlap.

   Ten million jets per side can detect a loss difference of about 0.2%.

## 11. Submission

- The model as one runnable inference package, with weights and an environment lock file.
- Test-set predictions for all seeds (preview).
- Code at a fixed commit, training logs, all seeds, and a manifest: training files, residues, `DSID` selection, unique jets, passes, and the SHA-256 of every submitted file.
- The list of input fields and any rescaling constants.
- **Compute report:** number of networks (teachers included), GPU-hours, hardware, memory, FLOPs, throughput and latency.
- The number of test evaluations. It is published next to the result.
- The full metric vector, and a figure of rejection against efficiency with the ratio to TN25-86M.
- The signed statement.

## 12. Verification

| `verification` | What is done | Label |
|---|---|---|
| 0 | `check.py` on submitted predictions | Self-reported |
| 1 | the evaluator runs the submitted model on the stripped test files; **levels are judged here** | Inference-verified |
| 2 | the evaluator retrains from the submitted code | Reproduced |

The evaluator may retrain before announcing a record. For a very large training this may be done at reduced scale: the
small runs of section 7.5 must then be reproduced within their seed spread. These numbers describe checking and are
separate from levels L1–L4. Resource class: GPU.

## 13. Limits of the task

- Simulation only, with no alternative event generator in region M.
- The luminosity conversion is a scaling argument, not an analysis.
- Whether an entry was really trained from scratch cannot be proven without retraining. The signed statement covers this.
- E rewards b-tagging at one operating point. Other uses appear only in the metric vector and guards.

## 14. Not yet available

- **SHA-256 of the full files:** not recorded. Adler-32 values are in `files.json`, and `download.py` checks them;
  `download.py verify` writes the SHA-256 values.
- **Scatter of the guards between trainings:** not known. It decides whether the L3 guard limits can stay (section 9, Guards).
- **Events used to train TN25-86M, and the licence of its model files:** not verified.
- **Rest of the difference between the released scores and a rerun of the model** (standard deviation 0.0225 in D_b with `bfloat16` on a GPU): not explained (section 10). It does not matter for the scoring.

## 15. References

- ATLAS Collaboration, JetSet2, CERN Open Data (2026), DOI 10.7483/OPENDATA.ATLAS.XEVX.LJJ2; companion repository
  https://gitlab.cern.ch/atlas/open-data/jetset2-open-data
- ATLAS Collaboration, "Carpe Datum: Scaling behavior of transformers for heavy hadron flavor identification",
  ATL-SOFT-PUB-2026-002
- M. Vigl et al., "How to scale your HEP ML models", arXiv:2610.06784
- ATLAS Collaboration, "Transforming jet flavour tagging at ATLAS", arXiv:2505.19689
- ATLAS Collaboration, "Fast b-tagging at the high-level trigger of the ATLAS experiment in LHC Run 3", arXiv:2306.09738
