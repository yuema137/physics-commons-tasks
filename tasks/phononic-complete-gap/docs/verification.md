# Mathematical justification of the certificate checks

This document derives the continuum-to-finite certificate reduction. It is
not a claim that the continuum theory has been formalized in Lean. Exact
arithmetic establishes the submitted finite inequalities; the Hilbert-space
and spectral reductions below are mathematical parts of the checker design
that require scientific review.

## 1. Domain and spectrum

Let `L` contain the physical lattice vectors as columns. The cell is
`Y=L[0,1]^3`. Displacements belong to the complex space `V=H1_per(Y;C^3)`.
Write

    E_k u = sym(grad u + i u tensor k),
    a(u,v) = integral [lambda conj(tr E_k u) tr E_k v
                      + 2 mu conj(E_k u):E_k v],
    m(u,v) = integral rho conj(u).v.

Each specified material has rho>0, mu>0 and bulk modulus K=lambda+2mu/3>0.
The Lamé coefficient lambda may be negative. These conditions give positive
energy on symmetric strains. Periodic Korn
inequalities and compact embedding give a nonnegative self-adjoint elastic
operator with compact resolvent. Its eigenvalues `lambda_i=omega_i^2` are
ordered with complex multiplicity, including zero modes. A shift
`A=a+gamma*m`, `gamma>0`, is coercive. These facts also hold at Gamma; no
inverse of the unshifted operator is used.

## 2. Geometry and admissible fields

The checker normalizes the orientation of each nondegenerate tetrahedron.
All fractional-coordinate vertices must lie in the cube. Every internal
triangle occurs twice with opposite oriented incidence; every remaining face
is on the cube boundary and points outwards. The signed tetrahedron volumes
sum to one. Opposite boundary triangulations coincide by translation.

One way to justify coverage, rather than relying on volume alone, is to view
the positive tetrahedra as an oriented polyhedral 3-chain. Cancellation of
all internal faces makes its multiplicity locally constant throughout the
cube interior in the distributional sense. It is zero outside. Positivity
of tetrahedron volumes and total volume one then give multiplicity one almost
everywhere. Thus holes or volume overlaps cannot be concealed by a matching
volume sum. The face checks are essential to this argument.

The `periodic-affine` fields are continuous piecewise affine complex
functions. Values at all periodically equivalent vertices must agree exactly.
Consequently the displacement is in V. The symmetric piecewise affine stress
is periodic and in H(div); continuity across faces is stronger than the normal
continuity required for H(div). Integrals are polynomial, of degree at most
two, and are evaluated exactly using tetrahedral barycentric moments.

For `phase-fitted` fields, multiply nodal amplitudes by `exp(i*k*x_vertex)`,
interpolate to a physical affine field U, and set `u=exp(-i*k*x)*U`.
Periodic nodal amplitudes give the correct Bloch phase for U on opposite
faces, so u is exactly periodic. Moreover `E_k u=exp(-i*k*x)*sym(grad U)`.
Use the same construction for the stress; its shifted divergence is
`exp(-i*k*x)*div Sigma`. Common exponential factors cancel in every integral.
The integrands are again degree-two polynomials with transcendental nodal
coefficients. A rational Taylor polynomial plus its Lagrange remainder
encloses each phase; rounding those enclosures to rational centers/radii is
also outward. The checker propagates complex l1 error radii through all
operations. This is a second conforming certificate space for the same PDE.

For an enclosed Hermitian matrix with midpoint H and entry error bounds
e_ij, every Hermitian error has operator norm at most `max_i sum_j e_ij`.
Exact positive-definiteness of `H-radius*I` proves all enclosed matrices
positive definite. Applying this to a negated matrix proves negativity.
The phase precision is an input parameter, not a fixed error accepted as zero.

The geometry partition can be refined without changing its material
distribution. The field spaces are certificate spaces, not a replacement
finite-dimensional physical model.

## 3. Upper eigenvalue bound

For j submitted displacement fields, check that the Hermitian Gram matrix
of `a-u^2*m` is strictly negative definite. This also proves their complex
linear independence. The min-max principle implies `lambda_j < u^2`.

Complex Hermitian definiteness is necessary: treating a complex function and
its multiple by i as two independent modes would double the count wrongly.
The checker uses exact Hermitian LDL* with strictly positive real pivots.

## 4. A complementary spectral-count certificate

Suppose it is already known that at most m eigenvalues are strictly below T.
Choose `0<B<T` and `gamma>0`, and set

    R = T+gamma,
    tau = -(B+gamma)/(T-B) < 0.

Supply r=m-j pairs `(u_i,sigma_i)` of periodic displacements and symmetric
periodic H(div) stresses. Define `div_k sigma=div sigma+i sigma k` and

    H_ih = integral conj(sigma_i):C^(-1):sigma_h
           + integral conj(rho*u_i+div_k sigma_i).
                      (rho*u_h+div_k sigma_h)/(gamma*rho),
    M_ih = a(u_i,u_h) + (gamma-R)*m(u_i,u_h),
    N_ih = a(u_i,u_h) + (gamma-2R)*m(u_i,u_h) + R^2*H_ih.

The checker proves `M-tau*N` strictly negative definite. This implies that
at least r continuum eigenvalues lie strictly in `(B,T)`. Subtracting them
from the anchor count proves at most j eigenvalues below B, and hence
`lambda_(j+1)>=B`.

Here is a derivation that avoids assuming the scalar Laplace version of a
Lehmann–Goerisch theorem applies unchanged to elasticity.

Let `S:V->V` satisfy `A(Su,v)=m(u,v)`. In the A inner product S is positive,
self-adjoint and compact, with eigenvalues `1/(lambda_i+gamma)`. Define the
isometry into a product L2 space

    Dv = (C^(1/2) E_k v, sqrt(gamma*rho) v).

For a trial displacement u and stress sigma, put

    F = (C^(-1/2) sigma, (rho*u+div_k sigma)/sqrt(gamma*rho)).

Periodic integration by parts gives `<F,Dv>=m(u,v)`. Thus the projection of
F onto the range of D is `D(Su)`, and `||Su||_A^2<=||F||^2`. The corresponding
Gram inequality holds for every complex linear combination of trial pairs.

Consequently, if N0 is the Gram of `(I-R*S)u` in A, then `N>=N0` as Hermitian
forms. Since tau<0,

    M-tau*N0 <= M-tau*N < 0

on an r-dimensional complex trial space. This trial space is independent:
any combination giving u=0 has M=0 and `-tau*N>=0`, and so cannot be a
negative direction.

On an exact eigenvector the full-space form `M-tau*N0` has A-normalized value

    z - tau*z^2,    z=(lambda-T)/(lambda+gamma).

For `lambda>=0` this is negative exactly when `B<lambda<T`.
Its negative index is therefore the number of eigenvalues in `(B,T)`.
The min-max principle proves the stated count. No positive-definiteness
assumption on N or numerical generalized eigensolve is needed for this
direct inertia form of the certificate.

This is the complementary-energy idea behind Lehmann–Goerisch bounds,
expressed as an exact negative-subspace check. Stresses need not solve an
equilibrium equation exactly: the second term of H rigorously accounts for
their divergence residual. Omitting this term would invalidate the proof.

## 5. Anchors and homotopy

There are two accepted sources for the initial count.

**Constant-material comparison.** On the same torus, use K_min, mu_min,
rho_max among materials actually present. The comparator has Fourier wave
vectors `xi=2*pi*L^(-T)*n+k`, n in Z^3, with two transverse eigenvalues
`mu_min/rho_max*|xi|^2` and one longitudinal eigenvalue
`(K_min+4*mu_min/3)/rho_max*|xi|^2`. The actual eigenvalues are no lower
by min-max: isotropic energy is `2*mu*|dev epsilon|^2+K*|tr epsilon|^2`.
Both comparison moduli are positive even for negative Poisson ratios. Every comparator branch possibly below T is counted.

The enumeration is finite with a proved bound: if a branch can be below T,
`|xi|<sqrt(T*rho_max/mu_min)` and
`2*pi*n_i=a_i.(xi-k)`. Column norms bounded by their l1 norms and `2*pi>6`
give the integer search box used in the code. Rational Machin/alternating
series bounds enclose pi. An interval tie is included, making the count
conservative.

**Previously checked count at another material interpolation stage.** At
stage t, material constants equal `(1-t)*material_A+t*specified_material`, all
on the submitted geometry. If a previous node at t0 proves
`lambda_(m+1)>=B0`, let

    alpha = min over phases of [K(t)/K(t0), mu(t)/mu(t0)],
    beta  = max over phases of rho(t)/rho(t0).

Then `a_t>=alpha*a_t0`, `m_t<=beta*m_t0`, and min-max yields
`lambda_(m+1)(t)>=(alpha/beta)*B0`. The next anchor cannot exceed this value.
Only earlier nodes may be referenced, preventing circular assumptions.
The last node must concern stage t=1, the actual physical materials.

When no count improvement is requested (`r=0`), the new cutoff may only
decrease from the proven anchor; no trial fields are necessary.

## 6. Coverage of the whole continuous wave-vector domain

For all stable isotropic materials (mu>0 and K>0), let

    c_*^2 = max over phases (lambda+2*mu)/rho.

For every complex vector v and real h,

    C sym(v tensor h):conj(sym(v tensor h))
      = mu |v|^2 |h|^2 + (lambda+mu)|v.h|^2
      <= (lambda+2*mu)|v|^2|h|^2.

The energy-norm triangle inequality and min-max then give, without requiring
simple eigenvalues or differentiable branches,

    |omega_j(k+h)-omega_j(k)| <= c_* |h|.

The rational root box contains `2*pi*L^(-T)*[-1/2,1/2]^3`. A submitted binary
partition splits that root box exactly, so it cannot omit a sliver or an
interior region. Each leaf uses an already checked point k_s with
`omega_j(k_s)<u_s` and `omega_(j+1)(k_s)>=l_s`. If r_s is the maximum
distance to a box corner, the checker proves entirely in squared rational
arithmetic

    u_s<a<b<l_s,
    c_*^2*r_s^2 < min((a-u_s)^2,(l_s-b)^2).

This implies the requested gap at every k in the leaf. Periodicity of the
Bloch spectrum extends coverage from a reciprocal fundamental region to
all real k. All polarizations and all modes are accounted for by eigenvalue
counts, not by tracking selected branches.

## 7. Scope of implementation evidence

Finite arithmetic and geometry controls are exercised in tests. A successful
pointwise control proves its stated pointwise bounds. A numerical band plot
alone is insufficient. The second method in [cell-bracket.md](cell-bracket.md)
has now certified a nonempty full-3D composite gap through the main checker;
replay receipts and independent static scientific reviews are retained in
the package.

A conservative count anchor can be valid but unusable for a particular gap:
if it exceeds the actual number below T, the demanded number of modes in
(B,T) may not exist. Extra point sampling or more accurate stresses alone
cannot repair that count mismatch. The cell bracket avoids this obstacle
by proving a finite CR inertia bound with an explicit continuum error.

Both are sufficient certificate methods for the same broad physical target.
No theorem of eventual acceptance of every true gap by the original
point-certificate generator is asserted.

Related primary methods:

- https://arxiv.org/abs/1801.02561
- https://arxiv.org/abs/1602.08961
- https://publikationen.bibliothek.kit.edu/1000007941/246229
