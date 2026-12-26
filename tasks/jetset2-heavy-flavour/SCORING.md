# Scoring definition of `jetset2-heavy-flavour`

Scoring version 1.2, 2026-12-25; the rules are the same as in version 1.1. This text defines the verdict, from file bytes to level. Any program in any language that follows
it gives the same verdict. `check.py` is one such program; if it differs from this text, the text decides and the program is
corrected. `conformance/vectors.json` holds test values (section 12).

Results are of three kinds:

- **exact**: integers and yes/no decisions. Two correct programs agree on every one. Every level is of this kind.
- **reported**: binary64 numbers for the reader. Tolerance: |a − b| ≤ 1e-10 · max(1, |b|). No decision uses them, except as section 9 says.
- **fitted**: the constants and the NLL of section 7. Tolerance: |a − b| ≤ 1e-9 · max(1, |b|) for the NLL; for the constants 1e-9 · max(1, |b|) in the test vectors.
- **ECE** (section 7) has no guaranteed tolerance: a probability that lies on the edge of a bin up to rounding may be counted on either side. It is only reported. In the test
  vectors no probability is that close to an edge, and the tolerance 1e-9 holds there.

## 1. Arithmetic

- binary64 is IEEE 754 double precision, rounding to nearest, ties to even; no extended precision and no reordering ("fast math").
- Stored binary32 values are converted to binary64 before anything else. This is exact.
- Counts need 64-bit signed integers. On the released data 100 times a weighted count also fits (below 2.4 · 10¹⁸). The numerator of section 4 and the sums over runs in section 9 can need more: use wider integers there.
- ⌊x⌋ is the largest integer not above x. "//" is integer division, rounding down.

## 2. Input data and refusals

**Truth.** The 111 test files of `files.json` (CERN Open Data record atlas-160006), all rows. The number of rows of each file must match
`files.json`. Fields of `jets`: `pt_btagJes` and `absEta_btagJes` (binary32; MeV and 1), `eventNumber` (int64), `flavour_label` and `DSID` (int32). Every
`eventNumber` must end in the digit 9; otherwise the reference computation stops.

**Released scores** of the three public taggers, binary32, in the order b, c, light, tau:

| Tagger | Fields |
|---|---|
| TN25 | datasets `TN25-86M_pb`, `TN25-86M_pc`, `TN25-86M_pu`, `TN25-86M_ptau` |
| GN3 | in `jets`: `GN3EPCLV01_pb`, `GN3EPCLV01_pc`, `GN3EPCLV01_pu`, `GN3EPCLV01_ptau` |
| GN2 | in `jets`: `GN2v01_pb`, `GN2v01_pc`, `GN2v01_pu`, `GN2v01_ptau` |

They are used as stored, without normalisation.

**Submission directory.** It holds exactly this, and nothing else:

| Path | Content | Needed |
|---|---|---|
| `manifest.json` | one JSON object (section 11) | yes |
| `seed_<k>/<name of a test file>` | predictions of one full training; k is a positive integer without leading zeros | at least one `seed` directory, each with all 111 files |
| `small_<k>/<name of a test file>` | predictions of one small training (section 8) | optional; each needs the 46 `ttbar` files and may hold others. The others are checked for format, but not scored |
| `model/...` | the inference package, with any files and directories | optional for a check of predictions |

- The name of a test file is the last part of its path in `files.json`, for example `pp_output_test_ttbar_0.h5`. Names are compared exactly, with upper and lower case.
- **Hidden files** (names that begin with a dot, such as `.DS_Store`) are files like any other: refused outside `model/`, and listed in the manifest inside it.
- Empty directories are allowed inside `model/`, and `model/` itself may be empty. An empty `seed_<k>` or `small_<k>` lacks its files and breaks rule 3; any other empty directory breaks rule 2.
- **Links are not followed.** A symbolic link anywhere in the submission is refused, and so is anything that is neither a regular file nor a directory.

**Prediction file.** An HDF5 file whose root group has exactly four members, the one-dimensional little-endian binary32 datasets `p_b`, `p_c`, `p_light` and
`p_tau`, with one value per row, in the row order of the test file. They are probabilities, not logarithms. Attributes are ignored. A dataset may be stored compact, contiguous or in chunks, and
may use the filters gzip (deflate), shuffle and Fletcher-32, which every HDF5 library has. Files must be readable by HDF5 1.10. Other filters, soft and external links, virtual datasets and external storage are refused.

A submission is **refused** if any of these rules is broken. A program then prints the reason with the rule number ("2.7" is rule 7 of this section, "11.4" is rule 4 of section 11) and ends with a non-zero
exit code; it gives no level and no score. If several rules are broken, the number is that of **the first one in this order: 2.1, then 11.1 to 11.11, then 2.2 to 2.10.** Each rule is tested on the whole submission before the
next one. If a file breaks rule 2.6, rules 2.7 to 2.9 are not needed for it.

1. `manifest.json` is missing, or is a link or not a regular file.
2. The directory holds a file, a directory, a link or a special file that is not in the table. This includes a wrongly named run directory, an extra file in a run directory, a file in place of a directory and a directory in place of a file.
3. There is no `seed` directory, or a needed prediction file is missing.
4. The paths of all files except `manifest.json`, relative to the submission directory and with `/`, are not exactly the keys of `files` in the manifest.
5. The SHA-256 of a file differs from the one in the manifest, or the file cannot be read.
6. A prediction file cannot be read completely as HDF5 (for example because it is damaged or cut), or its members, their type, length or storage are not as described above.
7. A value is NaN or infinite, or is below 0 (−0 is allowed and equals 0).
8. For a jet, ((p_b + p_c) + p_light) + p_tau, in binary64 and in this order, differs from 1 by more than 0.01 (binary64 value nearest to 0.01).
9. In one `seed` or `small` directory, the score S_b of section 3 has the same value for every row of all its files. Rows that section 3 ignores count here too.
10. Two run directories (`seed` or `small`) hold a file with the same name whose four datasets are equal in every bit, and the manifest has no `equal_runs_explained`. One such file is enough. With this explanation the submission
    is accepted, and the report names the equal runs and gives the explanation.

After these checks no NaN can appear in the scoring.

## 3. Quantities of a jet

**Scores.** In binary64, each operation rounded once:

    S_b = p_b / ((2·p_c + p_tau) + 7·p_light)        S_c = p_c / ((30·p_b + p_tau) + 69·p_light)

- The products are exact for binary32 inputs, so a fused multiply-add gives the same result.
- x/0 is +infinity for x > 0. 0/0 is defined as 0.
- S_b and S_c order the jets exactly as D_b = ln(10·S_b) and D_c = ln(100·S_c) of `task.md`. **No logarithm is taken**, because logarithm functions
  differ between libraries in the last digit.
- Scores are compared as binary64 numbers; +infinity equals +infinity. There is no tolerance and no interpolation anywhere.

**Classes.** `flavour_label` 0 is b, 1 is c, 2, 3 and 4 are light (s, u/d, gluon), 5 is tau. Jets with any other label, or with `absEta_btagJes` not in [0, 2.5), are ignored
everywhere. (A NaN in `absEta_btagJes` or `pt_btagJes` fails every comparison, so such a jet is ignored too.)

**Bins.** The process is the directory of the file (`test/<process>/`). All intervals include the lower and exclude the upper edge. Edges in MeV:

| Code | Process | Edges |
|---|---|---|
| 0, 1, 2, 3 | `ttbar` | 20000, 50000, 100000, 150000, 250000 |
| 4 to 8 | `Zprime` with `DSID` 800030 | 250000, 400000, 600000, 1000000, 1500000, 2500000 |
| 9 to 13 | `qcd` | the same six edges |
| 14, 15 | `VHbb` | 20000, 250000, no upper edge |
| 16, 17 | `VHcc` | the same |
| 18, 19 | `VHtautau` | the same |
| 20, 21 | `Gammatautau` | the same |
| 22 / 23 | `Zprime` with `DSID` 800030 / `qcd` | from 2500000, no upper edge; reported only |
| 24, 25 | `Zprime` with `DSID` 426345 | 20000, 250000, no upper edge; reported only |

A jet outside all bins has code 255 in the vectors.

**Regions for E.** M = bins 0 to 3. Z1 = bins 4 to 6 (250000 to 1000000). Z2 = bins 7 and 8 (1000000 to 2500000).

**Spectrum bin.** For a region with lower edge a and upper edge b, k is the largest integer from 0 to 22 with 23·(pt − a) ≥ k·(b − a), and
e = ⌊2·absEta⌋ from 0 to 4. The spectrum bin is 5·k + e, from 0 to 114; 255 outside the regions. In M the pT bins are 10000 MeV wide. With binary32 inputs,
23·(pt − a) is exact in binary64.

**Event group and half.** group = (eventNumber // 10) mod 100, from 0 to 99. half = group mod 2.

**Run.** `DSID` 410470 and 410471: 1 (Run 2). 601229, 601230 and 601237: 2 (Run 3). All others: 0. Sample 601589 mixes both runs, and the files do not say which.

## 4. Integer weights of the common spectrum

For each region, let n[f][k] be the number of test jets with label f in spectrum bin k. L[k] = n[2][k] + n[3][k] + n[4][k], L = Σ L[k], N[f] = Σ_k n[f][k]. The weight
of a jet is an integer, in units of 1/1048576 (= 2⁻²⁰):

- light jets: 1048576
- f = 0, 1 or 5: w[f][k] = min(20971520, (1048576 · L[k] · N[f]) // (L · n[f][k])), and 0 if n[f][k] = 0 or L = 0

The numerator needs more than 64 bits. The weights are computed once from all test jets and are the same for every tagger and for every row of section 5.
Rounding down changes a weight by less than 10⁻⁶.

**Natural spectrum:** every jet has weight 1. **Common spectrum:** the weights above.

## 5. Counting

For a set of jets, T_j(t) is the sum of the weights of the jets of class j with score ≥ t, and W_j is the sum over all jets of class j. Both are integers. All jets
with the same score are on the same side of a cut.

**Rows.** Every count is made 101 times: row 0 uses all jets, row g + 1 leaves out the jets of group g. Targets and cuts are made again for each row, from the jets
of that row. The weights stay fixed.

**Cut at efficiency q%** for a signal class s: the largest score t with 100·T_s(t) ≥ q·W_s. (It is always the score of a signal jet.) If W_s = 0 in any row that is used,
the metrics that use this cut are null. (The metrics for run codes 1 and 2 use row 0 only.)

**Tagged background.** K = T_j(t) at that cut. The rejection is W_j / K, and it is infinite (null in the reports) if K = 0.

## 6. The ranked quantity E

For a region and a spectrum, in each row:

1. **Targets.** Take TN25 at its cut at 77% for b-jets with score S_b. K_c* and K_light* are its tagged c- and light-jets.
2. For the submission, with S_b, and for j = c and light: u_j is the largest score of a jet of class j with T_j(u_j) > K_j*. **A_j is the weight of the b-jets
   with S_b strictly above u_j.** If no such score exists, because T_j never exceeds K_j*, then A_j = W_b.
3. **E = min(A_c, A_light) / W_b.**

This equals the published definition: the lowest observed score that keeps both rejections at or above those of TN25. Because the same jets are counted for both
taggers, "rejection at least R*" is the integer condition T_j ≤ K_j*. Both conditions hold at the higher of the two cuts. Nothing is interpolated.

E of TN25 itself can be slightly above 77%, because b-jets between its 77% cut and the next lower background jet also count.

If W_b = 0 in any row, the targets and E are null for that region and spectrum. For region M this cannot happen with the full data; a program stops with an error. In Z1 or Z2 it
makes L4 fail.

## 7. Calibration

Region M, natural spectrum. Classes: b, c, light, tau. For a jet, q_k = max(p_k, 2⁻¹²⁶), x_b = ln q_b − ln q_light, x_c = ln q_c − ln q_light, x_tau = ln q_tau − ln q_light. With four constants
β, a_b, a_c, a_tau:

    z_b = β·x_b + a_b    z_c = β·x_c + a_c    z_light = 0    z_tau = β·x_tau + a_tau
    P_k = exp(z_k) / Σ exp(z)

1. For each half h, the constants of h minimise, **in the region 0.01 ≤ β ≤ 100**,

       F = Σ over the four classes y of ¼ of the mean of −ln P_y over the jets of class y in half h  +  (κ/2) · [(β − 1)² + a_b² + a_c² + a_tau²],    κ = 10⁻⁶

   The offsets are free. The second term is a weak pull towards "no recalibration". It is used only to find the constants and is not part of the NLL below.
2. Jets of half 0 are evaluated with the constants of half 1, and the reverse.
3. **NLL** = ¼ Σ_y (mean of −ln P_y over all jets of class y). For row g + 1 leave out group g from these means; the constants stay as they are.

**What a program must return: the minimum of F, by any method.** The first term is linear in the constants inside a log-sum-exp, so it is convex. With the second term F is strictly convex, with a curvature of at least κ in every direction. So
**there is exactly one minimum, for all input**, also when a tagger gives only the values 0 and 1, when a half is separated perfectly, or when all jets look the same. Without the second term the minimum is not unique in such cases, and the NLL of the
other half would depend on the program. For the three public taggers on the sample the second term changes the NLL by less than 1e-7, far below the limit of the guard.

With the gradient g = (∂F/∂β, ∂F/∂a_b, ∂F/∂a_c, ∂F/∂a_tau), the minimum is described by:

- 0.01 < β < 100: all four components are 0;
- β = 0.01: the three offset components are 0 and ∂F/∂β ≥ 0. F would fall only outside the region;
- β = 100: the three offset components are 0 and ∂F/∂β ≤ 0.

**How to know that it is reached.** Take the Newton step at the constants found: d = −H⁻¹g with the matrix H of second derivatives of F; if β is at a bound and the step would leave the region, keep β and solve for the three offsets only. Near the minimum d is the
remaining distance. All components must be at most 1e-10 in absolute value; go on to about 1e-12 if rounding allows it. A small gradient or a small change of F is not enough: with saturated probabilities both can be tiny far from the minimum.
**A program that does not reach 1e-10 must stop with an error and give no verdict.** For extreme inputs a binary64 program may not reach it. This is a limit of the program and not a refusal of the submission: the minimum exists, and a program with more digits or
more passes finds it.

**Method of `scoring.py`** (for information): Newton's method with a trust region, from β = 1 and offsets 0, refined first on a few blocks of jets. A term damp · diag(m, 1, 1, 1) is added to H, with m the mean square of x. It grows by a factor 4 (from at least 1e-4) if F falls by less than a quarter of the
gain predicted by the quadratic model, and shrinks by 8 if F falls by more than three quarters of it. A step that raises F is not taken. If the step takes β out of the region, β is set to the bound and the offsets are solved again. A plain Newton step fails for saturated probabilities, because F is then nearly piecewise linear and H says
almost nothing about the length of the step. In the gradient, 1 − P of the true class is computed as the sum of the other three probabilities, which keeps the digits when P is close to 1. For a smooth convex function the trust region converges from any start, if the number of passes is not limited; `scoring.py` stops after 300 steps. On 1,500 artificial, mostly extreme inputs it took 5 to 109 passes over the data, half of them at most 19, and one input was not solved within the limit.
`conformance/oracle.py` finds the same minimum in another way, with 40 digits, and gives the expected values of the vectors.

The NLL "before" uses β = 1 and a = 0. If a class is missing in one half, the calibration is null and its guard does not exist. Otherwise every class is present in both halves, that is in at least two groups, so no class can vanish when one group is left out. **ECE** (reported): each jet has
weight 1/(4 N_y). For each class k, put the jets in 20 bins, min(⌊20·P_k⌋, 19). ECE = ¼ Σ_k Σ_bins |Σ weight·P_k − Σ weight·[y = k]|.

## 8. Means, errors, bounds and guards

**Jackknife.** For a quantity x with rows x_0 … x_100: σ_stat² = (99/100) Σ_{g=1..100} (x_g − x̄)², where x̄ is the mean of x_1 … x_100.

**Spread.** s² = Σ (v_i − v̄)² / (r − 1) for r values v_i, taken in row 0. If all v_i are equal, s is exactly 0, whatever the rounding of the mean. "s = 0" below means this and nothing else.

**Mode.** Let n be the number of `seed` directories and r the number of `small` directories.

| Mode | When | Seed term | Quantile in the lower bound |
|---|---|---|---|
| seeds | n ≥ 3; small runs are ignored | s²/n, s over the n runs | t₀.₉₅(ν), ν = σ⁴ (n − 1) / (s²/n)²; the normal quantile if s = 0 |
| single training | n ≤ 2 and r ≥ 3 | s², s over the r small runs | t₀.₉₅(r − 1), also if s = 0 |
| too few runs | otherwise | – | there is no lower bound, and L3 and L4 fail |

**Lower bound of E.** x_g is the mean of E over the n `seed` runs in row g. σ² = σ_stat² + seed term. Bound = x_0 − quantile · σ. It is computed for each region and spectrum. For small
runs, s is **always** the spread of their E in region M, with the same spectrum, also for Z1 and Z2. Small runs are used for nothing else.

**Quantiles.** t₀.₉₅(ν) is the 95% point of Student's t distribution with real ν ≥ 1, and 1.6448536269514722 for the normal distribution.

**Guards on rejections.** The guard list follows from TN25 and GN3 alone and is part of the published reference file.

**Published reference values.** For the full test set the values of `reference/reference.json` count (SHA-256 `b77ff7b64f4ab55a86e0e8c44e1a4dc76150207d636bf6da8d8b108d462f33a4`): histograms, weights, targets,
the counts of TN25, GN3 and GN2, the calibration of TN25 and the list of 70 guards, so m = 71. The integers follow from this text and the public files, so another program must find the same ones. The fitted calibration may differ within the tolerance given
at the start. The key `version` in the file names the version of the program that wrote it, 1.1. `codes_sha256` is the SHA-256 of the per-jet codes `bin`, `spec`, `flav`, `group` and `flags` (half + 2 · run code) of `reference.py`, as uint8. The processes come in the order `ttbar`, `Zprime`, `qcd`, `VHbb`,
`VHcc`, `VHtautau`, `Gammatautau`; within a process, the rows come in the order of `files.json`, in blocks of 2,000,000 rows that start again with each file. In each block the five arrays follow one another.

- In region M, natural spectrum, 20 candidates: S_b at 70, 77, 85 and 90% against c and light; S_b at 70, 77 and 85% against tau; S_c at 20, 30 and 50% (signal c) against b, light and tau.
- For each of the seven processes, for q = 70 and 77 and for the background classes c and light, one candidate for each pT bin (codes 0 to 21), with S_b and the cut set
  inside the bin. The four chains (q, class) are merged separately.
- A set of bins is **good** if, in row 0, it holds at least 100,000 signal jets, and TN25 and GN3 both have K ≥ 10,000, each at its own cut.
- **Merging.** Start with the highest bin and an empty set. Add the bin to the set. If the set is good, close it and start a new one with the next lower bin; if not, add the next lower bin. If the
  lowest bin has been added and the last set is not good, join it with the closed set just above it and test again; repeat. If no closed set is left, the process has no guard for this (q, class).
- A region-M candidate that is not good is not a guard.

m = number of guards on rejections + 1 (calibration). If the calibration of TN25 is null, m does not change.

**Ratio.** For a guard on a rejection, in each row g,

    r_g = n · K_ref / Σ_runs max(K, 1)          (sum over the n seed runs)

This is the rejection at the mean mis-tag rate of the runs, divided by the rejection of the reference. The mean is taken over K, not over 1/K, so a run with a lucky low K cannot outweigh the others. The reference is TN25 for L2.
For L3 it is the tagger, TN25 or GN3, with the smaller K in row 0 (TN25 if equal), and that tagger is used in all rows.

**Calibration guard.** r_g = (mean over the runs of NLL) / (NLL of TN25), after recalibration. The reference is TN25 for both levels.

**Error.** σ of a guard is σ_stat of r, from the jackknife, **and nothing else**, for every guard, level and mode. The scatter of the runs does not enter: it would make a guard easier to pass for a training that varies more.
It is reported for each guard, as the spread of K_ref / max(K, 1) over the runs (of NLL / NLL of TN25 for the calibration) in row 0.

**Decision.** With z = the normal quantile of 1 − 0.05/m, a guard on a rejection passes if **both** r_0 + z·σ ≥ limit **and** r_0 ≥ limit − 0.05. The calibration guard passes if **both** r_0 − z·σ ≤ 1.02 **and** r_0 ≤ 1.04.

## 9. Levels

| Level | Metric | Side | Mean or bound | Limit |
|---|---|---|---|---|
| L1 | E, region M, natural | ≥ | mean over the runs | E of GN2, region M, natural (row 0) |
| L2 | E, region M, natural **and** common | ≥ | mean over the runs, each | 0.765 |
| L2 | every rejection guard, against TN25 | ≥ | r_0 + z·σ | 0.90 |
| L2 | the same | ≥ | r_0 | 0.85 |
| L2 | calibration guard | ≤ | r_0 − z·σ | 1.02 |
| L2 | the same | ≤ | r_0 | 1.04 |
| L3 | E, region M, natural **and** common | ≥ | lower bound, each | 0.77 · 1.10^(1/4) = 0.78856754… |
| L3 | every rejection guard, against the better of TN25 and GN3 | ≥ | r_0 + z·σ | 0.95 |
| L3 | the same | ≥ | r_0 | 0.90 |
| L3 | calibration guard | ≤ | r_0 − z·σ and r_0, as for L2 | 1.02 and 1.04 |
| L3 | `networks` in the manifest | = | – | 1 |
| L4 | E, region M, natural **and** common | ≥ | lower bound, each | 0.77 · 1.30^(1/4) = 0.82219828… |
| L4 | E in Z1 and in Z2, natural **and** common (four conditions) | ≥ | lower bound, each | 1.30^(1/4) · max(E of TN25, E of GN3) in the same region and spectrum, row 0 |

Binary64 values, rounded to nearest from the real numbers: 0.77 · 1.10^(1/4) = 0.7885675405950228 (`0x1.93bf1feb15e6ap-1`); 0.77 · 1.30^(1/4) = 0.8221982787267794 (`0x1.a4f72c3beb036p-1`); 1.30^(1/4) = 1.0677899723724409 (`0x1.115aaf02561cdp+0`).

From the published values: the limit of L1 is 104577479/162189057 = 0.6447875… The limits of L4 at high pT are

| Region | Natural | Common |
|---|---|---|
| Z1 | 0.8221986474867817 | 0.8221983618401947 |
| Z2 | 0.8376182387503232 | 0.8372802708051482 |

- **A level needs all lower levels.** The numerical level is the highest level reached in the order L1, L2, L3, L4.
- L4 is a candidate until the two non-numerical conditions of `task.md` are met.
- If `outside_material` in the manifest is not empty, `milestone` is null.
- **score** = the smaller of the two means of E in region M (natural, common). The lower bound of the entry is the smaller of the two bounds, or null in the mode "too few runs". The score and the lower bound are also given when
  `milestone` is null. The report also gives the score exactly, as `score_exact`: the text `a/b` with integers a and b > 0 in lowest terms, for example `4/5`.
- **Record.** `improves_record` is true if the milestone is L3 or L4 and either there is no record, or the lower bound of the entry is greater than the score of the current record. The record is the exact fraction
  `score_exact` of its report, and the comparison is exact, as below; equal is not greater.

**Exact decisions.** All conditions are meant for real numbers. L1 and L2 on E are integer comparisons:

    L1:  Σ_runs min(A_c, A_light)  ≥  n · min(A_c, A_light) of GN2          (W_b is the same)
    L2:  200 · Σ_runs min(A_c, A_light)  ≥  153 · n · W_b

For bounds and rejection guards, x_0, σ² and ν are rational numbers that follow from the integer counts; only the square root, the quantile and the limit are irrational. Binary64
gives both sides to better than 1e-11. So a program may decide in binary64 if the two sides differ by 1e-10 or more. If they are closer, it must repeat the comparison with at
least 50 digits; a difference below 1e-45 counts as equal. Equal passes a level or a guard, and does not beat a record. (Guard ratios such as exactly 0.95 do occur.) The condition r_0 ≥ 0.85 or 0.90 is a comparison of rational numbers
and is decided exactly: n · K_ref / Σ_runs max(K, 1) ≥ 17/20 or 9/10. For the calibration guard, which is fitted, a miss of at most 1e-10 passes, in both conditions (r_0 − z·σ ≤ 1.02 + 1e-10 and r_0 ≤ 1.04 + 1e-10).

## 10. Reported metrics

- Errors of E and of rejections: the jackknife of section 8. Rejections of the common spectrum are W_j / K with weighted counts.
- M5: the cuts at 70 and 77% of region M (natural, row 0), used in each bin of section 3. Fraction of b-jets not tagged and of c-, light- and tau-jets tagged; null for an empty class.
- M9: rejections of c and light at 77% for run codes 1 and 2, with the cut set in each; and for the stress tests, K without perturbation divided by K with it, on the jets of one `ttbar` file.
- Equivalent luminosity gain: (E/0.77)⁴ − 1.
- M10 and M11 are copied from the manifest.

**Agreement of two runs of the same seed** (preview, shuffled rows, other batch size), row 0: 1000·|ΔA| ≤ W_b for A = min(A_c, A_light), for both spectra; 100·|K₁ − K₂| ≤ min(K₁, K₂) for every
rejection guard; |NLL₁ − NLL₂| ≤ 0.01·min(NLL₁, NLL₂). A failure is reported and does not refuse the submission; the evaluator's run counts.

**Warnings.** They never change a verdict. The checker warns, among other things,

- if rows or columns seem to be in the wrong order. For the first and the last 100,000 rows of each file, and for each class k with at least 100 jets of class k and 100 others there, take the area under the ROC curve (AUC) of p_k for class k
  against the rest. The warning is given if it is below 0.6, or more than 0.2 below that of the same probability of GN2;
- if an entry of `training_files` has a name (last part of the path) that is not in the `train` list of `files.json`;
- if residue 8 was used for training, or `cost` or `training` is missing in the manifest.

## 11. Manifest

`manifest.json` is one JSON object (RFC 8259) in UTF-8 without a byte-order mark. `NaN` and `Infinity` are not JSON. If a key occurs twice, the last value counts. Keys that are not listed here are ignored, but their values must be valid JSON.
Escapes such as `\ud800` that stand alone (lone surrogates) are accepted as characters. A program may refuse, with rule 11.1, values nested more than 100 levels deep and numbers of more than 1,000 characters; nothing shorter may be refused.

| Key | Type | Content |
|---|---|---|
| `files` | object | path of every other file of the submission → SHA-256, 64 lower-case hexadecimal digits. `make_manifest.py` writes it |
| `training_files` | list of text | files used for training |
| `training_residues` | list of integers | last digits of `eventNumber` used for training |
| `input_fields` | object | dataset name → list of the input fields used |
| `test_evaluations` | integer | number of evaluations on the test set |
| `outside_material` | list of text | outside data, scores or weights used; empty for none |
| `networks` | integer | number of networks whose outputs are combined |
| `statement` | object | `tried`, `outside_material`, `artefact_checks`, `signed_by`, `date`: text; `no_forbidden_shortcut`: `true` |
| `equal_runs_explained` | text, optional | why two runs hold the same predictions |
| `validation_files`, `rescaling_constants`, `training`, `cost` | any, optional | copied to the report or read by people; a missing `training` or `cost` gives a warning |

**Blank and template text.** *White space* is space, tab, line feed, carriage return, vertical tab and form feed. *Lower case* changes the letters A to Z only; all other characters stay. A text is *blank* if it is empty or holds only white space. A text is *template text* if, without white space at both ends and in lower case, it

- is one of `todo`, `tbd`, `tba`, `fixme`, `xxx`, `?`, `-`, `--`, `...`, `n/a`, `na`, `placeholder`, `text`, `name`, `date`, `your name`, `yyyy-mm-dd`; or
- begins with `todo` or `fill in`; or
- contains `<`, then a letter from a to z, then any characters except `<` and `>`, then `>`.

The manifest is **refused** if:

1. it is not valid JSON or not an object, or one of the keys from `files` to `statement` in the table is missing or is not an object, a list or an integer, as the table says. (Only the outer type belongs to this rule; wrong entries belong to the rules below);
2. `files` is empty, or a value is not 64 digits from `0123456789abcdef`;
3. `training_files` is empty, or an entry is not text, blank or template text;
4. an entry of `training_files`, in lower case and with every `\` replaced by `/`,
   - names a test file: it contains `output_test`; or it contains `test/` at the start or after a `/`; or its last part, without `.h5` or `.hdf5` at the end, is `ttbar`, `zprime`, `qcd`, `vhbb`, `vhcc`, `vhtautau` or
     `gammatautau`, then `_` and one or more digits, with or without `test_` in front; or
   - names the older JetSet data: it contains `mc-flavtag` or `qg8w.to8p`, or `jetset`, then at most one of space, `_` and `-`, then at most one `v`, then `1` not followed by a digit, a letter from a to z or `_`;
5. `training_residues` is empty, holds anything but integers from 0 to 9, or holds 9. (8 gives a warning.)
6. `input_fields` names a dataset that is not in the list of allowed fields below, or a field that is not there under that dataset, or gives something other than a list for a dataset, or names no field at all;
7. `test_evaluations` is below 0, or `networks` is below 1;
8. an entry of `outside_material` is not text, blank or template text;
9. in `statement`, one of `tried`, `outside_material`, `artefact_checks`, `signed_by`, `date` is missing, not text, blank or template text; `date` is not exactly four digits, `-`, two digits, `-`, two digits (0 to 9), or is not a day of the Gregorian calendar in the years 0001 to 9999 (2026-02-30, 1900-02-29 and 0000-01-01 are refused); or `no_forbidden_shortcut` is not `true`;
10. `signed_by` is `package example` (without white space at both ends, in lower case), except when the reference values come from the sample;
11. `equal_runs_explained` is present and is blank, template text or not text.

JSON `true` and `false` are not integers, and `1.0` is not one either.

**Allowed input fields.** The same list is in `whitelist.json` (SHA-256 `e7612837e76ec76fb330d4af278fcfd663e8064ec651d970f97582f1710339fc`).

| Dataset | Fields |
|---|---|
| `jets` | `pt_btagJes`, `eta_btagJes`, `absEta_btagJes` |
| `tracks` | `valid`, `pt`, `deta`, `dphi`, `ptfrac`, `qOverP`, `theta`, `qOverPUncertainty`, `thetaUncertainty`, `phiUncertainty`, `d0`, `d0Uncertainty`, `z0SinTheta`, `z0SinThetaUncertainty`, `d0RelativeToBeamspot`, `d0RelativeToBeamspotUncertainty`, `z0RelativeToBeamspot`, `z0RelativeToBeamspotUncertainty`, `lifetimeSignedD0`, `lifetimeSignedD0Significance`, `lifetimeSignedZ0SinTheta`, `lifetimeSignedZ0SinThetaSignificance`, `numberOfInnermostPixelLayerHits`, `numberOfNextToInnermostPixelLayerHits`, `numberOfInnermostPixelLayerSharedHits`, `numberOfInnermostPixelLayerSplitHits`, `numberOfPixelHits`, `numberOfPixelSharedHits`, `numberOfPixelSplitHits`, `numberOfSCTHits`, `numberOfSCTSharedHits`, `leptonID`, `muon_quality`, `muon_qOverPratio`, `muon_momentumBalanceSignificance`, `muon_scatteringNeighbourSignificance` |
| `electrons` | `pt`, `eta`, `phi`, `ftag_et`, `ftag_ptVarCone30OverPt`, `ftag_deltaPOverP`, `deltaEta1`, `deltaPhiRescaled2`, `ftag_energyOverP`, `Rhad`, `Rhad1`, `Eratio`, `weta2`, `Rphi`, `Reta`, `wtots1`, `f1`, `f3`, `ptfrac`, `ptrel`, `dr`, `deta`, `dphi`, `numberOfPixelHits`, `qOverP`, `eProbabilityHT`, `abs_eta`, `d0RelativeToBeamspot`, `d0RelativeToBeamspotSignificance`, `numberOfSCTHitsInclDead`, `valid` |
| `flows` | `pt`, `energy`, `deta`, `dphi`, `isCharged`, `valid` |

## 12. Conformance vectors

`conformance/vectors.json` is an object with `task`, `version` and `cases`. Each case has `kind`, `name`, `input` and `expected`. Floating-point numbers are text in C hexadecimal
form (`0x1.8p+0`), or `inf`, `nan`; those given for binary32 fields are exact binary32 values. Everything else is a JSON integer, text, boolean or null. In `expected`, `rule` is the number of the first broken rule (section 2) as text, for example `"2.10"`, or null if accepted. It must agree too. "Four rows" means rows 0, 1, 40 and 100 of section 5.

| `kind` | `input` | `expected` |
|---|---|---|
| `scores` | `p`: list of [b, c, light, tau] | `S_b`, `S_c` (exact) |
| `probabilities` | `p`: one jet | `accepted`, `rule`: rules 7 and 8 of section 2 |
| `codes` | `process`; `jets`: [pt, absEta, DSID, eventNumber, flavour_label] | `bin`, `spectrum`, `group`, `half`, `run`, one per jet. For ignored jets, `bin` and `spectrum` are 255 |
| `weights` | `counts`: [f, k, n], other n are 0 | `weights`: [f, k, w] for the same f, k |
| `counting` | `jets`: [score, flavour_label, group, integer weight]; `targets`: K_c* and K_light* for `nat` (weight 1) and `com`, the same in all rows; `percents` | for `nat` and `com`: `A` = [A_c, A_light] and `W` = W_b in four rows; `cuts`: cut at each percentage for b, natural, row 0 (exact) |
| `quantiles` | `nu`, `m` | `t95`; `z` = normal quantile of 1 − 0.05/m |
| `bounds` | `mean` = x_0; `values`: run values for s; `leave_out`: x_1 … x_100; `n`. n = 1 means single training with `values` as the small runs | `sigma_stat`, `s`, `sigma`, `nu` (`inf` if s = 0), `lower_bound` |
| `calibration` | `jets`: [[p_b, p_c, p_light, p_tau], flavour_label, group], all in region M. If the input has `ece`: false, the answer has no `ece_before` and `ece_after`, because a probability lies on the edge of a bin | `result`: null, or `constants`: [β, a_b, a_c, a_tau] of half 0 and of half 1; `nll_before`, `nll_after` in four rows; `ece_before`, `ece_after` |
| `merging` | `signal`: signal jets per bin, from low to high; `tagged`: K per bin for TN25 and for GN3. In this kind only, counts of a set are the sums over its bins. Or `bins`: number of bins, and `good_sets`: the complete list of good sets, by position | `groups`: sets of bin positions, from low to high |
| `verdict` | see below | `milestone`, `mode`, `score`, `lower_bound`, `improves_record`, `m`; `guards`: [id, level, passed]; `conditions`: [level, passed] in the order given below |
| `manifest` | `manifest`: the parsed JSON value, whatever its type (a text here is a JSON text, not the content of a file); `sample`: do the reference values come from the sample | `accepted`, `rule`: rules of section 11 |
| `submission` | see below | `accepted`, `rule`: all rules of sections 2 and 11, for full data; `equal_runs`: are there equal runs (null if refused) |
| `dataset` | `jets`: for each process, [pt, absEta, DSID, eventNumber, flavour_label, [p of TN25, p of candidate]] | see below |

**`verdict` input.** `reference` holds TN25, GN3 and GN2; `seeds` and `small` are lists of runs; `networks`; `outside` (is `outside_material` non-empty); `record` (null, or a binary64 number, taken as the exact fraction that it stands for); `guards`. A tagger or run is `E` → region → `nat` or `com` →
`A`, `W`; `K` → guard id → tagged background; `nll` (after recalibration). Each value is a list of three: row 0, rows 1, 3, 5, … 99, and rows 2, 4, … 100. In `A`, A_c = A_light = the number given. Small runs matter only through `E` in region M. A guard has `id` and `better` (the reference for L3); other keys can be ignored.
Conditions: L1; L2 on E; L2 guards; L3 on E; L3 guards; L3 `networks`; L4 on E; L4 in Z1; L4 in Z2. "Guards" includes the calibration. The expected `guards` follow the order of the input, each guard first with L2 and then with L3; the last two entries are `calibration` with L2 and with L3
(none if the calibration is null).

**`submission` input.** `test_files`: [name, process, rows], in place of the 111 files. `tree`: path → content. The content is the text `directory`; or `link:` and a path of the tree (a symbolic link to it; `files` lists it like a file, but rule 2 comes before rule 4); or any other text (a text file, UTF-8); or, for an HDF5 file, an object from dataset name to
[type, values] or [type, values, storage], with types `<f4`, `>f4` and `<f8`, and storage `gzip` (gzip, shuffle and Fletcher-32), `lzf`, or `badsum` (one chunk with Fletcher-32 only, in which
one bit of the last stored byte, a part of the checksum, is changed). `halve`: files of which only the first half of the bytes is kept, rounded down. `manifest`: the manifest without `files`; or null (no manifest is written); or a text that is written as it is, in UTF-8 (`\ufeff` at its start gives a byte-order mark). The program builds the
directory, computes the SHA-256 of every file after halving, and puts them into `files`. Then it applies `change_files`: path → another value, or null to remove the entry.

**`dataset` expected.** An object with six keys. ⟨tagger⟩ is `TN25` or `candidate`; ⟨region:spectrum⟩ is `M`, `Z1` or `Z2`, `:`, `nat` or `com`, for the regions whose process is in the input.

| Key | Value |
|---|---|
| `weight_sum` | region (all three) → sum of its 6 × 115 weights; the light entries are 1048576 in every bin |
| `targets` | ⟨region:spectrum⟩ → four rows of [K_c*, K_light*], or null |
| `E` | ⟨tagger⟩ → ⟨region:spectrum⟩ → `A`: four rows of [A_c, A_light], and `W`: W_b in four rows; or null |
| `K` | ⟨tagger⟩ → ⟨metric⟩ → [K, W_j] in row 0, or null |
| `fixed` | ⟨tagger⟩ → ⟨bin⟩ → `b`, `c`, `light`, `tau` → [tagged at the 70% cut, tagged at the 77% cut, all] (M5) |
| `calibration` | ⟨tagger⟩ → `nll_before`, `nll_after` in four rows, `ece_before`, `ece_after` |

⟨bin⟩ is the process, `:`, the edges in GeV with `-` between them, for example `ttbar:20-50`; `inf` means no upper edge, and `Zprime-426345` stands for that sample. All bins of section 3 that belong to the processes of the input are listed, also empty ones. ⟨metric⟩ is one of:

| Metric | Meaning |
|---|---|
| `M:b<q>:<j>`, q = 65, 70, 77, 85, 90, j = `c`, `light`, `tau`; for q = 70, 77 also j = `s`, `ud`, `g` | S_b at q% in region M, natural spectrum; `s`, `ud`, `g` are labels 2, 3, 4 |
| `Mcom:b<q>:<j>`, same q, j = `c`, `light`, `tau` | the same with the common spectrum, weighted counts |
| `M:c<q>:<j>`, q = 10, 20, 30, 40, 50, j = `b`, `light`, `tau` | S_c at q% for signal c |
| `run2:b77:<j>`, `run3:b77:<j>`, j = `c`, `light` | run codes 1 and 2, cut set in each |
| `<bin>:b<q>:<j>`, q = 70, 77, j = `c`, `light` | cut set inside the bin |

`conformance/run.py` compares the reference implementation with the vectors. `conformance/mutate.py` changes one rule at a time and confirms that the vectors notice.

## 13. How sensitive E is to the last digit

Measured on the first 1,500,000 rows of `ttbar_0` (1,444,329 jets in region M) and 500,000 rows of `Zprime_5`, for all three public taggers. The released TN25-86M scores are rounded to 16 bits
(`bfloat16`); 5% of the values of S_b occur more than once.

| Change of the four probabilities | Largest change of E |
|---|---|
| last bit of binary32, up or down at random | none |
| GN3 and GN2 scores rounded to `bfloat16` | 0.03 percentage points |
| random relative noise of up to ±1/256 (half a `bfloat16` step) | 0.04 percentage points |

So the binary32 output format is precise enough, and rounding the **output** to 16 bits stays inside the agreement limit of 0.1 points (section 10). This says nothing about 16-bit arithmetic **inside** a network.
For TN25-86M such arithmetic changes D_b more than rounding of the output does. Its effect on E was measured for this model only, on 1,000,000 jets of `ttbar_0`: E changes by 0.04 points between the released scores and a rerun in `float32` (`task.md`, section 10).
The statistical error of E is 0.2 to 1 points on the samples of this section; on the full test set it is 0.01 to 0.04 points in region M for GN3 and GN2.
