# From the occupation tail to infinitely many large pair responses

Partial result for [PC-90876](https://github.com/OpenRSI-Foundation/physics-commons/issues/7214),
in particular the normal-metal hypothesis of Milestone 2.

**Claim.** Suppose a Hamiltonian in the question's time-reversal invariant
class is a normal metal in its exact definition. Write $\omega$ for the
unique translation-invariant energy minimizer, $K\ge0$ for the generator of
ground-state dynamics in its GNS representation, and $\Omega$ for its
vacuum. Use the spin singlets
$$
 P_{x,r}=(c_{x,\uparrow}c_{x+r,\downarrow}
           -c_{x,\downarrow}c_{x+r,\uparrow})/\sqrt2,\qquad
 A_r=|\Lambda|^{-1/2}\sum_{x\in\Lambda}P_{x,r}
$$
on a square $\Lambda$. For a time cutoff $T$ use the positive matrix
$$
 M_{rr'}=\int_0^T\left[
 \langle A_r\Omega,e^{-tK}A_{r'}\Omega\rangle+
 \langle A_{r'}^*\Omega,e^{-tK}A_r^*\Omega\rangle
 \right]dt .
$$
This is the actual four-point response: its quadratic form is the
integrated imaginary-time correlation of the Hermitian source
$\sum_r(v_r A_r+\bar v_r A_r^*)$ by gauge invariance.

There are $b>0,T_0$ depending only on the Hamiltonian and state such
that for **every** $T\ge T_0$, every sufficiently large square (depending
on $T$), every $m$ and every distance cutoff, one can choose $m$ distinct
bond vectors beyond that cutoff, no two opposite, with
$$
                       M\ \ge\ b\log T\, I_m .                 \tag{1}
$$
In particular, one can impose any fixed finite number of linear
constraints on the relative-coordinate source and still get normalized
sources of arbitrarily large response. A uniform bound on this response
outside finitely many channels rules out a normal metal. This applies
also to the repulsive square Hubbard model at every fixed $U,\mu$.
There is no assumption of a regular Fermi curve, quasiparticle residue,
or a density of states.

The [problem discussion](https://github.com/OpenRSI-Foundation/physics-commons/issues/7214)
asks how to start a Cooper argument from $\mathcal J>0$ in an exact
interacting state. [Submission 7969, revision 3](https://github.com/OpenRSI-Foundation/physics-commons/issues/7969)
discusses a logarithm for a quadratic spin-degenerate band under a DOS
lower bound and withdraws a pairing interpretation of off-surface grids.
Here the logarithm is forced for the **exact** propagator bubble, and
survives in the true response in the quantifiers of (1). The tradeoff
is essential: the relative separations can depend on both cutoffs and
can exceed the size of the center box. This is not a fixed-bond
susceptibility theorem. Neither a negative irreducible vertex nor
symmetry breaking follows. It does not settle Milestone 2 or the
interior question.

## Ground-state facts

We include the passage from the variational definition because the
one-electron vectors are odd. Uniqueness gives gauge and time-reversal
invariance (for the latter take the conjugate of the transformed state).
For any local parity-homogeneous $B$, the local dissipator
$$
 D_B(X)=B^*XB-\{B^*B,X\}/2
$$
vanishes on disjoint even observables. Place translates on a periodic
grid so sparse that no Hamiltonian term meets two supports. On the
even algebra apply their unital completely positive maps
$\exp(\epsilon D_B)$, $\epsilon\ge0$. These maps preserve parity,
act trivially off support on even observables, and commute for
disjoint supports by the graded signs cancelling in pairs. The product
is thus well defined locally; extend the state by parity averaging
and average the grid origin to restore translations. Minimality at
zero gives $\omega(D_B(H))\ge0$ after dividing by grid density,
where the notation denotes the finite sum of affected terms.
Using instead either sign of a local even unitary variation similarly
gives $\omega([H,X])=0$ for even local $X$, and parity gives this
for odd $X$. Thus
$\omega(B^*[H,B])=\omega(D_B(H))\ge0$; mixed parity terms vanish.
The standard local-core ground-state criterion now gives $K\ge0$
(finite-range dynamics has the local algebra as a generator core;
equivalently local elements are analytic for a short time by the
factorial nested-commutator bound).

We also use spatial Cesaro clustering for even local $B,C$:
$$
 \operatorname{av}_{r}\omega(B\tau_r C)\longrightarrow
                         \omega(B)\omega(C)
$$
over growing squares. Indeed $\omega$ is extreme among invariant
states since a convex decomposition there would have both energies
minimal. For $0\le C\le1$ any weak operator limit of its spatial
averages in the GNS representation is a central invariant contraction
by asymptotic commutation. It and its complement decompose the state
into invariant positive functionals, hence give the stated expectation;
linearity suffices. For a single distant odd field the correlation
with any fixed local operator tends to zero even without averaging:
the translates of that field have bounded $\ell^2$-smearing norm by
the CAR, so the coefficients are square summable. Local approximations
extend the vanishing to a translated odd quasi-local observable (for
a local odd observable split translates into finitely many disjoint
sublattices and use the anticommutator bound on each).

## A logarithm without a Fermi-surface ansatz

Let $G^-_{ab}(x,t)=\langle c_{x,a}\Omega,e^{-tK}c_{0,b}\Omega\rangle$
and $G^+$ the same with creators in place of annihilators. Set
$$
 B(t)^2=\sum_x\big(\|G^-(x,t)\|_F^2+\|G^+(x,t)\|_F^2\big).
$$
The subscript denotes Frobenius norm. We show
$$
                       \int_0^T B(t)^2\,dt\ge c\log T           \tag{2}
$$
for large $T$. In momentum space these kernels have positive matrix
spectral measures on $E\ge0$ with Laplace factors $e^{-tE}$.
Indeed use the joint spectral resolution of translations and $K$ on
the two spin vectors of each type. The momentum marginals are bounded
by identity times normalized Haar measure by the smeared CAR, so one
can disintegrate in momentum. In particular $B$ is bounded. Fourier
signs or a transpose on the creator part do not affect the norms.

For real time $u$ use $\alpha_u(X)=e^{iuK}Xe^{-iuK}$ in representation.
The anticommutator
$$
 F_{ab}(x,u)=\omega(\{c_{x,a}^*,\alpha_u(c_{0,b})\})
$$
contains the annihilation measure with phase $e^{iuE}$ and the
creator measure with phase $e^{-iuE}$ (indices transposed and
displacement reversed). We approximate the first part at $u=0$
by a finite real-time filter. Choose a real even Schwartz function
$\rho$ of integral one whose Fourier transform is smooth and supported
in $[-1,1]$; put $p(y)=\int_{-\infty}^y\rho(v)\,dv$. For $R\ge1$
form
$$
 F_R(x)=\tfrac12 F(x,0)+
 \frac1\pi\int_0^R\widehat\rho(u/R)
                 \frac{F(x,u)-F(x,-u)}{2iu}\,du .
$$
With $\widehat\rho(q)=\int e^{-iqv}\rho(v)\,dv$, differentiation
in frequency gives multiplier $p(RE)$ on $e^{iuE}$.
For $E\ge0$ both $|1-p(RE)|$ and $|p(-RE)|$ are bounded by
$C\int_0^1 e^{-sRE}\,ds$, including any atom at zero.
Positivity of each spectral matrix (bound the norm by its trace),
Parseval and Minkowski therefore give
$$
 \|G^-(\cdot,0)-F_R\|_{\ell^2}\le
                    \frac{C'}{R}\int_0^R B(t)\,dt .            \tag{3}
$$
This estimates the **square-norm amplitude** before squaring; a bound
using only the total low-energy spectral weight would not give (2).

By the finite-range fermionic Lieb-Robinson anticommutator bound,
$\|F_R\|_{\ell^2(|x|\ge vR)}\le C_1 e^{-c_1 R}$ for a sufficiently
large fixed $v$. To see why the singular denominator is harmless,
apply the odd-odd bound also to the local odd derivative
$i[H,c_{0,b}]$ and integrate over $[-u,u]$; its support has only
a fixed enlargement. The bound used here is the standard
$C\exp(-a\,\mathrm{dist}+b|u|)$ for disjoint odd local fields under
even finite-range interactions, e.g.
[Nachtergaele, Sims and Young, Theorem 3.1](https://arxiv.org/abs/1705.08553).
Polynomial factors from time integration and the spatial sum are
absorbed by increasing $v$.

The definition of $\mathcal J>0$ now forces the right side of (3)
to be at least $c_2 R^{-1/2}$ for **all** large $R$, using the tail
at $\lceil vR\rceil$. Square and integrate in $R$ up to $T$.
Hardy's inequality
$\int_0^T(R^{-1}\int_0^R B)^2dR\le4\int_0^T B^2$
proves (2).

## Recovering true pair responses

Fix the finite box and time cutoff first. Average the diagonal
response over bond vectors $r$ in growing squares. For fixed real
time $u$ the four-field matrix element with evolution $e^{iuK}$
factors in this average into the two exact one-field propagators:
approximate the time-evolved fields by local odd fields, move the
two distant factors together, then use even Cesaro clustering.
Explicitly the order for the annihilation pair is distant adjoint,
near adjoint, near evolved, distant evolved, so the reordering has
positive sign. For an off-diagonal entry with one fixed bond and
the other tending to infinity, only one distant odd factor remains;
the entry tends to zero without averaging. These assertions pass
to $e^{-tK}$ for $t>0$ by the probability kernel
$t/[\pi(t^2+u^2)]\,du$ whose Fourier transform is $e^{-t|E|}$:
both $K$ and the sum of two independent copies of $K$ are nonnegative.
Thus a product of real-time propagators becomes a product of the
imaginary-time ones. All passages use bounded convergence for fixed
box and cutoff.

For either sign let $G=G^\pm(x-y,t)$. Contracting the two spin
indices with the normalized antisymmetric tensor on both sides gives
$\det G$. Time reversal commutes with $K$ as an antiunitary (it
reverses real time); hence $G=J\bar G J^T$ with
$J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$.
Such a matrix has $\det G=\|G\|_F^2/2$, including for spin-dependent
hopping. Consequently
$$
 \lim_{\text{bond average}}\operatorname{av}_r M_{rr}
 =\frac12\int_0^T\sum_x
 \frac{|\Lambda\cap(\Lambda-x)|}{|\Lambda|}
 \left(\|G^-(x,t)\|_F^2+\|G^+(x,t)\|_F^2\right)dt .
$$
As the box grows this tends to $\tfrac12\int_0^T B^2$ by dominated
convergence. For every sufficiently large box the average therefore
exceeds $c\log T/3$ with $c$ from (2). Infinitely many arbitrarily
distant bonds have diagonal at least $c\log T/4$. Choose them
successively so every cross entry with previous choices has modulus
at most $c\log T/(8m)$, possible by off-diagonal vanishing.
Diagonal dominance proves (1) with $b=c/8$. The last step does not
interchange the separation and thermodynamic limits and gives no
control of the required bond lengths.
