# Verification of the specified finite model

## Exact element coefficients

Every vertex has rational coordinates. On a triangle with barycentric coordinates
\(\lambda_0,\lambda_1,\lambda_2\), the six velocity shape functions are
\(\lambda_i(2\lambda_i-1)\) and \(4\lambda_i\lambda_j\). Pressure uses
the three \(\lambda_i\). The program differentiates these polynomials and uses

\[
\int_T\lambda_0^a\lambda_1^b\lambda_2^c\,dA
=2|T|\frac{a!b!c!}{(a+b+c+2)!}
\]

to assemble the viscous, pressure, flux, and skew-convective terms as rational
numbers. No floating quadrature values enter the mathematical residual.

After collecting equal monomials, the equations have a common integer
denominator \(L\) and the form

\[
F_i(x)=L^{-1}\left(\sum_j A_{ij}x_j+
      \sum_{j\le k} B_{ijk}x_jx_k\right)-b_i.
\]

Here the inertia coefficient 10 is absorbed into \(B\), \(b_g=4s\), and
all other \(b_i=0\). Unknowns are free velocity coefficients, all but one
pressure coefficient, and the driving pressure gradient.

## Validated nonlinear root

Floating-point continuation from the Stokes solution locates a candidate only.
The checker rounds this candidate to a dyadic center \(x_0\) with denominator
\(2^{44}\), and an approximate inverse Jacobian to a dyadic matrix \(C\)
with denominator \(2^{40}\). It then performs all acceptance arithmetic with
Python integers and fractions.

For the uniform box \(X=x_0+[-r,r]^n\), let
\(h_i=2L^{-1}\sum_{j\le k}|B_{ijk}|\). Componentwise, the quadratic remainder
is bounded by \(h_i r^2\), and the Jacobian variation has row sum at most
\(h_i r\). Require

\[
|CF(x_0)|+|I-CJ(x_0)|\,r\mathbf1+|C|h\,r^2<r\mathbf1.
\]

The strict inequality proves that \(T(x)=x-CF(x)\) maps the box strictly into
itself and is a contraction there. Its unique fixed point is an actual zero:
the same bound gives \(\|I-CJ(x_0)\|_\infty<1\), hence \(C\) is nonsingular.
The radius is tried from the fixed list \(2^{-26},2^{-24},\ldots,2^{-16}\).
The checker accepts no user-supplied residual, inverse, interval, or metric.

## Energy certificate and uniqueness

Let \(N(U)=AU+10C(U,U)\) be the velocity residual before pressure and driving
terms. Its symmetric velocity Jacobian is \(S(U)\).

The implementation bounds every change in \(S\) over the certified root box.
For a quadratic term \(B_{ijk}U_jU_k/L\), the Jacobian row variation is bounded
by \(2|B_{ijk}|r/L\), and its column contributions by
\(|B_{ijk}|r/L\) to columns \(j,k\). If \(H_r,H_c\) are the maximum resulting
row and column sums without \(r\), set \(\delta=(H_r+H_c)r/2\). Then

\[
\lambda_{\min}S(U)\ge\lambda_{\min}S(U_0)-\delta.
\]

The checker proves \(S(U_0)-\delta I\) positive definite. It reorders its exact
rational sparse pattern by reverse Cuthill–McKee, then uses banded interval
\(LDL^T\) elimination with 112 fractional bits. Every elementary operation is
rounded outward using integer floor/ceiling. Every pivot must have a strictly
positive lower endpoint. This is an integer-checked sufficient positive-
definiteness certificate, not an eigenvalue printed by a floating solver.

Why this has a physical role: for any other admissible velocity \(U+W\), the
skew form obeys \(c(a,b,b)=0\). The quadratic nonlinearity therefore gives

\[
\langle N(U+W)-N(U),W\rangle=W^TS(U)W.
\]

Pressure terms vanish on the weakly divergence-free perturbation space and
driving-gradient terms vanish for zero change in prescribed flux. Positivity
excludes a second steady velocity. In the associated finite-element evolution
equation the consistent mass matrix is positive definite, and the same identity
gives strict decay of the perturbation's kinetic energy. Thus the finite model
has a unique attracting steady velocity in either direction. The test is on
the whole velocity space, which is stronger than testing only the constrained
perturbation subspace. Failure of this sufficient test is reported as failure
to certify, not as proof that a continuum flow is unstable.

## Pressure and objective

The final root box gives rational intervals for \(g_s\). Multiply by \(4s\)
to enclose positive pressure drops. Divide interval endpoints with positive
denominators to enclose \(D=P_{-1}/P_{+1}\). Test the forward budget using the
upper endpoint. A direction advantage is established only if the lower endpoint
of \(D\) exceeds one. Decimal output is rounded outward from these fractions;
the fractions are also printed.

## Scope

These are certificates for the explicitly stated fixed Galerkin equations.
They do not enclose the continuum Navier–Stokes discretization error. The
ordinary refinement experiment is recorded separately. The finite design
instance and the supplied baseline are not claimed to be a published physical
performance record.
