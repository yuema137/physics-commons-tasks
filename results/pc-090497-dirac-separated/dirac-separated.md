# Strict Dirac–Coulomb contraction from a sufficiently separated molecule

**Partial result for [PC-90497](https://openrsi.foundation/openrsi-physics/commons/p/PC-090497/).**
Fix $m\ge2$ distinct points $a_i\in\mathbb R^3$ and charges $q_i>0$
with $\sum q_i\le1$. Put
$$
H_R=D_0-\sum_i q_i/|x-Ra_i|,\qquad E(R)=\lambda_1(H_R)
$$
in the distinguished realization, using the united atom at $R=0$.
Define
$$
q_*=\max_i q_i,\quad e_*=\sqrt{1-q_*^2},\quad
W_i=\sum_{j\ne i}\frac{q_j}{|a_i-a_j|},\qquad
W_*=\max_{q_i=q_*} W_i .
$$

**Theorem.** There is a finite $R_*$ depending on the data such that
$E(S)<E(R)$ for every $R\ge R_*$ and **every** $0\le S<R$.
In fact, at large $R$,
$$
E(R)=e_*-W_*/R+O(R^{-2}),\qquad
E'_\pm(R)=W_*/R^2+O(R^{-3}). \tag{1}
$$
Both one-sided derivatives are included; simplicity is not assumed.
Consequently for $R>S$ both sufficiently large,
$$
E(R)-E(S)\ge (W_*/2)(1/S-1/R).
$$
For **two** nuclei take $|a_1-a_2|=1$. Then $W_*=\min(q_1,q_2)$
and every contracted pair, up to rigid motion, is covered from such
an initial separation. The charges need not be small, unequal, or
bounded away from total charge one.

[Esteban–Lewin–Séré, Theorem 3](https://arxiv.org/abs/2203.13484v2)
gives the separated limit $e_*$, not a sign for arbitrarily small
changes of distance. [Ammari–Qiu](https://arxiv.org/abs/2610.28193v2)
prove the united-atom comparison. [Qian and Yu, PCR-4392](https://github.com/OpenRSI-Foundation/physics-commons/issues/4392)
treat arbitrary contractions from a compact noncolliding Bohr-scale
range for sufficiently weak charges. Here the initial scale is
unbounded above and the result applies at fixed relativistic charges.
For more than two centers we require a homothety, and even for two we
do not decide all intermediate initial separations.

## 1. Uniform binding on bounded intervals

We use the distinguished extension and Birman–Schwinger framework of
[Esteban–Lewin–Séré I](https://arxiv.org/abs/2003.04004v2) and
[Ammari–Qiu, (1.5), Theorems 1.1, 1.3 and §8](https://arxiv.org/abs/2610.28193v2).
For $R>0$ all atoms are strictly subcritical and $0<E(R)<1$.
We first show, without needing continuity at a critical collision, that
$$
\sup_{0\le S\le D} E(S)<e_* \qquad(0<D<\infty). \tag{2}
$$
Write $w_i=|x-Sa_i|^{-1/2}$ and $T_i=\sqrt{q_i}w_i$. For $S>0$
use the block Birman–Schwinger matrix
$B_{ij}(z)=T_i(D_0-z)^{-1}T_j$ on the direct sum of $m$ spinor spaces.
Its eigenvalue one gives a gap eigenfunction by applying the free
resolvent to $\sum_j T_j f_j$ for a block eigenvector $f$.
Indeed $T_j:H^{1/2}\to L^2$ is bounded by the fractional Hardy
inequality and multiplication acts dually into $H^{-1/2}$, so the
result is in $H^{1/2}$ and satisfies the distinguished equation.
Here and below an $H^{1/2}$ spinor with distributional Dirac–Coulomb
image in $L^2$ lies in the distinguished domain: pair against domain
vectors by $H^{1/2},H^{-1/2}$ duality and use self-adjointness.

At zero the norm is strictly below one. In fact the scalar matrix
of block norms is bounded by $(\sqrt{q_iq_j})_{ij}$, strictly off
the diagonal by the two-center estimate. Its top eigenvalue is
strictly less than $\sum q_i$ by the Rayleigh principle (equality
would require the strictly positive rank-one maximizing vector).
For $0\le z<e_*$ the diagonal blocks have norm at most
$q_*/\sqrt{1-z^2}<1$ and the off-diagonal blocks are compact, as
in the cited two-center result. Thus crossing one at the top of
the spectrum on this interval produces an eigenvalue, not essential
spectrum. The family is norm Lipschitz on $[0,e_*]$ uniformly in $S$,
by the free resolvent identity between the above Sobolev spaces and
translation invariance of the multiplier bounds.

At $z=e_*$ take a normalized hydrogenic ground spinor $\varphi$ at a
maximal center $i$, and use $u=T_i\varphi/\|T_i\varphi\|$ in block $i$.
The diagonal Rayleigh quotient is one, and for any fixed $j\ne i$
the block $j$ output has norm
$\|T_j\varphi\|/\|T_i\varphi\|$, uniformly bounded below for $S\le D$:
integrate on the unit ball about $Sa_i$, where
$|x-Sa_j|\le1+D|a_i-a_j|$. Adding a small fixed positive multiple
of that normalized output in block $j$ gives a Rayleigh quotient
at least $1+c_D$ since the other diagonal norm is at most one.
By the uniform Lipschitz bound the top is still above one at some
fixed $z<e_*$. This proves (2) for $S>0$; at zero the exact atomic
formula is strictly smaller as well. In particular $E(R)<e_*$ for
every finite $R$.

## 2. Localization and selection among competing centers

All subsequent estimates are uniform on the unit sphere of the lowest
eigenspace. Write $\Psi$ for such a vector and $d(x)=\min_i|x-Ra_i|$.
The free gap and the equation imply
$$
\|d\Psi\|_2\le C .
\tag{3}
$$
Indeed multiply by $b=\min(d,M)$, with $M$ arbitrary. The free image
$(D_0-E)b\Psi$ has norm at most $\sum q_i+1$ since $bV\le\sum q_i$
for the positive Coulomb sum $V$, and $|\nabla b|\le1$. This product
rule holds distributionally by Lipschitz approximation (the potential
times the spinor is locally integrable). The free graph domain is
$H^1$ by Fourier transformation, and $1-E\ge1-e_*>0$. Let $M$ increase.
On any region $d\ge cR$ the $L^2$ norm is therefore $O(R^{-1})$,
and so is the gradient norm there, by applying $D_0$ to a cutoff
equal to one there and zero on $d<cR/2$, with gradient $O(R^{-1})$.

Choose $\delta>0$ so the balls of radii $4\delta R$ about the nuclei
are disjoint. Use translated scaled cutoffs $\chi_i$ equal to one
out to $\delta R$ and zero beyond $2\delta R$, with derivative
$O(R^{-1})$. Let $A_i$ be the single-center operator at $Ra_i$.
The localized equation gives
$$
\|(A_i-E-W_i/R)\chi_i\Psi\|_2=O(R^{-2}). \tag{4}
$$
The commutator costs $O(R^{-2})$ by (3), while the other potentials
differ from their values at the center by $O(d/R^2)$ on this support.
The domain assertion of Section 1 applies. Conversely, cut off a
translated atomic ground state at a site attaining $W_*$ among the
maximal charges. The same computation gives an $O(R^{-2})$ residual
for $H_R$ at $e_*-W_*/R$, with norm tending to one; (3) for a single
atom follows in the same way. By the spectral theorem the nearby
spectrum is in the gap for large $R$, so
$$
E(R)\le e_*-W_*/R+O(R^{-2}).
$$
Since $\sum_i\|\chi_i\Psi\|^2=1-O(R^{-2})$, at least one norm is
bounded below. For that index (4) puts $E+W_i/R$ within $O(R^{-2})$
of atomic spectrum. It is nonnegative and at most $e_*+O(R^{-1})$,
so the only possibility for large $R$ is the isolated ground level
$e_*$ at a maximal charge. The upper bound then forces $W_i=W_*$.
This proves the energy part of (1). At every other site (not attaining
both maxima in this order), the spectral distance in (4) is at least
$c/R$, whence $\|\chi_i\Psi\|=O(R^{-1})$. In particular
$$
\sum_i W_i\|\chi_i\Psi\|^2=W_*+O(R^{-2}). \tag{5}
$$

## 3. Differentiating without differentiating a Coulomb pole

Fix large $R$ and use the change of variables $x\mapsto x+hX(x)$
with $X=\sum_i a_i\chi_i$. Pull $H_{R+h}$ back unitarily to the
$x$ coordinates including the square root Jacobian. Around each pole
this is an exact translation. The potential difference is a bounded
multiplier analytic in $h$ near zero: the moving singular term
cancels identically in its inner ball and elsewhere its distance
is bounded below by $\delta R$ at $h=0$. The derivative of the
negative potential is
$$
U'(x)=\sum_j q_j
\frac{(x-Ra_j)\cdot(X(x)-a_j)}{|x-Ra_j|^3}. \tag{6}
$$
In particular the apparently singular summand is zero near its pole.
The pulled-back kinetic difference is a symmetric first-order operator
supported on the cutoff annuli, analytic as a map from the graph
domain of $H_R$ to $L^2$. Indeed the chain rule gives first-order
coefficients from $(I+h\nabla X)^{-1}-I$ and zeroth-order coefficients
from the derivative of the logarithmic Jacobian multiplied by the
inverse matrix, with fixed Dirac matrices. Their derivatives at zero
are $O(R^{-1})$ and $O(R^{-2})$ respectively. Local $H^1$ on these
annuli is controlled by the graph norm by cutoff and the free equation.

Thus on the fixed domain the perturbation has relative bound tending
to zero with $h$; Kato–Rellich gives self-adjointness. Pushing forward
gives precisely the distinguished extension: the domain stays in
$H^{1/2}$ under the smooth bi-Lipschitz change, and the differential
expression agrees on smooth tests. Use uniqueness in
[Esteban–Lewin–Séré I, Theorem 1](https://arxiv.org/abs/2003.04004v2).
This is a real analytic family of type (A). By isolated-eigenvalue
perturbation theory (Kato, *Perturbation Theory for Linear Operators*,
Chapter VII), the possible branch slopes are the eigenvalues of the
compressed derivative on the full lowest eigenspace. The first level
locally follows the minimum of this finite cluster: use norm resolvent
continuity, isolation and the absence of negative gap spectrum, with
$E(R)>0$. Hence both one-sided slopes belong to this list.

For any normalized $\Psi$ in that eigenspace the kinetic derivative
has expectation $O(R^{-3})$ by the annular mass and gradient bounds
in Section 2. On $|x-Ra_i|\le\delta R$, (6) equals
$W_i/R^2+O(d/R^3)$ by the mean value theorem. Elsewhere it is
$O(R^{-2})$, with mass $O(R^{-2})$ outside all inner balls. Using
(3) and (5) gives
$$
\langle\Psi,U'\Psi\rangle= W_*/R^2+O(R^{-3}).
$$
This proves the derivative assertion of (1), independently of any
degeneracy or small splitting. Differentiating the energy asymptotic
alone would not justify this step.

Finally $W_*>0$. Integrate the derivative bound on compact intervals
above a sufficiently large $D$ (the finite branch description gives
local Lipschitz continuity). This gives the stated quantitative drop
for $R>S\ge D$. By (2) and the energy limit, all sufficiently large
$R$ also beat every $S\in[0,D]$ in the strict sense $E(R)>E(S)$.
This proves the theorem.
