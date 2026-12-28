# Changes of the task

## 1.3 (2026-12-27)

**The levels have new meanings, the same as in the other tasks of this data track.** L2 is now "matches the best reproducible method", which was L1 before. L1 is a new, simpler step. The score, the data, the allowed inputs, the reference and the tests of L3 and L4 on the submitted files are unchanged. The verification after a claim has changed (rows 10 and 15). It is stricter about lucky seeds, because the submission is trained with a new seed number. Three things became easier: the new seed fails only if it is too low, a second new seed is allowed also if only the level fails, and after the exchange of seeds the lower bound for L3 and L4 may miss the threshold by 1% (for L1 and L2 the mean ε may miss it by 0.5%). This version contains everything of 1.2.1, which was not published.

| Level | Until 1.2 | From 1.3 |
|---|---|---|
| L1 | matches the reference: not significantly below it, at most 3% below | a simpler step: mean ε ≥ 0.33, about what boosted trees reach |
| L2 | gain of at least +3% | matches the best reproducible method: mean ε at least 0.97 times that of the reference (0.4175 at present), and wide limits for the other quantities |
| L3 | gain of at least +10% | clearly better: the same rule |
| L4 candidate | gain of at least +30% | a major breakthrough: the same rule |

| # | Change | Effect on a verdict |
|---|---|---|
| 1 | L2 takes the place of the old L1, with one simple ε rule: at least 0.97 times the unrounded mean ε of the standard reference. The second condition of the old L1, "not significantly below", is dropped. The difference and its bounds are still reported | **A method up to 3% worse now always passes the ε rule, also if its seeds scatter little. A match gets L2 instead of L1.** Our reference, our own training of the public TFlaT code, stands at L2 |
| 2 | L2 also has limits for log loss, AUC, C, the B⁰/B̄⁰ differences and the event types (`task.md` section 9). They are wide: honest reproductions keep them in our tests | A file that matches in ε but is, for example, badly calibrated does not get L2, only the new L1 |
| 3 | L1 is a fixed value, 0.33. It comes from boosted trees (ε = 0.3407) with the same 3% leniency as in L2; a dense network reaches 0.3369 | L1 needs no standard reference |
| 4 | The step of +3% is dropped. The gain G and its lower bound are still reported | **A gain between 3% and 10% gets L2, as before** |
| 5 | Results without a proper matched reference, and recipe improvements, get no level above L2 (before: L1) | The same results as before, one number higher |
| 6 | The conditions, unchanged, apply to L3 and L4 | None for L3 and L4 |
| 7 | New entries in the report: `L1.d`, `L1.pass`, `match.*`. The old entries `L1.*` are now `L2.*`, with `L2.threshold`, `L2.margin`, `L2.lower` and `L2.upper` in place of `L1.floor`; the old `L2.*` (+3%) are gone | |
| 8 | New: `example/baselines.py` with the two simple methods. The conformance files now have 152 cases (127 in 1.2.1), and their expected levels follow the new rules | |
| 9 | The tables on the number of seeds and on verification are computed for L3 instead of the old L2 | |
| 10 | Verification of L1 and L2 fits the new rule (`task.md` section 12). A rerun keeps the submitted level if all files agree. The method is trained with a **new seed number** that follows from a public random value, not with a submitted one. The new seed is tested only for being too low, and the level is tested with a tolerance of 0.5% in ε and 10% of the other limits | An honest result close to a threshold is not refused because of small changes in a rerun. A lucky choice of submitted seeds can fail. The training program must accept any seed number from 1 to 2,147,483,647. See row 15 for L3 and L4 |
| 11 | The check of the reference networks keeps its stricter rule (not significantly below the standard reference, and at most 3% below) | None |
| 12 | Leaving out seeds that were run is now named in the list of what is forbidden (`task.md`, anti-reward-hacking rules). Before, section 11 only asked for all seeds | None from files. A result with hidden seeds is void |
| 13 | On the official test file `check.py` gives a level above L1 only if `--standard` is the published `reference/standard`, recognised by its hashes | With one's own reference as the standard, or without a standard, a file can no longer get L2 or more |
| 14 | The message says which mean or which limit is missed if L1 or L2 is not reached | None |
| 15 | For L3 and L4 too, the submission is trained again with a new seed number, derived in the same way. The matched reference is retrained with a submitted seed as before. The new seed is tested only for being too low, a second new seed is allowed also if only the level fails, and after the exchange the lower bound may miss the threshold by 1%. The submitted files must pass the full test as before | A lucky choice of submitted seeds can fail also if the training is reproducible. Honest claims are confirmed more often, for example in 96% instead of 71% of cases at a true gain of 12%, a scatter of the submission of 1% and one of the reference of 0.10% |
| 16 | The reference is no longer provisional. Seed 1, the only one tested, was trained for twice as many steps and gave no better network (`task.md` section 10) | None: ε = 0.4304 stays |

Nobody had submitted an entry before this change.

## 1.2.1 (not published; contained in 1.3)

The level names in this entry are the old ones.

**One change, for taggers far above L4.** All published numbers stay the same, and so does the verdict of every submission that has a file with ε below 0.8. All conformance cases of 1.2 hold with the same expected answers.

| # | Change | Why |
|---|---|---|
| 1 | If every submission file has ε ≥ 0.8, bins with less than 1% of the events in every submission file are not tested for abs(Δwᵢ) and abs(μᵢ) (`task.md` section 9, `SCORING.md` section 8) | A perfect tagger leaves six of the seven bins empty. In 1.2 an empty bin failed a condition, so a perfect tagger got no level above L1. Honest taggers that we simulated from the reference were hit by this rule from ε of about 0.92 on, in 2 of 5 cases at 0.96, and never at 0.5 to 0.7 |
| 2 | Eight new conformance cases | Perfect tagger; ε just above, just below and at 0.8; bins with just under and exactly 1% |

**Can the exception be misused?** A submission below ε = 0.8 cannot use it. We put a flavour difference into one bin of strong simulated taggers and then emptied that bin. At ε = 0.86 and 0.92 the test still failed, now in the neighbouring bins. At ε = 0.99 it no longer sees the difference: that is the price, and it concerns bins with less than 1% of the events each. The earlier attacks gave the same results as with 1.2.

## 1.2 (2026-12-26)

In this and all earlier entries the levels have their old meanings.

**One rule changed: how far a rerun of the submitted networks may differ from the submitted files (change 1).** The score and the levels computed from submitted files, the data, the allowed inputs and the training settings of the reference are the same as in 1.1. All conformance cases of 1.1 still
hold with the same expected answers. New is a standard reference, so L1 can now be tested.

**The reference method has been trained and scored: ε = 0.4304** (three seeds: 0.43075, 0.42996, 0.43061). Predictions, scores, curves and hashes of the weights are in `reference/standard/`. It is provisional until one network has been trained for twice as many steps (`task.md` section 10). The statement in this folder comes from an automated run and is not signed by a person.

| # | Change | Why |
|---|---|---|
| 1 | **Rerun rule** (`task.md` section 12, `SCORING.md` section 11). In 1.1 no qr could change by more than 0.001. Now, in each file, the RMS change of qr may be at most 0.001, the largest change at most 0.02 and the change of ε at most 0.05% of its value. The level must be the same with the rerun files, as before. The published score is the lower of the two. `check.py --rerun` tests it | Honest reruns failed the old rule: rerunning the reference on another A100 changed up to 0.6% of the events by more than 0.001, and on a CPU 2 to 3%. **Effect on a verdict:** reruns that failed only for such rounding now pass. No level can be gained, because the rerun files must reach it too |
| 2 | `reference/run_tflat.py` gives TensorFlow the folders of the CUDA libraries that pip installed; the guide sets them in the image too | TensorFlow 2.21.0 did not find `libcusolver.so.11` in our image and ran on the CPU |
| 3 | Without a GPU the smoke test and the new `reference/gpu.py`, which lists the GPUs, stop with exit code 1. `--allow-cpu` permits the CPU | In 1.1 both ended with exit code 0 on the CPU, so the test of the installation passed although the GPU was not used |
| 4 | Each run writes its temporary files under its own names | Parallel seeds wrote the same temporary file. If two finished together, one could stop with `FileNotFoundError`. The networks were safe, and the last command of the step repaired the record |
| 5 | `tests/test_run_tflat.py` tests points 2 to 4 | |
| 6 | `download.py` also checks the SHA-256 of the training file | The value was not known before |
| 7 | More measured values: full split check passed; simple reference ε = 0.05794; time, GPU use and memory of the reference training; differences between its networks | They were open in 1.1 |
| 8 | The text on the Python version names both versions: 3.11.9 of the authors, 3.11.18 in our image | The text gave only the first |

**The loader of the public code was not changed.** It waits in steps of 5 s if the next block of data is not ready. On an A100 with 32 hardware threads this hardly matters: the GPU was idle in 0.9% of the samples.

## 1.1 (2026-12-24)

The metric, the gains required for L2, L3 and L4, the data and the allowed inputs are the same as in 1.0. L1, the conditions and the rules for the matched reference became stricter (9, 14, 15, 21, 24, 25). Every change that can alter a verdict is marked.

| # | Change | Why | Effect on a verdict |
|---|---|---|---|
| 1 | Bootstrap errors replaced by closed-form errors from per-event influence values | A bootstrap depends on a random generator | **Possible, see below** |
| 2 | `SCORING.md` is the normative definition; bin edges are binary64 values; float32 `qr` columns are refused | 0.1, 0.45, 0.6, 0.725 have no exact binary form | **Possible** for values exactly on an edge; float32 files must be converted |
| 3 | A numerical slack of 10⁻⁹ in every test | Exact ties must be decided the same way everywhere | Only for differences below 10⁻⁹. If a number is within 2·10⁻¹¹ of a limit, the checker stops and asks for higher precision |
| 4 | ν is at most 10⁶, and 10⁶ if all seeds are equal (1.0: t = 1.645) | "All equal" depended on rounding | t = 1.644855 instead of 1.645 |
| 5 | Log loss limits qr to ±0.9999998 instead of p to [10⁻⁷, 1 − 10⁻⁷] | 1 − 10⁻⁷ is not exact | Relative change of such a term below 10⁻⁹ |
| 6 | Calibration line is `null` exactly if the classes do not overlap in qr | "Does not converge" depended on the program | None; reported only |
| 7 | Longer reference training is rounded up to whole epochs | The public trainer works in epochs | The reference may get up to one epoch more |
| 8 | Names and format of `manifest.json` and `statement.txt` are defined | They were not | A submission without them is refused |
| 9 | If the reference averages M > 1 networks, each network's predictions are submitted (`single_seed<k>_net<m>.parquet`) | 1.0 required a test of the single networks but defined no files | **Possible**: without them no level above L1. All M files of every reference seed are needed, no others, no two equal, and their average must be the reference file within 10⁻⁶ in every event; otherwise the best networks could be picked, or a weak file could be submitted as the reference |
| 10 | Missing or unequal declarations of networks or budget give no level above L1 in the checker | 1.0 stated the rule but not what the checker does | **Possible** |
| 11 | A score is given only for the official test file, recognised by its content | Sample runs must not look like results | None on the official file |
| 12 | The condition on C is written as one tolerance, max(0, 0.01 − C of the reference) | 1.0 gave two conditions joined by "or" | None intended |
| 13 | L1 is `null` with a note while no standard reference exists; `improves_record` is always false; missing cost figures are printed as `MISSING` | 1.0 did not say | None |
| 14 | L1, and the check of the single reference networks, also need a mean ε at most 3% below the standard reference; 1% for the single networks if the reference has several per seed | A large scatter between seeds made L1 easy to pass: seeds with ε = 0.585, 0, 0 passed against 0.58. With the 3% rule alone, a reference 3% too weak with scattered single networks gave L2 to a method only 1% better than an honest reference | **Yes**, stricter |
| 15 | A condition also fails if the change exceeds a hard limit, twice the tolerance, whatever the scatter. For the log loss (tolerance 0) it is 1% of the reference value; for C at least 0.01; for abs(Δwᵢ) and abs(μᵢ) only in bins with at least 1% of the events in every file of the standard reference (of the matched reference while there is no standard) | The same gap | **Yes**, stricter |
| 16 | L2 to L4 need a mean reference ε above 10⁻⁹ | "Above 0" cannot be decided in binary64 | Only for a reference without any tagging power |
| 17 | New refusals: missing or wrong SHA-256, unexpected `*.parquet` files, equal files without explanation, a reference file equal to a submission file, empty `fit_files`, incomplete or unsigned statement | Careless mistakes went unnoticed | **Yes**, such a submission is refused |
| 18 | Warnings for likely mistakes | The same | None |
| 19 | Only reference networks below B/M events are trained again (1.0: all of them, if one is below) | Others already have the budget | A slightly weaker or stronger reference is possible |
| 20 | The rule for the first longer training compares ε on the validation file (1.0 did not say) | The test file is for the final score only | None on the checker |
| 21 | A condition on abs(Δwᵢ) or abs(μᵢ) fails if the quantity is `null` for a submission or matched-reference file, in the bins of row 15 (1.0: skipped) | One submission or reference file with an empty bin removed the condition | **Yes**, stricter |
| 22 | Repeated keys, NaN and Infinity in `manifest.json` are refused; what a blank, a line and several `Signed:` lines mean is defined | Programs differed | Only for such files |
| 23 | Programs, tests, example, reference script and SHA-256 values added | Section 14 of 1.0 listed them as missing | None |
| 24 | Every condition must hold against the standard reference as well as against the matched reference, with tolerances from the values of each (1.0: matched reference only) | A submitter could give the matched reference the same defect as the submission | **Yes**, stricter |
| 25 | With M > 1, the RMS difference of qr between any two single reference networks must be at least half of the mean between the standard networks | Copies of one network with tiny changes counted as M networks, so that an honest average without any gain got L2 | **Yes**, stricter |
| 26 | A level computed from files is called a claim. L2 and above are verified only by rerunning the submitted networks and retraining at least one reference seed and one submission seed, drawn at random; what must agree is stated (1.0: retraining the submission, optional) | Files cannot show discarded runs, the real training or which networks form an average | None on the checker; `verification` 2 has a new meaning |

### Is the closed form equivalent to the bootstrap?

**For the level tests, yes.** On the real test file with synthetic predictions (N = 1,000,000; one submission and one reference file; 20,000 resamples), the ratio of
closed-form to bootstrap error was 1.003 for ε and 0.998 for the paired difference of ε. The bootstrap itself is only known to 0.5% here. In a smaller test
(N = 4,000; 2,000 resamples) the log loss, the AUC and ε in the strata agreed within 6%, most within 2%.

**For abs(Δwᵢ), abs(μᵢ) and C, no, if the value is close to zero.** The absolute value is not smooth at zero. There the closed form was up to 1.7 times larger for one file,
and between 0.79 and 3.0 times the bootstrap error for a difference. It agrees when the value is several σ from zero.

This hardly matters for a verdict. Such a condition can only fail if the change exceeds 0.01 (for C, if C exceeds 0.01). At N = 1,000,000 the test-event error of these changes was
0.0006 to 0.003 in our example, so a change of 0.01 is significant with either error, unless the scatter between seeds is large, and this scatter is treated as before. A verdict can
differ only for bins with very few events.

This was measured for the noise from test events before rule 15. With rule 15 the hard limits do not depend on the error at all.

### Do the 3% rule and the hard limits refuse ordinary seed scatter?

| Test, each group with 3 seeds | 3% rule on ε | Hard limits |
|---|---|---|
| Simulated calibrated tagger, ε ≈ 0.32, 200,000 events, seed scatter 0.43% of ε (that of our small network): 40 pairs of equally good groups | largest difference 0.45 of the limit; 0 refused | 0 failed. The strata of ε came closest (largest absolute change 1.2 times the limit, in the harmless direction) |
| The same with scatter 1% | 1 of 40 refused | 24 failures in 40 pairs, mostly strata of ε |
| The same with scatter 2% | 3 of 40 refused | 83 failures in 40 pairs |
| `example/logistic.py`, 9 seeds, full test file, 6 pairs of groups | largest difference 0.36 of the limit | log loss, AUC and C below 0.55 of the limit; strata of ε up to 3.3 times (ε is only 0.053, so 2% of it is 0.001) |

The simulated groups are equally good on average; a submission with a true gain of 3% or more has more room. In the logistic example the bins with few events reached 7 times the limit for abs(Δw) and 29 times for abs(μ) between
equally good groups. This is why rule 15 has the condition of 1% of the events. A method whose seeds scatter by 1% of ε or more should use more than 3 seeds.
