# Changes since the public draft 0.5

The present version is 1.0.1 (2026-12-27). No entry has been submitted to any version. The reference counts, the thresholds, the limits of the levels and the score of the example (0.99507) are those of 0.5.

## Rules

- **Device:** `xcu250-figd2104-2-e` (Alveo U250) in place of `xcvu13p-flga2577-2-e`. Vivado stays 2025.1, which builds this part without a licence, so everybody can check a result. `task.md`, section 9, compares the two devices. `build.tcl` has a new SHA-256, so hardware evidence made with 0.5 does not count.
- **L4 needs four of the five families T, Q, B, S and J.** Family M (W→τ→3μ) still counts for L1 to L3 and is always reported. Even keeping every event with at least one Level-1 muon would reach only 1.28 to 1.29 times its reference, where L4 asks for 1.30, and it would add about 18 % of all zero-bias events. The report has the new field `met_not_counted`.
- **New-event test** (`new_events.py`; `SCORING.md`, section 6.1). Before a verified result is published, the evaluator measures the added rate on events that no score file contains, and simulates the circuit on part of them. This finds a list of background events inside a model.
- **`model/predict.py` is foreign code** (`SCORING.md`, section 3.1). For `verification` 1 and 2 the package, the data, the submission and the evidence are mounted read-only, without network, and the program runs as another user (`check.py --program-user UID`).
- **`test_evaluations`** is defined: each seed and each model counts. The example now says 3 instead of 1.

## Programs

- `check.py` loads its own modules, reads all files and takes all decisions before it starts a submitted program. Afterwards it checks that the input arrays are unchanged and stops the processes the program has left. Before this change a submitted program could overwrite a file of the package that was loaded later and so change the verdict.
- `check.py` reminds the evaluator of the steps that it cannot do: read `exceptions.rpt` and the core, and run `new_events.py`.
- 796 test vectors (791 in 0.5) and 445 rule changes in `tests/mutate.py`.

## Results

- **Official build** with Vivado 2025.1: the example network, seed 3, needs 13,909 LUT and 5,134 FF, has a setup slack of +0.544 ns and meets all limits. Level L2. The core, the reports and the simulation results are in `example/hardware_seed3/`.
- An earlier trial with Vivado 2022.2 had given 13,707 LUT, 5,186 FF and +0.721 ns.

## Texts

- `task.md`, section 2: the authors of the data intend the simulated signals for evaluation only; this task departs from that and says why.
- `task.md`, section 9: the slack does not include a full estimate of clock skew.
- `SCORING.md`, section 6: why a score with one value for all background events fails the stability conditions, and how a tie-break in the low bits avoids it. The conditions are unchanged.
- `SCORING.md`, section 7: what the evaluator looks for in the core.
