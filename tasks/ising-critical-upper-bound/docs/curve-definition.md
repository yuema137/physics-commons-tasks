# Exact candidate upper curve and a certified evaluator

Original documentation: CC BY 4.0, Yue Ma (2026). See [NOTICE](../NOTICE).

This file defines the curve proposed by Joseph, Walsh and Boettcher, rather
than interpolating the paper's rounded numerical table. It describes a rigorous
numerical evaluator, not a proof that the curve bounds all planar networks.

## The paper's definition

Put

\[
g(t)=\frac{2t}{1+t+\sqrt{1+6t-7t^2}},\qquad
h(t)=\frac{t(1+t)}{1-t+2t^2},\qquad A=\frac2{\log2}.
\]

The two maps are inverses on \((0,1)\). Let \(t_\triangle=2-\sqrt3\), and

\[
\kappa(t)=\lim_{n\to\infty}\left(\frac1{g^n(t)}-2n+2\log n\right),
\qquad
K_\triangle=A\log6-\kappa(t_\triangle)-2\log\log2.
\]

The limit defining \(\kappa\) can start at \(n=1\); there is no evaluation of
\(\log0\). The paper's exact definitions are equations (76) and (84), not the
rounded value \(K_\triangle\approx1.024\).

For \(q\ge6\), the proposed critical weight and dimensionless temperature are

\[
t^*(q)=\lim_{n\to\infty}h^n\!\left(
[A\log(2^nq)-2\log\log(2^nq)-K_\triangle]^{-1}
\right),\qquad
\theta^*(q)=\frac1{\operatorname{artanh}t^*(q)}.
\]

These are equations (13), (14) and (93). A finite number of undefined or
nonphysical early seed values does not enter the tail limit. The counterexample
comparison must use this curve, not an arbitrary extension of its values at
\(q=6\cdot2^k\).

Primary source: [arXiv:2605.10017v2](https://arxiv.org/html/2605.10017v2),
sections II, VII, VIII and appendix F. The source states the proposed universal
bound as a conjecture. Existing exact formulas for particular constructed
networks do not prove that conjecture.

## A reciprocal representation with an explicit error bound

This section supplies the evaluator's error estimate. It is a mathematical
derivation for this task, rather than an assumption about a numerical fit.

Define

\[
Y_0=2+\sqrt3,\qquad
F(y)=\frac{y+1+\sqrt{y^2+6y-7}}2,\qquad
Y_{n+1}=F(Y_n),\qquad
\eta(y)=y-2+\frac4{y+1}.
\]

Thus \(Y_n=1/g^n(t_\triangle)\), and \(\eta(F(y))=y\) for \(y>1\).
For \(q\ge6\), put

\[
C=\frac2{\log2}\log\frac q6\ge0,\qquad
b_n=\eta^n(Y_n+C).
\]

The paper's asymptotic constant definition gives

\[
Y_n=2n-2\log n+\kappa(t_\triangle)+o(1).
\]

Substitution of the exact \(K_\triangle\) shows that the reciprocal of the
paper's seed differs from \(Y_n+C\) by a quantity tending to zero. More explicitly,
if

\[
Z_n=A\log(2^nq)-2\log\log(2^nq)-K_\triangle,
\]

then

\[
Z_n-Y_n=C-2\log\left(1+\frac{\log q}{n\log2}\right)+o(1)\longrightarrow C.
\]

On \([1,\infty)\), \(\eta\) maps into \([1,\infty)\), is increasing and has
\(0\le\eta'(y)<1\). Consequently every iterate is 1-Lipschitz on that interval.
All seeds above exceed one for sufficiently large \(n\). Therefore the limits
of \(\eta^n(Z_n)\) and \(b_n\) agree if either exists. The following estimate
also proves existence for \(b_n\):

\[
\begin{aligned}
\eta(Y_{n+1}+C)-(Y_n+C)
&=-\frac{4C}{(Y_{n+1}+1)(Y_{n+1}+C+1)},\\
0\le b_n-b_{n+1}
&\le\frac{4C}{(Y_{n+1}+1)^2}.
\end{aligned}
\]

Here the first equality is exact; the second uses monotonicity and the
1-Lipschitz property of \(\eta^n\). Since \(Y_0>2\), direct squaring gives
\(F(y)-y\ge1\) throughout this sequence. Hence \(Y_{n+j}\ge Y_n+j\), and

\[
0\le b_n-\lim_{k\to\infty}b_k
\le4C\sum_{j=1}^\infty\frac1{(Y_n+j+1)^2}
\le\frac{4C}{Y_n+1}.
\]

The last inequality follows by integrating the decreasing function
\((Y_n+1+x)^{-2}\) from zero to infinity. Also \(b_n\ge Y_0\), because
\(Y_n+C\ge Y_n\) and \(\eta^n(Y_n)=Y_0\). We have the certified enclosure

\[
\boxed{\quad
\frac1{t^*(q)}\in
\left[\max\left(Y_0,b_n-\frac{4C}{Y_n+1}\right),\ b_n\right].\quad}
\]

This bound is valid at every nonnegative integer \(n\). It becomes narrower as
computation increases, up to interval rounding. No unspecified big-O constant
is used as a numerical error estimate.

At \(q=6\cdot2^k\), the source's recurrence gives the simpler exact expression

\[
\frac1{t^*(q)}=F^k(2+\sqrt3).
\]

The implementation uses this shortcut. In particular it resolves equality with
the triangular, Laves-Star and Compass-Rose controls to the requested arithmetic
precision. General integer \(q\) is supported by the limit bound above.

## Implemented arithmetic and resource limits

[`../ising_curve.py`](../verifier/ising_curve.py) uses Python integers and `Fraction`.
Every interval operation rounds outward to a grid of denominator \(2^{\text{bits}}\).
Square-root endpoints come from integer square roots. Logarithms use binary
range reduction followed by

\[
\log r=2\sum_{j=0}^{m-1}\frac{z^{2j+1}}{2j+1}+R_m,
\quad z=\frac{r-1}{r+1},\quad 1\le r\le2,
\quad 0\le R_m\le\frac{2z^{2m+1}}{(2m+1)(1-z^2)}.
\]

Negative logarithms are computed by inversion. The range-reduction multiple of
\(\log2\) is itself an enclosing interval. Finally
\(\theta(y)=2/\log((y+1)/(y-1))\) is increasing for \(y>1\), so it is evaluated
at the two reciprocal-weight endpoints in the appropriate direction.

`curve_interval(q, iterations=4096, bits=192)` returns exact rational endpoints.
The integer interface permits \(q\ge6\), at most 16384 bits; arithmetic precision
64–4096 bits; and 1–1000000 iterations. These are finite arithmetic budgets.
The general-q tail decreases only as \(1/n\); a very small proposed violation
may remain inconclusive within this implementation's budget. An overlapping
interval is never accepted as a counterexample and never proves the conjecture.

A CLI example is:

```sh
python3 research/iypt-batch-2/support/ising_curve.py 9 --iterations 4096
```

For readability, the certified interval at \(q=9\) is approximately
\([4.422885615938264,4.423467431492138]\). Those displayed decimals are not the
endpoints used for comparison; the JSON contains exact fractions. At \(q=12\),
the exact-recurrence path encloses a temperature approximately
\(5.007049690542645\).

## Numerical value of \(K_\triangle\) (revision 3)

The exact constant of Eqs. (76) and (84) of arXiv:2605.10017v2 is

\[
\kappa(t_\triangle)=4.879312689440603\ldots,\qquad
K_\triangle=\frac{2\log6}{\log2}+2\log\frac1{\log2}-\kappa(t_\triangle)=1.0236381531650381\ldots
\]

computed from \(Y_n=F^n(2+\sqrt3)\) with the corrected estimator
\((Y_n-2n+2\log n-2\log n/n)/(1-1/n)\), which follows from
\(Y_n=2n-2\log n+\kappa+(2\log n-\kappa)/n+O(\log^2n/n^2)\); estimates at
\(n=10^3,\dots,4\cdot10^5\) agree to ten digits. Two other values are in circulation and are **not**
the curve: the rounded \(K_\triangle=1.024\) of Eq. (93) gives
\(\theta^*(6)\approx3.640723<4/\log3=3.640957\) and \(\theta^*(12)\approx5.006791<\theta_{\rm Laves\text{-}Star}=5.007050\),
so the triangular and Laves-Star lattices would themselves exceed it; the value
\(K_\triangle\approx1.0233\) quoted in some 2026 preprints gives \(\theta^*(6)\approx3.641175>4/\log3\).
The evaluator never uses a decimal \(K_\triangle\): the reciprocal representation above is
algebraically equivalent to the exact constant, and `trials/test_exact_curve.py` checks
\(\theta^*(6)=4/\log3\), \(\theta^*(12)=\theta_{\rm Laves\text{-}Star}\) and separation from both rounded curves.
