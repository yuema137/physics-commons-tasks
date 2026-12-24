# Heavy-flavour jet tagging on ATLAS JetSet2

Version 1.0, 2026-12-23. "Not verified" marks anything we could not confirm. "To be computed" marks a number nobody has
measured on the full test set. "Our choice" marks a threshold set by this task and not calibrated. Every number is traced in
`sources.md`.

"Our own pre-publication test" always means calculations on part of the released files, mostly on the public score columns. The
sample is given each time. The full test set was not read.

## 1. Summary

| Field | Value |
|---|---|
| Task id | `jetset2-heavy-flavour` |
| Title | Tag more b-jets than the 86M-parameter ATLAS model TN25-86M at the same c- and light-jet rejection, on the 11-billion-jet JetSet2 data set |
| Field | collider physics, jet flavour tagging |
| Kind | `classification` |
| Data origin | `released simulation` (ATLAS full simulation, used as released) |
| Proposer(s) | Yue Ma \| Halıcıoğlu Data Science Institute, University of California San Diego \| \| yuema137 \| proposer |
| Version | 1.0, 2026-12-23 |

**Ranked quantity:** the b-jet efficiency E reached while c- and light-jet rejection are both at least those of TN25-86M at
its 77% working point.

| Level | E | Meaning |
|---|---|---|
| **L1** | that of GN2, about 64% (natural spectrum, 1.4 million jets; full value to be computed) | reach the previous generation of ATLAS taggers |
| **L2** | 76.5% | match TN25-86M (77% by definition) |
| **L3** | 78.9% | +10% equivalent luminosity for HH→4b |
| **L4 candidate** | 82.2%, and the same gain at high pT | +30% equivalent luminosity for HH→4b |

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
| Download | HTTPS or XRootD from the record, no login |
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

The submitted model writes one HDF5 file per test file, in the same row order, with `float32` arrays `logp_b`, `logp_c`,
`logp_light` and `logp_tau`: natural logarithms of the four class probabilities. "Light" means s, u/d and gluon jets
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

**Where the validation rows are.** They are not mixed into all training files. We sampled rows in 12 of the 198 files: files
0, 1, 60, 120, 160, 174 and 175 held only residues 0–7, and files 176, 180, 190, 196 and 197 only residue 8. This is not
confirmed on all rows. The training configuration in the ATLAS repository trains on files 0 to 196, so using it unchanged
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

A submission may rescale its class probabilities by constants chosen on the validation set. This is declared.

**Region M:** process `ttbar`, 20 < `pt_btagJes` < 250 GeV, `absEta_btagJes` < 2.5. **The files store momenta in MeV**, so this is
20,000 < `pt_btagJes` < 250,000. All other regions and bins also require `absEta_btagJes` < 2.5; bins include their lower edge.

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
  light-jets have weight 1. The bins cover the region of E: here 20–250 GeV and |η| from 0 to 2.5. The evaluator computes the
  weights once from all test jets of the region and publishes them. They stay fixed in the error calculation of section 7.5.

**E without a subscript is the smaller of E_nat and E_com.** For TN25-86M both are 77% by construction.

**Our own pre-publication test on 1,444,329 region-M jets** (first 1.5M rows of `pp_output_test_ttbar_0.h5`, released scores):

| Tagger | E_nat | E_com | Binding target |
|---|---|---|---|
| TN25-86M | 77% | 77% | both (R_c* = 36.1, R_light* = 1,945 natural; 18.4 and 898 common) |
| GN3EPCLV01 | 73.8 ± 0.2% | 73.8 ± 0.3% | light |
| GN2v01 | 64.3 ± 0.9% | 67.3 ± 0.3% | light |
| TN25-86M plus spectrum only | 77.1 ± 0.1% | 76.6 ± 0.2% | c, then light |

The last row is the shortcut of section 6: it gives nothing here. Full-sample values are to be computed.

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
| M9 | stress tests P1–P3, and Run 2 against Run 3 | region M |
| M10 | cost: parameters, model size, FLOPs, throughput, latency, memory | section 7.6 |
| M11 | training: unique jets, total jets processed, number of networks, GPU-hours, hardware | declared |

**pT bins (GeV, our choice).** `ttbar`: 20–50, 50–100, 100–150, 150–250. `Zprime` (800030) and `qcd`: 250–400, 400–600,
600–1000, 1000–1500, 1500–2500. Other processes: 20–250 and above 250. `qcd` and `Zprime` above 2500 GeV are reported without
a guard.

**Calibration (M8).** Each jet has weight 1/(4 N_y), so the four classes count equally. NLL is the weighted mean of
−ln p of the true class. ECE is the average over classes k of Σ_bins (share of weight in bin) × |mean p_k − fraction of
class k|, with 20 equal-weight bins in p_k. Recalibration maps ln p_k to (ln p_k)/T + a_k, then normalises, with a_light = 0. The
constants are fitted on one half of the test events and applied to the other half, and vice versa. The halves are chosen
by a hash of (`DSID`, `eventNumber`). This needs only test predictions, and it affects only M8.

**Stress tests (M9).** The evaluator changes copies of one `ttbar` test file and recomputes R_c and R_light at 77%: P1 drops
each track with probability 5%; P2 makes impact-parameter uncertainties 10% larger, dividing the matching significances by 1.1;
P3 raises `pt` and `energy` of neutral flow objects by 5%. The sizes are our choice, not ATLAS uncertainties. JetSet2 has no
alternative event generator for region M, so generator dependence cannot be tested. M9 is reported and decides nothing.

### 7.5 Uncertainties

- **Test sample, σ_stat.** Assign events to 100 groups of similar size by a hash of (`DSID`, `eventNumber`). Leave out one
  group at a time and recompute the targets and E on the same remaining jets, so that shared fluctuations cancel. x_g is the
  mean of E over seeds. σ_stat² = (99/100) Σ (x_g − mean)².
- **Training, s.** The standard deviation of E over seeds. Give at least 3 seeds where training is affordable.
- **Lower bound of E** for n seeds: mean E − t₀.₉₅(ν) · σ, with σ² = σ_stat² + s²/n and ν = σ⁴ / [ (s²/n)² / (n − 1) ].
  Computed separately for E_nat and E_com; the smaller bound counts.

**A single very large training** is allowed; the submitter decides. The submitter then also trains at least 3 seeds with the
same inputs, data mix, loss and architecture family and at least one tenth of the training FLOPs each (our choice), using
fewer jets, a smaller network or both. Only region M is needed for them. Their s is used with n = 1 and ν = (number of small
runs) − 1. This assumes that the seed spread does not grow with scale. Such a result is labelled "single training". With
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

This section specifies `check.py`. The program is not written yet (section 14).

**The final score comes from predictions that the evaluator makes with the submitted model**, on all 111 test files
stripped to the allowed input fields. Submitted prediction files give only a self-reported preview.

`check.py` refuses a submission, with a reason, if:

- a file is missing, or has the wrong length, type or names;
- a value is not finite, the four probabilities do not sum to 1 within 0.01, or all scores are equal (smaller deviations are removed by
  dividing by the sum);
- the manifest lists a test file or JetSet v1 as training data, or an input field that is not allowed;
- the signed statement or the number of test evaluations is missing.

**Numerical agreement** is judged on performance, not on single scores. Between the preview and the evaluator's run, E must
agree within 0.1 percentage points and every guard metric within 1% (our choices). The same limits hold when rows are shuffled or
the batch size changes. Reduced precision is allowed. If the limits are missed, the evaluator's numbers count and the
difference is published.

The checker prints the full metric vector and each condition of section 9, then one JSON line:

```json
{"valid": true, "level": "<evidence grade>", "verification": 1, "milestone": "L2", "score": 0.771, "improves_record": false, "message": "L3 not reached: lower bound of E = 0.768"}
```

`score` is E (mean over seeds). `milestone` is the highest level whose numerical conditions hold. The numbers are examples.

Required tests: TN25-86M scores (E = 77%, L2, not L3); GN2 scores (L1); TN25-86M plus the spectrum term (not L3); perfect
scores built from the label (E = 100%, which the checker cannot tell from cheating; the ban applies); constant scores
(refused); a missing row (refused).

## 9. Levels

| Level | Condition on E | Equivalent luminosity against TN25-86M | Other conditions |
|---|---|---|---|
| **L1** | mean E_nat ≥ E_nat of GN2v01 | – | – |
| **L2** | mean E_nat and mean E_com ≥ 76.5% | at least −3%, i.e. a match | guards at 0.90, reference TN25-86M |
| **L3** | 95% lower bound of E ≥ **78.9%** | at least +10% | guards at 0.95, reference the better tagger |
| **L4 candidate** | 95% lower bound of E ≥ **82.2%** | at least +30% | L3 guards, the same gain at high pT, and an expert-checked physics conversion |

The exact limits are 77% × 1.10^¼ = 78.86% and 77% × 1.30^¼ = 82.22%. L2 is judged leniently: its 0.5-point tolerance is our
choice. The 30% step is our definition of a significant advance: the same sensitivity as 30% more collision data; 10% is an
intermediate step.

**For scale**, from the partial sample of section 7.2: to reach L3, TN25-86M would need about 1.4 times more c-rejection and
1.5 times more light-rejection at fixed efficiency; to reach L4, about 2.5 and 3.4 times more. Going from ATLAS's
12M-parameter model to TN25-86M gave about 1.4 and 1.45 at 77% (read from a figure). The levels mark importance; whether L3
or L4 can be reached with these inputs is not known.

### Guards

A gain in E must not hide a loss elsewhere. Each metric below, averaged over seeds, is divided by its reference value.
The ratio must be at least 0.90 for L2 and at least 0.95 for L3 and L4 (our choices).

- R_c and R_light at ε_b = 70, 77, 85 and 90%, and R_tau at 70, 77 and 85%, in region M
- R_b, R_light and R_tau at ε_c = 20, 30 and 50%, in region M
- R_c and R_light at ε_b = 70 and 77% in every pT bin and process (M6)
- calibration: NLL after recalibration at most 1.02 times that of TN25-86M

**Reference.** For L2 it is TN25-86M. For L3 and L4 it is, metric by metric, the better of TN25-86M and GN3EPCLV01, because
GN3 is stronger in several places (section 10).

**Small counts.** A rejection guard applies only if the bin holds at least 100,000 signal jets, and both TN25-86M and GN3EPCLV01 tag at
least 10,000 background jets (a 1% statistical error). If not, the bin is merged with the next lower pT bin of the same process,
starting from the highest bin; the lowest bin is merged upwards. If the whole process has too few, the metric is
reported only. The list of merged bins follows from the reference scores alone. It is published before the first submission is judged.

**Many guards, one error rate.** There are about 110 guards, so a fixed limit alone would fail honest models by chance. Let m
be the final number of guards. A guard fails only if its ratio misses the limit by more than z·σ, with z the one-sided normal
quantile for 5%/m (Bonferroni; z = 3.3 for m = 110). σ is the error of the ratio: the event groups of section 7.5, plus the
seed spread s/√n (for a single training, s from its small runs). A model that sits exactly at every limit then fails by
chance in at most about 5% of cases. The background counts contribute at most about 5 percentage points to the allowance, and
less in larger bins. All ratios are published, including those below a limit.

### L4 at high pT

Use `Zprime`, `DSID` 800030, in two regions: 250–1000 and 1000–2500 GeV. In each, compute E as in section 7.2, on both
spectra, with that region's own TN25-86M targets and 23 pT bins of equal width. The lower bound of E must reach 1.068 (=
1.30^¼) times the larger of the E values of TN25-86M and GN3. In our own pre-publication test (first 0.5M rows of
`pp_output_test_Zprime_5.h5`, natural spectrum), GN3 reached 76.6 ± 0.5% and 78.5 ± 0.3%, so the limits would be about 82.2%
and 83.8%.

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

**Measured values.** From our own pre-publication test on the released scores, not published by ATLAS. Region M, natural
spectrum. Sample: 3,851,761 jets, the first 2,000,000 rows of `ttbar_0` and `ttbar_23`. Errors are 1/√n,
with n the tagged background jets.

| Tagger, efficiency | R_c | R_light | R_tau |
|---|---|---|---|
| TN25-86M, 70% | 131.4 ± 2% | 7,920 ± 6% | 1,621 ± 12% |
| TN25-86M, 77% | 36.1 ± 1% | 1,954 ± 3% | 420 ± 6% |
| GN3EPCLV01, 70% | 97.8 ± 2% | 3,782 ± 4% | – |

**Where GN3 is better than TN25-86M** (same test, partial samples): R_c at ε_b = 90% (1.05 times), R_tau at 90% (1.45), R_tau at
ε_c = 30% (1.60), and most tested bins above 1 TeV (up to 1.30 times in `Zprime`, 1.66 in `qcd`).

**Full-sample values: to be computed** from `flavour_label`, `pt_btagJes`, `absEta_btagJes`, `DSID`, `eventNumber` and the
score columns of the 111 test files, following section 7. The model inputs are not needed.

**Precision of the released scores.** They are stored with 16-bit (`bfloat16`) precision. The public ONNX file, run in
`float32` on 300 jets, gives a D_b that differs with a standard deviation of 0.14. Rounding alone does not explain this. The
ATLAS repository states that both model files reproduce the released scores. Our rerun was very small and may contain an
input error of our own, so we draw no conclusion from it. **The released scores define the reference.** Scoring needs no
model file, and the reference does not change later.

| Field | Value |
|---|---|
| Best public result found | TN25-86M for b-tagging in region M up to about 85% efficiency. Models trained in arXiv:2610.06784 (October 2026) stay below it in that paper's figures |
| Freeze date | 2026-12-23. INSPIRE lists one paper citing arXiv:2610.06784 (arXiv:2612.16455); it uses the older JetSet data |
| Cost for scale | arXiv:2610.06784 used 92k A100 GPU-hours for 8.4 × 10²¹ training FLOPs, about 1,100 per 10²⁰. TN25-86M's own training cost is not published |
| Evaluator's inference on the full test set | per seed, about 90 A100 GPU-hours for a model of TN25-86M's size (our estimate from the same rate, without file reading) |

### Did TN25-86M train on test jets?

**Not verified.** No public source we found says which `eventNumber` values it was trained on. If test jets were used, the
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
- Code at a fixed commit, training logs, all seeds, and a manifest: files, residues, `DSID` selection, unique jets, passes.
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

- **Checker:** `check.py` is specified in section 8 but not written.
- **Split check:** `split_check.py` is not written. It should list the residues of every file and fail when one test row is planted in
  the training files.
- **Full-sample reference values:** the targets R_c* and R_light*, E of GN2v01 and GN3EPCLV01, all guard values and the list of merged
  bins. They follow from public scores by the procedure of section 7. Until they exist, no level can be awarded.
- **Weights of the common spectrum:** not computed on the full test set.
- **SHA-256:** not recorded. Adler-32 values are on the record.
- **Events used to train TN25-86M, and the licence of its model files:** not verified.
- **Difference between the released scores and our small ONNX rerun:** not explained (section 10).

## 15. References

- ATLAS Collaboration, JetSet2, CERN Open Data (2026), DOI 10.7483/OPENDATA.ATLAS.XEVX.LJJ2; companion repository
  https://gitlab.cern.ch/atlas/open-data/jetset2-open-data
- ATLAS Collaboration, "Carpe Datum: Scaling behavior of transformers for heavy hadron flavor identification",
  ATL-SOFT-PUB-2026-002
- M. Vigl et al., "How to scale your HEP ML models", arXiv:2610.06784
- ATLAS Collaboration, "Transforming jet flavour tagging at ATLAS", arXiv:2505.19689
- ATLAS Collaboration, "Fast b-tagging at the high-level trigger of the ATLAS experiment in LHC Run 3", arXiv:2306.09738
