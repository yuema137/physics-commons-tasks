# Scoring definition of `colliderml-tracking-pu200`

Scoring version 1.1.3, 2026-12-27. This text defines the verdict, from file bytes to level. Any program in any language that
follows it gives the same verdict. `check.py` is one such program; if it differs from this text, the text decides and the
program is corrected. `conformance/vectors.json` holds test values (section 11).

Three kinds of result are used:

- **exact**: integers and yes/no decisions. Two correct programs agree on every one. All levels are of this kind.
- **reported**: binary64 numbers printed for the reader. Tolerance: 1e-12·(1 + |value|). No decision uses them.
- **measured**: times, and the results of the external track fit. They are not reproducible to the last digit.

## 1. Arithmetic

- "binary64" is IEEE 754 double precision, rounding to nearest, ties to even. Every operation is rounded on its own: no fused
  multiply-add, no extended precision, no reordering ("fast math"). Compilers for arm64 may fuse by default; switch it off.
- A binary32 input is converted to binary64 first, which is exact. Then the formula is evaluated.
- Every condition below is built from <, ≤, >, ≥ and =. Each of these is false if one side is NaN. So a particle with a NaN in a formula fails
  the condition that uses it, and has no bin in that variable. (The operator "not equal" of most languages is true for NaN; it is not used.)
- Counts of the full test set need 64-bit integers. Section 6 needs exact rational arithmetic (big integers).

## 2. Input data

Three kinds of file are read.

**Truth.** `tracker_hits` and `particles` of `ttbar_pu200` at revision `85c02c115f661ba9d9380e157319189fb3c0167b`. Each file
must have the SHA-256 of `data_manifest.json`; a file trimmed by `download.py --trim` holds the same values. Each row is one
event with list columns. Used: `tracker_hits.particle_id` (uint64), and from `particles`: `particle_id` (uint64), `charge`, `vx`, `vy`,
`vz`, `px`, `py`, `pz` (binary32; mm and GeV), `vertex_primary` (integer), `primary` (boolean).

**Event map.** `event_map.json`, made by `make_inputs.py`: seed, and for each event its label, event id and number of hits N_h.
Hit i of an input event is row `order[i]` of the original event (section 8).

**Predictions.** One Parquet file per run, with integer columns `event_id`, `hit_id`, `predicted_track_id`, `track_rank`. Other
columns are ignored. Rows may be in any order. A row is a triple (event label, hit, track label) with a rank.

A prediction file is **refused** if any of these holds:

1. it cannot be read completely; one of the four columns is missing, occurs twice, or has a type that is not an integer type; `event_id`, `hit_id` or
   `predicted_track_id` has a null; or a track label or rank does not fit in int64. This holds for every row, also for the rank of a row with label −1;
2. an event of the map has no row, or a row has an event label that is not in the map. (An event with N_h = 0 could not have a valid row, so
   no file would be accepted. A scored event has hits.);
3. a hit number is negative or ≥ N_h, or a hit of 0 .. N_h − 1 has no row;
4. a track label is below −1;
5. a triple occurs twice (this includes two rows with label −1 for the same hit);
6. a hit has a row with label −1 and a row with a label ≥ 0;
7. for a label ≥ 0: a rank is null or below 1, one track has two ranks, or two tracks of an event have the same rank.

Rules 3 to 7 apply to each event alone: labels and ranks of different events have nothing to do with each other. Apart from rule 1, the rank in a row with
label −1 is ignored; it may be null, 0 or negative.

**Other files of a submission.** Each is one JSON object (RFC 8259) in UTF-8 without a byte order mark. `NaN` and `Infinity` are not JSON, and a key may occur only once in an object. In the tables:

- **integer**: a number written with digits only, with a minus sign if it is negative. `3.0`, `1e3`, `true` and `false` are not integers and are refused;
- **number**: any JSON number that is finite in binary64;
- **text**: a JSON string. *Non-blank* means that it has a character other than white space.

Every field is required unless the table says otherwise. Fields that are not in the tables are ignored, except for rule 13.

| `submission.json` | Type | Meaning |
|---|---|---|
| `track` | `"accuracy"` or `"speed"` | |
| `trained` | true or false | see below |
| `public_weights` | list | names or links of the declared public weights or outputs; empty if none |
| `public_module_map` | true or false | whether the published module map is used |
| `runs` | list of at least one object | one object per run; its number is its position, from 0 |
| `runs[k].seed` | integer | required if `trained` is true, else ignored |
| `runs[k].predictions` | text | name of the prediction file of the run, in the submission directory |
| `test_evaluations` | integer ≥ 0 | how many times results on the test set were looked at |
| `equal_runs_explained` | non-blank text | needed only if two trained runs have the same scored tracks (rule 10) |

| `statement.json` | Type |
|---|---|
| `what_was_tried`, `artefact_checks`, `signed_by`, `date` | non-blank text |
| `no_forbidden_shortcut_was_used` | true |

| `compute.json` | Type |
|---|---|
| `models_trained`, `models_used` | integer ≥ 0 |
| `gpu_hours_final`, `gpu_hours_development` | number ≥ 0 |
| `hardware` | non-blank text |

| `training_manifest.json` | Type | Meaning |
|---|---|---|
| `samples` | list of objects | empty if no event was used |
| `samples[j].sample` | `"ttbar_pu200"` or `"ttbar_pu0"` | the data set |
| `samples[j].use` | `"fit"` or `"choose"` | `fit`: sets the parameters of a model, including network weights, by optimisation. `choose`: selects among a finite list of settings, thresholds or stopping times; a grid search is `choose` |
| `samples[j].events` | list | each member is an integer e or a pair `[first, last]` of integers, which means all numbers from first to last. These are event ids **of the data set in `sample` of the same object** |

`timing.json` (Speed only) is described in section 7.

`overlap_forbidden.json` is a file of this package, not of a submission. It is one object with a data set name as key and a list of integers, the forbidden event ids of that data set, as value, for example
`{"ttbar_pu0": [2, 17], "ttbar_pu200": []}`. A data set without a key has no forbidden event. The published file has 444 events of `ttbar_pu200` and none of `ttbar_pu0`; its SHA-256 is
`e0c918e12baf33a76a39cc6ad2a3446ebc5c4fe6582481b3dec12a6a33a5dfa3`. If the file is missing or has another hash, there is no verdict. The list applies to `training_manifest.json`, not to the training of declared public weights or of the public module map.

**When is `trained` true?** If any number that the method uses was chosen by a program that used data. This includes a fit and a grid search, not only a neural network. Cuts set by hand do not count, but `what_was_tried` must describe
them. Public weights and the public module map do not count if they are declared and used unchanged. The validation events are there for tuning: a grid search or the choice of a threshold on them is `choose`, also if it is
the only step of a method that uses data. Only `fit` on validation events is refused.

The submission is refused if:

8. `submission.json`, `statement.json`, `compute.json` or `training_manifest.json` is missing or is not such a JSON object;
9. `submission.json`: `track`, `trained`, `public_module_map`, `public_weights`, `runs`, a `predictions` or `test_evaluations` is not as in the table;
10. `trained` is true and one of these holds: there are fewer than 3 runs; the seeds are not different integers; the training manifest lists no event, neither with `use` = `fit` nor with `use` = `choose`; or
    **two runs have the same scored tracks and `equal_runs_explained` is not a non-blank text**. Two runs have the same scored tracks if in every event the sets of scored tracks (section 4) are equal, each track taken as its set of hits.
    The explanation can be, for example, that the training is deterministic. Accepted equal runs count as separate runs in section 6, and the verdict states which runs are equal. Runs of a method that was not trained may be equal without an explanation; the verdict states this too;
11. `statement.json` is not as in the table;
12. `compute.json` is not as in the table;
13. the text of one of these four files contains `EXAMPLE TEXT` or `EXAMPLE NAME`, in capitals, anywhere: also inside a longer text, and also in a field that is not in the tables. In a pipeline test this gives only a note;
14. `training_manifest.json` is not as in the table; or a listed number is not in 0 .. 10⁷ − 1, or first > last; or `ttbar_pu0` is used without a list (this occurs only in the conformance vectors, where the list can be null); or an event is on the list of its own data set in
    `overlap_forbidden.json`; or an event of `ttbar_pu200` is above 99,999, is one of the 10,000 test events (also 31298 and 89521), or is a validation event with `use` = `fit`. The test and validation lists are lists of `ttbar_pu200` events. The same number in `ttbar_pu0` is another event;
15. for Speed, `timing.json` is missing, is not such a JSON object, or breaks the table of section 7. On the Accuracy track it is not read.

If the data or the inputs of the evaluator are missing, there is no verdict at all.

**Scored events:** the ids in `split.json`, `test.event_ids` (10,000 ids, the published list), without 31298 and 89521. These 9,998 ids run from 35 to 99959, their
sum is 503495066, and the SHA-256 of the increasing list as compact JSON (`[35,46,...,99959]`, no spaces, no newline) is
`000500451097570b4f1f0e2c956e28493d2db266d4736a7a9e0ca11eb1760757`.

**Hits without a particle.** Some hits have a particle id that is not in the event's particle table (5 of 500 events in our own test, one of
them a scored event). Such a hit belongs to no particle. It counts in n_t, but never in m or n_p, and it cannot be the majority particle.
ACTS 48.5.0, which made the published numbers, treats it in the same way. If a particle id occurs twice in a particle table, the program stops with an error; no such
event is known.

## 3. Particles: selections and bins

n_p is the number of hits of particle p in the event. In binary64, evaluated as written:

    pt2 = px·px + py·py        pz2 = pz·pz        rho2 = vx·vx + vy·vy

    C (common)  (charge < 0 or charge > 0)  and  pt2 ≥ 1  and  pz2 < E5·pt2
    P           C  and  primary  and  rho2 < 4  and  |vz| < 200  and  n_p ≥ 1
    T           P  and  n_p ≥ 7
    H           P  and  vertex_primary = 1
    D           C  and  n_p ≥ 7

These are the selections of `task.md` section 6 without square roots or logarithms. Bins include the lower edge and exclude the upper.
The bin of a particle follows from the formula alone, whether or not it is in a selection; −1 means no bin. Counts in η and pT bins use the particles of **T**, counts in ρ bins
those of **D**, both at f = 0.5 and 0.9:

- |η| bin k = 0..4: E_k·pt2 ≤ pz2 < E_(k+1)·pt2
- pT bin k = 0..6: Q_k ≤ pt2 < Q_(k+1). A particle of T with pT ≥ 100 GeV is in T but in no pT bin.
- ρ bin k = 0..6: lower edges of rho2 are 0, 4, 100, 900, 3600, 10000, 40000 mm²; the last bin has no upper edge.
- **High pT**: T and pT bin 3, 4, 5 or 6.

The hexadecimal value is the constant to use. It is the binary64 value nearest to the exact number.

| Constant | Exact definition | Decimal | binary64 |
|---|---|---|---|
| E0 | 0 | 0 | `0x0p+0` |
| E1 | sinh²(0.6) | 0.4053277836621873965439 | `0x1.9f0e3f1bf5001p-2` |
| E2 | sinh²(1.2) | 2.278473583482753538903 | `0x1.23a505baedde8p+1` |
| E3 | sinh²(1.8) | 8.656389541531320078349 | `0x1.150124a3ca07dp+3` |
| E4 | sinh²(2.4) | 29.87966181644597519647 | `0x1.de131844d2ce8p+4` |
| E5 | sinh²(3) | 100.3578180612279472417 | `0x1.916e67db9b919p+6` |
| Q0 | 1 | 1 | `0x1p+0` |
| Q1 | (0.1·1000^(5/11))² | 5.336699231206309658153 | `0x1.558c7aeea7a4fp+2` |
| Q2 | (0.1·1000^(6/11))² | 18.73817422860384047760 | `0x1.2bcf8fc7a9a80p+4` |
| Q3 | (0.1·1000^(7/11))² | 65.79332246575679922707 | `0x1.072c5cb9766e2p+6` |
| Q4 | (0.1·1000^(8/11))² | 231.0129700083159758983 | `0x1.ce06a40143179p+7` |
| Q5 | (0.1·1000^(9/11))² | 811.1308307896870913211 | `0x1.9590bf1035821p+9` |
| Q6 | (0.1·1000^(10/11))² | 2848.035868435801654907 | `0x1.640125d58fd74p+11` |
| Q7 | 100² | 10000 | `0x1.3880000000000p+13` |

**How much rounding matters.** The rounding error of these formulas is below a relative 2^-50 = 8.9e-16. In 500 real events the particle
closest to any edge was 1.3e-8 away from it (relative), and none was within 2^-50. So a program that breaks the rounding rule of
section 1 would very probably still give the same counts; the rule removes the doubt.

## 4. Tracks: length cut and clean-up

A track is the set of hits with one label ≥ 0 in one event. n_t is its number of hits.

1. Remove tracks with n_t < 7.
2. Take the remaining tracks in increasing rank, with a list K of kept tracks, empty at first. Let s be the largest number of hits
   that track t shares with one single track of K (0 if K is empty). If 2·s > n_t, t is removed. Otherwise t joins K.

n_t is the full number of hits of t. A removed track is not in K and removes nothing. Shares with different kept tracks are not added.
The tracks of K are the **scored tracks**.

*Counting without clean-up.* The published counts of section 8 of `task.md` were made without step 2. For that comparison, and for nothing else, a program may leave out step 2 but not step 1. The scored
tracks are then all tracks with n_t ≥ 7. In the vectors this is `cleanup: false`. A verdict always uses both steps. The published counts also need another rule for ties, see the note in section 5.

## 5. Matching and counts per event

For a scored track t let m(t, p) be its number of hits that belong to particle p. The **majority particle** has the largest m; a tie
goes to the smallest particle id, compared as uint64. All particles of the table take part, in or out of a selection. A track without a hit of any
known particle has m = 0 and matches nothing. With m, n_t and n_p of the majority particle:

| Level f | Condition |
|---|---|
| 0.5 (loose) | 2m ≥ n_t and 2m ≥ n_p |
| 0.75 | 4m ≥ 3n_t and 4m ≥ 3n_p |
| 0.9 (tight) | 10m ≥ 9n_t and 10m ≥ 9n_p |
| 1.0 | m = n_t and m = n_p |

Per event i these integers are counted, for each selection S:

*Note on ties; it changes no rule.* The published evaluation (ACTS 48.5.0) has no rule for ties. It takes the particle that its loop over the hits meets first, for the released CKF tracks the particle of the first entry of `hit_ids`.
Its result depends on the order of the hits; the rule above does not. A tie matters only if both particles have exactly half of the hits, so it can change counts at 0.5, fakes and duplicates, and nothing at 0.75, 0.9 or 1.0.
`verify_ckf.py` counts with both rules, only to compare with the published counts. A verdict always uses the rule above. The numbers are in section 8 of `task.md`.

- N(S): particles in S. M(S, f): particles in S that are the majority particle of at least one track matched at f.
- L(S): scored tracks matched at 0.5 whose particle is in S. Several tracks of one particle all count.
- K_ev: scored tracks. F_ev: scored tracks not matched at 0.5.

Integrated mean purity, for S = T, P and H, is the sum of m/n_t over the tracks counted in L(S) in all events, divided by the sum of L(S); mean completeness uses m/n_p. Each run has its own value; runs are not
averaged. The value is null if L(S) = 0. Both are reported, not exact: divide in binary64 and add with compensated or exact summation.

## 6. Metrics, errors and bounds

Every metric is a ratio of two sums over events, R = ΣA_i / ΣB_i:

| Metric | A_i | B_i | Unit factor u |
|---|---|---|---|
| ε(S, f), in all or in a bin | M(S, f) | N(S) | 100 (%) |
| Fake rate | F_ev | K_ev | 100 |
| Fakes per event | F_ev | 1 | 1 |
| Duplicate rate U(S) | L(S) − M(S, 0.5) | L(S) | 100 |
| Duplicates per event | L(S) − M(S, 0.5) | 1 | 1 |
| `tracks_per_event` | K_ev | 1 | 1 |

False-negative rate is 1 − ε. "High-pT duplicate rate" is U for the high-pT selection.

Names in files: `eff_{S}_{f}` with S = T, P, H and f = 50, 75, 90, 100; `eff_high_pT_90`; `eff_pt{k}_{f}`, `eff_eta{k}_{f}`, `eff_rho{k}_{f}` with f = 50, 90; `fake_rate`; `fakes_per_event`; `duplicate_rate_{S}`,
`duplicates_per_event_{S}`; `duplicate_rate_high_pT`; `tracks_per_event`.

For runs k = 1..n over the same N events:

    R_k = Σ_i A_ki / Σ_i B_ki            m = (1/n) Σ_k R_k
    s²  = Σ_k (R_k − m)² / (n − 1)        (0 if n = 1)
    u_i = (1/n) Σ_k (A_ki − R_k·B_ki) / Σ_j B_kj
    b²  = N/(N − 1) · Σ_i u_i²
    V   = s²/n + b²

**Null.** If Σ_i B_ki = 0 for any run k, the metric is null for the submission: it has no mean and no bounds, and no limit on it is met, neither on the mean nor on the bound.

**One event.** If N = 1, b does not exist. b and the bounds are null, and a limit on the bound is not met. The mean and limits on the mean remain. (This cannot happen with the full test set.)

**Quantile q.** The 95% point of Student's t with n − 1 degrees of freedom, as this table of exact decimals. For more than 30 degrees of
freedom use the value of 30. For n = 1 use q = 1.645.

| dof | q | dof | q | dof | q | dof | q | dof | q |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.313752 | 7 | 1.894579 | 13 | 1.770933 | 19 | 1.729133 | 25 | 1.708141 |
| 2 | 2.919986 | 8 | 1.859548 | 14 | 1.761310 | 20 | 1.724718 | 26 | 1.705618 |
| 3 | 2.353363 | 9 | 1.833113 | 15 | 1.753050 | 21 | 1.720743 | 27 | 1.703288 |
| 4 | 2.131847 | 10 | 1.812461 | 16 | 1.745884 | 22 | 1.717144 | 28 | 1.701131 |
| 5 | 2.015048 | 11 | 1.795885 | 17 | 1.739607 | 23 | 1.713872 | 29 | 1.699127 |
| 6 | 1.943180 | 12 | 1.782288 | 18 | 1.734064 | 24 | 1.710882 | 30 | 1.697261 |

**Decision.** Let L be the limit, read as an exact decimal, and g = u·m − L for "at least", g = L − u·m for "at most". The limit is met if and only if

    g ≥ 0   and   g² ≥ q²·u²·V

This says that the one-sided 95% bound u·(m ∓ q·√V) is on the right side of L or equal to it. All terms are rational numbers, so the
decision is exact and has no rounding tolerance. Limits "on the mean" are met if g ≥ 0. **Decisions are always made in exact arithmetic**, also when a limit looks far away. Floating point gives wrong answers in simple
cases: for one run with A = (57, 57), B = (100, 100) and "at least 57", g is exactly 0 and the limit is met, but binary64 gives g = −7e-15.

**Reported values:** u·m, u·s, u·b, and both bounds, as nearest binary64.

**Why no bootstrap.** Version 1.0 used 1,000 random resamples of the events. b above is the standard closed form for the same quantity
(infinitesimal jackknife), with no random numbers. On 298 real events its ratio to a bootstrap with 20,000 resamples was 0.997 to 1.009
for seven metrics; a bootstrap with 1,000 resamples scatters by 2 to 3% itself.

## 7. Throughput and timing

| `timing.json` | Type | Meaning |
|---|---|---|
| `events` | the integer 1000; in a pipeline test any integer ≥ 1 | E, events per pass |
| `pass_ns` | list of exactly ten integers ≥ 1 | t_j, the wall time of pass j in nanoseconds |
| `run` | integer, 0 ≤ `run` < length of `runs` | the timed run, as an index of `runs` in `submission.json` |
| `card` | text | name of the card (step 1). Another card is not a refusal |
| `predictions` | text | name of the prediction file made while timing (step 6) |

Integers and texts are as in section 2. Everything else is a refusal (rule 15). Other fields are reported only.

    R_j = E·10⁹ / t_j        R = (1/10) Σ R_j        V = Σ (R_j − R)² / (9·10)        q = 1.833113

The limit L on R is met if R ≥ L and (R − L)² ≥ q²·V, in exact arithmetic. The times are measured, so another machine gives other times. What is
fixed is the procedure:

1. Card: one NVIDIA H100 NVL, name as printed by `nvidia-smi` (`NVIDIA H100 NVL`), because speed depends on the card. Submissions are timed on the same card so that they can be compared; no rate is converted from another card. The A100 times in `task.md` section 10 are a worked example and carry no level. Its default power limit. No other program on the card or on the CPU threads used.
   The process is limited to 16 CPU threads. Other cards are listed without a level and without a score.
2. Before timing: load the program and the weights; put the hit arrays of the first 1,000 scored test events, in increasing event id, in CPU memory; run
   100 other events as warm-up.
3. One pass handles these 1,000 events in that order, in batches of the declared size. The last batch may be smaller. Ten passes follow each other in one process.
4. Clock: a monotonic clock with nanosecond units (`perf_counter_ns`, `CLOCK_MONOTONIC`). It starts before the program first reads a hit
   of the pass and stops when the last track list is in CPU memory. A program on a GPU must wait for all its work first.
5. No result, graph or cache that depends on the events may be kept from one pass to the next.
6. The track lists of the last pass are saved as a prediction file that holds exactly these 1,000 events and obeys rules 1 to 7 of section 2. For the timed run, `eff_T_90`, `eff_high_pT_90`, `eff_T_50`,
   `fake_rate` and `duplicate_rate_T` are computed on these 1,000 events, once from the timed lists and once from the submitted lists of that run. A pair agrees if both values are null, or if neither is null and they differ by at most 0.1 percentage points
   (exact comparison, limit included). If any of the five pairs does not agree, the submission is refused.
7. Quantiles of latency are nearest-rank: the smallest of the values that has at least q percent of all values at or below it.

## 8. Input files: labels and hit order

The seed is a text; `public` is the seed for submissions, and reruns by the evaluator use another. For a kind k, seed s and event id e:

    seed64(k, s, e) = first 8 bytes, big endian, of SHA-256("colliderml-tracking-pu200/v1.1/k/s/e")      (ASCII, e in decimal)

- **Label** of the event: seed64("label", s, e) shifted right by one bit.
- **Hit order**: start SplitMix64 at state seed64("hits", s, e) and draw one uint64 per hit of the original event. `order` is the list of original rows sorted
  by (drawn value, row). Input hit i is original row order[i].
- **Order of the files**: data files sorted by (seed64("file", s, k), k), where k is the **file number**: the number in the file name, 0 to 999 (`train-00625-of-01000.parquet` is 625). File k holds the events 100k to 100k + 99. Only
  files with an event of the split are used. Each gives one input file, `part-0000.parquet` and so on; inside it, events are sorted by label.

SplitMix64, modulo 2^64: `state += 0x9E3779B97F4A7C15; z = state; z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9; z = (z ^ (z >> 27)) * 0x94D049BB133111EB;
output z ^ (z >> 31)`. From state 0 the first outputs are 16294208416658607535, 7960286522194355700, 487617019471545679.

## 9. Hashes of values

Parquet bytes depend on the writer, so data made here are hashed by value. The hash of a list of arrays is the SHA-256 of, for each array in turn, its length as
little-endian uint64 followed by its values in little-endian binary form.

- **Input event**: arrays `x, y, z` (binary32), `detector, volume_id` (uint8), `layer_id` (uint16), `surface_id` (uint32), in input order.
- **`inputs_sha256`**: SHA-256 of the ASCII lines `label:hash` with a newline each, in increasing label (as a number, not as a text), where hash is the event's hash in lower-case hexadecimal.
- **Sample** (`data_manifest.json`, `sample`): three hashes, one per table, each over the rows of the five events 90000 to 90004 in this order. A row gives its columns in the order of the file. The
  event id is an array of length 1. A list gives its values. A nested list gives two arrays: its offsets (int64, one more than the number of inner lists, starting at 0), then all inner values. There are no nulls.
  Types are those of the file, a boolean is one byte, 0 or 1:

| Table | Columns in order |
|---|---|
| `tracker_hits` | `event_id` uint32; lists of binary32: `x, y, z, true_x, true_y, true_z, time`; lists: `particle_id` uint64, `detector` uint8, `volume_id` uint8, `layer_id` uint16, `surface_id` uint32 |
| `particles` | `event_id` uint32; lists: `particle_id` uint64, `pdg_id` int64; of binary32: `mass, energy, charge, vx, vy, vz, time, px, py, pz, perigee_d0, perigee_z0`; `vertex_primary` uint16, `parent_id` int64, `primary` boolean |
| `tracks` | `event_id` uint32; lists of binary32: `d0, z0, phi, theta, qop`; `majority_particle_id` uint64, `hit_ids` list of lists of uint32, `track_id` uint16 |

For the 5 sample events with seed `public`: `inputs_sha256 = 045c5e787dfec74c6338b559fc0df4d08d61aaf0fc801352eb40a3e351fb4fad`. The value for the full test set is
not yet computed, because it needs the full data.

## 10. Levels, verdict and tolerances

### Limits

All 77 limits. They are exact decimals, in percent for efficiencies and rates, per event, or in events per second for `R`. "bound" and "mean" are the two kinds of decision of section 6; "none" means that the level has no such line.

| Track | Metric | Side | L1 | L2 | L3 | L4 |
|---|---|---|---|---|---|---|
| accuracy | `eff_T_90` | at least | 82.8 bound | 92.55 mean | 94.3 bound | 97.5 bound |
| accuracy | `eff_high_pT_90` | at least | none | 89.9 mean | 89.9 bound | 93.2 bound |
| accuracy | `eff_T_50` | at least | 95.9 bound | 98.4 mean | 98.4 bound | 98.4 bound |
| accuracy | `fake_rate` | at most | 3.4 bound | 0.475 mean | 0.475 bound | 0.475 bound |
| accuracy | `fakes_per_event` | at most | 52 bound | 4.33 mean | 4.33 bound | 4.33 bound |
| accuracy | `duplicate_rate_T` | at most | 0.606 bound | 0.606 mean | 0.606 bound | 0.606 bound |
| accuracy | `duplicates_per_event_T` | at most | 5.09 bound | 5.09 mean | 5.09 bound | 5.09 bound |
| accuracy | `duplicate_rate_high_pT` | at most | none | 0.20 mean | 0.20 bound | 0.20 bound |
| accuracy | `eff_eta0_90` | at least | none | 93.03 mean | 93.03 mean | 93.03 mean |
| accuracy | `eff_eta1_90` | at least | none | 91.52 mean | 91.52 mean | 91.52 mean |
| accuracy | `eff_eta2_90` | at least | none | 86.16 mean | 86.16 mean | 86.16 mean |
| accuracy | `eff_eta3_90` | at least | none | 93.39 mean | 93.39 mean | 93.39 mean |
| accuracy | `eff_eta4_90` | at least | none | 95.65 mean | 95.65 mean | 95.65 mean |
| speed | `R` | at least | 3.6 bound | 8 bound | 100 bound | 1000 bound |
| speed | `eff_T_90` | at least | 91.7 bound | 91.7 bound | 92.3 bound | 92.3 bound |
| speed | `eff_high_pT_90` | at least | 85.9 bound | 85.9 bound | 89.9 bound | 89.9 bound |
| speed | `eff_T_50` | at least | 98.4 bound | 98.4 bound | 98.4 bound | 98.4 bound |
| speed | `fake_rate` | at most | 1.4 bound | 1.4 bound | 0.475 bound | 0.475 bound |
| speed | `fakes_per_event` | at most | 22.9 bound | 22.9 bound | 4.33 bound | 4.33 bound |
| speed | `duplicate_rate_T` | at most | 0.606 bound | 0.606 bound | 0.606 bound | 0.606 bound |
| speed | `duplicates_per_event_T` | at most | 5.09 bound | 5.09 bound | 5.09 bound | 5.09 bound |

### Verdict

A level is reached if all of its own lines are met. It does not need the lower levels: Accuracy L2 uses the mean, so it can be reached when L1, which uses the bound, is not. The achieved level is the highest one reached, or none. If
`public_weights` is not empty, Accuracy L2, L3 and L4 are not reached; on the Speed track it changes nothing. The efficiency after the track fit is reported and is not a condition (section 12).

`score` is the lower bound of `eff_T_90` in percent, or of R in events per second. It is null if there is no such value, in a pipeline test (inputs that are not exactly the 9,998 scored events), and on another card.

**Record.** `improves_record` is false for L1, for no level, in a pipeline test and on another card. Otherwise it is true if the track has no record yet, or if:

- Accuracy: the lower bound of `eff_T_90` is strictly above x, the record's mean: g = u·m − x > 0 and g² > q²·u²·V. The levels do not matter.
- Speed: the level is higher than the record's level, **or** the lower bound of R is at least 1.2·x, where x is the record's R. The second is enough also if the level is lower than the record's.

A record's value is its reported binary64 value written as the shortest decimal that reads back to the same number. The text is then taken as an exact decimal.

| Output | Kind | Tolerance |
|---|---|---|
| counts, refusals, kept tracks, limits met, level, `improves_record`, hashes, labels, orders | exact | none |
| `score`, metric values, s, b, bounds, R, mean purity and completeness | reported | 1e-12·(1 + abs(value)); null only where null is expected |
| times, latencies, memory | measured | none stated |
| fit results | measured | section 12 |

## 11. Conformance vectors

`conformance/vectors.json` is made by `conformance/generate.py` from `conformance/oracle.py`, a slow, literal program that shares no code with `check.py`. The file is one JSON object. Each part below is a list of cases unless stated.

Common forms: a *number* is `{"dec": shortest decimal, "hex": hexadecimal binary64}`. A *particle* is an object with the columns of section 3 (`charge, vx, vy, vz, px, py, pz` as hexadecimal texts, `nan` for NaN) and, in events, `particle_id`. `note` is a comment.
Integers can be larger than 2^53: read them without a detour over binary64.

| Part | Keys of a case |
|---|---|
| `constants` | one object: `sinh2_eta` (E0..E5), `pt2_edges` (Q0..Q7), `rho2_edges`: lists of numbers; `t95` (degrees of freedom to q), `q_single_run` |
| `limits` | `track, level, metric, side` (`>=` or `<=`), `on` (`mean` or `bound`), `limit` (text): the table of section 10 |
| `selection` | `particle`, `n_p`, `expect`: `P, T, H, D` (0 or 1) and `pt, eta, rho` (bin or −1) |
| `rows` | one event: `n_hits`, `rows` as `[hit, label, rank]`, `valid` |
| `files` | several events: `n_hits` (event label to N_h), `rows` as `[event label, hit, label, rank]`, `valid`. A null stands for a null in the file |
| `events` | `hit_particle_id` (per input hit), `particles`, `rows` as in `rows`, `cleanup` (section 4), `error`: true if the program must stop (section 2). Else `kept_tracks` (labels, sorted), `counts` (counts that are 0 are left out), `sums` (`purity_T` and so on: the sums before the division; 0 is left out) |
| `metrics` | `A`, `B` (lists per run, then per event), `scale` (u), `null`; else `mean, s, b, lower, upper` in units of the metric (number or null), `mean_fraction` (m as a fraction, without u); `decisions`: `side, on, limit, holds` |
| `levels` | one object. `bases`: counts of an event; `cases`: `track`, `line` (level and metric), `base`, `steps`, `line_holds`, `levels` (level to true or false, each by its own lines, without public weights). `construction` and `change_per_step` say how the counts of 40 events and 3 runs follow from the base and the steps. Speed cases use the pass times `speed_pass_ns` |
| `verdicts` | `track`, `counts` (a list per run of the counts of each event), `public_weights`, `pass_ns` or null (then there is no R), `record`: null, or on the Accuracy track `{level, mean}` and on the Speed track `{level, R}`, all texts, such as `"L2"` and `"93.4"`; `level` (text, or null for none), `improves_record`. Pass times are for 1,000 events |
| `throughput` | `events, pass_ns, R, lower`, `holds` (level to whether its limit on R is met) |
| `agreement` | step 6 of section 7: `timed` and `submitted` as `[A, B]` of a percentage, `agree` |
| `quantiles` | `values`, `quantiles` (percent as text to value) |
| `documents` | rules 8 to 15, one object. `base`: file name to its text, a valid Speed submission. `cases`: `change` (file name to its new text, or null if the file is missing; other files as in `base`), `pipeline_test`, `overlap_forbidden` (null if the file does not exist), `equal_runs` (pairs of runs with the same scored tracks), `valid`, `rule` (a rule that is broken, or null; for information). Test and validation events are those of `split.json` |
| `generator` | one object: `events` (state, label, first outputs, order of 12 hits), `splitmix64_from_0`; `file_order`, a list of `{seed, files, order}` with file numbers; `value_hash`, a list of `{arrays, sha256}`, each array as `[type, values]`; `inputs_sha256`, one object `{label_hash, sha256}` with pairs `[label, hash]`, not sorted. Types are `float32, uint8, uint16, uint32, uint64, int64, bool`, and `list of uint32` for a nested list, whose values are its inner lists |

Names of counts, per event: `events` = 1; `tracks` = K_ev; `fakes` = F_ev; `N_S`, `M_S_f`, `L_S` for S = T, P, H; `N_hi`, `M_hi_50`, `M_hi_90`, `L_hi` for high pT; and for bins `N_eta2`, `M50_eta2`, `M90_eta2`, in the same way `pt` and `rho`.

A program conforms if it gives every exact value, and every reported value within its tolerance. `python conformance/run.py` does this for `check.py`.

**Status of a second program.** A Rust program written by another author from an earlier state of this text, without seeing `check.py`, passed all vectors of scoring version 1.1 except 9 of the 174 `documents` cases, which test refusal rules that were added after it was written. It has not been run with the new limits of version 1.1.2.

## 12. The track fit

The fit of section 7.3 of `task.md` uses external software: ACTS 48.5.0 through its Python package, and the public evaluation code. It is a long chain of floating-point steps in compiled code, so its last digits can depend on
the processor and the compiler. Observed on one macOS arm64 machine with 7,461 released tracks of 5 events: a second run, and 1 or 3 threads, gave identical bits. The same program under emulated Linux x86-64 (on an arm64 machine, not a real x86-64 processor) fitted and passed the same tracks; the numbers differ by up to a relative 1.7e-6. A native x86-64 machine was not tested. 8 of the 7,461 fitted tracks were within
0.1% of the pT cut, so a small numerical difference can move single tracks across it. The Gaussian fits of the resolution add an iterative minimiser.

For this reason the efficiency after the fit and the resolutions are **reported, and no level depends on them**. The report names platform and versions. No tolerance is promised.

## 13. Changes

| Version | Change |
|---|---|
| 1.1 | first strict definition; see `CHANGES-v1.1.md` for the differences from `task.md` 1.0 and their effect |
| 1.1, note of 2026-12-24 | note on ties in section 5 (package version 1.1.1). No rule, limit or vector changed |
| 1.1.2 | four groups of limits of section 10: Accuracy L2 of `eff_T_90` from 93.01 to 92.55; Speed L2 of `R` from 10 to 8; `duplicate_rate_high_pT` of Accuracy L2 to L4 from 0.92 to 0.20; `eff_eta0_90` to `eff_eta4_90` of Accuracy L2 to L4 from 93.49 / 91.94 / 86.97 / 93.83 / 95.84 to 93.03 / 91.52 / 86.16 / 93.39 / 95.65. No other rule or limit changed. The vectors that depend on these limits were made again |
| 1.1.3 | the forbidden list of rule 14 is published: 444 training events of `ttbar_pu200` are refused, and `ttbar_pu0` is open. No limit or formula changed. In the vectors only the version changed |
