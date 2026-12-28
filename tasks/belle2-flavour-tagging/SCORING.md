# Scoring definition

This text is normative: it defines every step from the files to the verdict. `check.py` is one implementation. Any language or hardware
may be used; an implementation conforms if it reproduces `conformance/` within the tolerances of section 9. If `check.py` and this
text disagree, this text holds and the program is wrong.

## 0. Arithmetic

- *Binary64* is the IEEE 754 double format, round to nearest, ties to even. Every input is widened exactly to binary64 before any
  arithmetic or comparison. No arithmetic in lower precision, and no compiler option that reorders or fuses operations.
- A decimal constant means the binary64 value it rounds to. The value is given in hexadecimal where it matters.
- Counts are exact integers. Nothing is rounded for display before it is compared.
- "Sum" means a result within the tolerances of section 9 of the exact sum of the binary64 terms. Correctly rounded summation (as in
  Python's `math.fsum`) or compensated summation satisfies this; plain left-to-right summation of 10⁶ terms is not guaranteed to.
- log is the natural logarithm. For the real sums Aᵢ, sgn⁺(A) = +1 if A ≥ −10⁻⁹, else −1 (a decisive number, section 9). For
  integers sgn⁺(x) = +1 if x ≥ 0, else −1.
- `null` marks an undefined value. No NaN or infinity ever appears in a result.
- There is no randomness anywhere.

## 1. Test events

The test file has N rows, numbered 0 to N − 1 in file order (row groups in order). The columns used here are float64 in the
official file and the label is int32; float32 values are accepted and widened exactly. For each row:

- **y** = `qrCombined`, 0 or 1. Any other value is an error of the truth file. t = 2y − 1.
- **content**: 0 (lepton-like) if any of the 20 values `electronID`, `muonID` of tracks 1–10 is > 0.9; otherwise 1 (kaon-like) if any of
  the 10 values `kaonID` is > 0.9; otherwise 2 (other). The column of variable V and track k is
  `getVariableByRank(pi+:tflat, p, V, k)`. 0.9 is 0x1.ccccccccccccdp-1. The comparison is strict, and false for NaN.
- **tracks**: let v be `getVariableByRank(pi+:tflat, p, countInList(pi+:tflat)/6, 1)` and k the integer nearest to 6v. If |6v − k| ≥ 10⁻³ the
  truth file is in error, also if v is NaN or infinite. (A float32 v = k/6 gives |6v − k| < 10⁻⁵ for k ≤ 100.) The class is 0 if k ≤ 3, 1 if 4 ≤ k ≤ 6, 2 if k ≥ 7.

**The official test file** is recognised by its content: N = 1,000,000, and the SHA-256 of the 3N bytes y₀ content₀ tracks₀ y₁ content₁ tracks₁ …
(one byte each) equals

`469d028368301ecf4bed1cd7010cd4114a89ab734d8349df4eeec16dc4169af0`.

It has 499,206 rows with y = 1; content classes 492,460 / 235,438 / 272,102; track classes 249,193 / 557,949 / 192,858. With any other file
all quantities are computed in the same way, but the verdict line gives no score and no level.

**All N rows are scored**; no event is left out, and N ≥ 2 (with one event, refusal 8 always applies).

## 2. Submission folder

| File | Content |
|---|---|
| `predictions_seed<k>.parquet` | submission (S), one file per seed |
| `reference_seed<k>.parquet` | matched reference (R) |
| `single_seed<k>_net<m>.parquet` | the single networks of the matched reference (U): network m of reference seed k. If the reference has K > 1 networks per seed, exactly K files for every reference seed (section 8, single networks) |
| `manifest.json` | section 3 |
| `statement.txt` | the signed statement, below |

k and m are written with the digits 0–9. Within a group, files are taken in the order of their numbers (k, then m). The standard reference (T) is a folder with at
least 3 `predictions_seed<k>.parquet`, published by the evaluator.

A prediction file has exactly two columns, in any order: `row` (int64) and `qr` (float64). float32 columns are refused; a model that
works in float32 widens its output first. The rows may be in any order.

**Blanks** are the characters with the Unicode property White_Space (U+0009 to U+000D, U+0020, U+0085, U+00A0, U+1680, U+2000 to U+200A, U+2028, U+2029, U+202F, U+205F, U+3000),
here and in section 3. A blank text has no other character.

**Statement.** Lines end at LF, CR or CR LF and at no other character; blanks at both ends of a line are ignored. It must have, for each of the digits 1, 2, 3, 4, a line that starts with this digit and a full stop, followed on
the same line by a non-blank text (the four answers of task.md), and a line that starts with `Signed:` followed by a name. There may be
several `Signed:` lines: at least one must have a name, and lines without a name do not count. Every name given must be allowed, also if another one is: it may not contain `<` or `>`, or be
`Your Name` or `Name` in any capitalisation.

**Refusals.** The submission is refused, without a score, in each of these cases:

1. `manifest.json` or `statement.txt` is missing, is not UTF-8 (a UTF-8 byte order mark is allowed), or is not as described here and in section 3;
2. the folder itself contains a file or folder whose name ends in `.parquet` (in any capitalisation) and is not of the three forms above, or is a folder and not a file; or two files
   of a group have the same numbers, such as `seed1` and `seed01`. Other files are ignored, and subfolders are not searched;
3. there are fewer than 3 submission files;
4. `sha256` in the manifest does not list exactly the prediction files of the folder (S, R and U), or a hash differs;
5. a prediction file is unreadable or has other columns, other types or a null;
6. a `row` is outside 0 … N − 1, repeated or missing;
7. a `qr` is NaN or infinite, or |qr| > 1;
8. all `qr` of a file are equal;
9. a submission file and a matched-reference file have the same `qr` in every row;
10. two files of the same group (S or R) have the same `qr` in every row, and `equal_runs_explained` in the manifest is not a text with a non-blank character. If it is, the pairs are
    named in the output. Equal U files are not refused; see section 8.

Equality in 8 to 10 is that of numbers: −0.0 equals 0.0. If several apply, any one of them may be named.

Refusals 3 and 7 to 10 also apply to the event cases of section 10. The standard reference must meet 2, 3 and 5 to 8; if it does not, this is an error of the evaluator and there is no verdict. Its files may be equal to
each other and to submission or reference files.

**Warnings** point to likely mistakes. They are printed and do not change the verdict. For each file of S and R:

| Code | Condition |
|---|---|
| `eps_low` | ε < 0.001 |
| `auc_below_half` | U₂ < N₁N₀ |
| `no_negative_qr` | no qr < 0 |
| `two_values` | at most two different values of qr |
| `seed_far` | the group has at least 3 files, and ε differs from the mean ε of the other files of the group by more than 0.05 times the absolute value of that mean |

## 3. Manifest

A JSON object. It is refused if a key is repeated in any object of it, or if it contains `NaN`, `Infinity` or `-Infinity`, which are not JSON.

| Key | Value | Effect |
|---|---|---|
| `fit_files` | non-empty list; every entry must be `TFlaT_training_samples.parquet` | refused otherwise |
| `choose_files` | list, may be empty; every entry must be `TFlaT_validation_samples.parquet` | refused otherwise |
| `outside_information` | list of non-blank texts, `[]` if none was used. An entry `none`, `no`, `n/a` or `nothing` (any capitalisation, blanks at both ends ignored) is not allowed. Other texts, such as `none.` with a full stop, count as declared information | refused otherwise; if not empty, no level |
| `recipe_only` | true if the result is a recipe improvement (task.md section 9); false if absent | refused if neither true nor false; if true, no level above L2 |
| `sha256` | object: file name → SHA-256 of the file in lower-case hexadecimal, for every prediction file | refused otherwise |
| `equal_runs_explained` | text, needed only if two files of a group are equal | section 2, refusal 10 |
| `submission`, `reference` | objects with `networks_per_seed` and `training_events_per_seed` (task.md section 9) | budget rule, section 8. If one of them is missing or is not an object, its numbers are missing; this is not a refusal |
| `test_evaluations`, `eps_without_id_columns`, `cost` | declared values | printed, or `MISSING`; no effect |

`check.py <folder> --write-hashes` fills in `sha256`.

## 4. Quantities of one prediction file

Let A be a set of events: all N events, or one of the six strata (content = 0, 1, 2; tracks = 0, 1, 2). N_A is its size.

**Bins.** r = |qr|. An event with qr = 0 (also −0.0) is untagged. Any other event is in bin i (1 … 7), where i − 1 is the number of edges e
with r ≥ e:

| Edge | 0.1 | 0.25 | 0.45 | 0.6 | 0.725 | 0.875 |
|---|---|---|---|---|---|---|
| binary64 | 0x1.999999999999ap-4 | 0x1.0p-2 | 0x1.ccccccccccccdp-2 | 0x1.3333333333333p-1 | 0x1.7333333333333p-1 | 0x1.cp-1 |

q = 1 if qr > 0, else 0. For a tagged event s = +1 if q = y, else −1; for an untagged event s = 0.

**Integers.** nᵢ = number of events of A in bin i; Sᵢ = Σ s over them; n_tag = Σ nᵢ; count[i][q][y] = number of all events in bin i with that q
and y, where i = 8 holds the untagged events with q = 0; N₁, N₀ = number of all events with y = 1, 0.

**ε** = Σᵢ Sᵢ·|Sᵢ| / (nᵢ·N_A), over bins with nᵢ > 0. This is Σ fᵢDᵢ|Dᵢ| with fᵢ = nᵢ/N_A, Dᵢ = Sᵢ/nᵢ. `null` if N_A = 0.

**C** = Σᵢ |Aᵢ| / n_tag with Aᵢ = Σ (r − s) over the events of A in bin i. `null` if n_tag = 0.

**loss** = (1/N) Σ −log((1 + t·q′)/2), where q′ = qr limited to [−0.9999998, 0.9999998], 0.9999998 = 0x1.fffff94a03595p-1.
This is the log loss with p = (1 + qr)/2 limited to [10⁻⁷, 1 − 10⁻⁷].

**AUC** = U₂/(2N₁N₀), where the integer U₂ = Σ over events with y = 1 of (2·number of y = 0 events with smaller qr + number with equal qr).
Equality and order are those of binary64 numbers, with −0.0 = 0.0. `null` if N₁ or N₀ is 0.

**Per bin** (all events), with n₁ᵢ, n₀ᵢ = events in bin i with y = 1, 0; k₁ᵢ = count[i][0][1]; k₀ᵢ = count[i][1][0]:

- wᵢ(B⁰) = k₁ᵢ/n₁ᵢ, wᵢ(B̄⁰) = k₀ᵢ/n₀ᵢ, Δwᵢ = wᵢ(B⁰) − wᵢ(B̄⁰); `null` if a denominator is 0
- εᵢ(B⁰) = n₁ᵢ/N₁, εᵢ(B̄⁰) = n₀ᵢ/N₀, μᵢ = (n₁ᵢN₀ − n₀ᵢN₁)/(n₁ᵢN₀ + n₀ᵢN₁); `null` if the denominator is 0
- calibᵢ = |Aᵢ|/nᵢ, also separately for the events with q = 1 and q = 0

**Calibration line.** x = log(1 + q′) − log(1 − q′). (a, b) maximises Σ [y·z − log(1 + eᶻ)], z = a + b·x, over all events. It is the exact maximum, not
the output of a given number of iterations, so any method may be used. Newton's method from (0, 0), with a step halved while the sum decreases, until a step is below
10⁻¹¹·(1 + |a| + |b|), reaches it.
Let max₀, min₀, max₁, min₁ be the largest and smallest q′ for y = 0 and 1. The line is `null` exactly if a class is empty, or max₀ ≤ min₁, or
max₁ ≤ min₀; in these cases no unique finite maximum exists. Errors: square roots of the diagonal of the inverse of
Σ p̂(1 − p̂)·[1, x; x, x²] at the maximum, p̂ = 1/(1 + e⁻ᶻ).

**`eps_public`**, the public calculation, uses open bins: with edges 0, 0.1, 0.25, 0.45, 0.6, 0.725, 0.875, 1, an event is in bin i if lower < r < upper.
The assigned flavour is 2·⌈qr⌉ − 1 and an event is wrong if this differs from t. With nᵢ events and wᵢ the wrong fraction,
`eps_public` = Σ (nᵢ/N)(1 − 2wᵢ)², with error √Σ [4(nᵢ/N)(1 − 2wᵢ)]²·wᵢ(1 − wᵢ)/nᵢ. `null` if any nᵢ = 0.

## 5. Reported errors of one file

- *Binomial*, for a ratio x = k/n: √(x(1 − x)/n). Used for fractions, wrong-tag fractions and efficiencies. The error of Dᵢ is twice that of wᵢ,
  the error of Δwᵢ is the root of the sum of the two squares.
- *Influence*, for ε, C, loss, AUC, |μᵢ| and calibᵢ: √(Σ z²)/N, with z from section 6.

## 6. Influence values

For a quantity X of one file, z is a number for each of the N events with mean zero: the change of X, times N, when that event gets slightly
more weight. For a quantity of a stratum A, z = 0 for events outside A.

| X | z for an event |
|---|---|
| ε of A | (N/N_A)·(ψ − ε); ψ = Dᵢ\|Dᵢ\| + 2\|Dᵢ\|(s − Dᵢ) in bin i, ψ = 0 if untagged |
| C of A | (N/n_tag)·(sgn⁺(Aᵢ)·(r − s) − C) if tagged, 0 if untagged |
| loss | ℓ − loss, ℓ = the event's term −log((1 + t·q′)/2) |
| AUC | y = 1: (N/N₁)(h − AUC), h = (2·number of y = 0 with smaller qr + number with equal qr)/(2N₀); y = 0: (N/N₀)(h − AUC), h = (2·number of y = 1 with larger qr + number with equal qr)/(2N₁) |
| \|Δwᵢ\| | in bin i, y = 1: σN([s = −1] − wᵢ(B⁰))/n₁ᵢ; in bin i, y = 0: −σN([s = −1] − wᵢ(B̄⁰))/n₀ᵢ; else 0. σ = sgn⁺(k₁ᵢn₀ᵢ − k₀ᵢn₁ᵢ) |
| \|μᵢ\| | with a = n₁ᵢ/N₁, b = n₀ᵢ/N₀, σ = sgn⁺(n₁ᵢN₀ − n₀ᵢN₁), κ = 2N/(a + b)²: y = 1: σκ·b([in bin i] − a)/N₁; y = 0: −σκ·a([in bin i] − b)/N₀ |
| calibᵢ | in bin i: (N/nᵢ)(sgn⁺(Aᵢ)(r − s) − calibᵢ); else 0. For one tag sign: the same, with the sums over the events of bin i with that q |

[condition] is 1 if true and 0 if false.

## 7. Comparison of two groups of files

P and Q are groups of n_P and n_Q ≥ 2 files, X a quantity, g ≥ −1 a number. X_a is the value and z_a the influence of file a.

- d(g) = mean_P X − (1 + g)·mean_Q X
- z = mean_P z_a − (1 + g)·mean_Q z_a for each event; σ_stat² = Σ z²/N²
- v_P = [Σ over pairs a < b of (X_a − X_b)²]/(n_P(n_P − 1))/n_P, the sample variance over seeds divided by n_P. Same for v_Q
- σ² = σ_stat² + v_P + (1 + g)²v_Q
- den = v_P²/(n_P − 1) + ((1 + g)²v_Q)²/(n_Q − 1)
- ν = 10⁶ if den = 0, else ν = min(σ⁴/den, 10⁶). So a den that is zero only up to rounding gives the same ν. t is the 0.95 quantile of Student's t distribution with real ν degrees of
  freedom: the solution of F_ν(t) = 0.95. `conformance/t_quantile.csv` has values

If X is `null` for any file of P or Q, the comparison is undefined.

**σ is conservative.** Training noise differs from event to event, so it appears both in σ_stat and in the scatter between seeds, and is counted twice. If the seeds are independent and
this noise dominates, σ is about 1.4 times the true spread of d; it is larger still if S and R share noise, for example the same starting weights. Consequences:

- *L3 and L4*: the test is stricter than its nominal 95%. A method whose true gain is exactly at the threshold passes in about 1% of cases, not 5%, when σ is 1.4 times too large. More seeds help.
- *`refcheck`*: this test passes when a difference is not significant, so a larger σ makes it more lenient. Section 8 limits this: whatever the scatter, a mean more
  than 3% below the standard reference fails (1% for the single networks of a reference with several networks per seed).
- *L2* does not use σ. It compares the mean with a fixed threshold; d, σ, t and the bounds d ± tσ are reported for information.

## 8. Verdict

All limits are in this table, in the table of L2 limits and in the table of conditions. mean_G ε is the mean over the files of group G.

| Test | P | Q | g | Passed if all hold |
|---|---|---|---|---|
| L1 | S | – | – | mean_S ε − 0.33 ≥ −0.000000001 |
| L2 | S | T | – | mean_S ε − 0.97·mean_T ε ≥ −0.000000001, with the unrounded mean_T ε. The L2 limits below must hold too |
| `refcheck`, one network per seed | R | T | 0 | d + tσ ≥ −0.000000001, and d + 0.03·mean_T ε ≥ −0.000000001 |
| `refcheck`, several networks per seed | U | T | 0 | d + tσ ≥ −0.000000001, and d + 0.01·mean_T ε ≥ −0.000000001 |
| L3 | S | R | 0.10 | d − tσ ≥ −0.000000001, and mean_R ε > 0.000000001 |
| L4 candidate | S | R | 0.30 | d − tσ ≥ −0.000000001, and mean_R ε > 0.000000001 |

X = ε in all. The limit is 1% for several networks because there are more files of single networks (K for each reference seed), so that their mean is known better. Each level is tested by itself: no level needs the test of a lower one.

**Score**: mean ε over the submission files.

**When a test is made.** L1: always. L2 and its limits: if a standard reference is given. L3, L4 and the conditions: if there are at least 3 R files, also if a level is excluded for another reason. `refcheck`: if there are at
least 3 R files, a standard reference is given, K = `networks_per_seed` of the reference is a positive integer, and, if K > 1, the single networks are complete, their average is the reference and they are different enough. If K = 1, the R files are the single networks and U files play no role.

**Single networks**, for K > 1. They are the networks whose average is the reference file of the same seed. They are *complete* if

- for every seed number k that has a file `reference_seed<k>.parquet` there are exactly K files `single_seed<k>_net<m>.parquet`, with any K different numbers m;
- there is no `single` file for another seed number;
- no two of them, of the same or of different seeds, have the same `qr` in every row, whatever `equal_runs_explained` says.

*Their average is the reference* if δₖ ≤ 10⁻⁶ for every reference seed k. Here δₖ is the largest value over all N events of |r − (u₁ + … + u_K)/K|, where r is the `qr` of the event in `reference_seed<k>.parquet` and u₁ … u_K are its `qr` in
the K single files of that seed. Events are matched by `row`, not by their place in the file. δₖ is an exact number of the binary64 values in the files and a decisive number (section 9). It is the average of
qr, which is the same as averaging the probabilities p, since qr = 2p − 1. The limit leaves room for files that were computed, averaged or rounded in 32 bits, but not in 16 bits.

*They are different enough* if ρ_min − 0.5·ρ_T ≥ −10⁻⁹. This is tested if they are complete and a standard reference is given. For two files a and b, ρ(a, b) = √[(1/N) Σ (qr_a − qr_b)²], the sum over all N events, tagged or not, with equal weight, matched by `row`.

- ρ_T is the mean of ρ over all n_T(n_T − 1)/2 pairs of files of T. T has at least 3 files (section 2), each of one network, so there are always at least 3 pairs.
- ρ_min is the smallest ρ over all pairs of U files, of the same and of different reference seeds.

If K = 1 this is not tested. The rule makes it harder to submit copies of one network as K networks. It cannot exclude it (task.md section 12).

**L2 limits.** They keep a file with a good ε but, for example, a wrong calibration from counting as a match. They are wide, and they use mean values only: no σ and no t. m is mean_T X, and the change is
mean_S X − m if a larger X is worse, m − mean_S X if a smaller X is worse. A limit holds if change − limit ≤ 10⁻⁹.

| X | Worse | Limit |
|---|---|---|
| loss | larger | 0.03·m |
| AUC | smaller | 0.01 |
| C | larger | 0.03 |
| \|Δwᵢ\|, \|μᵢ\|, i = 1 … 7 | larger | 0.1, only if bin i counts (below) and is not nearly emptied by a strong submission (below) |
| ε of each of the six strata | smaller | 0.1·\|m\| |

If X is `null` for a file of S or T: for |Δwᵢ| and |μᵢ| of a bin that is tested the limit fails; for any other X it is skipped and reported as `null`.

**No level above L2** is given in any of these cases:

1. fewer than 3 matched-reference files;
2. budget: the four numbers `networks_per_seed` and `training_events_per_seed` of `submission` and `reference` are not all positive JSON integers (written without fraction or exponent; `1.0`, `1.5`, `true`, `"1"` and a
   missing number do not count); or the two `networks_per_seed` differ; or `training_events_per_seed` is smaller for the reference than for the submission. This excludes levels; it is not a refusal;
3. `recipe_only` is true;
4. K > 1 and the single networks are not complete, or their average is not the reference (both also if no standard reference is given), or they are not different enough. The output names the seed that lacks files or has too many, the seed and δₖ, or the two files with the smallest ρ. This is not a refusal;
5. a standard reference is given, and `refcheck` was not made or failed;
6. a condition fails, against R or, if a standard reference is given, against T.

**The published standard reference.** If the truth file is the official one (section 1), a level above L1 needs the published standard reference: the prediction files of the folder given with `--standard` must be exactly three, and the set of their SHA-256 must be the one below.
Otherwise, also if no standard is given, no level above L1 is given: `milestone` is `"L1"` if L1 is passed and `null` if not. All other entries are computed as usual, and the message names the reason. With any other truth file every standard is accepted, but there is no verdict (last output line below).

- `dc44aa1456015ca431c37f59d198525cfd0a3c91cab911048049b5a375555ee4`
- `b82faf70d2e83036efe8292d451641e2f1284e6353b9f62abf5fadf7a656b2a9`
- `2eae90054076f8773af4a58f84061a8f63f85ff5e70b9125d0992fb64d6b5637`

**Conditions** for L3 and L4, P = S, g = 0. Every condition is tested against Q = R, and if a standard reference is given also against Q = T. The two tests are separate: each has its own d, σ and t, and m is the mean of X over the files of Q, so the
tolerances and hard limits against T are formed from the values of T and not from those of R. For several networks per seed S is compared with the single-network files of T as they are. "Change" is d if a larger X is worse, −d if a smaller X is worse.

| X | Worse | Tolerance | Hard limit |
|---|---|---|---|
| loss | larger | 0 | 0.01·m |
| AUC | smaller | 0.001 | 0.002 |
| C | larger | max(0, 0.01 − m) | max(0.01, 2·(0.01 − m)) |
| \|Δwᵢ\|, \|μᵢ\|, i = 1 … 7 | larger | 0.01 | 0.02 if bin i counts (below); otherwise none |
| ε of each of the six strata | smaller | 0.01·\|m\| | 0.02·\|m\| |

**Bins that count.** A bin i *counts* if 100·nᵢ ≥ N in every file of T, or, if no standard reference is given, in every file of R. It is the same for the tests against R and against T. The files of S never matter for this, and the files of R only without a standard reference.

**Bins that a strong submission nearly empties.** If 100·nᵢ < N in every file of S, and min_S ε − 0.8 ≥ −10⁻⁹ with min_S ε the smallest ε of the files of S, then |Δwᵢ| and |μᵢ| of this bin are **not tested**, against R and against T, whether they are defined or not and whether the bin counts or not.
They are reported as `null`, without d, σ and t, and do not make a level fail. This goes before all rules below.

A condition fails if

- change − tolerance > 10⁻⁹ **and** change − t·σ > 10⁻⁹, or
- it has a hard limit and change − hard limit > 10⁻⁹.

Otherwise it passes. If the comparison is undefined:

- X is |Δwᵢ| or |μᵢ| and bin i counts: the condition **fails**, whether the `null` is in a file of S or of Q. Otherwise a submitter could avoid a condition by emptying a bin in one file.
- In all other cases the condition is skipped and reported as `null`; it does not make a level fail.

**`milestone`**: the highest level passed among L1, L2 (its test and all its limits) and, unless excluded above, L3 and L4 candidate; not above L1 without the published standard reference; `null` if none, or if
`outside_information` is not empty. A level computed from submitted files is a **claim**; task.md section 12 says how it becomes a verified result. Its value is one of the texts `"L1"`, `"L2"`, `"L3"`, `"L4 candidate"`, or `null`. There is no record comparison in this task version.

**Reported only**: G = mean_S ε/mean_R ε − 1; and `G.lower`, found by bisection between −1 and G on d(g) − t(g)σ(g) ≥ 0 until the interval is shorter than 10⁻¹³ (either end may be reported). Both are `null` if
mean_R ε ≤ 10⁻⁹; `G.lower` is also `null` if g = −1 does not pass. The levels are decided by the tests above and not by `G.lower`.

**Last output line**: one JSON object with the keys `valid`, `level`, `verification`, `milestone`, `score`, `improves_record`, `message`.
`level` is `null`, `verification` is 0 when only the predictions were checked, and `improves_record` is always false, because the program has no record
list. For a refused submission `valid` is false, `milestone` and `score` are `null`, and `message` starts with `refused`. In the undecided case of section 9 `valid` is true, `milestone` and `score` are `null`, and `message`
starts with `undecided`. If the truth file is not the official one, `valid` is true,
`milestone` and `score` are `null`, and `message` starts with `pipeline test, no score`. The program ends with exit code 0 (accepted), 3 (refused), 4 (undecided) or, only with a rerun folder, 5 (the rerun does not agree, section 11); other codes mean that it did not run properly.

## 9. Tolerances

**For comparing two reports.** These tolerances are not good enough for decisions; see below.

| Output | Tolerance |
|---|---|
| all integers, `null`s, passes, `milestone` | exact |
| values, d, `floor`, `threshold`, `margin`, L2 limits, δₖ, ρ_min, 0.5·ρ_T, `m`, tolerances and hard limits of conditions, G | 10⁻¹¹ absolute |
| errors, σ, t | 10⁻⁹ relative or 10⁻¹² absolute, whichever is larger |
| a, b and their errors | 10⁻⁸ absolute or relative, whichever is larger |
| `G.lower` | 10⁻⁹ absolute |

Why these can be met: ε, AUC, wᵢ, μᵢ are ratios of exact integers below 2⁵³ and need a few operations, so their error is about 10⁻¹⁵. Each term of
the loss is below 16.2 and has a relative error of a few 10⁻¹⁶, except near p = 1, where the absolute error is about 10⁻¹⁶; with compensated summation the
mean is good to 10⁻¹⁴. C is a sum of numbers below 2 with the same property. σ is a root of a sum of squares, all of one sign, so even plain summation of
10⁶ terms gives a relative error below 10⁻¹⁰. The Newton step limit bounds a and b.

**For decisions.** The decisive numbers are, where the test is made:

- mean_S ε − 0.33, compared with −10⁻⁹ (L1);
- mean_S ε − 0.97·mean_T ε, compared with −10⁻⁹ (L2);
- d + tσ and d + 0.03·mean_T ε (0.01 with several networks per seed), compared with −10⁻⁹ (`refcheck`);
- change − limit, compared with 10⁻⁹ (each L2 limit that is tested);
- d − tσ compared with −10⁻⁹, and mean_R ε compared with 10⁻⁹ (L3, L4);
- δₖ, compared with 10⁻⁶ (each reference seed, if there are at least 3 R files, K > 1 and the single networks are complete);
- ρ_min − 0.5·ρ_T, compared with −10⁻⁹ (if there are at least 3 R files, K > 1, the single networks are complete and a standard reference is given);
- change − tolerance, change − t·σ and, if there is one, change − hard limit, compared with 10⁻⁹ (each condition, against R and against T);
- with a rerun folder, for each file, the three differences of section 11, compared with −10⁻⁹;
- min_S ε − 0.8, compared with −10⁻⁹ (if a bin has 100·nᵢ < N in every file of S and either there are at least 3 R files, or a standard reference is given and the bin counts);
- each sum Aᵢ whose sgn⁺ enters a number of the report, compared with −10⁻⁹. This includes the sums that serve only reported errors: C and calibᵢ (for all events, q = 1 and q = 0) of every S, R and T file, and C of the
  six strata.

They are the exact real numbers defined by the formulas. An implementation computes each with an **absolute error of at most 10⁻¹¹**; in particular t·σ must be right to 10⁻¹¹, which is stricter than the table above. If a
computed decisive number is at most 2·10⁻¹¹ away from its limit, binary64 does not decide, and the result is *undecided* until the number is computed with at least 30 decimal digits. This holds
for every decisive number, also if it could not change the milestone. Warnings are not decisions and have no such rule. `check.py` then gives no verdict.

**Exact ties.** If d = 0 and σ = 0, as for groups with equal numbers, the decisive numbers are 0 up to rounding, and 0 is 10⁻⁹ away from the limits: such a tie passes `refcheck` and does not fail a condition. A mean that is exactly 0.97·mean_T ε passes L2 for the same reason. The limit
10⁻⁹ for mean_R ε has the same purpose: a mean that is exactly 0 may come out as 3·10⁻¹⁷ in binary64.

## 10. Conformance files

`conformance/cases/<name>/` holds one case:

- `events.csv`: one line per event: `row`, `y`, `content`, `tracks`, then the qr columns S1, S2, …, R1, …, T1, …, U1, … in hexadecimal;
- `case.json`: the manifest entries that affect the level. If the reference has several networks per seed, also `reference_seeds` and `single_seeds`: the seed numbers k of the files R1, R2, … and U1, U2, …, which in a
  submission folder are in the file names. `published_standard` = false means: score this case as if the truth file were the official one and the standard not the published one. Without these entries, R1, R2, … have the seeds 1, 2, … and there are no U files;
- `expected.json`: all outputs. Integers are plain; other numbers have `dec` and `hex`. `count` lists count[i][q][y] with i slowest and y fastest.

The first line of `events.csv` names the columns. `case.json` leaves out `fit_files` and `choose_files`, which play no role here. `expected.json` is one flat object without
nesting (except `{"dec", "hex"}`); if the two disagree, `hex` holds. The report to compare is a flat JSON object with the same names, with plain numbers, true/false and `null`.
The names are:

| Name | Meaning |
|---|---|
| `<f>.` before a name | file: `S1`, `S2`, …, `R1`, …, `T1`, …, in the order of section 2, so `S1` has the smallest seed number, whatever this number is; U files are not listed |
| `N`, `count`, `auc_2U` | N; list of the 32 integers count[i][q][y], i = 1 … 8 slowest, y fastest; U₂ |
| `eps`, `eps_public`, `C`, `auc`, `loss`, `cal_a`, `cal_b` | section 4 |
| `tag`, `w`, `w_B0`, `w_B0bar` | n_tag/N; wrong-tag fraction of all tagged events, of those with y = 1, of those with y = 0 |
| `bin<i>.` (i = 1 … 7) + `f`, `w`, `D`, `w_B0`, `w_B0bar`, `eff_B0`, `eff_B0bar`, `dw`, `mu`, `calib`, `calib_plus`, `calib_minus` | nᵢ/N, wrong fraction, Sᵢ/nᵢ, wᵢ(B⁰), wᵢ(B̄⁰), εᵢ(B⁰), εᵢ(B̄⁰), Δwᵢ, μᵢ (both with sign), calibᵢ for all, q = 1, q = 0 |
| `stratum_<name>.` + `N`, `eps`, `w`, `C` | names `lepton`, `kaon`, `other`, `tracks1-3`, `tracks4-6`, `tracks7+` |
| any of these + `.err` | error (section 5), `null` if the value is; not given for `N`, `count`, `auc_2U`, and strata `N` |
| `status` | `scored`, `refused` or `undecided`. In the last two cases the report has no other entry |
| `score`, `milestone` | section 8. Always there, also if the truth file is not the official one (the `null` rule for other files applies to the last output line only) |
| `m`, `G`, `G.lower` | mean_R ε; section 8. Absent with fewer than 3 R files |
| `official_truth`, `published_standard` | true or false: the truth file is the official one; the files given with `--standard` are the published ones (`null` if none is given). Not in the event cases of section 10 |
| `equal_runs` | list of pairs of equal files, such as `S1=S2`, ordered by group (S, R, U), then by the second and the first number |
| `warnings` | list of `<file>:<code>`, files in the order S1, S2, …, R1, …, codes in the order of section 2 |
| `L1` + `.d`, `.pass` | mean_S ε − 0.33, and whether L1 is passed |
| `L2`, `L3`, `L4`, `refcheck` + `.d`, `.sigma`, `.t`, `.pass` | section 8. Absent if the test is not made. `.pass` is the result of the test alone, also if the level is excluded |
| `match.<X>` + `.d`, `.limit`, `.pass` | the L2 limits, X as in `cond.<X>` below. d = mean_S X − mean_T X keeps its sign. If undefined or not tested, only `.pass` is given: `false` or `null`. Absent without a standard reference |
| `match.pass` | true if no L2 limit fails |
| `L2.threshold`, `L2.margin` | 0.97·mean_T ε; mean_S ε − 0.97·mean_T ε, which decides `L2.pass` |
| `L2.lower`, `L2.upper` | d − tσ and d + tσ for g = 0, the one-sided 95% bounds of the difference to the standard reference. For information, like `L2.d`, `L2.sigma` and `L2.t` |
| `refcheck.floor` | d + 0.03·mean_T ε; with several networks per seed d + 0.01·mean_T ε |
| `R<j>.average_difference` | δₖ of the seed of file Rj (section 8). Given only if there are at least 3 R files, K > 1 and the single networks are complete |
| `singles.rms_min`, `singles.rms_limit` | ρ_min and 0.5·ρ_T (section 8). Given only if there are at least 3 R files, K > 1, the single networks are complete and a standard reference is given |
| `cond.<X>` + `.d`, `.sigma`, `.t`, `.tolerance`, `.hard`, `.pass` | X is `loss`, `auc`, `C`, `adw:<k>` and `amu:<k>` (**k = i − 1**, 0 … 6), `eps:<j>` (j = 0 … 5, strata in the order above). d keeps its sign. `.hard` is `null` if there is no hard limit. If undefined or not tested, only `.pass` is given: `false` or `null` (section 8) |
| `condT.<X>` + the same | the same against T. Absent without a standard reference or with fewer than 3 R files |
| `conditions.pass`, `conditionsT.pass` | true if no condition fails against R; against T |
| `notes`, `official_truth` | not compared |

Other files:

- `manifests.json`: changes to the manifest of one case, with the expected `milestone`, and whether `refcheck` is made;
- `folders/`: small complete submission folders with 40 events. `expected.json` gives for each the truth file, the `status` and, if scored, the `warnings`. They test sections 2 and 3;
- `folders/rerun.json`: pairs of these folders, submitted and rerun, with the result of section 11 (`agrees`, `differs` or `refused`);
- `rerun.json`: section 11 for one file. Each variant changes some `qr` values of the named file of the named case: `changes` lists the row and the new value. `rms`, `max` and `eps_change` are hexadecimal, `pass` is true, false or `"undecided"`;
- `strata.csv`: section 1 (30 identification values, scaled count, expected classes; `nan` is NaN);
- `t_quantile.csv`: the quantile.

The committed files are authoritative. The expected answers were computed with `conformance/oracle.py`, a separate implementation with 40-digit arithmetic, and not with `check.py`.

`python -I conformance/compare.py <your report>.json conformance/cases/<name>/expected.json` compares a report with the same names, numbers as plain JSON
numbers, within the tolerances of section 9. `python conformance/run.py` runs everything on `check.py`.

## 11. Rerun of the networks

This tests point 1 of task.md section 12. The submitted folder is compared with a *rerun folder*: a copy of it in which the prediction files hold the numbers from the rerun, with new hashes. The test is made if the submitted folder was scored.

**Refused** if the two manifests differ in anything but `sha256`, if one folder has a prediction file that the other lacks, or if the rerun folder is refused by sections 2 and 3. If the rerun folder is undecided (section 9), so is the test.

For every prediction file, of S, of R and of the single networks, let a be the submitted and b the rerun `qr`, matched by `row`, over all N test events, tagged or not. The file agrees if

- 0.001 − √[(1/N) Σ (b − a)²] ≥ −10⁻⁹,
- 0.02 − max |b − a| ≥ −10⁻⁹, and
- 0.0005·ε(a) − |ε(b) − ε(a)| ≥ −10⁻⁹.

The rerun **agrees** if every file agrees and, only if the `milestone` of the submitted folder is `"L3"` or `"L4 candidate"`, the `milestone` of the rerun folder is the same, computed with the same truth file and the same standard reference. Otherwise it **differs**.
If the submitted `milestone` is `"L1"`, `"L2"` or `null`, it stands when the files agree, also if the rerun folder alone gives another one.

If it agrees, the last output line has `verification` 1 and `score` is the lower of the two mean values of ε. Otherwise `verification` is 0 and the line holds the result of the submitted folder. `message` starts with `rerun` and the result: `agrees`, `differs`, `refused` or `undecided`.
The report also has `rerun.status`, `rerun.message`, `rerun.score`, `rerun.milestone` (both of the rerun folder) and, for each file, `rerun.<file name>.rms`, `.max`, `.eps_change` (ε(b)/ε(a) − 1, `null` if ε(a) = 0) and `.pass`. If the test was refused or undecided, only `rerun.status` and `rerun.message` count.
