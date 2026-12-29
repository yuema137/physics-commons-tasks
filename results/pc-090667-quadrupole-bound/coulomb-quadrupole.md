# A uniform quadrupole oscillator bound for unscreened Coulomb on the Haldane sphere

**Partial result for [the spherical gap problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/5239).** Use its inverse chord distance, $Q=3(N-1)\ge3$, $R=\sqrt{Q/2}$ and lowest Landau level (LLL). Write $D=Q+1$, $j=Q/2$, and $\rho(A)=\sum_i A_i$ for a one-body matrix. Let $T(f)$ be LLL compression of multiplication by a function of the unit direction, and
$$
Z=\rho(T(P_2(\cos\theta))),\qquad P_2(t)=(3t^2-1)/2 .
$$
Take expectations in the normalized ground projector of the actual Coulomb Hamiltonian $H$. Then
$$
\frac1N\langle Z(H-E_0)Z\rangle\le \frac{6}{Q^2},\qquad
\frac1N\langle Z\,1_{[E_0+u,\infty)}(H)Z\rangle\le \frac{6}{uQ^2}\quad(u>0). \tag{1}
$$
In particular, for the gap counting multiplicity and the projected quadrupole structure factor in this normalization,
$$
\Delta_N S_2\le 6/Q^2,\qquad S_2=N^{-1}\langle Z^2\rangle . \tag{2}
$$
Indeed a unique ground state is a singlet with zero quadrupole mean; otherwise $\Delta_N=0$. Thus along any subsequence with $Q^2 S_2\to\infty$ the neutral gap goes to zero. For instance a projected signal bounded below by $c/Q$ would force $\Delta_N\le6/(cQ)$. This concerns the first nontrivial density multipole of a singlet (the dipole is proportional to total spin), with wave number $\sqrt6/R$. It is not a uniform statement for growing multipole index.

**Comparison.** [Dora and Balram](https://arxiv.org/abs/2410.00165v3) derive spherical projected density algebra and a GMP dispersion formula using the static structure factor as input. The [volume-order commutator result](https://github.com/OpenRSI-Foundation/physics-commons/issues/5953) treats fixed pair-channel probes, not this one-body density, and the [screened gap result](https://github.com/OpenRSI-Foundation/physics-commons/issues/11241) needs strong screening. The new estimate bounds the exact ground-state oscillator strength by $O(N/Q^2)$ **without input structure factors**, clustering, a trial-state identification or a gap assumption. The key is a one-sided cancellation after summing over adjacent angular momenta, followed by a fermionic bound on the Laplacian of the local density. The theorem does not give a lower bound on either gap or prove uniqueness. The fixed-flux charge difference, including its $-1/R$ term, is not used.

## Harmonic normalization

Normalize area measure to mass one. Use spherical harmonics $Y_{lm}$ orthonormal in this measure and matrix tensors $A_{lm}$ orthonormal for $\mathrm{Tr}(A^\dagger B)/D$, in the corresponding spin-$l$ summands of the matrix space. Choose phases so
$$
T(Y_{lm})=\sqrt{B_l}\,A_{lm},\qquad
B_l=\frac{Q!(Q+1)!}{(Q-l)!(Q+l+1)!},\quad 0\le l\le Q .
$$
Indeed the LLL coherent projector at direction $x$ is the spin-$j$ highest weight projector rotated to $x$, denoted $P_x$. The evaluation vectors are symmetric powers of unit spinors, so $\mathrm{Tr}(P_xP_y)=((1+x\cdot y)/2)^Q$ and $T(f)=D\int f(x)P_x\,dx$ by the resolution of identity. The squared singular values are therefore $D\int_{-1}^1 ((1+t)/2)^Q P_l(t)\,dt/2$, giving the displayed factorials by Rodrigues and integration by parts, zero above $Q$. Also
$$
T(P_2)=\frac{6J_z^2-2j(j+1)I}{(Q+2)(Q+3)}
$$
by rank-two covariance and the highest weight expectation $B_2$.

Put $w_l=B_l/(2l+1)$. Up to scalars on the fixed particle sector,
$$
H=\frac1{2R}\sum_{l=1}^Q w_l\sum_{m=-l}^l \rho(A_{lm})^\dagger\rho(A_{lm}). \tag{3}
$$
Indeed the chord kernel in units $1/R$ expands as $\sum_l P_l(x\cdot y)$ by the Legendre generating function. One can take the radial parameter to one from below by dominated convergence against the integrable chord singularity; after projection only finitely many terms survive. Apply the addition theorem, remove the constant and subtract same-site products, scalar after the $m$ sum by rotation invariance.

Rotational invariance makes the Gram matrix $\langle\rho(A_{lm})^\dagger\rho(A_{l'm'})\rangle$ diagonal with entries $s_l\ge0$ independent of $m$.

## Adjacent-rank flow

Take $G=J_z^2/Q^2$ and $W=\rho(G)$. On matrix space $[G,\cdot]$ is Hermitian. On $A_{lm}$ it acts as $m/Q^2$ times the anticommutator with $J_z$. The latter is the difference component $K_z$ for two coupled spins $j$: the two commuting spins act by left $J$ and negative right $J$, their sum acting by commutator. In particular it connects only $l$ to $l\pm1$ (vector selection and odd exchange parity). The squared upward matrix element of $K_z$ is
$$
u_{lm}=\frac{((l+1)^2-m^2)(D^2-(l+1)^2)}{(2l+1)(2l+3)} .
$$
For detail, coupling $l,m$ with $1,0$ to $l+1,m$ gives squared Clebsch–Gordan coefficient $((l+1)^2-m^2)/((l+1)(2l+1))$, fixing the $m$ dependence. The upward sum $U_l=\sum_m u_{lm}$ satisfies
$$
3(U_l+U_{l-1})=(2l+1)[4j(j+1)-l(l+1)],\qquad U_{-1}=0
$$
by tracing $\mathbf K^2$ at fixed $l$ and isotropy. Substitution gives $U_l=(l+1)(D^2-(l+1)^2)/3$, proving the formula. Thus the total squared upward matrix element of $[G,\cdot]$ is
$$
c_l=\sum_m m^2u_{lm}/Q^4
=\frac{l(l+1)(l+2)(D^2-(l+1)^2)}{15Q^4},\qquad c_0=c_Q=0.
$$

Conjugate (3) by $e^{itW}$ and take its expectation. The coefficient of $t^2$ is $\langle W(H-E_0)W\rangle$. On the matrix side each tensor rotates by $e^{it[G,\cdot]}$; for an off-diagonal move the squared amplitude has coefficient equal to the squared generator entry, and diagonal probabilities lose the sum by unitarity. Pairing reverse moves therefore gives
$$
\langle W(H-E_0)W\rangle
=\frac1{2R}\sum_{l=1}^{Q-1} c_l(w_l-w_{l+1})(s_{l+1}-s_l).
$$
In particular the coefficient of $s_l$ inside the sum is **incoming minus outgoing**. With $x=l(l+1)$ and $w_{Q+1}=0$, direct substitution of $B_{l+1}/B_l=(Q-l)/(Q+l+2)$ gives
$$
\frac{c_l(w_l-w_{l+1})-c_{l-1}(w_{l-1}-w_l)}{B_l}
=\frac{2x(Q^2+4Qx-4x^2+2x+3)}{15Q^4(4x-3)} .
$$
We need the negative of this expression. For $x\le Q$ it is nonpositive. For $x>Q$ it is at most $16x^2/(75Q^4)$ since $x/(4x-3)\le2/5$. To handle these high ranks we use a local fermionic bound instead of estimating the two flows separately.

## High ranks by exclusion

Apply the unit-sphere Laplacian to the operator-valued density $D\rho(P_y)$. At the north pole, minus the Laplacian on $P_y$ is $\sum_a[J_a,[J_a,P_y]]=Q(P_y-P'_y)$, where $P'_y$ projects onto magnetic number $j-1$ along $y$. This follows by the ladder identities, and rotation gives the same formula everywhere. The two occupation numbers are commuting projections by exclusion, so the square of their difference is at most their sum. Each has mean $N/D$ by rotational invariance and irreducibility. Parseval, using the same compression coefficients as above, gives
$$
\sum_l (2l+1)x^2 B_l s_l
=\int \langle(-\Delta D\rho(P_y))^2\rangle\,dy
\le 2ND Q^2 .
$$
Since $2l+1>2\sqrt Q$ on the contributing tail, it follows that
$$
\langle W(H-E_0)W\rangle
\le \frac{1}{2R}\frac{16}{75Q^4}\frac{2NDQ^2}{2\sqrt Q}.
$$
Multiplying by $[6Q^2/((Q+2)(Q+3))]^2$ converts to $Z$. Indeed the resulting bound divided by $N/Q^2$ is
$$
\frac{288\sqrt2}{75}
\frac{DQ^3}{(Q+2)^2(Q+3)^2}
<6 .
$$
The spectral theorem gives the tail inequality.
