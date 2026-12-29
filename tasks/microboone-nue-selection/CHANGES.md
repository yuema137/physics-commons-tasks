# Changes

## Version 1.1 (frozen 2026-12-28)

Version 1.0 was never published.

| Before | Now | Reason |
|---|---|---|
| L1 0.15 and L2 0.25, based on five files | L1 fixed at 0.15; L2 set to 0.18 | apply the same relative margin to the trees and the two-stage reference on full validation data |
| L3: lower bounds of M and F at 0.38 and 1.0 | values of at least 0.35 and 0.7 | a selection exactly like Wire-Cell failed the old L3 |
| "at least equal to Wire-Cell" without the difference in information | a list of what the open files lack, and of what is easier here | the comparison must be fair in both directions |
| L4 | unchanged | |

We corrected the reference network's hit lookup for repeated Pandora slice IDs and retrained all three seeds from scratch. Their mean validation M was 0.212733. Only the level calibration uses this mean; three-run submissions still rank by the middle test M. See `sources.md` for the training record.

The second program in C++ was changed for the new limits by the same author as the first one, so for these three lines it is no longer an independent check.

## Version 1.0 (2026-12-26)

Nothing has been published before this version, and no result has been submitted.

### Design choices in version 1.0 (superseded where noted above)

Every row can move a verdict.

| # | Choice | Alternative that we rejected | Why |
|---|---|---|---|
| 1 | Each selected cosmic-only event counts as 72.7 beam-off events. This is a penalty by convention, on top of the published 6.4 | the published beam-off count as a constant | a constant rewards methods that fail on cosmic rays (`task.md`, section 7) |
| 2 | Light stays in the input | an input without light, for which the factor would be a fair estimate of the beam-off background | we tested it with a simple method: it kept 26 cosmic recordings instead of 2, and M fell from 0.038 to 0.028. The input must then also lose Pandora's particles, which were made with the help of light; together M falls from 0.152 to 0.028. The published selections use light, so we think that L3 and L4 would hardly be reachable (E) (`task.md`, section 7). The price is that the factor is only a convention |
| 3 | At most one selected cosmic-only event for L3 and L4 | none | "none" would reject a selection like Note 1123 by chance in 20% of the trainings. M and F contain the penalty in any case |
| 4 | L3 and L4 need the lower bound of both M and F | measured values | a level that claims to equal or beat a published selection must hold with its statistical errors. The unknown beam-off background is not in them |
| 5 | L3 and L4 need three trainings; two of them must pass, all are reported, the middle M is the score | all three must pass | with "all three", chance decides too often: a selection like Note 1123 would fail L3 in 30% of the cases |
| 6 | L4 needs a lower bound of F of 1.7 | 2.0, as in the first draft | 1.7 is our estimate for Note 1123, so the level means "better than the best published selection, within the statistical errors counted here". With 2.0, a true F of about 3 was needed |
| 7 | L3 and L4 are decided only by three new trainings of the evaluator: source code only, seeds drawn after the submission is frozen, one attempt | a rerun of the submitted weights, or a retraining with the submitted seeds | a model trained on the public test events passes any rerun, and shipped weights could pass for a retraining. With known seeds, the best of many sets could be submitted: a selection that passes L4 with 24% of its sets would pass with more than 99% if the best of 20 may be chosen (E, for independent trainings) |
| 8 | The checker sets the threshold from the validation split | a threshold given by the solver | it could be tuned on the public test labels. A cut inside the model stays possible; a rule forbids to tune it on test events |
| 9 | A beam electron neutrino counts against F if its true **or** its estimated energy is below 600 MeV; an excess event counts only if both are | the estimated energy alone | a biased energy could hide background |
| 10 | F is relative to Wire-Cell in our own counting, with a perfect energy scale and 10% resolution | Wire-Cell's published table; F would be 1.37 times larger | with the table, Wire-Cell itself would get F of 1.0 to 1.4 |
| 11 | Signal is weighted to the published true spectrum | the spectrum of the open simulation | the open simulation has fewer low-energy events than MicroBooNE's prediction |
| 12 | \|z\| ≤ 3 between electron neutrinos of the two samples is a condition for every level | a printed warning | a model could learn the simulated sample |
| 13 | L3 and L4 remain candidates | final levels | no real beam-off sample and no detector variations are public |

### Corrections to earlier drafts

The drafts were not published.

| Draft | Now |
|---|---|
| Cosmic-only events were called a measurement of the beam-off background, with a limit of 218 events at 95% | They are a penalty. Most of their light comes from neutrinos outside the tank. All limits are removed, also from the checker |
| Gate "none" for L3 and L4; limits 0.60 and 2.0 for L4; all trainings must pass | At most one; 0.60 and 1.7; two of three |
| Pass probabilities for one training, with too few beam-off events for Note 1123 (6.4 instead of 16.5) and none of them below 600 MeV | Probabilities for one training and for two of three, with 16.5, and with 30% of these events below 600 MeV |
| F was called a factor in exposure | F is a sensitivity factor. The equivalent exposure is defined, tested and printed next to it |
| L3 and L4 after a rerun of the weights, later after a retraining with the seeds 1, 2 and 3 | L3 and L4 only after retraining by the evaluator from source code with new seeds. `model/train.sh` is required for three runs |
| The levels claimed 95% confidence without a limit | The claim is limited to the statistical errors counted here, and the effect of an unseen beam-off background is given |
| `merge --delete-parts` could delete finished parts while other files were missing | It deletes nothing before all files are prepared; tests cover this |
| Two commands of `README.md`, section 5, led to a refusal | They work as printed; a test runs them |
| A copy of one run with changed scale counted as a second training | Refused if the order of all test events is the same (rule 3.6). This is a check for accidental copies only |
| The model could read the path of the input and the keys | The model runs in its own process and gets batches through a pipe |
| A damaged line of the truth table ended with exit code 1 | Exit code 2 |
| 500 GB of disk, and a merge that needed about 11 GB of memory | 160 GB; the files are read one by one from Zenodo; the merge works in small blocks |
| | The panel of the 535.5 events, the effect of the paper's own energy resolution, and the power of the sample test are stated |

### Tests of the text

`SCORING.md` was tested by a second program in C++, written from the text alone by an AI agent without access to the first program. The first version passed all test values at its first run. Later the same was done for the changed rules: it again passed all values at its first run (482 then; 487 now, after more cases were added), and the unclear places it listed are corrected.
