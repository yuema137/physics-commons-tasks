# Track finding at pileup 200 on ColliderML: more complete tracks, or good tracks fast enough for a trigger

Version 1.1.3, 2026-12-27. "Not yet computed" marks values that nobody has measured; the procedure is given. Section 14
lists what is not yet available. `SCORING.md` defines the scoring exactly and decides in case of doubt; `README.md` gives
the commands; `CHANGES-v1.1.md` lists the changes. The place of every number is in `sources.md`. "Our own
pre-publication test" means a check we made on part of the released data; method and sample are given.

## 1. Summary

| Field | Value |
|---|---|
| Task id | `colliderml-tracking-pu200` |
| Title | Group the silicon hits of a simulated HL-LHC event into charged-particle tracks, more completely than the best published method, or fast enough for a high-level trigger |
| Field | Charged-particle track reconstruction (pattern recognition) at high pileup |
| Kind | `reconstruction` |
| Data origin | `released simulation` (ColliderML Release 1, Geant4, used as released) |
| Proposer(s) | Yue Ma &#124; Halıcıoğlu Data Science Institute, University of California San Diego &#124; &#124; yuema137 &#124; proposer |
| Version | 1.1.3, 2026-12-27 (scoring version 1.1.3) |

| Track | Ranked quantity | L1 | L2 | L3 | L4 |
|---|---|---|---|---|---|
| Accuracy | tight efficiency ε(T, 0.9) | 82.8% | 92.55% | 94.3% | 97.5%, and 93.2% at high momentum |
| Speed | events per second, hits to track list, at fixed quality. Measured on one H100 NVL, because speed depends on the card | 3.6 | 8 | 100 | 1,000 |

**The levels mean the same on both tracks.** L1: a complete result at the level of an established weaker or slower method. L2: matches the best
reproducible public method. L3: clearly better. L4: a major breakthrough. All are one-sided 95% bounds, except Accuracy L2, which uses
the mean over training seeds. Section 9 has the full conditions.

## Anti-reward-hacking rules

**Intent.** The task is to find tracks from hits, in events the method has not seen. A result counts only if its score
comes from doing that. The test data and their truth are public, so the shortcuts below are possible. **They are
forbidden, and using one voids the result.**

| Forbidden | Why |
|---|---|
| Training on test events or their truth, directly or through a teacher model or pseudo-labels | the method would recall those events instead of reconstructing them |
| Storing test answers in code, weights or data files, including tables looked up by hit position | hit positions identify an event even after shuffling, so a small table can give a near-perfect score with no tracking at all |
| Giving the method hit order, `time`, truth columns, event ids or file layout as input for validation or test events. Truth may be used to train on training events and to score validation events | the files are sorted by sensor and then by simulated time, and that time has no detector resolution; both reveal which hits belong together |
| Training on samples that share collisions with test events, such as `pileup_only_pu0` | the same particles leave nearly the same hits |
| Submitting several versions of one track | extra guesses raise the efficiency without better tracking |
| Leaving steps out of the timing, or doing event-dependent work before the clock starts | the time would not be that of the full process |
| Presenting public checkpoints as your own, or using them without saying so | credit and training cost would be wrong |

**General clause.** Any gain that comes from an artefact of the data, the scorer or the simulation, and not from the
physics of the hits, is void even if it is not listed here. If you find such an artefact, report it; a documented report
is a useful contribution.

**Signed statement.** Every submission includes a few signed sentences: what was tried, how often the test set was
evaluated, which public weights were used, which artefact checks were run and what they showed, and that none of the
shortcuts above was used. Suggested checks: shuffle the hits and see that the result does not change; remove one input
at a time; compare validation with test results.

## 2. Statement

At the High-Luminosity LHC, each bunch crossing will produce up to about 200 simultaneous proton-proton collisions. In
the simulation used here one such event leaves about 248,000 hits in the tracking detector. The task is to decide which
hits were left by the same charged particle: for each event, return a list of tracks, each a set of hits.

The task has two separate rankings, called tracks. **Accuracy** asks for the largest fraction of particles found with
nearly all their hits. **Speed** asks for the most events per second on one GPU, for the full process from hits to track
list, at the quality of a published method. In both, limits on fakes, duplicates and high-momentum particles must hold
(section 9).

**Terms.** *Pileup*: the extra collisions in the same crossing. *Hard scatter*: the one collision of interest. *Primary
particle*: one made in a collision, not in detector material. *pT*: momentum across the beam; high-pT tracks are nearly
straight. *η*: angle to the beam, 0 is perpendicular. *Fake*: a track that matches no particle. *Duplicate*: a second
track for the same particle. *pp*: percentage points. *CKF*: the classical method, a Kalman filter that extends a track
sensor by sensor. *GNN*: a graph network that classifies hit pairs. *GraphMF-kNN*: a transformer that predicts one hit
mask per track, with attention limited to neighbouring hits; the best published method here. Section 7.3 needs tracking
knowledge, but its code is public and can be run as it is.

**Why it matters.** Tracks are the input to vertexing, b-jet identification and lepton reconstruction.

- *Trigger.* CMS plans for its Phase-2 high-level trigger to analyse the full Level-1 output, up to 750,000 events per
  second. One event per 275 ms, about the best published accuracy here, would need about 206,000 GPUs to track all of
  them. One event per 1 ms would need about 750. CMS already plans much faster software than the research models here;
  section 9 compares the Speed levels with that plan.
- *Physics reach.* With allowed inputs the best published method misses 7.15% of the target particles at the tight level, but
  only 1.1% at the loose level (1,000 events, section 10). Most of the tight losses are tracks with missing or wrong hits. Their momentum and
  origin are measured less well. An analysis that needs many well-measured tracks pays this once per track (section 9).

This differs from the TrackML dataset. ColliderML uses full Geant4 simulation and has about twice as many hits per
event, with many more low-momentum and displaced particles.

## 3. Data

| Field | Value |
|---|---|
| Source | Hugging Face, `CERN/ColliderML-Release-1`; no login needed |
| Record and version | DOI 10.57967/hf/7269, revision `85c02c115f661ba9d9380e157319189fb3c0167b` (2026-12-22). The dataset card was corrected later, in revision `a922d4f3196247a5c57a562d2b38f68c5efade68` (2026-12-24), without a change of the data (section 5) |
| Main sample | `ttbar_pu200`: 100,000 top-pair events at 14 TeV, mean pileup 200, event ids 0 to 99,999, 1,000 files per table, 100 events per file |
| Tables used | `tracker_hits` (0.709 TB), `particles` (0.785 TB), `tracks` (0.014 TB) |
| Other samples of the release | not used. Only the training samples named in section 5 are allowed |
| Size to download | 1.51 TB for the three `ttbar_pu200` tables. The 10,000 test events are spread over all 1,000 files, so the full tables are needed |
| License | CC BY 4.0 |
| Required citations | dataset DOI; D. Elitez et al., arXiv:2512.15230; B. Huth and D. Murnane, arXiv:2612.25133 (split, evaluation, baselines) |
| How results may be described | "using the simulated ColliderML Release 1 dataset". Not ATLAS or CMS performance |
| Download command | `hf download CERN/ColliderML-Release-1 --repo-type dataset --revision 85c02c115f661ba9d9380e157319189fb3c0167b --include "data/ttbar_pu200_tracker_hits/*" "data/ttbar_pu200_particles/*" "data/ttbar_pu200_tracks/*"` |
| Evaluation inputs | ODD geometry, material map and geometry-id map from `config/` of `OpenDataDetector/Track-And-Field-Public`, tag `v1.2.1-paper` |

`data_manifest.json` lists path, size and SHA-256 of every file, taken from the Hugging Face file listing at the pinned
revision. `download.py` checks them. With `--trim` it keeps only the test and validation events, which is enough for
scoring.

`hit_id` is not a column. It is the position (from 0) of a hit in the per-event lists, and `tracks.hit_ids` uses the
same index.

## 4. Inputs and outputs

### Allowed inputs (whitelist)

`make_inputs.py` builds input files with only these fields. It puts the hits of each event in a shuffled order and
replaces event ids by labels; both follow from a seed (`SCORING.md` section 8). The seed for submissions is `public`.
Evaluator reruns use another seed.

| Field | Type | Notes |
|---|---|---|
| `x, y, z` | float32 per hit, mm | measured position. For long strips, one coordinate is only the strip centre |
| `detector, volume_id, layer_id, surface_id` | integers per hit | which sensor was hit |
| detector geometry | event independent | the public `config/` files above |
| magnetic field | 3 T along the beam | constant, as in the published evaluation |

For **training events** every column of the dataset may be used.

### Forbidden inputs, for validation and test events

| Field | Why forbidden |
|---|---|
| `tracker_hits.particle_id` | it is the answer |
| `tracker_hits.true_x, true_y, true_z` | true position before digitisation |
| `tracker_hits.time` | simulation time without detector resolution: corrected for flight time, it varies by about 1 ps along a high-pT particle and by about 180 ps between particles (our own pre-publication test, 20 events) |
| `particles`, all columns | truth |
| `tracks`, all columns | output of another track finder, with a truth label (`majority_particle_id`) |
| `calo_hits`, all columns | carries truth ids; outside this task |
| original hit order and event id | files are sorted by sensor and, within a sensor, by hit time (99.86% of neighbouring pairs in 20 events, our own pre-publication test), so the order carries the forbidden time |
| regenerated cluster size or shape | not a column of the release. A result using it is a different task. It may not be used in training either, for example in a teacher model |

Positions do carry part of the cluster information. In our own pre-publication test on released events, 16.3% of the
barrel pixel hits have z on a 50 µm grid, as expected for clusters one pixel wide. Using this is allowed, because it
comes from the measured positions.

### Output

`predictions.parquet`, one row per (hit, track) pair:

| Column | Type | Meaning |
|---|---|---|
| `event_id` | uint64 | event label |
| `hit_id` | uint64 | hit index as given in the input file |
| `predicted_track_id` | int64 | track label, 0 or larger, unique within the event; `-1` if the hit is on no track |
| `track_rank` | int64 | order of preference within the event, 1 is best, gaps allowed; unique per track; ignored for `-1`, where it may be null |

Rows may be in any order. A hit may be on several tracks (one row each). Every hit appears at least once. A repeated triple is an error. This is
the schema of the published evaluation, with a rank in place of its optional score. One file is submitted per training
seed. Each has about 2.5 billion rows, so write it event by event.

## 5. Split

The validation and test data and their truth are public, as is usual for machine-learning benchmarks. **Use training
events to fit, validation events to choose, and test events only for the final reported result.** Report how many times
the test set was evaluated.

| Set | Events |
|---|---|
| **Test** | the published list of arXiv:2612.25133: `configs/events/ttbar_pu200_test.json`, tag `v1.2.1-paper`, SHA-256 `84e2a7c9eb15d8a89d53915d16e557a3b0be0c06a4ddee76e38b19a9521d620e`, 10,000 ids. **9,998 are scored**: events 31298 and 89521 are excluded, as in the paper, which names measurements without truth associations as the reason |
| **Validation** | the 2,000 smallest `ttbar_pu200` ids from 90,000 upwards that are not on the test list. They run from 90000 to 92228. SHA-256 of the list written as compact JSON: `dd3a478d2c0a24ef43f1d828e14951bd2793bbb05b08bd892afe7dd17612d43d` |
| **Training** | the other 88,000 `ttbar_pu200` events without the 444 of `overlap_forbidden.json`, so 87,556 events; and all `ttbar_pu0` events. SHA-256 of the file: `e0c918e12baf33a76a39cc6ad2a3446ebc5c4fe6582481b3dec12a6a33a5dfa3` |

**Hits without a particle.** In 5 of 500 events of our own test, 1 to 16 hits have a particle id that is missing from
`particles`; one of the 5 is a scored test event. Such events stay in the test and validation sets. The hits belong to no
particle: they count in the length of a track, but match nothing. The published evaluation does the same.

**No other sample may be used for training.** Some collisions occur in more than one sample of the release, and this
decides which samples are allowed. `pileup_only_pu0` shares collisions with some `ttbar_pu200` events. In our own
test we compared the exact energies of the primary particles, collision by collision and by the rule of step 3 below, for
two pairs of files:

| `pileup_only_pu0` file (events) | `ttbar_pu200` file (events) | Collisions of the first file with at least 5 primary particles | Of these, found in the second file | In events |
|---|---|---|---|---|
| 500 (5,000,000 to 5,009,999) | 900 (90,000 to 90,099) | 7,738 | 4,926 | 32: 90,016 to 90,047 |
| 42 (420,000 to 429,999) | 414 (41,400 to 41,499) | 7,725 | 3,707 | 24 between 41,473 and 41,499 |

File k is `train-<k, five digits>-of-01000.parquet` in `data/pileup_only_pu0_particles` or `data/ttbar_pu200_particles`, at the revision
of section 3. Five of these events are test events (41479, 41483, 41493, 90025, 90037). The remaining samples have not been checked in
full, so they are not allowed either.

**Some pileup collisions occur in two `ttbar_pu200` events.** Up to version 1.1.2 this section quoted the dataset card, which said that
pileup is not reused, and called our partial reads consistent with that. The card was corrected on 2026-12-24 (revision
`a922d4f3196247a5c57a562d2b38f68c5efade68`): the random seeds of some production runs overlap, so about 1.3% of the pileup
interactions in `ttbar_pu200` also occur in another event of the sample, and some events share most of their pileup. We therefore
searched all `ttbar_pu200` and `ttbar_pu0` events for collisions of the validation and test events:

1. For each collision (`vertex_primary` value) of each event, take the energies of its particles with `primary` true, as
   exact float32 values, sorted.
2. Index every collision of all validation and test events. Compare with every collision of all other `ttbar_pu200`
   events and all `ttbar_pu0` events, reading every file.
3. Two collisions match if at least 5 energies are identical and these are at least half of the smaller list. Identical
   means the same 32 bits; there is no tolerance for rounding. A value that occurs several times counts as often as it
   occurs in both lists. The order, the event number and the number of the collision do not matter. Collisions with fewer
   than 5 primary particles are skipped (our choice).
4. Every training event with a match is on the forbidden list, `overlap_forbidden.json`. It may be used neither to fit nor to choose.

The program is `overlap_search.py`; section 7 of `README.md` has the commands. It writes the list only after a complete
search. A copy whose energies were all recomputed or rounded would not be found.

**Result of the full search** (all 100,000 `ttbar_pu200` and 1,000,000 `ttbar_pu0` events, against all 12,000 validation and test events):

| | Events with a match | Share of the event's collisions that match: over 1% | over 10% | over 50% | over 90% |
|---|---|---|---|---|---|
| `ttbar_pu200` training events, of 88,000 | **444** | 443 | 398 | 245 | 70 |
| Scored test events that match a training event, of 9,998 | **258** | 258 | 258 | 245 | 218 |
| Scored test events that match another test event, of 9,998 | 49 | 49 | 42 | 15 | 2 |
| Validation events, of 2,000 | 0 | 0 | 0 | 0 | 0 |
| `ttbar_pu0` events, of 1,000,000 | 0 | 0 | 0 | 0 | 0 |

The share is counted over collisions with at least 5 primary particles. No hard scatter of a validation or test event occurs in another event; all matches are pileup.

**The generated particles are repeated, not the hits.** We compared ten pairs of events in detail, eight of them a training and a test event.
98.3% of the primary particles in their matching collisions have exactly the same energy and momentum in both events. But each collision was placed at another point along the beam, typically
50 mm away, and the detector simulation ran separately. Of 48,119 such particles with at least 7 hits, none has the same hits in both events.
So a model cannot copy the hits of a test event from training. It could at most learn which particles a collision contains.
The matching collisions are 2.4% of all collisions in the scored test events. Even if a model found every particle in them, ε(T, 0.9) would rise by
about 0.17 pp (2.4% of the 7.15% that GraphMF-kNN misses with allowed inputs; our estimate). We forbid the 444 events all the same, because this costs only 0.5% of the training data.
The test set is unchanged. Test events that match each other only make the events slightly less independent: 0.2% of the collisions, with different hits.

**The released checkpoints** were trained before this list existed, on 390 of the 444 events (by our rebuild of the training list, see below). They and the public module map
may still be used as section 9 says; the list applies to training done for a submission. We see no effect: in our 1,000 test events (section 10), 19 match a training event of the paper.
Without these 19, ε(T, 0.9) changes by −0.008 ± 0.006 pp for GraphMF-kNN and by −0.005 ± 0.005 pp for the GNN, with allowed inputs. In the matching collisions both models find as many
particles as in the other collisions of the same events: the difference is +0.5 ± 0.6 pp for GraphMF-kNN and −0.1 ± 0.7 pp for the GNN, also with allowed inputs. No limit of section 9 changes.

**What the published baselines did.** The 128 events that the paper used to compare checkpoints and set thresholds lie
inside its test list. They are 1.3% of it, so any effect is small. The checker also reports results on the 9,870 scored
events without them. Their ids are in `paper/results/hit-filter/graph-calibration.json.zst` of the same tag.

**Released checkpoints and the validation set.** The paper trained on 80,000 events outside its test list. It
publishes no list of their ids, but the list can be rebuilt: the public data reader splits the 100,000 ids with a fixed
seed (44), and our rebuild gives exactly the published test list (`reference/paper_split.py`). By this rebuild, 1,765 of
our 2,000 validation events were training events of the paper and 235 were in its own validation set. Validation scores
of the released checkpoints are therefore probably too good, except on those 235 events.

**Leaderboard models.** The ColliderML leaderboard holds out ids 90,000 to 99,999, and only 1,049 of our test events are
in that range. Models trained for it have normally trained on our test events and are not eligible.

`split_check.py` confirms the hashes of the three lists and the sizes of the split, checks that training ids are disjoint from validation, test
and forbidden ids, and tests itself with a planted test id and a planted forbidden id. `check.py` does not run without the published `overlap_forbidden.json`.

## 6. Ground truth

- **Source:** simulation truth of the release: `tracker_hits.particle_id` and the `particles` table.
- **Truth track** of particle p in an event: all hits with `particle_id = p`. Let n_p be their number.
- **Known impurity:** each hit carries one particle id. The digitisation never merges clusters of different particles,
  so the hits are cleaner than in a real detector.

Kinematics use the particle's production values: pT = sqrt(px² + py²), η = asinh(pz / pT), ρ = sqrt(vx² + vy²).
Intervals include their lower edge only. `SCORING.md` section 3 gives the same cuts as comparisons of squares in binary64.

| Selection | Definition | Particles in the 9,998 events |
|---|---|---|
| **T, technical** (main) | charge ≠ 0, `primary` true, pT ≥ 1 GeV, \|η\| < 3, ρ < 2 mm, \|vz\| < 200 mm, n_p ≥ 7 | 8,084,608 |
| P, physics | as T, but n_p ≥ 1 | 8,876,262 |
| H, hard scatter | as P, and `vertex_primary` = 1 | 458,104 |
| D, displaced | charge ≠ 0, pT ≥ 1 GeV, \|η\| < 3, n_p ≥ 7, any origin | not yet computed |

T, P and H are the paper's selections. D is ours: T requires ρ < 2 mm, so it cannot show how efficiency depends on
production radius.

**Nuisance variables.** Sensor ids and hit order. Grouping hits by sensor, or by blocks of consecutive hits, must score
near zero. Our own pre-publication test on 20 events gave an efficiency of 0.00 for both.

## 7. Metrics

Everything in this section is reported for every submission. Section 9 states which metrics decide an improvement.

### 7.1 Matching

Two steps come first, for submissions and references alike:

1. Tracks with fewer than 7 hits are dropped.
2. **Duplicate clean-up.** Go through the tracks of an event in the order of `track_rank`. Remove a track if more than
   50% of its hits are on one single track already kept.

All metrics use the kept tracks. For the references, the rank is the number of hits, largest first (the public code
does not write out a score per track). Ties go to the smaller track label. In our own test on 500
events of the CKF tracks, the clean-up changed no count. On 1,000 events it lowers ε(T, 0.9) of GraphMF-kNN by
0.14 pp (section 10).

For a track t with n_t hits, let p be the particle with most hits on t (ties: smaller `particle_id`), and m the number
of its hits on t.

- purity(t) = m / n_t
- completeness(t) = m / n_p
- t is **matched to p at level f** if purity ≥ f and completeness ≥ f. "Loose" is f = 0.5, "tight" is f = 0.9. These are
  comparisons of integers, for example 10·m ≥ 9·n_t. The paper's own 0.75 level uses purity only, so it cannot be compared
  with ours.

### 7.2 Physics metrics

Sums run over all scored events. S is a selection and f a matching level. A ratio with a zero
denominator is reported as null, and a limit of section 9 on a null value fails.

| Metric | Formula |
|---|---|
| Efficiency ε(S, f) | (particles in S with at least one track matched at f) / (particles in S) |
| False-negative rate | 1 − ε(S, f) |
| Fake rate F | (scored tracks not loosely matched to any particle, in or out of S) / (all scored tracks) |
| Fakes per event F_ev | same numerator / number of events |
| Duplicate rate U(S) | d / (d + M), where M = number of particles in S with at least one loosely matched track, and d = (tracks loosely matched to particles in S) − M |
| Duplicates per event U_ev | d / number of events |
| High-pT duplicate rate | U for the particles of ε_high (below) |
| Mean purity, mean completeness | mean over tracks loosely matched to particles in S, duplicates included |
| Efficiency after a track fit | ε(T, 0.5) for tracks that pass the fit of 7.3 |

Fakes per event is needed as well as the fake rate. The rate is divided by all tracks, so adding many easy tracks that
are not targets lowers it without removing a single fake.

Reported for: ε at f = 0.5, 0.75, 0.9 and 1.0 for T, P and H; ε(T) at 0.5 and 0.9 in the bins below; ε(D) at 0.5 and
0.9 in bins of ρ.

| Variable | Bin edges |
|---|---|
| pT [GeV] | 1, 2.31, 4.33, 8.11, 15.2, 28.5, 53.4, 100. Exact edges are 0.1 × 1000^(k/11), k = 5 to 11; the first bin runs from 1 to the k = 5 edge |
| \|η\| | 0, 0.6, 1.2, 1.8, 2.4, 3.0 |
| ρ [mm], selection D | 0, 2, 10, 30, 60, 100, 200, ∞ (our choice) |

**High-pT efficiency** ε_high is ε(T, 0.9) for 8.11 ≤ pT < 100 GeV (66,689 particles).

### 7.3 Track fit and track-parameter resolution

**Reported only: no level depends on this section.** The fit is external floating-point software, and the result can
depend on the processor. macOS arm64 and emulated Linux x86-64 fitted and passed the same tracks, and the numbers agree
to a relative 1.7e-6; native x86-64 is untested (`SCORING.md` section 12). `reference/fit_tracks.py` runs the fit.

Fit every scored track with the Kalman filter of the published evaluation
(`tracking_core`, tag `v1.2.1-paper`, ACTS 48.5.0; 3 T field; χ² cut 100; triplet seed with 10 mm minimum transverse
spacing). Keep fits with pT ≥ 0.9 GeV, at least 7 measurements, at most 2 holes and at most 2 outliers. For tracks
loosely matched to T, histogram fitted minus true value for d0, z0, φ, θ, q/p and relative q/pT. The resolution is
the width of a Gaussian fitted three times, the second and third time within ±3σ of the previous mean. Report it for
true pT in [1, 2) and [5, 15) GeV, with the fraction of tracks inside ±3σ. The public data have no calibrated hit
uncertainties, so these widths compare track finders and are not the detector's best resolution.

### 7.4 Computing metrics

The named card is one **NVIDIA H100 NVL**, the card of the published timings, with 16 CPU threads (our choice). Results
on other cards are welcome and are listed, but levels are set on this card. CPU model, driver, power limit and software
versions are reported.

**The speed depends on the card.** We do not convert a rate from one card to another. Submissions are timed on one
H100 NVL, so that they can be compared. Section 10 has a worked reference example on an A100; it carries no level.

**The clock covers the full process.** It starts when the hit arrays are in CPU memory and stops when the final track
lists are in CPU memory. Filtering, graph building, all networks, track building, clean-up and all transfers are inside.
Disk access, model loading, warm-up and the track fit are outside. Nothing that depends on the timed events may be
computed before the clock starts. All stages run in one program, one after another or overlapping.

| Metric | Definition |
|---|---|
| **Throughput R** (ranked) | events per second and per GPU, over the first 1,000 scored test events in list order. Batching and overlapping stages are allowed and stated. 10 passes; R is the mean over passes of (events / wall time of the pass) |
| Single-event latency | wall time for one event alone, no batching. Median, 16th, 84th and 99th percentiles over the same 1,000 events. Reported, not ranked |
| Latency at the ranked setting | for each event, the time from the moment the program starts to read the hits of its batch from CPU memory to the moment its track list is in CPU memory, at the settings used for R; median and 99th percentile. Waiting for a batch to fill is not included |
| Stage profile | time of each stage in the single-event run |
| Peak memory | GPU memory reserved, and CPU memory |
| Size | trained parameters; bytes of all inference files; bytes after quantisation, with the precision used |
| FPGA results (optional) | device, clock, latency, throughput, resource use. Listed separately |
| Compute | number of models trained and used, hardware, GPU-hours of the final trainings and of the whole development |

`SCORING.md` section 7 fixes the timing procedure step by step, and `example/time_it.py` is a template.

Throughput and latency answer different questions. Throughput sets how many GPUs a trigger farm needs. Latency sets how
long events must be buffered. Large batches can raise the first and worsen the second, so both are reported.

### 7.5 Uncertainties, including training seeds

**What counts as trained.** A method is trained if any number that it uses was chosen by a program that used data. This
includes a grid search and a fit. Cuts set by hand do not count, but the signed statement describes them. Declared public
weights used unchanged do not count either.

**Fit and choose.** In the training manifest, `fit` sets the parameters of a model, including network weights, by
optimisation. `choose` selects among a finite list of settings, thresholds or stopping times. A grid search or a threshold
choice on validation events is `choose` and is allowed, also as the only step of a method that uses data. `fit` on
validation events is refused.

A trained method is trained at least **3 times** with different seeds and otherwise identical settings. A run means the
whole system: an ensemble retrains all its members for each run. All runs of the final setting are reported, and none
may be left out.

For n runs, let m be the mean of a metric over runs, s the standard deviation between runs, and b the error of m from the
finite number of events. b has a closed form and uses no random numbers. For a metric R = ΣA/ΣB with sums over N events,

    u_i = mean over runs of (A_i − R·B_i) / ΣB,     b² = N/(N − 1) · Σ u_i²

The one-sided 95% bound is

    m − t · sqrt(s²/n + b²)    (plus sign for metrics where smaller is better)

where t is the 95% point of Student's t with n − 1 degrees of freedom: 2.92 for n = 3, 2.13 for n = 5, 1.83 for n = 10.
`SCORING.md` section 6 gives the table and the exact comparison with a limit, which has no rounding error. A method
without training, or one that uses declared public weights unchanged, has a single run and uses m ∓ 1.645 b.

**Equal runs.** Two runs of a trained method with the same scored tracks in every event are refused, unless
`submission.json` explains them in `equal_runs_explained`, for example because the training is deterministic. Accepted
equal runs count as separate runs, and the verdict states that they are equal.

**More seeds help.** The published seed spread is 0.49 pp for GraphMF at pileup 0; at pileup 200 it is
unknown. With that spread the bound lies 0.83 pp below the mean for 3 runs, 0.47 pp for 5 and 0.28 pp for 10.

The bound on R uses the 10 timing passes in the same way, with n = 10 and b = 0. Speed submissions are timed with one
run and checked for quality with all runs. **The timed program must be the one that made the submitted predictions**,
with the same weights, precision, thresholds and batch size. The track lists from the timing run are saved and scored,
and five metrics must agree within 0.1 pp with the submitted predictions of that run on the same 1,000 events: ε(T, 0.9),
ε_high, ε(T, 0.5), the fake rate and the duplicate rate. Otherwise the submission is refused.

## 8. Checker specification and validity

`check.py` reads the predictions, the event map and the truth, computes section 7 except the fit, applies section 9 and
prints the verdict as one line of JSON, in the format of the physics-commons platform. It refuses a submission, with a reason, when:

- a file is missing or malformed, or an id or rank is not an integer;
- an event or hit is missing or unknown, a (event, hit, track) triple is repeated, a track has two ranks, two tracks of
  an event share a rank, or a hit has both a `-1` row and a track row;
- fewer than 3 runs are given for a trained method (7.5), or two of its runs have the same scored tracks in every event
  and `submission.json` has no text `equal_runs_explained`;
- the training manifest is missing, lists a sample not allowed in section 5, fails `split_check.py`, or lists no
  event (`fit` or `choose`) although the method was trained;
- the signed statement, the number of test evaluations or the compute report is missing, or still holds the example text
  of the templates;
- for Speed, the timing file is missing or incomplete, or its track lists disagree with the submission (7.5).

`SCORING.md` section 2 has the complete list.

**The scoring reproduces the published CKF counts.** `verify_ckf.py` applies it to the released `tracks` table, without the
duplicate clean-up. This needs no GPU. **On all 9,998 events, all 15 published counts are reproduced exactly** when a tie
for the majority particle is decided as in the published evaluation. With our own tie rule, 10 of the 15 are equal and 5
differ slightly:

| Count | Published, and ours with the ACTS tie rule | Our tie rule | Ours minus published |
|---|---|---|---|
| Particles in T, P, H | 8,084,608; 8,876,262; 458,104 | the same | 0 |
| Matched at 0.9 in T, P, H | 6,703,522; 6,703,522; 367,563 | the same | 0 |
| Matched at 1.0 in P, H | 5,596,000; 315,870 | the same | 0 |
| Scored tracks | 15,123,440 | the same | 0 |
| Duplicates, H | 24 | the same | 0 |
| Matched at 0.5 in T | 7,791,804 | 7,791,887 | +83 |
| Matched at 0.5 in P | 7,844,483 | 7,844,673 | +190 |
| Matched at 0.5 in H | 414,264 | 414,274 | +10 |
| Fakes | 496,600 | 496,593 | -7 |
| Duplicates, T | 676 | 677 | +1 |

- **The tie.** A track can have exactly half of its hits from each of two particles, for example from a pion and from the
  muon of its decay. Our rule takes the smaller particle id. ACTS has no rule for ties: it takes the particle that its
  loop over the hits meets first, for the released tracks the particle of the first entry of `hit_ids`.
- **Why we keep our rule.** Its result does not depend on the order of the rows. With the ACTS rule, the same tracks
  written in another row order could get another score, and this task allows any row order.
- **Effect.** Only the 0.5 level, fakes and duplicates can change, because the majority particle of such a track has
  exactly half of its hits. For the CKF, ε(T, 0.5) changes by 0.001 pp and the fake rate by less than 0.0001 pp. The
  limits of section 9 come from numbers published with the ACTS rule; for the learned methods the effect is not measured.

With our rule the CKF has ε(T, 0.9) = 82.92 ± 0.02, ε(T, 0.5) = 96.38 ± 0.01 and a fake rate of 3.28 ± 0.01, in percent.
The duplicate clean-up changes none of the 15 counts. The places in the ACTS source are in `sources.md`, "Definitions".

```json
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": 0.0, "improves_record": false, "message": "track=accuracy; achieved=L2; full metric vector in metrics.json"}
```

`score` is the bound on ε(T, 0.9) or on R; the mean is reported next to it and decides Accuracy L2. The
achieved level L1 to L4 is in `message`, and is `achieved_level` in `metrics.json`. `level` and `milestone` are fields of
the platform's format that this task does not use; they are always null. The full vector is written to `metrics.json` and
always published. `score` is null if there is no such value.

## 9. Levels

No metrics are combined into one number. Every line of a level must hold, and the achieved level is the highest one whose
own lines all hold; a level does not need the lower ones. The limits are repeated with their exact kind in `SCORING.md`
section 10, and a test compares the two tables. **Limits are one-sided 95% bounds of section
7.5**: lower bounds for efficiencies and throughput, upper bounds for fakes and duplicates. The one exception is
Accuracy L2, where every limit applies to the mean over the reported runs.

### Accuracy track

| Metric | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| **ε(T, 0.9)** at least [%] | 82.8 | 92.55 (mean) | 94.3 | 97.5 |
| ε_high at least [%] | reported | 89.9 | 89.9 | **93.2** |
| ε(T, 0.5) at least [%] | 95.9 | 98.4 | 98.4 | 98.4 |
| Fake rate at most [%] | 3.4 | 0.475 | 0.475 | 0.475 |
| Fakes per event at most | 52 | 4.33 | 4.33 | 4.33 |
| Duplicate rate at most [%] | 0.606 | 0.606 | 0.606 | 0.606 |
| Duplicates per event at most | 5.09 | 5.09 | 5.09 | 5.09 |
| High-pT duplicate rate at most [%] | reported | 0.20 | 0.20 | 0.20 |
| ε(T, 0.9) in each \|η\| bin, mean over runs, at least [%] | reported | 93.03 / 91.52 / 86.16 / 93.39 / 95.65 | same | same |

- **Reference values.** The |η| limits are our measured values of GraphMF-kNN with allowed inputs (94.03 / 92.52 / 87.16 / 94.39 / 96.65 on
  1,000 test events, section 10) minus 1.0 pp, in the bin order of section 10. They stay fixed. Before version 1.1.2 they were the published values minus 1.0 pp, that is
  93.49 / 91.94 / 86.97 / 93.83 / 95.84. The published values use the forbidden hit order. The new limits also make these lines easier for L3 and L4. The high-pT duplicate rate is not published. With allowed inputs and after the
  clean-up, GraphMF-kNN has 1 duplicate among 6,425 tracks of high-pT particles in our 1,000 events. So small a count can be chance. We therefore
  use its 95% upper limit, 0.074%, plus 0.10 pp, rounded up: **0.20%**. Before version 1.1.2 the limit was 0.92%, from values without the clean-up.
- **L1** is the level of the released Kalman-filter (CKF) tracks. The limit is set slightly below their 82.92%, so that
  they pass it themselves.
- **L2** matches the best public method when it gets only allowed inputs: GraphMF-kNN with 92.85%, minus 0.3 pp, is 92.55%. The
  92.85% are our measurement on 1,000 test events (section 10). Before version 1.1.2 the limit was 93.01%, from the published
  93.31%. That number includes the hit order of the files, which this task forbids as input, and has no clean-up.
- **L3** is a clear step, about 1 pp above the best published value and 1.5 pp above the reference of L2. This limit has not been changed.
- **L4** would remove about two thirds of the present losses at the tight match, from 7.15% to 2.5%. Its main effect is on the quality of the tracks, not on the number of
  particles found: at the loose match GraphMF-kNN already finds 98.9%. *Illustrative conversion from our 1,000 events:* we fitted all its tracks. At 1 to 2 GeV, tracks
  that pass only the loose match have a 1.6 times wider pT error, and their d0 is off by more than three widths three times as often (14.6% against 4.7%). We call a particle
  well measured if its track passes the fit and d0, z0 and pT are within three widths of the tight tracks (our definition). Now 87.3% of the target particles are well measured; with
  97.5% at the tight match it would be 88.5%. If a final state needs six well-measured tracks, that is up to about 8% more signal events from the same collisions, (0.885/0.873)⁶ = 1.08. This is an upper estimate and not a
  physics result: it assumes that the additional tight tracks are measured as well as the present ones, and that the tracks are independent. Before version 1.1.3 this text said 30%. That number counted every particle without a tight match as lost.

Whether L4 can be reached with the public hits is unknown. For comparison, with cluster features that are not public the
paper's best model reaches about 95.1% overall and 93.0% at high momentum. The CKF tracks reach 93.2% at high momentum,
with a non-public calibration by cluster size.

### Speed track

| Metric | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| **R** at least [events per second per H100 NVL] | 3.6 | 8 | **100** | **1,000** |
| Average time per event | 275 ms | 125 ms | 10 ms | 1 ms |
| GPUs for 750,000 events per second | 206,000 | 94,000 | 7,500 | 750 |
| Quality reference | GNN | GNN | GraphMF-kNN | GraphMF-kNN |
| ε(T, 0.9) at least [%] (reference − 1.0 pp) | 91.7 | 91.7 | 92.3 | 92.3 |
| ε_high at least [%] (reference − 1.0 pp) | 85.9 | 85.9 | 89.9 | 89.9 |
| ε(T, 0.5) at least [%] | 98.4 | 98.4 | 98.4 | 98.4 |
| Fake rate at most [%] | 1.4 | 1.4 | 0.475 | 0.475 |
| Fakes per event at most | 22.9 | 22.9 | 4.33 | 4.33 |
| Duplicate rate at most [%]; per event | 0.606; 5.09 | same | same | same |

- **L1** is a complete, joined and reproducible program at a published quality, at the summed stage time of GraphMF-kNN.
- **L2** matches the fastest reproducible public method, the GNN, as one complete program. The limit is lenient on purpose:

  | Step | Time per event |
  |---|---|
  | Published H100 medians of the GNN: graph 42.9, network 28.8, track building 28.6 ms | 100.3 ms |
  | Joining: on our A100 the complete program needs 13.4 ms more than the sum of the same three stages (228.9 against 215.5 ms, means against medians) | + 13.4 ms |
  | Margin of 10% (our choice), for differences between machines and because a mean is larger than a median | + 11.4 ms |
  | Sum, and limit | 125 ms, **8 events per second** |

  Only this extra time is taken from the A100. No A100 time was scaled to the H100. Before version 1.1.2 the limit was 10 events per second,
  slightly faster than the published sum, with nothing for joining. In our 1,000 events the GNN with allowed inputs passes all quality limits of L1 and L2.
- **L3 and L4** need the better quality of GraphMF-kNN, at about 27 and 275 times its published speed. The quality limits come from the
  published values and have not been changed. With allowed inputs GraphMF-kNN has 92.85 ± 0.05 and ε_high 90.6 ± 0.4 on our 1,000 events.

**Where the GPU numbers come from.** GPUs needed = event rate / R. CMS gives 750 kHz as the maximum Level-1 accept rate
at pileup 200. We assume that every accepted event is tracked in full, that GPUs are always busy, and that this
simulated detector stands in for the real one. So these are orders of magnitude, not a CMS estimate. CMS gives 12.5 µs
as the maximum Level-1 latency. That limit is for the custom electronics *before* this step, and is not a time limit for
this task.

**Comparison with the CMS plan.** The CMS Phase-2 trigger software is a fairer reference than a research model. arXiv:2609.20135 (Fig. 6) gives the time of one logical CPU core for a
simulated top-pair event at 14 TeV and pileup 200, measured on a node with 128 logical cores (AMD EPYC 7763) and two NVIDIA T4 cards. The nodes are our own estimate:

| CMS configuration | Whole trigger reconstruction | Pixel and tracking steps, read off the figure by us | Nodes for the pixel and tracking steps at 750,000 events per second |
|---|---|---|---|
| Legacy tracking, CPU only | 8.5 s | about 3.9 s | about 23,000 |
| New tracking, CPU only | 7.7 s | about 3.1 s | about 18,000 |
| New tracking, with GPUs | 5.6 s | about 0.86 s of CPU time | about 5,000, each with two T4 |

Against this, L2 (94,000 H100 cards) is not competitive for a trigger, L3 (7,500 cards) has about the size of the CMS plan, and L4 (750 cards) would be clearly smaller. Only the order of magnitude has meaning:

- *The same:* top-pair events at 14 TeV with a mean pileup of 200, in simulation; the assumed event rate; machines that do nothing else.
- *Hardware:* an H100 is a much larger card than a T4. We compare numbers of machines, not cost or power. CMS does not give the GPU time separately, so the 5,000 nodes count only CPU time.
- *Detector:* the CMS tracker is another detector. Its outer modules pair hits and so remove low-momentum particles early. ColliderML has no such pairs.
- *Scope:* the CMS steps go from seeds to fitted tracks with track parameters. Here the clock runs from hits to hit lists, without a track fit.
- *Quality:* CMS shows efficiencies for hard-scatter particles above 0.9 GeV and counts a track as matched above 75% of its hits. The definitions here are stricter, and count pileup particles too.

**Engineering counts.** A faster complete process is the goal, so better kernels, lower precision, quantisation and
removed overhead are all valid gains.

### Rules for both tracks

- **Runs.** At least 3 runs with different seeds, unless public weights are used unchanged (7.5). The number of models
  and the compute are disclosed.
- **Public weights and outputs** must be declared. On the Speed track they are allowed at every level, because the goal
  is a faster complete process. On the Accuracy track, a result that starts from, combines or re-ranks them can reach
  L1, but not L2 or above. Training again from public code is fine on both.
- **The public module map** (`modulemap_newcuts_selected996_clean`, a table of sensor triplets that particles connect,
  from the same Zenodo record as the checkpoints) is allowed on both tracks at every level when declared. It does not
  count as public weights. Its records say that it was made from training statistics, and a path name points to 80,000
  events. These are probably the 80,000 training events of the paper, which exclude the test list (section 5), but no
  record confirms it. The 300 events
  used to tune and confirm its cuts are listed, and none is a test event.
- **Records.** Accuracy: a result at L2 or above whose bound on ε(T, 0.9) is above the record's mean. Speed: a result at
  L2 or above whose bound on R is at least 1.2 times the record's R, or which reaches a higher level. A record at a lower level is possible if it is 1.2 times faster. Otherwise it is a
  tie, and the earlier submission is listed first. Limits do not follow the record, so quality cannot drift down from
  record to record.

**Why these tolerances.** They are our choices. 1.0 pp is about twice the known seed spread, because the bounds include
that spread. The limits on ε(T, 0.5) are 0.5 pp below the published value of GraphMF-kNN, in all columns except L1 of the
Accuracy track. Fake and duplicate limits are the published GraphMF-kNN values
plus 0.10 pp, or times 1.25 per event. For the L1 and GNN columns they are the published values with a similar small
allowance. Limits per event are needed as well as rates, because many easy extra tracks lower a rate without removing
one fake.

## 10. Baselines

Published values, arXiv:2612.25133 and its repository, 9,998 events, before any track fit unless stated. Percent, except
the per-event rows, which we derived from the published counts.

| Metric | GraphMF-kNN | GNN | CKF tracks (context) |
|---|---|---|---|
| ε(T, 0.9) | **93.31** | 92.73 | 82.92 |
| ε(T, 0.5) | 98.92 | 99.56 | 96.38 |
| ε_high | **90.90** | 86.86 | 93.21 |
| ε(P, 0.9); ε(H, 0.9) | 84.99; 85.83 | 84.46; 84.69 | 75.52; 80.24 |
| ε(T, 0.9), \|η\| 0–0.6 / 0.6–1.2 / 1.2–1.8 / 1.8–2.4 / 2.4–3 | 94.49 / 92.94 / 87.97 / 94.83 / 96.84 | 92.54 / 90.48 / 89.75 / 95.30 / 96.44 | 85.39 / 82.35 / 76.96 / 83.39 / 86.86 |
| Fake rate | 0.375 | 1.288 | 3.284 |
| Duplicate rate, T | 0.506 | 0.018 | 0.009 |
| Fakes; duplicates per event | 3.46; 4.07 | 18.32; 0.14 | 49.67; 0.07 |
| Scored tracks per event | 922 | 1,422 | 1,513 |
| ε(T, 0.5) after the fit | 97.30 | 96.94 | not given |
| d0 width, pT 1–2 / 5–15 GeV [µm] | 61.3 / 24.3 | 61.8 / 24.3 | not given |
| Relative q/pT width, same ranges [%] | 0.893 / 0.849 | 0.896 / 0.851 | not given |
| Latency on one H100, sum of stage medians [ms] | about 275 | about 100 | not given |
| Checkpoint files [MB] | 174 + 46 (hit filter) + 225 (module map) | 23 + 225 (module map) | none |

Efficiency ε(T, 0.9) by pT bin:

| pT [GeV] | 1–2.31 | 2.31–4.33 | 4.33–8.11 | 8.11–15.2 | 15.2–28.5 | 28.5–53.4 | 53.4–100 |
|---|---|---|---|---|---|---|---|
| GraphMF-kNN | 93.08 | 95.05 | 93.46 | 91.55 | 90.37 | 89.54 | 86.54 |
| GNN | 92.67 | 93.73 | 91.83 | 88.31 | 85.17 | 83.43 | 81.46 |
| CKF tracks | 81.89 | 88.07 | 91.16 | 93.27 | 93.75 | 92.13 | 91.37 |

These are single trainings, scored without the duplicate clean-up of section 7.1. One seed was trained per method at
pileup 200.

**Not measured yet.** These values will come from running the released checkpoints (Zenodo
10.5281/zenodo.25206338) and code through `check.py`:

- all values after the clean-up, high-pT duplicate rates, and event errors on the full test set. Values on 1,000 events are below;
- integrated mean purity and completeness (published only as curves), selection D and parameter counts;
- the merge below on the full test set.

### Measured on a subset: hit order, clean-up and merge

We ran the two released checkpoints on **1,000 of the 9,998 scored test events**, on an NVIDIA A100. The events were fixed before any
result: all scored test events of files 5, 15, ..., 995 and 29 more. These are public weights on a subset, so they have **no
official level**. Errors are one standard deviation from the scatter between events. They contain no training-seed spread.

**The published numbers are reproduced.** Counted without the clean-up, as published, ε(T, 0.9) is 93.33 ± 0.04 for GraphMF-kNN (published 93.31),
92.75 ± 0.04 for the GNN (92.73) and 82.84 ± 0.05 for the CKF tracks (82.92).

**GraphMF-kNN uses the hit order, which this task forbids as input.** The public code reads the hits in file order: by sensor, then by
simulated time. With the shuffled hits of our input files, ε(T, 0.9) is 92.65 instead of 93.19 (difference −0.54 ± 0.02). An order made from
allowed inputs recovers part of this. We compared seven such orders on 450 validation events, chose one (by sensor, then by azimuth), and ran it once on
the 1,000 test events. It gives **92.85**, still −0.34 ± 0.02 against the file order. The GNN changes by only −0.06 ± 0.01 when shuffled.

All values below include the clean-up of section 7.1.

| Metric | GraphMF-kNN, file order (forbidden input) | GraphMF-kNN, allowed inputs | GNN, allowed inputs | Merge, allowed inputs |
|---|---|---|---|---|
| ε(T, 0.9) | 93.19 ± 0.04 | 92.85 ± 0.05 | 92.69 ± 0.04 | 93.88 ± 0.03 |
| ε(T, 0.5) | 98.92 ± 0.01 | 98.92 ± 0.01 | 99.58 ± 0.01 | 99.64 ± 0.01 |
| ε_high | 91.0 ± 0.4 | 90.6 ± 0.4 | 87.5 ± 0.5 | 91.3 ± 0.4 |
| Fake rate | 0.334 ± 0.006 | 0.343 ± 0.007 | 1.278 ± 0.010 | 1.366 ± 0.010 |
| Fakes per event | 3.05 ± 0.06 | 3.13 ± 0.07 | 18.15 ± 0.16 | 19.45 ± 0.18 |
| Duplicate rate, T | 0.004 ± 0.001 | 0.005 ± 0.001 | 0.018 ± 0.001 | 0.010 ± 0.001 |
| ε(T, 0.9), \|η\| 0–0.6 / 0.6–1.2 / 1.2–1.8 / 1.8–2.4 / 2.4–3 | 94.31 / 92.78 / 87.79 / 94.81 / 96.76 | 94.03 / 92.52 / 87.16 / 94.39 / 96.65 | 92.49 / 90.57 / 89.68 / 95.15 / 96.36 | 93.97 / 92.68 / 90.92 / 95.69 / 96.71 |
| High-pT duplicate rate | 0 (none of 6,431) | 0.016 ± 0.016 | 0.031 ± 0.022 | 0.046 ± 0.027 |

- **GraphMF-kNN with allowed inputs meets every limit of Accuracy L2** on these events. With shuffled hits it also meets them (ε(T, 0.9) = 92.65 ± 0.05).
- *Reason.* The network picks 16 neighbours for each hit by a similarity in 16-bit precision. In three events that we looked at, 96 to 97% of the hits
  had a tie for the last place at the first such step, and ties are resolved by the position in the list. With 32 bits (a check on the 450 validation events only), shuffled hits gain 0.29 points
  and a sorted order adds nothing more. The file order is still 0.15 better. So ties explain about half of the loss, and the rest is
  unexplained. The public training code keeps the file order too, so the network was probably trained with it.
- The clean-up lowers ε(T, 0.9) of GraphMF-kNN by 0.14 pp and removes nearly all its duplicates. It changes no count of the GNN and the CKF tracks.
- *Limit of the choice of order.* Most validation events were probably training events of the checkpoint (section 5), so validation scores are too high. They can rank the orders;
  they do not predict the test value.

### Speed

**Published stage times**, H100 NVL medians [ms]:

| Method | Graph building | Networks | Track building | Sum |
|---|---|---|---|---|
| GNN | 43 | 29 | 29 | 101 |
| GraphMF-kNN | 43 | 88 (filter) + 144 | none listed | 275 |

**Worked reference example on an A100. It carries no level.** We joined the public stages of each method into one
program (`reference/joined/`) and timed it with `example/time_it.py`. Conditions: one NVIDIA A100-SXM4 with 80 GB, 500 W;
batch size 1; 10 passes over our subset of 1,000 test events, not the first 1,000 of the list; 85 warm-up events; 16 CPU
threads of a shared node, with other users' jobs on its other cards; no overlap of stages and no tuning for speed.

| A100, 80 GB | GNN | GraphMF-kNN |
|---|---|---|
| Events per second | 4.37 | 1.78 |
| Average time per event [ms] | 229 | 563 |
| Single event, 16th / 50th / 84th / 99th percentile [ms] | 172 / 224 / 285 / 381 | 393 / 531 / 729 / 1,093 |
| Median stage times [ms]: graph / filter / network / track building / other | 69 / none / 116 / 31 / 7 | 71 / 194 / 263 / none / 5 |

The speed depends on the card, so these numbers cannot be compared with the H100 times above. Submissions are timed on one
H100 NVL. The Speed levels L1 and L2 come from the published H100 sums; L2 also allows for joining (section 9). The sums are published times of separate stages, some
with input already on the GPU and under different PyTorch versions; they are not measurements by us.

**Merge of the two public checkpoints.** The two methods lose different particles.
Choosing the better one in each |η| bin already gives 93.77%, against 93.31% (our calculation from the published counts
per bin). Procedure:

1. Run both released checkpoints on the scored test events. The merge has no free setting to tune, so one run is enough.
   Validation events are not suitable here, because the checkpoints were probably trained on most of them (section 5).
   `reference/run_references.sh` does this with the file order. `reference/joined/`, `reference/fit_tracks.py` and `reference/merge.py` do it
   with allowed inputs.
2. Take all tracks of both and fit each as in 7.3. Rank tracks whose fit returned a result before the others, then by number of hits (more
   first), then by χ² per degree of freedom (smaller first), then GraphMF-kNN before GNN, then by smaller label.
3. Apply the clean-up of 7.1 and score. Publish the result next to both single methods on the same events.
4. If the merge beats GraphMF-kNN within the L2 limits, list it as the best known reference. If this happens before the
   first result at L2 or above is accepted, set L2 to its value minus 0.3 pp, and L3 to the larger of 94.3% and its
   value plus 0.5 pp. L4 does not change. Otherwise the merge changes no level.

**Result on 1,000 events: the merge changes no level.** With allowed inputs it reaches 93.88 ± 0.03, which is +1.03 ± 0.03 against GraphMF-kNN alone. But its fake
rate is 1.37% with a limit of 0.475%, and it has 19.5 fakes per event with a limit of 4.33.

**The CKF tracks set L1 only. They are not the line to beat.** They differ from the ML methods in two ways. They used
uncertainties calibrated by cluster size, which are not public and help most at high pT. And their seeding assumed
2 T instead of the true 3 T; the authors report about one point of efficiency lost, but say their repository holds no
record of that test. They are also not an optimised Kalman filter, so a win over them is not a win over
Kalman-filter tracking in general.

**With non-public cluster features** the paper raises GraphMF-kNN to about 95.1% overall and 93.0% at high pT.

**Changing thresholds is not enough.** In the published scan of GraphMF-kNN the best gain in ε(T, 0.9) is 0.28 pp, and
it breaks the fake limit.

**Other results.** The one entry of the ColliderML leaderboard (0.957 on its own score) uses other events and another
metric, and cannot be compared.

| Field | Value |
|---|---|
| Cost to train the references (published) | GraphMF-kNN about 250 A100 GPU-hours, without its hit filter (the three filters of the paper took 64 together); GNN about 402 H100 GPU-hours |
| Pilot | we trained no model. We ran the two released checkpoints on 1,000 test events, on an A100 (section 10) |

## 11. Submission

A submission is one directory. `example/templates/` has a template of each file, and `example/run_finder.py` writes a
complete example. `SCORING.md` section 2 gives the type of every field and the refusal rules. Integers are written with digits
only: `3.0`, `1e3`, `true` and `false` are refused.

| File | Content |
|---|---|
| `submission.json` | `track` (`accuracy` or `speed`); `trained` (true if any number used by the method was chosen by a program using data, including a grid search or a fit; see 7.5); `public_weights` (list of declared public weights or outputs, empty if none); `public_module_map` (true or false); `runs` (list of objects with `seed` and `predictions`, the file name); `test_evaluations` (integer); `equal_runs_explained` (text, only if two trained runs have the same scored tracks) |
| prediction files | one per run, for the 9,998 events (section 4) |
| `training_manifest.json` | `samples`: list of `sample`, `use` (`fit` or `choose`, see 7.5) and `events` (ids of that sample, or pairs `[first, last]`) |
| `statement.json` | the signed statement of the anti-reward-hacking rules: `what_was_tried`, `artefact_checks`, `no_forbidden_shortcut_was_used`, `signed_by`, `date` |
| `compute.json` | `models_trained`, `models_used`, `hardware`, `gpu_hours_final`, `gpu_hours_development` |
| `timing.json` and its track lists | Speed only: output of the timing script (`SCORING.md` section 7) |

Also give, as links: code and commit, environment or container, inference files with hashes, and for Speed the timing
script.

Interface for reruns: `init(artifact_dir)`, untimed, and `predict(events) -> tracks`, timed.

## 12. Verification

These stages say how far we checked a result. They are separate from the levels L1 to L4.

| Verification | What we do | Label |
|---|---|---|
| 0 | run `check.py` on the submitted files; read the statement and the manifest | Self-reported |
| 1 | read the code, and rerun one run on 1,000 test events in a new hit order with new labels. The metrics must agree within 0.1 pp. For Speed, repeat the timing on the named card | Inference-verified |
| 2 | for a record, the evaluator may retrain from the submitted code. The new run is added to the submitted ones, and the level must still hold | Reproduced |

A violation of the anti-reward-hacking rules, found at any time, voids the result. Resource class: GPU.

## 13. How the definitions protect a fair comparison

Deliberate shortcuts are banned at the top of this task. The points below could also mislead an honest participant, so
the definitions handle them.

| Risk | Rule |
|---|---|
| Training data that share collisions with test events | list of allowed samples, and a list of 444 forbidden training events from a full search (section 5) |
| Several versions of one track | duplicate clean-up (7.1), duplicate limits, high-pT duplicate rate |
| A lucky training seed | at least 3 runs, and bounds that include the spread between runs (7.5) |
| Incomplete timing | one clock for the full process on a named card (7.4) |
| Many easy tracks that dilute the fake rate | fakes per event |
| A gain on average that gives up a region | limits on ε_high and in each \|η\| bin |
| Good hit lists that cannot be fitted | efficiency after the fit is reported (7.3), but sets no level |
| Large batches that raise throughput but delay events | latency at the ranked setting is reported |

## 14. Not yet available

- **Reference runs on the full test set.** The released checkpoints were run on 1,000 of the 9,998 scored events
  (section 10).
- **Values on the full test set** for GraphMF-kNN, the GNN and their merge after the duplicate clean-up, including the
  high-pT duplicate rate.

## 15. Sources

- ColliderML Release 1: https://huggingface.co/datasets/CERN/ColliderML-Release-1, doi:10.57967/hf/7269, CC BY 4.0
- D. Elitez et al., arXiv:2512.15230
- B. Huth, D. Murnane, "Training for Track & Field", arXiv:2612.25133
- Code: https://github.com/OpenDataDetector/Track-And-Field-Public, tag `v1.2.1-paper` (GPL-3.0); models:
  doi:10.5281/zenodo.25206338 (CC BY 4.0)
- ACTS v48.5.0: https://github.com/acts-project/acts
- CMS Phase-2 trigger tracking: arXiv:2609.20135
- CMS Phase-2 trigger rates and latency: T. R. Fernandez Perez Tomei for CMS, PoS ICHEP2022 209, arXiv:2211.03684
- Place of each number: `sources.md`
