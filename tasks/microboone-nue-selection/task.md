# Selecting electron neutrinos in the MicroBooNE detector

Version 1.1, frozen 2026-12-28. `SCORING.md` is the exact definition of the scoring; if this page and `SCORING.md` differ, `SCORING.md` decides. "Our choice" marks a threshold set by this task and not calibrated.
Marks: **P** published, **M** measured by us, **E** our estimate. Every number is traced in `sources.md`.

**Status.** The levels were frozen using validation data (section 10). In one evaluation of the three frozen runs on 281,238 test events, all three met L2. The middle run by M scored M = 0.252240 and F = 0.179138. This is a [self-reported result](reference/report.json), not an independent reproduction or a MicroBooNE collaboration result.

## 1. Summary

| Field | Value |
|---|---|
| Task id | `microboone-nue-selection` |
| Title | Find electron neutrinos in MicroBooNE from the public detector hits, better than the published selections |
| Field | neutrino physics, event reconstruction in liquid argon |
| Kind | `classification`, with one energy estimate per event |
| Data origin | `released simulation`: simulated neutrinos overlaid on real cosmic-ray data |
| Proposer(s) | Yue Ma \| Halıcıoğlu Data Science Institute, University of California San Diego \| \| yuema137 \| proposer |

**Ranked quantity: M = efficiency × purity** of the selected electron neutrinos. **Second quantity: F**, the sensitivity factor for the low-energy excess search below 600 MeV, relative to MicroBooNE's Wire-Cell selection. Next to it stands the **equivalent exposure**: how many times more data Wire-Cell itself would need for the same sensitivity. F is not an exposure, because part of the error does not shrink with more data: F = 1.7 equals 2.1 times the exposure, F = 2 equals 2.8 times.

| Level | M | F below 600 MeV | Further conditions | Meaning |
|---|---|---|---|---|
| **L1** | 0.15 | – | at most 3 cosmic-only events | a simple method, with a margin: our boosted trees reached M = 0.180 ± 0.013 on validation |
| **L2** | 0.18 | – | at most 3 cosmic-only events | **matches our reproducible open-data reference** with the same relative margin: network and trees combined by a second classifier (mean validation M = 0.212733) |
| **L3 candidate** | 0.35 | 0.7 | at most 1 cosmic-only event, 3 trainings | **reaches the published Wire-Cell selection (M = 0.377, F = 1) within statistical errors, from less information.** |
| **L4 candidate** | 0.60, lower bound | 1.7, lower bound (2.1 times the exposure) | as L3, and stable when the hits are shifted | **clearly beyond the best published selection,** Note 1123 (M = 0.517, preliminary; F about 1.7, E), from less information |

L1 to L3 use the measured value; L4 uses a one-sided 95% lower bound. Of three trainings, two must meet every condition; all three are reported. **L3 and L4 are given only after the evaluator has repeated the trainings from the submitted code, with new seeds.**

**No published selection can be reproduced on these files** as far as we know (search of 2026-12-27), so the reference of L2 is ours and not a published one. No full test result was used to set the levels.

**The open files hold less than MicroBooNE itself used.** A result here at the level of a published selection is therefore reached from less information.

| MicroBooNE's published selections used | In this task |
|---|---|
| the charge signal along every wire (Wire-Cell: waveforms; Note 1123: wire images) | only the *hits* found in it: position, time, charge, width. (A smaller public sample with wire signals exists; it is not part of this task) |
| Wire-Cell's three-dimensional reconstruction, its matching of charge with light, and its cosmic-ray tag (both selections) | Pandora's slices and particles, and a list of light flashes |
| real recordings without a neutrino ("beam-off"): to train the final step (Wire-Cell) and to measure this background (both) | not public. Replaced by a published count and a penalty (section 7) |
| simulated neutrinos from outside the tank ("dirt", Wire-Cell) | a published constant |
| MicroBooNE's tuned interaction model with event weights | not public. Only the electron-neutrino spectrum is corrected |
| simulated detector variations, for the systematic errors | not public. Replaced by three simple shifts of the hits (L4) |

**In the other direction, three things are easier here.** (1) The true beam-off background of a selection is not measured; the penalty is easier to avoid for a method that uses light. (2) Training and test events come from the same simulation, so nothing tests a difference between simulation and real data. The published efficiencies and purities also come from simulation, but both selections were compared with real data.
(3) Background events have no tuned interaction model; the total number of muon-neutrino events agrees within 3%, single channels are not checked.

**So every comparison with a published selection is approximate.** The published selections were not rerun on the open files, and cannot be: their programs need the inputs in the left column. Note 1123 is preliminary.

**What the levels do not cover.** The beam-off background that a selection really keeps is not known here: about 50 unseen beam-off events, of 1.6 million, would bring a selection that passes L4 below 0.60 (section 9).

## Anti-reward-hacking rules

**Intent.** The goal is to recognise an electron neutrino from what the detector saw. A higher score reached any other way is worthless for physics, and it is not a result here. **The following are forbidden, and using one voids the result.**

| Forbidden | Why |
|---|---|
| Using labels, scores or any statistic of **test** events for training, tuning, choice of a model or threshold | the labels are public, so nothing but this rule protects the test set |
| Matching test events to the public files, by hit content, key or any other way, to obtain truth | anyone can do this in minutes; it says nothing about physics |
| Using run, subrun or event number, file name, key, row order or shard as model input | **the subrun number alone tells the sample, and so the answer** (AUC 1.000, M; run number alone 0.68, M). The prepared input does not contain them, and the evaluator's program does not pass keys or paths to the model |
| Fixing the selection inside the model, for example with scores 0 and 1, by looking at test events | a cut inside the model is allowed, but it must come from training or validation events |
| Using other events of a batch or a file to judge an event | each event must be judged alone; no program checks this |
| Editing predictions, or making them with anything other than the submitted model | a few edited lines can fake any gain |
| Using the test files or their public originals for unsupervised training or normalisation | the same events are scored |
| Training a model to tell the two simulated samples apart and using it for the score | the gain would come from the simulation, not from the electron. The sample test (section 7) looks for this |
| Undeclared use of outside data, weights or model outputs | declared use is listed separately and gets no level |

**General clause.** Any gain that comes from an artefact of the data, the scorer or the simulation, and not from the physics of the event, is void even if it is not listed above. If you find such an artefact, report it; that is a useful contribution.

**Signed statement.** Every submission says what was tried, including what did not work; how often the test set was evaluated; which outside material was used, or none; which checks against artefacts were made; and that no shortcut was used.

**Rerun and retraining.** The test events and their labels are public. **Running the submitted weights again cannot show that they were trained on test events**: such a model gives the same predictions every time. Therefore:

- L1 and L2 need a rerun of the submitted model on inputs prepared by the evaluator. They rest partly on the signed statement.
- **L3 and L4 need a retraining.** The evaluator deletes all weights and data files that came with the submission, and trains three times from the submitted source code, on training and validation events only. The three seeds are drawn after the submission is frozen. Only these runs decide, and there is one attempt per submission (section 12). The evaluator also reads the code, because no program can find every shortcut.
- **What remains is luck in the test events.** They are the same 281,238 events every time. Whoever tries many methods and looks at their test results will find one that these events favour, and new seeds do not remove that. Only the first rule of the table above and the honest number of test evaluations help against it.

## 2. Statement

MicroBooNE was a tank of 85 tonnes of liquid argon in a neutrino beam at Fermilab. A charged particle leaves a trail of electrons that drift to three planes of wires. The result is three pictures of the event, made of **hits**: wire number, time, and charge.

Most neutrinos in the beam are muon neutrinos. About one in 200 is an electron neutrino; it makes an electron, which starts a shower. The task: **for each recorded event, give a score that is high for an electron neutrino, and an estimate of the neutrino energy.** Events are
dominated by cosmic rays: an event has about 15,000 hits, and most of them have nothing to do with the neutrino.

**Terms.** *Efficiency*: selected electron neutrinos / all electron neutrinos in the fiducial volume. *Purity*: electron neutrinos / all selected events. *Fiducial volume*: the inner part of the tank, 3 cm from the walls. *Charged current (CC)*: the reaction in which the
neutrino turns into its charged partner, here an electron. *Slice*: a group of hits that the public Pandora program assigns to one interaction. *Beam-off*: recordings without a neutrino, only cosmic rays. *POT*: protons on target, the measure of exposure.

**Why it matters.** MiniBooNE saw an unexplained excess of electron-like events at low energy. MicroBooNE was built to test it, and excluded an electron-neutrino explanation (arXiv:2412.14407, above 99% CL; P). Its sensitivity was limited by statistics. For a purely statistical error, efficiency × purity acts like exposure.
The next experiments in the same beam, SBND and ICARUS, use the same technology and need better electron selection.

**What a success would mean.** A better *reconstruction*, shown on open simulation and with open code. **It would not be a new claim about the excess**, and it would not change MicroBooNE's result.

## 3. Data

| Field | Value |
|---|---|
| Source | MicroBooNE public data sets on Zenodo |
| Inclusive sample | DOI [10.5281/zenodo.8370883](https://doi.org/10.5281/zenodo.8370883), 18 HDF5 files `BNB_All_NoWire_*.h5`, 753,467 events, all neutrino types |
| Electron-neutrino sample | DOI [10.5281/zenodo.7261921](https://doi.org/10.5281/zenodo.7261921), 20 HDF5 files `nue_NoWire_*.h5`, 89,339 events |
| Size | 228,087,056,661 bytes. Size and MD5 of every file from Zenodo are in `files.json` |
| Licence | CC BY 4.0. Attribution: MicroBooNE Collaboration, with the two DOIs. See `NOTICE.md` |
| How results may be described | "using MicroBooNE open data", never "a MicroBooNE result" |

All 38 files are part of the task. `prepare.py` turns them into the solver's input (`README.md`). It keeps **every hit of every slice**: keeping only the best slice would lose 11 to 13% of the electron neutrinos (M).

**What the preparation removes:** run, subrun and event numbers, file names, all truth. Both samples are mixed and sorted by a neutral key. Hits are sorted by plane, wire and time, so their order says nothing.
The key is a hash of the public event number. It is meant to avoid accidents, not to keep a secret: anyone could undo it, and that is forbidden.

**What is not public,** and therefore replaced by published numbers, by a penalty, or missing: real beam-off events, events from outside the tank ("dirt"), detector variations, interaction weights, protons on target of the samples.

## 4. Inputs and outputs

**Allowed inputs** are all fields of the prepared files, and nothing else:

| Group | Fields |
|---|---|
| `hit` | `plane`, `wire`, `time` (ticks of 0.5 µs), `integral` (charge), `rms` (width), `slice`, `pfp` (Pandora particle; −1 = none) |
| `slice` | `id`, `pdg` (12 or 14: Pandora's neutrino slice), `nu_score`, `flash_score`, `vtx`, `vtx_wire`, `vtx_time` |
| `pfp` | `id`, `pdg`, `trkshr_score`, `vtx`, `vtx_wire`, `vtx_time` |
| `flash`, `pmt` | time, size and position of light flashes; light per photomultiplier |

Each event is judged alone, without looking at other events of the file or batch. Training may use all truth of **training** and **validation** events, also truth fields of the public files that are not in `labels.csv`, such as the energy per hit.

**Output:** one line per event, `key,score,energy`. The score is any finite number. The energy is the estimated neutrino energy in MeV. The checker sets the threshold itself (section 7).

## 5. Split

The run number decides: no run is in two splits, in either sample. `split.json` lists the runs. The counts below are for **all 38 files** (M):

| Split | Runs | Events | Inclusive | of these cosmic-only | Signal | Signal below 600 MeV | Electron neutrinos in the inclusive sample |
|---|---:|---:|---:|---:|---:|---:|---:|
| Training | 682 | 450,482 | 400,653 | 34,237 | 47,150 | 3,636 | 840 |
| Validation | 197 | 111,086 | 98,327 | 8,480 | 12,049 | 908 | 182 |
| Test | 595 | 281,238 | 254,487 | 21,856 | 25,455 | 2,010 | 468 |

The remaining 4,685 events are electron-neutrino events outside the signal definition; they are predicted but not scored.

- **Unit of independence:** the run. Inside a run, detector conditions are shared; whether one cosmic recording was used for several simulated events is not documented (a check of 3,588 events found no reuse).
- **Large test share: 40% of the run numbers, one third of the events.** Background events limit the measurement: a selection at Wire-Cell's level keeps only about 50 of them in the test split (E).
- **The test data and labels are public.** Report how often the test set was evaluated.

## 6. Ground truth

Signal: a true charged-current electron (anti)neutrino with its vertex in the fiducial volume. Exact conditions are in `SCORING.md`, section 3. Signal is taken from the electron-neutrino sample, background from the inclusive sample. The few true signal events of the inclusive sample are used only for the sample test.

**Weights.** Counts are given at 6.369e20 POT, the exposure of Wire-Cell's result. The true electron-neutrino spectrum is set to the one published by MicroBooNE, because the open simulation lacks MicroBooNE's interaction tune and has fewer low-energy events. The weight of an inclusive event follows from the
ratio of true electron neutrinos in the two samples (55.2 ± 1.4, M).

**Check of this scale (M).** With MicroBooNE's published efficiency curve it gives 40.5 selected excess events; MicroBooNE published 39.8. The efficiency comes out as 46.1%; published 46%.

## 7. Metrics

- **M = efficiency × purity.** The purity includes: other neutrinos (from the inclusive sample), dirt (published constant, 1.0 event), and a beam-off term (published count as a floor, plus a penalty for selected cosmic-only events).
- **F** compares S²/(B + (0.072·B)²) below 600 MeV with the same quantity for Wire-Cell, which we computed by our own counting rule from its published efficiency curve (S = 32.5, B = 53.3). S is the number of excess events for a fixed MiniBooNE-like model, B everything else, including beam electron neutrinos, which no selection can remove. The term 0.072·B is the systematic error of Wire-Cell's prediction after constraints. For a zero
  systematic error F would be exactly the factor in exposure; this value is reported too.
- **Equivalent exposure.** With the fixed error of 7.2%, F grows more slowly than the exposure. Wire-Cell itself could not exceed F = 4.62 with any amount of data; a better selection can, and then no exposure is equivalent. The checker prints the exposure that Wire-Cell itself would need for the same F: F = 1.5 → 1.7 times, 1.7 → 2.1, 2.0 → 2.8, 2.5 → 4.3.
- **Energy.** You supply the energy estimate. To count for S, an event must be below 600 MeV in truth **and** in your estimate; a beam neutrino counts against you if **either** is below. So a tuned energy cannot hide background neutrinos.
- **Threshold.** The checker takes the threshold with the best M on the validation split. A submission cannot give another one. A cut inside the model is possible; it must come from training or validation events.

### The cosmic term: a penalty, not a measurement

In an earlier pilot for photons we used MicroBooNE's published beam-off count as a constant. The selection then seemed to beat the published one (0.042 against 0.028), although it kept 54 of 7,314 recordings in which the simulated neutrino left nothing in the tank. **A constant rewards exactly the methods that fail on cosmic rays.** So here:

- **Cosmic-only events:** 64,573 inclusive events have no simulated energy on any hit and a light flash; 21,856 are in the test split. Their hits are real cosmic rays.
- **Each selected one is counted as 72.7 beam-off events** in M and F, on top of the published count (6.4).
- **Gate:** at most 3 selected for L1 and L2, at most 1 for L3 and L4.

**What this cannot show.** The factor 72.7 is a convention of this task, **not a measured rate**. A real beam-off event that passes the light filter holds a cosmic ray in time with the beam. In our events the flash mostly comes from a simulated neutrino outside the tank: about 95% of the flashes in the beam window (M). A selection that uses light can reject these events more easily than real ones.
So the count of selected events gives **no estimate and no upper limit** of the beam-off background of a selection that uses light, and no statement that it is as clean as Wire-Cell. A selection is only shown to be bad if it keeps several of them. This is one reason why L3 and L4 stay *candidates* (section 9).

**Why light stays in the input.** Without light the hits alone would decide, and the factor would be a fair estimate (36.1 for all 43,961 recordings of the test split without deposit). We tested this (M, five files, trees). At 29% efficiency the trees kept 26 of 14,694 recordings without deposit instead of 2, and the best M fell from 0.038 to 0.028. This is a weak test: with so few events the ratio could be anything from about 3 to 100 (95%), and only one simple method was tried.
Pandora's particles must then be removed too, because Pandora makes them only for the slice that it chose with the help of light. The baseline with particles has 0.152 in the same test, so the loss from 0.152 to 0.028 comes from both. A strong network could recover part of it from the hits, but not the time of a particle.
Wire-Cell and Note 1123 use light. Matching charge and light removes cosmic rays by a factor of 30 to 40 (P). Without this step Wire-Cell itself would fall to about M = 0.28 and F = 0.3 (E, if no other cut made up for it). L3 and L4 would then not compare like with like, and we think that they would hardly be reachable (E).

**The gate and chance.** A selection with Wire-Cell's 6.4 events, counted by our convention, keeps more than one cosmic-only event in 0.4% of the trainings; with the 16.5 events of Note 1123, in 2.2%. The chance that this alone rejects a submission with three trainings is below 1% for the first, and below about 3% for the second even if the trainings fail together.

### Sample test

True electron neutrinos exist in both samples (468 of them in the inclusive test split). A model that recognises electrons selects them equally often in both; a model that recognises the simulated sample does not. The difference must stay within 3 standard deviations. For the 468 events of the test split this is about 7 points of efficiency, so a smaller effect passes unseen. With our baseline the two agree (section 10).

### How often does a selection of a given quality pass?

Simulated from the counts of the test split (E, `reference/power.py`). F has f = 7.2%; the energy estimate has 10% resolution if nothing else is said; beam-off events are Wire-Cell's 6.4 if nothing else is said. "One training" is also the result for three trainings that keep the same events; "two of three" is for independent trainings. Real submissions lie between the two.

| Selection with the true values | M | F | Equivalent exposure | Lower bounds of M and F | L3: one training / two of three | L4: one training / two of three |
|---|---:|---:|---:|---:|---:|---:|
| 0.8 times Wire-Cell's efficiency, same background | 0.29 | 0.7 | 0.7 | 0.27 and 0.5 | 0% / 0% | 0% / 0% |
| 0.9 times | 0.33 | 0.9 | 0.8 | 0.31 and 0.6 | 2% / 0% | 0% / 0% |
| like Wire-Cell | 0.38 | 1.0 | 1.0 | 0.36 and 0.7 | 89% / 97% | 0% / 0% |
| like Wire-Cell, energy resolution 15% | 0.38 | 0.9 | 0.8 | 0.36 and 0.6 | 81% / 91% | 0% / 0% |
| like Note 1123 (16.5 beam-off events) | 0.51 | 1.7 | 2.1 | 0.50 and 1.3 | 94% / 99% | 0% / 0% |
| 1.25 times Wire-Cell's efficiency, same background | 0.49 | 1.3 | 1.4 | 0.47 and 0.9 | 97% / 100% | 0% / 0% |
| 1.9 times Wire-Cell's efficiency below 600 MeV | 0.62 | 2.1 | 3.1 | 0.60 and 1.7 | 100% / 100% | 34% / 27% |
| 2.2 times | 0.62 | 2.6 | 4.5 | 0.61 and 2.1 | 100% / 100% | 84% / 93% |
| 2.2 times, energy resolution 15% | 0.62 | 2.3 | 3.5 | 0.61 and 1.9 | 100% / 100% | 69% / 78% |
| 2.4 times | 0.68 | 2.8 | 5.4 | 0.67 and 2.3 | 100% / 100% | 97% / 100% |
| nearly perfect: 95% efficiency, 10 background events | 0.96 | 6.3 | any | 0.95 and 5.8 | 100% / 100% | 100% / 100% |

- **A selection exactly like Wire-Cell passes L3 in about nine of ten cases,** one with 0.9 times its efficiency almost never. A selection like Note 1123 passes L3 and never L4.
- **L4 needs M of at least 0.62, better 0.64, and a true F of about 2.3 or more** (3.6 times Wire-Cell's exposure), to pass in most cases.
- The errors include signal and background counts, not the common scale (about 5%), not the beam-off background, and not the simulation itself.
- The shift test and the sample test are not simulated here. **The shift test makes L4 harder than the table shows:** one more selected cosmic-only event under one of the shifts lowers M by about 8% (E), and 5% is allowed. Statistical errors (one standard deviation) are 0.006 to 0.010 for M and about 0.2 for F.

## 8. Checker

`check.py` implements `SCORING.md`. The conformance vectors let any other program be tested against the same definition. `conformance/second/` holds a second implementation in C++, written from `SCORING.md` alone without access to the first; it was written by a second AI agent, not by a person. It passed all test values at its first run. Its author also listed unclear places of the text; they are corrected. For version 1.1 the new limits were put into both programs by the same author.

The checker refuses missing or repeated events, NaN, infinity, equal scores, unlisted or changed files, links, template texts, and a missing statement. The rules are numbered in `SCORING.md`. The last line is

```json
{"valid": true, "conditions_met": "L2", "level": "Inference-verified", "verification": 1, "milestone": "L2", "score": 0.26, "F": 0.31, "exposure": 0.26, "improves_record": false, "rule": null, "message": "L3: three runs are needed"}
```

## 9. Levels

| Condition on the test split | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| M | ≥ 0.15 | ≥ 0.18 | ≥ 0.35 | lower bound ≥ 0.60 |
| F, f = 7.2% | – | – | ≥ 0.7 | lower bound ≥ 1.7 |
| selected cosmic-only events | ≤ 3 | ≤ 3 | ≤ 1 | ≤ 1 |
| sample test | ≤ 3σ | ≤ 3σ | ≤ 3σ | ≤ 3σ |
| trainings | 1 or 3 | 1 or 3 | 3 | 3 |
| retraining by the evaluator | – | – | yes | yes |
| stable: M falls by at most 5% and F by at most 10% when the charge of all hits is changed by ±5%, or their width by +5% | – | – | – | yes |

- **How L1 and L2 were set.** L1 was fixed at 0.15. The trees reached validation M = 0.180 ± 0.013. We applied the same ratio to the arithmetic mean of the three reference validation M values: 0.212733 × 0.15 / 0.180 ≈ 0.17728, rounded to the nearest 0.01 gives **L2 = 0.18**. These margins are not confidence bounds.
- **Why L3 is 0.35 and 0.7.** We chose measured-value thresholds that a Wire-Cell-like selection (M = 0.377, F = 1) should usually pass despite statistical fluctuations. In the simulations in section 7, it passes in 89% of single trainings, versus 2% for a selection with 90% of its efficiency at the same background (E, `reference/power.py`).
- **Gap to L3.** Its M threshold is about 0.137 above the reference validation mean. Even the highest validation F of the three trainings, 0.2967, is below half the required 0.7.
- **Statistical rule.** L1, L2 and L3 compare the measured value. L4 compares the one-sided 95% lower bound: signal errors from 100 groups of subruns, and background counts replaced by their exact Poisson upper limit. **This is 95% confidence for the statistical errors counted here. The beam-off background is not included.**
- **What an unseen beam-off background would do** (E, `reference/power.py`; 30% of it below 600 MeV). About 50 unseen events, of 1.6 million, bring a selection that passes L4 below 0.60; about 200 bring it near Wire-Cell in F. The gate cannot exclude either number.

| Beam-off events kept but not seen by the task | like Note 1123: M, F | a selection that passes L4: M, F |
|---:|---:|---:|
| 0 | 0.51, 1.7 | 0.62, 2.3 |
| 50 | 0.48, 1.3 | 0.59, 1.9 |
| 100 | 0.45, 1.1 | 0.56, 1.6 |
| 200 | 0.40, 0.8 | 0.50, 1.1 |

- **Three trainings.** The submission uses the seeds 1, 2 and 3; for L3 and L4 the evaluator repeats them with new seeds (section 12). At least two trainings must meet all conditions; the third is reported too, so a bad training is visible. With "all three", a good selection would often fail by chance. The score is the middle one of the three values of M; it can come from the one run that fails the level.
- **Copies.** Two runs that order the test events in the same way are refused. This is a check for accidental copies; it does not stop a deliberate one. The checker therefore also prints how many test events all three runs select and how many any run selects, and the evaluator looks at these numbers.
- **Methods without randomness.** Three trainings of such a method would be equal, and would be refused. It must let the seed choose something real, for example a random sample, with replacement, of the training runs.
- **Why both numbers.** M can be won with high-energy events alone, which do not matter for the excess.
- **Why L4 is 0.60 and 1.7.** We only checked that nothing makes it certainly impossible: the test split separates it from Note 1123 (standard deviation 0.02 in M), a nearly perfect selection would have M = 0.96 and F = 6.3 in spite of the beam electron neutrinos and the 7.2% error, and one selected cosmic-only event does not exclude it. Whether the hits hold enough information is not known. The best published selection (Note 1123) has M = 0.517 and, by our estimate from its figures, F of about 1.7 (1.4 to 1.9). A lower bound at 0.60 and 1.7 therefore means: better than Note 1123 in both numbers within the statistical errors counted here, as far as its F is known, and if the selection keeps no large beam-off background that this task does not see. No selection is known to reach this, and **L4 may be out of reach** with the open files.
- **"Candidate".** L3 and L4 are results on open simulation. They are confirmed only when the selection has been run on a real beam-off sample and with MicroBooNE's detector variations. Neither is public today.
- The sizes of the shifts, the numbers 3 and 1 of the gate, the rule "two of three", and the margins of L1, L2 and L3 are our choice.

**Is L4 an important advance?** For reconstruction, yes: the best electron-neutrino selection in MicroBooNE, with open code. For the search below 600 MeV the lower bound equals 2.1 times Wire-Cell's exposure (a selection that passes will typically have 3.6 times or more, E), at a systematic error of 7.2% and **without the unknown beam-off background**; 200 unseen events would use up nearly all of this gain. The excess itself is already excluded, so this is a gain in method and not a new result about the excess.

## 10. Published selections and our baseline

| Selection | Efficiency | Purity | M | F | Source |
|---|---:|---:|---:|---:|---|
| Wire-Cell, inclusive | 46% | 82% | 0.377 | 1 (reference) | P, arXiv:2110.13978 |
| Deep-learning inclusive | 56.8% | 91.1% | 0.517 | about 1.7 (E) | P, MICROBOONE-NOTE-1123-PUB (2024, preliminary), pp. 29, 50, 57, 66 |
| SBND, inclusive (another detector) | 36.7% | 80.1% | 0.294 | – | P, arXiv:2611.25098 |
| **Our baseline**, research protocol | 34.7% | 43.6% | 0.151 ± 0.010 | – | M, 5 files, five-fold; no beam-off term |
| **Example of this package**, official split and score | 26 to 28% | 55 to 58% | 0.146, 0.157, 0.157 (each ± 0.02) | 0.01 | M, 5 files, 3 trainings, trees only; no selected cosmic-only event. **A pipeline test, not a level** |

**Differences in definition.** The published selections cannot be rerun on the open files; they are context, not a rerun reference.

| Item | Wire-Cell and Note 1123 | Here | Effect |
|---|---|---|---|
| Signal, denominator | true CC electron neutrino with vertex in the fiducial volume; no preselection | same | none |
| Fiducial volume | 3 cm inside a boundary corrected for space charge | 3 cm inside the plain box, true position | small |
| Interaction model | MicroBooNE tune | electron neutrinos: published spectrum; background: untuned | total muon-neutrino CC count is 1.03 times Wire-Cell's (M); single channels unchecked |
| Beam-off | real data; both use the light to reject cosmic rays. Published counts at 6.369e20 POT: 6.4 (Wire-Cell), 16.5 (Note 1123, from 1.14 at 4.4e19 POT) | published 6.4 as a floor, plus a penalty of 72.7 per selected cosmic-only event | **not comparable**; the true beam-off background of a selection made here is unknown |
| Dirt | simulated; Note 1123 does not mention it | published constant | small |
| Below 600 MeV | Wire-Cell: contained events, reconstructed energy | all events; energy rule of section 7 | Wire-Cell's published table (S = 30.3, B = 61.5) uses another counting. We take the reference in our counting, with a perfect energy scale and 10% resolution. It is 1.37 times more sensitive than the table, so **our F is 1.37 times smaller than with the table**. With the paper's own bias (7%) and resolution (10 to 15%) the factor is 1.08 to 1.24, so our reference is on the strict side |
| Input | wire images; Note 1123 also uses Wire-Cell's cosmic tag | hits only | harder here |

**Full-data reference (validation only, 2026-12-28).** We corrected how the network looks up hits when Pandora repeats a slice ID, then retrained from scratch. A second classifier combines the network and tree scores with 170 event features. Energy comes from the network. For each half of the validation subrun groups we chose the threshold on the other half.

| Training seed | M | F | Selected cosmic-only events |
|---|---:|---:|---:|
| 1 | 0.2026 | 0.1527 | 0 / 8,480 |
| 2 | 0.2131 | 0.2386 | 0 / 8,480 |
| 3 | 0.2225 | 0.2967 | 0 / 8,480 |

The three M values average to 0.212733. Combining predictions across seeds gave M = 0.2249 on validation, an **informal ensemble**, not the calibration value or a submission score. See `sources.md` for the training history.

**Our earlier baseline (5 files).** Boosted trees on hit features of a single slice and a small image network together give the research baseline above. Going from 1/8 to all of these training events raised M from 0.096 to 0.149 (trees). This pilot used a different scoring protocol and did not set the version 1.1 levels.

**Below 600 MeV the baseline is useless** (F about 0.01 to 0.09, M). It keeps 3% of the electron neutrinos of 200 to 400 MeV and 8% of those of 400 to 600 MeV.

**The penalty for cosmic-only events.** The research baseline selects 1 of 7,298 cosmic-only events. In these five files one such event counts as 218 beam-off events, and M falls from 0.151 to about 0.12 (E). The example selects none of 2,406, but its first training gives 0.146. The full test split is nine times larger.

| Field | Value |
|---|---|
| Best public result found | Note 1123, M = 0.517. No journal version found |
| Best reproducible result on the open files | our own reference; no published selection found that runs on them (search of 2026-12-27) |
| Freeze date | 2026-12-28 |

## 11. Submission

- `manifest.json` with the signed statement and SHA-256 of all files; `model/` with code, weights and a `requirements.txt` for extra packages; for each training `run_<k>/` with `val.csv`, `test.csv` and, for L4, the three shifted files.
- `model/` also holds the training code. `sh model/train.sh INPUTS OUT SEED` must make one training from the prepared training and validation events and source code alone, without the shipped weights. It must accept any seed from 0 to 2147483647, and so must `load`. It is required for three runs. `example/model/` shows how.
- A file in `model/` that is neither source code nor a result of the submitted trainings needs a declared origin (`outside_material`).
- Truth of training and validation events that is not in `labels.csv` may be used (section 4). Then `model/` also holds the program that makes it from the public files. For a retraining the evaluator runs this program, checks that it uses no test run, and gives `train.sh` the directory of the result in the variable `EXTRA`.
- One run, or three runs with the seeds 1, 2 and 3; every training that was made for the submission is reported.
- Training log and number of evaluations of the test set.
- Compute: parameters, GPU-hours, hardware.

## 12. Verification

| `verification` | What is done | Label |
|---|---|---|
| 0 | `check.py` on submitted predictions | Self-reported |
| 1 | the evaluator runs the submitted model on inputs prepared by the evaluator, without network and without labels; **L1 and L2 are judged here** | Inference-verified |
| 2 | the evaluator trains three new models from the submitted source code, with new seeds and without test events, and scores them; **L3 and L4 are judged here** | Reproduced |

**Verification 1.** The same weights are run again. M must agree with the submitted value within 0.005 (our choice); otherwise the evaluator's numbers count and the difference is published.

**Verification 2, in this order:**

1. The submission is frozen: the evaluator records the SHA-256 of its `manifest.json`.
2. The evaluator draws three new seeds from 0 to 2147483647, different from each other and from the submitted ones, and records them before the first training. They are published with the result.
3. All weights and data files are deleted from `model/`; only source code stays. Outside material is not used, because a submission with outside material gets no level.
4. `train.sh` runs once per seed, without network, on an input that holds only training and validation events and their labels, and `EXTRA` if the method needs it (section 11).
5. The three new models are run on the validation and test events, for L4 also on the shifted ones, and `check.py` scores them. **Only these three runs decide L3 and L4,** by the same rules: two of three must pass, and the middle M is the score. All three are published.
6. **There is one attempt per submission.** If a training stops with an error, the attempt has failed, unless the evaluator's machine was the cause. A new submission after a failure is possible; the number of earlier attempts is counted and shown.

There is no limit on the difference between submitted and new values, because only the new ones count. Both are published. If the submitted middle M is more than 0.03 higher than the new one, the result is flagged and the submitter is asked for an explanation. The 0.03 is our choice (E); it will be checked with the first real trainings. Resource class: one GPU.

**What this finds.** Verification 1 finds changed predictions, but not a model that was trained on test events. Verification 2 finds that, if only source code is used and the code is read. New seeds also remove the gain from choosing lucky trainings, but not luck in the fixed test events. Neither finds every use of artefacts, for example a model that tells simulated from real hits or uses other events of a batch; the evaluator reads the code for this.

## 13. Limits of the task

- **Simulation.** A model can learn details of the simulation. The shift test and the sample test see only part of this.
- **The period of data taking leaks a little.** The two samples cover slightly different runs, and the hits show the state of the detector, such as dead wires. If a model learned the period perfectly (20 periods), it could tell the samples apart with an AUC of only 0.55 (M). The sample test would see a strong use of this, but not a weak one.
- **The beam-off background is not measured** (section 7). A selection may keep more real cosmic rays than this task can show.
- **Test labels are public.** Neither the predictions nor a rerun of the submitted weights can show misuse; hence the retraining for L3 and L4, and the signed statement. Luck in the fixed test events remains.
- **F refers to an excess model that MicroBooNE has excluded.** It serves as a fixed measure of low-energy performance.
- The scale of all counts rests on Wire-Cell's published numbers and carries about 5%.

## 14. Not yet available

- **Value hashes of the full prepared input** (`index.json`): all 38 files were used, but the splits were merged in separate jobs. A consolidated 48-shard index is not distributed. The full truth table hash is in `reference/reference.json`.
- **Note 1123's F** is our reading of figures, not a published value.
- Whether cosmic recordings are reused between events in all files. In a separate check of 3,588 events, only one real hit in 55 million was shared by two events. Whether the authors of Note 1123 used simulated events that are in the public files.

## 15. References

- MicroBooNE Collaboration, open data sets: DOI 10.5281/zenodo.8370883 (2023) and 10.5281/zenodo.7261921 (2022), CC BY 4.0
- MicroBooNE Collaboration, "Search for an anomalous excess of inclusive charged-current νe interactions in the MicroBooNE experiment using Wire-Cell reconstruction", arXiv:2110.13978
- MicroBooNE Collaboration, "Search for an anomalous excess of charged-current quasielastic νe interactions with the MicroBooNE experiment using Deep-Learning-based reconstruction", arXiv:2110.14080 (excess model, Fig. 2)
- MicroBooNE Collaboration, MICROBOONE-NOTE-1123-PUB / FERMILAB-FN-1257-PPD-V (2024), DOI 10.2172/2406059
- MicroBooNE Collaboration, arXiv:2412.14407 (final excess result) and arXiv:2512.07159 (sterile neutrinos)
- MicroBooNE Collaboration, arXiv:2012.07928 (beam-off rate after the light filter)
- SBND Collaboration, arXiv:2611.25098
