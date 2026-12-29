# Scoring definition of `microboone-nue-selection`

Scoring version 1.1, frozen 2026-12-28. This text defines the verdict, from the public files to the level. Any program in any language that follows it gives the same verdict.
`check.py` is one such program; if it differs from this text, the text decides and the program is corrected. `conformance/vectors.json` holds test values (section 11).

Results are of three kinds:

- **exact**: integers (counts, keys, splits) and yes/no decisions. Two correct programs agree on every one.
- **reported**: binary64 numbers. Tolerance: |a − b| ≤ 1e-9 · max(1, |b|).
- **limits**: a condition "x ≥ L" is met if x ≥ L − 1e-9, and "x ≤ L" if x ≤ L + 1e-9, in binary64. This holds only for the conditions of sections 9 and 10. Everything else (integers, the cuts of section 3, score ≥ t, energy < 600, section 7) is compared exactly.

## 1. Arithmetic and constants

binary64 is IEEE 754 double precision, rounding to nearest, ties to even. binary32 input values are widened exactly before any use. Decimal constants mean the nearest binary64 value.
Sums over bins may be taken in any order: with positive terms and fewer than 100 terms the difference is far below the tolerance.

All constants are here and in `reference/constants.json`, there as texts (only N_full is a number). Names in the file: `true_nue_per_bin` = T_0 … T_39, `excess_weight_per_50MeV` = ℓ_0 … ℓ_15 (later ones are 0), `inclusive_events_full` = N_full, `inclusive_weight_full` = W_full, `beam_off_events` = X, `dirt` = D, `beam_off_all` = O, `beam_off_low` = O_low, `ref_excess` = S_ref, `ref_total` = T_ref, `ref_efficiency` = ε_ref, `f` = f.

| Name | Value | Meaning and source |
|---|---|---|
| W_full | 0.7574 | weight of one inclusive event when the full sample is used, at 6.369e20 protons on target (section 5) |
| N_full | 753467 | events in the 18 inclusive files |
| X | 1589065.5 | beam-off events with a flash at this exposure: (6.369e20 / 4e12) spills · 0.998e-2 (arXiv:2012.07928, Table I) |
| D | 1.0 | dirt events, all energies and also below 600 MeV (arXiv:2110.13978, Fig. 8 and Table IV) |
| O, O_low | 6.4, 1.9 | beam-off events of Wire-Cell, all energies and below 600 MeV (arXiv:2110.13978, Fig. 8 and Table IV) |
| ε_ref | 0.46 | efficiency of Wire-Cell |
| S_ref, T_ref | 32.5, 53.3 | Wire-Cell itself in the counting of section 6: selected excess and all selected events below 600 MeV, from its published efficiency curve and backgrounds, for the energy estimate most favourable to it (no bias, 10% resolution). Its published table has 30.3 and 61.5; with these F would be 1.37 times larger (`sources.md`) |
| f | 0.072 | relative systematic error of Wire-Cell's prediction after constraints: 5.0 / 69.6 (Table IV) |

## 2. Public files

The 38 HDF5 files of `files.json`: 18 inclusive files (DOI 10.5281/zenodo.8370883) and 20 electron-neutrino files (DOI 10.5281/zenodo.7261921), with size and MD5 from Zenodo. All events of all files are used.
Every table with several rows per event has a companion `<table>/event_id.seq_cnt` with rows (event number in the file, number of rows). An event without an entry has zero rows. The rows of a table follow the events in order.

**Identity of an event.** `event_table/event_id` holds (run, subrun, event), three integers. Written in decimal without leading zeros:

- **key** = first 16 hexadecimal digits (lower case) of SHA-256 of the ASCII text `mbnue-key-v1|<run>|<subrun>|<event>`. All keys are different.
- **split**: h = the first 8 bytes of SHA-256 of `mbnue-split-v1|<run>` as a big-endian unsigned integer; m = h mod 20. m = 0 to 8: training (0). 9 to 11: validation (1). 12 to 19: test (2). So **no run is in two splits**, in either sample.
  `split.json` lists all runs.
- **group** = h mod 100, from 0 to 99, with h from `mbnue-group-v1|<run>|<subrun>`. It is used for errors only.

## 3. Truth of an event

From `event_table`: `is_cc`, `nu_pdg`, `nu_energy` (GeV, binary32), `nu_vtx` = (x, y, z) (cm, binary32, true position, not shifted for space charge).

- **Inside the fiducial volume:** 3 < x < 253.35 and |y| < 113.5 and 3 < z < 1033.8. All six comparisons are strict.
- **Signal condition:** `is_cc` = 1 and |`nu_pdg`| = 12 and inside the fiducial volume.

| kind | Sample | Signal condition | Use |
|---|---|---|---|
| 0 | inclusive | no | background |
| 1 | electron-neutrino | yes | signal |
| 2 | inclusive | yes | sample test only (section 8); neither signal nor background, because kind 1 already describes these events |
| 3 | electron-neutrino | no | ignored |

- **ebin** = min(80, ⌊20 · `nu_energy`⌋), computed in binary64: bins of 50 MeV in true neutrino energy; 80 holds everything from 4 GeV.
- **cosmic** = 1 if the event is inclusive, has no row in `edep_table` (no simulated energy on any hit) and has at least one flash with `opflash_table/totalpe` > 50; otherwise 0. Its hits are a real cosmic recording. Its light mostly comes from a simulated neutrino outside the tank, so **it is not a beam-off event** (section 5). Kind 2 is possible by this definition but does not occur in the 38 files.
- **category** is for reports only: 0 for kinds 1 to 3; for kind 0, the first that applies: 1 no simulated deposit (no row in `edep_table`), 2 vertex outside, 3 neutral current (`is_cc` ≠ 1), 4 |`nu_pdg`| = 14, 5 other.

**`truth.csv`** has the header `key,split,kind,cosmic,group,ebin,category` and one line per event, sorted by key, integers without padding, line feed after every line. SHA-256 for all 38 files:
`64a0409019b57a903695b81e8e40d81d7506d0adc3cb2860feadaf261ab23b33`. A program must stop without a verdict if its table differs.

## 4. Predictions

A submission holds `manifest.json`, `model/`, and either `run_1/` alone or `run_1/`, `run_2/` and `run_3/`. Each run directory holds `val.csv` and `test.csv`, and either none or all of
`test_S1.csv`, `test_S2.csv`, `test_S3.csv` (section 9).

**Prediction file.** First line `key,score,energy`. Then one line for each event of the split, in any order, each key exactly once. This includes kinds 2 and 3. Every line ends with one line feed (byte 10); there are no other bytes, such as spaces or
carriage returns.

- `key`: 16 lower-case hexadecimal digits.
- `score`: any finite number; higher means more like an electron neutrino.
- `energy`: the estimated neutrino energy in MeV, above 0.

Numbers match `-?[0-9]+(\.[0-9]+)?([eE][+-]?[0-9]+)?` and are read as the nearest binary64 value. −0 equals 0.

**Refusals.** The checker reports the first broken rule and gives no score. The order is that of the table, except that 3.1 to 3.5 are applied file by file; inside a file, each rule is applied to all lines before the next rule.

| Rule | Refused if |
|---|---|
| 1.1 | `manifest.json` is missing or not a regular file |
| 1.2 | it is not one valid JSON object in UTF-8, or a key occurs twice in an object |
| 1.3 | its keys are not exactly those of section 10 |
| 1.4 | task or version is wrong |
| 1.5 | a text is empty or contains `<` or `>`, or `statement` or `cost` is not as in section 10 |
| 1.6 | `test_evaluations` is not an integer from 1 |
| 1.7 | `outside_material` is not a list of non-empty texts without `<` and `>` |
| 1.8 | `files` does not map paths to SHA-256 values |
| 2.1 | the directory holds anything else than described above, or a link or special file anywhere |
| 2.2 | the run directories are not `run_1` alone or `run_1`, `run_2` and `run_3`; or a file of a run is missing; or there are three runs and `model/train.sh` is missing |
| 2.3 | the files present, except `manifest.json`, are not exactly the keys of `files` |
| 2.4 | a SHA-256 value differs |
| 3.1 | wrong first line, or the file does not end with a line feed |
| 3.2 | a line does not have this form; so NaN, infinity, empty fields and empty lines are refused |
| 3.3 | the keys are not exactly the events of the split, each once |
| 3.4 | a number is infinite in binary64, or an energy is not above 0 in binary64 (so 1e-400 is refused) |
| 3.5 | all scores of a file are equal |
| 3.6 | two runs order all test events in the same way: for every pair of events, the relation (below, equal, above) of the two scores of `test.csv` is the same in both runs |

Rules 3.1 to 3.5 are tested file by file, runs in the order of k, files in the order `val.csv`, `test.csv`, S1, S2, S3. Rule 3.6 is tested once, after all files of all runs, for the pairs (1, 2), (1, 3), (2, 3). It is a check for accidental copies and does not stop a deliberate one. A method without randomness must let the seed choose something real, for example a random sample of the training runs.

## 5. Weights

Everything is counted at 6.369e20 protons on target, the exposure of the Wire-Cell result.

**Signal.** T_0 … T_39 are the true electron-neutrino events in the fiducial volume, by true energy: T_0 below 200 MeV; T_K for K = 1 to 38 from 100·(K + 1) to 100·(K + 2) MeV; T_39 from 4 GeV. For ebin j the index is K(j) = 0 for j < 4, ⌊j/2⌋ − 1 for 4 ≤ j ≤ 79, and 39 for j = 80.
They come from the published spectrum of arXiv:2110.13978 (Fig. 2), scaled so that Wire-Cell's published efficiency curve selects its published 535.5 events (`sources.md`):

The row gives the tens of K, the column the units.

| K | +0 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 | +9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0+ | 2.740 | 9.600 | 22.017 | 34.123 | 45.054 | 55.314 | 57.865 | 58.792 | 59.843 | 60.533 |
| 10+ | 62.316 | 57.483 | 55.840 | 52.675 | 48.806 | 43.954 | 42.924 | 39.705 | 38.683 | 32.151 |
| 20+ | 31.515 | 29.228 | 25.078 | 23.309 | 21.466 | 19.789 | 16.053 | 14.791 | 13.484 | 12.099 |
| 30+ | 10.557 | 8.836 | 7.969 | 6.833 | 5.833 | 5.734 | 4.656 | 3.719 | 3.354 | 17.505 |

T = Σ T_K = 1162.226. The weight of one signal event of bin K in a split with n_K signal events is T_K / n_K. If n_K = 0, the bin selects nothing, but T_K stays in T.

**Inclusive events.** In a split with n_inc inclusive events (kinds 0 and 2), each event has the weight w = W_full · N_full / n_inc.

**Cosmic-only events.** In a split with n_cos cosmic-only events, each one is counted as x = X / n_cos beam-off events, 72.7 in the test split. All events with cosmic = 1 count, of any kind.
**x is a penalty fixed by this task, not a measured rate.** Real beam-off events that pass a light filter hold a cosmic ray in time with the beam; these events mostly do not. For a selection that uses light, x·c is therefore neither an estimate nor a limit of its beam-off background.

A split without inclusive, cosmic-only or signal events has no result; this cannot happen with the public files.

**Excess model.** ℓ_j is the published weight of the MiniBooNE-like excess (arXiv:2110.14080, Fig. 2): ℓ_4 = 6.37, ℓ_5 = 5.64, ℓ_6 = 3.74, ℓ_7 = 1.51, ℓ_8 = 1.07, ℓ_9 = 0.75, ℓ_10 = ℓ_11 = 0.476, ℓ_12 to ℓ_15 = 0.152, otherwise 0. The score uses only j < 12, that is true energies below 600 MeV.

## 6. The two scores

For a threshold t, an event is **selected** if score ≥ t, and **low** if it is also true that energy < 600. The integers are: s_j and l_j, the selected and the low signal events in ebin j; b and b_low, the selected and the low events of kind 0; c and c_low, the selected and the low
cosmic-only events. (c counts events with cosmic = 1 of any kind. Those of kind 0 are also counted in b: b stands for beam spills in which the neutrino left nothing in the tank, c for the penalty of section 5.)

**M, efficiency times purity:**

    ε = (1/T) Σ_j s_j · T_K(j) / n_K(j)
    a = max(1, ε / ε_ref)
    P = ε·T / (ε·T + w·b + (D + O)·a + x·c)
    M = ε · P

**F, sensitivity factor below 600 MeV relative to Wire-Cell** (ratio of the squared significances):

    S = Σ_{j<12} ℓ_j · l_j · T_K(j) / n_K(j)
    N = Σ_{j<12} s_j · T_K(j) / n_K(j)  +  Σ_{j≥12} l_j · T_K(j) / n_K(j)
    a_low = max(1, S / S_ref)
    B = N + w·b_low + (D + O_low)·a_low + x·c_low
    F = [ S² / (B + (f·B)²) ] / [ S_ref² / (T_ref + (f·T_ref)²) ]

- **Energy below 600 MeV.** The excess S needs both: true energy and submitted energy below 600 MeV. A beam electron neutrino counts against the result if **either** is below 600 MeV. So a clever energy estimate cannot hide this background.
- If nothing is selected, ε = M = S = F = 0. B is always positive.
- **The beam-off term is never a constant alone.** O·a is a floor that is always present, and every selected cosmic-only event adds x events to it.
- F(f = 0) and F(f = 0.1) are reported: the same formula with this f in both brackets.
- **F is not an exposure**, because the error f does not shrink with more data. The **equivalent exposure** is the exposure, in units of Wire-Cell's, at which Wire-Cell itself would have this F: E = F / (1 + h − h·F) with h = f²·T_ref = 0.2763. It is reported next to F. Examples: F = 1.7 gives E = 2.1, F = 2 gives 2.8, F = 2.5 gives 4.3.
  For F ≥ (1 + h)/h = 4.62 the denominator is not positive: no exposure would be enough, and E is null. The sign of the denominator is tested in binary64 without tolerance.

## 7. Threshold

**The checker sets the threshold, from the validation split alone.** For every different score value t of a signal event (kind 1) of `val.csv`, compute M(t) with the counts and the weights (n_K, w, x) of the validation split, but with b + 1 in place of b; c is not changed. Let M_max be the largest value.
The threshold is the **highest** t with M(t) ≥ M_max · (1 − 1e-12). The same number is used for `test.csv` and for the shifted files. Nothing else in the submission can change it.

## 8. Errors, bounds and the sample test

- **Signal.** For g = 0 to 99, leave out the signal events of group g (from s_j, l_j and n_K) and compute M_g and F_g, with new a and a_low; the background counts and T stay. A bin that becomes empty selects nothing. Groups without signal events count too. σ² = (99/100) Σ_g (M_g − mean)², where mean is the mean of the 100 values M_g; the same for F.
- **Background.** u(n) is the 95% upper limit of a Poisson mean: the solution u > 0 of Σ_{i=0..n} e^(−u) u^i / i! = 0.05. u(0) = 2.995732…, u(1) = 4.743865…, u(10) = 16.962219… ; relative accuracy 1e-12 or better. d is the loss of M if b is replaced by u(b), and the loss of F if b_low is replaced by u(b_low).
- **Lower bound** = value − √( (1.6448536269514722 · σ)² + d² ).
- The bound does **not** contain an uncertainty of the beam-off background, of the common scale (about 5%) or of the simulation. No limit on the beam-off background is given, because the cosmic-only events cannot support one.
- **Sample test.** k₁ of n₁ events of kind 1 and k₂ of n₂ events of kind 2 are selected. With p = (k₁ + k₂)/(n₁ + n₂), z = (k₁/n₁ − k₂/n₂) / √( p(1 − p)(1/n₁ + 1/n₂) ); z = 0 if n₂ = 0 or p is 0 or 1. Events are counted without weights. A large |z| means that the model recognises
  the simulated sample and not the electron.

## 9. Shifted hits

The evaluator repeats the prediction of the test split with changed hits. Values are computed as the binary64 product, rounded once to binary32; nothing else changes, including the order of the hits.

| Name | Change |
|---|---|
| S1 | `integral` · 0.95 |
| S2 | `integral` · 1.05 |
| S3 | `rms` · 1.05 |

M_S and F_S are computed as in section 6, with their own cosmic counts and the threshold of section 7. **Stable** means, for each of the three: M_S ≥ 0.95 · M and F_S ≥ 0.90 · F. A run without the three shifted files is not stable. There is no separate condition on the cosmic counts: one more selected cosmic-only event alone lowers M by x / (denominator of P + x), which is 5 to 9% for the selections of L3 and L4, so it mostly breaks the condition for M.

## 10. Levels, score and manifest

A submission has one run (`run_1`) or three (`run_1`, `run_2`, `run_3`, trained with three different seeds). The submitter uses the seeds 1, 2 and 3. For verification 2 the evaluator draws three new seeds after the submission is frozen and puts the new trainings into `run_1`, `run_2` and `run_3` in the order of drawing (`task.md`, section 12). The scoring does not depend on the seeds.

| Condition on one run, test split | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| M | value ≥ 0.15 | value ≥ 0.18 | value ≥ 0.35 | lower bound ≥ 0.60 |
| F | – | – | value ≥ 0.7 | lower bound ≥ 1.7 |
| cosmic gate: selected cosmic-only events | c ≤ 3 | c ≤ 3 | c ≤ 1 | c ≤ 1 |
| sample test | \|z\| ≤ 3 | \|z\| ≤ 3 | \|z\| ≤ 3 | \|z\| ≤ 3 |
| stable under S1, S2, S3 | – | – | – | yes |

- **A run holds a level** if it meets every condition of this level and of all lower levels.
- **With one run,** the submission meets a level if this run holds it; at most L2.
- **With three runs,** it meets a level if **at least two of the three runs** hold it. All three are reported.
- **score** = M of the single run, or the middle one of the three values of M (for equal values, the smaller run number counts as the smaller M). F and E of the same run are reported next to it.
- `conditions_met` is the highest level that the numbers meet. `milestone` is the same, with two exceptions. It is at most L2 while `verification` is below 2, because **L3 and L4 need trainings repeated by the evaluator, from source code and with new seeds** (`task.md`, section 12); only the numbers of the repeated trainings decide.
  It is null if `outside_material` is not empty, or if the truth table is not the published one.
- **Record.** `improves_record` is true if the milestone is L3 or L4 and either there is no record, or the lower bound of M of the run that gives the score is above the score of the record (compared in binary64 without tolerance).
- The lower bounds cover the statistical errors counted here, not the beam-off background that a selection really keeps.
- L3 and L4 are results on open simulation. They stay **candidates** until the selection has been run on a real beam-off sample (`task.md`, section 9).

**Manifest.** One JSON object with exactly these keys: `task` ("microboone-nue-selection"), `version` ("1.1"), `name`, `statement` (object with the texts `tried`, `artefact_checks`, `no_shortcuts`), `signed_by`, `test_evaluations` (integer from 1), `outside_material` (list of texts, `[]` for none),
`cost` (object with the numbers `parameters` and `gpu_hours`, from 0 and below 1e300, and the text `hardware`), `files` (path relative to the submission, with `/`, to SHA-256 in lower case).

**Last line of the checker:** one JSON object. `conditions_met` and `milestone` are "L1" to "L4" or null; `level` is the text that belongs to `verification`; after a refusal the results are null. Fields: `valid`, `conditions_met`, `level` ("Self-reported", "Inference-verified", "Reproduced"), `verification` (0, 1, 2), `milestone`, `score`, `F`, `exposure`, `improves_record`, `rule`, `message`.

## 11. Conformance vectors

`conformance/vectors.json` is an object with seven lists. A case passes if every expected value agrees: integers, keys, levels and yes/no exactly, all other numbers, also `threshold`, as "reported".

- `hash`: `run`, `subrun`, `event` and the expected `key` (text), `split`, `group`.
- `truth`: `sample` ("inclusive" or "nue"), `is_cc`, `nu_pdg`, `nu_energy`, `nu_vtx` (binary32 values, written as exact decimals), `n_deposits`, `flashes` (list of `totalpe`), and the expected `kind`, `cosmic`, `ebin`, `category`.
- `score`: in these small tables the constants W_full and X of section 1 are replaced by the given `W_full` and `X`, so that the weights have a realistic size. `truth` (lines of a small `truth.csv` without header), `val`, `test`, `S1`, `S2`, `S3` (lines of prediction files without header; the shifted ones may be null), and `expect`: `threshold`, integers `b`, `b_low`, `c`, `c_low`, `k1`, `n1`, `k2`, `n2`; numbers `efficiency`, `purity`, `M`, `F`, `F_f0`, `F_f0.1`, `S`, `N`,
  `sigma_M`, `sigma_F`, `bound_M`, `bound_F`, `exposure` (E, or null), `z`; `shifts` (M, F, c for each, or null). Texts are used for `W_full` and `X`; levels are "L1" to "L4" or null. Next to `expect` stand `level_as_three_runs` and `level_as_one_run`, the levels if three runs, or one, had these values, without rule 3.6.
- `counts`: the same results from integer counts of realistic size. `rows` holds [group, ebin, number of signal events, selected, low]; `b`, `b_low`, `c`, `c_low`, `n_inc`, `n_cos`, `k2`, `n2` as above; `shifts` holds for S1, S2, S3 the selected and low events for the same rows, and
  the counts; n_inc and n_cos are the same. W_full and X are those of section 1. n₁ and k₁ are the sums of the rows. `expect` has no `threshold`.
- `levels`: `runs` holds one or three runs with M, F, the two bounds, `c`, `z` and `shifts` (as above, or null); `expect` holds the `level` and the `score` of section 10, before the two exceptions for `milestone`.
- `order`: two score lists `a` and `b`, and `same`: whether rule 3.6 refuses them.
- `line`: `text` (a prediction line, without line feed) and `ok`: whether rule 3.2 accepts it.
