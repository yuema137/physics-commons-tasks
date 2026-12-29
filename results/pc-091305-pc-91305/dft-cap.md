# Nonemptiness of the baseline conic covariance class in PC-91305

**Partial result.** Condition (1) of the [revised problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091305/)
holds, with $L=1$ throughout and $\kappa_0=1$. In fact the covariance
inequalities below do not require mean subtraction. This does not prove
the energy estimation rate in condition (2).

The [proposal and revisions](https://github.com/OpenRSI-Foundation/physics-commons/issues/11288)
give obstructions at zero gradient and in horizontal directions, numerical
covariance spectra, and a linearized benchmark conditional on a suitable
law. Here a family of moving upper edges supplies a conic elliptic normal
operator. A second, regular part of the construction controls the smoothing
remainder; ellipticity alone would not give the required inequality.
All potentials are chosen before the unknown discrepancy is specified.

## 1. An inverse-design neighborhood

Write $R=r_s$, $C=c_s r_+/3$, so $\rho=(r_+/R)^3$ and $s=|\nabla R|/C$.
Put $s_*=.04$. We will use smooth mass-two reference densities $\rho_j$
on the unit torus with uniformly bounded $C^2$ norms, converging in
$C^1$ to a smooth density in $(1.5,2.5)$ with $s\le s_*$. Choose the
zero-mean external potential by subtracting the LF first variation
at $\rho_j$ from its spatial average (the derivative here is the
Euler expression including Hartree). These smooth potentials are
uniformly bounded in $L^\infty$. We claim that for all sufficiently
large $j$ the LF minimizer is $\rho_j$ and the instances are in
$\mathcal V_{\rm int}$, **uniformly over all discrepancies**.

Here are details of the coercivity and regularity used in this claim.
For segments between admissible densities the gradient coordinate is
at most 1.2: bound $\rho^{4/3}$ by its chord on $[1,4]$ and divide
the chord by $\rho^{4/3}$ (the maximum is below 1.12). For this argument
only, extend the total discrepancy beyond 1 by
$2\Delta(R,1)-\Delta(R,2-s)$, a $C^{1,1}$ extension. Write $F$ for LF
plus any multiple in $[0,1]$ of the discrepancy. On the extended box
one may use the absolute bounds
$$
 |F|\le1.6,\quad |F_R|\le.8,\quad |F_s|\le.6,\quad
 |F_{RR}|\le5,\quad |F_{Rs}|\le.063,\quad
 |F_{ss}|,\ |F_s/s|\le.51 .
$$
For verification the PW92 logarithm $\ell=\log(1+1/q)$ has
$0<\ell<1.5$, $|\ell'|\le2/R$, $|\ell''|\le6/R^2$:
$q$ is the positive sum of powers in the question including $2A$,
$q\ge 2A\beta_1\sqrt{.39}$, $q'/q\le2/R$, $|q''|/q\le2/R^2$,
and in the second derivative the factor on $(q'/q)^2$ is
$(1+2q)/(1+q)^2\le1$. Multiply by
$[2A/(c_xr_+)]R(1+\alpha_1 R)$ with bracket below .137 and
$.39<R<.63$. PBE has $|F_x''|,|F_x'/s|\le2\mu$ and
$F_x\le1+\mu s^2$. The extension costs at most $3/16$ for pure
$R$ derivatives, $1/16$ for derivatives involving $s$, and
at most $3(.96)^2/32$ in value by vanishing below the cutoff.

For a mass-zero variation $\eta$ put $z=\nabla\eta-(\eta/\rho)\nabla\rho$.
The kinetic Hessian is $|z|^2/(4\rho)$ under the integral. In the
coordinates $(\eta,z)$ the absolute XC Hessian coefficients (before
the factor two on the mixed term), multiplied by $\rho$, are at most
$1.85,.027,.011$, respectively. Indeed for the first use
$$
c_x\rho^{1/3}\left|\tfrac49(F-D\cdot\nabla F)
 +\tfrac19D^t F''D\right|,\qquad D=(R,s)^t ,
$$
by scaling density and gradient together. For the mixed term use
$(c_x/3c_s)|R F_{Rs}+s F_{ss}|$, by differentiating the gradient flux
$-(c_x/c_s)F_s\nabla\rho/|\nabla\rho|$ along that scaling.
The last bound follows from $c_x .51/(c_s^2\rho^{1/3})$.
At zero gradient use continuity. Thus, using Young's inequality and
Hartree positivity, a lower bound is
$$
.22\int |z|^2/\rho-1.90\int\eta^2/\rho .
$$
For $\psi=\eta/\rho$, weighted mean zero and ordinary Poincaré give
$\int\rho\psi^2\le4\int(\psi-\bar\psi)^2\le
\pi^{-2}\int\rho|\nabla\psi|^2$. Hence the Hessian dominates a positive
constant times $\|\eta\|_{H^1}^2$ uniformly, since $\rho,\nabla\rho$
are bounded. The segment inequality follows by integration, also for
the reflected extension (on a level segment use tangential derivatives).
In particular any interior stationary solution is the unique global
minimizer among the original competitors. No convexity of the original
gradient constraint is needed.

For completeness continue the stationary equation from LF along
$t\Delta$, $0\le t\le1$, in a fixed small $C^1$ ball about $\rho_j$
whose closure stays in $1.3<\rho<3$, $s<.2$. First take smooth
discrepancies. It suffices that their $C^2$ bounds and vanishing
conditions hold up to an arbitrarily small $C^2$ error, with exact
vanishing near zero. The strict coercivity just obtained persists.
Within this ball stationarity tested against the difference from
$\rho_j$ gives
$$
\|\rho-\rho_j\|_{H^1}\le C' \|E_{\rm xc}'[\rho_j;\Delta]\|_{H^{-1}}=o(1)
$$
uniformly as $j\to\infty$ and the approximation error tends to zero.
Indeed the value and first derivatives of the discrepancy tend uniformly
to zero at these descriptors by the cutoff and the second derivative
bound. Here and below constants need not be uniform in the chosen
limiting profile.

This estimate improves to $o(1)$ in $C^1$. Write the equation as
$-\mathrm{div}\,A(\rho,\nabla\rho)=B$, including the mass multiplier in
$B$. The bounded jet, potential and Hartree term give a bounded $B$
(integrate to bound the multiplier). Differentiate in coordinate $k$:
the equation for $\partial_k\rho$ has uniformly elliptic bounded
principal matrix $A_p$ and right side the divergence of
$B e_k+A_\rho\partial_k\rho$, uniformly bounded inside the divergence.
The interior De Giorgi–Nash–Moser divergence-data Hölder estimate
(e.g. Gilbarg–Trudinger, *Elliptic Partial Differential Equations of
Second Order*, Theorem 8.24, on periodic charts) gives uniform
$C^{1,\alpha}$ bounds for some $\alpha>0$. Compactness proves the
improvement. In particular no branch can reach the ball boundary.

For fixed smooth data the continuation is open by the implicit function
theorem on mean-zero $C^{2,\nu}$ functions with the Euler expression
projected to mean zero in $C^{0,\nu}$: the linearization is invertible
by coercivity, Lax–Milgram and elliptic regularity (the Hartree term
solves a mean-zero Poisson equation). It is closed inside the ball
by the preceding estimate and Schauder estimates in nondivergence form
with fixed smooth data and $0<\nu<\alpha$. LF starts the continuation.
For the stated $C^2$ discrepancies take smooth approximations in $C^2$
vanishing for $s<s_*/2$ by extension and mollification; the errors
can be taken below $1/j$ and tending to zero for each fixed $j$.
The same compactness passes the weak equations to the limit, and
stationarity gives the claimed minimizers. Equivalently the uniform
ball exclusion follows by contradiction on any sequence of indices,
discrepancies and approximants. This proves the claim.

## 2. Constructing a single moving edge

Use local physical coordinates $X=(X_1,X_2,X_3)$ around zero.
Choose a smooth periodic function $B(X_1)$ equal to $X_1$ near zero,
with $|B'|\le1$, small amplitude and a flat interval away from zero.
For instance integrate a short smooth plateau of height one and an
equal negative translated copy, then subtract a constant. Choose $R_c$
so $R_c+Cs_*B$ gives mass two; this is possible by monotonicity near
$r_+2^{-1/3}$, and small amplitude ensures the limiting density lies
in $(1.5,2.5)$.

Fix a smooth radial truncation of $U_1 e^{-|U|^2}$ equal to it for
$|U|\le2$, zero for $|U|\ge4$, with cutoff derivative bounded by 2.
Call it $P(U)$. Its first directional derivative $\partial_1P$
has unique maximum 1 at zero (on the cutoff annulus use
$(1+2|U|^2+2|U|)e^{-|U|^2}<1$). For small $\epsilon>0$ use
$$
R(X)=R_c+\epsilon p+C(s_*-\epsilon) B(X_1)
 + C a\epsilon^2(1+b)P(X/(a\epsilon)).
\tag{2}
$$
Here $a>0$ is fixed, $b$ is near a small positive $\beta$, and $p$
near zero. Restore mass exactly with a multiple of a fixed nonnegative
nonzero smooth bump in the flat interval. Its coefficient is
$O(\epsilon)$ by the implicit function theorem and it creates no
above-cutoff points. The family has uniformly bounded second derivatives
and converges in $C^1$ as required in Section 1.

In scaled descriptors $r=(R-R_c)/\epsilon$, $s'=(s-s_*)/\epsilon$
and coordinates $U=X/(a\epsilon)$, $w=U_2^2+U_3^2$, the map on the
active patch converges smoothly, including as a function of $w$ at
zero, to
$$
r=p+Ca s_* U_1,\qquad
s'=-1+(1+b)(1-2U_1^2)e^{-U_1^2-w}.
$$
Indeed the gradient is the positive axial background plus
$C\epsilon(1+b)\nabla P$. The maximum property confines all $s'\ge0$
to an arbitrarily small neighborhood of zero by choosing $\beta$
small, then $\epsilon$ small. There the map in $(U_1,w)$ is injective
with nonzero Jacobian: solve first for $U_1$ at fixed $w$, then the
second coordinate decreases strictly with $w$. The map extends smoothly
to slightly negative $w$. Since spatial volume after angular integration
is $\pi(a\epsilon)^3\,dU_1\,dw$, the restricted pushforward in scaled
coordinates has density
$$
 A(p,b,r,s')\,{\bf1}_{s'\le\Phi(b,r-p)},\qquad s'\ge0 ,
\tag{3}
$$
with smooth positive amplitude up to the edge, including the weight
$c_x\rho^{4/3}$. The edge is the image of $w=0$. All claims about
smoothness of amplitudes hereafter are for fixed small $\epsilon$.
Smooth cutoffs supported in the extended chart may be inserted equal
to one on the active support; the cutoff at $s'=0$ is handled by
zero-extending the input, not by differentiating that indicator.

Write $\alpha=Ca s_*$. In the limit the edge is
$-1+(1+b)(1-2q^2)e^{-q^2}$, $q=(r-p)/\alpha$.
It has $\Phi_b>0$ and $\Phi_{rr}<0$ near its top. For
$z=(r,s')$ write $b=\psi(p,z)$ for the inverse edge.
In the limit $\psi=(1+s')e^{q^2}/(1-2q^2)-1$.
On a small convex chart in $q,s'$ the direction
$\psi_r/\psi_{s'}$ varies strictly with $p$, with derivative bounded
away from zero: at the top it is $-6(1+s')/\alpha^2$ for the derivative.
The same is true for the ratio of the components of
$$
D(p,z,z')=\int_0^1 \nabla_z\psi(p,z'+t(z-z'))\,dt ,
$$
by continuity, using small scaled coordinates $q,s'$.
These properties persist for small positive $\epsilon$.

Choose a smooth compactly supported parameter density (the square of
a smooth weight) positive for $|p|\le \alpha\sqrt\beta/10$ and
$|b-\beta|\le\beta/4$, supported in twice those ranges. At
$z_*=(0,\beta)$ the slopes $\psi_r/\psi_{s'}$ cover $[-2,2]$
with parameters strictly inside that positive set: in the limit
take $q$ from $-\sqrt\beta/12$ to $\sqrt\beta/12$, for which
$|\psi-\beta|<\beta/4$ and the extreme slope magnitudes are of order
$\sqrt\beta/\alpha$. Choose $\beta$ small first, then $\alpha$ small
enough, then $\epsilon$ small. This coverage persists on an open
neighborhood of $z_*$. Small isotropic scaling and translation of both
descriptor coordinates do not change frequency slopes. We use a
rectangle strictly inside this neighborhood, possibly shrinking it below.

## 3. The edge operator

Let $T$ pair the input with (3), multiplying by the smooth parameter
weight, so $\|Tf\|_2^2$ is the second moment. In this section $f$ denotes
the zero-extended input in scaled coordinates. We give the symbol
argument to specify exactly what remainder must still be controlled.
We use the standard pseudodifferential amplitude reduction, elliptic
parametrix and Sobolev mapping theorems (e.g. Hörmander, *The Analysis
of Linear Partial Differential Operators III*, Chapter XVIII).

Fourier transformation in $b$ gives a kernel
$e^{-i\omega\psi(p,z)}a(p,z,\omega)$. At high frequency $a$ is a
symbol of order $-1$ with leading term the weighted amplitude on
the edge divided by $i\omega$. Indeed after shifting $b$ by $\psi$
one integrates a smooth amplitude over the positive half-line;
integration by parts gives the expansion, also after parameter
differentiations, and each frequency derivative inserts a power of
the shifted variable. Low frequencies give a smooth normal kernel.
In $T^*T$ the high-frequency phase is
$(z-z')\cdot\omega D(p,z,z')$. Change variables to
$\xi=\omega D$; the Jacobian magnitude is
$|\omega|\,|\det(D,\partial_p D)|\asymp|\omega|$ by Section 2.
The change is injective on each sign branch by the ratio condition;
the compact smooth cutoffs allow extension by zero at the angular
edges. Equivalently use the convex chart containing both active
points at each $p$, restricting to a slightly larger chart before
the change of variables. Thus the normal operator has order $-3$,
with positive principal symbol comparable to $|\xi|^{-3}$ near
$z_*$ on $|\xi_1|\le 1.5|\xi_2|$: on the diagonal its leading
amplitude is the squared edge value divided by $\omega^2$ and
the Jacobian, up to a positive Fourier constant.

Consequently $T:H^{-3/2}\to L^2$ is bounded by the normal estimate,
and for every large integer $m$ and input supported in a sufficiently
small fixed rectangle there,
$$
\int_{|\xi_1|\le|\xi_2|}\langle\xi\rangle^{-3}|\widehat f|^2\,d\xi
\le C_m(\|Tf\|_2^2+\|f\|_{H^{-m}}^2).
\tag{4}
$$
Indeed apply an order-three microlocal left inverse to $T^*Tf$ with
a smooth spatial cutoff equal to one on the rectangle and angular
cutoff equal to one on the desired high-frequency cone, supported
inside the larger elliptic cone. Use the cutoff in the order
angular multiplier **after** spatial multiplication; its full symbol
is supported microlocally in the elliptic region. The residual is
smoothing, and $T^*:L^2\to H^{3/2}$ by duality. Low frequencies cost
only the last norm. All whole-space negative norms of zero extensions
at order $-3/2$ are bounded by the stated rectangle dual norm by
restriction of test functions, up to fixed chart constants.

## 4. Removing the low-order loss by regular patches

We now construct a second probability law with the same upper bound
whose second moment controls the last term of (4) for some sufficiently
large $m$. This step also prevents a finite-dimensional nullspace
from being silently discarded.

Take parameters in a small neighborhood of $p=0,b=1.1\beta$.
The point $z_*$ is strictly below the edge and has a circle of preimages
in the cap. Choose three distinct points of that circle, varying
smoothly with parameters. At each, $X\mapsto(R,s)$ is a submersion.
We may modify the Hessian of $R$ there by arbitrarily small prescribed
symmetric matrices, keeping its value and gradient unchanged: multiply
a quadratic by a smooth cutoff in a small disjoint ball. Keep these
balls inside the submersion region, away from the axis and the cutoff
$s=s_*$. Restore mass as in (2). With $n=\nabla R/|\nabla R|$ the two
quantities
$$
 a_1=n\cdot\nabla s/C=n^t R''n/C^2,\qquad
 a_2=\mathrm{div}(n)/C=(\mathrm{tr}R''-n^t R''n)/(C|\nabla R|)
$$
can therefore be varied independently. Choose them so the three rows
$(1,a_1,a_2)$ are independent at the central parameter. This is possible
even with arbitrarily small changes. Shrink the parameter neighborhood
and descriptor rectangle so independence persists, also after smooth
averaging on sufficiently short fiber segments around the three points.
Use a smooth probability density supported in this parameter neighborhood.

All these choices are compatible with Section 1. More explicitly, for
each sufficiently small $\epsilon$ restrict extra modifications in the
cap to compact interior balls of radii at most $\epsilon$, of $C^2$
norm at most one and $C^1$ norm at most $\epsilon$, with the remote
mass adjustment. The resulting families still have the same limit and
uniform $C^2$ bound. Section 1 applies to the entire families by the
sequential criterion, so we can fix $\epsilon$ before choosing the
arbitrarily small Hessian changes and further variations. The remote
adjustments stay strictly below cutoff.

We spell out the testing argument in physical descriptor coordinates
$(R,s)$; fixed changes of scale affect only constants. Write
$g=c_x(r_+/R)^4 f$. For smooth input supported in a smaller rectangle
the first variation of $\int g(R,s)\,dX$ under $R\mapsto R+tP$ in
one regular patch is, by integration by parts,
$$
\int P\,[g_R-sg_{Rs}-a_1g_{ss}-a_2g_s]\,dX .
\tag{5}
$$
The mass adjustment contributes zero. In each of the three patches use
coordinates $(R,s,\ell)$ with $\ell$ a fiber coordinate. Multiply a
test function of $(R,s)$ by a fixed smooth fiber probability bump and
divide by the spatial volume Jacobian to obtain $P$. Then (5) pairs
that test function with the displayed expression using the fiber
averages of $a_1,a_2$. Inverting the three-row matrix pointwise,
we can realize $\int \varphi g_s\,dR\,ds$ for any smooth compactly
supported test in the chart by a single sum of the three disjoint
variations. Indeed select coefficients whose sums against
$(1,a_1,a_2)$ give $(0,0,-1)$. All choices are smooth in the parameters
on their compact support.

Enclose the smaller rectangle in a coordinate box viewed as a torus
and let $k\in\mathbb Z^2$ index its normalized Fourier modes. For
each real or imaginary Fourier test $e_k$, take $\varphi$ to be a
negative $s$-primitive of $e_k/[c_x(r_+/R)^4]$ multiplied by a cutoff
equal to one on the smaller rectangle. Thus the first variation is
exactly $\int f e_k$. The resulting real $P_k$ have $C^j$ bounds
$C_j\langle k\rangle^j$ by using a fixed lower integration endpoint.
Constants are uniform over the auxiliary parameters.

Here is a quantitative finite-difference implementation. Choose a
large integer $m$, and $t_k=t_0\langle k\rangle^{-m+3}$.
Use the modified family at zero and at $t_kP_k$ (both trigonometric
tests), with positive probabilities proportional to $\langle k\rangle^{-4}$
for the latter and half the total mass at zero. Choose $t_0$ small.
All perturbations stay regular on the modified patches, small uniformly
in $C^4$. Their pushforward differences from the original cap have
uniformly bounded $C^2$ densities supported away from the cutoff:
in the fixed fiber charts the map on the first two coordinates is
identity plus a small smooth perturbation, and one integrates the
inverse Jacobian against smooth localized spatial weights. A partition
equal to one on the changes allows subtraction with no patch boundary
terms. Thus the upper bound follows from Section 3 for the unmodified
cap and Sobolev duality for the differences.

For precision, the error of the forward difference quotient as a
functional of $f$ is bounded by
$$
C_m t_k\langle k\rangle^{m+6}\|f\|_{H^{-m}} .
$$
To see the derivative count, differentiate the spatial integral twice
in $t$ before changing variables. Each term has at most two descriptor
derivatives on the input and two factors of $P_k$ or its first
derivatives, with smooth coefficients of the perturbed jet (gradient
bounded away from zero). After changing to the perturbed fiber charts,
move the input derivatives onto the density. To bound its $H^m$ norm
requires at most $m+2$ further spatial differentiations in total
including those moved derivatives. In detail the perturbed descriptor
map has derivatives of order $j\ge1$ bounded by
$C_j\langle k\rangle^{j-1}$ since $t_k\langle k\rangle^2$ is bounded;
the inverse has the same bounds by differentiating the inverse identity.
Its Jacobian and smooth jet coefficients cost at most
$C_j\langle k\rangle^j$ at order $j$, and the two explicit factors
together cost at most $C_j\langle k\rangle^{j+2}$. The product and
chain rules therefore even give exponent $m+4$. Taylor integration
gives the asserted bound. The norms on compactly supported inputs
in the box and on the whole space are equivalent by cutoff and
periodization of tests.

Let $Q(f)$ denote the auxiliary second moment. Square the Fourier
coefficient estimates, average over parameters and sum with weights
$\langle k\rangle^{-2m}$. The measured terms cost at most
$C t_0^{-2}Q(f)$ because $\langle k\rangle^{-2m}/t_k^2=
t_0^{-2}\langle k\rangle^{-6}$. The squared errors cost at most
$$
C_m t_0^2\left(\sum_k\langle k\rangle^{-2m+18}\right)
\|f\|_{H^{-m}}^2 .
$$
Take $m=14$ and then $t_0$ small to absorb the latter term by Parseval.
This proves $\|f\|_{H^{-m}}^2\le C Q(f)$. Smooth approximation inside
a slightly larger chart gives the same result for all $L^2$ inputs
supported on the final closed rectangle.

## 5. The law

Mix the original smooth parameter law and this auxiliary law equally.
They are Borel laws of the specified instances: within each countable
branch the smooth profiles and inverse potentials depend continuously
on parameters in the required topology, and Section 1 gives membership
in $\mathcal V_{\rm int}$. The baseline measures have densities by
the chart formulas. Section 3 and the regular-patch upper bound give
the required finite $c_2$ on the whole truncated rectangle. Combining
(4) with Section 4 gives a positive $c_1$ on the final rectangle
$\Omega_0$ in the original coordinates, contained strictly in
$(r_-,r_+)\times(.04,.85)$ by construction. Decrease $c_1$ if needed.
Neither the Fourier normalization nor the fixed isotropic rescaling
affects existence of the constants. This settles nonemptiness, not
uniform nonlinear prediction over the enlarged covariance class.
