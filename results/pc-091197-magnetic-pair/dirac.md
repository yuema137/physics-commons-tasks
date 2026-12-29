# Exact multiplicity and regular constraints at the magnetic pair threshold

Partial result for [PC-91197](https://openrsi.foundation/openrsi-physics/commons/p/PC-091197/).
Use the question's \(E,E_*,Z,I_2\), with the potential topology
\(\|A\|_3+\|dA\|_{3/2}\). The following uses the sharp conformal
curl theorem of [Wang and Zhang, Theorem 1.3 and Remark 5.2](https://arxiv.org/abs/2607.23827v3).

* At **every** admissible field with \(E\le 2E_*\) and at least two
  modes, the first variation on **any** two-dimensional mode space
  spans all Hermitian two-by-two matrices, even using only smooth
  compactly supported real potential variations.
* If there are more than two modes, arbitrarily small such
  perturbations give **exactly two** modes and **strictly lower**
  cost. In particular every attained pair minimum, including at
  equality, has exactly two modes. Locally there the constraint is
  a regular real codimension-four manifold.
* The infimum is unchanged on restricting to smooth compactly
  supported potentials with exactly two modes. Any strict binding
  example, even with high multiplicity and only critical regularity,
  gives one in this class. At an attained minimum the field obeys
  a two-spinor Euler equation given below.

[Zhang and Cui, Sections 6–14 and 18](https://github.com/DelicateNorman/magnetic-pair-threshold/blob/c96959fd78e596b4942a6b60a47ca082d68e2c54/proof.md)
construct smooth compactly supported exact pairs approaching the
threshold from above by symmetry, and give compactness at strict
binding with **at least** two modes in the critical class. That does
not allow smoothing a hypothetical cheaper field while preserving
the two zero eigenvalues. The [special-family investigation](https://github.com/OpenRSI-Foundation/physics-commons/issues/11329)
does not give this perturbation statement either. Here there is no
symmetry or prior multiplicity assumption beyond feasibility. In
particular no higher-multiplicity stratum can hide a minimizing
bound state. We do not determine whether the regular two-mode
problem binds.

## Functional setting

Work on the unit round three-sphere by stereographic conformal
covariance. The potential is a real one-form, and the \(L^3\)
potential, \(L^{3/2}\) curvature and \(L^3\) spinor norms are
invariant (spinor conformal weight one). Write \(D_A=D-c(A)\)
with \(c\) Hermitian Pauli multiplication. The missing point is
removable in both distributional equations: a radial cutoff on
an annulus of radius \(r\) has derivative of \(L^{3/2}\) norm
\(O(r)\), paired with an \(L^3\) field or spinor. Compactly
supported tests below avoid this point.

The operator is self-adjoint on \(H^1\) with compact resolvent:
multiplication by \(A\) has arbitrarily small relative bound by
splitting off a bounded part and using \(H^1\subset L^6\). Its
kernel is exactly the distributional \(L^3\) kernel. Indeed write
\(A=A_b+A_s\) with \(A_b\) bounded, \(A_s\) small in \(L^3\).
Then \(D^{-1}c(A_s)\) is a contraction on both \(L^3,L^6\) by
elliptic Sobolev estimates (the free round Dirac operator is
invertible). The term \(D^{-1}c(A_b)\psi\) belongs to \(L^6\)
for \(\psi\in L^3\), so Neumann inversion gives \(L^6\), then
the equation gives \(H^1\).

## A support-sensitive input

For any nonzero mode \(\psi\), \(f=|\psi|\), \(\omega=2\pi^2\),
we need
\[
 \int f |dA|\ \ge\ 3\omega^{2/3}\|f\|_3.                     \tag{1}
\]
In particular the cost on \(\{f>0\}\) alone is at least \(E_*\),
and equality there forces \(f>0\) almost everywhere. This is
the pre-Hölder form of Wang and Zhang's Section 8 argument. We
give details for rough fields so no nodal-set regularity or unique
continuation at the critical exponent is needed.

Use their notation \(S\) for the symmetric part of the normalized
spinor derivative matrix and \(\alpha\) for the spin current one-form
divided by \(f\), zero at \(f=0\) (an overall sign is immaterial).
Thus \(|\alpha|=f\), \(d^*(f\alpha)=0\) by the Dirac equation,
and \(\alpha\in H^1\) by the Lipschitz homogeneous formula.
Their pointwise algebra (8.11), (8.16) gives almost everywhere
on \(f>0\)
\[
 |\nabla^A\psi|^2=\tfrac32|df|^2+f^2|S|^2,\qquad
 |d\alpha|^2\le\tfrac83 f^2|S|^2 .
\]
These identities involve only first jets, so hold by the Sobolev
chain rule on truncations \(f>1/k\); weak derivatives vanish a.e.
on the zero set. The integrated magnetic Lichnerowicz formula
extends to \(H^1\) tests by density: the curvature pairs with
products of \(L^6\) functions, and smooth approximations of the
potential converge in the graph norm by chart mollification.
Testing with \(\psi/\sqrt{f^2+\epsilon^2}\) as in (8.32), the
curvature term is bounded by \(\int f|dA|\). Dropping the
nonnegative regularization remainder and using monotone convergence
gives
\[
 \int f|dA|\ge 2\int |d\sqrt f|^2+\tfrac32\int f
                      +\tfrac38\int f^{-1}|d\alpha|^2 .       \tag{2}
\]
Here the last integrand is zero on \(f=0\); the gradient bound
for \(\sqrt f\) follows by truncating away from zero, using
\(\int_{f>0} f^{-1}|df|^2<\infty\).

For clarity, apply the sharp curl spectral bound to a **smooth**
positive conformal factor \(w\), metric \(w^2g\). Hodge projection
off exact forms and the gaps for both curl signs give
\[
 \int w^{-1}|d\alpha|^2\ge
 \frac{4\omega^{2/3}}{(\int w^3)^{2/3}}
 \inf_p\int w|\alpha+dp|^2
 \ \ge\ \frac{4\omega^{2/3}}{(\int w^3)^{2/3}}
 \frac{(\int f^3)^2}{\int w^{-1} f^4}.
\]
The second inequality tests against the divergence-free \(f\alpha\)
by Cauchy–Schwarz. Smooth \(p\) suffice by density. Approximate
\(f+\epsilon\) by smooth \(w\ge\epsilon\) in \(L^3\) and a.e.;
both inverse-weight integrals pass by domination since \(f\in L^6\).
Now decrease \(\epsilon\) to zero. Thus the last term of (2)
is at least \(\tfrac32\omega^{2/3}\|f\|_3\). The first two terms
give the same lower bound by sharp spherical Sobolev, proving (1).
Equality in the support cost forces equality in this Sobolev
inequality, whose nonzero nonnegative optimizers are strictly
positive. In particular **two modes with disjoint nonzero sets
modulo null sets are impossible at cost at most \(2E_*\)**.

## Two-mode transversality

Write \(V=\ker D_A\), \(m=\dim V\). Let \(\mathcal L\) be the
real linear space of compressions of \(-c(a)\) to \(V\) for real
smooth tests supported away from the missing point. A Hermitian
annihilator of this space, diagonalized in a mode basis, means
\(\sum_j\lambda_j J(\psi_j)=0\) a.e., where
\(J(\psi)=\psi^\dagger\sigma\psi\) in an orthonormal frame.
No nonzero semidefinite annihilator exists: pair with \(*dA\)
and use the integrated Lichnerowicz identity. For every nonzero
mode the pairing has the same strict sign, its absolute value
being \(\int(|\nabla^A\psi|^2+\tfrac32|\psi|^2)\).

Nor is there an indefinite rank-two annihilator. Absorbing positive
scales it would say \(J(\psi)=J(\chi)\) for independent modes.
By the Pauli rank-one projector formula the norms coincide and
\(\chi=q\psi\) with \(|q|=1\) wherever \(\psi\ne0\).
There \(dq=0\) a.e.: use \(q=\psi^\dagger\chi/|\psi|^2\) on
truncated sets and subtract the Dirac equations. The one-form
\(-i\bar q\,dq\) is real, and multiplication by a nonzero real
covector is invertible.

One cannot simply infer that the phase is globally constant.
Instead for any smooth function \(F\) on the circle,
\(F(q)\psi\), continued by zero, is another mode. Indeed use
a bounded smooth extension of \(F\) with bounded derivative and
first multiply by a cutoff in \(f\) zero below \(\epsilon\) and
one above \(2\epsilon\). The extra derivative term is bounded
in magnitude by \(C|df|{\bf1}_{\epsilon<f<2\epsilon}\), tending
to zero in \(L^2\). The quotient rule here can be implemented
by dividing both spinors by \(\max(f,\epsilon)\) before taking
their inner product; the normalized factors are bounded Sobolev
functions. If \(q\) is not essentially constant, two disjoint
arcs with positive phase measure give nonzero modes with disjoint
supports in the a.e. sense, contrary to (1). A constant phase
contradicts independence.

Consequently the compression of \(\mathcal L\) to **each** complex
two-plane is all of \({\rm Herm}(2)\): otherwise extend a nonzero
annihilator by zero. Both annihilator exclusions pass to arbitrary
subspace compressions.

## Splitting higher multiplicities

We show for \(m>2\) that the elements of \(\mathcal L\) of nullity
exactly two span \(\mathcal L\) over the reals. Two ingredients
are important. First, \(\mathcal L\) is spanned by matrices of
rank at most two: at common Lebesgue points the matrices of local
Pauli pairings are limits of compressions using approximate delta
tests and hence belong to the finite-dimensional image. They
factor through the two-dimensional spinor fibre, and their span
contains the integrals defining the image. This property also
passes to subspace compressions.

Second, if \(M\in\mathcal L\) has kernel \(W\) of dimension \(k>2\)
and \(B\in\mathcal L\) compresses on \(W\) to a matrix with
kernel \(U\) of dimension two, then \(M\) is a limit of nullity-two
elements. Indeed take \(M+t(B+\sum x_j C_j)\) with the four
\(C_j\) compressing to a basis on \(U\). Eliminate \(W^\perp\)
by Schur complement, divide by \(t\), then eliminate
\(W\ominus U\). The resulting two-by-two matrix extends smoothly
to \(t=0,x=0\), vanishes there and has invertible \(x\)-derivative
by the basis property (the off-diagonal blocks at the second
elimination vanish at the base point). Solve for \(x(t)\) by
the implicit function theorem. Both eliminated blocks are
invertible for small nonzero \(t\).

For the induction base \(m=3\), the annihilator has dimension
at most one: a real two-plane of Hermitian three-by-three matrices
contains a nonzero singular matrix by oddness of the determinant
on its circle, excluded above. For full image the assertion follows
from rank-one projectors. Otherwise the image is the hyperplane
orthogonal to an invertible indefinite \(H\). It is spanned by
\(vv^\dagger\) with \(v^\dagger H v=0\). Indeed reduce \(H\)
by congruence and sign to \({\rm diag}(1,1,-1)\); any Hermitian
form vanishing on all \((u,1)\), \(|u|=1\), has zero mixed block
by varying the phase of \(u\), and scalar upper block opposite
to its last entry. This proves the span claim by duality.
For \(m\ge4\), each nonzero generator of rank at most two either
already has nullity two or has a kernel of dimension between
three and \(m-1\). Apply induction to the compressed image there
and the preceding Schur argument. A linear span in finite dimension
is closed, completing the induction.

## Descent, approximation and the Euler equation

Near \(A\), eliminate \(V^\perp\) from \(D_{A+a}\) using the bounded
inverse on that complement from \(L^2\) to \(H^1\). It persists
for small \(L^3\) perturbations by Neumann series. The Schur matrix
\(F(a)\) on \(V\) is Hermitian, real analytic, has the exact kernel
dimension of \(D_{A+a}\), and has derivative the compression
\(L(a)\) of \(-c(a)\). For \(m=2\) this immediately proves the
regular manifold statement.

For \(m>2\), every smooth test \(a\) with \(L(a)\) of nullity
two is tangent to a curve giving exactly two modes off its origin:
apply the implicit function theorem to
\(F(t(a+\sum x_j a_j))/t\) after eliminating the complement of
\(\ker L(a)\) inside \(V\), with four tests spanning that kernel's
Hermitian block as above. These tangent directions span **all**
smooth tests: their images span by the lemma, and every test in
the kernel of \(L\) is a difference of two such directions.
The cost derivative cannot vanish on all tests. Indeed they are
dense in the potential graph norm: after smoothing on the sphere,
cut off near the missing point, with derivative error \(O(r)\)
in \(L^{3/2}\) for each fixed smooth potential. The derivative on
\(A\) itself is \(3E(A)/2>0\). Hence some curve, with sign chosen,
strictly lowers the cost. This proves the asserted descent.

At exactly two modes approximate \(A\) in graph norm by smooth
compactly supported potentials and use the same four test directions
to correct each approximation to \(F=0\), with corrections tending
to zero by the implicit function theorem. Thus if \(I_2<2E_*\),
apply descent as needed and then approximation to a minimizing
sequence below threshold. At equality use the separated construction
of Zhang and Cui cited above. This proves the infimum assertion.

Finally at an attained minimum \(m=2\) by descent and the known
upper bound. The cost derivative factors through the surjective
\(L\) by constrained stationarity. Diagonalizing its Hermitian
multiplier gives an orthonormal spherical mode basis and real
constants \(\lambda_1,\lambda_2\), not both zero, such that
\[
 d^*(|dA|^{-1/2}dA)=
      \lambda_1 J(\psi_1)^\flat+\lambda_2 J(\psi_2)^\flat
\]
weakly, with the left flux zero at zero curvature and normalization
absorbed in the constants. No sign of the multipliers or smoothness
of the minimizer is presumed. The remaining comparison is the cost
of a regular exact pair against the split threshold.
