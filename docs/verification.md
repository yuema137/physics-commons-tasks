# Construction verification and error bounds

## Input geometry normalization

For raw input radii let S=sum r_j² and t=1/(2*sqrt(S)). The evaluated
centers and radii are t times the submitted values. Pairwise nonoverlap is
unchanged by this scale. To check containment exactly, put p=x²+y² and
d=4S-p-r² for each raw hole. The required condition

    sqrt(p)+r <= 2*sqrt(S)

is equivalent to d>=0 and d²>=4r²p. These tests use exact fractions.
The positive normalization scale is enclosed using rational square
comparisons; a floating square root supplies only a starting guess.

## Normalization

Write a=1/4 and s=2. If U is uniform on A and Q is uniform on B(0,s), set

    f(q) = E_U exp(i*8*|U|² - i*q dot U).

Then F_A=pi*a*f and

    E(A) = (a*s²/4) E_Q |f(Q)|² = (1/4) E_Q |f(Q)|².

This proves the elementary upper bound E(A)<=1/4, since |f|<=1.
For the union of disks, U is a mixture: disk j has probability r_j²/a for normalized radii (or raw r_j²/S).
Within each disk, U=c_j+r_j*t*(cos(theta),sin(theta)), with measure
2*t dt*dtheta/(2*pi), t in [0,1]. The same disk parametrization applies to Q.

## Finite quadrature

Use n-point Gauss-Legendre on [0,1] for the radial integral and the m-point
periodic trapezoidal rule for theta. Default n=16,m=64; refinement n=20,m=128.
Radial weights include 2*t and are positive, with exact sum one, because
Gauss-Legendre integrates 2*t exactly. Angular weights are 1/m.

The code obtains approximate Legendre roots only as starting guesses. It
isolates each root in a disjoint interval inside (-1,1) using **exact rational
opposite signs** of P_n at its endpoints. Since P_n has degree n and n
disjoint brackets are found, these account for all roots. Bisection is exact.
Weights are enclosed using

    w_i = 2 / ((1-x_i²)*P_n'(x_i)²),
    P_n'(x) = n*(P_{n-1}(x)-x*P_n(x))/(1-x²).

At each bracket midpoint the derivative is evaluated exactly as a rational.
Markov's polynomial inequality, applied twice to |P_n|<=1 on [-1,1], gives
|P_n''|<=n²*(n-1)²<=n^4. A bracket of width h therefore changes the derivative
from its midpoint value by at most n^4*h/2. This encloses the derivative
without the dependency growth of a floating-point polynomial recurrence.
Transformed radial nodes are (1+x_i)/2 and normalized radial weights are
w_i*(1+x_i)/2.

## Radial error lemma

The n-point Gauss-Legendre error on [0,1] is bounded by

    (n!)^4 / ((2*n+1)*((2*n)!)^3) * max |h^(2*n)|.

For an analytic h bounded by M on every complex disk of radius one centered
on [0,1], Cauchy's estimate yields max |h^(2*n)| <= (2*n)! M.
Thus the error is at most M*C_n, where

    C_n = 1 / ((2*n+1)*binomial(2*n,n)^2).

These inequalities hold for complex-valued h as well: the quadrature error
has a nonnegative Peano kernel, so taking the modulus inside its integral
gives the same derivative bound without a factor sqrt(2).

## Pupil-field error, uniformly for real |q|<=2

Every feasible hole has r_j<=1/2. For fixed real theta, complexify its radial
coordinate t within distance one of a real t in [0,1]. Relative to the real
pupil point, the complex displacement has norm at most r_j<=1/2. Consequently

    |Im(8*(u_1²+u_2²)-q dot u)|
      <= 8*(2*r_j+r_j²)+2*r_j <= 11.

The radial integrand 2*t*exp(...) has modulus <=4*exp(11)<240000.
Its radial quadrature error is <=240000*C_n.

For fixed real t, complexify theta in |Im(theta)|<=1/2. Then

    |Re(u)| <= 1+(cosh(1/2)-1)/2 < 1.064,
    |Im(u)| <= sinh(1/2)/2 < 0.261.

The phase-imaginary-part bound is

    2*8*1.064*0.261 + 2*0.261 < 5.

The angular integrand has modulus <exp(5)<150. The periodic analytic
trapezoidal error is bounded by 2*M/(exp(m*b)-1) for strip half-width b;
with b=1/2 this gives 300/(exp(m/2)-1).
This estimate follows by bounding each Fourier coefficient by
M*exp(-b*|k|) and summing the nonzero multiples of m.

Integrating one quadrature error exactly and the other against positive
quadrature weights of mass one, then averaging disks with mixture weights,
gives the uniform field error

    delta_f = 240000*C_n + 300/(exp(m/2)-1).

## Target-plane error

The real intensity |f(q)|² has the analytic continuation

    H(q) = [E_U exp(i*8*|U|²-i*q dot U)]
           [E_V exp(-i*8*|V|²+i*q dot V)],

where U,V are real, independent points in A. This continuation, rather than
complex conjugation of an analytic q, is used for derivative estimates.
Its modulus is <=exp(2*|Im(q)|), since |U|,|V|<=1.

On unit-radius complex radial disks for q=2*t*(cos(theta),sin(theta)),
|Im(q)|<=2 and |2*t*H(q)|<=4*exp(4)<220.
The radial target error is <=220*C_n.
On the angular strip |Im(theta)|<=1/2, |Im(q)|<=2*sinh(1/2), so
|H(q)|<=exp(4*sinh(1/2))<9. The angular error is <=18/(exp(m/2)-1).

Let delta_Q denote the sum of these target errors. Since |f|<=1 and the
approximate field differs by at most delta_f,

    ||f_approx|²-|f|²| <= 2*delta_f+delta_f².

The exact nested quadrature therefore differs from E(A) by at most

    delta_E = (2*delta_f+delta_f²+delta_Q)/4.

The implementation bounds exp(m/2) **from below** by its first 101 positive
Taylor terms, evaluated with exact Fraction arithmetic. Every error bound
above is then an exact rational upper bound before outward conversion.
Default delta_E is less than 2e-12. Actual output intervals are wider because
they also include all finite-arithmetic interval widths.

## Finite-arithmetic enclosure

Each basic binary64 operation is widened outward by `numpy.nextafter`.
Products take extrema over all endpoint combinations. Sums use a pairwise
tree and widen **every** addition; no dot product or BLAS result is assumed
to be correctly rounded as a reduction.

Pi is bracketed by a 100-decimal-digit truncation and that value plus 10^-100.
Angular node multipliers are dyadic because m is 64 or 128. Division of the
radial weights by m is exact for the normal binary64 numbers encountered.

Sine/cosine use an integer multiple of the pi/2 interval for range reduction.
The code checks the reduced interval is inside [-1,1]. Degree-25 sine and
degree-24 cosine Taylor polynomials are evaluated with interval arithmetic;
the respective absolute Lagrange remainders 1/27! and 1/26! are added.
Approximate range-reduction indices do not need to be correct in advance:
the checked interval identity makes any valid choice sound.

Finally delta_E is added outward, and the result is intersected with the
proved universal range [0,1/4].

## Scope

This method encloses the continuous scalar-diffraction integral for a
submitted finite geometry; it does not merely score rasterized apertures.
It does NOT search aperture space, certify a global optimum, verify an
arbitrary submitted proof, or establish physiological visual performance.
Implementation review and independent replay remain necessary before
accepting research claims. The error argument is supplied so that such
review is possible, not to claim prior expert or formal verification.
