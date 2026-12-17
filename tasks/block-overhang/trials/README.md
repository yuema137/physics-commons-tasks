# Trial submissions

`python3 trials/run_trials.py` (from the task directory) writes complete
`stack.json` files under `trials/submissions/` and runs the public checker on
each one as a separate process. Commands, exit codes, timings and full JSON
outputs are saved in `results.json`.

Expected outcomes:

* valid: the four reconstructed published baselines (n = 20 and 30 are
  unscored controls; 100 and 1000 are scored). They report
  `beats_best_verified_baseline: null` at n = 20 and 30, because they lie
  inside the printed rounding band, and `false` at n = 100 and 1000,
  because they are below the internal thresholds. The two internal pilot
  stacks (n = 100, 1000) report `false`, because they lie below the success
  thresholds (1.01 × I_100 and 48/5). Also valid:
  the n=20 stack without forces (exact simplex path); the harmonic 20-stack;
  a Zha et al. single-root witness (n=16); a two-root stack (P-Z 19-stack plus
  a block on the table); and the inverted 2-triangle.
* invalid: the inverted 3-triangle (unbalanced, Farkas certificate); the n=20
  stack with its principal block pushed out by 1e-6 (unbalanced); the same
  stack with stale forces (the forces name a contact that no longer exists);
  overlapping blocks; a block beyond the table edge; a block in the air; wrong
  n for the instance; an `n` field that does not match; JSON floats; broken
  JSON; a tampered certificate; a negative force.
* inconclusive: the n=1000 stack without forces (above the simplex size limit).
