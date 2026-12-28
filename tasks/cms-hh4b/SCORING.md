# Scoring definition of `cms-hh4b`

Scoring version 1.3, 2026-12-27. This text defines the verdict, from file bytes to level. Any program that follows it gives the same verdict.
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

`arrays.json` gives the numbers of events, the total W of each sample over **all** its selected events (T₀, T₁, T₂, T₃), the weight of each period (the three joined periods are listed one by one, with the same value) and the SHA-256 of every array (little-endian values, row by row). The arrays are `jets` (binary32) and `njet` (int32) of all three sets, `label` (int8) and `weight` (W, int64) of training and validation, all under `public/`, except the two test arrays, which are under `predict/`; and under `truth/` `label` and `weight` of validation and test, `test_group` (int32) and `test_region` (int8).

**Range of the four-jet mass.** m₄ is the mass of the sum of the four candidate jets, calculated in binary64 from the prepared `jets` with E = √((pT cosh η)² + m²), p = (pT cos φ, pT sin φ, pT sinh η). `test_region` is 0 (**low**) for m₄ < 400 GeV, 1 (**middle**) for 400 ≤ m₄ < 600 and 2 (**high**) for m₄ ≥ 600.

### The shifted simulation

Signal and top events are prepared three more times with changed jets. **Kinds:** 0 `scale` (all jets 4% lower), 1 `resolution` (jet resolution 16% worse), 2 `softjets` (a random half of the jets 4 to 9 that are not selected is removed). They serve only for the test of an unchanged model in section 7. The multijet events are real data and are not changed.

Start from all rows of the top and signal files with `fourTag`, `passHLT` and a finite weight, **also outside `SR`**, with the weight W and the identity h from above. Calculate in binary64.

1. **Jets.** Jets j = 0 to 9 are `CanJet1` to `CanJet4`, `NotCanJet1` to `NotCanJet6`, missing jets as in step 1 above. The own pT, q_j, is the pT before the b-jet correction: take the jet among `Jet1` to `Jet12` (columns `_pt`, `_eta`, `_phi`; pT > 0) with the smallest |Δη| + |Δφ| to jet j, Δφ taken to [−π, π]; if this distance is below 0.01, q_j is its `_pt`, otherwise q_j is the pT of jet j.
   A jet is **selected** if it is present, q_j > 40 and |η_j| < 2.4.
2. **Pairing.** For the three pairings (01)(23), (02)(13), (03)(12) form the two pairs. The leading pair, index l, has the larger or equal pT² (for equal values the pair written first), the other one is s. ΔR_l and ΔR_s are the distances √(Δη² + Δφ²) between the jets of each pair, M_l and M_s the pair masses, m₄ the four-jet mass, all from the jets of step 1 (not turned and not rounded). Count how many of these two conditions hold:
   360/m₄ − 0.5 < ΔR_l < max(1.5, 650/m₄ + 0.5) and 235/m₄ < ΔR_s < max(1.5, 650/m₄ + 0.7).
   The pairing is **inside** if X(91, 91) < 2.6 or X(91, 125) < 1.9 or X(125, 91) < 1.9 or X(125, 125) < 1.9, with X(a, b) = √( ((M_l − 1.02 a)/(0.1 M_l))² + ((M_s − 0.98 b)/(0.1 M_s))² ).
   Candidates are the pairings with the highest count. The pairing of the event is the first candidate whose inside flag equals the column `SR`; if there is none, the first candidate, and the event is **unknown**.
3. **Factors.** f_j = 0.96 for `scale`, 1 for `softjets`. For `resolution`, f_j = 1 + σ_j · c · ρ_j, with c = 0.5878775382679628 (√(1.16² − 1)), ρ_j = √(0.0012 + 0.44/p + 8/p²), p = max(q_j, 15), and σ_j = +1 if the highest bit of mix(h xor 0x5851f42d4c957f2d xor j) is 1, otherwise −1.
   pT and mass of jet j are multiplied by f_j. A jet is now selected if it is present, q_j f_j > 40 and |η_j| < 2.4.
4. **Removal** (`softjets` only; the four candidate jets are never removed). Jets 4 to 9 that are present and not selected are set to missing if the highest bit of mix(h xor 0x14057b7ef767814f xor j) is 1.
5. **Is the event kept?** For `scale` it is dropped if one of the four candidate jets was selected before and is not now. For `resolution` this cut stays as it was, because events that would move up over it are not in the files. The event is in the signal region if its pairing of step 2 is inside with the changed jets (the pairing stays, but which pair leads is decided again); for unknown events and for `softjets` the column `SR` decides. Only events in the signal region are kept.
6. **Numbers.** `njet` is `nSelJets`, plus the selected jets among 4 to 9 after the change, minus those before it. Jets 0 to 3 and jets 4 to 9 are each sorted again by falling pT (equal values keep their order, missing jets last), rounded to binary32, and then treated as in steps 2 to 4 of the inputs, with the same h.

Number all kept events i = 0, 1, 2, … in the order top, signal; then files; then kinds; then rows. Events with f < 750 are numbered as well. **Copies** of unchanged events follow in the same numbering: all validation events in the order of the validation arrays (kind 3), then all test events with label 0 in the order of the test arrays (kind 4). A copy has the prepared `jets` and `njet`, the label, the weight W and the h of its original; the input steps are not applied again. Drop the changed events with f < 750, and sort the rest by mix(h xor mix(i + 1)), then by i.
The arrays are `predict/shift_jets`, `predict/shift_njet` (types as for the other sets) and `truth/shift_label` (int8), `truth/shift_weight` (int64), `truth/shift_kind` (int8), `truth/shift_origin` (int32: for copies the row in the validation or test arrays, otherwise −1).

**Why copies?** Without them this file would hold signal and top only, and a model could act differently when it sees it. Rule 9 of section 3 compares the copies with their originals.

**`predict/` is for the final prediction only.** No training and no choice may use it, and a repeated training does not get it. Test events tell more than they seem to: in the test set, jets that occur more than once mark 96% of the mixed events and practically no others, and comparing the test set with the changed simulation finds all signal and top events.

## 3. Submission and refusals

| Path | Content |
|---|---|
| `manifest.json` | one JSON object, see `example/manifest-template.json` |
| `seed_<k>/val.npy`, `test.npy`, `shift.npy` | scores of run k for all events of `public/val_*`, `predict/test_*` and `predict/shift_*`; k is 1, 2 and 3. All three come from the same model |
| `model/` | `model.py` and all files that it needs |
| `training/` | training code and `log.txt` |

A score file is a NumPy `.npy` file, format version 1.0, type `<f4` (little-endian binary32), one-dimensional, one value per event in the order of section 2. A higher score means more signal-like. Any scale is allowed.

A submission is **refused** if a rule is broken. The checker tests the rules in this order and gives the number of the first broken one.

1. `manifest.json` is missing, is a link, is not valid JSON (NaN, Infinity and repeated keys are not allowed), has other keys than the template (allowed in addition: `equal_runs_explained`, `notes`, and `l3_evidence`, an object with exactly the answers `ablation`, `cost` and `compared_methods`), lacks an answer or still holds a template text (any text with `<`).
   `networks_per_run` and `test_evaluations` must be integers of at least 1, the four `no_...` statements must be `true`, `choices_made_on` must be `validation`, `seeds` must be [1, 2, 3], and `final_runs`, the number of complete runs with the final settings, must be 3.
2. The directory holds a link, a special file, or a file or directory that is not in the table.
3. The `seed` directories are not exactly `seed_1`, `seed_2` and `seed_3`, or `val.npy`, `test.npy`, `shift.npy`, `model/model.py`, `training/log.txt` or the training code is missing.
4. The files on disk are not exactly those of `files` in the manifest, or a SHA-256 differs.
5. A score file has another format, type, shape or length.
6. A score is NaN or infinite.
7. All scores of a file are equal. (−0 equals 0.)
8. Two runs have equal test scores and `equal_runs_explained` is missing.
9. For a run, and separately for the copies of validation events (kind 3) and of test events (kind 4): more than one copy in 1,000 has in `shift.npy` a score that differs from that of its original (`val.npy` or `test.npy`) by more than 0.01 standard deviations of `val.npy` (denominator: number of events; all in binary64).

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

## 5. Limits of one run

### 5.1 Expected events

For each final bin, with sums over the test events in it, and S and Y_j the sums over all test events:

- signal s = (signal W in the bin) · T₂ / (S · 2²⁴);
- background b = Σ_j W_j T_j / (Y_j · 2²⁴), and its variance v = Σ_j V_j T_j² / (Y_j² · 2⁴⁸);
- corrected background **n = b + v/b**. The addition removes the leading bias from the finite background sample, which would otherwise make the limit slightly too low.

A sample with Y_j = 0 gives no background, and with S ≤ 0 all s are 0. This can happen only in small test vectors.

### 5.2 Limit with statistical uncertainties only (side result)

Bins with s ≤ 0 or b ≤ 0 are left out. Λ_stat is the positive solution μ of 2 · Σ [ μ s − n · ln(1 + μ s / n) ] = z², with z = 1.959963984540054. If no bin is left, Λ_stat is infinite. It was the score of version 1.2.

### 5.3 The limit Λ with uncertainties (the ranked one)

**Order of the bins.** Before anything else, the final bins of each background are put in falling order of signal over background **on the test events**: with W_c the signal sum and B = Σ_j W_j T_j / Y_j over the test events in the bin (primary: samples 0 and 1; mixed: 3 and 1), the order is that of W_c/B. Equal ratios keep the order of the scores; bins with B ≤ 0 come last, in the order of the scores. All comparisons are exact.
This order holds for the lists of the report, for 5.3 and 5.4 and in the jackknife. **So it does not matter in which order a score puts groups of events; only the grouping counts.** Without this step the terms for the background shape could be made harmless by a mere reordering of score ranges.
The order does not come from validation events, because a model can memorise these: they are in its training files. With false validation scores it could then choose any order.

Bins with b ≤ 0 are left out; let i = 1 to m count the others in this order; all sums below run over them. Negative s_i are set to 0 in this section. **If m < 2 or Σ s_i = 0, Λ is infinite.** The expected data are n_i. The expected events for signal strength μ are

L_i = μ · 1.24^τ · s_i + n_i · ( 1 + u + a · Σ_k p_ik t_k + √(0.25 v_i)/b_i · w_i ).

| Parameters | Meaning | Penalty |
|---|---|---|
| u | background yield | **none** |
| t_1 to t_5 | background shape | t_k² each |
| w_i, one per bin | size of the background sample | w_i² each |
| τ | signal rate, log-normal: one standard deviation is a factor 1.24 | τ² |

Q(μ) is the minimum over all parameters of 2 · Σ_i [ L_i − n_i − n_i ln(L_i / n_i) ] plus the penalties, over the region where all L_i > 0. **Λ is the μ with Q(μ) = z².** Q never falls with μ and rises where it reaches z², so Λ is unique. If there is none, Λ is infinite. Λ is the median expected 95% CLs upper limit on the signal strength for a background-only experiment, in the asymptotic approximation.

**A way to calculate it.** For a fixed signal r = μ · 1.24^τ let q(r) be the minimum over u, t and w. This is a convex problem with one minimum. At the best τ, τ = −(κ/2) · r q′(r), with κ = ln 1.24 and q′(r) = 2 Σ (1 − n_i/L_i) s_i at the minimum. So find the r with q(r) + ((κ/2) r q′(r))² = z²; the left side rises with r. Then **Λ = r · exp((κ²/2) · r q′(r))**. q′ must be taken at a minimum that has converged in the gradient; a small change of q is not enough. **By definition Λ is infinite if this r is above 10⁶.**

**Shape parameters.** They describe smooth changes of the background as a function of the signal fraction x: the first bin is near x = 1, the last near 0. With S⁺ = Σ s_i, bin i covers the range from h_i = 1 − (s_1 + … + s_{i−1})/S⁺ down to l_i = max(0, 1 − (s_1 + … + s_i)/S⁺); l_m = 0. p_ik is the mean of the Legendre polynomial P_k(2x − 1) over l_i ≤ x ≤ h_i, or its value at x = l_i if h_i ≤ l_i.

**Their common size** a comes from the two background models. For the ranked and for the other multijet model (three-tag and mixed data; for the mixed background the roles are exchanged) let B_i, V_i and B_i°, V_i° be the yield and variance of this multijet sample alone in bin i, in events as in 5.1: W_j T_j/(Y_j · 2²⁴) and V_j T_j²/(Y_j² · 2⁴⁸) (0 if Y_j = 0), and b_i the full background. With q_ik = (2k + 1)(h_i − l_i) p_ik / b_i:

c_k = Σ_i q_ik (B_i° − B_i), w_k = Σ_i q_ik² (V_i° + V_i), C = (1/5) Σ_k (c_k² − w_k), **a = √( 0.011² + 0.19² · max(0, C) )**.

c_k is the k-th Legendre coefficient of the relative difference of the two models, and w_k removes what the finite samples add to its square. If Λ is infinite because m < 2 or Σ s_i = 0, a is reported as 0.011.

**Where the sizes come from**

| Size | Origin |
|---|---|
| signal rate 24% | b-tagging ±20% flat, trigger 5%, luminosity 1.6% (arXiv:2403.20241, section 8, found for ZZ and ZH in the same final state); cross section, top mass and branching fraction: scale +2.1/−4.9%, parton densities 1.5%, α_s 1.7%, top mass +4/−18%, branching fraction 2.5% (arXiv:2604.27044, section 5.5), half the width of each two-sided range, all in quadrature: 12%. Together 24%. Log-normal, as CMS states for normalisations |
| background yield free | as in the CMS fit that arXiv:2604.27044, section 5.5, describes for Run 3 |
| shape 0.011 and 0.19 | **one rule and one choice.** Rule: for the score that CMS ships, the whole size a is that with which this fit gives 5.9 on the published CMS histogram; this is 1.53%. Choice: half of a² comes from the difference of the two models. This assumes that the shipped score behaves like the one of the paper, which is not proven. With none or all of a² from the difference, the limit of our reference changes by about 3% |
| 0.25 | the test events are a quarter of the released sample, and an analysis would use all of it |

Jet energy scale and resolution are not part of the fit: with 2% and 8% they moved the limit of our reference by 0.01.

### 5.4 Changed conditions

For each background and each of the three kinds let Λ_kind be the limit of 5.3 with the changed simulation in place of the signal and top events: s_i′ = (changed signal W in the bin) · T₂ / (S · 2²⁴), and for top the same with T₁ and Y₁, both with the **unchanged** sums S and Y₁ as denominators, so that changes of the yield count. b_i′ is the multijet part of b_i plus the changed top part. s_i′ and b_i′ replace s_i and b_i everywhere (also in n_i = b_i′ + v_i/b_i′, in q_ik, h_i, l_i and a); edges, bins, their order, v_i, B_i, V_i, B_i°, V_i° stay. Bins with b_i′ ≤ 0 are left out. The scores come from the same, unchanged model.

### 5.5 Ranges of the four-jet mass

For each of the three ranges the statistics-only limit is calculated from the test events in the range. The edges and the bins of step 2 of section 4 stay. Step 3 is repeated with the events of the range, but **Y_j and S stay the sums over all test events**, so the yields are those of the full luminosity. Then 5.1 and 5.2 apply, again with these Y_j and S.

## 6. Several runs and uncertainties

Let x_r be Λ (5.3) of run r, for n runs. A submission has n = 3; other n occur only in test vectors. The **score** is the mean A of x_r on the primary background. M is the mean on the mixed background.

- **Statistical error σ.** For each group g from 0 to 49, leave out all test events of the group and compute everything of 5.1 to 5.3 again, also the size a, with the same final bins and the same T; S and Y_j are the sums over the remaining events. The order of the bins stays; h_i, l_i and p_ik are calculated again, and bins with b_i ≤ 0 are left out for this group. Let y_g be the mean of Λ over
  the runs. σ² = (49/50) · Σ_g (y_g − mean of y)².
- **Scatter of runs.** s_r is the standard deviation of x_r with the denominator n − 1.
- **Upper 95% bound.** U = A + √( (1.644854 σ)² + (t s_r)² / n ), with t from this table (n ≥ 10 uses the last value). U does not exist for n = 1.
- **Side results**, each as mean over the runs: Λ_stat with its own error σ (same formula), the three Λ_kind and the three ranges.

| n | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| t | 6.313752 | 2.919986 | 2.353363 | 2.131847 | 2.015048 | 1.943180 | 1.894579 | 1.859548 | 1.833113 |

σ contains the finite test sample, not the finite validation sample. **Infinite limits.** A score that puts nearly everything into one bin has an infinite Λ. Means with an infinite member are infinite. σ is undefined if a y_g is infinite, s_r if A is infinite, U if one of the two is undefined. If A or M is infinite, there is no level; in the conditions of section 7 the gain is then −∞.

## 7. Levels

| Level | Condition |
|---|---|
| Entry | n = 3 and A ≤ 9.2 |
| L1 | Entry, the transfer condition, and A ≤ 7.4 |
| L2 | L1 and A ≤ 6.7 |
| L3 | L2, U ≤ 5.5, and all of: the network condition, the condition for changed conditions, the condition for the mass ranges, `l3_evidence` in the manifest |
| L4 (candidate) | L3 and U ≤ 4.5 |

Entry counts as a level. The milestone is the highest level reached. L4 is written as `L4` in the verdict, but it is always a candidate: it is reached on the open background model and still has to be confirmed on real four-tag data. The constants A_ref = 8.887 and M_ref = 10.143 are the results of the example trees; A_net = 6.418 and M_net = 7.047 are those of our network reference, the means of its runs 1 to 3. All constants are in `levels.json`.

**Transfer condition.** Let g = 1 − A/A_ref and g_m = 1 − M/M_ref be the gains over the example trees on the two backgrounds. The condition holds if g ≤ 0 or **g_m ≥ g/2**. If it does not hold, the result gets no level above Entry,
however low A is. This comparison has no tolerance. The reason: a gain that shows up on only one of two background models is not a gain in recognising the signal.

A result with outside material (`outside_material` other than `none`) gets no level. It is listed separately.

**Network condition** (for L3, L4 and for records). Let h = 1 − A/A_net and h_m = 1 − M/M_net be the gains over our network reference. The condition holds if h ≤ 0 or **h_m ≥ h/2**, again without tolerance. So the part of the gain that goes beyond the reference must also show up on the mixed background.
If only this condition fails, a result can still have L2.

**Changed conditions** (for L3, L4 and records). With h from above and C_kind the mean of Λ_kind on the primary background: the condition holds if h ≤ 0, or if **1 − C_kind/C_kind,net ≥ h/2 for all three kinds**, without tolerance. The reference has 7.33 (`scale`), 6.695 (`resolution`) and 6.67 (`softjets`). So at least half of the gain must survive when the jets change and the model does not.

**Mass ranges** (for L3, L4 and records). The mean limit in each range, on the primary background, is at most **1.05 times** that of the reference: 20.021 (low), 6.104 (middle), 6.925 (high), without tolerance. So a gain at high mass cannot hide a loss at low mass, where most of the information on the self-coupling is.

**Evidence** (for L3 and L4). `l3_evidence` says what each new part of the method contributes (`ablation`), the time for training and prediction (`cost`), and which other methods were tried on validation events (`compared_methods`). The checker only tests that the answers exist; without them the result has L2.

**Record.** A result improves the record R (the mean A of the present holder) if it has a level, meets the transfer condition and the three conditions for L3, and has U < R.

## 8. Report

`check.py` prints for each run the limits and the bins, then the means and errors, the side results and conditions, the data equivalent (section 8 of `task.md`; straight lines between the points of `levels.json` in the logarithms; it has no effect on the level), and last one JSON line with `valid`, `level` (kind of evidence), `verification` (0 self-reported, 1 predictions rerun by the evaluator, 2 training rerun as well), `milestone`, `score` (A, or null if infinite),
`improves_record`, `rule` and `message`. Exit code: 0 scored, 1 refused, 2 no verdict (wrong or incomplete prepared data).

**Warnings** do not change the verdict; the evaluator looks into them. One appears if a bin moved by more than two places when the bins were sorted (5.3). Another one appears if, for label 0, 1 or 2, the scores of validation and test events have different distributions: D · √(n m / (n + m)) > 2.5, with D the largest difference of the two cumulative distributions (without weights) and n and m the two numbers of events. For our references it is at most 1.01. A larger value means that validation events were used in the fit or are treated in another way than test events. **The absence of a warning proves nothing**: score files made with the test labels can reach L3 without one.

**Preview.** A milestone at `verification` 0 or 1 does not count; `message` then says `PREVIEW ONLY`. It counts at stage 2 only, after the repeated training and the reading of the code (section 7 of `task.md`).

**Repeated training.** The evaluator draws three random seeds from 4 to 2³¹ − 1 after the submission is complete, and records them with the SHA-256 of `manifest.json` before the first training. All shipped weights and derived data files are deleted. **The training gets only `train_*` and `val_*` of `public/`, never `predict/`.**

- **One run.** With `--repeat DIR` the program also scores one new run, made with the first seed. Rules 5, 6 and 9 of section 3 and the warnings hold for it as well; if it breaks one of the rules there is no verdict. Let A be the mean of the submitted runs on the primary background, Λ′ the new limit and G the limit of the milestone (Entry, L1 or L2). The repetition is accepted if **Λ′ ≤ 1.05 A and Λ′ ≤ G**, the second with the tolerance of the introduction. The milestone and the score of the JSON line do not depend on `--repeat`.
- **Three runs.** Otherwise, and always for L3, L4 and for records, the evaluator trains with the other two seeds as well. All three runs count. They are stored as `seed_1` to `seed_3` in a new submission directory, with `seeds` [1, 2, 3] as before and the true seeds in `notes`, and the result of that directory decides. `--submitted A` prints the difference from the submitted runs, with a warning if the new mean is more than 5% higher.

## 9. Conformance vectors

`conformance/vectors.json` holds `levels`, with keys `entry`, `L1`, `L2`, `L3`, `L4`, `reference` and `network` (as in `levels.json`), and two lists. These are test values for the constants of section 7, not the real ones.

- `runs`: each case has `totals` [T₀, T₁, T₂, T₃], `val`, `test` and `shift`. `val` has `score`, `label`, `weight`; `test` has these, `group` and `region`; `shift` has `score`, `label`, `weight` and `kind` (0 to 2; copies do not occur). Scores are binary32 values as C-style hexadecimal text (`float.hex` of Python), weights are integers. `expect` has `edges` (all edges after step 2: the m different values T_k and the cuts,
  falling, hexadecimal; zero may have either sign), and for `primary` and `mixed`: `cells` (for each final bin, the list of its cell numbers after step 2), `limit` (Λ), `limit_stat`, `shape_size` (a), `changed` (`scale`, `resolution`, `softjets`), `regions` (`low`, `middle`, `high`), `signal` (s as in 5.1, may be negative), `background` (b, without correction), `variance`, `jackknife` (50 values of Λ) and `jackknife_stat` (50 values of Λ_stat).
  Lists follow the order of the bins from 5.3.
- `sets`: each case has `runs`, a list of positions in the first list, and optionally `outside` (true or false, default false; true means declared outside material), `note` (a comment) and `levels`, which then replaces the global `levels`. `levels.reference` holds A_ref (`primary`) and M_ref (`mixed`), `levels.network` holds A_net, M_net, `changed` and `regions`.
  `milestone` is `Entry`, `L1`, `L2`, `L3`, `L4` or null; `transfer`, `transfer_network`, `frozen` (changed conditions) and `all_regions` (the conditions of section 7) are given for any n. `l3_evidence` counts as given. `expect` has for both backgrounds `mean`, `stat`, `seed_sd`, `upper95`, `stat_only`, `stat_only_error` (null if undefined), `changed` and `regions` (means), and the conditions and `milestone`.

Infinite values are written as the text `inf`. Exact: `edges`, `cells`, all conditions, `milestone`. All others: tolerance of the introduction.
