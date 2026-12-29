# A quadratic-exponent gap floor for the spherical four-body Read–Rezayi parent

For [PC-90555](https://github.com/OpenRSI-Foundation/physics-commons/issues/4114), $3\mid N$, $N\ge6$, $F=2N/3-2$, I obtain
$$
\Delta_N\ \ge\ {N\choose4}\,2^{-NF-4N^2}N^{-44N}.
$$
The exponent improves from cubic in [4797, Eq. (1)](https://github.com/QingyunQian/OpenProblemHunter/blob/315ffc5bc2fca4b118a33361073dd27c57763fde/problems/PC-090554-PC-090555-PC-090559-spherical-gaps/README.md) to quadratic. This is not a size-independent bound. The upper spectral counts of [5417](https://github.com/OpenRSI-Foundation/physics-commons/issues/5417) address a different direction.

This extends the pair-peeling idea of my companion analysis of PC-90554. The new step is recovering a double collision from triple collisions. Using **all** spectator nodes in that Hermite interpolation cancels the long denominator products on the recursively propagated term, leaving only simple poles. The proof below is independent of the companion estimate.

## Peeling three slots

Write $n=3b$, $f=2b-2$. Use symmetric polynomials $P$ of individual degree at most $f$, with labelled coefficient sum norm $|P|_1$ and supremum $|P|_\infty$ on the unit polydisc. Let $T_n$ identify four variables, $\delta=|T_nP|_1$, and set $T_3=0$. For $n\ge6$ write
$$
D(t;y)=P(t,t,t,y),\qquad R(y)=[t^{3f}]D(t;y)
$$
where $y$ consists of $n-3$ spectators. Thus $R$ takes power $f$ from each of three slots. Delete from $R$ every monomial exceeding $f-2$ in any variable, obtaining $Q$ at the smaller flux. For a specified spectator, powers $f,f-1$ in $R$ come from powers $4f,4f-1$ of the common variable of $T_nP$, with respective factors $1,1/4$ by symmetry. Consequently
$$
 |R-Q|_1\le(n-3)\delta,\qquad |T_{n-3}Q|_1\le n\delta .
$$
Indeed restriction on four spectators commutes with extraction on the first three slots and does not increase coefficient sum.

## Reconstruction

Use circles $|z_i|=1+i/n^2$ for indices $1\le i\le n$, so distinct coordinates have separation at least $n^{-2}$. Put $a=z_1$ and let $x,u$ run over distinct ordered coordinates among $z_2,\ldots,z_n$; $y$ denotes the remaining coordinates. Define on these circles
$$
 LQ=\sum_{x\ne u} Q(y)\frac{a-u}{x-u}
 \prod_{s\in y}(a-s)(x-s)
 \left[1-\frac23(x-u)\sum_{s\in y}\frac1{u-s}\right].
$$
I claim pointwise there
$$
 |P-LQ|\le n^{20n}\delta,\qquad |LQ|\le 2^{9n}|Q|_\infty . \tag{1}
$$
No polynomial extension of $LQ$ is required.

Recall the Hermite formula on $m$ distinct nodes $U$ for degree below $2m$. At argument $w$ the contribution of node $u$ is
$$
 l_u(w)^2\big[(1-2(w-u)l'_u(u))B(u)+(w-u)B'(u)\big],
\qquad l_u(w)=\prod_{s\in U\setminus\{u\}}\frac{w-s}{u-s}.
$$
Matching values and derivatives proves the formula.

First, $3f=2(n-3)$, so $D(t;y)-R(y)\prod_{s\in y}(t-s)^2$ is reconstructed by this formula on $y$. Its data are quadruple values and $3/4$ of the common-variable derivative of the quadruple restriction, by symmetry. Their moduli are at most $3^n\delta$ and $4n3^n\delta$ since total degree is at most $nf$ and all node radii are at most $1+1/n$. For $|t-u|\le n^{-2}$ all differences from nodes are at most 3. The cardinal factors are bounded by $(3n^2)^n$ and $|l'_s(s)|\le n^3$. Replacing $R$ by $Q$ thus gives
$$
 |D(t;y)-Q(y)\prod_{s\in y}(t-s)^2|
 \le [n(3n^2)^{2n}(1+6n^3+12n)3^n+n27^n]\delta
 \le n^{8n}\delta .
$$
By Cauchy's estimate the derivative error at $u$ costs at most an additional factor $n^2$.

Second, for each fixed $x$ interpolate $B(w)=P(w,w,z_2,\ldots,\widehat x,\ldots,z_n)$ on all $n-2$ nodes other than $a,x$ (the hat omits that coordinate). Its degree $2f$ is below $2(n-2)$. At each such $u$ the data are $D(u;y)$ and $\frac23 D'(u;y)$. Substituting the leading product approximation, the Hermite contribution at $w=x$ becomes
$$
 Q(y)\prod_{s\in y}(x-s)^2
 \left[1-\frac23(x-u)\sum_{s\in y}(u-s)^{-1}\right].
$$
Indeed the derivative of the squared product contributes $4/3$ times the logarithmic sum, against $-2$ from the cardinal correction. The error summed over nodes is bounded by
$$
 n(3n^2)^{2n}(1+6n^3+3n^2)n^{8n}\delta\le n^{16n}\delta.
$$

Finally interpolate the first variable at the other $n-1$ coordinates, valid since $f<n-1$. The Lagrange factor for $x$ is $(a-u)/(x-u)$ times $\prod_{s\in y}(a-s)/(x-s)$. This gives exactly $LQ$, with error at most $n(3n^2)^n n^{16n}\delta\le n^{20n}\delta$. The coarse inequalities here use $n\ge6$ and $3n^2\le n^3$.

For the second part of (1), $|Q(y)|\le3^n|Q|_\infty$ by applying the exterior maximum principle to radial scaling of all arguments together, of degree at most $nf$. Therefore the multiplier is at most $3n^4(1+2n^3)27^n\le2^{9n}$ (use $9n^7\le 2^{4n}$ for $n\ge6$).

## Induction and physical norm

Take the [Read–Rezayi](https://arxiv.org/abs/cond-mat/9809384) polynomial $G_n$ given by $6^{-b}$ times the sum over ordered partitions into three groups of size $b$ of the product of the three squared Vandermondes. It is nonzero at distinct real coordinates, $G_3=1$, and $T_nG_n=0$. At a triple coincidence the three slots must enter different groups, with six choices, so the peeled polynomial is exactly $G_{n-3}$. Thus (1) gives $LG_{n-3}=G_n$ on the circles.

I claim there is a scalar $c$ with
$$
 |P-cG_n|_\infty\le A_n\delta,\qquad A_n=2^{2n^2}n^{22n}.
$$
The base $n=3$ is constant. Apply induction to $Q$, then (1) to the error $Q-cG_{n-3}$ for the lift, and bound $P-LQ$ separately. The larger circles control the unit polydisc by the maximum principle applied to the polynomial $P-cG_n$. The required constant is at most
$$
 n^{20n}+2^{9n}n A_{n-3}\le A_n
$$
since the second term divided by $A_n$ is at most $2^{18-3n}n^{-65}$. This proves uniqueness of the kernel as well.

In the spin chart of 4797 the orthonormal monomials are $\sqrt{\binom fj}z^j$. With degree $4f$ for the merged variable, $T_n^\dagger T_n$ on labelled slots is the maximal-spin projector on the first four: each row of fixed total index $m$ has coefficients $\sqrt{\prod_i\binom f{j_i}/\binom{4f}m}$, the normalized lowering of the highest vector. Hence the energy on symmetric states is $\binom n4\|T_nP\|^2$. The physical norm is at most the unweighted coefficient Euclidean norm, which by torus Parseval is at most the unit-polydisc supremum. For a physical unit vector orthogonal to $G_n$ this gives
$$
 1\le\|P-cG_n\|\le A_n |T_nP|_1
 \le A_n 2^{nf/2}\|T_nP\|.
$$
The last step uses Cauchy–Schwarz with product binomial weights summing to $2^{4f+(n-4)f}$. Squaring proves the claimed bound with no division by the number of quartets.
