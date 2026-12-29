# A nonperturbative Cooper peak in the slow-phonon Holstein model

Use the [problem's](https://github.com/OpenRSI-Foundation/physics-commons/issues/6376) Hamiltonian, density, $N_0$ (per spin) and order of limits. Write $D=L^3$, $p_x=c_{x\downarrow}c_{x\uparrow}$, and
$$
 C_L(x)=\int_0^\beta\langle p_x(s)p_0^\dagger\rangle\,ds,\qquad
 \chi_L(q)=\sum_x\cos(q\cdot x) C_L(x).
$$
Thus $\chi_L(0)$ is the specified susceptibility and $\chi_L(q)$ is nonnegative by the spectral formula applied to the Fourier pair operator and inversion symmetry.

**Result.** There are $V_*,\omega_*,c,C>0$ depending only on $\mu_0$ such that for $0<V<V_*$, $0<T\le\omega<\omega_*$, setting $a=T+\sqrt{V\omega}$, for every grid sequence $q_L\to q$,
$$
 \liminf_{L\to\infty} [\chi_L(0)-\chi_L(q_L)]
 \ \ge\ \max\{N_0\log(|q|/a)-C,\ c\log(1+|q|^2/a^2)\}. \tag{1}
$$
Here $|q|$ is torus distance to zero, and $\log 0=-\infty$. In fact the finite-volume difference for all sufficiently large $L$ is at least $c|q_L|^2/a^2$ whenever $|q_L|\le a$. In particular
$$
 \liminf_L\chi_L(0)\ge N_0\log(1/a)-C,\qquad
 \liminf_L\sum_x (e\cdot x)^2 C_L(x)\ge c/a^2
$$
for any fixed unit direction $e$ (centered representatives). At fixed weak coupling this forces at least half the free Cooper logarithm at $T=\tau\omega$, and a directional second moment at least of order $1/\omega$. The logarithmic separation excludes even a common divergent background as the sole explanation of the growth. These are differences **before** the volume limit, not subtractions of possibly infinite limits.

The [previous partial result](https://github.com/wwwbxy123/physics-commons-solutions/blob/44b4f15d568e646ca39ad478fe82f84e9d480134/pc-90825/PROOF.md) supplies the fixed-coupling stability and positive representation used below (Theorem A); its analytic small-coupling regime shrinks with frequency. We do not infer divergence in volume at any fixed positive frequency, or locate $T_c$.

## A positive comparison for differences

Let $G_L(x,s)=-\langle c_{x\uparrow}(s)c_{0\uparrow}^\dagger\rangle$. Pointwise,
$$
 \langle p_x(s)p_0^\dagger\rangle\ge |G_L(x,s)|^2 .
$$
Indeed in the real auxiliary field representation of (10) of the cited proof, before summing the entries, the pair numerator is the integral of $A_{x0}^2$, the one-spin propagator numerator up to sign is the integral of $A_{x0}d$, and the denominator is the integral of $d^2$, with the same positive scalar weight. Here $A=U(s,0)\operatorname{adj}(I+U(\beta,0))$, $d=\det(I+U(\beta,0))$: the second spin contributes the untouched determinant for a one-spin insertion. Cauchy–Schwarz needs no division by a random determinant. Multiplying by $1-\cos(q\cdot x)$ and applying both Parseval identities yields
$$
 \chi_L(0)-\chi_L(q)\ge
 \frac T2\sum_{\eta=(2n+1)\pi T,\ n\in\mathbb Z}
 \|G_L(\cdot,i\eta)-G_L(\cdot+q,i\eta)\|_2^2, \tag{2}
$$
with normalized momentum counting measure.

Let $\xi_p=\varepsilon(p)-\mu_0$ and $R_\eta(p)=(i\eta-\xi_p)^{-1}$. For large $L$,
$$
 |G_L(p,i\eta)-R_\eta(p)|\le C(a/|\eta|)|R_\eta(p)|. \tag{3}
$$
Indeed the normalized one-electron Lehmann measure has second moment about $\xi_p$ at most $Ca^2$. In the Weyl-shifted variables of Theorem A(b) the equation of motion after subtracting $\xi_p c_p$ is $(\mu_0-\tilde\mu_L)c_p$ plus the Fourier transform of $g X_x c_x$, $g^2=V\omega/2$, $X_x=b_x+b_x^\dagger$. Its squared thermal anticommutator norm is at most $2|\mu_0-\tilde\mu_L|^2+2g^2\langle X_0^2\rangle_{\rm shifted}$ by CAR. The proof of (11) there gives $g^2\langle X_0^2\rangle_{\rm shifted}\le6V\omega$; (12)'s accompanying chemical potential estimate and the free fixed-density shift $O(T^2)$ give $|\tilde\mu_L-\mu_0|\le Ca$ (the free shift follows by Sommerfeld expansion at the regular level and grid convergence). The resolvent difference identity and Cauchy–Schwarz now give (3).

## Uniform separation of translated shells

Use normalized Lebesgue measure for continuum norms. For $0<t<t_0$ and $r=|q|>0$,
$$
 |\{|\xi_p|\le t,\ |\xi_{p+q}|\le t\}|\le C t (t/r)^\gamma \tag{4}
$$
for some $\gamma>0$. Here are details for uniformity, including tangencies. On the compact analytic surface $S$ consider
$$
 F_{r,u}(p)=(\varepsilon(p+ru)-\varepsilon(p))/r,
 \quad |u|=1,\quad ru\in[-\pi,\pi]^3 ,
$$
extended at zero by $u\cdot\nabla\varepsilon(p)$. No member vanishes identically: at zero use the axis intercepts; otherwise compare opposite axis intercepts to get $\sin(ru_j)=0$ for all $j$. A nonempty set of flipped cosines cannot sum identically to zero: evaluate at an intercept on an unflipped axis if one exists, and use $\sum\cos p_j=-\mu_0/2>0$ otherwise. By analyticity and connectedness, at each point some finite-order chart derivative in a single direction (possibly order zero) is nonzero. On a small chart box and parameter neighborhood it stays bounded away from zero. A finite cover and the one-dimensional sublevel estimate along these lines give surface area $O(b^\gamma)$ where $|F|\le b$. Indeed for derivative order $m>0$ a set of length $\ell$ contains $m+1$ points separated by at least $\ell/(2m+2)$, so divided differences give $\ell^m\le C b$. In a regular tubular chart the nearest surface point differs by $O(t)$, and the family is uniformly Lipschitz. Thus the joint shell projects inside $|F|\le C t/r$ (as $r$ is bounded); integrating its thickness proves (4).

Consequently for $0<\eta\le b_0 r$, with fixed small $b_0$,
$$
 |\langle R_\eta,R_\eta(\cdot+q)\rangle|\le
 C\eta^{-1}(\eta/r)^\alpha,\qquad
 \|R_\eta\|_2^2=\pi N_0/\eta+O(1) . \tag{5}
$$
The second formula follows by integrating the smooth density of states on a symmetric interval, cancelling the linear term. For the first take $t=\eta(r/\eta)^\theta$ with $0<\theta<\gamma/(1+\gamma)$ and $b_0$ small enough for (4). Inside the joint shell use (4) times $\eta^{-2}$; outside use Cauchy–Schwarz and $\int_{|\xi|>t}|R_\eta|^2\le C/t$. Both give positive powers of $\eta/r$.

## Summation and the central peak

Restrict (2) to $a\le|\eta|\le b_0 r$. The error in replacing the squared difference divided by two by its free counterpart from below is at most $C(a/|\eta|)\|R_\eta\|_2^2$ by (3) and expansion of the square. For fixed parameters there are only finitely many retained frequencies, and the free grid sums converge uniformly in the shift by smoothness. Thus (5) gives the lower bound
$$
 T\sum_{a\le|\eta|\le b_0 r}
 \left[\frac{\pi N_0}{|\eta|}-C-
 \frac C{|\eta|}\left((|\eta|/r)^\alpha+a/|\eta|\right)\right].
$$
For grid shifts use $r=|q_L|$ and allow an additional uniform $o_L(1)$, since all frequencies up to $b_0\sqrt3\pi$ form a fixed finite list. The errors sum to $O(1)$ and the main odd harmonic sum is $N_0\log(r/a)+O(1)$ when $b_0 r\ge a$, since $a\ge T$ and both signs occur. Otherwise use positivity. This proves the first bound uniformly up to $o_L(1)$.

Choose a fixed large $M$ so the first bound is at least one for $r\ge Ma$ at large volume, decreasing $\omega_*$ so $2Ma<\pi$. For $0<r<Ma$ set $m=\lceil Ma/r\rceil$. Then $Ma\le |mq_L|\le 2Ma$ without wrapping. Since $C_L(x)\ge0$ and $1-\cos(ms)\le m^2(1-\cos s)$, the difference at $q_L$ is at least $1/m^2\ge r^2/(4M^2a^2)$. Combining the ranges proves (1).

Finally use $q_L=(4\pi/L)e_j$ on each coordinate axis. The cosine difference vanishes at $|x_j|=L/2$ and elsewhere is at most $|q_L|^2 x_j^2/2$. Thus $\sum_{|x_j|<L/2} x_j^2 C_L(x)\ge c/a^2$. For the usual centered half-open cube, averaging $(e\cdot x)^2$ over coordinate reflections leaves the sum of $e_j^2 x_j^2$ over nonboundary coordinates plus the nonnegative square of the boundary contribution, since boundary coordinates are fixed modulo $L$. Reflection invariance gives the directional claim.
