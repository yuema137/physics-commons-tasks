# Sources for `task.md` and `SCORING.md`

Version 1.1, frozen 2026-12-28. "Read" means that we opened the source and found the number at this place. "Measured" means a run of our programs on the public files, on 2026-12-26 unless otherwise dated.

## Data

| Item | Source and place |
|---|---|
| Files, sizes, MD5, DOI, licence CC BY 4.0 | Zenodo API, records 8370883 and 7261921, read 2026-12-26 |
| Event counts 753,467 and 89,339; counts per split; no run in two splits; all keys different; no subrun in both samples | measured on the event tables of all 38 files (`prepare.py truth`, `reference/reference.json`) |
| Simulated neutrinos overlaid on real beam-off data | descriptions of both Zenodo records |
| Exposure ratio of the samples 55.2 ± 1.4 | measured: true electron-neutrino CC events in the active volume, 88,491 and 1,604 (`reference/counts.json`); the error is the statistical error of the smaller number |
| Period of data taking: AUC 0.55 | measured: run numbers of all events in 20 groups of equal size; the share of electron-neutrino events per group is the score. 15% of the inclusive events are in runs without any event of the electron-neutrino sample |
| Using one slice per event loses 11 to 13% of the electron neutrinos | measured on 2,245 events of the electron-neutrino sample and on inclusive file 09, 2026-12-26, before this package; not repeated |
| Muon-neutrino CC total is 1.03 times Wire-Cell's | measured: 224,956 true events in the fiducial volume of the inclusive sample × 0.7574, against 112,185 selected true events (figure legends) / 68% efficiency (text) of arXiv:2110.13978 |
| Subrun number gives the sample (AUC 1.000); run number alone 0.68 | measured on all event records, 2026-12-25 |
| Cosmic-only events | measured: no row in `edep_table`, largest flash above 50 photoelectrons |
| About 95% of the flashes in the beam window come from neutrinos outside the tank | measured on inclusive files 02 and 09: of 14,694 recordings without deposit, 5,877 have a flash above 50 photoelectrons at 3.6 to 5.2 µs. Flashes at 0 to 3 µs in the other recordings come at 1.25% per µs, which gives about 293 accidental ones in the window, 5%. A reviewer found the same for all files (52,330 and about 2,800). Assumes that the time before the beam represents the beam window |
| Cost of an input without light: M 0.038 to 0.028, 2 to 26 recordings kept at 29% efficiency; 0.152 with Pandora's particles | measured on five files with boosted trees, five folds by groups of subruns, best M over the threshold on the test folds, without the beam-off term. With light: Pandora's neutrino slice, flash and light-match score. Without: the five slices with the best `nu_score`; the vertex was still Pandora's, so the true cost is rather larger. 26 of 28 events give a ratio between 3 and 113 (95%, Clopper-Pearson, the two selections taken as independent) |
| Pandora's particles exist only for the slice chosen with light | measured on `nue_NoWire_17`: all 269 checked neutrino slices have particles, none of the 9,509 others |
| Wire-Cell without matching of light: M about 0.28, F about 0.3 | estimate: beam-off events 6.4 and 1.9 divided by 0.026 (arXiv:2012.07928, Table I), everything else unchanged |

## Constants of the scoring

| Item | Source and place |
|---|---|
| 535.5 selected electron neutrinos; dirt 1.0; beam-off 6.4 (all energies, contained and partially contained events) | arXiv:2110.13978, legend of the panel with the shower angle, which has no upper limit in energy (`nueCC_all_costheta.pdf`): read. The energy panel of the same selection ends at 2.5 GeV and shows 486.6 and 4.6 |
| 46% and 82% | arXiv:2110.13978, text on the electron-neutrino selection: read |
| Published numbers below 600 MeV: 91.8 and 61.5 predicted events with and without the excess; beam-off 1.9; dirt 1.0 (without constraints) | arXiv:2110.13978, Table IV (`tab:nueCC_FC_constraint_eventcounts_LEEregion`): read. We use the column **without** constraints, because our simulated counts are also without constraints. With constraints: 34.2 excess and 69.6 predicted events |
| Reference S_ref = 32.5 and T_ref = 53.3 | our calculation (`reference/make_constants.py`): Wire-Cell's efficiency curve (fully and partially contained events) applied to the published spectrum, counted by the energy rule of `SCORING.md`, with no energy bias and 10% resolution; plus the published other background. The published table would give S = 30.3 and T = 61.5, and every F 1.37 times larger. **We chose the stricter reference**, because with the table Wire-Cell itself would get F = 1.0 to 1.4. The paper gives 10 to 15% resolution and about 7% bias to lower energy for contained events (read); with these the factor is 1.24 to 1.08 instead of 1.37 |
| Systematic error 5.0 / 69.6 = 7.2% | same table, column with constraints: read |
| True electron-neutrino spectrum per 100 MeV, and the efficiency curve | arXiv:2110.13978, vector figures `eLEE_model.pdf` and `nueCC_eff_Enu.pdf` in the arXiv source; coordinates of the drawn lines converted to numbers (`reference/wirecell_figures.json`) |
| Share of true energies above 4 GeV (the figure ends there): 1.5% | measured, electron-neutrino sample |
| Excess weights per 50 MeV | arXiv:2110.14080, Fig. 2 (`MiniBooNE_LEE_noErrors.png`), measured in pixels, precision about 0.01. The weights 0.476 and 0.152 come from the ratio of the two lines in `eLEE_model.pdf`, which also agrees with the others within 1% |
| 1,589,065.5 beam-off events with a flash | 6.369e20 POT / 4e12 POT per spill (arXiv:2110.13978, beam description) × 0.998e-2, the share of beam-off events that passes the light filter (arXiv:2012.07928, Table I): read. The threshold of 50 photoelectrons for our events is our choice and may differ from the filter |

`reference/make_constants.py` derives the constants and prints the closure test:

```
closure: energy scale 1.0, resolution 10%: excess 32.5, beam nu_e counted 34.4 (plain cut at 600 MeV: 31.8; published, contained only: 42.6), sensitivity / published table = 1.37
closure: energy scale 1.0, resolution 15%: excess 31.8, beam nu_e counted 38.6 (plain cut at 600 MeV: 34.5; published, contained only: 42.6), sensitivity / published table = 1.20
closure: energy scale 0.93, resolution 10%: excess 33.4, beam nu_e counted 41.6 (plain cut at 600 MeV: 40.9; published, contained only: 42.6), sensitivity / published table = 1.24
closure: energy scale 0.93, resolution 15%: excess 32.8, beam nu_e counted 46.5 (plain cut at 600 MeV: 44.4; published, contained only: 42.6), sensitivity / published table = 1.08
closure: energy scale 0.9, resolution 10%: excess 33.6, beam nu_e counted 45.9 (plain cut at 600 MeV: 45.5; published, contained only: 42.6), sensitivity / published table = 1.15
closure: energy scale 0.9, resolution 15%: excess 33.1, beam nu_e counted 51.0 (plain cut at 600 MeV: 49.5; published, contained only: 42.6), sensitivity / published table = 1.02
excess selected by Wire-Cell on this scale, all energies: 40.5 (published 39.8)
scale 0.9402; T = 1162.2; Wire-Cell efficiency on this spectrum 0.4608; exposure ratio 55.17 +- 1.38; inclusive weight 0.7574
inclusive sample: 8.41e+20 POT, electron-neutrino sample 4.64e+22 POT
```

## Published selections

| Item | Source and place |
|---|---|
| Beam-off events of Note 1123: 16.5 at 6.369e20 POT | its Fig. 34 (p. 67): 1.14 cosmic events at 4.4e19 POT, scaled by 14.5: read and calculated |
| Wire-Cell uses light: matching of charge and light removes cosmic-ray muons by a factor of 30 to 40 | arXiv:2012.07928, text and Table I (0.026 of the events are left by this step): read |
| Note 1123: 56.8% and 91.1%, definitions | MICROBOONE-NOTE-1123-PUB (11 June 2024, 83 pages), pp. 29 (denominator), 50 (fiducial volume), 57 and 66 (values): read in full |
| Note 1123, F about 1.7 (1.4 to 1.9) | our estimate from its Fig. 33 (p. 66) and Fig. 34 (p. 67). Assumes that containment treats both selections alike and that the other background is 0.4 to 1.5 times Wire-Cell's |
| SBND 36.7% / 80.1% | arXiv:2611.25098: read |
| Excess excluded above 99% CL; limited by statistics | arXiv:2412.14407, abstract and conclusion: read |
| Photon pilot: 0.042 with a constant beam-off term, 54 of 7,314 cosmic-only events, 57 published beam-off events, published product 0.028 | measured by us on two inclusive files, 2026-12-26; published values from arXiv:2502.06064. This pilot was not repeated for this package |

## What the published selections used, and what is open (read again on 2026-12-27)

| Item | Source and place |
|---|---|
| Wire-Cell: 46% and 82%; efficiency relative to all true events in the fiducial volume; cut chosen for the largest efficiency × purity | arXiv:2110.13978, text before Fig. 7: read |
| Wire-Cell: beam-off data are part of the background sample that trains the final classifier; dirt and detector variations are simulated | same paper, same text; sections on detector variations and dirt: read |
| Note 1123: 56.8% and 91.1% | p. 57, lines 1134 and 1135: read. The abstract says 57% and 91% |
| Note 1123 uses three wire images, Wire-Cell's in-time and out-of-time tag, and off-beam data for the cosmic background | lines 79 to 86, 868 to 879, 1027 to 1030: read |
| Note 1123 is preliminary | its text plans larger samples of detector variations "prior to publishing these results" (lines 1220 to 1222): read |
| "Open data" in Note 1123 means 4.4e19 POT of real beam data that the collaboration had looked at. It is not the public sample of this task | lines 1329 to 1333: read. That these beam data are not public is our finding from the list of public MicroBooNE records |
| Smaller public samples with wire signals | Zenodo 7262009 (inclusive) and 7262140 (electron neutrinos), 47 GB and 42 GB: read |
| No published selection runs on the files of this task | search on GitHub and the web, 2026-12-27. Nearest: `ubneutrinos/searchingfornues` and `Wouter-VDP/nuecc_python` (Pandora selection, with trained trees). They need the experiment's own ROOT files with other variables. The public samples also exist in the experiment's art/ROOT format, so a port may be possible; we found none |

## Full-data reference and level calibration (validation only)

Implementation: `reference_model/model/`. The corrected validation run was `slice01` (NERSC job 64064893). The [validation diagnostic](reference/evaluate.py) chose the threshold for each half of the validation subrun groups on the other half. The [formal test report](reference/report.json) uses `check.py` with thresholds chosen on the full validation split, not this diagnostic.

**Decisions made after seeing validation results (2026-12-26 to 27).** On ten files the network reached M = 0.174 ± 0.022, below the planned stop threshold of 0.18. We continued because the difference was small compared with the error and the learning curve was rising. The first full-data schedule (20 epochs) diverged; we stopped after 13 to 14 epochs and discarded the models. A six-epoch schedule gave M = 0.176, 0.163 and 0.184. Combining their predictions with the trees gave 0.199. An exploratory fit on validation folds suggested adding a second classifier. Neither that fit nor the earlier 0.199 is the corrected reference.

**Recipe fixed on 2026-12-27.** For each seed i = 1, 2, 3, split the training events by the subrun group in `labels.csv`. The validation runs are separate from both stages.

1. Groups 0–74: train the network for eight epochs (batch 48, peak learning rate 0.001), selecting hard backgrounds after epochs 1 and 4. Use averaged weights after the last epoch, not the best validation epoch. Stop if signal efficiency at background acceptance 0.001 falls below half the previous best for two consecutive epochs. Train the example trees on 170 features for 1,500 rounds, assigning −50 to events without a neutrino slice.
2. Groups 75–99: fit LightGBM on the 170 features plus the two scores, with all signal and background events unweighted. Use 300 rounds, learning rate 0.03, 15 leaves, minimum 60 events per leaf, feature fraction 0.5, bagging fraction 0.8 every round and L2 regularisation 10. Average raw scores for seeds 10i, 10i+1 and 10i+2 within each training. Use the network's energy estimate.

**Slice correction (2026-12-28).** Repeated Pandora slice IDs could leave the top candidate without hits. In the first 512 events of validation shard 3, 483 had repeated IDs; 202 lost all hits of a nonempty top candidate before the fix and none after. This check does not measure a change in M. We cancelled the three runs after epoch 1, rebuilt the network inputs and restarted all seeds without reusing checkpoints or changing the recipe.

| Validation run | M | F | Cosmic-only selected |
|---|---:|---:|---:|
| Full-data example trees (2026-12-27) | 0.180 ± 0.013 | 0.02 | 0 / 8,480 |
| Corrected reference, seed 1 | 0.2026 | 0.1527 | 0 / 8,480 |
| Corrected reference, seed 2 | 0.2131 | 0.2386 | 0 / 8,480 |
| Corrected reference, seed 3 | 0.2225 | 0.2967 | 0 / 8,480 |

**Frozen levels (2026-12-28).** The predeclared rule used the corrected recipe if its mean M exceeded 0.199. It did: R = (0.2026 + 0.2131 + 0.2225) / 3 ≈ 0.212733. L1 was fixed at 0.15. L2 = R × 0.15 / 0.180 ≈ 0.17728, rounded to the nearest hundredth, **0.18**. The informal cross-seed ensemble (validation M = 0.2249) did not enter this calculation. The official three-run score is the median test M, not R. L3 requires measured M ≥ 0.35 and F ≥ 0.7; L4 requires one-sided 95% lower bounds ≥ 0.60 and ≥ 1.7 respectively.

## Earlier five-file runs

These runs use electron-neutrino files 05, 13, 17 and inclusive files 02 and 09.

**Research protocol** (five-fold by run; three folds train, one chooses, one tests; threshold on the validation fold). It uses equal weights for all signal events, not the published spectrum, and no dirt or beam-off background, so **it is not the score of `SCORING.md`**. Errors are 200 bootstrap repeats without retraining. All values are from a complete rerun on 2026-12-26.

| Model | Efficiency | Purity | M |
|---|---:|---:|---:|
| Boosted trees, 170 hit features of one slice | 35.1% | 42.4% | 0.149 ± 0.010 |
| Image network | 30.3% | 42.0% | 0.127 ± 0.009 |
| Both | 34.7% | 43.6% | 0.151 ± 0.010 |
| Both, with dirt and beam-off constants | | | 0.150 ± 0.010 |
| Both, with the penalty for 1 selected of 7,298 cosmic-only events, counted as 218 beam-off events | | about 35% | about 0.12 ± 0.03 (E) |

| Share of the training events (trees) | 1/8 | 1/4 | 1/2 | 1 |
|---|---:|---:|---:|---:|
| M | 0.096 | 0.109 | 0.124 | 0.149 |

Errors 0.007 to 0.010. We did not extrapolate these gains to set the version 1.1 levels. The selection keeps 77 raw background events of the inclusive sample: 41 muon-neutrino CC, 22 neutral current, 14 outside the fiducial volume.

**Example of the package** (official split, `example/`):

52,703 training, 13,240 validation and 31,802 test events. The test events contain 3,281 signal, 28,356 inclusive and 2,406 cosmic-only events.

| Seed | Efficiency | Purity | M | F | Selected background events | Cosmic-only | \|z\| | M under S1, S2, S3 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 26.5% | 55.3% | 0.146 | 0.007 | 12 | 0 | 0.7 | 0.146, 0.152, 0.146 |
| 2 | 27.1% | 57.9% | 0.157 | 0.008 | 11 | 0 | 0.8 | 0.154, 0.160, 0.157 |
| 3 | 27.8% | 56.5% | 0.157 | 0.008 | 12 | 0 | 0.1 | 0.152, 0.163, 0.157 |

With 11 or 12 background events the statistical error of M is about 0.02. The values come from `scoring.py` with the rows of the published truth table that belong to these files. `check.py` gives no verdict for partial data. To save disk space, the features were stored per file;
for four of the five files the predictions of `run_model.py` were compared with them: all 70,164 lines are identical.

**Checks for artefacts** (research protocol, five files):

| Check | Result |
|---|---|
| Training on shuffled labels | AUC 0.494 against the shuffled, 0.466 against the true labels |
| Run, subrun and event number only | AUC 0.49 with a split by run, 0.92 with a random split |
| Number of slices only | AUC 0.50 |
| Number of slices and light flashes, total light | AUC 0.66: physical, because many inclusive neutrinos interact outside the tank |
| Electron neutrinos of the two samples, told apart by the score of the model | AUC 0.501 ± 0.025 |
| the same, by all features | AUC 0.553 ± 0.025, two standard deviations; to be repeated with more files |
| Efficiency for electron neutrinos of the inclusive sample | 58 of 162 = 36%, against 34.7% |

**Expected errors on the test split, and the effect of an unseen beam-off background:** `reference/power.py`, from the counts in `reference/reference.json`; 1,000 draws per row. 30% of the beam-off events are taken below 600 MeV, as for Wire-Cell.

**Best of 20 sets of trainings:** 1 − (1 − 0.24)^20 = 0.996, with the 24% of the row "1.9 times" in `task.md`, section 7. This holds for independent trainings. If all trainings keep the same events, there is nothing to gain.
