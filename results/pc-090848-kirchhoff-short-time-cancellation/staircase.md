# A microscopic variance bound and cancellation of the short-time mass for Kirchhoff complete graphs

Use the Haar phase representation of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/6891), including for non-admissible lengths only as a torus ensemble. Write $v=V-1$, $B=Vv/2$, $D=2B$. For an interval $I$ of unfolded length $s$ let $N$ count its points with multiplicity.

**Results.** Uniformly in $\ell\in[1,2]^B$,
$$
 \mathbb E N=s,\qquad \operatorname{Var}N\le (1+C/\sqrt v)s,\qquad
 \mathbb E (N)_k\le s^k+O_{k,s}(v^{-1/2}) \quad(k\ge2).
$$
Here $(N)_k$ is the falling factorial; the variance constant is absolute, including for growing intervals. Thus every subsequential process limit is simple, with intensity one, and convergence in the Task would imply the two-level Milestone, indeed convergence of all fixed factorial measures against continuous compactly supported tests. No assumption about eigenvector delocalization is made.

For the equal-speed form factor $K_V(n)=D^{-1}\mathbb E|\operatorname{Tr} U^n|^2$ this yields, for $0<\varepsilon\le1$,
$$
 \frac1D\sum_{1\le n\le\varepsilon B}K_V(n)\le C\varepsilon.
$$
In particular the short-time cancellation required in [Revision 2 of the earlier solution, §7](https://github.com/DavetheSlayer/physics-commons-solutions/blob/918d843d3c5687a6e587edf2218d62618dfdeb7d/pc-90848/proof.md) holds **unconditionally**:
$$
 \lim_{\varepsilon\downarrow0}\limsup_{V\to\infty}
 \left|\frac1D\sum_{1\le n\le\varepsilon B}
 (K_V(n)-K_V^{\rm diag}(n))+\frac1{16}\right|=0.
$$
That work found the diagonal mass and noted cancellation would be necessary under (M1')(a). We do not use (M1'). We also supply the local bounds needed for (M1')(c). Neither the form factor at positive macroscopic times nor the Sine$_1$ law is established.

## Splitting the count by flux

Write $P_e$ for the two-coordinate projection onto the orientations of edge $e$, $a_e=\pi\ell_e/\sum_b\ell_b$, and
$$
 U_x=\exp(i\sum_e(\phi_e+a_ex)P_e)S,\qquad A=\sum_e a_eP_e ,
$$
with independent uniform phases and the standard Kirchhoff scattering matrix. Points are crossings of 1 as $x$ increases. This is the fixed-graph representation of [the earlier solution, Theorems 1 and 3](https://github.com/OpenRSI-Foundation/physics-commons/issues/8270). Endpoint hits have measure zero by common phase rotation. For admissible lengths the count law and all its moments are the high-energy ones by equidistribution: counts are continuous off endpoint hits by positive spectral flow and bounded for a fixed graph and interval.

There are nonnegative variables $W_e$ with
$$
 N=\sum_e W_e,\qquad \mathbb E_e W_e=a_es/\pi=:s_e ,
$$
where $\mathbb E_e$ averages only $\phi_e$. To see this, take smooth nonnegative circular approximate identities $b$ at 1 of integral one in angular Lebesgue measure, and use
$$
 W_e^{(b)}=a_e\int_I \operatorname{Tr}(P_e b(U_x))\,dx .
$$
For fixed $x$ the trace integrated over $\phi_e$ equals 2: the constant Fourier coefficient gives 2 and for a nonzero mode $j$ use $\partial_{\phi_e}\operatorname{Tr} U_x^j=ij\operatorname{Tr}(P_e U_x^j)$. The sum over $e$ integrates $b$ against forward eigenphase travel, since velocities are expectations of $A$ (diagonalize its compression at coincidences). It converges almost surely to $N$ and is bounded by $D(2+s\|A\|/(2\pi))$ by tracking lifted phases. Taking a joint weak $L^2$ subsequential limit for the finite list gives the assertions, by positivity and continuity of conditional expectation. In particular $\sum s_e=s$.

## Two jumps at each endpoint

Fix the other phases and write $\theta=\phi_e$. At either endpoint $x$ the equation for a crossing as $\theta$ varies is
$$
 \det(I-e^{i\theta}R_x)=0,\qquad
 R_x=e^{ia_ex}\big[S_{ee}+S_{ef}(I-ZS_{ff})^{-1}ZS_{fe}\big],
$$
where $f$ denotes the complementary coordinates and $Z$ is their diagonal phase matrix at $x$. This Schur complement is valid almost surely: the excluded determinant is a polynomial with constant term one in the other phase variables. $R_x$ is unitary by norm conservation, since the complementary output is returned as input by $Z$. The same argument for $rZ$, $0<r<1$, gives a contraction (the returned input has smaller norm). Averaging the geometric series there and then taking $r\uparrow1$ by dominated convergence gives
$$
 \mathbb E R_x=e^{ia_ex} S_{ee}=-(1-2/v)e^{ia_ex}J ,
$$
where $J$ exchanges the two orientations. Consequently, writing $Q_x=-e^{ia_ex}J$,
$$
 \mathbb E\|R_x-Q_x\|_{\rm HS}^2=8/v.
$$
The two jump angles therefore deviate from an antipodal pair by at most $C\|R_x-Q_x\|_{\rm HS}$ in circular matching distance. Indeed for norm error below $1/2$ the two disjoint spectral disks about the eigenvalues of $Q_x$ contain one eigenvalue each by continuous perturbation from the normal matrix; otherwise enlarge the constant.

Let $L_x(\theta)$ count these two angles passed from 0 to $\theta$, less $\theta/\pi$, and subtract its mean to form $\widetilde L_x$. Values at jumps are immaterial. In the antipodal case its centered range is $[-1/2,1/2]$ up to endpoints. In general
$$
 \|\widetilde L_x\|_\infty\le 1/2+C\|R_x-Q_x\|_{\rm HS},\qquad
 \|\widetilde L_x\|_\infty\le 1 .
$$
Indeed it is a sum of two centered single-jump sawteeth of slope $-1/(2\pi)$ with range $[-1/2,1/2]$. The extrema occur on the two sides of the jumps, where the other sawtooth differs from zero by the angular separation error from $\pi$ divided by $2\pi$ (use one-sided limits at coincidence).

For $I=(l,r)$ one has
$$
 N-\mathbb E_e N=\widetilde L_r-\widetilde L_l.
$$
As $\theta$ increases all endpoint crossings are forward: the phase derivative is the compression of $P_e$, positive definite on the crossing space because an eigenvector vanishing on $e$ would violate complementary invertibility. A crossing at $r$ enters the interval and one at $l$ leaves; multiplicities follow by the same compression or the Schur complement. Between these events the count is constant. Centering removes the integration constant. In particular for $m_e=\mathbb E_e N$,
$$
 |N-m_e|\le 1+\eta_e\le2,\qquad
 \eta_e=\min(1,C\sum_{x=l,r}\|R_x-Q_x\|_{\rm HS}),\qquad
 \mathbb E\eta_e^2\le C'/v .
$$
Here $\eta_e$ is independent of $\theta$. The distinction from a plain rank-two bound is crucial for simplicity.

## Consequences for counts

Multiply $N\le m_e+1+\eta_e$ by $W_e$ and average. Summing gives
$\mathbb E N^2\le s(s+1+C/\sqrt v)$.
All ordinary moments are uniformly bounded for bounded $s$: for integer $p\ge1$,
$$
 \mathbb E N^{p+1}\le\sum_e s_e\mathbb E(m_e+2)^p\le s\mathbb E(N+2)^p
$$
by Jensen. For $k\ge2$ let $F$ linearly interpolate $(j)_{k-1}$ at integers $j\ge0$. It is increasing in the weak sense and convex by finite differences. Where $W_e>0$, $N\ge1$, so
$$
 W_e (N-1)_{k-1}\le W_e F(m_e+\eta_e).
$$
The increment over $F(m_e)$ is bounded inside the factor $W_e$ by $C_k\eta_e(1+m_e)^{k-2}$. Conditional averaging, Cauchy-Schwarz, the moment bounds and Jensen give
$\mathbb E(N)_k\le s\mathbb E(N)_{k-1}+O_{k,s}(v^{-1/2})$,
as claimed.

The laws are tight by their intensity. Along a converging subsequence the intensity passes to the limit by uniform integrability, so fixed endpoints are null. The limiting second factorial moment in an interval is at most $s^2$; subdividing any bounded interval into arbitrarily fine equal parts excludes multiple points. All factorial test integrals pass to the limit by the higher moment bounds and continuity of compactly supported continuous factorial tests under vague convergence (or inclusion-exclusion over partitions of the indices).

For clarity, the band-limited extension in (M1')(c) also follows without assuming process convergence. By stationarity the second factorial measure in coordinates $(x,y-x)$ is $dx\,\rho_V(dr)$ with $\rho_V$ even. Its mass on any unit interval is uniformly bounded by Cauchy-Schwarz applied to the counts in $[0,1]$ and a translated length-two interval. Thus Schwartz tails are uniformly controlled by a summable sequence of unit-interval suprema. Smooth compact tests are approximable in Schwartz topology by smooth Fourier cutoffs, and continuous compact tests by smoothing on a fixed compact set. Even parts suffice. Apply this to $r\mapsto\int g(x,x+r)\,dx$.

## The short-time sum

At equal speeds the unfolded process is the periodically repeated eigenphase configuration of period $D$, up to reversal and a uniform shift. Parseval in the common shift gives
$$
 \operatorname{Var} N=\frac{2s^2}{D}\sum_{n\ge1} K_V(n)
 \left(\frac{\sin(\pi n s/D)}{\pi n s/D}\right)^2.
$$
The zero mode is deterministic. Take $s=1/\varepsilon$; for $n\le\varepsilon B$ the squared factor is at least $4/\pi^2$. Positivity and the variance estimate prove the asserted bound.

Finally $K_V^{\rm diag}(n)=(2n/D)\operatorname{Tr}M^n$, $M=|S|^2$ entrywise. By [Revision 2, Theorems 2 and 4](https://github.com/DavetheSlayer/physics-commons-solutions/blob/918d843d3c5687a6e587edf2218d62618dfdeb7d/pc-90848/proof.md), the normalized sum of $K_V^{\rm diag}(n)-2n/D$ over all positive $n$ tends to $1/16$, and its tail beyond $\varepsilon B$ tends absolutely to zero at each fixed $\varepsilon>0$ by the nontrivial spectral radius bound $1-2/v$ for $V\ge5$. The ramp contributes $O(\varepsilon^2)$ in the stated iterated limit. This proves cancellation for the difference with the specified classical approximation, not a termwise orbit-pair identity.
