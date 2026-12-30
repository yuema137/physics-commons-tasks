# PC-1657 · r351 · partial result

**English translation.** Read [proof.md](proof.md) against the [redacted Chinese original](original-zh.txt), which controls the mathematical wording. See [sources](SOURCES.md) and the [retrospective log](log.md).

On the whole real line, for two physical conservation variables and two linearly degenerate characteristic fields, the proof gives an all-time $L^1$ error at most $Cr^{1/14}$. Fix a smooth locally strictly hyperbolic system, one smooth compatible entropy pair with positive definite entropy Hessian at zero, positive T, R and M and the standard small-BV integrable semigroup domain. The estimate requires the complete hypotheses in the Statement, including all slices, all time strips, both conservation rows and the single one-sided entropy bound. No extra support condition on the exact initial data is imposed.

This allows both contact speeds to depend on the other coordinate. It does not improve the exponent in the one-way density-driven class. It does not cover genuinely nonlinear fields, more than two fields or mere strict convexity with degenerate Hessian at zero. No assertion of optimality is made.

## Reading and version map

The attribution header on line 1 is replaced. Lines 2–143 retain the original Chinese bytes and numbering. The English version makes the quantile convention, the coordinate sums and the semigroup estimate explicit. The theorem statement is unchanged.

| Chinese lines | English location | Check |
|---|---|---|
| 2–16 | Statement | All $0<r\le1$, initial mismatch, time modulus, support, small TV, all strip endpoints and tests, entropy direction and constant dependence. |
| 18–27 | §1 | Local coordinates, speed separation and exact propagation of separated contacts. |
| 29–39 | §2 | Variation quantiles, common sample points and preservation of same-family order. |
| 41–59 | §3 | At line 52 fix $w=W_i$ and differentiate in $z$; the reference state is fixed. The transverse speed is denoted by $\tau$. |
| 61–74 | §4 | Moving kernel estimates on each segment prefix; the time derivative acts on an integral, not on V. |
| 76–84 | §5 | Separation, exchanges and restart count for comparison labels only. |
| 86–99 | §6 | Nonnegative entropy test, signed conservation tests and weighting by jump strength. |
| 101–111 | §7 | Soft and hard comparisons and additive costs at a common time slice. |
| 113–122 | §8 | Barycenter speed error and semigroup pullback to any terminal time. |
| 124–128 | §9 | Balance gives energy order $r^{1/7}$ before the square root. |
| 130–134 | §9, example | Transverse dependence in both directions; no straight-contact requirement. |
| 136–143 | Sources | The English references add review 2597 and explicit strip and convexity anchors. |

## Reproduction

Run `shasum -a 256 -c SHA256SUMS` here. No external numerical data are needed. To check the rate substitute $m=\lceil r^{-1/14}\rceil$, $a=r^{5/14}$, $N=O(m)$ and $K=O(m^2)$ into (4). The five powers are $1/7,1/7,1/7,9/14,3/2$. Use the all-time comparison in §8, not a terminal-only estimate. Optional [independent checks](review/README.md) are not an official verdict.
