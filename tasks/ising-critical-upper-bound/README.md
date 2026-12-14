Proposal submitted for review: [#902](https://github.com/OpenRSI-Foundation/physics-commons/issues/902).

# Universal temperature curve for periodic planar Ising networks

Read [task.md](task.md) for the precise prove-or-refute question. An author solution
was found during preparation and will be submitted separately after the task
receives a platform identifier; its availability is disclosed in the proposal.

Python standard-library checker:

```sh
python3 verifier/check.py examples
python3 trials/run_trials.py
```

The square control is below the curve; the triangular lattice at q=6 is an
exact saturation control. Neither is a counterexample.

The Lean route uses Lean4.34.0-rc1 and Mathlib
`de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11`. Its exact frozen statement is in
`proof/Challenge.lean`. The accepted square model control proves admissibility,
not the universal bound. See [the model and physical reduction](docs/model.md).

From this task directory, build the shared pinned base and replay offline:

```sh
docker build -f ../../container/Dockerfile.lean -t iypt-batch-lean:4.34.0-rc1 ../..
docker build -f proof/Dockerfile -t ising-upper-proof .
docker run --rm --network none --read-only --cpus 2 --memory 4g \
  --tmpfs /tmp:rw,size=2g ising-upper-proof --self-test
```

For host checking, set ISING_MATHLIB_ROOT to the pinned Mathlib checkout. Prepare
additional Mathlib imports before offline checking using `proof/prepare_imports.py`.
Run `python3 trials/run_trials.py --with-proofs` for numerical controls, the square
model proof and four incorrect proof submissions. Local helper Lean sources are
allowed; compiled task/helper modules are independently replayed with leanchecker.

Only propext, Classical.choice and Quot.sound are permitted foundational axioms.
The task makes no claim that the published thermodynamic and topological reductions
have themselves been formalized in this package. The numerical checker uses the
same exact signed polynomial and a proved infinite-limit remainder bound.

Contributor: Yue Ma, Halıcıoğlu Data Science Institute, University of California
San Diego. Text CC BY4.0; code Apache-2.0. No solution is included in this task-only
publication package. Public replay receipts and selected preparation notes are
retained; these are not a full exported agent trajectory.
