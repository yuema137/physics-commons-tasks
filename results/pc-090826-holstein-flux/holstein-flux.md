# A polynomial kinetic horizon and low-frequency spectral mass for the dispersive Holstein model

This is a partial result for [PC-90826](https://github.com/OpenRSI-Foundation/physics-commons/issues/6381). I use the notation and local estimates of [the accepted partial result 7199](https://github.com/OpenRSI-Foundation/physics-commons/issues/7199), cited as A with section numbers referring to its [pinned proof](https://github.com/wwwbxy123/physics-commons-solutions/blob/23c70103be4438eccd4c5134d5ef9654816f242f/pc-90826/PROOF.md). A proves the walk approximation up to kinetic time $(\log\lambda)^{1/4}$ and the mobility formula down to positive probe rate $\lambda^{-1}(\log\lambda)^{-1/8}$. Its shell recursion has an additive error amplified by $\exp(C S\sqrt{\log\lambda})$ at kinetic time $S$. Simply enlarging its box does not control that term.

Here a two-sided flux estimate, retaining the actual delayed times, gives a polynomial horizon. In particular we can resolve the **unsmoothed** equilibrium spectrum on intervals of polynomially subkinetic frequency width, without assuming a density. This does not settle the ordered DC limit.

## Statement

Keep exactly the three-dimensional Hamiltonian, unbounded oscillators, even tori, velocity and Kubo-Mori normalization of the problem. Fix $J,\kappa,\theta>0$, $\beta=1/(\lambda\theta)$,
$w=J^2\sqrt{\pi/(4\epsilon_\kappa\theta)}\exp(-\epsilon_\kappa/\theta)$.
Write $K_L(t)=\int e^{it\xi}\,d\nu_L(\xi)$ for the problem's imaginary-time integrated equilibrium velocity correlation (no division by $\beta$); the finite positive even measure is given by A, Lemma 9.1, with weights $w_{nm}|v_{nm}|^2/Z_L$ at energy differences. Put
\[
 S=\lambda^{4/100000},\qquad K=\lceil\lambda^{6/100000}\rceil,\qquad M=1000K.
\]
All estimates below hold for sufficiently large $\lambda$ and all even $L\ge L_0(\lambda)$, hence also in the sense of both thermodynamic envelopes.

* Uniformly for $0\le s\le S$, the relaxed position law at $\lambda s$ differs from the rate-$w$ walk in A, Theorem 1 by $O(\lambda^{-0.00023})$ in $\ell^1$ (identify the torus with centered representatives). The full Gibbs displacement obeys
\[
 \sup_{0\le s\le S}|\lambda D_L(\lambda s)-2ws/\theta|
 =O(\lambda^{-0.0001}),\qquad D_L(t)=2\int (1-\cos t\xi)\xi^{-2}\,d\nu_L(\xi),
\]
with the continuous value at zero.
* For any bounded interval $I$ of any endpoint convention and any $\lambda^{-1-3/100000}\le b\le\lambda^{-1}$,
\[
 \frac{\lambda^2}{b}\nu_L(bI)\longrightarrow \frac{w}{\pi\theta}|I|,
 \qquad \lambda^2\sigma_L(b)\longrightarrow w/\theta
\]
uniformly in $b$ for fixed $I$. Moreover $\nu_L([-1/(\lambda S),1/(\lambda S)])\le C\lambda^{-3}/S$. Thus even a coherent peak narrower than this window cannot carry weight of order $\lambda^{-3}$ times any fixed inverse power of $\log\lambda$.

## Local inputs and their ranges

Use A's interaction picture on $B_M$, $h=\lambda^{1/500}$, $R=\lambda^{1/1000}$, $p=301$, and $\varepsilon=\lambda^{-1/4000}$. Write $U$ for the box propagator, $U_n$ for Dyson terms, and use Hilbert-Schmidt norms on vectors. The following details justify using A's proofs outside its stated global scales.

1. In A, Lemma 4.2, $M=o(\varepsilon R)$ still puts every spatial separation in the nonstationary region. The past-time integrals are bounded by integrals from $R$ to infinity as there, with powers $-102.999$ and $-12.999$ unchanged. The Riemann errors can be made arbitrarily small for each fixed $\lambda$ on $[0,\lambda S]$ by increasing $L_0$ (including the factor $1+6J\lambda S$). The same compact-time choice works in Lemma 4.3; the continuum lower bounds there are uniform for large time differences by the oscillatory integral estimate. Lemma 4.4 only needs the short core. Sections 2 and 3 use no logarithmic box restriction in the local identities or state bounds.
2. A, Proposition 5.4 is uniform in $M$ (paths of order $n$ use only the radius-$n$ neighborhood). In Lemma 6.1 the main gapped quadratic forms cost at most $(4n+1)^3$ times the squared vector norm by pairing nearby starting sites. Additive errors from (6.1) cost at most $C|B_M|(2h)^{600}\lambda^{-100}=o(\lambda^{-90})$ for the orders used. Here $V=|B_M|=O(\lambda^{0.00018})$. The bare estimate fixes the starting site. In Lemma 6.2 the two squared-norm costs are $O(V\lambda^{-18.8})$ and $O(V\lambda^{-15.048}(\log\lambda)^{10800})$, still totaling at most $\lambda^{-15}$. Thus Lemmas 6.1 and 6.2 retain their bounds, including arbitrary spatial projections and restricted order-300 simplexes.

## Local flux instead of one-sided tails

Let $\psi(t)=U(t,0)A_0$ for A's normalized box Gibbs half-density pinned on the right at zero. Set $r(x)=\|x\|_\infty$, $Q_m=1_{r\ge1000m}$, $q_m(t)=\|Q_m\psi(t)\|^2$, $1\le m\le K$. Let $B_m,C_m$ now denote **band projections** $|r-1000m|\le 500,1000$ respectively (not spatial balls). For $pR\le t\le\lambda S-h$ we claim
\[
 |q_m(t+h)-q_m(t)|\le
 C\frac{h\sqrt{\log\lambda}}{\lambda}
 \sum_{j=1}^{p}\|C_m\psi(t-jR)\|^2+\lambda^{-7.2}. \tag{1}
\]

Indeed let $U=U(t+h,t)$, $\Delta=U^*Q_mU-Q_m$. On the inner part of $1-B_m$, $\Delta$ applied to that part of $\psi(t)$ has norm at most $\lambda^{-7.4}$: only the order-301 remainder can cross, by Lemma 6.2. On the outer part use $1-Q_m$ instead, with the same bound. By self-adjointness we can replace both vectors in the increment by $B_m\psi(t)$ at cost at most $4\lambda^{-7.4}$.

Write $\psi_j=\psi(t-jR)$, $\phi=B_m\psi_1$, $z=B_m(\psi_0-\psi_1)$, $a_u=u\sqrt{\log\lambda}/\lambda$. Then
\[
 \|z\|\le C\sqrt{a_R}\sum_{j=2}^p\|C_m\psi_j\|+\lambda^{-7.3}. \tag{2}
\]
For clarity, with $D_i=U(t-iR,t-(i+1)R)-1$, telescope as in A, Lemma 7.1:
$\psi_0-\psi_1=\sum_{i=0}^{p-2}D_0\cdots D_i\psi_{i+2}+D_0\cdots D_{p-1}\psi_p$.
For $C_m\psi_{i+2}$ use Lemma 6.1 on $D_i$ after a gap $R$, then $\|D_k\|\le2$. For $(1-C_m)\psi_{i+2}$ all terms of total order at most 300 vanish after $B_m$ by the distance gap. For the last product there are no such terms. In either case expand from the right stopping at order 301 (A, Lemma 2.3). Before the last integrated hop each stopped term has 300 ordered hops with interval restrictions in a span $\le pR\le2h$. Their norm is at most $\sqrt2\lambda^{-7.5}$ by Lemma 6.1 for the separated products and Lemma 6.2 for the last product starting at $\psi_p$. The remaining cost is at most $6JR\,2^{600}$ per product including the term count, proving (2).

For $\phi$, Lemma 6.1 applied also to $Q_m\phi$ gives $\|\Delta\phi\|\le C\sqrt{a_h}\|\phi\|+2\lambda^{-40}$. Furthermore
\[
 |\langle\phi,\Delta\phi\rangle|\le C a_h\|\phi\|^2+C\lambda^{-40}.
\]
Indeed the square of $(U-1)\phi$ has this bound. In the linear term against $Q_m\phi$, the one-hop and nonreturning two-hop terms are negligible by A (6.1) and Lemma 4.3, costing $O(Vh^2(\lambda^{-100}+e^{-c\lambda^2/\log\lambda}))$. Returning pairs integrate the Gaussian bound in the time difference to $O(a_h)$ times the starting-site mass, summed over sites (outside unit difference the bound is exponentially small). Orders three and higher cost $C(1+h)\lambda^{-1.005}\|\phi\|^2+O(\lambda^{-40})$ by Lemma 6.1. Expanding at $\phi+z$, using (2), $\|\Delta\|\le2$ and $R<h$, proves (1).

Put $\alpha=10\log\lambda/K$, $d_m=e^{\alpha(m-K)}$, and
$F(t)=d_1+\alpha\sum_{m=1}^K d_m q_m(t)$.
For large $\lambda$, $\alpha=o(1)$ and $\alpha\sum d_m\le2$. Pointwise
\[
 \sum_m d_m C_m\le C\left(d_1+\alpha\sum_m d_m Q_m\right):
\]
at most three bands overlap, and for $k=\lfloor r/1000\rfloor\ge1$ the geometric sum through $k$ plus $d_1$ dominates $d_k$ up to a constant. Thus each delayed time in (1) separately costs at most $C F(t-jR)$ before the leading $\alpha$. This is why no supremum is taken separately in each band.

For $0\le t\le 2h$, $q_m(t)\le\lambda^{-14}$ by the initial argument of A, Lemma 7.1 (initial radius above 500 costs $O(\lambda^{-500})$ in norm, then use the ungapped remainder). Iterating (1) backwards in steps of $h$ until $t<pR+h$, and writing $F_*=\sup_{[0,\lambda S]}F$, yields
\[
 F_*\le d_1+2\lambda^{-14}+C\alpha S\sqrt{\log\lambda}\,F_*+C(\lambda S/h)\lambda^{-7.2}.
\]
The coefficient tends to zero. Hence $q_K\le F_*/\alpha=O(\lambda^{-6.202+0.00004+0.00006})\le\lambda^{-6}$. This replaces the exponential loss in A. Duhamel across the boundary now costs at most $6JS\lambda^{-2}$ in norm on $A_0$.

## From blocks to displacement

For the relaxed box state $A_{00}$, the proof of A, Lemma 8.1 gives one-step error $(h/\lambda)\delta$ against any real test bounded by one, where
\[
 \delta\le C(\log\lambda)^6
 [V^{1/2}\lambda^{-1/2000}+V\lambda^{-1/1000}
 +\lambda^{-0.005}+V^{1/2}\lambda^{-3/8000}
 +V^{1/2}\lambda^{-999/2000}].
\]
Specifically the first two terms come from (8.1) and the mixed increment; the third covers the order-three remainder and second-order cross terms. The core slow-field removal uses the square root of $V[32\theta(\log\lambda)^4\varepsilon^3+8(e^{6\beta J}-1)]$ by Gibbs dominance, with another $(\log\lambda)^2$ from core integration. Restoring the free slow field costs no volume. The fast factorization error summed over edges remains negligible (the integrated commutator power $-12.999$ leaves ample room); the core integral error is $O((\log\lambda)^4/\lambda)$ in generator units. The last term shifts the starting law by $R$. The off-core Gaussian beats every power even after summing over $V$.

Contractivity of the box walk semigroup and its bounded generator give accumulated error $O(S\delta+Sh/\lambda+\sqrt{Vh/\lambda})$ by telescoping, using (8.1) for an initial interval of length at most $R+h$. The walk exits with superpolynomially small probability by Poisson domination since $M/S\to\infty$. Changing between $A_{00}$ and $A_0$ costs $O(\lambda^{-1})$ in norm by A, Lemma 2.4, also in full volume, and the pinned Gibbs vectors in box and full volume differ by a factorial tail. With the boundary estimate this proves the asserted law bound since $0.000375-0.00009-0.00004=0.000245$. The same comparison holds for the box $A_0$ law.

Consequently its coordinate second moment is $2ws+O(M^2\lambda^{-0.00023})$ (the walk tail with squared weight is still superpolynomially small). By translation averaging as in A, Section 9, the square root of the full Gibbs displacement second moment is the norm of the integrated velocity on the full pinned vector. Its difference from the box position norm is $O((1+S^2)/\lambda)$: truncate position at $M_1=M+\lceil40J\lambda S+200\log\lambda\rceil$, take $L>2M_1+2$, use the Dyson tail $\sum_{n\ge M_1-M}(6J\lambda S)^n/n!\le2^{1-(M_1-M)}$ for the commutator defect, and multiply the boundary norm error by $M_1$. Initial position costs $O(1/\lambda)$ by the imaginary-time series. Squaring costs at most a further factor $O(1+M)$. A, Lemma 9.1 changes the Gibbs moment times $\beta$ to $D_L$ at cost $O(\beta^3)$. This proves the displacement estimate.

## Frequency resolution

Set $H(u)=\lambda^2 b D_L(u/b)$, extended evenly. On every compact set $H(u)\to 2w|u|/\theta$ uniformly since $\lambda b\le1$ and $\lambda b S\to\infty$. Also $H(u)\le C(1+|u|)^2$ globally by subadditivity of $\sqrt{D_L}$ (the spectral formula and the triangle inequality), subdividing into pieces of length at most one in $u$. Thus $\lambda^2\sigma_L(b)=\frac12\int_0^\infty e^{-u}H(u)\,du\to w/\theta$.

In tempered distributions $H''/2$ is the Fourier transform, with positive exponential and no prefactor, of $\lambda^2\nu_L(b\,\cdot)/b$. The polynomial domination gives distributional convergence to $2w\delta_0/\theta$ on the time side. Inverting and squeezing interval indicators by smooth compactly supported tests using positivity gives the stated sharp interval law, including endpoints. Finally at $t=\lambda S$ the displacement kernel is at least $c t^2$ on $|\xi|\le1/t$, proving the innermost mass bound. This bound also passes to any thermodynamic spectral limit for the zero atom, by testing inside that window. It does not rule out a smaller nonzero atom at fixed coupling, nor determine the density at zero. Neither the Task nor Milestone 1 is claimed.
