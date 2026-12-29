# A static cost–residual duality for the disordered Hubbard conductivity

For [PC-90856](https://github.com/OpenRSI-Foundation/physics-commons/issues/7077) I obtain exact formulas for both ordered dc envelopes in terms of **equal-time local tests**. No infinite-time correlations, frequency parameter or finite-torus flux derivatives occur in the tests. They retain stiffness and need no uniqueness of the thermodynamic state. This is a partial criterion, not an existence or exclusion proof for a metallic open set.

[Kuang, 9143](https://github.com/fykuang02/open-problem/blob/15ac31cabeabe1738db94836fb65fe7e0c8ed72c/problems/PC-90856/README.md) gives a comparison by constants with time-averaged density spreading. I use the nonzero-momentum gauge identity of its Section 2. The new ingredients here are a static least-squares problem, local attainment up to arbitrary error at fixed switching, and a duality in the cost budget that preserves the two different orders of extrema.

## Equal-time tests

Fix the parameters and $T>0$. Let $\mathcal S$ consist of **all subsequential limits** as $L\to\infty$ of the disorder-averaged Gibbs expectations on local observables with continuous local disorder dependence. Include the disorder variables in the observables before averaging. These limits are simultaneous on all such tests by diagonal compactness on a countable dense set (finite local algebras, compact disorder intervals, states of norm one). Use all torus sizes. Every limit is translation invariant under joint translations.

Write $\mathcal L X=[H,X]$, a finite sum on a local observable. A test $f$ is any local even Hermitian observable with continuous dependence on finitely many disorder variables, with no fixed range bound. Write $f_x$ for its translates and $j$ for the horizontal bond current at the origin. For $s\in\mathcal S$ define
$$
 M_s(f,g)=\sum_x s([f^\dagger,[H,g_x]]),\qquad
 k_s=s(\text{horizontal kinetic bond at the origin}),
$$
with the positive sign convention of $K$ in the question. The sum is finite by even locality. Use the same form on non-Hermitian even observables as needed. Define
$$
 B_s(f)=M_s(f,f),\qquad
 D_s(f)=k_s-2\operatorname{Re} M_s(j,f)+M_s(\mathcal L f,\mathcal L f),
 \qquad R_s(b)=\inf_{B_s(f)\le b}D_s(f).
$$
Both quadratic costs are nonnegative as shown below. For $b>0$ write $R_-(b)=\inf_s R_s(b)$ and $R_+(b)=\sup_s R_s(b)$. The conclusion, allowing infinities, is
$$
 \boxed{\displaystyle
 \sigma_-(T)^2=4\liminf_{b\to\infty} bR_-(b),\qquad
 \sigma_+(T)^2=4\limsup_{b\to\infty} bR_+(b).}
$$
In particular metallicity requires and suffices that the upper budget limit be finite at every sufficiently small positive $T$, and the lower budget limit have strictly positive lower limit as $T\downarrow0$. The upper bound need not be uniform in $T$.

## Finite-volume completion of squares

At fixed disorder let $V=L^2$ and use
$$
 M(X,Y)=V^{-1}\langle[X^\dagger,[H,Y]]\rangle.
$$
In matrix coordinates $X_{mn}$ its weights are $(p_n-p_m)(E_m-E_n)/V\ge0$ with Gibbs probabilities $p_n$. Thus $\mathcal L$ is self-adjoint in this semidefinite form. The commutator Laplace integral of the problem gives, after disorder averaging,
$$
 \eta\sigma_{L,\eta}=\mathbb E\left[\langle K\rangle/V-
 M(J,(\mathcal L^2+\eta^2)^{-1}J)\right].
$$
Indeed opposite transitions combine to give the weight above divided by $(E_m-E_n)^2+\eta^2$. In particular no static autocorrelation has been substituted for the diamagnetic term.

For $F=\sum_x f_x$ the averaged finite-volume version of $D+\eta^2 B$ exceeds this last expression by exactly
$$
 \mathbb E M(Y,(\mathcal L^2+\eta^2)^{-1}Y)
 \le \eta^{-2}\mathbb E M(Y,Y),\qquad
 Y=(\mathcal L^2+\eta^2)F-J .
 \tag{1}
$$
This follows by expanding the square. Joint translation invariance after averaging makes each extensive form on sums converge along a subsequence defining $s$ to the stated finite local sum.

For positivity of $D_s$, modulate both extensive sums by $e^{-iqx_1}$ with $q=2\pi/L$. As in 9143, each of the cosine and sine profiles is a periodic gradient. Differentiating the gauge-independent free energy twice and adding yields the static Kubo–Mori squared norm of $J_q$ divided by $V$ equal to $\langle K\rangle/V$ (mean gradient currents vanish). In spectral weights this norm uses $(p_n-p_m)/(E_m-E_n)$ with the continuous diagonal convention. Therefore
$$
 |M(J_q,F_q)|^2\le (\langle K\rangle/V) M(\mathcal L F_q,\mathcal L F_q)
$$
by Cauchy–Schwarz, since the commutator weights insert two extra frequency powers. This proves the modulated quadratic is nonnegative. After averaging only finitely many relative displacements occur in its double commutators for each fixed test. Their phases tend to one, proving $D_s\ge0$. Also $0\le k_s\le2$.

## Why the local tests suffice

For fixed $\eta>0$, on the open ball of radius $r$ around the bond take the restricted Hamiltonian $H_r$ and
$$
 f^{(r)}=(\mathcal L_r^2+\eta^2)^{-1}j
 =\eta^{-1}\int_0^\infty e^{-\eta t}\cos(t\mathcal L_r)j\,dt .
$$
This is a local Hermitian test, continuous in the local potential by finite matrix inversion. It can be computed without time evolution. We justify that (1) tends to zero uniformly for $L>4r+10$.

Put $y=(\mathcal L^2-\mathcal L_r^2)f^{(r)}$. It is supported in the ball enlarged by two. For fixed $\eta$ its norm is bounded by a polynomial in $r$ times $e^{-c_\eta r}$ uniformly in disorder. Here are the details. Use
$$
 \mathcal L^2-\mathcal L_r^2
 =\mathcal L(\mathcal L-\mathcal L_r)+(\mathcal L-\mathcal L_r)\mathcal L_r .
$$
On ball observables the difference commutator uses only crossing bonds. Up to $t=c r$ with $c$ sufficiently small, the [fermionic Lieb–Robinson estimate of Nachtergaele, Sims and Young](https://arxiv.org/abs/1705.08553) bounds each crossing commutator with $\cos(t\mathcal L_r)j$ or $\cos(t\mathcal L_r)\mathcal L_r j$ by $Ce^{-c' r}$. Indeed both initial observables have fixed support and bounded norm, the evolution has uniformly bounded even finite-range terms and one may include idle exterior sites. For later times use the norm bound and the Laplace tail. The number of crossing terms and the cost of the final $\mathcal L$ on an enlarged ball are polynomial. In fact for $0<\eta\le1$ this argument gives $C(1+r)^4\eta^{-2}(e^{-c'r}+e^{-c\eta r})$.

Now $Y=\sum_x y_x$. Only $O((1+r)^2)$ relative translates can enter its double commutator per site, and $\|[H,y]\|\le C(1+r)^2\|y\|$. Thus the error in (1) vanishes as claimed. For example $r=C_0\eta^{-1}\log(1/\eta)$ with sufficiently large $C_0$ even gives $o(1)$ error after division by $\eta$ as $\eta\downarrow0$ for the indicated volumes.

It follows by testing (1) first on arbitrary fixed tests and then on these approximants that along **every** subsequence defining $s$,
$$
 \eta\sigma_{L,\eta}\longrightarrow
 h_s(\eta^2):=\inf_f\{D_s(f)+\eta^2 B_s(f)\}.
$$
Consequently at fixed $\eta$ the volume liminf and limsup of the conductivity are exactly the infimum and supremum over $s$ of $h_s(\eta^2)/\eta$. The subsequences used for different $\eta$ need not agree.

## Eliminating the switching parameter

For $z>0$, $h_s(z)=\inf_{b>0}(R_s(b)+zb)$ by the budget definition, including zero-cost tests by approximation in $b$. The curve $R_s$ is nonincreasing, convex by mixing tests and convexity of $B_s,D_s$, and lies in $[0,2]$. Thus at every $b>0$,
$$
 R_s(b)=\sup_{z>0}(h_s(z)-zb).
$$
Indeed a supporting slope is nonpositive, and slope zero is obtained as $z\downarrow0$. No optimizer is needed.

For the upper envelope, take the two suprema in either order to get $R_+(b)=\sup_{z>0}(H_+(z)-zb)$ where $H_+=\sup_s h_s$. If $a=\limsup_{z\downarrow0}H_+(z)/\sqrt z$ is finite, then $H_+(z)\le(a+\epsilon)\sqrt z$ near zero, and the rest contributes nothing positive for large $b$ because $H_+\le2$. Maximizing gives $\limsup bR_+\le a^2/4$. Conversely on a sequence approaching $a>0$ (including infinity), take $b=H_+(z)/(2z)\to\infty$ to obtain the reverse inequality.

For the lower envelope the two infima commute instead:
$$
 \inf_s h_s(z)=\inf_{b>0}(R_-(b)+zb).
$$
Put $d=\liminf_{b\to\infty}bR_-(b)$. If $d>0$, bounded budgets are bounded away from zero in residual by monotonicity; at large budgets use $R_-(b)\ge d'/b$ for any $0<d'<d$. AM–GM gives a lower limit after division by $\sqrt z$ of at least $2\sqrt d$, also for infinite $d$. For finite $d$, take a sequence approaching it and set $z=R_-(b)/b$ to get the reverse bound. If the residual ever vanishes, all larger budgets have zero residual and the lower limit is zero directly. This proves both formulas with the required order of limits.
