# PC-12476 — A quartic counterexample

Take n = 4 and the oval near the circle given by x² + y² = 1 − εy⁴. There is a δ > 0 and an at most countable set S in (−δ, 0) such that, for each ε in (−δ, 0) outside S, fixed before q tends to infinity through the even integers, the relation

M_ε(q) = |A(q)| q⁻³ exp(−qD) (1 + o(1))

fails for every real D and every bounded A with positive limsup of |A| along the even integers. This includes any nontrivial constant, periodic or continuously quasiperiodic amplitude on the allowed sequence. In particular, allowing a shape-dependent shift in the exponential rate cannot restore the formula.

Here M is the supremum over real phase for rotation 1/q, with the qℤ modes removed from the side-angle corrections. The lift is truncated immediately before the first actual nonzero resonant obstruction. Only on q = 4ℓ with ℓ an odd prime does the argument need to pin down the truncation order m = ℓ − 1.

This is a proposed full disproof of the specified law, subject to expert review. It gives neither a matching lower bound at every even period nor a claim for every small negative ε. If persistence never fails at a period, the manuscript uses the convergent projected lift there, with zero residual. The proof was generated and reviewed by AI, not formally verified.

Read [the manuscript](manuscript.txt) in order. R1–R4 locate the first contact, separate the projected and filtered equations, transfer coefficients and test nonvanishing. R5 fixes the obstruction on a prime subsequence. R6 compares real and displaced estimates at fixed parameter. No numerical fit or checking program is required.

[QingyunQian](https://github.com/OpenRSI-Foundation/physics-commons/issues/11022) already proposed a negative answer. The [review](https://github.com/OpenRSI-Foundation/physics-commons/issues/11022#issuecomment-8161917887) found that the profile required in Proposition 3.2 is unbounded. I do not use that estimate or claim priority for the negative direction. The proof below locates an earlier complex parameter singularity and estimates the actual Taylor truncation.

[Y. Sultan Abylkairov's related upper bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/7883) allows a change of exponential base. [vexpaer's finite-order result](https://github.com/OpenRSI-Foundation/physics-commons/issues/8418) concerns different tables and fixed periods. Neither decides the proposed prefactor.

[Problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-012476/); [Koudjinan and Ramírez-Ros, Theorem 2 and §6.3](https://arxiv.org/abs/2503.07488); the three submissions and review linked above. Theorem 2 gives a persistence bound at fixed period, not a uniform equivalent at fixed ε.

See [the research summary](log.md). `trace/research.jsonl` contains ten timestamped tool input/output excerpts selected from 76 redacted pairs. They include discovery steps, a failed import and an alternative check. Paths are normalized. This is not a complete session export or a runnable verification script.
