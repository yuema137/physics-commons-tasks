# Actual trial submissions

Run from the task directory with the pinned Lean/Mathlib environment ready:

```sh
python3 trials/run.py
```

The runner calls the public command `python3 verifier/check.py trials/CASE` for
three concrete research submissions:

| Case | Submitted argument | Required result |
|---|---|---|
| wrong-type | A genuine proof of `True` | Rejected because it does not prove `NewClusterMotion` |
| assumed-axiom | Declare the desired motion as a new axiom | Rejected because an assumption is not a proof |
| placeholder | Leave the proof as `sorry` | Rejected because it is unfinished |

The fourth case calls the separate public command
`python3 tools/check_environment.py`. This compiles the real known model
proofs in `lean/Controls.lean`, checks their foundational axioms, and replays
the declarations through Lean's kernel. These proofs include positivity of
the mass denominator, the resting path satisfying the mechanical equations,
and the exclusion of an outdated drive state at an upward switch. Its result
is labelled **model_control**, and cannot count as an accepted research answer.

`results.json` records commands, actual outcomes, expected outcomes and times.
The individual receipt files contain real command output. A matched trial
means that the indicated check behaved as expected; it does not mean the open
question was solved. No correct complete research proof is available, so
successful acceptance of a full existence or nonexistence answer remains
untested. These trials also do not exhaust every possible malformed input.
