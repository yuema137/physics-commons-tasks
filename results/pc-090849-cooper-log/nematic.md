# A uniform Cooper logarithm and an order ceiling in the electron–Ising model

Use the full Hamiltonian, ground-space average and susceptibility of [PC-90849](https://github.com/OpenRSI-Foundation/physics-commons/issues/7038). Fix $t,I$ as there. Write $\rho_t$ for the one-spin free density of states per site, using normalized Brillouin measure and dispersion $-2t(\cos k_1+\cos k_2)$. There are $c,C,\alpha_0>0$ depending only on $t,I$ such that, with
$$
 d=\alpha e^{-ch}+\frac{\alpha^2}{1+h},
$$
for all $0<\alpha<\alpha_0$, $h>0$, $\mu\in I$,
$$
 \liminf_{L\to\infty}\chi_L\ \ge\ \rho_t(\mu)\log(1/d)-C,\qquad
 \limsup_{L\to\infty}S_L\ \le\ C d^2\log^2(1/d).
$$
In particular the thermodynamic pairing response cannot stay bounded along **any** weak-coupling sequence, even with arbitrary field tuning. At fixed small coupling it grows at least logarithmically towards infinite field. Once $h\ge C_1\log(1/\alpha)$ with $C_1$ sufficiently large, the cutoff is comparable to $\alpha^2/h$, not the bare hopping modulation. The ceiling then rules out order of size larger than $C(\alpha^2/h)^2\log^2(h/\alpha^2)$ in this normalization.

**Baseline and limitation.** The question itself gives the sign-free Jensen inequality and its implication under a quasiparticle-arc assumption. [Submission 8200](https://github.com/OpenRSI-Foundation/physics-commons/issues/8200) also discusses that conditional logarithm, an order-one pseudospin ceiling and a second-order large-field effective interaction. Its disputed conditional transfer of order is not used. Here the free logarithmic coefficient down to a parameter-dependent scale is unconditional, and the ceiling vanishes uniformly. Neither estimate implies divergence with volume at fixed parameters or positivity of $S$. Neither milestone is claimed. See [Grossman and Berg](https://arxiv.org/abs/2302.11262) for the distinct stable-Fermi-liquid question and [Abanin et al.](https://arxiv.org/abs/1509.05386) for background on large energy scales. We do not truncate an extensive effective Hamiltonian.

## A low-energy commutator estimate

Write $V=L^2$, $H=hZ+H_e+\alpha H_o$, where $Z=-\sum_b\tau_b^x$, $H_e$ consists of the free hopping, chemical potential and Ising interaction, and $H_o=-t\sum_b\tau_b^z K_b$. Conjugating by $\exp(i\pi Z/2)$ preserves $H_e$ and reverses $H_o$; call this involution the flip. Put $P={\bf1}_{[E_0,E_0+w]}(H)$ with $w=\gamma(1+h)$ for a small constant $\gamma>0$.

Let $a_k$ be a normalized Fourier annihilator of either spin, $\xi_k=-2t(\cos k_1+\cos k_2)-\mu$, and $p_k=c_{-k,\downarrow}c_{k,\uparrow}$. Uniformly in volume and momentum, for $X=a_k,a_k^\dagger,p_k$,
$$
 \|[H_o,X]\|\le C,\qquad
 \|\alpha P[H_o,X]P\|\le Cd . \tag{1}
$$
Here and below constants may increase. The second assertion concerns matrix elements within a band, not the norm of the full interaction.

To prove it, use products of one or two factors
$$
 V^{-1/2}\sum_x e^{ikx}\,\tau_x(F),
$$
where $\tau_x$ denotes lattice translation, $F$ is fermion-odd of norm at most one, and the total support size of the local seeds is at most $m$ (count sites and bond spins). Each factor has norm at most $\sqrt{2}m$: in its anticommutator with its adjoint only overlapping translates contribute, with at most $m^2$ relative shifts. Thus product norms are bounded by $C m^2$. Commuting with either $H_e$ or $H_o$ gives a sum of products of size at most $m+C_0$ with total absolute coefficients at most $C m$. Indeed apply Leibniz separately to each Fourier factor and translate the local commutators back to its seed. Only boundedly many Hamiltonian terms per support element meet the seed, each even and bounded. These facts give the first bound in (1).

Let $F_m$ be the supremum of the compressed norms of these products when their seeds have definite flip parities and the overall flip parity is odd. For such a product $Y$, put $Y_s=e^{isZ}Ye^{-isZ}$. This preserves seed sizes, norms and parities, and $Y_{\pi/2}=-Y$. Integrating $i[Z,Y_s]$ and using $\|P[H,Y_s]P\|\le w\|PY_sP\|$ (subtract the band midpoint), one gets
$$
 2h F_m\le \frac{\pi}{2}\left(wF_m+C m F_{m+C_0}+C\alpha m(m+C_0)^2\right).
$$
The $H_e$ terms remain flip-odd and the $H_o$ terms use the unrestricted product bound. For large $h$, choose $\gamma$ small and then $c_0>0$ small so for $m\le c_0h$,
$$
 F_m\le \tfrac12 F_{m+C_0}+C\alpha(m+C_0)^3/h .
$$
Starting at fixed $m$, iteration for order $h$ steps costs $O(\alpha/h)$ by geometric summation, with remainder $O(h^2 2^{-c_2h})$ from the crude product bound. Since $[H_o,X]$ consists of a bounded sum of flip-odd products of fixed size this proves (1), decreasing $c$ if necessary. Bounded fields use the first estimate.

## One-electron weights and susceptibility

Use a ground vector $\psi$ and assign positive frequencies $E_j-E_0$ to the squared spectral amplitudes of $a_k^\dagger\psi$ and negative frequencies $-(E_j-E_0)$ to those of $a_k\psi$, keeping the two labels at zero. Average over the ground space. The combined mass is one by CAR. Since $[H_e,a_k]=-\xi_k a_k$ and $[Z,a_k]=0$, (1) gives
$$
 \int(\lambda-\xi_k)^2\,d\nu_k\le C\alpha^2,\qquad
 \int_{|\lambda|\le w}(\lambda-\xi_k)^2\,d\nu_k\le Cd^2 .
$$
These follow by applying the commutators to ground vectors before projecting. No pole or limiting Green function is assumed.

Fix a small $s_0<\gamma/2$ so the free density is smooth on all the shifted windows about $I$. For $x=|\xi_k|\in[Kd,s_0]$, retain only the label of the same sign as $\xi_k$ within the band. Its mass $m_k$ satisfies
$$
 m_k\ge 1-C\alpha^2/(1+h)^2-Cd^2/x^2\ge1/2
$$
by the two moment bounds, with fixed large $K$ and small $\alpha_0$. Its mean absolute frequency is at most $x+Cd$ by Cauchy–Schwarz.

By the Jensen bound of the question and spatial Parseval, the zero-temperature susceptibility is at least the momentum average of the sum of the two half-line integrals of squared Laplace transforms of the addition and removal weights. Indeed first keep fixed-length intervals next to both ends of $[0,\beta]$, pass to the ground average at fixed $L$ by the spectral expansion, then let their length grow. The two ends correspond to the two labels, up to momentum reversal in the summed expression. The retained label alone therefore contributes at least
$$
 \int_0^\infty m_k^2 e^{-2(x+Cd)u}\,du
 \ge \frac{1}{2x}-C\left(\frac d{x^2}+\frac{d^2}{x^3}
 +\frac{\alpha^2}{(1+h)^2x}\right)
$$
by Jensen. At fixed parameters the right side on this shell is Riemann integrable. In the volume limit the first term on both sides of the surface gives $\rho_t(\mu)\log(1/d)+O(1)$, uniformly by smoothness. The errors integrate to $O(1)$, since $d\ge\alpha^2/(1+h)$. This proves the first bound.

## Uniform pair ceiling

Let $Q={\bf1}_{[E_0,E_0+d]}(H)\le P$ after reducing $\alpha_0$, and $P_0$ be the ground projection. From $[H,p_k]=-2\xi_kp_k+\alpha[H_o,p_k]$ one gets
$$
 \|Qp_kP_0\|\le\min(1,Cd/|\xi_k|),
$$
taking the trivial bound at zero. Indeed the compression of the full commutator here costs at most $d$. For $P_{\rm pair}=\sum_k p_k=\sum_x\Delta_x$, summing and taking a Riemann limit gives $\limsup_L V^{-1}\|QP_{\rm pair}P_0\|\le Cd\log(1/d)$ by the same density estimate.

The complementary squared norm on any ground vector is bounded by $CV/d$: multiply it by $d$ and bound by the ground expectation of $[P_{\rm pair}^\dagger,[H,P_{\rm pair}]]$, which is the sum of two nonnegative energy weights. This double commutator has norm $O(V)$ by even locality, since the pure spin terms commute with the pairs. Dividing by $V^2$ and taking volume first removes this contribution at each fixed $d>0$. Averaging over the ground space now yields the stated ceiling.
