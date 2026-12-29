# PC-13023 — Symmetric Treschev billiard

For every Diophantine rotation number ω of the reduced one-step collision map, does every ε > 0 admit C(ω, ε) such that |q₂ₙ| ≤ exp(ε n log n + C(ω, ε)n) for all n ≥ 1?

The proposed answer is yes. Identify the two impact neighborhoods by central symmetry in the billiard with perpendicular reflection axes. Use the outward normal angle t from the impact normal and normalize the even support function by q(0) = 1. Fix ω with |exp(2πikω) − 1| ≥ c |k|^(−τ) for every nonzero integer k and some c, τ > 0. Here ω refers to one reduced step, not the second iterate.

The manuscript gives a positive convergence radius for the formally linearizable support series and a convergent local conjugacy. In particular |q₂ₙ| ≤ exp(C(ω)n) for all n ≥ 1. Since n log n ≥ 0, the same constant works for every ε > 0.

The proof fixes the radial freedom at the symmetric endpoints of the midpoint coordinate. The resulting second-order vanishing controls the high powers in the angular average. After diagonal preconditioning, the averaged operator is invertible at the same radius; the inverse diagonal itself still costs radius. Two derivatives of the corrected average remove the resonances. A two-column frame then gives a quadratic error estimate, and formal uniqueness identifies the resulting germ.

The scale δ is chosen separately for each ω. Neither a uniform radius across frequencies nor analytic continuation around the entire boundary is claimed. This is a proposed full solution for expert review, not a formally verified proof.

Read the [proof](manuscript.txt) and [research summary](log.md). `trace/research.jsonl` contains seven timestamped input/output excerpts from 30 redacted research pairs. They include drafts, a failed test, its correction and exact substitutions. Paths and intervening lines are omitted. These are historical excerpts, not a complete session export or a runnable checker.

The argument builds on the two papers cited below. It uses the reduced generating function and the strategy of correcting the averaged action first from Wang and Zhang. Their Gevrey estimate leaves a fixed loss. Koval's bounded-partial-quotient estimate does not cover all Diophantine frequencies, and the generic divergence argument requiring a nonzero cubic coefficient does not apply to the even germ.

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-013023/); [Qun Wang and Ke Zhang](https://arxiv.org/abs/2211.03182), Lemma 2.2, Theorem 1.2 and Appendix A; [Illya Koval](https://arxiv.org/abs/2403.14448), Conjecture 1.1 and Theorems 1–3.
