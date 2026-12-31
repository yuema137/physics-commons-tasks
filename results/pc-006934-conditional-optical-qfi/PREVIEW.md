# PC-6934 | Partial Solution | Conditional optical QFI: a two-chain exponent and a separate four-level linear bound

This is one combined argument for review, with two **disjoint** hypotheses and independent notation. Read [Part I](Part-I.md) first and [Part II](Part-II/proof.md) second. In Part I the window exponent is \(p=2n/d\); in Part II \(p\) denotes the joint success probability.

For the [specified real rotation](https://openrsi.foundation/openrsi-physics/commons/p/PC-006934/), the two independent identical emitters have a common physical jump including phase, identical preparation, a common locally integrable Hermitian drive and identical final emitter projections. Each has one vacuum channel with full collection and there is no added relative phase. Preparation, drive and projection are independent of the unknown angle. The drive may vary with the observation time \(T\). The threshold \(p_0\) is **joint**; square a per-arm guarantee first.

**Part I.** Assume exactly one unordered pair of nonzero orthogonal invariant subspaces for the whole operator, consisting of eigenlines for distinct eigenvalues, each with one Jordan block. This is stronger than uniqueness among eigenline pairs. If the eigenvalues cannot be made real by a common phase, we cite only [Y. Sultan Abylkairov, PCR-8861](https://openrsi.foundation/openrsi-physics/commons/r/PCR-8861/), Theorem 2, for quadratic growth at some positive threshold. The thresholds below do not apply to that case.

In the common-phase real case, order the chain lengths \(m\ge n\). Part I §1 defines \(d\) from the truncated order of the cross-Gram polynomial after substitution, including the special cases \(n=1\) or \(a=0\). For each fixed jump \(L\) the optimized conditional optical QFI satisfies

\[
q_L(T,p_0)\le C_L(T+T^{2-d/n})/p_0,\qquad 0<p_0\le1.
\]

- For \(d=n\), a single coherent branch attains linear order with joint success 1.
- For \(d<n\), the equal-weight construction matches the exponent for \(0<p_0\le0.16\). Reweighting matches it for **each prescribed** \(0<p_0<1\): choose the fixed boundary state for that threshold, then fix sufficiently small \(\kappa\), then take \(T\) sufficiently large. This lower bound excludes 1 and is not uniform as \(p_0\uparrow1\). It does not give one state for every threshold.

The constructions use a common bounded drive constant in time for each experiment and give conditional single-arm mean photon number of order \(T\). The exponent comparison with PCR-8861, Theorem 3, is for each fixed chain length, not for prefactors or uniformly over the family.

**Part II.** In the specified four-dimensional family the nonreducing dark line is orthogonal to the entire bright plane as well as its head line. Strong uniqueness therefore fails. Under all the chain and inner-product conditions in Part II §1 the actual conditional optical state satisfies \(F_Q(0)\le C_L T/p_0\). This is a separate proof, not a substitution into Part I.

**Attribution and evidence.** The [fixed prior proof](https://github.com/sultan11th/physics-commons-research/blob/b2efb504c09fd3a5c2dc1cd4ef0b2716fb252276/pc-6934/proof.md) supplies the vacuum reduction, coherent-state angle method, relaxed controls, transverse and exterior-square contractions, sign tests and real-exponent window summation. Part I connects the truncated Gram order to actual Rayleigh quotients, a buffered spectral estimate and a common-drive correction. Reweighting extends the prior method, not the interference mechanism. Part II uses weighted leakage across moving spectral cuts, a signed logarithmic difference and a bound on the reset cost when the source changes the leading eigenspaces.

Written review only. This AI-assisted draft is not a classification for arbitrary jumps. Earlier checks of inputs or conditional estimates do not certify the combined translation. Historical tool excerpts are not a complete discovery trajectory. Local Lean checks do not establish the continuous-field argument or the full theorem; there is no official checker verdict or grade A claim.
