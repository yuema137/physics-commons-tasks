# Sources for `task.md`

Version 1.1.3, 2026-12-27. Sources were read on 2026-12-23 to 27. "Paper" is arXiv:2612.25133v1
(https://arxiv.org/pdf/2612.25133). "Repo" is https://github.com/OpenDataDetector/Track-And-Field-Public at tag
`v1.2.1-paper`; raw files are under
https://raw.githubusercontent.com/OpenDataDetector/Track-And-Field-Public/v1.2.1-paper/ . "Card" is the README of
https://huggingface.co/datasets/CERN/ColliderML-Release-1 . "Derived" means our arithmetic on published numbers. "Own
test" means our own pre-publication test on part of the released data, listed near the end.

## Motivation

| Statement | Place |
|---|---|
| Legacy tracking takes about 50% of the HLT computing budget | https://arxiv.org/pdf/2609.20135, paragraph on the "legacy" Phase-2 configuration, before Fig. 2 |
| Pileup up to 200; about 248,000 hits per event | Paper, sections 1 and 3 |
| About twice the hits of TrackML; more low-momentum and displaced particles | Paper, section 3 and Fig. 1 |
| Level-1 accept rate up to 750 kHz at pileup 200 (500 kHz at 140; 100 kHz in Phase 1); high-level trigger analyses the full Level-1 output; high-level output 7.5 kHz; maximum Level-1 latency 12.5 µs, custom electronics | T. R. Fernandez Perez Tomei on behalf of the CMS Collaboration, PoS ICHEP2022 209, https://arxiv.org/pdf/2211.03684, section 1 and Table 1 (read in full text). It cites the CMS DAQ-HLT Technical Design Report, which we did not open |
| GPUs needed: 750; 7,500; 93,750; 206,250 at 1, 10, 125, 275 ms | Derived: 750,000 per second × time per event. Assumes one event at a time and full use of each GPU |
| CMS trigger: 8,482, 7,674 and 5,598 ms per event and logical core; node with 128 logical cores and two T4; matching above 75% of the hits; hard-scatter particles above 0.9 GeV | arXiv:2609.20135, Fig. 6 (printed totals), section 3.4, start of section 3, labels of Figs. 3 to 5 |
| Pixel and tracking steps about 3.9, 3.1 and 0.86 s | Read by us off the bars of Fig. 6. Consistent with Table 1 (pixels -6% and -93%, tracking -35% and -64%) |
| About 23,000, 18,000 and 5,000 nodes | Derived: 750,000 per second × time / 128 cores |
| (0.885/0.873)^6 = 1.08 | Derived from own test 24, with unrounded 0.8847 and 0.8734 |

## Data

| Statement | Place |
|---|---|
| DOI, CC BY 4.0, sample table, event counts | Card, "Available Data" and citation block |
| Some pileup occurs in two events: 1.3% of the interactions of `ttbar_pu200`; overlapping random seeds | Card at revision `a922d4f3196247a5c57a562d2b38f68c5efade68` (2026-12-24), text after the sample table. It replaces the statement that pileup is not reused. That revision changes only the card |
| Not gated; revision `85c02c11...` | https://huggingface.co/api/datasets/CERN/ColliderML-Release-1 and `/commits/main` |
| Table sizes 0.709, 0.785, 0.014 TB; 1,000 files each | API `/tree/main/data/ttbar_pu200_<table>?limit=1000`, sum of `size` |
| 100 events per file; column names and types | Parquet footers of `train-00000-of-01000.parquet` for the three tables, at the pinned revision |
| `hit_id` is the list position | Repo `docs/predictions_schema.md`, "`hit_id` convention" |
| 3 T field | Paper, section 3; arXiv:2512.15230, detector section |
| Hits sorted by sensor and, within a sensor, by time (99.86% of pairs, 20 events) | Own test 1 |
| Collisions of `pileup_only_pu0` that also occur in `ttbar_pu200`; no match among 1,800 `pu200` events, nor between 20,000 `ttbar_pu0` and 1,100 `ttbar_pu200` events | Own tests 3 and 4 |
| `time` has no detector resolution: about 1.1 ps spread along a high-pT particle, 180 ps between particles | Own test 2; column described as "Hit time (ns)" in the Card |
| 16.3% of barrel pixel hits on a 50 µm grid in z | Own test 5 |
| ML methods read positions only; cluster shape not public | Paper, section 5 (opening) and Appendix A.1 |

## Split

| Statement | Place |
|---|---|
| 10,000 test ids; seed 44; exclusion of 31298 and 89521 | Repo `configs/events/ttbar_pu200_test.json` (59,296 bytes; hash computed by us) |
| Test ids present in all 1,000 files; 1,049 ids in 90,000-99,999 | Derived from that file |
| 80,000 training, 128 development, 10,000 test events | Paper, section 3 |
| All 128 development events are among the scored events | Repo `AUDIT.md`, Gap 16; confirmed by us by intersecting `paper/results/hit-filter/graph-calibration.json.zst` (`per_event[].event_id`) with the test list |
| Leaderboard range 90,000-100,000 (end excluded) | https://github.com/OpenDataDetector/ColliderML, `colliderml/tasks/tracking/task.py`, `eval_event_range` |
| Validation list: 2,000 ids, 90000 to 92228, and its SHA-256 | computed by us from the test list; hash of the compact JSON array, `separators=(',',':')` |
| No published list of the 80,000 training ids, but it can be rebuilt | Repo at the tag: no such file name. `reference/paper_split.py`: seed 44 and torch's random split give the published test list exactly; the 80,000 and 10,000 other ids follow |

## Definitions

| Statement | Place |
|---|---|
| Purity, completeness, double matching, efficiency, fake rate, duplicate rate | Paper, section 4 |
| Selections | Paper, Table 1; Repo `packages/tracking_core/src/tracking_core/eval.py`, `selection_cuts`; constants in `definitions.py` |
| Matching algorithm, majority particle, inclusive (≥) thresholds | ACTS v48.5.0, `Examples/Algorithms/TruthTracking/ActsExamples/TruthTracking/TrackTruthMatcher.cpp` |
| ACTS has no rule for a tie of the majority particle: particles are listed in the order in which `trackStatesReversed()` meets them, then sorted by number of hits only, and the first is taken | ACTS v48.5.0, commit `d35415515312f54b1744afb4d7b1a8531fbad765`: `Examples/Framework/src/Validation/TrackClassification.cpp`, lines 24-42 and 96-125; `TrackTruthMatcher.cpp`, lines 83-84 |
| For the released CKF tracks this is the particle of the first entry of `hit_ids`: the list is reversed once when it becomes a prototrack, and read backwards in the matching | Same commit: `Examples/Io/Arrow/src/ColliderMLRelease1InputConverter.cpp`, from line 632 (hits in file order); `TrajectoriesToProtoTracks.cpp`, lines 38-48; `ProtoTracksToTracks.cpp`, lines 66-75. Repo, commit `ff1d4b0b3cbf7a9556e617da5791cf3aee568318`: `eval.py`, lines 300, 307 and 461. The CKF is the `reference` sample there: `paper/results/highpt/README.md` |
| The `primary` column decides which particles count as secondary in the published evaluation | Same commit: `ColliderMLRelease1InputConverter.cpp`, lines 353-358 |
| Lower edge included, upper edge excluded | ACTS v48.5.0, `ParticleSelector.cpp`, `within` |
| Fakes matched against all particles | Paper, section 4; `eval.py`, `_add_matching_writers` |
| Tracks need at least 7 hits; fit settings and cuts | Paper, section 4; Repo `definitions.py`, `eval.py` |
| Resolution: three Gaussian fits, ±3σ, windows 1-2 and 5-15 GeV | Repo `packages/tracking_core/README.md`, "Residuals and saved results"; Paper, Table F4 |
| pT bin edges | Repo `paper/results/pattern-recognition/logpt-pu200.json`, `edges` |
| Hits whose particle is not in the table belong to no particle, but count in the track length | ACTS v48.5.0, `Examples/Io/Arrow/src/ColliderMLRelease1InputConverter.cpp` (no entry in the measurement-particle map) and `TrackTruthMatcher.cpp` (`nMeasurements`) |
| The paper's 0.75 level uses purity only | Repo `definitions.py`, `WORKING_POINTS` |

Our own additions, not in the paper: fakes and duplicates per event, selection D and its ρ bins, end-to-end latency,
event errors, the seed-aware bounds, the duplicate clean-up, the validation set, and all levels,
tolerances and limits.

The duplicate rate in `task.md` is the paper's text definition, d / (d + matched). It reproduces the paper's Table 2.
The `duplicate_rate` totals stored in the repository snapshot use a slightly larger denominator, which includes fakes.

## Baseline numbers

| Numbers | Place |
|---|---|
| ε at 0.5 and 0.9, fake and duplicate rates, selection T | Paper, Table 2 |
| ε for P and H | Paper, Table F1 |
| The published counts in section 8 of `task.md` | Repo `paper/results/pattern-recognition/detailed-pu200.json.zst`, model "Published tracks", `rates` |
| ε in pT bins | Paper, Table 3 (1-2.3, 8.1-15.2); others derived from `logpt-pu200.json` |
| ε_high: 60,621, 57,926 and 62,160 of 66,689 | Derived from `logpt-pu200.json`, last four bins. The paper's text gives 90.89, 86.85 and 93.21 |
| ε in \|η\| bins | Derived from `detailed-pu200.json.zst`, `proto@tight/trackeff_vs_eta`, 40 bins merged |
| Fakes, duplicates, tracks per event | Derived: counts in `detailed-pu200.json.zst` divided by 9,998 |
| Efficiency after the fit | Paper, Table 4 |
| Resolutions | Paper, Table F4 |
| Latency 100 and 275 ms; stage values; timing boundaries | Paper, Fig. 13, Table G1, Appendix G.1 |
| GNN stage medians 42.916, 28.781 and 28.638 ms, sum 100.3 ms (Speed L2) | Repo `paper/results/compute-performance/latency-h100-nvl.csv`, rows `modulemap`, `gnn128`, `fastwalk` |
| The public code sorts the hits by their row number, computes the neighbour search under 16-bit autocast, and has no step that shuffles the hits | Repo, read by us: graph builder, `adapt_graph`, training loops, dynamic kNN encoder. The training caches are not public |
| Checkpoint sizes: 174,220,033; 45,847,757; 23,392,404 bytes; module map 210,747,147 + 14,349,292 bytes | Repo `models/manifest.json`, `size_bytes`. Files may hold more than the inference weights: not verified |
| Training cost: about 250 A100 GPU-hours; 401.8 H100 GPU-hours | Paper, Appendix G.2 |
| Seed standard deviation 0.49 and 0.32 points at pileup 0; one seed at pileup 200 | Paper, Appendix C.1 and section 7.1 |
| CKF: 2 T seeding, about one point, 64 events; cluster-size uncertainties | Paper, section 5.1. No record of the test in the repository: `AUDIT.md`, Gap 15 |
| Cluster features: +1.75 points overall (93.31 + 1.75 = 95.06, derived), 93.01% at high pT | Paper, Appendix A.1 |
| Duplicate rate of GraphMF-kNN for hard-scatter particles: 3,474 / 425,326 = 0.82% | Repo `detailed-pu200.json.zst`, model "EdgeGeo + dynamic kNN", `physics_hs`, `duplicate_rate`. The total may include a few fakes |
| Module map made from training statistics; path name `native_80k` | Repo `models/manifest.json`, entries `modulemap.newcuts.selected996-clean.*`; `paper/results/module-maps/provenance/selected_996_python_clean.resolved.yaml` |
| 100 tuning and 200 confirmation events of the module map, none on the test list | Repo `paper/results/module-maps/inputs/pareto_counts.json.zst`, `selection`; compared by us with the test list |
| Three hit filters took 64 A100 GPU-hours together, not included in the 250 | Paper, Appendix G.2 |
| Digitisation never merges clusters | Paper, Appendix A.1 |
| Leaderboard entry 0.957 | https://huggingface.co/datasets/CERN/colliderml-benchmark-results, `results/tracking/murnanedaniel/c32620fd3f30.json` |

## Our own pre-publication tests

All tests read released files at the pinned revision. No model was trained. Tests 14 to 18 ran the two released checkpoints.

| # | Test | Sample | Result |
|---|---|---|---|
| 1 | Hit order: compare neighbouring hits within a sensor | 20 `ttbar_pu200` events, 5.18 million hits | 99.86% of neighbouring pairs in increasing time |
| 2 | Hit time minus straight-line flight time, for high-pT particles | the same 20 events | median spread 1.1 ps along one particle, 180 ps between particles |
| 3 | Shared collisions by the rule of `task.md` section 5: exact float32 energies of primary particles, `pileup_only_pu0` files 500 and 42 against `ttbar_pu200` files 900 and 414. Counted by `tests/overlap_brute_force.py`, and equal in `overlap_search.py --control` | 7,738 and 7,725 collisions with at least 5 primary particles | 4,926 and 3,707 also occur in `ttbar_pu200`, in 32 and 24 events; 5 of these are on the test list. Version 1.0 gave 4,924 of 7,779 and 3,706 of 7,767, by a short key (two largest energies and number of particles), see `CHANGES-v1.1.md` row 4a. A coarser search by particle counts, in every second file, found 121 such events among 50,000 of `ttbar_pu200`, 37 among 5,000 of `ggf_pu200` and 23 among 5,000 of `zee_pu200` |
| 4 | Comparison by the short key of version 1.0 (two largest energies and number of primary particles) inside the `pu200` samples, and of hard scatters in `ttbar_pu0` and `ttbar_pu200` | 18 files with 1,800 `pu200` events; 20,000 and 1,100 events | no match in either. For `ggf`, one hard scatter occurs in both the `pu0` and the `pu200` sample (3,000 and 200 events read) |
| 5 | z positions of barrel pixel hits on a 50 µm grid | within `ttbar_pu200` events 0 to 99 | 16.3% |
| 6 | Separate short scorer on the released CKF tracks | 100 events | tight 82.72 ± 0.14, loose 96.28 ± 0.06, 806 particles in T per event; the duplicate clean-up changes no metric |
| 7 | Hits grouped by sensor, or in file-order blocks of 12 | 20 events | efficiency 0.00 at both levels |
| 8 | `verify_ckf.py --all-events --edges` on files 587, 625, 644, 799, 969 | 500 events, 100 of them scored test events | tight 83.00 ± 0.07, loose 96.39 ± 0.03, fake rate 3.30 ± 0.04, 810.4 particles in T per event; scored tracks equal the published number in 100 of 100 test events (Repo `detailed-pu200.json.zst`); clean-up changes no count; 5 events with 1 to 16 hits of missing particles; closest particle to a selection edge 1.3e-8 (relative) |
| 9 | Closed-form event error against a bootstrap with 20,000 resamples, seven metrics | 298 events of files 625, 799, 969 | ratio 0.997 to 1.009 |
| 10 | Track fit repeated, and with 1 and 3 threads, on one macOS arm64 machine | 7,461 CKF tracks, 5 events | identical bits |
| 11 | The same fit on macOS arm64 and under emulated Linux x86-64 | the same tracks | the same tracks fitted and passed; largest relative difference 1.7e-6 (d0) |
| 12 | Sample path of `README.md` in new environments | macOS arm64 and Linux arm64 | equal predictions and metrics |
| 13 | All 15 published CKF counts, with the ACTS rule and with our rule for ties. Our rule: `verify_ckf.py` of version 1.1. ACTS rule: a separate program that finds every tied track. The one-pass `verify_ckf.py` of version 1.1.1 was compared with both on 10 files | all 9,998 scored events | ACTS rule: 15 of 15 equal. Our rule: 10 of 15 equal; ours minus published +83 (matched at 0.5 in T), +190 (P), +10 (H), -7 (fakes), +1 (duplicates in T). The clean-up changes none of the counts |
| 14 | Released checkpoints in file order, with the public tools; counts with and without the clean-up. Bootstrap over events for the errors | 1,000 scored test events: all of files 5, 15, ..., 995 and 29 of files 0, 250 and 500; NVIDIA A100 | without clean-up 93.33 ± 0.04 (GraphMF-kNN) and 92.75 ± 0.04 (GNN); published 93.31 and 92.73 |
| 15 | Joined program, shuffled hits and allowed inputs | the same events | 92.65 ± 0.05 (GraphMF-kNN), 92.69 ± 0.04 (GNN), after the clean-up |
| 16 | Seven orders of the hits made from allowed inputs; the list was written down first, and the best was run once on test events | 450 validation events of files 900 to 904; then the 1,000 test events | validation: 92.996 shuffled, 93.211 to 93.256 for the six sorted orders, 93.542 in file order. Test, by sensor and azimuth (the reference of the L2 and \|η\| limits): 92.85 ± 0.05 |
| 17 | The neighbour search in 32 bits instead of 16; number of ties | the 450 validation events; ties in 3 events | 93.289 shuffled, 93.276 by sensor, 93.441 in file order. At the first search 96 to 97% of the hits have a tie at the last place |
| 18 | `example/time_it.py` with the joined programs, batch size 1, 10 passes | the 1,000 test events; A100 with 80 GB, a quarter of a shared node | 4.37 (GNN) and 1.78 (GraphMF-kNN) events per second. GNN: 228.9 ms per event; medians of graph, network and track building 68.6 + 115.5 + 31.4 = 215.5 ms |
| 19 | `overlap_search.py`, complete | 100,000 `ttbar_pu200` and 1,000,000 `ttbar_pu0` events against 12,000 validation and test events; 1,867,083 collisions in the index | 40,197 matching pairs of collisions, all in `ttbar_pu200`; 444 training events; 258 scored test events that match a training event, with 36,907 of their 1,556,498 collisions; 26 pairs of test events. One pair with 5 or more equal energies fails the rule of half |
| 20 | Literal count with the functions of `tests/overlap_brute_force.py` | `ttbar_pu200` files 142 and 819, and 337 and 543, all pairs with a validation or test event | 1,948 and 1,311 matching pairs of collisions; the same pairs and the same numbers of equal energies as in test 19 |
| 21 | Repeated collisions in the whole sample, by a short key (two neighbouring values among the four largest energies) | all 15,562,033 collisions with at least 5 primary particles | 2.7%, with some matches by chance. Over 10% of the collisions repeated: 2.7% of all events and 2.6% of the test events. If only one of the two copies is counted, the share is about 1.3%; this may be how the card counts |
| 22 | Particles and hits of matching collisions | eight pairs of a training and a test event, drawn at random among pairs with at least 60 matching collisions, and two pairs of test events | 284,689 of 289,568 primary particles have the same energy and momentum. Median distance of the two vertices along the beam 44 to 61 mm, depending on the pair. Of 48,119 of these particles with at least 7 hits in one of the two events, none has the same set of hit positions in both |
| 23 | Results of tests 14 and 15 without the events that match a training event of the paper | 981 of the 1,000 events | change of the tight efficiency: -0.008 ± 0.006 (GraphMF-kNN), -0.005 ± 0.005 (GNN), allowed inputs |
| 24 | Fits of the GraphMF-kNN tracks with allowed inputs, compared with the true parameters. Width: half of the central 68% after cuts at three widths. "Well measured": fit passed, and d0, z0 and pT/true pT within three widths of the tight tracks in the same of 20 bins of pT and \|η\| | the 1,000 test events of test 15, particles in T | loose match 98.92%. At 1 to 2 GeV, tight against loose only: fit passed 98.5% and 92.6%; d0 beyond three widths 4.7% and 14.6%; 68% half width of the pT error 0.93% and 1.46%. Well measured: 87.34 ± 0.04% of T; 89.79% with a tight match, 65.45% with a loose match only. At 97.5% tight and unchanged loose efficiency: 0.975 × 0.8979 + 0.0142 × 0.6545 = 88.47% |

Two values are derived from published files, not tested: choosing the better of the two checkpoints in each \|η\| bin
gives 93.77% (Repo, counts per bin), and the published threshold scan of GraphMF-kNN on 100 events has a largest gain of
0.28 pp (Repo).

## Estimates

- Bound below the mean with a seed spread of 0.49 pp: t·s/√n = 0.83, 0.47 and 0.28 pp for n = 3, 5 and 10 (derived).

## Not verified

- The released checkpoints on the full test set. We ran 1,000 of the 9,998 events.
- Why GraphMF-kNN still depends on the hit order when the neighbour search has 32 bits.
- The number of tied tracks of the learned methods, and so the effect of the tie rule on their published numbers.
- The numbers of the track fit on a native x86-64 machine against those of the other platforms. The fit ran there, but we did not compare.
- Whether hits differ in every matching collision. We compared ten pairs of events.
- Matches among training events. The search covers only pairs with a validation or test event.
- Whether 97.5% is reachable from the public positions.
- Which 80,000 events the module map was made from (probably the paper's training events).
- Seed spread at pileup 200.
- Parameter counts, integrated purity and completeness, end-to-end latency, throughput: no published value found. Our own A100 values are in test 18.
