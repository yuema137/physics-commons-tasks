# Changes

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
