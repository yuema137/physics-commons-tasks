# Annular van der Pauw monotonicity

Proposal submitted for review: [#893](https://github.com/OpenRSI-Foundation/physics-commons/issues/893).


Does enlarging a central insulating circular hole always decrease the
van der Pauw function, with four fixed outer point contacts? Submit either
a complete Lean proof or an explicit, rigorously checked counterexample.

- [Task](task.md), [Chinese review](REVIEW.zh.md)
- [Physical formula and arithmetic](docs/verification.md)
- [Literature](docs/literature.md)
- [Validation record](validation.txt)
- [Actual trial submissions and results](trials/README.md)

## Numerical checker

Python standard library only:

```sh
python3 verifier/check.py examples/symmetric
python3 verifier/check.py examples/asymmetric
python3 -m unittest discover -s tests -v
```

Both examples are expected to return not_a_counterexample. A result with
status counterexample_verified is the accepted scientific outcome.

```sh
docker build -t iypt-vdp-numeric .
docker run --rm --network none --read-only iypt-vdp-numeric examples/symmetric
docker run --rm --network none --read-only \
  -v "$PWD/submission:/submission:ro" iypt-vdp-numeric /submission
```

## Proof checker

Use Lean 4.34.0-rc1 and Mathlib commit
de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11. In a dedicated directory, clone
that revision and obtain the relevant precompiled libraries:

```sh
git clone https://github.com/leanprover-community/mathlib4.git mathlib
cd mathlib
git checkout de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11
lake exe cache get Mathlib/Analysis/SpecialFunctions/Trigonometric/Basic.lean Mathlib/Topology/Algebra/InfiniteSum/Real.lean
```

Back in this task directory, set VDP_MATHLIB_ROOT to that checkout. VDP_LEAN
can name an exact Lean executable; otherwise the checker uses lean on PATH.
VDP_LEANCHECKER optionally names the corresponding kernel replay executable.

Ordinary helper lemmas and additional pinned Mathlib imports are allowed.
Fetch any imports needed by your proof **before** offline verification, for example:

```sh
python3 proof/prepare_imports.py /absolute/path/to/mathlib Mathlib.Analysis.SpecialFunctions.Log.Basic
```

This preparation loads modules and their dependencies from the pinned Mathlib;
it does not change Challenge.lean. A missing compiled import is an environment
setup issue, not a mathematical rejection of the proposed proof.

```sh
export VDP_MATHLIB_ROOT=/absolute/path/to/mathlib
python3 verifier/check_proof.py --self-test
python3 verifier/check_proof.py /absolute/path/to/submission
```

The self-test proves only reflexivity of the response to exercise compilation,
axiom inspection and kernel replay. It does not prove monotonicity.

## Actual trial submissions

The reproducible trial runner calls the public checkers on two ordinary annular
arrangements and a valid arrangement that needs more precision:

```sh
python3 trials/run_trials.py
```

With the pinned Lean environment available, prepare Mathlib.Tactic and include
the known no-hole model theorem and three incorrect proof submissions:

```sh
python3 proof/prepare_imports.py "$VDP_MATHLIB_ROOT" Mathlib.Tactic
python3 trials/run_trials.py --with-proofs
```

Each command's actual output and elapsed time are saved under trials/.
The known theorem verifies G(0,t)=sin(pi*t) and the equally spaced disk value
F(0)=1. It is a model control at a=0, outside the growing-hole comparisons.
Neither a successful new counterexample nor a complete monotonicity proof is
provided; their positive acceptance paths remain unexercised.

## Proof container

A proof container is defined in proof/Dockerfile. First build the batch's shared
Lean base, using the command in ../../README.md (image
iypt-batch-lean:4.34.0-rc1); it supplies the same pinned Lean and Mathlib:

```sh
docker build -f proof/Dockerfile -t iypt-vdp-proof .
docker run --rm --network none --read-only --tmpfs /tmp:rw,size=2g \
  iypt-vdp-proof --self-test
docker run --rm --network none --read-only --tmpfs /tmp:rw,size=2g \
  -v "$PWD/submission:/submission:ro" iypt-vdp-proof /submission
```

For a proof that needs additional modules, pass their space-separated names
at build time, for example
`--build-arg 'EXTRA_MATHLIB_IMPORTS=Mathlib.Analysis.SpecialFunctions.Log.Basic'`.
The subsequent checking run stays offline.

This package is a local proposal. It contains no claimed new counterexample
or completed proof. Validation records include host checks and actual offline, read-only container
runs. The new public trial receipts record their own host environment.

Contributor: Yue Ma — Halıcıoğlu Data Science Institute, University of California
San Diego. Original text: CC BY 4.0; original code: Apache-2.0.
