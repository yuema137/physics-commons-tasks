# An all-wave-vector cell bracket

This is an additional sufficient certificate for the same complete-gap
problem. A design need not admit this particular bracket to possess a gap.
The point/cover certificate remains available.

## Continuum bracket

Write the physical quasiperiodic displacement as U. Fix a single global
constant `0<s<=min(mu)`. On any Bloch space, or on H1_0 of the cell,

    integral 2|sym grad U|^2 = integral |grad U|^2+|div U|^2.

Subtracting the constant-shear null Lagrangian gives the equivalent form

    b_s(U,U) = integral s|grad U|^2 +(lambda+s)|div U|^2
                        +2(mu-s)|sym grad U|^2.

This holds for every admissible material pair, including lambda<0. Indeed,
with K=lambda+2mu/3>0 and E=sym(grad U),

    b_s - s|grad U|^2
      = 2(mu-s)|dev E|^2 + (K+s/3)|tr E|^2 >= 0.

Thus a negative coefficient lambda+s does not invalidate the interpolation
bound: the full quadratic form, rather than each displayed term separately,
is positive. This form is coercive in the full gradient, and its unrestricted/free-cell
problem has exactly three constant zero modes. It is NOT the physical
traction-free elasticity problem, which has six rigid zero modes.

Since H1_0 is contained in every Bloch space, which is contained in H1,

    lambda_j^free,b_s <= lambda_j(k) <= lambda_j^Dirichlet,a

for every real k. Thus j zero-trace conforming trial fields giving a strict
Rayleigh upper bound `a^2`, and a certified free-b_s lower bound
`lambda_(j+1)>=b^2>a^2`, prove the complete gap at once.

## Guaranteed nonconforming lower bound

Use the CR affine face-average space on the exact material-fitted tetrahedra,
with exterior faces unconstrained. Its basis on a tetrahedron is
`phi_i=1-3*lambda_i`, where lambda_i is a barycentric coordinate opposite a
face. Let I denote face-average interpolation. The gradient of IU is the
element mean gradient of U. Since the coefficients are constant on each
element, `b_h(U-IU,v_h)=0` for every CR field v_h.

For w=U-IU, all face averages vanish. The divergence theorem and the
centroid x_T give `3 integral w=-integral (x-x_T).grad w`. Combining
the convex-domain mean-zero Poincare inequality with the simplex second
moment gives

    ||w||_m^2 <= C_h^2 b_h(w,w),
    C_h^2 = (1/pi^2+1/120)*max_T(rho_T*diameter_T^2)/s.

The checker uses the slightly larger exact rational coefficient 11/100,
and confirms with rational pi bounds that
`11/100 > 1/pi^2+1/120`. All diameters are computed from exact physical
vertices. The global scalar s is essential; varying it by element would
not preserve the continuum energy identity.

The all-index bound is

    lambda_j >= lambda_h,j/(1+C_h^2*lambda_h,j).

For completeness, on the first j exact modes normalize `||U||_m=1` and put
`e^2=b_h(U-IU,U-IU)`. Orthogonality gives `b_h(IU,IU)<=lambda_j-e^2` and
`||IU||_m>=1-C_h*e`. If `C_h^2*lambda_j<1`, interpolation is injective and
min-max, followed by maximizing over e, gives

    lambda_h,j <= max_e (lambda_j-e^2)/(1-C_h*e)^2
                 = lambda_j/(1-C_h^2*lambda_j).

The maximum is attained at `e=C_h*lambda_j`; the inequality follows also
by expanding `(e-C_h*lambda_j)^2>=0`. If `C_h^2*lambda_j>=1`, the lower
bound is automatic because its left-hand rational function is below
`1/C_h^2`. Multiplicities and zero modes cause no exception.

For `B=b^2` and `C_h^2*B<1`, it suffices to prove that

    H=A_CR-[B/(1-C_h^2*B)] M_CR

has at most j strictly negative eigenvalues. Equality at the requested
lower frequency is harmless for an open gap. The implemented strict-pivot
backends may leave such boundary cases unresolved; one can certify an
interior subinterval instead.
The CR element mass is `rho*volume*(9I-J)/20` for each displacement component.
The stiffness is assembled rationally from the full-gradient modified form.

## Exact and interval inertia

The exact backend performs sparse rational congruence elimination. A zero
chosen pivot leaves the claim unresolved rather than guessing its sign.
The optional native interval backend encloses all Schur updates using
binary64 elementary operations enlarged by next_down/next_up. It accepts
only when every pivot interval excludes zero. The exact matrix is then
congruent to a diagonal with the certified signs. An elimination-tree
left-looking implementation avoids map lookups in the innermost loop.

No numerical eigenvalue count is used as evidence.

## One-sided backward-error acceleration

Interval propagation can become expensive or widen unnecessarily. The
`backward` backend instead uses an ordinary deterministic factorization as
a proposal, then certifies an independent one-sided error bound.

Choose a positive rational shift c. Python encloses every exact entry of
`H-cI` with checked binary endpoints. The native kernel chooses their lower
endpoints as the symmetric binary matrix A0. Their widths give an outward
bound e0 on `||H-cI-A0||_infinity`. Missing diagonal entries of H are included
before subtracting c.

The kernel itself computes unit-lower L and diagonal D by the prescribed
left-looking LDL recurrence. Zero pivots, nonfinite values and nonzero
subnormal results are unresolved. Products or quotients that underflow to
zero from nonzero operands are also unresolved. All factors must therefore
obey a conservative relative-error model with `v=2^-52=2u`, where
`u=2^-53` is binary64 unit roundoff. This larger local model also covers a
true value just below the normal boundary rounding to a normal result.

Here is the bound used, with `q=8N+16` and `q*u<1/4`:

    |A0-LDL^T| <= Gamma (|A0|+|L||D||L^T|),
    Gamma = q*u/(1-q*u).

To justify it for the actual recurrence, a sparse triangular workspace value
has the form `y_i=a_ik-sum_(p<i) l_ip*y_p+error`. There are at most N
products/subtractions, so with `m=2N+1` its dot error is bounded by
`gamma_m(v)*(|a_ik|+sum |l_ip*y_p|)`.
The final division satisfies

    |y_p-l_kp*d_p| <= v/(1-v) |l_kp*d_p|,
    |y_p| <= |l_kp*d_p|/(1-v).

Replacing the workspace values with stored-factor products bounds an
off-diagonal or diagonal residual by

    gamma_m(v)*|a_ik| + [(gamma_m(v)+v)/(1-v)] Q_ik,
    Q=|L||D||L^T|.

The same argument applies to the diagonal dot product. Both coefficients
are below Gamma: `2m*u<1/8` and `v<1/8`, so the second is at most
`(128m/49+16/7)*u < (4m+12)*u = q*u <= Gamma`.
The first coefficient is smaller as well. Sparse reach checks ensure that
each predecessor is processed once and that no workspace update is lost.
This is a deliberately conservative backward-error estimate, not a fitted
error or a claim based on solver convergence.

The kernel bounds the row sums of Q with two positive sparse matrix-vector
products, rounding upward at EVERY operation:

    r=|L|^T*1,   w=|D|*r,   z=|L|*w.

It likewise bounds the row sums of |A0| and conversion error. It then checks

    error_bound = e0 + Gamma*(norm_A0_upper+max(z)) < c_lower,

where c_lower is a checked binary lower bound for the exact c. Therefore
`H-LDL^T` is strictly positive definite. Unit-lower L is invertible, so the
number of negative D entries is an UPPER bound on the negative index of H.
It is not reported as an exact inertia count of H. A computed factor with
more than j negative entries does not certify this bracket; it is not a
proof that the physical design has too many low modes.

This method uses no inverse-factor norm and no submitted numerical factors.
The factorization is fixed verifier code, not an untrusted black-box library.
The primitive rounding assumptions are IEEE binary64 round-to-nearest with
gradual underflow and no fast-math. The build uses ordinary Rust operators
and no unsafe code. The exact backend remains available without these
floating-point assumptions.

Related methods: Davis, *Algorithm 849: A concise sparse Cholesky
factorization package* (2005), and Rump, *Verification of Positive
Definiteness* (2006). The native implementation and conservative recurrence
bound here were written independently; no numerical-library source is copied.

- https://github.com/DrTimothyAldenDavis/SuiteSparse/tree/dev/LDL
- https://www.tuhh.de/ti3/paper/rump/Ru06c.pdf
