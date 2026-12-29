# An antiadiabatic order–pair-gap bound for the Holstein ring

For the original Hamiltonian of [PC-90679](https://github.com/OpenRSI-Foundation/physics-commons/issues/5291), write $\omega=\omega_0$, $\kappa=t^2U/\omega^2$, and $x_+=\max(x,0)$. For $\omega\ge64t$ I obtain
$$
 \limsup_{L\to\infty} M_L\,(\Delta_c(L)_+)^2
 \le 4(4096\kappa)(64t).
$$
For the **specified effective Hamiltonian** of milestone 2 the same bound holds with the two factors replaced by $2304\kappa$ and $64t+2304\kappa$, respectively, for any half-filled ground state. Thus, for instance, a positive pair gap bounded below uniformly towards this edge forces the staggered second moment to be $O(\omega^{-2})$. The result takes the thermodynamic limit first and is also uniform along joint sequences in the sense of the finite-size estimate below.

This is partial. It does not force either factor to vanish at any fixed finite frequency and gives no spin-gap conclusion. It is compatible with both alternatives and does not complete milestone 2 or 3. The ordered regimes of [5603](https://github.com/OpenRSI-Foundation/physics-commons/issues/5603) and [5996](https://github.com/OpenRSI-Foundation/physics-commons/issues/5996) are different. The antiadiabatic motivation and effective model come from [Zhao et al.](https://arxiv.org/abs/2209.05498); no accuracy of the effective model for gaps is assumed.

## Centering and the neutral band

Add $U\hat N-UL/2$ to either Hamiltonian. For the original model translate each oscillator coordinate to $y_i=x_i+\alpha/K$, giving coupling $\alpha(n_i-1)y_i$. Conjugate by the conditional oscillator translation completing the square (Lang–Firsov), and subtract the zero-point energy. This gives
$$
 H=\omega {\cal N}-\frac U2\sum_i(n_i-1)^2
 -t\sum_{ij,\sigma}c^\dagger_{i\sigma}c_{j\sigma}W_{ij}
$$
with both bond orientations and total phonon number ${\cal N}$. The two-site displacement $W_{ij}$ has opposite real amplitudes of magnitude $\sqrt{U/(2\omega)}$ (the coordinate shift per charge is $\alpha/K$). Its vacuum mean is $r=e^{-U/(2\omega)}$, with $W_{ji}=W_{ij}^\dagger$. Densities are unchanged. The effective model instead has the same centered interaction, ordinary hopping, and the stated negative current-difference squares.

The bipartite particle-hole transformation $c_{i\sigma}\mapsto(-1)^ic_{i\sigma}^\dagger$ with phonon parity in the original model preserves the centered energy: it reverses directed hops and changes the sign of the effective-model currents. Thus the two adjacent pair sectors lie above the half-filled ground energy $E$ by the same signed amount $\delta=\Delta_c(L)/2$. Suppose $\delta>0$, as otherwise the claim is trivial. Write $H'=H-E$ and let $P$ be the **whole** half-filled spectral band $0\le H'\le w$, $0<w<\delta$.

Use the standard staggered Hubbard pair generator and a uniform pair annihilator
$$
 A=\sum_i(-1)^i c^\dagger_{i\uparrow}c^\dagger_{i\downarrow},\quad
 B=\sum_i c_{i\downarrow}c_{i\uparrow},\quad
 D=[A,B]=\sum_i(-1)^i(n_i-1).
$$
The centered interaction commutes with both, and real symmetric nearest-neighbor hopping commutes with $A$: the two pair-creation contributions on each bond have opposite sublattice signs.

Suppose $P[X^\dagger,[H,X]]P\le L d_X P$ for $X=A,B,D$. For $X=A,B$ let $Y=P(X^\dagger X+XX^\dagger)P$. The compressed double commutator equals
$$
 P(X^\dagger H'X+XH'X^\dagger)P-\tfrac12\{PH'P,Y\}.
$$
Indeed the usual expansion has the same compression after symmetrizing $X,X^\dagger$ because $[X,X^\dagger]$ is a function of total number. The first term dominates $\delta Y$. Evaluating on a top eigenvector of $Y$ yields $\|Y\|\le Ld_X/(\delta-w)$, without assuming the anticommutator is positive. All finite-ring spectral bands are finite dimensional. In the displaced frame the electronic operators preserve the oscillator domain and their Hamiltonian commutators are bounded.

Between any two unit vectors in the band, Cauchy–Schwarz applied to the two terms of $[A,B]$ now gives $\|PDP\|\le L\sqrt{d_A d_B}/(\delta-w)$. For a ground vector $\psi$, the complementary contribution obeys $w\|(1-P)D\psi\|^2\le\langle D\psi,H'D\psi\rangle\le Ld_D/2$. Hence
$$
 M_L\le \frac{d_A d_B}{(\delta-w)^2}+\frac{d_D}{2Lw}. \tag{1}
$$
Controlling the whole band avoids replacing the staggered second moment by a symmetry-breaking mean.

## Estimating the commutators

Each local summand of $A,B,D$ has norm one and is even. A term on $s$ sites of norm $b$ therefore costs at most $4s^2 b$ in the double commutator. Hopping has $4L$ directed spin terms of norm $t$, giving $64t$ per site for $B,D$. Each effective perturbation is on three sites with norm at most $64\kappa$ since $\|j_i\|\le4t$. Thus in the effective model use
$$
 d_A=2304\kappa,\qquad d_B=d_D=64t+2304\kappa .
$$

For the exact chain take $d_B=d_D=64t$. For $A$ one cannot simply treat the Weyl displacements as norm-small. Split off hopping with scalar $r$ and denote by $V$ the remainder. For a unit vector in the band write $n=\langle{\cal N}\rangle$ and $p_{ij}$ for the probability of a nonvacuum bond. For any electronic contraction $C$,
$$
 |\langle C(W_{ij}-r)\rangle|\le2\sqrt{U/\omega}\sqrt{p_{ij}}+2p_{ij}.
$$
Indeed the vacuum block vanishes, both off-diagonal block norms of the displacement are $\sqrt{1-r^2}$, and the rest has norm at most two. Each of the $L$ undirected bonds has four directed spin terms. Each site belongs to two bonds, so $\sum_{\rm bonds}p_{ij}\le2n$ and $\sum_{\rm bonds}\sqrt{p_{ij}}\le\sqrt{2Ln}$. Summing with the hopping coefficients costs at most
$$
 R=8t\sqrt{2LU n/\omega}+16tn
 \le \tfrac{\omega}{2}n+128\kappa L
$$
since the square-root term is at most $\omega n/4+128\kappa L$ by Young's inequality and $16t\le\omega/4$. This bounds $|\langle V\rangle|$ and, with a factor 16, the absolute double commutator expectation for $A$, since only the electronic contraction changes and the scalar hopping commutes with $A$.

Let $E_{\rm el}$ be the half-filled ground energy with hopping $rt$ and centered interaction. A phonon vacuum trial gives $E\le E_{\rm el}$. Conversely $E+w\ge E_{\rm el}+\omega n-R$, so $\omega n/2\le w+128\kappa L$. Hence $R\le w+256\kappa L$ and
$$
 d_A=4096\kappa+16w/L .
$$

## Passing to the limit

For the limit take even $L\ge6$. Among the $2L$ spin orbitals the mean probability that two distinct orbitals are both empty is $\binom L2/\binom{2L}2=(L-1)/(4L-2)\ge1/5$. Choose such a pair with at least this probability and create both by $C$. Its variational excess is at most $5\|[H,C]\|$. In the displaced frame the phonon energy commutes with $C$; at most two sites, four bonds and (in the effective model) six current squares contribute, so $\delta\le10(U+16t+384\kappa)$. This uses no assumption about phonon occupation in the original frame.

Set $w=\delta/\sqrt L$ in (1), multiply by $4\delta^2$, and take the limsup. The second term becomes $2d_D\delta/\sqrt L$ and the $16w/L$ correction disappears, proving both estimates. No lower bound on $\delta$ was needed.
