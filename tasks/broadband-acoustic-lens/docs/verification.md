# Certification of the coherent finite-receiver objective

## Physical reduction

Let the point-like scatterer be d before the aperture and the receiver d after
it. In the paraxial model the incident field has phase k|x|²/(2d), and
propagation from aperture x to receiver y contributes k|x-y|²/(2d).
With x=R u, y=a v and z=kR²/d, their sum is

    z Q(u,v),   Q=|u|² + eps²|v|²/2 - eps u.v,   eps=a/R=1/12.

The propagation prefactor is kR²/(2 pi d)=z/(2 pi). Without a plate the
point-source amplitude at the receiver center is one half its value at the
aperture center. Its coherent receiver average is D(z)/2, where

    D(z)=integral_0^1 exp(i z eps² s/4) ds.

Dividing squared complex average pressures gives exactly the G in task.md.
This ratio is a receive-power proxy for a linear receiver whose output is
proportional to its uniform area-averaged pressure; the same frequency
response cancels between masked and unmasked measurements.

The task explicitly uses this paraxial model. The proof below certifies its
integrals, not the discrepancy to full Helmholtz diffraction or experiment.

## Exact polygon integration

Rational input polygons have exact edge intersections, containment tests and
areas. With alternating raw area B, scaling by B^(-1/2) fixes open area to 1.
All normalized vertices satisfy x²+y² <= 1 exactly; because a disk is convex,
the edges and polygon interior fit as well. Every inner polygon is strictly
inside the preceding simple polygon.

The radial moment M_m=integral_A |u|^(2m) du is exact. For an oriented edge
from v to w, the divergence theorem gives its contribution

    cross(v,w)/(2m+2) * integral_0^1 |v+t(w-v)|^(2m) dt.

Write the quadratic in t as a(t+h)²+d0. Its powers integrate by the recurrence

    I_0=1,
    I_m = ((1+h)q(1)^m - h q(0)^m + 2m d0 I_(m-1))/(2m+1).

Sum signed contour moments, then divide M_m by B^(m+1). No spatial quadrature
or radial symmetry of the submitted aperture is assumed.

## Receiver average and Taylor coefficients

Rotational symmetry of the receiver means only the radial moments of the
aperture are needed, even when the aperture is noncircular. For m=r+s,

    E_v integral_A Q^m du / m!
      = sum_(r+s=m) M_r (eps²/2)^s T(r,s)/(r! s! (s+1)),
    T(r,s) = sum_j binom(r,j) binom(s,j)/2^j.

Here E_v denotes uniform average over the unit receiver disk. The identity
follows by expanding Q and using
E cos^(2j)(theta)=binom(2j,j)/4^j and E |v|^(2s)=1/(s+1).
The recurrence T(r,s)=T(r-1,s)+T(r,s-1)-T(r-1,s-1)/2 makes its coefficients
exactly computable with rational arithmetic.

On the full aperture and receiver,

    0 <= Q <= Qmax = 1+eps+eps²/2 = 313/288.

Set C=Qmax/2 and Rq=Qmax/2. Translate the above moments by the binomial theorem
to obtain a_m=E_v integral_A (Q-C)^m du / m!. The complex integral

    T_A(z)=exp(-i z C) S_A(z)

has the same modulus as S_A and is evaluated through order N=128. Its complex
remainder has modulus at most

    e0 = (zmax Rq)^(N+1)/(N+1)!,

because the modulus of every derivative of exp(i x) on the real axis is one
and the source open area is one. The derivative remainder is at most

    e1 = Rq (zmax Rq)^N/N!.

Each real and imaginary component is widened by the appropriate bound.
Arithmetic is outward-rounded mpmath 1.3.0 real interval arithmetic at 120
decimal digits. Only integer powers and basic interval operations are used;
pi is enclosed from Machin's identity and rational alternating arctangent
series. Host transcendental functions are not trusted for the enclosure.

## Continuous frequency minimum

Divide the whole z interval into 1024 closed cells. At each midpoint, certify
T_A and T_A'. For H(z)=z²|T_A(z)|²/pi², compute its value and derivative.
From |T_A|<=1, |T_A'|<=Rq, |T_A''|<=Rq²,

    |H''(z)| <= M2
      = 2 [(1+zmax Rq)² + zmax(2Rq+zmax Rq²)]/pi².

For a cell of half-width h and midpoint z_j,

    H(z) >= H(z_j)_lower - |H'(z_j)|_upper h - M2 h²/2.

Clamp this lower bound at zero. Enclose |D(z)|² over the entire cell using
its small-argument degree-17 Taylor polynomial with the explicit next-term
remainder; the argument never exceeds 0.1. Divide the nonnegative numerator
lower bound by the denominator upper bound. The minimum over all cells is
a lower bound for J(A). Evaluating G at every cell midpoint gives an upper
bound: the minimum cannot exceed a particular frequency value.

Thus the reported interval contains the continuous-band minimum, including
any narrow dip between tested midpoints. The interval width reflects this
fixed certification protocol; it is not an optimizer convergence tolerance.

## Circular comparison aperture

At z0=z(400 kHz), set h0=1/(15 pi). The open intervals in radial squared
coordinate t=|u|² are

    [0,h0], and [2 pi j/z0-h0, 2 pi j/z0+h0], j=1,...,7.

Their area is pi*(15 h0)=1 and the outer edge lies inside the aperture disk.
Their exact analytic radial moments are

    M_m=pi sum_bands (b^(m+1)-a^(m+1))/(m+1).

The checker encloses these quantities with the same arithmetic and evaluates
the same J. The reference is unoptimized and task-defined; improving it is
not by itself a published-record claim.

## Checking resources and contour representation

There is no limit on contour count, vertices per contour, total vertices,
coordinate magnitude or rational bit length beyond finite input and actual
checking resources. A finite polygon approximation may be refined, and more
nested boundaries may be added. Any fixed finite collection of strictly
nested disjoint Jordan contours can be approximated in area by sufficiently
fine polygons; because the complex propagation kernel has unit modulus,
an aperture symmetric-difference area eta changes S by at most eta uniformly
over this band. The polygon interface therefore approximates the stated
free-contour model rather than selecting a fixed low-order shape family.

The parser reads at most 1 MiB. Exact geometry has a budget of 500,000 calls
to the segment-pair intersection predicate after exact bounding-box pruning.
A separate worker is limited to 600 CPU seconds and a 900-second outer wall
timeout. On Linux, RLIMIT_AS also limits its address space to 2 GiB. Use a
container memory budget above that amount (3 GiB is sufficient for the
supervisor and ordinary controls). On POSIX systems RLIMIT_CPU is used when
supported; the outer wall timeout remains the fallback. Memory limits
outside Linux depend on the surrounding runtime.

The pair budget was calibrated by 10,000 rational-coordinate segment-pair
controls taking 9.225 seconds on local Python 3.9. A second control with
overlapping boxes and disjoint segments took 11.916 seconds. The 500,000-call
ceiling corresponds to approximately 461–596 seconds in those controls.
The independent CPU limit also includes moment and frequency certification.
Exact
bounding-box pruning avoids most orientation tests in finely resolved simple
contours. Denominator growth and integer sizes can change the arithmetic cost,
so the CPU and memory limits apply independently.

Exhaustion returns a separate resource-limit result with validity undecided.
It neither certifies a gain nor declares a feasible geometry invalid. The
physical model, moment formulas and frequency certification are unchanged.
