# A logarithmic temperature constraint on checkerboard order near the Hubbard limit

For the full model and Gibbs state of [PC-90726](https://github.com/OpenRSI-Foundation/physics-commons/issues/5727), put
$$
 E=g^2/\omega_0,\qquad S=E/\omega_0,\qquad J=t^2/E .
$$
There are absolute constants $C,c>0$ such that for every $\beta,t,E>0$ and $0<S<1$,
$$
 \limsup_{L\to\infty,\ L\ {\rm even}}m_L^2
 \le C\exp\left(-\frac{c\log(1/S)}{1+\beta J}\right).
$$
Thus for any fixed target $m_L^2$ of macroscopic strength $\delta>0$ in the volume limit, one needs $T\le C_\delta J/\log(1/S)$ for sufficiently small $S$. In particular **no fixed multiple of the inverse exchange scale** $\beta=A/J$ suffices uniformly down to small displacements, even with arbitrarily small $t/E$. This also holds for $A=o(\log(1/S))$. These conclusions concern the size of order, not the critical temperature for infinitesimal order.

[The accepted strong-coupling result](https://github.com/OpenRSI-Foundation/physics-commons/issues/6356) gives $m^2\ge1/2$ for large $S$, small $t/E$ and $\beta E\ge10A\max(S,(E/t)^2)$ with an absolute $A$. The bound here rules out extending that temperature prescription with uniform order strength to all $S$. The [Hubbard endpoint](https://arxiv.org/abs/1907.10866) has continuous pseudospin symmetry, but absence of order there alone gives no such rate for finite frequencies and decreasing temperatures. The second-order XXZ ratio in the question does not control the thermodynamic Gibbs state. We use the complex rotation method (cf. [Koma and Tasaki](https://doi.org/10.1103/PhysRevLett.68.3248)) with two local thermal estimates to pay for broken symmetry and to retain the exchange rather than bare hopping scale. This does not settle positivity at any fixed small $S$ or Milestone 2.

## Rotation and its cost

In Lang–Firsov variables, up to a constant, the Hamiltonian is
$$
 H=D+\sum_b T_b,\qquad D=\omega_0\sum_i b_i^\dagger b_i+E\sum_i P_i ,
$$
where $P_i$ projects onto single occupancy. Density is unchanged. Each bond hopping is the usual directed hopping times a Weyl displacement $W$ with opposite amplitudes of magnitude $\sqrt S$ at the endpoints, plus its adjoint. Split it into $T_b^+$ with Weyl factor $(W+W^\dagger)/2$ and $T_b^-$ with factor $(W-W^\dagger)/2$ (opposite sign on the reverse hop).

Use the on-site pseudospin with $\eta_i^z=q_i/2$ and $\eta_i^+=(-1)^{i_1+i_2}c_{i\uparrow}^\dagger c_{i\downarrow}^\dagger$. Set $F=\sum_i f_i\eta_i^x$ for real $f$. It commutes with $D$. The real part of $e^FHe^{-F}$ is $H+B$, with
$$
 B=\sum_{b=ij}(u_b T_b^+ +v_b T_b^-),\quad
 u_b=\cosh((f_i-f_j)/2)-1,\quad
 v_b=\cosh((f_i+f_j)/2)-1.
$$
Indeed the real symmetric hopping commutes with $\eta_i^x+\eta_j^x$ by the opposite sublattice signs, and the antisymmetric hop commutes with $\eta_i^x-\eta_j^x$ by reversing the relative sign. Each hop switches between the single and even subspaces at each endpoint, hence has local adjoint weights $\pm1/2$; averaging the two conjugations gives the formula.

Write $\langle\cdot\rangle_s$ for the Gibbs state of $H+sB$, $0\le s\le1$. For $[F,O]=-\ell O$,
$$
 |\langle O\rangle_0|\le \|O\|\exp\left(-\ell+\beta\int_0^1|\langle B\rangle_s|\,ds\right).
$$
Indeed after similarity transformation the skew part of the Hamiltonian is bounded. Trotter splitting it from the self-adjoint part and Schatten Hölder bound the trace norm of the exponential by $\operatorname{Tr}e^{-\beta(H+B)}$ (unitary skew factors; use lower semicontinuity under strong convergence). Differentiate the log partition function for the ratio. All perturbations here are bounded at fixed volume.

## Uniform local estimates

Take $|f_i-f_j|\le1$ on bonds and $M=\exp(\max_i|f_i|)\le S^{-1/4}$. With absolute constants, uniformly in $s$,
$$
 |\langle T_b^+\rangle_s|\le Ct(e^{-\beta E/4}+t/E),\qquad
 |\langle T_b^-\rangle_s|\le Ct\sqrt S\,(e^{-\beta\omega_0/4}+t M\sqrt S/\omega_0)
 \quad(\beta\omega_0\ge1).
$$
The first estimate holds at all temperatures.

For a local lowering operator $A$ satisfying $[H+sB,A]=-a A+R$, $a>0$, spectral expansion gives
$$
 \langle A^\dagger A\rangle_s\le e^{-\beta a/2}\langle AA^\dagger\rangle_s+4\|R\|^2/a^2 .
$$
Indeed for transitions lowering energy by at least $a/2$ interchange the Gibbs weights; for the others the commutator equation controls each matrix element by $2|R_{mn}|/a$. For $A=b_i$, $a=\omega_0$, the Weyl commutator gives $\|R\|\le CtM\sqrt S$. The spectral calculation is valid on eigenvectors in the number-operator domain by the weak commutator identity on the finite-particle core and graph closure; number expectations are finite by bounded perturbation and Gibbs energy finiteness. Thus
$$
 \sqrt{\langle b_i^\dagger b_i\rangle_s}\le C(e^{-\beta\omega_0/4}+tM\sqrt S/\omega_0)
$$
when $\beta\omega_0\ge1$.

For the odd Weyl factor $Y=(W-W^\dagger)/2$, and two-site number $N_b$, one has
$$
 \|Y\psi\|\le C\sqrt S\|(N_b+1)^{1/2}\psi\|,\qquad
 |\langle UY\rangle_s|\le C\sqrt S\sqrt{\langle N_b\rangle_s}
$$
for electronic contractions $U$. The first follows by integrating the displacement generator. For the second split the ket at the local vacuum: on the excited part use the first inequality and $N_b+1\le2N_b$ there; on the vacuum part the bra must be excited by oddness, and $\|Y P_{\rm vac}\|\le C\sqrt S$. Average by Cauchy–Schwarz. This proves the second hopping bound.

For single occupancy use $A=|0\rangle_i\langle\sigma|$ in the local CAR algebra for either spin, with $a=E$. Hopping flips $P_i$, so its expectation is bounded by $Ct\sqrt{\langle P_i\rangle_s}$. The spectral proof allows $\langle R^\dagger R\rangle_s$ instead of $\|R\|^2$. The even hopping terms have bounded coefficients $1+su_b$, while the odd terms contain $Y$. Hence for $\beta\omega_0\ge1$,
$$
 \sqrt{\langle R^\dagger R\rangle_s}
 \le Ct[1+M\sqrt S(1+tM\sqrt S/\omega_0)] .
$$
For $M\le S^{-1/4}$ and $t\le E$ this is $O(t)$. For $t>E$ the desired hopping bound is trivial, and for $\beta\omega_0<1$ so is the term $Ct e^{-\beta E/4}$. This establishes the improved estimate throughout the stated range of $M$.

## Two-dimensional profile

Let $R_0=S^{-1/6}$, taking $S$ small enough that $R_0\ge2$. For sites $x,y$ at graph distance at least $R_0$ take
$$
 f_i=\pm p\,[\log(R_0/(1+\operatorname{dist}(i,x)))]_+,\qquad 0<p\le1 .
$$
Then $M=R_0^p\le S^{-1/4}$, $\sum_b u_b\le Cp^2\log R_0$ by summing the squared gradients over shells of size $O(r+1)$, and $\sum_b v_b\le Cp^2 R_0^3$ by $\cosh(pz)-1\le p^2(\cosh z-1)$. Take $L>4R_0$.

The improved even estimate costs at most $Cp^2(1+\beta J)\log R_0$ in the exponent since $\beta t e^{-\beta E/4}=\sqrt{\beta J}\sqrt{\beta E}e^{-\beta E/4}$. The odd cost for $\beta\omega_0\ge1$ is at most
$$
 Cp^2 R_0^3\left[\sqrt{\beta J}\,S\sqrt{\beta\omega_0}e^{-\beta\omega_0/4}
 +\beta J M S^2\right]\le Cp^2(1+\beta J).
$$
For $\beta\omega_0<1$ use the trivial odd norm bound and $R_0^3\beta t=R_0^3\sqrt{\beta J}\sqrt{\beta E}\le\sqrt{\beta J}$.

Finally $q_x=(\eta_x^z+i\eta_x^y)+(\eta_x^z-i\eta_x^y)$ has two components of opposite unit weights under $\eta_x^x$. Apply the rotation separately to each component times $q_y$, choosing the sign for $\ell=p\log R_0$ since $f_y=0$. Taking $p=c_0/(1+\beta J)$ with small absolute $c_0$ bounds the absolute correlation by $2\exp[-p\log R_0/2]$. The omitted nearby pairs cost $O(R_0^2/L^2)$ in the staggered second moment. Take volume first and enlarge $C$ for the remaining bounded range of $\log(1/S)$.
