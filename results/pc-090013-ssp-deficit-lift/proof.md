# A deficit-resolved moment lift for nonlinear SSPRK(17,4)

**Claim (part b).** The supremum of the nonlinear absolute monotonicity radii of real explicit seventeen-stage Runge--Kutta tableaux of classical order four satisfies
\[
 C^*_{17,4}<5937/500=11.874.
\]
This improves the upper endpoint \(95/8\) by \(1/1000\). It neither identifies an optimizer nor improves the lower bound.

The path identities, conditional deficit formulation, branching and local envelopes build on [311](https://github.com/OpenRSI-Foundation/physics-commons/issues/311), [396](https://github.com/OpenRSI-Foundation/physics-commons/issues/396) and especially [Zhang and Cui's proof](https://github.com/DelicateNorman/pc-90013/blob/8c658a1835098a9bd896fc1fd4400e9d4add422a/proof.md). We credit Ren Asagiri for joint path deficits, monotone branching, local cuts and integer certification based on Zhang and Cui's account in [1508](https://github.com/OpenRSI-Foundation/physics-commons/issues/1508), not on direct inspection of Asagiri's original work. Here we normalize by the probability of the full path and lift the first two powers of the conditional mean deficit **separately on each lower-deficit atom of the zero upper-deficit group**. In particular the linear conservation law for these second powers couples the variance and the mixed moment. No previous certificate or numerical optimum is an input.

## Reduction to one radius

Use [the problem's eight order equations](https://github.com/OpenRSI-Foundation/physics-commons/issues/290). Index stages from 0 through 16, append the output as row 17 to the tableau, and append a zero column to form \(B\). At a feasible positive radius \(r\), the four absolute monotonicity inequalities are precisely nonnegativity and row sums at most one for
\(P=rB(I+rB)^{-1}\), since \(I-P=(I+rB)^{-1}\).
Strict triangularity gives \(rB=P+\cdots+P^{17}\). At \(tr\), \(0<t\le1\), the new matrix is \(\sum_{j=1}^{17}t(1-t)^{j-1}P^j\), also substochastic. By the last row sum \(r\le17\); for \(r\ge11\) every entry of \(B\) lies in \([0,17/11]\). All constraints are closed, since the inverses are finite polynomials. Thus excluding \(r=5937/500\) suffices even for strictness of the supremum, by downward feasibility and compactness. Fix that value below.

## Order equations as path statistics

Starting from 17 follow the transitions of \(P\), stopping with the leftover probability. Each stage is visited at most once; \((rB)_{ij}\) is the probability of reaching \(j\) starting at \(i\), counting positive numbers of steps. Write \(K\) for the number of visited stages, excluding the output. Marking ordered subsequences of \(t\) visits gives \(E\binom Kt=((rB)^t\mathbf1)_{17}\). Thus
\[
 E(K)_t=r^t,\qquad 0\le t\le4
\]
for falling factorials, by the chain order equations.

At a visit to \(i\), let \(X,Y\) be the numbers of lower and higher visited stages respectively. They are conditionally independent given the visit, by the Markov property. The conditional mean \(m_i\) of \(X\) is \(rc_i\), and its conditional second factorial moment is \(2r^2(Ac)_i\), by marking one or two lower stages. Denote its conditional variance by \(W_i\). Use brackets for expected sums over visited stages. Since the visit probability is \(rb_i\), the remaining four equations give
\[
 [m^2]=r^3/3,\quad [Ym^2]=r^4/12,\quad
 [m^3]=[mX(X-1)]=r^4/4 .
\]
For the second expression, summing over a higher marked stage gives \(r^4 b^TAc^2\). The path sums of \(X^2\) and \(YX^2\) are \(2\binom K3+\binom K2\) and \(2\binom K4+\binom K3\), by marking the counted visits. Subtract the first two displayed means using conditional independence; also use \([mW]=[mX(X-1)]+[m^2]-[m^3]\). This gives
\[
 [W]=r^2/2,\qquad [YW]=r^3/6,\qquad [mW]=r^3/3. \tag{1}
\]

## Normalization and branches

Consider the probability polytope on lengths \(0,\ldots,17\) satisfying the five falling factorial equations. Every vertex has support size at most five, since more columns would admit a nonzero two-sided perturbation. Pad smaller supports to five. For each five-element set \(S\), the unique candidate mass at \(k\in S\) is
\[
 E\left[\prod_{j\in S\setminus\{k\}}\frac{K-j}{k-j}\right].
\]
`vertices` expands the Lagrange polynomials using raw moments \(1,r,r^2+r,r^3+3r^2+r,r^4+6r^3+7r^2+r\), scaling masses by \(1000^4\,17!\) (the denominator divides \(k!(17-k)!\)). Of 8568 candidates 96 are nonnegative. The checker verifies for every retained vector that the mass of length 17 is positive and at least one quarter. These assertions pass to convex combinations.

Divide all probabilities by \(\Pr(K=17)\). Write \(p_j\) for normalized mass of deficit \(17-K=j\), so \(p_0=1,\ H=\sum p_j\le4\). The chain equations become \(\sum_j(17-j)_t p_j=r^tH\). A normalized linear statistic attains its maximum among normalized vertices: the new mixture weights are proportional to the old weights times their full-path probabilities. Compute bounds \(C_j,U_i^0,B_-,B_+\) by taking these maxima rounded upward to multiples of \(1/M,\ M=1000\), respectively for
\[
 p_j,\qquad \sum_{j=1}^i p_j,\qquad
 \sum_{j=1}^{16}(\pm(j-7))_+p_j .
\]
Here \(B_-=1.241,\ B_+=0.870<7\). In the code bounds are stored multiplied by \(M\).

Let \(z_{ide}\) be the normalized mass of a visit to \(i\) with \(d=i-X,\ e=16-i-Y\). For deficit \(j\le16\) the visit with \(x\) lower visits is unique for \(0\le x<17-j\), hence
\[
 \sum_{d=0}^j z_{x+d,d,j-d}=p_j .
\]
Suppress \(i\), write \(F_d=z_{id0},\ G_e=z_{i0e}\). Conditional independence and \(z_{i00}=1\) imply \(z_{ide}=F_dG_e\). In particular \(F_d\le C_d,\ G_e\le C_e\). For fixed \(d\), \(F_d\) is nondecreasing in \(i\): the event requires all stages from \(i\) up to be visited with all \(d\) omissions below. Similarly \(G_e\) is nonincreasing.

Set \(f_i=\sum_{d>0}F_d\), initially between zero and \(U_i^0\). A split at \(s\) for stage \(i\) caps all upper bounds through \(i\) at \(s\) on one child and raises all lower bounds from \(i\) to \(s\) if smaller on the other. This covers all possibilities. At any leaf write \(L\le f_i\le U\). The common mean lower deficit \(a=i-m_i=\sum dF_d/(1+f_i)\) satisfies
\[
 \ell\le a\le h,\qquad
 \ell=\max(0,\lfloor (7L-B_-)/(1+L)\rfloor_M),\quad
 h=\min(i,\lceil (7U+B_+)/(1+U)\rceil_M).
\]
Indeed \(F_d\le p_d\), and both rational bounds increase in \(f_i\). Rounding is outward to the same grid.

## Rows of the relaxation

For \(i\ge1\) and fixed \(e\), write \(Z_d=z_{ide},\ g=G_e,\ N=\sum_{d>0}Z_d,\ (S,A,D)=\sum_d(1,d,d^2)Z_d\) (local notation). Then
\[
 N=f_i g,\quad A=aS,\quad v=SW_i=D-aA,\quad w=av .
\]
These hold even for \(g=0\). Use \(Lg\le N\le Ug,\ \ell v\le w\le hv\). Stage zero contributes zero to (1). The three closing equations, summing over all these groups, are
\[
 2\sum v=r^2H,\quad 6\sum(16-i-e)v=r^3H,\quad
 3\sum(iv-w)=r^3H .
\]

**Lift for \(e=0\).** Introduce \(y_d=aF_d,\ q_d=a^2 F_d\), including \(y_0=a\). Retain
\[
 \sum y_d=A,\quad v=D-\sum d y_d,\quad
 \sum q_d=\sum d y_d,\quad w=\sum(d^2 y_d-dq_d).
\]
The third identity follows from \(a^2S=aA\). For \(t=0,\ldots,6\) use the lower tangents, and use the chord on the branch:
\[
 2t y_d-t^2 F_d\le q_d\le(\ell+h)y_d-\ell h F_d .
\]
The differences are \((a-t)^2F_d\) and \((a-\ell)(h-a)F_d\). For \(d>0\), also impose
\[
 y_d-\ell F_d\le C_d(y_0-\ell),\qquad
 h F_d-y_d\le C_d(h-y_0)
\]
by multiplying \(F_d\le C_d\) by the two nonnegative distances. Constants use \(p_0=1\). For \(i>1\) impose
\[
 v_{i,0}-v_{i-1,0}\ge
 \sum_{d=1}^i (F_{i,d}-F_{i-1,d})\operatorname{dist}(d,[\ell,h])^2
\]
with absent old mass zero. Indeed, evaluate the old quadratic cost at the new minimizer \(a\); it is at least the old minimum. Every added atom has nonnegative mass.

**Other groups.** For \(e>0\) use \(v\le C_e v_{i,0},\ Z_d\le C_e F_d,\ Z_d\le C_d g\) for positive \(d\), and
\[
 N-Lg\le C_e(f_i-L),\qquad Ug-N\le C_e(U-f_i)
\]
by the product identities. Use \(\ell S\le A\le hS\) and
\[
 D-(\ell+h)A+\ell h S\le v\le D-2tA+t^2S,\quad t=0,\ldots,6
\]
by the chord and tangents to the square. For \(k=-6,-2,1,4,6\), maximize each quadratic separately:
\[
 w-kv=\sum_d d Z_d(a-k)(d-a)\le
 \sum_d dZ_d(t_d-k)(d-t_d),\qquad
 t_d=\min(h,\max(\ell,(d+k)/2)).
\]

**All groups.** By Cauchy \(A^2\le ND\), so \(v\ge D/(1+f_i)\) (including the zero group). Split \(D=bN+\sum_{d>0}(d^2-b)Z_d\) for \(b=0,49\). Bound \(f_i/(1+f_i)\) by its lower chord, and use the worse denominator for each remaining sign:
\[
 v\ge b\frac{N+LUg}{(1+L)(1+U)}
 +\sum_{d>0}\frac{(d^2-b)Z_d}{1+u_d},\qquad
 u_d=\begin{cases}U&d^2\ge b,\\L&d^2<b.\end{cases}
\]

## Integer contradiction

Run `python3 -ISB verify.py certificate.gz` with `model.py` alongside. No solver, network access or third-party packages are needed. The run checks 96 length vertices, 541 leaves and 496900 weighted row terms. The SHA-256 of `certificate.gz` is `af10455a05ed5f3dba958cd98833d978e17b03089407a87779ab2dfef0f4efd6`.

All variables are nonnegative. The boxes used are \(\lceil C_j\rceil\) for \(p_j\), 4 for \(Z_d\), 64 for \(y_d\), 1024 for \(q_d\), 300 for \(v\), 4800 for \(w\). Indeed \(a\le16,\ S\le4,\ W_i\le64\) by comparison with the constant predictor 8 on \([0,16]\).

`Model` constructs integer rows \(u\cdot x\le0\) by clearing positive denominators, with both signs for equations. Column zero is \(p_0=1\). The file contains the scaled radius and a binary tree. An internal node lists the stage, scaled split and two children. A leaf is a flat sequence of row index and positive integer multiplier pairs. If \(c\) is the resulting weighted sum of rows and \(b_j\) are the box bounds, the checker requires
\[
 c_0+\sum_{j>0}\min(c_j,0)b_j>0.
\]
Then \(0\ge c\cdot x>0\), impossible. Numerical LP solves serve only to discover the witnesses; no numerical residual is presumed zero. The checker regenerates all rows and checks both sides of every split. This proves the stated global exclusion.
