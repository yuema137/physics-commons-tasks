# Changes from task version 1.0 to 1.1

Version 1.1 adds the programs and an exact scoring text. It also corrects or completes the points below. No result had been submitted under version 1.0.
"Can change a verdict" means: in a case close to a limit.

| # | Version 1.0 | Version 1.1 | Can change a verdict |
|---|---|---|---|
| 1 | Predictions are logarithms, `logp_*` | Probabilities, `p_b`, `p_c`, `p_light`, `p_tau`. Turning logarithms back into probabilities differs between math libraries in the last digit | yes |
| 2 | Scores D_b and D_c are logarithms | The ratios inside the logarithms are compared. The order of the jets is the same | only through rounding |
| 3 | Region M excludes 20 GeV exactly, but bins include their lower edge | All intervals include the lower edge | yes, by single jets |
| 4 | Weights of the common spectrum are real numbers | Integers in units of 2⁻²⁰, so that weighted counts are exact | below 10⁻⁵ in E |
| 5 | Event groups and halves come from an unspecified hash | group = ⌊eventNumber/10⌋ mod 100; half = group mod 2 | yes, through the error |
| 6 | L3 and L4 limits printed as 78.9% and 82.2%, "exact" limits as 78.86% and 82.22% | Only 77% × 1.10^¼ and 77% × 1.30^¼ | yes |
| 7 | ECE with 20 equal-weight bins, undefined for equal values | 20 bins of equal width. Reported only | no |
| 8 | Two full runs with three small runs: not defined | The seed error of the small runs is used with n = 1, for E only | yes |
| 9 | Small runs need only region M, but L4 needs a seed error at high pT, and pT-bin guards need one too | The spread of E in region M is used for E at high pT too. Guards need no seed error (row 19) | yes |
| 10 | Guards: spectrum, merging per process or per metric, and choice of the better tagger not fully stated | Natural spectrum; each (process, background, efficiency) is merged on its own; the better tagger is chosen once on all jets | yes |
| 11 | `Zprime` sample 426345 (boosted top) has no pT bins and no rule | Reported in two bins, no guard | yes |
| 12 | "Better of the two" and "TN25-86M" both given for the calibration guard | TN25-86M | yes |
| 13 | No tagged background jet in a guard: not defined | Counts as one tagged jet in the ratio | no |
| 14 | "Highest level whose conditions hold" | All lower levels must hold too | yes |
| 15 | Run 2 against Run 3 | Sample 601589 is left out: it mixes both runs, and the files do not say which | no |
| 16 | E of TN25-86M is 77% "by construction" | Up to the few b-jets between its cut and the next background jet | no |
| 17 | Layout of a submission and keys of the manifest not given | `SCORING.md`, sections 2 and 11 | – |
| 18 | Decision when a bound is very close to its limit not given | Exact, from the integer counts (`SCORING.md`, section 9) | – |
| 19 | A guard passes if the ratio plus its error margin reaches the limit. The margin contains the scatter between runs, so an unstable training passes more easily | The margin contains the statistical error only. The ratio itself must also reach the limit minus 0.05 (calibration: at most 1.04). The scatter of the runs is reported | yes: stricter |
| 20 | Equal predictions in two runs: no rule | Refused, unless the manifest explains it; then stated in the report | yes |
| 21 | No checksums of the submitted files | The manifest lists the SHA-256 of every file, and the checker compares them | yes, by refusal |
| 22 | Template text, empty lists, extra or misnamed files: no rule | Refused, with the exact rules in `SCORING.md`, sections 2 and 11 | yes, by refusal |
| 23 | A record is beaten if the bound is above it | The same, decided exactly: the report gives the score as a fraction of integers | no |
| 24 | "No source says which events TN25-86M was trained on" | Adds that its published configuration names only training files | no |
| 25 | Guard ratio: mean over the runs of the rejection ratios | One ratio of means: rejection at the mean mis-tag rate of the runs, divided by the rejection of the reference | yes: slightly stricter |
| 26 | Calibration: the slope has no range, and the fit is not unique for some input | 0.01 ≤ 1/T ≤ 100 and a very weak pull (10⁻⁶) towards no recalibration, so that there is exactly one minimum. A fit that does not reach it gives an error, not a verdict | only for badly ordered or extreme predictions |
| 27 | Order of the refusal rules: not given | Every refusal has a rule number, and the first broken rule is defined | no |
| 28 | Links, hidden files, HDF5 filters: no rule | Links are refused and not followed; hidden files count as files; gzip, shuffle and Fletcher-32 are the allowed filters | yes, by refusal |
| 29 | Test files among the training files are not described by name | Recognised also with `\` in the path, or by the bare file name; dates must exist in the calendar | yes, by refusal |
| 30 | No help against rows or columns in the wrong order | A warning, which changes no verdict | no |
| 31 | The difference between the released TN25-86M scores and a rerun is not explained | Most of it comes from mixed 16-bit precision (`task.md`, section 10). The released scores stay the reference | no |
| 32 | Guard limits of L3 are final | They are checked once against the scatter measured with the first three-seed reference training, before the first L3 result is accepted (`task.md`, section 9) | possible, with a new version number |
