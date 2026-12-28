# Changes

## Version 1.1.3, 2026-12-27

Some training events contain pileup collisions that also occur in test events. They are now forbidden for training. No limit, formula or test event changed; the scoring version is 1.1.3 because manifests with these events are now refused.

| Part | Change |
|---|---|
| `task.md` section 5 | The statement that pileup is not reused is removed. It came from the dataset card, which was corrected on 2026-12-24 (revision `a922d4f3196247a5c57a562d2b38f68c5efade68`). Result of the full overlap search added |
| `overlap_forbidden.json` | new: 444 events of `ttbar_pu200`, none of `ttbar_pu0`. 87,556 `ttbar_pu200` events stay free for training |
| `ttbar_pu0` | open for training. It was closed until this search was complete |
| `split_check.py`, `check.py` | enforce the list. They do not run if the file is missing or changed. The self-test also plants forbidden events |
| Released checkpoints and the public module map | may still be used as before. The checkpoints were trained on 390 of the 444 events; no effect is seen |
| `task.md` section 9, meaning of Accuracy L4 | "30% more signal events" replaced by "up to about 8% more events with six well-measured tracks". The old number counted every particle without a tight match as lost, but 98.9% are found at the loose match. The limits of L4 are unchanged |
| `task.md` section 9, Speed | new: comparison with the trigger software that CMS plans (arXiv:2609.20135). The limits are unchanged |
| `README.md` section 7 | measured cost of the search instead of the estimate |
| Conformance vectors | only the version changed |

## Version 1.1.2, 2026-12-27

Limits changed in four places; the scoring version is 1.1.2. No other rule, limit or formula changed.

| Limit | 1.1.1 | 1.1.2 | Reason |
|---|---|---|---|
| Accuracy L2, ε(T, 0.9), mean | 93.01% | **92.55%** | L2 means: matches the best reproducible public method. The published 93.31% of GraphMF-kNN uses the hit order of the files, which this task forbids as input. With allowed inputs and the clean-up the released model reaches 92.85 ± 0.05% on 1,000 test events. The rule "minus 0.3 points" is unchanged |
| Accuracy L2 to L4, high-pT duplicate rate | 0.92% | **0.20%** | The old value came from numbers without the clean-up, until a measurement existed. Now: 95% upper limit of our measurement plus 0.10 points, rounded up |
| Accuracy L2 to L4, ε(T, 0.9) in the five \|η\| bins, mean | 93.49 / 91.94 / 86.97 / 93.83 / 95.84% | **93.03 / 91.52 / 86.16 / 93.39 / 95.65%** | Same reason as for L2. The rule "minus 1.0 points" is unchanged, but the reference is now GraphMF-kNN with allowed inputs on 1,000 test events: 94.03 / 92.52 / 87.16 / 94.39 / 96.65 |
| Speed L2, R | 10 per second | **8 per second** | 10 was slightly faster than the published sum of stage times of the GNN, with nothing for joining the stages. Now: 100.3 ms published + 13.4 ms for joining + 10% margin = 125 ms |

Effect: L2 is easier to reach on both tracks. The \|η\| limits are looser and the high-pT duplicate limit is stricter, for Accuracy L2, L3 and L4. All other limits of L3 and L4, and all limits of L1, are unchanged.

| Part | Other change |
|---|---|
| `task.md` section 1 | meaning of the four levels, the same for both tracks |
| `task.md` section 10 | first results of the released checkpoints on 1,000 test events, on an A100: the published values are reproduced; effect of the hit order and of the clean-up; the merge; joined programs timed on the A100 as an example |
| Speed track | states that the speed depends on the card. The card for ranked results is still one H100 NVL |
| `reference/joined/` | new: both published methods as one program from hits to tracks, with allowed inputs only |
| `reference/run_references.sh` | works outside Slurm; separate stages `gpu` and `cpu`; parallel fits; warning that it uses the hit order |
| `reference/fit_parallel.py` | new: runs the track fit in several processes |
| Statements that no checkpoint had been run | corrected |
| Conformance vectors | made again. Only values that depend on the changed limits changed |

## Version 1.1.1, 2026-12-24

No rule, limit, conformance vector or verdict changed; the scoring version stays 1.1.

| Part | Change |
|---|---|
| Full CKF count | Done on all 9,998 events (own test 13 in `sources.md`). All 15 published counts are reproduced with the ACTS rule for ties of the majority particle. With our rule 10 are equal and 5 differ slightly. Version 1.1 said that our scoring must give the published counts; it did not know of this difference |
| `verify_ckf.py` | counts with both rules in one pass. New format and names of the files in `--out`; files of version 1.1 are not used, with a message. No crash any more for one event or none |
| `task.md` section 8, `SCORING.md` section 5 (a note), `README.md`, `sources.md`, issue text | both rules, the table of differences, the places in the ACTS source. The entry on this check in `task.md` section 14 is removed |
| `tests/` | ties in both hit orders, files with one event and with none, files of version 1.1 |

# Changes from version 1.0 to 1.1

Prepared on 2026-12-23. Version 1.0 is the published one. No submission existed under 1.0, as far as this package knows.

## Change of a level condition (approved by the proposer, 2026-12-23)

| # | Change | Reason | Effect on verdicts |
|---|---|---|---|
| 1 | The efficiency after the track fit is **reported, and no longer a condition** of Accuracy L2 to L4 and Speed L1 to L4 | The fit is external floating-point software. It was identical in repeated runs on one machine. macOS arm64 and emulated Linux x86-64 agree to a relative 1.7e-6; native x86-64 is untested | A level is easier to reach for tracks with good hits that cannot be fitted. |

## Corrections of errors

| # | Version 1.0 | Version 1.1 | Effect |
|---|---|---|---|
| 2 | Validation events with a hit whose particle is missing are skipped. Nothing is said about test events, and only two were thought to be affected | Such hits belong to no particle and count only in the track length, in all events. No event is skipped. 5 of 500 events have such hits, one of them a scored test event | Without this rule the test set could not be scored. The rule is that of ACTS, so the published counts apply |
| 3 | "no published list" of the paper's training ids | The list can be rebuilt from seed 44. 1,765 of our 2,000 validation events were training events of the paper | none |
| 4 | Rank of the reference tracks: the method's own score if it has one | Number of hits, then smaller label. The public code writes no score per track | none on submissions |
| 4a | Shared collisions of two file pairs: 4,924 of 7,779 and 3,706 of 7,767 | 4,926 of 7,738 and 3,707 of 7,725. Version 1.0 did not use the rule of its own section 5. It compared a short key: the two largest energies and the number of primary particles. Total: it counted different keys, also for collisions with 3 or 4 primary particles (40 and 41), and one key for all collisions with exactly 2 (2,222 and 2,234), which section 5 skips; this is 41 and 42 more. Matches: in 2 and 1 collisions the second-largest energy differs in the last digits between the two samples, so the key differs, although 161 of 163, 1,035 of 1,070 and 120 of 124 energies are equal. Same files, same data revision, primary particles only, no rounding in both | none. The same 32 and 24 events are found |

## Exact definitions

| # | Version 1.0 | Version 1.1 | Effect |
|---|---|---|---|
| 5 | Event error from 1,000 bootstrap resamples, seed 0 | Closed form without random numbers | b changes by about 1%, less than the scatter of the bootstrap (2 to 3%) |
| 6 | Student t with two decimals | Table with 6 decimals up to 30 degrees of freedom; above that, the value of 30 | below 0.2% of the width of a bound |
| 7 | Limits compared without a rule for rounding | Always exact rational comparison, no floating-point shortcut | only for exact ties |
| 8 | Cuts written with square root and asinh | Comparisons of squares in binary64, with hexadecimal constants | none in 500 events |
| 9 | R is total events by total time | R is the mean of the ten passes' rates, as its error already assumed | R larger by the relative variance of the pass times: 0.01% for 1% scatter |
| 10 | "every quality metric" of the timing run agrees within 0.1 pp | Five named metrics. Disagreement is a refusal | per-event metrics are not in pp and are not compared |
| 11 | Inputs shuffled "randomly" | Shuffle and labels follow from a seed, with test values | none |
| 12 | Achieved level not defined if a lower level fails | The highest level whose own lines all hold | clarification |
| 13 | A trained method with equal runs was not mentioned | Refused if two runs have the same scored tracks in every event, unless `submission.json` has a non-blank text `equal_runs_explained`, for example for a deterministic training. Accepted equal runs count as separate runs, and the verdict states that they are equal. Runs of an untrained method may be equal | one run cannot be counted three times without saying so |
| 14 | A trained method with an empty training manifest was not mentioned; the line between `fit` and `choose` was not drawn | Refused if no event is listed, neither for `fit` nor for `choose`. `fit` sets the parameters of a model by optimisation; `choose` selects among a finite list of settings, thresholds or stopping times. A grid search on validation events is `choose` and is allowed; `fit` on them is refused | an empty manifest is no longer valid for a trained method |
| 14a | "Trained" was not defined | `trained` is true if any number used by the method was chosen by a program using data, including a grid search or a fit. Cuts set by hand do not count, but the statement describes them. Declared public weights and the public module map, used unchanged, do not count | a classical method tuned by a program needs 3 runs and a training manifest |
| 15 | Level and record in special cases not stated | A level does not need the lower ones. A Speed record needs a higher level or 1.2 times the rate, whatever the level | clarification |
| 16 | NaN, null metrics, a single event, bins outside the selections, counting without clean-up not stated | Stated in `SCORING.md` | none known |

The 77 limits are now also in `SCORING.md` section 10. They are the same as in `task.md` section 9 of version 1.0, except for the seven lines of change 1.

## Format

| # | Change |
|---|---|
| 17 | Names and fields of the submission files (section 11) |
| 18 | Track labels are −1 or at least 0; ranks are at least 1; gaps and any row order are allowed; the rank of a −1 row may be null |
| 19 | `score` is null when there is no value: pipeline test, other card, null metric |
| 20 | Extra refusals: incomplete submission files, missing or incomplete timing file, a prediction file that cannot be read completely or has a column twice, files that still hold the example text of the templates |
| 20a | Types of all fields are in `SCORING.md` sections 2 and 7. Integers are digits only (`3.0`, `1e3`, `true`, `false` are refused); strict JSON, no key twice; template text is refused anywhere in a file; listed events belong to the data set of their entry; `run` in `timing.json` is an index of `runs` |
| 21 | Section 14 updated: checker, scripts and conformance vectors exist; still open are the full CKF count, the overlap search and the reference runs |

## Corrections of the programs before publication

These followed from an independent implementation and a run on a clean Linux machine. None changes a level.

| Part | Change |
|---|---|
| `scoring.py` | a NaN charge no longer counts as a charge. Decisions were already exact |
| `check.py` | a damaged file is a refusal, not a crash; a wrong path gives one sentence and exit code 2; the output path is tested before scoring; a key twice and `NaN` in a JSON file are refused; template text is searched in the whole file; equal runs are accepted with an explanation and stated in the verdict |
| `split_check.py` | a single event number of `ttbar_pu0` must be in 0 .. 10⁷ − 1, as was already required for pairs |
| `conformance/` | 646 cases instead of 383 (a case can hold several checks); new parts for limits, whole files, the refusal rules 8 to 15, verdicts and records, agreement, quantiles, file order and nested hashes |
| `example/finder.py` | uses one hit per position, because hits at equal positions were taken in a different order on macOS and Linux. Metrics of the example change slightly |
| `example/time_it.py` | checks the submission before it times, and no longer changes `submission.json` |
| `data_io.py`, `download.py` | also retry after an incomplete HTTP answer. `download.py` waits between tries, and counts them again from the start when the partial file grew |
| `overlap_search.py`, `tests/overlap_brute_force.py` | new: the overlap search of `task.md` section 5, with a positive control, and a separate literal program for the numbers of the control. Its exact comparison rule is now stated there: same 32 bits, repeated values count as often as they occur in both. Not yet run in full |
| `reference/run_references.sh` | declares the released checkpoints as public weights; uses the files of `download.py` instead of a second download; the fit uses all threads. Two stages: `prepare` needs the internet, `run` needs the GPU and works offline. One directory per input set; the same command resumes after a crash, and a full run can follow a trial in the same WORK. Disk needs stated. Tested with stand-ins for the GPU programs; still never run on a GPU |
