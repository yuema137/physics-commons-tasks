# A fixed-coupling lower bound on Matsubara scattering in the Holstein metal

Use the Hamiltonian, density and conventions of [the problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/6370). For each fixed $\mu_0,\tau$ there are positive $c,V_*,\omega_*$ such that, for $0<V<V_*$ and $0<\omega<\omega_*$,
$$
 \liminf_{L\to\infty}\min_k[-\operatorname{Im}\Sigma_L(k,i\eta)]
 \ \ge\ c\,\frac{V\omega\,\eta\,\omega^{1/3}}{\eta^2+\omega^{2/3}}
 \qquad(\eta=\omega_n,\ n\ge0).
$$
In particular the lowest-frequency scattering cannot be $o(V\omega^{5/3})$, even at fixed positive weak coupling. This is a lower bound, not the requested upper bound or the linear asymptotic. The input [previous partial result, Theorem A](https://github.com/wwwbxy123/physics-commons-solutions/blob/282a60f161eda09cfc6f1a8bd4041186b86527e7/pc-90812/PROOF.md) gives strict positivity and an $O(V)$ upper bound there. We use its stability estimates and Mori representation, not a convergent diagram expansion.

Write $D=L^3$, $g=\sqrt{V\omega/2}$, $X=b+b^\dagger-\langle b+b^\dagger\rangle$, $P=i(b^\dagger-b)$, so $[X_x,P_y]=2i\delta_{xy}$. Up to constants the Gibbs generator is
$$
 K=\sum_{p,s}\xi_p c^\dagger_{ps}c_{ps}
 +\tfrac{\omega}{4}\sum_x(X_x^2+P_x^2)+g\sum_x X_x(n_x-\rho_0),
 \qquad \xi_p=\varepsilon(p)-\mu_L-V\rho_0 .
$$
Throughout, for sufficiently large $L$ at fixed parameters, Theorem A gives $\langle X_x^2\rangle\le C$ and $|\mu_L+V\rho_0-\mu_0|\le C\sqrt\omega$. Constants below are uniform in that regime. We suppress the spin of $c$.

## Two oscillator estimates

For a real unit vector $u$ in site space write $P(u)=\sum u_xP_x$. Then
$$
 \langle P(u)^2\rangle\le C,\qquad
 \langle X_y^2P(u)^2\rangle\le C\quad (u_y=0).
$$
Here is a proof including the role of the two spins. Let $a=1$ or $X_y$ respectively, $B=aP(u)$. Replace the kinetic term along $u$ by $\omega(P(u)-t a)^2/4$. The partition function at real $t$ is at most its value at zero. Indeed in the oscillator coordinate representation the scalar magnetic heat kernel with harmonic confinement is dominated in modulus by the nonmagnetic kernel (diamagnetic inequality). In a Trotter product separating this oscillator from the electronic multiplication operator, the electronic trace for each closed coordinate polygon is the square of a real trace: the two spin factors are identical, and the scalar density subtraction gives a positive weight. Thus kernel domination survives the trace. Equivalently, in the Brownian bridge formula the magnetic phase has modulus one and the time-ordered electronic weight is the same nonnegative square. These formulas apply at fixed finite volume: the matrix potential is real with norm at most $C_L(1+|X|)$, so truncations converge by Gaussian domination (the harmonic loop measure has exponential moments of the coordinate supremum of every linear order).

Differentiating twice at zero gives $(B;B)\le 2\langle a^2\rangle/(\beta\omega)$, where the semicolon denotes the Gibbs Duhamel product averaged over imaginary time. The mean vanishes by complex conjugation. Differentiation is legitimate by analytic form perturbation: the perturbations are oscillator-form bounded, and the confining quadratic form remains uniformly coercive up to an additive constant near zero. In particular the eigenvalue sums for the real perturbations have exponential tails; alternatively differentiate the magnetic phase under the harmonic loop integral (its stochastic area has finite moments). The double commutator is $2\omega$ for $a=1$ and
$$
 [B,[K,B]]=2\omega(X_y^2+P(u)^2)
$$
for the shear: the linear interaction has zero second derivative along this shear. The spectral inequality $\langle B^2\rangle\le (B;B)+\beta\langle[B,[K,B]]\rangle/12$ follows from $x\coth x\le1+x^2/3$. Applying it in order proves both bounds. Polynomial trace identities here and below can also be taken in the eigenbasis of $K$: at finite volume harmonic oscillator elliptic estimates bound each fixed polynomial on an eigenvector by a polynomial in its energy (iterate the oscillator estimate, commuting past the linear matrix potential); Gibbs weights sum these bounds. Complex vectors are handled by real and imaginary parts and homogeneity.

## Shells and the trial operator

Put $\delta=\omega^{1/3}$ and take shells $\delta<\pm(\varepsilon(p)-\mu_0)<2\delta$ of fractions $d_\pm$ of the grid. Both are comparable to $\delta$ by regularity of the surface and Riemann convergence. Set
$$
 h(p)=\sqrt\delta\,(\mathbf1_+(p)/d_+-\mathbf1_-(p)/d_-),\qquad
 f_y(x)=D^{-1}\sum_p h(p)e^{-i(p-k)\cdot(y-x)} .
$$
The matrix $F=(f_y(x))$ has zero diagonal, row squared norms $O(1)$, and operator norm $O(\delta^{-1/2})$. The occupations $m_p=\langle c_p^\dagger c_p\rangle$ are uniformly $o(1)$ on the positive shell and $1-o(1)$ on the negative shell as $\omega\downarrow0$ after large volume. Indeed the normalized fermionic spectral measure of $c_p$ has second moment about $\xi_p$ equal to $g^2\langle X_0^2\rangle$ by the equation of motion and CAR. Integrating the Fermi function, the wrong occupation is bounded by $C g^2/\delta^2+e^{-\beta\delta/4}$ since $|\xi_p|\ge\delta/2$ with the indicated sign.

Use $(A,B)=\langle\{A^\dagger,B\}\rangle$, $\mathcal L A=[A,K]$, and let $Q$ remove the unit vector $c_k$. Write $w_y=e^{-ik\cdot y}/\sqrt D$,
$$
 R=\sum_x w_x X_x c_x,\qquad A=\sum_y w_y P(f_y)c_y .
$$
Both are in $Q$ by centering. The oscillator estimates and CAR give $\|A\|^2\le C$. Since $\langle X_yP(f_y)\rangle=0$ by reality and the zero diagonal, only the commutator contributes:
$$
 (A,R)=-2i\sum_{yx}\bar w_y w_x\overline{f_y(x)}\langle c_y^\dagger c_x\rangle .
$$
With $\langle c_y^\dagger c_x\rangle=D^{-1}\sum_p e^{-ip\cdot(y-x)}m_p$, this gives $|(A,R)|=2|D^{-1}\sum h(p)m_p|\ge c\sqrt\delta$.

## Cost under the Liouvillian

We show $\|\mathcal L A\|^2\le C(\delta^2+\omega/\delta)$. For the electronic kinetic term, the coefficient row of $c_z$ is $\sum_y w_y \xi_{yz}f_y(x)$ in the momentum variables $P_x$, where $\xi_{yz}$ is the hopping matrix including the shifted chemical potential. Its squared row norm summed over $z$ is $D^{-1}\sum_p|\xi_p h(p)|^2\le C\delta^2$ by Fourier orthogonality. Commutativity of the momenta and the first oscillator estimate give the claimed kinetic cost.

For clarity let $u_y$ denote the actual rows used in $A$. The remaining terms, up to numerical factors and phases, are sums $\sum_y w_y B_y c_y$ with
$$
 B_y=\omega X(u_y),\qquad g(n-\rho_0)(u_y),\qquad g X_y P(u_y),
$$
where parentheses denote linear combinations over sites. For the first the squared norm is at most $C\omega^2/\delta$ by CAR and the matrix norm applied to the vector of coordinates. For the second omit $g$ temporarily and put $N_y=(n-\rho_0)(u_y)$. Then $D^{-1}\sum_y\langle N_y^\dagger N_y\rangle\le C/\delta$ by the same matrix bound. The anticommutator is
$$
 \{c_y^\dagger N_y^\dagger,N_z c_z\}
 =\delta_{yz}N_zN_y^\dagger-c_y^\dagger
 (\overline{u_y(z)}N_z+u_z(y)N_y^\dagger+u_z(y)\overline{u_y(z)})c_z .
$$
The scalar product of entries costs at most $D^{-1}\sum_{yz}|u_z(y)u_y(z)|\le C$. Each linear term after weighted summation is bounded by $C/\delta$ by matrix Cauchy–Schwarz between the vectors $(w_y c_y)_y$ and $(w_z N_z c_z)_z$ in the Gibbs norm $\langle T^\dagger T\rangle^{1/2}$, since $[N_z,c_z]=0$.

For the third omit $g$ and put $B_y=X_y P(u_y)$. The diagonal contribution is bounded by the shear estimate. The rest is $\sum\bar w_y w_z\langle c_y^\dagger[B_y^\dagger,B_z]c_z\rangle$ with
$$
 [B_y^\dagger,B_z]=-2i\overline{u_y(z)}X_y P(u_z)
 +2i u_z(y) X_z P(\bar u_y).
$$
For the first use matrix Cauchy–Schwarz between $(w_y X_y c_y)_y$ and $(w_z P(u_z)c_z)_z$, costing $C/\sqrt\delta$. For the second move $P(\bar u_y)$ left first; the scalar correction costs at most $2D^{-1}\sum_{yz}|u_z(y)u_y(z)|\le C$, then the same bound applies. This proves the cost estimate.

Finally the exact Schur formula gives
$$
 -\operatorname{Im}\Sigma_L=g^2\eta(R,(\eta^2+(Q\mathcal L Q)^2)^{-1}R)
 \ge \frac{g^2\eta |(A,R)|^2}{\eta^2\|A\|^2+\|Q\mathcal L A\|^2}.
$$
Substitution proves the bound. No coupling radius in this argument shrinks with frequency.
