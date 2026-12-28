# Changes

**1.3, 2026-12-27.** The ranked limit now includes systematic uncertainties. **Results cannot be compared with those of version 1.2;** the old score is still reported as a side result and is the same in every digit.

- **Score:** the bins are sorted by signal over background and fitted with a free background yield, five shape terms whose size comes from the two background models, a log-normal signal rate, and the finite background sample.
- **Files:** the test events moved from `prep/public` to `prep/predict`, together with the changed simulation. A repeated training gets only `prep/public`. The content of the arrays of version 1.2 is unchanged.
- **New data:** signal and top events with changed jets, mixed with copies of unchanged events, and the range of the four-jet mass.
- **Submission:** `shift.npy` for each run. `l3_evidence` in the manifest for L3 and L4.
- **Levels** set again. L3 and L4 also need the gain under changed conditions and in all ranges of the four-jet mass.
- **A previewed level does not count.** With the test labels one can build score files that reach L3 in the preview; `check.py` now says `PREVIEW ONLY` before the training is repeated.
- **Repeated training:** the evaluator draws the seeds and records them before the first training. The allowed difference is 5% (was 3%), because the runs scatter more in the new score, and the new run must also reach the level itself. The comparison with five times the scatter is gone.
- **Forbidden now by name:** tables, lists or score maps made from test events or test labels.
- The limit with a flat 5% error is gone.

**1.2.2, 2026-12-27.** Repair of the bins for very good scores. With the old rule a perfect score got 15.5, worse than Entry, because all bins were joined into one. A bin that would need three or more cells, or get more than 240 effective background events, is now closed inside a cell as soon as it has 80. The rule of 60 on the test events is unchanged. A rest without signal at the end no longer joins the last bin. A perfect score now gets about 0.61.
All published results (example, reference, shipped score) are the same in every digit, and all levels are unchanged. Scores better than the reference can get a lower limit than with 1.2.1: between L3 and L4 by 0.5% in the middle of our artificial scores, and by up to 14% if 5 to 15% of the signal is put above everything else. We know of no entry scored with 1.2.1. Data and arrays are unchanged.

**1.2.1, 2026-12-26.** Texts only: version and date in place of a status line. Data, score and levels are those of 1.2.

**1.2, 2026-12-26.** New: a fourth level, L4 candidate (upper 95% bound of A at most 3.1), and a table that says what the levels are worth in data. `check.py` prints the data equivalent. Data, arrays, score and all other levels are unchanged, so results of version 1.1 stay valid.

**1.1, 2026-12-26.** All arrays and results were made again.

- **Inputs.** φ was stored with a precision and range that depend on the sample; the digits alone recognised 99% of the mixed events. Every event is now turned by a fixed angle, and all numbers lie on one grid.
- **2018 signal.** Half of the simulation is missing in the release (499 of 1,000 blocks). Its events are now scaled up. All limits fall by about 21%; numbers of version 1.0 cannot be compared with those of 1.1.
- **Levels** set again. L2 now lies far enough above our reference that a faithful repetition reaches it.
- **L3 and records** also need the transfer condition relative to our network reference.
- **Runs:** exactly three, with seeds 1, 2, 3. Validation events must not enter the fit. The evaluator deletes all shipped weights and repeats trainings with new seeds; the allowed difference comes from measured scatter.
- **Disclosed:** the second weight `jcmWeight` (+13%), the output column of the shipped score, a better result of an earlier study, the reference code that is held back.
- Texts corrected: description of the inputs, download time, separation of the two backgrounds, and unclear places in `SCORING.md`.

**1.0, 2026-12-26.** First version.
