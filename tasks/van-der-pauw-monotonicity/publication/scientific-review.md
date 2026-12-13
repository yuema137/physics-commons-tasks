# Van der Pauw monotonicity: independent scientific review

**Result:** No confirmed scientific defect in the reviewed response formula,
numerical acceptance test or Lean statement. Both planned review directions are
complete, including independent kernel execution. No solution of the conjecture
was sought or claimed.

## Scope and attack directions

1. A wrong Green-function coefficient, voltage sign, contact order or hole
   parameter could turn the task into a different monotonicity problem. Stop
   after independently deriving the annular response and checking its disk limit,
   positive four-terminal resistances and asymmetric controls against the checker.
2. An invalid tail/rounding bound or an unchecked proof axiom could accept a false
   counterexample or proof. Stop after independent exact and high-precision
   enclosure controls, budget-exhaustion controls and compiled false-proof/kernel
   controls. This is a scientific check, not an adversarial sandbox audit.

## Physical and mathematical correspondence

For the insulating annulus, separation of variables gives the radial mode
`r^m+a^(2m)r^(-m)`. Normalizing its outer normal derivative gives the boundary
Fourier coefficient `(1+a^(2m))/(m*(1-a^(2m)))`. A point source and sink therefore
produce the difference of two such kernels, with potential scale `I*Rs/pi`.
Taking `V3-V2` for current `0->1`, and `V0-V3` for current `1->2`, reproduces
both product ratios in the task. The contact convention agrees with equations
(1)–(2) of [Ausserlechner (2022)](https://doi.org/10.4236/jamp.2022.103066)
and the source/sink convention of
[Szymański et al. (2013)](https://arxiv.org/pdf/1301.1625).

The positive product is correctly indexed from `n=1`, with `q=a^2`, and the
angle-independent normalization cancels in each ratio. Quarter-spaced contacts
give `R1=R2=Rs*ln(2)/pi` in the disk limit. The universal Lean target uses the
same product and quantifies over all real ordered contact locations and
`0<a1<a2<1`; it does not assume monotonicity. The analytic identification with
the conduction problem is the explicit mathematical derivation in the task's
verification note; that derivation is not itself a Lean theorem.

The 2022 paper's Figure 9 and conclusion explicitly leave this monotonicity
question unproved, distinct from the established envelope inequalities. This
review checked that attribution, not an exhaustive search of all later work.

## Executed numerical controls

`independent_checks.py` evaluates the four-terminal voltages using a separate
180-digit Fourier/log Neumann kernel, not the checker's product. All 18 controls
were enclosed, spanning six hole radii and three contact layouts, including
closely spaced contacts. Both transfer resistances were positive.

For quarter-spaced contacts, all trigonometric factors cancel and

`F = 1 / [prod_n (1+q^n)^2/(1+q^(2n))]^2`.

This permits a second, independently exact rational calculation. The checker's
256-bit intervals contained the full independently bounded result at four
radii. The omitted product lies between `1` and `1/(1-B)` with
`B=2*q^(N+1)/(1-q)`; this is a genuine tail enclosure, not a convergence test.
Another 42 high-precision sine/cosine controls passed. These numerical checks
support the implementation; directed integer arithmetic and the mathematical
tail estimate are the basis of counterexample acceptance.

For example, the independent quarter-contact calculation changes from
`F=0.960784314494425...` at `a=0.1` to `F=0.336780800982019...` at `a=0.5`;
these are monotone controls and correctly cannot certify an increasing pair.

All 12 current package unit tests passed, including the author's new independent
exact-Fraction Taylor oracle, cyclic relabeling and insufficient-budget cases.

Evidence: [`independent-checks.json`](independent-checks.json),
[`unit-test-replay.txt`](unit-test-replay.txt).

## Proof-path execution

The independent script `proof_controls.py` submits four invalid proof files:
`sorry`, an assumed target axiom, elimination from an assumed false axiom, and a
theorem of the wrong type. It also runs the checker infrastructure control,
which proves response reflexivity and replays the frozen definitions and audit
module. Its final execution record is `proof-controls.json`.

All four invalid files were rejected: the two assumed axioms and `sorry` failed
the axiom audit, and the wrong target failed the fixed wrapper's type check.
The independent infrastructure control passed with genuine `leanchecker`
replay of `Challenge` and `Audit`. Its permitted axiom list was only `propext`,
`Classical.choice`, `Quot.sound`; the result explicitly has
`conjecture_resolved:false`. This execution used Lean 4.34.0-rc1 and Mathlib
commit `de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11`.

Evidence: [`proof-controls.json`](proof-controls.json) and the four source
fixtures under [`proof-fixtures/`](proof-fixtures/). Source hashes are in
[`reviewed-files.json`](reviewed-files.json).

## Conclusion and limits

The two planned directions did not establish a scientific false positive or
false negative. Resource-limited cases can be inconclusive, as the stated
interface permits. The included monotone examples reject as counterexamples;
they and the proof infrastructure control do not settle the conjecture.

Reproduce from repository root:

```sh
python3 research/iypt-batch/red-team/van-der-pauw-monotonicity/independent_checks.py
python3 research/iypt-batch/red-team/van-der-pauw-monotonicity/proof_controls.py
```

The temporary interpreter and Mathlib locations are this review's environment;
the task README gives portable pinned-environment setup.

Publication note: interpreter paths in the historical reproduction commands were normalized. This review describes its original snapshot; the current package subsequently added a denominator-underflow regression, reaching 13 unit tests. Current trial outcomes are recorded separately.
