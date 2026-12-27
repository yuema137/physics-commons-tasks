# Scoring definition of `cms-hh4b`

Scoring version 1.2.2, 2026-12-27. This text defines the verdict, from file bytes to level. Any program that follows it gives the same verdict.
`check.py` is one such program; if it differs from this text, the text decides and the program is corrected. `conformance/vectors.json` holds test values (section 9).

Two kinds of result:

- **exact**: integers and yes/no decisions of sections 2 to 4. Two correct programs agree on every one. The yes/no results of section 7 are compared exactly as well, but they follow from reported numbers.
- **reported**: binary64 numbers. Tolerance: |a − b| ≤ 1e-9 · max(1, |b|). Levels compare such numbers with decimal limits and count a value as reached if it is at most limit · (1 + 1e-9). Two correct programs can differ if a value lies
  within the tolerance of a border of section 7; the result of `check.py` then stands.

## 1. Arithmetic

binary64 is IEEE 754 double precision, rounding to nearest, ties to even. binary32 values are widened exactly. Integer sums need up to 64 bits; the comparison of section 4 needs wider integers or exact rationals.
⌊x⌋ is the largest integer not above x. "mod 2⁶⁴" means unsigned 64-bit arithmetic that wraps around.

## 2. From the public files to the arrays

**Files.** The 117 Parquet files of `files.json`, from CERN Open Data record cms-93965, in the order of that list within each sample, with size and Adler-32 checked. They form four samples: three-tag data, label 0; top
simulation, 1; signal simulation, 2; mixed data, 3.

**Selection.** Keep a row if all listed columns are true:

| Sample | Columns | Other |
|---|---|---|
| three-tag data | `SR`, `threeTag` | drop all rows of run period 2016G (file `part_UL16_postVFP_G`) |
| top, signal | `SR`, `fourTag`, `passHLT` | |
| mixed data | `SR`, `fourTag` | |

**Weight.** Let w be a binary64 number:

- three-tag data: w = `pseudoTagWeight` · `FvT`. In the files of `UL16_postVFP_F` and `UL16_postVFP_H`, w is then multiplied by 798590 and divided by 460199, in this order (repair of 2016G);
- top and signal: w = `weight`. In the signal file of 2018 (`part_UL18_0`), w is then multiplied by 1000 and divided by 499, in this order (repair of the 2018 signal).

The integer weight is W = ⌊w · 2²⁴ + 0.5⌋. One event at full luminosity is 2²⁴ units. Negative weights are kept.

**Mixed data.** The run period of a file is the part of its name from `UL` to the period letter, for example `UL17_C`. The three periods `UL16_postVFP_F`, `_G` and `_H` count as one period here. For each period, W = ⌊Y / N⌋, with Y the sum
of W of the selected three-tag data and N the number of selected mixed events. So the mixed sample has the yield of the repaired three-tag sample in each period.

**Event identity and split.** With run r (`run`), luminosity block l (`luminosityBlock`) and event number e (`event`), all mod 2⁶⁴:
h = mix((r · 1000003 + l) · 1000003 + e), where mix(v) is: v ← v xor (v >> 33); v ← v · 0xff51afd7ed558ccd; v ← v xor (v >> 33); v ← v · 0xc4ceb9fe1a85ec53; v ← v xor (v >> 33).
Let f = h mod 1000. Training: f < 600. Validation: 600 ≤ f < 750. Test: f ≥ 750. Events with the same identity are always in the same set. Mixed events are used only in the test set; the others are dropped.
The group of a test event is ⌊(f − 750)/5⌋, from 0 to 49.

**Row order.** Number all selected events i = 0, 1, 2, … in the order of labels, files and rows. This numbering includes the mixed events that are dropped later. Sort by mix(h xor mix(i + 1)), then by i. The training, validation and test arrays are the rows of each set in this order.

**Inputs of the model.** `jets`: binary32, shape (n, 10, 4), with the columns `_pt`, `_eta`, `_phi` and `_mass` (GeV, 1, radian, GeV) of `CanJet1` to `CanJet4` and `NotCanJet1` to `NotCanJet6`. `njet`: int32, the column `nSelJets`. The values of `jets` are made in these steps:

1. Convert all values to binary32. If a value of a jet is then not finite or its pT is not positive, the jet is missing: all four values are 0, and the next steps do not apply to it.
2. Continue in binary64, with every operation rounded separately and in the order written. Let P = 6.283185307179586 and H = 3.141592653589793.
3. **Turn the event.** With h from above, let u = ⌊mix(h xor 0x9e3779b97f4a7c15) / 2¹¹⌋, an integer below 2⁵³, and ρ = (u · 2⁻⁵³) · P. For every jet, a = φ + ρ, then φ ← a − ⌊(a + H) / P⌋ · P. The angle ρ is the same for all jets of an event.
4. **Put all values on one grid.** pT ← (⌊32 pT⌋ + 0.5)/32 and the same for the mass; η ← (⌊512 (η + 2⁻¹⁶)⌋ + 0.5)/512; φ ← (⌊512 φ⌋ + 0.5)/512. The results are exact in binary32.

Steps 3 and 4 remove a trace of how the files were made: φ is stored with a range and a number of digits that depend on the sample. They change the angles between jets by less than 0.002 and pT by less than 0.02 GeV.

`arrays.json` gives the numbers of events, the total W of each sample over **all** its selected events (T₀, T₁, T₂, T₃), the weight of each period (the three joined periods are listed one by one, with the same value) and the SHA-256 of every array (little-endian values, row by row). The arrays are `jets` (binary32) and `njet` (int32) of all three sets, `label` (int8) and `weight` (W, int64) of training and validation, all under `public/`; and under `truth/` `label` and `weight` of validation and test, and `test_group` (int32).

## 3. Submission and refusals

| Path | Content |
|---|---|
| `manifest.json` | one JSON object, see `example/manifest-template.json` |
| `seed_<k>/val.npy`, `seed_<k>/test.npy` | scores of run k for all validation and all test events; k is 1, 2 and 3 |
| `model/` | `model.py` and all files that it needs |
| `training/` | training code and `log.txt` |

A score file is a NumPy `.npy` file, format version 1.0, type `<f4` (little-endian binary32), one-dimensional, one value per event in the order of section 2. A higher score means more signal-like. Any scale is allowed.

A submission is **refused** if a rule is broken. The checker tests the rules in this order and gives the number of the first broken one.

1. `manifest.json` is missing, is a link, is not valid JSON (NaN, Infinity and repeated keys are not allowed), has other keys than the template (allowed in addition: `equal_runs_explained`, `notes`), lacks an answer or still holds a template text (any text with `<`).
   `networks_per_run` and `test_evaluations` must be integers of at least 1, the four `no_...` statements must be `true`, `choices_made_on` must be `validation`, `seeds` must be [1, 2, 3], and `final_runs`, the number of complete runs with the final settings, must be 3.
2. The directory holds a link, a special file, or a file or directory that is not in the table.
3. The `seed` directories are not exactly `seed_1`, `seed_2` and `seed_3`, or `val.npy`, `test.npy`, `model/model.py`, `training/log.txt` or the training code is missing.
4. The files on disk are not exactly those of `files` in the manifest, or a SHA-256 differs.
5. A score file has another format, type, shape or length.
6. A score is NaN or infinite.
7. All scores of a file are equal. (−0 equals 0.)
8. Two runs have equal test scores and `equal_runs_explained` is missing.

## 4. Bins

Bins are made for each run separately. **Their edges come from validation events only.**

**Step 1: cells of equal signal.** Take the validation events with label 2. S(t) is the sum of W of those with score ≥ t, S the sum of all. For k = 1 to 19, T_k is the largest score t among these events with 20 · S(t) ≥ k · S. Equal values count
once. With m different values there are m + 1 cells: cell 0 is score ≥ the largest value, the last cell is score < the smallest value. A score equal to an edge belongs to the cell above it.

**Step 2: joining and cutting cells on validation events.** For a set of events and a background sample j (0 and 1), let W_j be the sum of W, V_j the sum of W², and Y_j the sum of W over all validation events of the sample. Define

B = Σ_j W_j T_j / Y_j and V = Σ_j V_j (T_j / Y_j)².

A set of events is **full** if its signal sum is above 0, B > 0 and **B² ≥ 60 · V**. Start with an empty open bin and go through the cells from the top:

1. If the open bin together with the whole cell is not full, add the cell to the open bin and go to the next cell.
2. If it is full, look at the bin that this would give. It is **too wide** if it consists of three or more cells (a lower part left by a cut, see 4, counts as one cell), or of two cells and has B² > 240 · V. A bin of one cell is never too wide.
3. If it is not too wide, add the cell, close the bin, start a new open bin and go to the next cell.
4. If it is too wide, cut the cell. The cut t is the largest score (the first from the top; the sums need not rise steadily) among the validation events of the cell (all labels) for which the open bin together with the events of the cell with score ≥ t has a signal sum above 0, B > 0 and **B² ≥ 80 · V**. If there is no such t, or if it is the smallest score in the cell, do as in 3. Otherwise t becomes a new edge. The upper
   part, score ≥ t, is a cell of its own; add it to the open bin and close the bin. The lower part is a cell of its own as well. Start a new open bin and treat the lower part as the next cell, from 1.

An open bin that is left at the end joins the last closed bin if its own signal sum is above 0. If the sum is not above 0, or if no bin was closed, it stays a bin of its own. All comparisons are exact. After this step the edges are the T_k and all cuts, in falling order, and the cells are numbered again from the top, starting at 0.

**Step 3: joining again on test events.** Go through the bins of step 2 from the top, with sums over test events, also in Y_j. Add each to the open bin; as soon as the open bin is full, close it. For a rest at the end the same rule holds as in step 2, with sums over test events. Nothing is cut here. This is done once with three-tag data and top (the **primary** background), and once with mixed data in
place of three-tag data (the **mixed** background: samples 3 and 1).

**Why cells are cut.** Without cuts a very good score was punished: with hardly any background among the signal, one bin had to swallow whole cells until it was full, in the end the last cell with all the background. Now such a bin takes only the next events in the order of the score, up to an effective number of 80. It is 80 and not 60, so that the bin almost never falls below 60 on the test events, which would join it to the rest again. Events with equal scores cannot be cut apart.
So give scores with fine steps, for example the logarithm of the odds, and not probabilities rounded to 0 and 1.

A sample whose Y_j is not positive cannot occur in the prepared data and has no defined result; the same holds in step 2, and in step 1 for S ≤ 0. B²/V is the effective number of background events. The rule keeps the statistical error of the background in every bin that counts below 13%, so an almost empty bin cannot produce a low limit.

## 5. Expected limit of one run

For each final bin, with sums over the test events in it, and S and Y_j the sums over all test events:

- signal s = (signal W in the bin) · T₂ / (S · 2²⁴);
- background b = Σ_j W_j T_j / (Y_j · 2²⁴), and its variance v = Σ_j V_j T_j² / (Y_j² · 2⁴⁸);
- corrected background **b′ = b + v/b**. The addition removes the leading bias from the finite background sample, which would otherwise make the limit slightly too low.

A sample with Y_j = 0 gives no background, and with S ≤ 0 all s are 0. This can happen only in small test vectors. Bins with s ≤ 0 or b ≤ 0 are left out. The limit Λ is the positive solution μ of

2 · Σ [ μ s − b′ · ln(1 + μ s / b′) ] = z², with z = 1.959963984540054.

The left side rises with μ, so the solution is unique; solve it to full binary64 precision, for example by bisection. If no bin is left, Λ is infinite. Λ is the median expected 95% CLs upper limit on the signal strength for a background-only
experiment, in the asymptotic approximation and **with statistical uncertainties only**.

Also reported, without effect on the level: Λ_flat5 = z / √( Σ s² / (b′ + (0.05 b′)²) ), with a 5% independent background error in each bin.

## 6. Several runs and uncertainties

Let x_r be Λ of run r, for n runs. A submission has n = 3; other n occur only in test vectors. The **score** is the mean A of x_r on the primary background. M is the mean on the mixed background.

- **Statistical error σ.** For each group g from 0 to 49, leave out all test events of the group and compute s, b, v, b′ and Λ again, with the same final bins and the same T; S and Y_j are the sums over the remaining events. Let y_g be the mean of Λ over
  the runs. σ² = (49/50) · Σ_g (y_g − mean of y)².
- **Scatter of runs.** s_r is the standard deviation of x_r with the denominator n − 1.
- **Upper 95% bound.** U = A + √( (1.644854 σ)² + (t s_r)² / n ), with t from this table (n ≥ 10 uses the last value). U does not exist for n = 1.

| n | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| t | 6.313752 | 2.919986 | 2.353363 | 2.131847 | 2.015048 | 1.943180 | 1.894579 | 1.859548 | 1.833113 |

σ contains the finite test sample, not the finite validation sample. If any limit is infinite (also on the mixed background or in the jackknife), there is no defined result. This cannot happen with the prepared data.

## 7. Levels

| Level | Condition |
|---|---|
| Entry | n = 3 and A ≤ 5.5 |
| L1 | Entry, the transfer condition, and A ≤ 4.9 |
| L2 | L1 and A ≤ 4.5 |
| L3 | L2, the network condition, and U ≤ 3.8 |
| L4 (candidate) | L3 and U ≤ 3.1 |

Entry counts as a level. The milestone is the highest level reached. L4 is written as `L4` in the verdict, but it is always a candidate: it is reached on the open background model and still has to be confirmed on real four-tag data. The constants A_ref = 5.44 and M_ref = 6.144 are the results of the example trees; A_net = 4.419 and M_net = 4.891 are those of our network reference, the means of its runs 1 to 3. All constants are in `levels.json`.

**Transfer condition.** Let g = 1 − A/A_ref and g_m = 1 − M/M_ref be the gains over the example trees on the two backgrounds. The condition holds if g ≤ 0 or **g_m ≥ g/2**. If it does not hold, the result gets no level above Entry,
however low A is. This comparison has no tolerance. The reason: a gain that shows up on only one of two background models is not a gain in recognising the signal.

A result with outside material (`outside_material` other than `none`) gets no level. It is listed separately.

**Network condition** (for L3, L4 and for records). Let h = 1 − A/A_net and h_m = 1 − M/M_net be the gains over our network reference. The condition holds if h ≤ 0 or **h_m ≥ h/2**, again without tolerance. So the part of the gain that goes beyond the reference must also show up on the mixed background.
If only this condition fails, a result can still have L2.

**Record.** A result improves the record R (the mean A of the present holder) if it has a level, meets both conditions and has U < R.

## 8. Report

`check.py` prints for each run the limits and the bins, then the means and errors, the data equivalent (A_net/A)² with statistical errors only (section 8 of `task.md`; it has no effect on the level), and last one JSON line with `valid`, `level` (kind of evidence), `verification` (0 self-reported, 1 predictions rerun by the evaluator, 2 training rerun as well), `milestone`, `score` (A),
`improves_record`, `rule` and `message`. Exit code: 0 scored, 1 refused, 2 no verdict (wrong or incomplete prepared data).

**Repeated training.** The evaluator deletes all shipped weights and derived data files before the training is repeated. With `--repeat DIR` the program also scores one run that the evaluator trained with a new seed, not 1, 2 or 3. Let A and s_r be the mean and scatter of the submitted runs on the primary background and Λ′ the new limit. The repetition is accepted if Λ′ ≤ 1.03 A and |Λ′ − A| ≤ 5 s_r.
Otherwise, and always for L3, L4 and for records, the evaluator trains three runs with three new seeds. They are stored as `seed_1` to `seed_3` in a new submission directory, with `seeds` [1, 2, 3] as before and the true seeds in `notes`, and the result of that directory counts. The JSON line does not depend on `--repeat`.

## 9. Conformance vectors

`conformance/vectors.json` holds `levels`, with keys `entry`, `L1`, `L2`, `L3`, `L4`, `reference` and `network`, and two lists. These are test values for the constants of section 7, not the real ones.

- `runs`: each case has `totals` [T₀, T₁, T₂, T₃], `val` and `test`. `val` has `score`, `label`, `weight`; `test` has these and `group`. Scores are binary32 values as C-style hexadecimal text (`float.hex` of Python), weights are integers. `expect` has `edges` (all edges after step 2: the m different values T_k and the cuts,
  falling, hexadecimal; zero may have either sign), and for `primary` and `mixed`: `cells` (for each final bin, the list of its cell numbers after step 2), `limit`, `limit_flat5`, `signal`, `background` (b, without correction), `variance` and `jackknife` (50 limits).
  Lists follow the order of the bins from the top.
- `sets`: each case has `runs`, a list of positions in the first list, and optionally `outside` (true or false, default false; true means declared outside material), `note` (a comment) and `levels`, which then replaces the global `levels`. `levels.reference` holds A_ref (`primary`) and M_ref (`mixed`), `levels.network` holds A_net and M_net.
  `milestone` is `Entry`, `L1`, `L2`, `L3`, `L4` or null; `transfer` and `transfer_network` (the two conditions of section 7) are given for any n. `expect` has `mean`, `stat`, `seed_sd`, `upper95` for both backgrounds (null if undefined), `transfer`, `transfer_network` and `milestone`.

Infinite values are written as the text `inf`. Exact: `edges`, `cells`, `transfer`, `transfer_network`, `milestone`. All others: tolerance of the introduction.
