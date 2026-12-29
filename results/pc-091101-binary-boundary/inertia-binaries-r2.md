# The binary boundary of the four-body inertia estimate

**Partial result for [PC-91101](https://openrsi.foundation/openrsi-physics/commons/p/PC-091101/).**
Use exactly the masses, center of mass, normalization, minimum distance \(r\)
and observing interval in the question. Write \(D=\operatorname{osc} I\).
At a time of minimum distance label a closest pair 1,2. There exist
\(c_T,r_T>0,\ K_T<\infty\) such that
\[
 r<r_T,\qquad
 \min_{i=1,2;\ j=3,4}|q_i-q_j|>K_T r
 \quad\Longrightarrow\quad D\ge c_T r^7.                         \tag{1}
\]
The distances in the hypothesis are at that one time only. In particular
this covers two simultaneous binary collapses of arbitrary relative size,
and a binary with a third body approaching on an intermediate scale.
It leaves open a comparable tight triple and the noncollision rigidity
problem. There is no energy cutoff. Since \(d\le1\), (1) suffices on this
part of the boundary.

Zhang and Cui's [proposal note, Sections 14–20](https://github.com/DelicateNorman/inertia-observation/blob/4980ee7e531035147ed0ab1af0a897f14b63d95d/proof.md)
constructs a synchronized branch and computes the surviving fourth harmonic.
Its \(D\sim(49/512)r^7\) shows sharpness but does not bound other
approaches from below. In particular (1) rules out improving on that
order by detuning the binaries or varying their eccentricities and planes.
Here no periodicity, symmetry, common orbital plane, or a priori closeness
to that branch is assumed. We use their observation that the potential is
accessible through the virial identity, and [Moeckel's three-body theorem](https://doi.org/10.3934/dcdss.2008.1.631).

## 1. Scales and local tests

Failure of (1) gives a sequence \(r\to0,\ D=o(r^7)\) with all four cross
distances divided by \(r\) tending to infinity. Move the observing origin
to the minimum and reverse time if necessary, retaining at least \([0,T]\).
We have \(I=1+O(D)\); the original two-sided window and
\(I''=4E+2U\) give \(E\le D/(2T^2)\) and speeds \(O(r^{-1/2})\).
At time scale \(b^{3/2}\) the virial identity gives
\[
                    bU=\text{constant}+O_{\mathcal D'}(D/b^2).    \tag{2}
\]
This means testing on a fixed open fast interval against smooth compactly
supported functions of integral zero. Indeed integrate twice by parts.
All uses permit moving base times and backward windows.

We describe explicitly how frequencies are separated below. On any fixed
open interval, polynomials times distinct exponentials are linearly
independent (apply the constant coefficient annihilators for the other
frequencies). Thus coefficients in a fixed independent list are bounded
by finitely many distribution tests, also uniformly for lists converging
to an independent list. One can choose the tests by multiplying conjugate
basis functions by a positive interior bump and inverting the Gram matrix.
Constants can be included and then discarded. To kill an entire group of
possibly coalescing frequencies, instead apply the product of
\((\partial_\tau-i\lambda)^{m+1}\) for all entries of the group with
polynomial degrees at most \(m\), testing the result on a fixed interior
bump. Its coefficients stay bounded, and on any distinct limiting
frequency it remains invertible on polynomials of fixed degree. This
avoids dividing by a small frequency gap.

On the \(r\)-scale the first relative vector, divided by \(r\), tends
along subsequences to a Kepler orbit \(x''=-2x/|x|^3\), \(|x|\ge1\),
on every bounded forward fast interval. This follows from the speed bound
and vanishing scaled external forces. The same holds for 3,4 if their
initial distance is comparable to \(r\); otherwise that distance divided
by \(r\) stays divergent on these intervals. By (2) the sum of the
limiting reciprocal radii is constant. Both orbits, if present, are
circles: for a varying inverse radius \(u\),
\[
 (u')^2=2e u^4+4u^5-L^2u^6
\]
with relative Kepler energy \(e=|x'|^2/2-2/|x|\) and angular momentum
modulus \(L\). For two varying radii summing to \(C\) the polynomials
must agree after substitution \(u\mapsto C-u\). The common nonzero
polynomial would have zeros of multiplicity at least four at 0 and \(C\).

We record a local tidal test. Use length units in which the external
centers are separated by order one with bounded speeds, and an inner
binary of size \(b\to0\), scaled relative vector \(x\), fast time
\(\tau=t/b^{3/2}\). Suppose the scaled initial data tend to a circular
orbit of radius 1 (or use the limiting radius as unit). Write \(A\) for
the sum of external Hessians of \(f(R)=1/|R|\) at the binary center,
including masses. Then on bounded fast intervals
\[
 x''=-2x/|x|^3+b^3 A x+o(b^3),\qquad
 bU=1/|x|+bU_{\rm centers}+\tfrac14 b^3 x^t A x+o(b^3).           \tag{3}
\]
Here the other bodies are single; the modification for a second binary
is specified below. Taylor expansion uses offsets \(\pm bx/2\).
The center term is affine in fast time up to \(O(b^4)\) since its
physical second derivative is bounded.

For use throughout, the osculating elements refer to the unforced
Kepler solution with the same instantaneous position and velocity.
Denote its semimajor axis in inner units by \(a=-1/e\), frequency
\(\omega=\sqrt{2/a^3}\), and eccentricity by \(\epsilon\). With mean
anomaly \(\omega\tau+\theta=M\), its inverse radius is
\[
 a^{-1}\{1+\epsilon\cos M+\epsilon^2\cos 2M+
                 O(\epsilon^3)\}.                               \tag{4}
\]
Through cubic order there are no frequencies above three. This follows
from \(E_{\rm an}-\epsilon\sin E_{\rm an}=M\) and
\(\rho=a(1-\epsilon\cos E_{\rm an})\) by Taylor expansion. The position
is \(a(\cos E_{\rm an}-\epsilon,\sqrt{1-\epsilon^2}\sin E_{\rm an})\)
in periapsis axes, hence its first correction has frequencies zero and
two. All remainders are uniform in angles, arbitrary at zero eccentricity.
The actual orbit differs from the osculating one by \(O(b^3)\) in
\(C^1\) on fixed fast windows by smooth dependence.

Consequently if (2) or its analogue gives flatness modulo affine terms
to \(o(b^3)\) in (3), first \(\epsilon=O(b^3)\) by testing the fundamental.
At frequency \(2\sqrt2\) the coefficient in \(bU\) divided by \(b^3\)
is \(7/3\) times that of \(W_2=x^t A x/4\) on the limiting circle.
Here and below “coefficient” refers to the limiting forced expansion,
discarding free fundamental and polynomial terms. To see the factor more
generally, for unit circles with forcing \(2\lambda\nabla_i W_m\) from
a homogeneous interaction of joint degree \(m\), differentiate
\(\rho_i^2=x_i\cdot x_i\) twice:
\(\rho_i\rho_i''=|x_i'|^2+x_i\cdot x_i''-(\rho_i')^2\).
Thus the exact equations are
\[
 e_i'=2\lambda x_i'\cdot\nabla_i W_m,\qquad
 \rho_i''=2e_i/\rho_i+2/\rho_i^2-(\rho_i')^2/\rho_i+
               2\lambda (x_i/\rho_i)\cdot\nabla_i W_m .
\]
At the circular reference \(\rho_i=1,\ \rho_i'=0,\ e_i=-1\),
the radial-speed term has zero first variation. For the linear
response at fixed initial data the sum of energy changes
is \(2\lambda(W_m-W_m(0))\). The summed radial changes therefore solve
\((\partial_\tau^2+2)\delta\rho=(4+2m)\lambda W_m+\text{constant}\).
Adding the direct potential to the reciprocal-radius response gives
the multiplier
\[
                  1+(4+2m)/(2m^2-2)                             \tag{5}
\]
at harmonic \(m\). In particular (3) forces the restriction of \(A\)
to the inner plane to be scalar.

## 2. Passing to the next scale

Suppose first the second smallest distance \(b\) at the observing origin
satisfies \(b/r\to\infty\). Scale all lengths by \(b\), time by \(b^{3/2}\),
and put \(\eta=r/b\). The three centers (merge 1,2) have mutual distances
at least \(1-o(1)\) initially. Their speeds are bounded in these units
on some fixed forward interval. Here are details since a cutoff on the
outer velocities would be restrictive. Stop at time \(c/(1+V)\), where
\(V\) is the largest initial center speed and \(c>0\) is sufficiently
small (also respecting the observing window). Center accelerations stay
bounded by a first-exit argument while separated by \(1/2\). The binary
stays of size \(O(\eta)\): in its own units the perturbation is
\(O(\eta^3)\) on a compact neighborhood of the circular elements, so
energy and angular momentum change by \(O(\eta^{3/2})\) over this whole
interval. Their circular limits keep the radius near 1 by the Kepler
energy identity, closing the exit argument. The inner plane converges
uniformly to a fixed plane. The outer inertia (mass-weighted center
inertia) differs from total scaled inertia by \(O(\eta^2)\). Its second
derivative is at least \(c_1 V^2-C\): the force term is bounded by
pairing opposite forces against center **differences**, even for remote
centers. If \(V\to\infty\), a second difference over the stopped interval
contradicts oscillation \(O(\eta^2+D/b^2)=o(1)\).

If \(b\) has positive limit, the resulting three-center Newtonian motion
of masses \(2,1,1\) has constant inertia. By Moeckel it rotates in a plane,
collinear or equilateral. Applying (3) with inner size \(\eta\) at every
interior slow time is justified since \(D/r^2=o(\eta^3)\); the limiting
radius is 1 throughout. But the external Hessian cannot be scalar on a
fixed two-plane throughout the rotation. Indeed after dropping a scalar
matrix its rotating in-plane block is a positive multiple of a sum of
two unit-direction projectors with inverse-cube weights. It is anisotropic
for parallel directions or directions at 60 degrees. For an orthonormal
inner basis \(u,v\), scalar restriction would make
\((u+iv)^t A(t)(u+iv)=0\). The two nonzero-frequency coefficients of
the rotating anisotropic block force both circular components of the
projection of \(u+iv\) onto the outer plane to vanish, impossible.

If \(b\to0\), only two of the three centers can remain at finite mutual
distance in these units, since \(I\to1\) in original units. Their limiting
relative motion is Kepler and circular. Indeed the outer inertia has
oscillation tending to zero; its second derivative converges to twice
the mass-weighted squared speeds minus twice the single surviving mutual
potential, with remote velocities constant. The limiting center energy
is constant, so this potential is constant. If the finite pair includes
the merged center, (3) again applies and a single rotating projector is
impossible. The only remaining case here is two disjoint binaries of
sizes \(r\ll b\ll1\).

## 3. Disparate binaries

Return to original units. Both binaries now start asymptotically circular
in their respective units. This is also the starting situation for the
comparable case below, using the initial pair lengths as units.
The two binary centers have distance tending to 1 by the inertia identity.
They have bounded velocities and stay separated on a fixed forward
interval, by the same stopped second-difference argument as above with
both internal inertias removed. Each binary of size \(l\) has osculating
energy and angular momentum in its units changing by \(O(l^{3/2})\),
so it stays asymptotically circular with fixed limiting plane. The center
separation vector \(R\) tends in \(C^1\) to a unit circular orbit of
frequency 2 (its limiting equation is \(\ddot R=-4R/|R|^3\)).

On this closed interval let \(E_1,E_2\) be the suprema of the two
osculating eccentricities. We show
\[
 E_2\le C[b^3+(r/b)^2 E_1],\qquad
 E_1\le C[r^3+(r/b)^4 E_2].                                     \tag{6}
\]
Use one-sided fast windows into the interval at any base time. For the
first estimate write \(I=|R|^2+(r^2\rho_1^2+b^2\rho_2^2)/2\).
Over a \(b^{3/2}\) window the first binary's scaled squared radius
varies by \(O(E_1+r^{3/2}b^{3/2})\), by its energy derivative and the
osculating radius formula. The center inertia is cubic in fast time
up to \(O(b^6+b^2 b^3)\): compare with point-center evolution at identical
data since the acceleration error is \(O(b^2)\), and Taylor expand the
smooth comparison orbit. Divide by \(b^2\) and remove cubics. The second
binary has squared radius \(a^2(1-2\epsilon\cos M)+O(E_2^2+b^3)\).
Testing its fundamental and absorbing the quadratic error proves the first
bound, since \(D/b^2=o(b^3)\).

For the second estimate apply (2) at scale \(r\). The second binary's
term \((r/b)/\rho_2\) is affine up to \(O((r/b)^4(E_2+b^3))\), by its
scaled second derivative \(O(E_2+b^3)\) in its own time. Indeed at each
instant \(\rho_2=a+O(E_2)\), \(e_2=-1/a\), and \(\rho_2'=O(E_2)\)
by the osculating ellipse with \(a\) near 1. In the radial equation the
first two terms sum to \(O(E_2)\), the speed term is \(O(E_2^2)\),
and the scaled external force is \(O(b^3)\). The extra term
\(2(\rho_2')^2/\rho_2^3\) in differentiating the reciprocal is likewise
quadratic. The cross potential times \(r\) is \(4r/|R|\) plus the two
quadrupoles and higher terms. More precisely first set the smaller offset
to zero. The resulting function times \(r\) is affine up to
\(O(r^4(1+b^{-1}))\): its physical second derivative before multiplication
is \(O(1+b^{-1})\) by evenness in the larger offset, whose speed and
acceleration are \(O(b^{-1/2}),O(b^{-2})\). Restoring the small offset
adds \(O(r^3)\). Testing (4) as above gives the second bound.

Absorption gives \(E_2=O(b^3), E_1=O(r^3)\). Thus all the affine errors
in the second estimate are actually \(o(r^3)\), and the restored offset
contributes exactly the term in (3) to leading order with \(A=2D^2 f(R)\).
The same rotating-projector contradiction finishes this case.

## 4. Comparable binaries: eccentricities and frequency separation

It remains that the second binary has initial size \(b\) with
\(b/r\to B\in[1,\infty)\). Use common inner units \(r\) for both.
On the slow interval just obtained the limiting radii are \(1,B\).
At every base time the contribution \(4r/|R|\) is affine modulo
\(O(r^4)\); all other corrections to the two free inverse radii are
\(O(r^3)\) on a fixed fast window. If \(B>1\), the distinct fundamentals
in (4) give both eccentricities \(O(r^3)\) uniformly by absorption.
At order \(r^3\) the faster second harmonic is then isolated: neither
the slower fundamental nor its double reaches it. Its response (5)
for the first binary forces the impossible rotating-projector condition.

Let \(B=1,\ h=r^{3/2}\). Uniformly the eccentricities are \(O(h)\).
Otherwise choose base times where their maximum \(e_*\) satisfies
\(e_*/h\to\infty\). Divide the flatness relation by \(e_*\) and pass
to limiting phases. With \(z_j=\epsilon_j e^{i\theta_j}/e_*\) the
fundamental gives \(z_1+z_2\to0\). Next kill the two actual fundamentals
and affine terms as in Section 1, divide by \(e_*^2\), and obtain
\(z_1^2+z_2^2\to0\), contradicting \(\max|z_j|=1\).

At a slow time \(t\), let \(Z_j(t)\) be the complex positive-frequency
vector of the unit circle having that instantaneous radial direction and
oriented plane: \(Z=(n-i\,\widehat L\times n)/2\) with \(n=x/|x|\).
Write \(p_j=R_{\rm unit}\cdot Z_j\), and
\(z_j=\epsilon_j e^{i\theta_j}/h\) now in forward time.
By (4), (5) and testing the fundamental at order \(h\) and the second
harmonic at order \(h^2\) after killing both fundamentals, we have
\[
 z_1+z_2=o(1),\qquad
 (z_1^2+z_2^2)/2+\tfrac72(p_1^2+p_2^2)=o(1).                    \tag{7}
\]
Indeed \(W_2=\sum x_j^t D^2f(R)x_j/2\), with second coefficient
\(3\sum p_j^2/2\) in the limit. All such relations are uniform on a
closed interior slow interval by taking subsequences at arbitrary times.

We also need
\[
 35(p_1^4+6p_1^2p_2^2+p_2^4)-120p_1p_2 C+12 C^2=o(1),
 \qquad C=Z_1\cdot Z_2                                           \tag{8}
\]
(bilinear dot products). We give the expansion details to address
near-resonant free oscillations.

## 5. Why the fourth coefficient survives

The cross potential is \(\sum_{\sigma,\eta=\pm1} f(R+r(\sigma x_1+
\eta x_2)/2)=4f(R)+r^2W_2+r^4W_4+O(r^6)\) with bounded differentiated
remainders on these windows. The scaled relative forces added to Kepler
are \(2r^3\nabla_j W_2+2r^5\nabla_j W_4+O(r^7)\).
On a fixed fast interval \(R=R_0+h\tau\dot R_0+O(h^2)\) (dot in physical
time); for \(4r f(R)\) retain its quadratic Taylor polynomial, with
error \(O(r h^3+r h^2 r^2)=o(r^5)\) by point-center comparison.

For the reciprocal radii plus scaled cross potential, retain:

1. the free terms through cubic eccentricity, error \(O(h^4)\);
2. the direct and linear-response \(r^3W_2\) terms through first order
   in eccentricities and \(h\tau\dot R_0\), error \(O(r^3 h^2+r^6)\);
3. the direct and linear-response \(r^5W_4\) terms at limiting circular
   data, error \(o(r^5)\) along any converging subsequence of base data.

These Taylor errors follow from smooth dependence on bounded fast windows
away from collision, or the integral equation with bounded first two
variations. In item 2 keep each actual semimajor axis and frequency fixed
in expanding in eccentricity. The quadrupole separates into the sum for
each orbit. At circular data the radial response has frequencies
\(0,\omega_j,2\omega_j\), by the energy and radial equations in Section 1
with radius \(a_j\) (the radial oscillator has frequency \(\omega_j\)).
The linear slow drift only multiplies the forcing by an affine polynomial.
For the eccentric derivative, the energy forcing \(x'\cdot A x\) and
radial forcing \(x^t A x/\rho\) acquire frequencies at most three by
the position expansion after (4). More explicitly, suppress the orbit
index and let \(u,v\) be the first variations of radius and energy
with respect to the quadrupole strength at zero strength, at fixed
initial data. With \(\rho,e\) the free variables, one has
\[
 u''=\left(-2e/\rho^2-4/\rho^3+(\rho')^2/\rho^2\right)u
       -2(\rho'/\rho)u'+2v/\rho+x^t A x/\rho,\qquad
 v'=x'\cdot A x .
\]
Write a subscript 0 for circular values and a subscript 1 for eccentricity
derivatives there, keeping \(a\) and the initial mean anomaly fixed.
Then \(g=\rho_1=-a\cos M\), \(e_1=0\), and
\[
 u_1''+\omega^2u_1=
 \frac{8g}{a^4}u_0-\frac{2g'}{a}u_0'
 +\frac{2}{a}v_1-\frac{2g}{a^2}v_0+
 (x^t A x/\rho)_1 .
\]
In particular the radial-speed contribution \(-2g'u_0'/a\) has
frequencies at most three, as does every other term. The reciprocal
response derivative is \(-u_1/a^2+2gu_0/a^3\), with the same cutoff.
Thus item 2 contains only polynomial multiples of frequencies
\(k\omega_j,\ |k|\le3\). Degree at most six suffices: the affine
drift starts at degree one at most, energy integration adds at most
one, and each of at most two oscillator solves adds at most one by
simple resonance. Products here are with free trigonometric functions;
drift times eccentricity belongs to the discarded second-order error.

Kill all these lower groups including zero by the bounded annihilator
of Section 1, and divide (2) by \(r^5\); \(D/r^2=o(r^5)\).
In item 3 the limiting fourth harmonic is multiplied by \(7/5\) by (5).
All its lower harmonics and free terms are killed in the limit.
Consequently the fourth coefficient of \(W_4\) must vanish. For an offset
\(v\) the quartic at unit \(R\) is
\((35(R\cdot v)^4-30(R\cdot v)^2 v^2+3(v^2)^2)/8\).
Substitute \(v=(\sigma Z_1+\eta Z_2)/2\), sum the signs, and use
\(Z_j\cdot Z_j=0\). Up to a common nonzero factor this is (8).

## 6. Slow phases and incompatibility

Use a fixed interior slow interval with its left endpoint reset to zero.
In fast time the angular momentum vector, energy and eccentricity vector
\(\mathbf e=x'\times(x\times x')/2-n\) have derivatives \(O(h^2)\).
In fact the energy and eccentricity vector change by \(o(h)\) uniformly
over this interval. After division by \(h^2\) their derivative limits on
each bounded fast window are respectively \(x'\cdot A x\) and
\(((A x)\times L+x'\times(x\times A x))/2\) on a circle, with \(A\)
frozen symmetric. The first averages to zero as a derivative, the second
by half-turn oddness. Partition into periods \(2\pi/\sqrt2\); per-period
integrals after division are uniformly \(o(1)\) by compactness at arbitrary
base times, and the remaining fraction costs \(O(h^2)\).

Use orthonormal frames in each plane transported without in-plane spin
(frame derivatives \(O(h^2)\) in fast time). The polar angle has derivative
\[
 |L|/\rho^2=\omega_j(1+2\mathbf e\cdot n)+O(h^2),
\]
by the osculating conic formula. Here \(\omega_j\) differs from its
initial value by \(o(h)\). The integral of the oscillatory correction
is \(o(1)\) by the same period argument applied to \(\mathbf e/h\)
and \(n\). Hence, for \(\nu_j=\omega_j(0)/h\) in slow time,
\[
 Z_j(t)=e^{i\nu_j t} Z_j(0)+o(1),\qquad
 z_j(t)=e^{i\nu_j t} z_j(0)+o(1).
\]
The second formula uses that true and mean anomaly differ by \(O(h)\)
and the eccentricity vector in the frame changes by \(o(h)\); it remains
valid at zero eccentricity by multiplying by its magnitude.

Pass to limits of the initial vectors and scalars, denoted \(Z_j^0,z_j^0\).
Write \(P_j(t)=R_{\rm lim}(t)\cdot Z_j^0=A_j e^{2it}+B_j e^{-2it}\),
absorbing initial outer phase into the coordinates. Neither projection
vanishes identically because the real and imaginary parts span a plane.
Put \(\Delta=\nu_2-\nu_1\) along the sequence. If \(|\Delta|\to\infty\),
the first relation of (7) after demodulation forces both \(z_j^0=0\)
by integration against the two phases. The second then forces
\(P_1^2=P_2^2=0\) by weak oscillatory averaging, impossible.

Otherwise take \(\Delta\to\delta\). Remove the common phase from (7),(8),
so the limiting inputs are \(P_1,e^{i\delta t}P_2\) and
\(C=e^{i\delta t} Z_1^0\cdot Z_2^0\).
If \(\delta=0\), the second equation of (7) says \(P_1^2+P_2^2\)
is constant. Thus \(A_1^2+A_2^2=B_1^2+B_2^2=0\).
The \(e^{8it}\) coefficient of (8) is then \(-140 A_1^4\) and the
opposite coefficient \(-140 B_1^4\), impossible.
If \(\delta\ne0\), both initial eccentric scalars vanish by (7), hence
\(e^{i\delta t}P_2=\pm i P_1\) identically by analyticity.
The two frequency supports can match after a nonzero translation only
if each is a singleton and the signs are opposite. This means both
circles are in the outer plane: the in-plane projection is complex null,
so the remaining component is zero by \(Z_j^0\cdot Z_j^0=0\).
Opposite circular components give \(C=2p_1p_2\) in demodulated variables
(resolve along the radial and tangential axes). With \(p_2=\pm i p_1\),
(8) becomes \(52p_1^4=0\), the last contradiction. This proves (1).
