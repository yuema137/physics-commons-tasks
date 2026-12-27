# Top-quark jet tagging on the Top Quark Tagging Reference Dataset

Version 0.2 (2026-12-27; change note at the end). Folder: `research/data-track/tasks/top-tagging/`.

## 1. Summary

| Field | Value |
|---|---|
| Task id | `top-tagging` |
| Title | Separate hadronic top-quark jets from QCD jets on the official test set of the Top Quark Tagging Reference Dataset |
| Field | collider physics, jet substructure |
| Kind | `classification` |
| Data origin | `released simulation` (Pythia8 + Delphes sample published by its authors as a benchmark, used as released) |
| Proposer(s) | Yue Ma &#124; Halıcıoğlu Data Science Institute, University of California San Diego &#124; &#124; yuema137 &#124; proposer |
| Version | 0.2, 2026-12-27 (freeze date of the scoring line: 2026-12-18) |

## 2. Statement

At the LHC, top quarks produced with large momentum decay into three quarks whose sprays of particles merge into a
single wide jet. The jets from ordinary light quarks and gluons (QCD jets) are about a thousand times more common.
The task is to tell the two kinds of jet apart using only the measured momenta of the particles inside each jet,
on a fixed public simulated sample with a fixed test set. A better tagger rejects more QCD jets at the same
top-jet efficiency.

**Why it matters.** Boosted top tagging is used in searches for heavy resonances decaying to top quarks
(Z′ → tt̄, vector-like quarks, stop squarks) and in measurements of boosted tt̄ production, where the
QCD-jet background at fixed signal efficiency sets the sensitivity. This dataset has been the community's common
benchmark since 2019 (arXiv:1902.09914). Progress on it has measured how much information the low-level jet
constituents carry beyond the jet mass and N-subjettiness. Since 2022 most of the gain has come from Lorentz-group
structure in the network and from pre-training on larger jet samples. A result clearly above the current best would
show that the 1.2M-jet benchmark still holds unused information. That matters because arXiv:2411.02628 argues,
from a different generated sample, that the best taggers are still well below the optimal likelihood ratio.

## 3. Data

| Field | Value |
|---|---|
| Source | Zenodo |
| Record and version | record 2603256, DOI 10.5281/zenodo.2603256, version "v0 (2018_03_27)", published 2019-03-22. This is the only version under concept record 2603255 (checked 2026-12-17). |
| Files used | `train.h5`, `val.h5`, `test.h5`; byte sizes, md5 and SHA-256 are in `data_manifest.json` |
| Size to download | 1.73 GB (1,038,496,555 + 347,378,076 + 347,849,376 bytes), measured |
| License | CC BY 4.0, as stated on the record |
| Required citations | the dataset (Kasieczka, Plehn, Thompson, Russell, Zenodo 10.5281/zenodo.2603256); A. Butter, G. Kasieczka, T. Plehn, M. Russell et al., "The Machine Learning Landscape of Top Taggers", SciPost Phys. 7, 014 (2019), arXiv:1902.09914 |
| How results may be described | "on the Top Quark Tagging Reference Dataset (simulated with Pythia8 and Delphes, Zenodo 2603256), official test set". It is a simulated sample with a generic ATLAS-like Delphes card. Never call a result an ATLAS or detector measurement, and never call it "our simulation". Results are always labelled "public-label test set" (section 5). CC BY 4.0 requires attribution of the record. |
| Download command | `curl -L -C - -o <name> https://zenodo.org/api/records/2603256/files/<name>/content` for each name, then check md5 / SHA-256 against `data_manifest.json` |
| Reference reader | `reference/reader.py`. The files are pandas-0.15 PyTables stores written under Python 2, so current pandas cannot open them. The reader parses column names from the attribute text with a regex (h5py) and reads rows with PyTables (needed for the blosc filter). It does not unpickle anything. |

The record's own description says: "Use 'train' for training, 'val' for validation during the training and 'test'
for final testing and reporting results." It also describes the sample: 14 TeV; hadronic tops (signal) and QCD
dijets (background); Pythia8 with the Delphes ATLAS card; no MPI or pile-up; anti-kT R = 0.8 jets with
pT in [550, 650] GeV and |η| < 2; tops matched to a parton-level top and all three decay partons within ΔR = 0.8;
the leading 200 constituents (E, px, py, pz) sorted by pT and zero-padded.

### 3a. New simulation

Not applicable. The task uses the released files as published.

## 4. Inputs and outputs

### Allowed inputs

| Field | Shape and units | Notes |
|---|---|---|
| `E_i, PX_i, PY_i, PZ_i`, i = 0..199 (columns 0..799 of `values_block_0`) | float32[N, 200, 4], GeV | Constituent four-momenta, pT-ordered, zero-padded. Any preprocessing or derived quantity is allowed: jet mass, |η|, relative coordinates, pairwise invariants, boosts, and so on. |
| `is_signal_new` in `train.h5` and `val.h5` | int[N] | Training labels |
| External data | as declared | Allowed if listed in `manifest.json` under `external_data`, e.g. pre-training on JetClass. External data must not contain jets from this record's `test.h5`, and it must be public. |

### Forbidden inputs

| Field | Why forbidden |
|---|---|
| `is_signal_new` in `test.h5` | it is the label |
| `truthE`, `truthPX`, `truthPY`, `truthPZ` (columns 800..803 of `values_block_0`), in every file | Parton-level top four-momentum. It is non-zero for every top jet and exactly zero for every QCD jet (checked on test and val), so it is the label. It may not be a model input. On train/val only, it may be used as a training target. |
| `ttv` | split flag, constant within each file (0 train, 1 test, 2 val); carries no information but is not a physics input |
| `index` (the stored pandas index) | producer row key: values 0..999 that restart in blocks, not unique; it identifies the generation batch |
| Row position in `test.h5`, and any information from neighbouring rows | The files store jets in runs of the same class: 99.99 % of aligned 10-row blocks are pure, and the label lag-1 autocorrelation is 0.90. Averaging scores over neighbouring rows turns any weak tagger into a strong one (section 13). The score of a jet must be a function of that jet's constituents and the trained model only. |
| Any jet of `test.h5` in training, model selection or calibration | test set |

### Output

`predictions.csv`, one row per row of `test.h5` (404,000 rows, all scored):

| Column | Type | Meaning |
|---|---|---|
| `event_id` | string `test-NNNNNN` | 0-based row number in `test.h5`, six digits |
| `score` | float | higher = more top-like; any monotone scale |

`manifest.json` (training manifest): `{"training": [...], "selection": [...], "external_data": [...], "seeds": [...]}`.
Here `training` and `selection` list unit ranges such as `"train:0-1211000"` or `"val:0-403000"` (end exclusive) or
single ids `"train-17"`.

## 5. Split

| Field | Value |
|---|---|
| Official split exists | yes: `train.h5` / `val.h5` / `test.h5` as published (record description) |
| Unit of independence | the jet. Each jet is the leading jet of an independent simulated event. |
| Why this unit | Jets from different events share nothing but the generator settings. The published files contain exact duplicate jets (finding below). |
| Train | 1,211,000 jets (`train.h5`, 50.0 % top) |
| Validation (optional) | 403,000 jets (`val.h5`); participants may also re-split train + val |
| Test | 404,000 jets (`test.h5`), **all scored**, as in the published protocol, so scores are directly comparable with printed values |
| Test labels public | **yes** |

**Finding: duplicate jets across the official files.** `split_check.py` fingerprints every jet with a 64-bit
BLAKE2b hash of its 200 × 4 float32 constituents. The published files are not content-disjoint:

* 4,727 test jets are bit-identical to train jets, and 1,569 to val jets: 6,296 test rows in total (1.56 %),
  listed in `split.json` as `duplicate_rows`. Matched pairs always have the same label. The duplicates are ordinary
  jets (median 49 constituents against 48 overall; 50 % top).
* 4,692 val jets are identical to train jets.
* Each file also contains internal duplicates (train 14,726 jets in duplicate groups, val 1,628, test 1,590).

The duplicates stay in the scored set, because every published result includes them. A model that memorised
training jets could score these rows perfectly. That is excluded by the level 2 inference-code audit (section 12:
no stored per-event table, no lookup keyed on jet content), not by changing the scored set. `check.py` reports R30
and R50 on the 397,704 non-duplicated jets as secondary information. For honest taggers the two sets agree within
1 % (e.g. LorentzNet rerun: R30 2040 on all jets, 2028 deduplicated). The possible effect is small: 3,154 of the
duplicates are QCD jets, so about 1 of the 58 that pass at the line. A model that scored every duplicate perfectly
from memory would gain 7 to 10 % in R30 (LorentzNet rerun 2040 → 2219, pilot 547 → 599), less than the +43 % needed
for a record.

**Finding: file order carries the labels.** Jets are stored in runs of the same class: 99.99 % of aligned 10-row
blocks of `test.h5` (and of `train.h5`) are pure, the label lag-1 autocorrelation is 0.90, and the stored `index`
restarts every 5–30 rows. Row position is therefore forbidden as an input (section 4), and `check.py` tests that
scores are per-jet (section 8).

`split_check.py` passes when the test set shares no id with train or val and shares content with train/val in
exactly the 6,296 documented rows. It fails when one further test jet (content and id) is planted in train. It
prints the data checksums and its own hash.

**Test labels are public.** The labels of `test.h5` have been public since 2019. Every published result on this
dataset, including the scoring line, was obtained with the test labels available to the authors. Model selection on
the test set cannot be excluded for any of them; 2607.23377, for example, states that it selected the best test
value over training. Every result of this task is therefore labelled "self-reported on a public-label test set"
(level 0). It becomes "inference-verified" (level 1) or "reproduced" (level 2) only through section 12. It is
never presented as an untouched held-out result. A privately held test set would require new simulation, which is
not accepted at this stage (section 3a).

## 6. Ground truth

- **Source:** simulation truth as released (`is_signal_new`).
- **Definition:** top = hadronically decaying top quark from tt̄ events. The jet is matched to the parton-level top
  within ΔR < 0.8, and all three decay partons lie within ΔR < 0.8 of the jet axis. QCD = jets from dijet events.
  Both use anti-kT R = 0.8, pT in [550, 650] GeV, |η| < 2, Pythia8 + Delphes (ATLAS card), no MPI or pile-up.
- **Known impurity:** none with respect to the generator definition: the label is exact. The definition selects
  *fully contained* hadronic tops, so the task says nothing about partially contained tops, pile-up, or real
  detector effects. 1.56 % of test rows duplicate training jets (section 5); they are scored, as in the literature.
- **Nuisance variables:**
  * jet pT. Both classes lie in the same 550–650 GeV window with nearly the same shape: AUC of pT alone 0.508.
  * jet |η|. Here the classes differ: QCD jets are more forward (mean |η| 0.828 against 0.732 for tops), and |η|
    alone gives AUC 0.550. This is a production-level difference, not substructure. The task does not remove it,
    so that results stay comparable with the literature. Instead, `check.py` also reports R50 with QCD jets
    reweighted to the top-jet |η| distribution (`R50_etaw`), so any reliance on the marginal |η| difference is
    visible. Adding jet |η| to the simple reference raises R30 from 341 to 429, but the η-reweighted R50 barely
    moves (127 → 137). So the gain comes mostly from η as detector conditioning, which the public models can also
    use.
  * jet φ: no difference (AUC 0.498).
  * file order and the stored `index`: strongly label-correlated. They are forbidden (section 4) and checked
    (section 8).
- **Can a model reach the truth without the physics?** Not through the allowed inputs. The nuisance-only
  classifier (gradient-boosted trees on jet pT, η, φ; `reference/simple_reference.py`) gives R30 = 4.2 and
  AUC 0.560. A random score gives R30 = 3.3. The simple reference gives R30 = 341. The truth-bearing fields
  (`truth*`, labels, row order) are forbidden, and copying them is refused or detected (section 8).

## 7. Metric

The published protocol (arXiv:1902.09914 and all later papers in section 10) is followed as is.

| Field | Value |
|---|---|
| Name | `R30`: background rejection at 30 % signal efficiency |
| Direction | `higher` |
| Definition | ROC from the scores, with ties grouped; εB at εS = 0.3 by linear interpolation between ROC points; R30 = 1/εB. Our ROC code reproduces LorentzNet's own printed test numbers exactly from its released scores (`reference/runs/lorentznet/compare.json`). |
| Computed on | all 404,000 jets of `test.h5` (202,086 top, 201,914 QCD) |
| Statistical uncertainty | Poisson bootstrap over test jets, 1000 resamples, seed 20261218; the standard deviation is quoted |
| Reported precision | integer, rounded down |

**Test-sample noise of R30 is large.** At the scoring line, R30 ≈ 3,500, only about 58 of the 201,914 QCD test
jets pass the cut, so R30 carries about 13 % test-sample noise (1/√58). We measured this directly. For the rerun
LorentzNet, R30 = 2040 ± 209 (10.2 %, 99 QCD jets passing), matching the 1/√N expectation. The ± values printed in
the literature are spreads over training seeds on the same fixed test set. They do not include this noise and are
about three times smaller. The record threshold (section 9) allows for both.

Secondary quantities, reported for information only and never used for the score or ranking:
- R50 (1/εB at εS = 0.5; public best 693 ± 17, arXiv:2608.02735v1 Table 4), with its bootstrap uncertainty
  (about 5–6 % at R50 ≈ 500–700);
- AUC (public best 0.9880, arXiv:2510.24066v2 Table 2);
- `R50_etaw`: R50 with QCD jets reweighted to the top |η| distribution;
- R30 and R50 on the 397,704 jets that are not duplicates of train/val jets (section 5).

## 8. Validity checks

`check.py` refuses a submission, with a stated reason and no score, when:

- [x] `predictions.csv` is missing or unreadable, its header is not `event_id,score`, or a row does not have two
      columns;
- [x] an `event_id` is missing, duplicated or not in the test set;
- [x] any score is NaN, infinite or non-numeric;
- [x] the scores take a single value;
- [x] the scores are too coarse at a working point: one tied value holds more than 0.5 % of the signal at εS = 0.3
      or 0.5;
- [x] the separation is implausible: AUC > 0.999, fewer than 20 QCD jets pass at εS = 0.5 (R50 > ~10,000), or
      fewer than 10 pass at εS = 0.3 (R30 > ~20,000). This catches copies of the labels or of the `truth*` fields;
      the best public values are R50 = 693 and R30 = 3,486;
- [x] the scores are not per-jet. The intra-block correlation of within-class score ranks over aligned 10-row
      blocks of `test.h5` exceeds 0.004. Honest taggers measured 0.0004–0.0013, and random scores |ICC| < 0.0008.
      Admixing 2 % of a 10-row block average already gives 0.0053;
- [x] `manifest.json` is missing or malformed, lists any test unit under `training` or `selection`, or lists this
      record's test file as external data;
- [x] `test.h5` on the evaluator does not match the SHA-256 in `data_manifest.json`. This is an evaluator error,
      reported as such.

Recorded but not refused: R50, AUC, R50_etaw and the ratio R50/R50_etaw, the deduplicated-set R30/R50, and the
external data declared.

### Output of `check.py`

The last line is
`{"valid", "level", "verification", "milestone", "score", "improves_record", "message"}`, where:
`level` is `null`, because this checker does not assign an evidence grade. `verification` is the value of
`--verification` (default 0). `score` is the points of section 9.

**Milestones and records only at verification level 2.** Two facts together put this task in that case: the test
labels are public, and test jets are identifiable by content, since the full `test.h5` is public. So a submission's
predictions can encode the labels in ways no check on the predictions can detect (section 13, known gaps).
Following the review of sibling task #2820, `check.py` therefore gives `milestone` (`"above-scoring-line"` or
`"consistent-with-public-best"`) and `improves_record = true` only when run with `--verification 2`. Only the
evaluator sets that flag, after the level 2 procedure of section 12 has passed. At `--verification 0` or `1`, the
verdict always has `milestone: null` and `improves_record: false`. If the numbers would qualify, the message says
so, as "would be ... but milestones and records require verification level 2". Points are reported at every
level.

## 9. Scoring

| Field | Value |
|---|---|
| Points | 0 at the scoring line R30 = 3486, 100 at the strong target R30 = 5000, linear in R30, clipped to [0, 100] |
| Improvement threshold | a record needs **R30 ≥ 5000** (+43 %; at most 40 QCD jets pass the cut, against 58 at the line). The threshold is fixed and equals the strong target, so full points and a record coincide. The bootstrap error of the submission is reported but does not enter the rule. Milestones and records are given only at verification level 2 (sections 8, 12). |
| Milestone `consistent-with-public-best` | 3329 ≤ R30 < 5000, i.e. not below the line by more than its printed training spread (157). The printed values of all other models in section 10 are below 3329. |
| Training spread | the scored value is one trained model. Give the R30 of at least 5 trainings with different seeds, with mean and standard deviation, and say how the submitted one was chosen. The line is a mean of 5 trainings. |
| Ties | results that differ by less than 2σ (bootstrap over test jets) are ties; the earlier submission is listed first |

**How often would the rule give a false record?** Take a model whose true rejection equals that of the line model.
Both values come from the same test jets, so their errors are correlated. For small pass rates the correlation is
about the shared fraction of QCD jets that pass both cuts, ρ = n_common/√(n₁n₂). The chance of R30 ≥ 5000 was
simulated with Poisson counts (single training; line = mean of 5 trainings; seed spread as printed):

| True R30 of the model | ρ = 0 | 0.3 | 0.5 | 0.7 |
|---|---|---|---|---|
| 3486, equal to the line (false record) | 4 % | 2 % | 0.5 % | < 0.1 % |
| 4180 (+20 %) | 20 % | 16 % | 12 % | 7 % |
| 5000 (+43 %) | 52 % | 52 % | 52 % | 52 % |
| 5580 (+60 %) | 73 % | 75 % | 77 % | 80 % |
| 6270 (+80 %) | 88 % | 91 % | 93 % | 95 % |

The value of ρ for two models at the line is not known, since no per-jet scores of the line model are public. For the
LorentzNet rerun and our pilot, which differ much in quality, ρ is 0.2 to 0.4. Trainings of one architecture share
much more: a printed spread of 157 against a test noise of 458 (3486/√57.9) implies ρ ≈ 0.9. So the chance of a false
record is about 2 % or less for ρ ≥ 0.3, similar to a usual one-sided 2σ test (2.3 %), and 4 % in the worst case. The
price is power: a model with a true R30 of exactly 5000 passes only about half of the time. A lower threshold, 4454,
would give a false record in 4 to 7 % of cases for ρ of 0.5 to 0.3. A paired comparison on the same jets would be a
sharper test. If per-jet scores of a model at the line become public, a record claim should include one (QCD jets that
pass one cut and not the other).

## 10. Baselines

All values are on the full official test set (404,000 jets), the same set used by the printed values. Public values
are single models (mean or median run over trainings), none an ensemble. "±" is the spread over trainings as
printed, unless stated. "Verified" means the table was read on arXiv for this task. "Sub-agent" means it was read
only by the literature sub-agent.

| Baseline | R30 | R50 | AUC | Source |
|---|---|---|---|---|
| **Best public result as of 2026-12-18 (scoring line)** | **3486 ± 157** (std of 5 trainings) | 688 ± 9 | 0.9880 | OmniLearned-L (423M parameters, pre-trained on >1B jets from JetClass, JetClass2, AspenOpenJets, ATLAS top tagging, H1, CMS; this dataset not listed), Bhimji, Harris, Mikuni, Nachman, arXiv:2510.24066v2 (26 Mar 2026), Table 2; verified |
| OmniLearned-L, fine-tuned by another group | 3365 (one value, no spread) | 645 | 0.9880 | arXiv:2609.26899v1, table of teacher and student models; independent result, within 1σ of the line; verified |
| OmniLearned-M | 3208 ± 176 | 656 ± 12 | 0.9880 | arXiv:2510.24066v2, Table 2; verified |
| OmniX Jets-only | 3079 ± 49 | 641 ± 14 | 0.9879 | arXiv:2611.31403v1 (23 Nov 2026), Table 6; sub-agent |
| L-GATr-slim-f.t. 48M | 3062 ± 84 | **693 ± 17** (best public R50) | 0.9880 | arXiv:2608.02735v1 (3 Aug 2026), Table 4; verified |
| L-GATr-f.t. | 2894 ± 84 | 651 ± 11 | 0.9879 | arXiv:2411.00446, as printed in arXiv:2510.24066v2 Table 2 and arXiv:2608.02735v1 Table 4 |
| ParT-f.t. (JetClass pre-training) | 2766 ± 130 | 691 ± 15 | 0.9877 | arXiv:2202.03772, Table 5, as printed in arXiv:2510.24066v2 Table 2 |
| Best public without external data | 2264 ± 93 (L-GATr-slim); PELICAN 2250 ± 75 (arXiv:2307.16506v4 Table 1, sub-agent) or 2289 ± 204 as printed in arXiv:2510.24066v2 Table 2 | 546 ± 7 | 0.9869 | arXiv:2512.17011, as printed in arXiv:2608.02735v1 Table 4 |
| LorentzNet (paper) | 2195 ± 173 (6 runs) | 498 ± 18 | 0.9868 | arXiv:2201.08187, Table 1, as printed in arXiv:2510.24066v2 Table 2 |
| **Public model rerun through `check.py`** | **2040 ± 209** (bootstrap) | 497.3 ± 25.5 | 0.9864 | LorentzNet released weights (sdogsq/LorentzNet-release @ 14bbe78, GPL-3.0), forward pass re-implemented in `reference/lorentznet_rerun.py`. The authors' released `score.npy` gives R30 2193, but it is not a one-to-one scoring of `test.h5`. Our re-implementation gives a slightly lower AUC than the authors' scores (0.9864 against 0.9870); the cause is not known. 20 min wall time on 8 shared CPU threads. |
| Internal pilot | 547 ± 30 | 171.7 ± 5.2 | 0.9789 | `reference/pilot_part_mini.py`: 172k-parameter particle transformer with pairwise-interaction bias, 40 constituents, 2,807 steps × 512 (1.2 epochs) in 55 min on 7 threads of a heavily shared 10-core Apple M5; inference 1.6 min |
| Simple reference | 341 ± 14 | 125.3 ± 3.1 | 0.9756 | `reference/simple_reference.py` (hl_bdt): gradient-boosted trees on 10 jet observables, 400k training jets; 4 min features + 14 s fit |
| Mass window only | 44.4 ± 0.7 | 23.9 ± 0.3 | 0.9305 | score = −\|m_jet − 175 GeV\| |
| Nuisance-only (jet pT, η, φ) | 4.2 | 2.4 | 0.5601 | random scores give R30 = 3.3 |
| Strong target | 5000 | | | +43 % over the line; this is also the record threshold. That is more than the whole gain from ParT-f.t. (2022, 2766) to OmniLearned-L (2026, 3486). |

Our own rows are check.py output with 1000 bootstrap resamples (`reference/runs/check_outputs_r30.txt`). The
LorentzNet rerun's printed ± (173) and our bootstrap ± (209) measure different things: training seeds versus test
sample.

| Field | Value |
|---|---|
| Freeze date | 2026-12-18 |
| Scoring line | R30 = 3486 ± 157 (public). The internal pilot (547) is far below. |
| Cost to retrain the reference model | simple reference: about 5 CPU-minutes, < 4 GB RAM. Pilot: 55 min wall time on CPU; peak RAM not measured, about 8 GB estimated from array sizes (CPU-small). The line model (423M parameters, pre-trained on >1B jets) needs GPUs. |

**No resource limit.** The task is the original benchmark, compared with the best public result. Model size and
declared public pre-training data are not limited.

## 11. Submission

| Item | Requirement |
|---|---|
| Predictions | `predictions.csv` of section 4, all 404,000 rows |
| Code | repository or archive, commit hash; trains and predicts from the pinned data |
| Model | trained weights, including any pre-trained backbone |
| Training seed(s) | every seed used |
| Training manifest | `manifest.json` of section 4, including all external data |
| Environment | lock file or container digest |
| Declared resources | the table below |
| Key figure | score distributions of top and QCD jets, and the ROC (1/εB against εS) |
| Attempt log | every configuration evaluated on the test set, not only the best |

| | Inference (full test set) | Training (final model) |
|---|---|---|
| Hardware | `<CPU model and cores / GPU model and count>` | `<same>` |
| Peak memory | `<GB RAM, GB GPU memory>` | `<same>` |
| Disk | `<GB>` | `<same>` |
| Wall time | `<h>` | `<h>` |
| Network needed | no (required) | `<no / what for>` |

## 12. Verification

| Level | What we do | Applies to | Label on the website |
|---|---|---|---|
| 0 | run `check.py` on the submitted predictions | every submission | Self-reported (public-label test set) |
| 1 | rerun the submitted inference code on 20,000 test jets drawn as below, fed in random order in batches of at most 32; every prediction must agree within 1e-3 in score rank quantile, and R50 recomputed on the subset must agree within its bootstrap uncertainty (R30 is too noisy on 20,000 jets: about 3 QCD jets pass) | every submission | Inference-verified |
| 2 | (a) retrain from the submitted code, seeds and `manifest.json` (including declared external data) and recompute R30; it must agree within 2 × √(σ_boot² + σ_seed²); (b) audit the inference code: the score must be computed from the jet's constituents and the trained weights only, with no stored per-event table, no lookup keyed on jet content, row number or `index` (this also excludes memorising the 6,296 test jets duplicated in train/val), and no read of `test.h5` labels or `truth*` columns; the retrained model's predictions are the ones scored | every claimed milestone or record, arranged case by case | Reproduced |

Milestones and records are given only at level 2. `check.py` enforces this through `--verification 2`
(section 8). Only level 2 results are announced as records.

**Drawing the level 1 subset.** 20,000 of the 404,000 test jets (4.95 %) are drawn without replacement with a
PRNG seeded by HMAC-SHA256(secret, submission commit hash) (`level1_subset.py`). The SHA-256 of the secret file is
`54ec7078717d66b5e5d7088b1d643854aee331ea91505ba42fb5f34b95bdedd9`. The secret is published when the round closes.
Feeding the jets in random order and in small batches also tests that the scores are per-jet and do not use file
order (section 4). Some architectures are batch-dependent. In the released LorentzNet, for example, the node mean
divides by the padded batch size: two random batchings of the same 3,000 jets gave a median absolute score
difference of 6.7e-4, with 1 % of jets differing by more than 0.016. Such submissions must provide a per-jet
inference mode (fixed padding) and produce `predictions.csv` with it, so that level 1 can compare like with like.

**Running submitted code.** Untrusted; evaluator sandbox with no network, 4 CPU cores, 16 GB memory, 3 h, with the
pinned data cached locally. Inference on 20,000 jets fits easily for models up to ~50M parameters on CPU. A
423M-parameter model (OmniLearned-L class) may need the GPU route.

**Resource classes.** As in the template: CPU-small / CPU-large / GPU. All public results near the line are in the
GPU class for training.

## 13. Pre-publication checklist (for the proposer)

- [x] Data downloaded from the public entry and checksums match `data_manifest.json` (md5 from the record, SHA-256
  computed).
- [x] `split_check.py` passes (with the 6,296 documented duplicate rows), and fails on a planted leak.
- [x] Best public result as of the freeze date found (section 10). It was not rerun: the pre-trained
  checkpoints are public, but we found no weights fine-tuned on this dataset. A public model (LorentzNet) was rerun through `check.py`.
- [x] Internal pilot done (55 min) and its value entered.
- [x] Cost to retrain the reference model measured and entered in section 10.
- [x] SHA-256 of the level 1 secret published with the task (section 12).
- [x] `tests/` contains, and `check.py` handles correctly (`tests/run_tests.py`, 28 files and 7 direct tests of the record rule, all as expected):
  - [x] the reference submission (accepted), also with rows in random order;
  - [x] a malformed file, a wrong header, a missing event, a duplicated event, an unknown event, NaN and inf
    (refused);
  - [x] constant scores and two-valued scores (refused);
  - [x] predictions copied from the forbidden `truthE` field, from the labels, and from labels with jitter (refused);
  - [x] scores averaged over neighbouring rows of `test.h5`, fully and as a 5 % admixture (refused);
  - [x] a model trained or selected on test units (refused by the manifest check), and a missing manifest;
  - [x] two documented known gaps that are accepted at level 0: a label blend with plausible numbers, and a 2 %
    neighbour-window admixture (R50 +5 %, R30 341 → 361);
  - [x] the record gate: the same above-line file gives `improves_record: false` and `milestone: null` at
    `--verification 0`, and `improves_record: true` only at `--verification 2`;
  - [x] the record threshold: files with 45, 41 and 40 QCD jets above the cut (R30 = 4487, 4925 and 5048) give no
    record, no record and a record at level 2; the last has full points. R30 of exactly 5000 is a record.
- [x] Nuisance-only test: R30 = 4.2 (AUC 0.560), below the simple reference (341).
- [ ] Measurement and fit tasks: not applicable.
- [x] Shortcut review. Refused by `check.py`: copies of the labels or of `truthE`, labels with jitter, constant or
  two-valued scores, averages over neighbouring rows, declared training or selection on test jets. Not detectable from
  the predictions, and therefore left to level 1 or 2: a small neighbour-window admixture, a blend with the public
  labels, memorised duplicate jets, undeclared use of test jets.
- [x] Every required citation of the data record appears in the task.
- [x] Download size and compute in section 3 are measured.

## 14. Sources

- Dataset: G. Kasieczka, T. Plehn, J. Thompson, M. Russell, Top Quark Tagging Reference Dataset, Zenodo,
  doi:10.5281/zenodo.2603256 (v0 2018_03_27, published 2019-03-22), CC BY 4.0.
- A. Butter, G. Kasieczka, T. Plehn, M. Russell et al., The Machine Learning Landscape of Top Taggers,
  SciPost Phys. 7, 014 (2019), arXiv:1902.09914.
- Scoring line (R30, AUC): W. Bhimji, C. Harris, V. Mikuni, B. Nachman, OmniLearned: A Foundation Model Framework
  for All Tasks Involving Jet Physics, arXiv:2510.24066v2 (26 Mar 2026), Table 2.
- Best public R50: L. Favaro, T. Plehn, H. Qu, J. Spinner, Virtues and Vices of Equivariant Transformers,
  arXiv:2608.02735v1 (3 Aug 2026), Table 4.
- H. Qu, C. Li, S. Qian, Particle Transformer for Jet Tagging, arXiv:2202.03772, Table 5.
- Other rows of section 10: arXiv:2611.31403v1 Table 6; arXiv:2512.17011; arXiv:2411.00446; arXiv:2307.16506v4
  Table 1; arXiv:2407.08682 Table 2; arXiv:2404.16091v1 Table 1; arXiv:1902.08570.
- arXiv:2607.23377v2 (25 Aug 2026), Table 3: independent compilation naming the same best R30 and AUC.
- S. Gong et al., An Efficient Lorentz Equivariant Graph Neural Network for Jet Tagging (LorentzNet),
  arXiv:2201.08187, Table 1; code and weights at github.com/sdogsq/LorentzNet-release (GPL-3.0).
- arXiv:2609.26899v1 (independent fine-tuning of OmniLearned-L).
- The fundamental limit of jet tagging, arXiv:2411.02628 (context: a different, generated sample; no numbers on this
  test set).

## 15. Change note

**0.2 (2026-12-27).** Correction of the record rule.
- The text of version 0.1 said that a record needs R30 of about 4450. The checker in effect asked for about 5170,
  because it used the bootstrap error of the submission, which grows with R30. The strong target of 5000 gave
  100 points and no record.
- The threshold is now fixed: a record needs R30 ≥ 5000, the same value as the strong target. Text and checker agree.
- The lower edge of the milestone `consistent-with-public-best` is now fixed at 3329. It was about 2,770, which almost
  included a result from 2022.
- Added: chance of a false record and of a missed one, training spread, an independent value for the line model, a note on the AUC of our
  LorentzNet rerun.
- Recounted from the three files: the 6,296 duplicate rows are confirmed. Their largest possible effect is now stated.
- References to a report that is not in this package are replaced by the information itself.
- Data, split, metric, scoring line and points are unchanged.
