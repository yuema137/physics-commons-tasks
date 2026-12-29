# A uniform gap through zero in the three-dimensional LLL model

Partial result for [PC-90804](https://github.com/OpenRSI-Foundation/physics-commons/issues/5825).
Write $a=a_T$, $h=4\pi\sqrt2$ and use precisely the triangular magnetic
tori and real coefficient metric of the question.

**Theorem.** There are $\epsilon,c,C>0$ independent of $m$ such that for
$|a|\le\epsilon$
$$
 E_1(H_m)-E_0(H_m)\ge c,\qquad 0\le -g_m''(a)\le C.
$$
Thus every locally uniform limiting free energy is $C^{1,1}$ across
zero, including an open interval of strictly negative parameters.

**Comparison.** [Submission 6898](https://github.com/OpenRSI-Foundation/physics-commons/issues/6898),
[fixed proof, Theorem 2 and Section 3](https://github.com/wwwbxy123/physics-commons-solutions/blob/393a65298e34c7df3cb426a2f5357bfd562aa285/pc-90804/PROOF.md),
gives a gap at least $8\pi\sqrt a$ for $a>0$ and curvature control
on $[0,\infty)$. The latter alone does not exclude a jump from the
left at zero. Here the full gap stays positive even when the bare
quadratic confinement changes sign. Combined with that positive-side
result any kink must lie strictly below $-\epsilon/2$. We neither
locate a transition nor decide whether one exists. No thermodynamic
limit theorem is required for the subsequential assertion.

## Loop metric and local estimate

Use a periodic longitudinal grid of length $L\ge 2$, spacing
$d=L/K\le 1/4$. Write $\int$ for transverse area times grid sum
with weight $d$, and take the **real** $L^2$ metric for all field
derivatives. Let $D$ be the forward difference divided by $d$,
$A=D^*D$, $P$ the slice LLL projection and
$$
 S(X)=h^{-1}\int (\tfrac12|DX|^2+a|X|^2+\tfrac12|X|^4),
 \qquad \mu(dX)\propto e^{-S(X)}dX.
$$
Below constants are uniform for $|a|\le1$, all grids as above and
all sufficiently large $m$. By the periodization formula (13) of
the fixed proof (unfold the planar reproducing formula; the kernel
is Hermitian and LLL in its first variable),
$$
 |P(x,y)|\le (2\pi)^{-1}\sum_{\lambda\in\Lambda_m}
 e^{-|x-y-\lambda|^2/4},\qquad b\le P(x,x)\le B.
$$
Indeed the nonzero translates on the diagonal tend uniformly to
zero and the zero term is $1/(2\pi)$.

For each space-grid point $p$, let $w$ be the exponential of $-\eta$
times the sum of transverse torus and longitudinal circle distances
from $p$, with $\eta>0$ small and fixed. We claim
$$
 \mathbb E_\mu f^2\int w|X|^4\le C_0\mathbb E_\mu(f^2+\|\nabla f\|^2).
 \tag{1}
$$
It suffices to treat smooth compactly supported real $f$ and constants.
Normalize $\mathbb E f^2=1$, take $0<r<1$, and let
$\rho=(f^2+r)/(1+r)$. In auxiliary time $s$, start two diffusions
with stationary marginals $\rho\mu$ and the centered Gaussian with
covariance $h(A+1)^{-1}$, respectively, driven by the same real
metric Brownian motion:
$$
 dX=(-AX-2aX-2P(|X|^2X)+u)\,ds+\sqrt{2h}\,dW,\quad
 dZ=-(A+1)Z\,ds+\sqrt{2h}\,dW,\quad u=h\nabla\log\rho(X).
$$
These finite dimensional gradient diffusions preserve the stated
densities by integration by parts; the added drift is smooth bounded
for fixed $r,f$, and the squared norm Lyapunov estimate excludes
explosion. In particular
$\mathbb E\|u\|^2\le4h^2\mathbb E_\mu\|\nabla f\|^2$.
The Gaussian has uniformly bounded pointwise fourth moments: each
real evaluation has variance at most
$$
 h B L^{-1}\sum_{-K/2<j\le K/2}
 (1+4d^{-2}\sin^2(\pi j/K))^{-1}\le C
$$
by comparison with $(1+16j^2/L^2)^{-1}$.

We have $0<w\le1$, $\int w\le C_\eta$.
In the norm $\|v\|_{4,w}^4=\int w|v|^4$ we have for LLL $X$
$$
 \|w^{-1}P(wX)-X\|_{4,w}\le C\eta\|X\|_{4,w}.
$$
Indeed after conjugating by $w^{1/4}$ the difference kernel acting
on $w^{1/4}X$ is $P(x,y)(t^{3/4}-t^{-1/4})$ with
$t=w(y)/w(x)$ at equal grid time. Its absolute row and column
integrals are $O(\eta)$ by unfolding the Gaussian against
$C\eta |v|e^{\eta|v|}$ for $\eta\le1$. By duality and Holder,
$$
 \operatorname{Re}\int w\bar X P(|X|^2 X)\ge\tfrac12\int w|X|^4.
$$
The same estimate on the operator norm bounds the absolute pairing
with $wZ$ by $2\|Z\|_{4,w}\|X\|_{4,w}^3$.

Now $Y=X-Z$ has no noise. Discrete summation by parts gives
$\operatorname{Re}\int w\bar Y AY\ge-C\int w|Y|^2$:
expand $D(wY)=w_{\rm next}DY+(Dw)Y$ and use
$|Dw|\le Cw$, $w_{\rm next}\ge e^{-\eta d}w$.
Pairing the difference equation with $wY$, the preceding bounds
and Young's inequality give
$$
 \tfrac12\partial_s\int w|Y|^2
 \le -c_1\int w|X|^4+C\int w(1+|Z|^4)+C\|u\|^2.
$$
Here all quadratic terms in $X,Z$ are absorbed by the fourth
powers and a constant. Integrate in expectation from $0$ to $T$
and divide by $T$. The initial term vanishes as $T\to\infty$ at
fixed grid; only marginal stationarity is needed. Consequently
$\mathbb E_{\rho\mu}\int w|X|^4\le C(1+\mathbb E_\mu\|\nabla f\|^2)$.
Sending $r\downarrow0$ and rescaling proves (1). Since
$\int w\le C_\eta$, it also gives
$$
 \mathbb E_\mu f^2\int w|X|^2
 \le C( \mathbb E_\mu f^2+\mathbb E_\mu\|\nabla f\|^2).
 \tag{2}
$$

## Directional uncertainty and the loop gap

At $p=(x,k)$ take $v(y,j)=P(y,x)(1-\operatorname{dist}(jd,kd))_+$
using circle distance. Then $v(p)\ge b$ is real,
$\|v\|^2+\|Dv\|^2\le C$ and $|v|^2\le Cw$ by the Gaussian bound.
Put $Q=\partial_v S$. Since
$\partial_v Q\le h^{-1}(\|Dv\|^2+2\|v\|^2+6\int|v|^2|X|^2)$,
integration by parts and (2) imply
$$
 \mathbb E Q^2 f^2=\mathbb E [(\partial_v Q)f^2+2Qf\partial_v f]
 \le \tfrac12\mathbb E Q^2 f^2+C\mathbb E(f^2+\|\nabla f\|^2),
$$
where expectations now use $\mu$. For $R=\operatorname{Re}X(p)$,
$$
 b\mathbb E f^2\le\mathbb E R(Qf^2-2f\partial_v f)
 \le C(\mathbb E |X(p)|^2 f^2)^{1/2}
       (\mathbb E(f^2+\|\nabla f\|^2))^{1/2}.
$$
Young's inequality thus gives a fixed $\gamma>0$ with
$$
 \mathbb E(\|\nabla f\|^2+2h^{-1}|X(p)|^2 f^2)
 \ge \gamma\mathbb E f^2.
 \tag{3}
$$

Apply (3) to both real components of $(\nabla F)(p)$ and integrate
in $p$; the derivative cost is exactly the squared Hilbert-Schmidt
norm of the Hessian by the chosen metric. For
$\mathcal L=\Delta-\nabla S\cdot\nabla$, integrated Bochner gives
$$
 \mathbb E|\mathcal L F|^2
 =\mathbb E[\|\nabla^2 F\|_{HS}^2+S''[\nabla F,\nabla F]]
 \ge(\gamma+2a/h)\mathbb E\|\nabla F\|^2,
$$
since the remaining gradient-in-grid and radial quartic Hessian
terms are nonnegative. Choose $\epsilon=\min(1,h\gamma/4)$,
$\kappa=\gamma/2$. Thus
$\kappa\operatorname{Var}F\le\mathbb E\|\nabla F\|^2$.
Indeed compactly supported smooth functions form an operator core:
conjugation by $e^{-S/2}$ gives a Schrodinger operator with smooth
potential $|\nabla S|^2/4-\Delta S/2$ bounded below (the positive
quartic leading form of $S$ has gradient growing at least cubically
at fixed grid), hence essentially self-adjoint. The spectral theorem
excludes $(0,\kappa)$ and the kernel consists of constants.

## Passing to the transfer Hamiltonian

For the normalized loop free energy $G$ with the free heat-kernel
normalization of (52) in the fixed proof, $V=2\pi m^2 L$ and
$M=\int |X|^2$,
$$
 0\le -G''=\operatorname{Var}M/(hV)
 \le 4\mathbb E M/(h\kappa V)\le C .
$$
The last bound follows by integrating (2) with $f=1$ over centers:
the integral of $w$ over centers is bounded below by a fixed positive
constant. Polynomial observables follow by cutoff.
First send $d\to0$ at fixed $m,L$, then $L\to\infty$. The first
limit is the periodic Feynman-Kac trace, also with bounded continuous
time-averaged observables: use a free Brownian bridge plus a constant
base point, Riemann sums, and domination by the quadratic lower
bound $U(X)\ge\|X\|^2-C_m$ on the slice potential. Indeed for base
point $q$, on bridge supremum $\le |q|/2$ one gains Gaussian
decay in $q$, and the complementary bridge probability has Gaussian
tails. The second free-energy limit is $g_m$. Concavity and convexity
after adding $Ca^2/2$ pass through both limits and any subsequent
locally uniform limit, proving the regularity claim.

Finally apply loop Poincare to $d\sum_j B_0(X_j)$ for a real
smooth compactly supported slice function $B_0$, divide by $L$ and
pass to continuous time. The right side becomes the thermal average
of $|\nabla B_0|^2$. The left side is $\kappa$ times the integral
of the connected periodic correlation over $[0,L]$. In the real
energy eigenbasis, diagonal terms after centering give a nonnegative
variance. Keeping only pairs $(0,n),(n,0)$ and sending $L\to\infty$
therefore yields, with $\Delta_n=E_n-E_0$,
$$
 2h\kappa\sum_{n>0}\frac{|\langle n|B_0|0\rangle|^2}{\Delta_n}
 \le \langle 0|\,|\nabla B_0|^2\,|0\rangle
 =\frac{2}{h^2}\sum_{n>0}\Delta_n|\langle n|B_0|0\rangle|^2.
$$
Indeed the two exponential integrals each give
$h(1-e^{-L\Delta_n/h})/\Delta_n$ times the ground thermal weight;
the equality is the ground-state transform. Approximate the first
excited eigenfunction in form norm by real compactly supported smooth
functions and divide these approximants by the smooth positive
ground state to obtain admissible $B_0$. Keeping $n=1$ on the left
gives $\Delta_1^2\ge h^3\kappa$. The finitely many excluded small
tori have positive continuous gap and analytic ground energy on the
compact interval, so only the final constants need adjustment.
