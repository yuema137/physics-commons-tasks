# Next lower-bound route to investigate

Historical design notes written before implementation. The CR route is now
implemented and independently reviewed; a nonempty composite gap has passed
the main checker. Current statements and proof are in cell-bracket.md. The
preimplementation status paragraphs below are retained as development history.

## Why the present anchor can be too weak

The complementary count certificate is only as useful as its anchor. A
constant-soft-stiffness, maximum-density comparator may permit many more
low-frequency modes than the actual composite. One cannot simply substitute
the number of eigenvectors returned by a finite-element solver for this
count. Tightening approximate eigenvectors alone does not repair a large
count overestimate.

Material homotopy is an accepted way to transport a proved bound and can
improve anchors, but the current generator has not produced a chain for the
composite candidate. A more direct, convergent lower enclosure would be useful.

## A possible nonconforming formulation preserving the continuum model

For a physical quasiperiodic displacement U, and a globally constant
`mu0=min(mu)`, periodic integration gives

    integral 2|sym grad U|^2 = integral |grad U|^2 + |div U|^2.

Thus the original elastic energy equals, on the Bloch space,

    b(U,U) = integral mu0|grad U|^2
              + (lambda(x)+mu0)|div U|^2
              + 2(mu(x)-mu0)|sym grad U|^2.

This is uniformly coercive in the full gradient and has coefficients
constant on material-fitted tetrahedra. Unlike a naive nonconforming
symmetric-gradient form, it controls all broken-gradient components.

Let I be componentwise Crouzeix–Raviart interpolation, defined by face
averages, with the appropriate Bloch phase on paired exterior faces.
The gradient of I U is the cell average of grad U. Consequently

    b_h(U-IU, v_h)=0

for affine v_h on each tetrahedron. The proof uses material-fitted elements;
it is not valid if a coefficient jump is hidden within an element.

For w=U-IU, the average on every face vanishes. On a tetrahedron T with
centroid x0 and diameter h, the divergence theorem gives

    3 integral_T w = -integral_T (x-x0).grad w.

Combining this with the convex-domain Poincare inequality for w minus its
cell average gives the conservative bound

    ||w||_L2(T)^2 <= h^2*(1/pi^2+1/120)*||grad w||_L2(T)^2.

Here the second constant follows from the exact simplex second moment:
`average |x-x0|^2 <= 3*h^2/40`, then division by 3^2. Hence a computable
weighted interpolation bound is

    ||U-IU||_m^2 <= C_h^2*b_h(U-IU,U-IU),
    C_h^2 = (1/pi^2+1/120)*max_T(rho_T*h_T^2)/mu0.

Rational pi enclosures make this constant rigorous. Sharper elementwise
constants or local estimates would reduce cost; a fitted numerical error
constant would not be a valid substitute.

The standard interpolation/min-max argument then suggests the all-index bound

    lambda_h,j/(1+C_h^2*lambda_h,j) <= lambda_j,

where lambda_h,j is the eigenvalue of the nonconforming b_h/m pencil.
One can check the algebra without assuming eigenfunction smoothness: if I
loses rank on the first j exact eigenspace, then lambda_j>=1/C_h^2 and the
bound is automatic. Otherwise min-max on its image and
`||IU||_m >= ||U||_m-C_h*sqrt(b_h(U-IU,U-IU))` give
`lambda_h,j<=lambda_j/(1-C_h^2*lambda_j)` whenever
`lambda_j<1/C_h^2`, which rearranges to the displayed bound.

These observations require independent checking of the complex Bloch
interpolation space, the functional-analytic hypotheses and the convergence
argument before implementation or a completeness claim.

## Remaining numerical certification work

The nonconforming matrix is much larger than the few-mode Rayleigh matrix.
To establish lambda_(j+1)>=B when `C_h^2*B<1`, one would need a rigorous
upper bound of j on the negative index of

    A_CR - [B/(1-C_h^2*B)] M_CR.

An ordinary sparse LDL factorization or a few computed eigenvalues are not
enough. Exact sparse elimination or a verified inertia certificate, including
the Bloch-phase enclosure, is still necessary. This cost must be tested
before selecting the route. The present implementation does not contain
this anchor and does not claim completeness from it.

The form identity above holds on the Bloch space or with zero boundary
displacement. It need not hold on unrestricted H1 with free boundaries.
Therefore the natural free-boundary problem for b is not the physical
traction-free elastic problem used in the numerical bracketing scan. Mixing
those two Neumann spectra would be a scientific error.

Related primary literature on nonconforming eigenvalue bounds:

- Carstensen and Gedicke (2014), *Guaranteed lower bounds for eigenvalues*,
  Mathematics of Computation 83,2605–2629,
  https://doi.org/10.1090/S0025-5718-2014-02833-0
- Vejchodsky, *Three methods for two-sided bounds of eigenvalues—a comparison*,
  https://arxiv.org/abs/1602.08961

The vector-variable-coefficient Bloch formulation above is a proposed
adaptation, not a claim that either source already supplies this checker.
