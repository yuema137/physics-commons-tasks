# More than five stable metronome clusters

Proposal submitted for review: [#891](https://github.com/OpenRSI-Foundation/physics-commons/issues/891).


Local Physics Commons task draft, inspired by IYPT 2017 problem 16.
The task asks whether more than five stable periodic clusters can occur beyond
the complete antiphase-pair family. Population size and shared positive physical
parameters are free; the full published nonlinear pendulum/beam model and its
hysteretic escapement are retained. The question and exact result are in [task.md](task.md)
and [lean/Definitions.lean](lean/Definitions.lean).

The numerical tools preserve the full model, but only the Lean checker can
accept a research answer. The research question remains open; the proposal has been submitted for review.

## Run

Build the shared pinned Lean container base using the instructions in
`../../container/`, then from this directory:

```sh
docker build -t iypt-metronome-clusters .
docker run --rm --network none -v /absolute/submission:/submission:ro \
  iypt-metronome-clusters /submission
```

With a local pinned Mathlib installation:

```sh
export IYPT_MATHLIB_ROOT=/absolute/path/to/mathlib
python3 tools/check_environment.py
python3 -m unittest discover -s tests -v
python3 verifier/check.py examples/false-proof
python3 verifier/check.py examples/sorry
```

The two example submissions must be rejected. A theorem of `True` is not the
research theorem; an unfinished proof is not a proof. The environment control
compiles and replays genuine known model lemmas without claiming the target.

The shared base preloads the dependencies of trigonometric functions, real
infinite sums, derivatives and `Mathlib.Tactic`. It contains the full pinned
Mathlib source, but not every compiled Mathlib module. If a proof imports an
additional module, cache that immutable module before offline checking:

```sh
python3 tools/preload_mathlib.py Mathlib/Analysis/ODE/PicardLindelof.lean
```

Or build an extended runtime, keeping the same pinned Mathlib revision:

```sh
docker build --build-arg CACHE_MODULES="Mathlib/Analysis/ODE/PicardLindelof.lean" \
  -t iypt-metronome-clusters .
```

The cache step needs network access during preparation. The proof checker
itself runs offline and never changes the definitions or library revision.

Optional numerical exploration:

```sh
python3 tools/simulate.py examples/in-phase/seed.json --duration 40 --output diagnostic.json
```

This produces floating-point trajectories and return residuals. The result is
explicitly labelled uncertified and is never fed to the proof checker.

## Files

- [REVIEW.zh.md](REVIEW.zh.md): Chinese review of the proposed question.
- [docs/verification.md](docs/verification.md): exact definitions and checking.
- [docs/literature.md](docs/literature.md): sources and scope of the question.
- [validation-controls.json](validation-controls.json): compiled model controls.
- [validation-false-proof.json](validation-false-proof.json): wrong-goal rejection.
- [validation-sorry.json](validation-sorry.json): incomplete-proof rejection.

Original text is CC BY 4.0; original code is Apache-2.0. See NOTICE. Proposer:
Yue Ma, Halıcıoğlu Data Science Institute, University of California San Diego.

## Read and try the task

[task.md](task.md) starts from the physical setup and explains what counts as a
cluster, a repeating motion and attraction after a small disturbance.
[REVIEW.zh.md](REVIEW.zh.md) gives the same research question in plain Chinese.
For concrete trial submissions, run `python3 trials/run.py` after preparing
the pinned proof environment; [trials/README.md](trials/README.md) explains each
case. The positive control checks known model theorems. Acceptance of a complete
answer to the research question remains untested because none is supplied.
