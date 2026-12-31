# Stable tomography with position-dependent transfer between settings

This is a partial obstruction for [the complex unitary setting problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/3386).
We allow infinitely many independent detector profiles **within each
incoming subspace**. The profile seen elsewhere can depend on the position
at which a correction was made, and can change at every round. The key is
to propagate a measure of squared amplitudes rather than a single Gram
matrix. No limiting law of the original unitaries is prescribed.

## Statement and comparison

Use probability detectors \(X_j=[0,1]\) with Lebesgue measure (or standard
nonatomic probability spaces), and surjective complex unitaries \(U_j\)
from a common Hilbert space \(H\). The positive square-root change of
measure preserves all the modulus distances in the question.
Let \(H=\bigoplus_{j=1}^m E_j\) be an orthogonal decomposition with
projections \(R_j\), \(F_j=E_j^\perp\), \(S_j=I-R_j\).
On \(E_l\) define
\[
 B_l(a)=R_l U_l^*M_a U_l|_{E_l},\qquad
 \mathcal A_l=C^*(B_l(a):a\in L^\infty(X_l)).
\]
These are the **local** compressed masks, including the identity.
For every \(j\ne l\) let \(K_{jl}(t)\) be a strongly measurable
(Bochner) field in \(\mathcal A_l\), with
\[
 cI\le K_{jl}(t)\le CI,\qquad \int K_{jl}(t)\,dt=I,\qquad c>0.
\]
Assume that for every bounded mask \(b\) at detector \(j\),
\[
 S_j U_j^* M_b U_j|_{F_j}
 \equiv \bigoplus_{l\ne j}\int b(t)K_{jl}(t)\,dt                 \tag{1}
\]
modulo compact operators. There is no commutation requirement within
\(\mathcal A_l\).

**Theorem.** For \(2\le m\le4\), there are orthonormal pairs off any
prescribed finite-dimensional subspace with all modulus distances
arbitrarily small. In this class five is sharp: the orthogonal
Gaussian completion of [Yu and Qian, §4.2](https://github.com/hmyuuu/OP/blob/de00dead34851150af188b8d5a829bd7d4f46414/problems/PC-090388-l2-pure-state-tomography/proof.md)
has \(K_{jl}=I\) (the scalar compression follows by Gaussian independence
on weakly null orthonormal sequences, or Bessel on centered quadratic
coordinates). This sharpness is **only within the stated class**.
[Liehr, Omer, Pineau and Taylor, Theorem 2](https://arxiv.org/abs/2612.01251v2)
(20 December 2026) give three uniformly stable unitary settings on a
nonatomic space with separable \(L^2\), including our detector space.
Together with the two-setting obstruction this puts the unrestricted
minimum at three.

The closest result is [Titov, Theorem A and §§2–3](https://github.com/DTitovAI/physics-commons-research/blob/48d529d715bc1485d1f4841ca09edfd5f7cb8087/pc-90388-detector-profiles/submission/proof.md),
allowing a scalar density per incoming label, even with zeros and
unbounded values, and pairwise compact rather than zero overlaps.
Our hypotheses are different, not a superset in these respects. We remove
the finite profile restriction in the orthogonal bounded positive case.
Below even a change of exceptional subspaces cannot fit our example into
that theorem. The earlier alternating-reflection criterion is for triples,
not quartets. We use Titov's ordered arrays and the scalar equalizer of
Yu and Qian. The new issue is that ordinary orthogonality of successive
corrections does **not** imply uncorrelated incoming noise under (1).

## Local symbols

At each \(l\) there is a contractive unital star homomorphism
\(\sigma_l:\mathcal A_l\to L^\infty(X_l)\) taking \(B_l(a)\) to \(a\).
Indeed \(F_l\) is diffuse at \(l\): the norm of restriction to sets \(D\)
on its output unit ball tends to zero with \(|D|\). Otherwise subtract a
weak subsequential limit from violating vectors, retaining a violation
on shrinking sets. For the resulting bounded weakly null sequence (1)
bounds the limsup of squared mass on any fixed set \(G\) by
\(C|G|\limsup\|v_n\|^2\). Use a union of a subsequence of the violating
sets of arbitrarily small total measure.

Thus vectors supported at \(l\) on shrinking sets are within \(o(1)\)
of \(E_l\) by duality, uniformly for unit vectors. Multiplication by any
fixed finite string of bounded masks keeps the support there. Consequently
on such vectors each polynomial in compressed masks acts up to \(o(1)\)
as the same polynomial in the masks themselves, after projecting the
input to \(E_l\) and identifying output by \(U_l\). Testing on arbitrarily
small positive-measure subsets near the essential supremum proves
contractivity of substitution, hence well-definedness and extension by
norm closure. This proof also works for noncommuting words.
Write \(k_{jl}(t,\cdot)=\sigma_l(K_{jl}(t))\); measurable representatives
exist by simple-function approximation in Bochner norm. These kernels have
the same bounds and integrate in \(t\) to one a.e.

## Ordered comparison with operator-valued covariance

We specify the changes to [Titov's array lemma, §§1–5](https://github.com/DTitovAI/physics-commons-research/blob/769dfb683932109e0469d3262c4f90f861ed584b/pc-90388-detector-masks/arrays.md)
and his Theorem A, §2. Inner products are linear in the first variable.
For each \(N\) take bounded arrays with \(N\) natural-number indices
in the Hilbert quotient given by iterated free ultralimits of inner
products, last index first. Write \(P_r\) for weak averaging of the suffix
after index \(r\), \(\Delta_r=P_r-P_{r-1}\). Fixed operators lift and
commute with these projections; compacts vanish off the constant base
\(P_0\). Use regular columns as in the array lemma: off the base, uniformly
bounded and Lipschitz in a uniform spherical seed in \(\mathbb C^{N^3}\),
equivariant for its common phase, with uniformly vanishing largest
root-mean-square change on replacing one index (copied immediately after
it, sharing the suffix). In particular
\(\max_r\|\Delta_r x\|\to0\) by (A1) there. As in that lemma allow bounded
columns approximable to arbitrary accuracy in seed probability by regular
ones. All asymptotic array comparisons below are in that probability as
\(N\to\infty\).

For a fixed tuple in \(F_j\), the joint outputs tested by bounded Lipschitz
functions with any fixed detector mask of modulus at most one (uniform
over these masks, independent of indices) are approximated by a centered
circular Gaussian tuple at \(t\) of covariance
\[
 \Gamma_{ab}(t)=\sum_{l\ne j}
 \langle K_{jl}(t)R_l x_a,R_l x_b\rangle .                    \tag{2}
\]
Here the operators act on arrays. To verify the extension, for a fixed
linear combination \(x\) use \(h_r=\Delta_r x\) and put
\(\gamma_r(t)=\sum_{l\ne j}\langle K_{jl}(t)R_l h_r,R_l h_r\rangle\).
For any bounded earlier-prefix mask \(b\), including dependence on \(t\),
ordered expectation (detector integral and index limits) satisfies
\[
 \mathbf E[bU_j h_r]=0,\qquad
 \mathbf E[b|U_j h_r|^2]=\mathbf E[b\gamma_r].
\]
At a fixed prefix this is weak nullity and (1). For a simple field the
finitely many prefix scalar quadratic forms can be replaced by their
ordered limits in limiting mean absolute value. For general fields the
error is bounded by the mask bound times the squared representative
bound times the integrated operator-norm approximation error. This
justifies the replacement even for prefix-dependent masks.

Now \(0\le\gamma_r\le C\|h_r\|^2\), and the variances add pointwise
by commutation with \(\Delta_r\). For clarity, the complex-square estimate
in the array lemma uses only this upper bound: after dividing the pairing
on a prefix cell by its probability, the bilinear form on level \(r\)
has norm at most \(C\) by Cauchy–Schwarz. Its diagonal on \(h_r\) has
seed mean zero by phase equivariance and local Lipschitz bound
\(2CL\|h_r\|\) for seed Lipschitz constant \(L\). Spherical Poincaré,
weighting by cell probabilities and summing in \(r\), costs
\(O(\sqrt{N/N^3})\). The finite-net and common partition argument in
§3 of the lemma gives the same bound for the supremum over prefix masks.
Expanding the characteristic exponential from the last index down thus
leaves factors \(1-\gamma_r(t)/4\) for the real part; the summed Taylor
tails vanish by diffuseness applied to normalized increments and
\(\sum_r\|h_r\|^2=O(1)\). Their product differs uniformly by \(o(1)\)
from the Gaussian characteristic function. The bounded-test extension
of §4 follows by truncation and trigonometric approximation. Passage to
approximants uses (2) and the integrated covariance of differences, which
is exactly the squared array norm. This proves the claimed comparison.

We need a strengthened version of the nonlinear projection consequence.
Suppose incoming columns in \(F_j\) have covariance (2) tending in
\(L^1(dt)\) to a deterministic model. A common-phase equivariant
square-integrable local rule \(\Phi\) of that Gaussian tuple, centered
and orthogonal to each linear coordinate **at each detector point**,
can be realized up to vanishing error by a column \(y\) in \(E_j\) off
the base. Moreover, for every fixed bounded \(a\),
\[
 \|S_j U_j^* M_a U_j y\|=o(1).                              \tag{3}
\]
Indeed approximate by bounded equivariant Lipschitz rules simple in
the detector variable as in Titov's §2. The base of the pullback is
negligible by the uniform mask comparison against truncated base tests
(tail cost bounded by rule supremum divided by cutoff). For the
off-base \(F_j\) component of the masked pullback include that component
as one further regular or approximable column. Its pairing with the
masked rule is its squared norm. In (2) joint Gaussian regression makes
the pairing with the ideal masked rule zero, even for singular covariance.
For precision, the joint covariance fields are precompact in \(L^1\):
approximate the finitely many operator fields by simple fields, uniformly
in bounded columns. Thus along converging covariance subsequences the
truncated comparison passes to the limiting model, with first-moment
tails controlled by the second moments. Cauchy–Schwarz bounds the remaining
pairing by the model approximation error times the mask bound and the
component norm. This argument is uniform along sequences with incoming
covariance tending to the model, hence gives the estimate in probability.
First take \(a=1\) to project the rule into \(E_j\), then apply the same
argument before projection for any fixed \(a\). The change is negligible.
Use the slow diagonal of bounded approximations and radial norm clipping
of Titov's §2; for a fixed mask one can equivalently compare the resulting
column to each fixed approximation and then let its error decrease.
Only fixed bounded Lipschitz approximants are applied to actual arrays.

It follows by induction on words using (3) for products of masks, then
by norm approximation, that
\[
 U_j T y=M_{\sigma_j(T)} U_j y+o(1)\quad(T\in\mathcal A_j).  \tag{4}
\]
Indeed each intermediate uncompressed product on the right loses
negligible norm on reprojecting. For two such columns \(y,y'\), the
pairing with \(T\) therefore tends to the integral of the symbol times
their conditional model pairing. This follows first for bounded rule
approximants by (2), then by \(L^2\) approximation. For \(T=K_{ij}(t)\)
the convergence is in \(L^1(dt)\) in probability by simple-field
approximation. This is the step that permits repeated transport without
assuming scalar masks.

## Moving the intensities

Put \(s=m-1\). At each label initialize two unit columns and one auxiliary
unit column by the disjoint shrinking-support arrays of Titov §3:
use \(N^{-1/2}\sum_{r=1}^N\sum_{h=1}^{N^3}\zeta_h v_{r,h,i_r}\)
with all \(v\)'s pullbacks of distinct normalized disjoint indicators at
that label. These are regular and belong to \(E_j\) in the array space
by diffuseness. Choose all sets for a label from a disjoint sequence
on which the averages of every symbol in a countable list converge.
Use the symbols of all values of simple approximants to outgoing fields;
diagonal subselection suffices. Thus at detector \(i\ne j\) all three
columns from \(j\) have the same limiting variance \(p_{ij,0}(t)\),
with zero mutual covariance by disjointness and local substitution on
shrinking supports. The limiting profiles are between \(c,C\) and integrate
to one by (1) and simple approximation. Pairings with any bounded local
rule vanish by shrinking support, also after local masks.

Denote the two columns at level \(q\) and label \(j\) by \(f_{q,j}\).
Inductively define the incoming variance and outgoing profiles by
\[
 D_{j,q}=\sum_{l\ne j}p_{jl,q},\qquad
 p_{ij,q+1}(t)=\int k_{ij}(t,u)D_{j,q}(u)\,du/s .
\]
Every profile integrates to one, and \(sc\le D_{j,q}\le sC\).
At detector \(j\), sum the incoming model pairs of level \(q\), divide
by \(\sqrt{D_{j,q}}\), and call the result \(Z_q\). The analogous
normalized auxiliary sum supplies independent fair signs by the binary
digits of its circular Gaussian radial probability transform. At each
point the \(Z_q\) are independent standard circular pairs independent
of the auxiliary, by the covariance induction below.

Start \(a_0=0\). Apply exactly the [scalar equalizer in Titov §3](https://github.com/DTitovAI/physics-commons-research/blob/48d529d715bc1485d1f4841ca09edfd5f7cb8087/pc-90388-detector-profiles/submission/proof.md)
to the equal-modulus pair \(a_q/\sqrt{D_{j,q}}\), noise \(Z_q\) and
a fresh sign. It produces \(W\) centered conditionally on the past,
orthogonal to its own fresh noise coordinate, with conditional second
moment \(1/s\) per component. Set
\[
 f_{q+1,j}\ \text{by the local rule }\sqrt{D_{j,q}}W,\qquad
 a_{q+1}=a_q+\sqrt{D_{j,q}}(Z_q+W).
\]
Thus \(a_{q+1}\) has equal moduli. Importantly the old accumulated pair
is divided by the **current** standard deviation before equalizing.

At each point separate channel rotations give zero cross-channel pairings
and orthogonality to the auxiliary (even conditioning on its value for the
rotation argument). Conditional centering against the past uses only
previously consumed signs. Regression on the fresh sum gives orthogonality
to each fresh constituent. Hence the rule qualifies for (3), has local
variance \(D_{j,q}/s\), and is conditionally orthogonal to all earlier
local corrections. Initial local columns use the shrinking-support
argument. Equation (4) now gives precisely the displayed outgoing
profiles and **zero** outgoing cross covariances with all previous rounds,
the auxiliary and the other channel. Different labels have zero cross
covariance by (1). This closes the induction for every fixed number of
rounds; earlier local rules ignore future coordinates. All coefficients
are deterministic bounded functions for fixed rounds, and approximation
by rules simple in the detector variable is as above.

Sum the pairs over labels and levels \(0,\ldots,R\), dividing by
\(\sqrt{m(R+1)}\). Their Gram tends to the identity by the local
pairings and label orthogonality. At \(j\) delete the initial local pair
and the last incoming pairs. What remains before normalization has model
value \(a_R\), hence vanishing modulus difference in the limit, using
bounded rule approximation and diffuseness for incoming linear tails.
The removed terms cost at most
\(2(1+\sqrt{s})/\sqrt{m(R+1)}\) in modulus distance in the limit.
Take \(R\) large, then the array size large. The finitely many inequalities
with slack hold for a common seed and transfer to actual indices by the
ordered limits. Projection away from a prescribed finite-dimensional
space costs arbitrarily little off the base, and inverse Gram square
root normalization gives the required orthonormal pair.

## A quartet not representable by finitely many label profiles

Take four infinite-dimensional separable summands. At each output use
an independent uniform variable \(x\in[0,1]\) and countably many independent
uniform circle coordinates \(z_{ln}\) for \(l\ne j\). Put
\[
 k(x,r)=1+\sum_{a\ge1}2^{-a-2}\cos(2\pi a x)\cos(2\pi a r).
\]
This continuous kernel is between \(3/4\) and \(5/4\) and integrates
to one in \(x\). Let \(r_n\) be a sequence dense with infinite visits
to every interval. Map the \(n\)-th basis vector of \(E_l\), \(l\ne j\),
to \(z_{ln}\sqrt{k(x,r_n)}\). This is an orthonormal family. On its
orthogonal complement compress multiplication by \(x\), obtaining a
positive contraction \(T_j\). It has essential spectrum \([0,1]\):
functions of \(x\) alone give a reducing multiplication summand.
Choose the unitary completion from \(E_j\) so that \(B_j(x)\) differs
from \(\operatorname{diag}(r_n)\) by a compact operator. Indeed the
Weyl–von Neumann theorem diagonalizes \(T_j\) modulo compacts; both
diagonal lists have every point of the interval as a limit point and
no other essential spectrum, so alternating back-and-forth matching
with errors tending to zero gives the required permutation.

For (1) take \(K_{jl}(t)=k(x(t),B_l(x))\) by continuous functional
calculus. Diagonal entries of the actual compression agree modulo
compacts by that calculus. Off-diagonal entries are square summable:
the characters \(z_{ln}\bar z_{bh}\) for distinct ordered indices are
orthonormal in the circle variables, and Cauchy–Schwarz in \(x\) with
the uniformly bounded weights followed by Bessel gives the assertion.

Finally take normalized indicators of shrinking \(x\)-intervals about
any \(r\in(0,1/2)\) at detector \(l\), pulled back to \(H\). They lie
in \(E_l\), are weakly null, and are approximate eigenvectors of
\(B_l(x)\) at \(r\). Thus at each other detector they converge in
intensity against every fixed mask to \(k(x,r)\) by (1). These profiles
have infinite-dimensional span by cosine orthogonality. In any alternative
decomposition of Titov's Theorem A such concentrating sequences must
approach its exceptional space at \(l\) by diffuseness, and hence its
complement at each other detector by compact products. They would all
have the **same** profile there, impossible even under equivalent changes
of measure. The same argument precludes any finite span of limiting
profiles there. Nor can one sequence concentrate at two settings, by
diffuseness and orthogonality of the present summands. The transferred
profiles are everywhere positive.

The example also avoids the character test of
[Theorem 1 here](https://github.com/OpenRSI-Foundation/physics-commons/issues/3577)
by the argument in Titov §5. Indeed for any fixed phase mask, the
compression to \(F_j\) of detector conjugation times that mask is compact:
use the same Bessel estimate with products of two circle characters,
now of multiplicity at most two. If the test supplied weakly null
unit sequences \(u_n,v_n\) with the masked conjugations taking \(v_n\)
to phase multiples of \(u_n\) up to vanishing errors at all settings,
we would have \(\|S_j u_n\|\le\|R_j v_n\|+o(1)\). Summing squares
would give \(3\le1\).

Thus a stable triple or quartet must violate at least one hypothesis
of our theorem. In particular, under the other hypotheses it cannot
satisfy the local mask algebra relation (1).
