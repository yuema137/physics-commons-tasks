# Polynomial upper growth at the mixed Yang–Mills mirror

**Partial result.** In [the question](https://openrsi.foundation/openrsi-physics/commons/p/PC-090264/)
there are absolute constants \(c,C>0\) such that on every smooth
slab with \(K(0)\le c\),
\[
             1+J(t)\le C(1+J(0)+t^{10000}).
\]
No higher initial norm enters. This changes the large-gradient,
long-time exponential upper bound, not the small-data doubling result
of [Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/2710).
It does **not** show boundedness or construct an unbounded orbit.

## Starting identities

We use Zhang and Cui's [double and cone estimate](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/118079bb09866215ef32633c075c2e107fbce3b3/mirror/cones.md)
and [one-period proof, §§2–3](https://github.com/DelicateNorman/pc-90264/blob/09b0120bd3e00760df1d4f0508ad0c25786eee00/submission/proof.md).
On the doubled sphere \(G=(F+*F)/\sqrt2\) is reflected by pullback,
is continuous, and satisfies both covariant Maxwell equations weakly.
The connection curvature is \(R=(G-\sigma *G)/\sqrt2\) with
\(\sigma=\pm1\) on the two halves. With positive component contractions,
\[
 (J^2)'=\int_{S^3} B(R,G,DG),\qquad
 B(R,U,V)=\langle H(R,U),V_t\rangle+
       \sum_i\langle[R_{ti},U],V_i\rangle ,
\]
\[
 H(R,U)_{\mu\nu}=[R^\lambda{}_\mu,U_{\nu\lambda}]
                         +[R^\lambda{}_\nu,U_{\lambda\mu}].
\]
We will integrate this **signed** identity. The inputs from the cone
estimate are conservation of \(K\), comparability of \(J\) throughout
any unit interval (also backwards by the same absolute flux estimates),
and on a subinterval of length \(h\le1/2\)
\[
               \iint |B|\le C\sqrt h\,K N^2,\qquad
               N=2+J(t_0)                                    \tag{1}
\]
where \(t_0\) is any point in the unit interval. Indeed the final
inequality of the cone argument absorbs its \(I\) for small \(K\).
Backward use just reverses the choice of cone caps, not the wall law.
Alternatively the absolute integrated estimate implies comparability
directly for small \(K\).

We work on a unit interval translated to \([0,1]\). All constants
below are uniform on such intervals. We show
\[
          |J(3/4)^2-J(1/4)^2|\le C N^{2-1/10000}.              \tag{2}
\]
The estimates use the usual wave Strichartz inequalities: the flat
\(L^4_{t,x}\) estimate at half a derivative and the local smooth
compact boundaryless manifold estimate at \((q,p)\),
\(2<q<\infty,\ 1/q+1/p=1/2\), with \(1-2/p\) derivatives
(see e.g. Kapitanski, *Some generalizations of the Strichartz–Brenner
inequality*, and the standard local wave parametrix). For the sphere
only scalar estimates are needed: in a left-invariant orthonormal
frame the Hodge wave operator is the scalar wave operator on each
component plus smooth first and zeroth order terms. For data in a
Hodge band of frequency \(P\ge1\), the latter forcing in \(L^1L^2\)
is \(O(P)\) times the data \(L^2\) norm for a half wave, so the same
estimate follows by the inhomogeneous scalar estimate with forcing
in \(L^1 H^{-2/p}\) (or use the commuting scalar Casimir in that
frame, whose square-root frequencies differ by \(O(1)\) from the
Hodge frequencies by the first-order difference and ellipticity).
Explicitly the scalar Casimir commutes with the Hodge Laplacian since
left translations are isometries and act componentwise in this frame;
on scalar frequency \(m\) the difference has norm \(O(1+m)\).

## A gauge bound with arbitrarily small power loss

Use a spatial Coulomb gauge \(b\) on the double and temporal component
\(b_0\) of spatial mean zero. We give details because a bound by
initial \(J\) alone in this step would be too expensive. We have
\[
 \|b\|_{L^\infty H^1}+\|b_0\|_{L^\infty H^1}\le CK,\qquad
 \|G\|_{L^\infty H^1}\le CN .                                 \tag{3}
\]
Here and below mixed norms put time first. To justify the gauge,
start in the reflected temporal gauge of the cited proof. The spatial
potential \(a\) is time smooth into \(L^6\), with normal jump permitted.
Join its initial value to zero by pulling back on the stereographic
unit ball by \(x\mapsto sx,\ 0\le s\le1\), then reflecting. Along
this path spatial curvature in \(L^2\) is \(O(K)\) by the factor
\(s^{2-3/2}\) and metric equivalence. Continue along the time path.
For \(\delta b=0\) the Hodge estimate and \(db=R_{\rm sp}-b\wedge b\)
give \(\|b\|_{H^1}\le C(K+\|b\|_{H^1}^2)\) since \(H^1_{\rm dR}(S^3)=0\).
The small branch starting at zero therefore stays \(O(K)\).

For precision, gauge transformations are \(W^{1,6}\) maps into
\(SU(2)\); locally vary a transformation on the right by \(\exp u\)
with mean-zero \(u\). The derivative of the Coulomb condition is
\(\delta(d+[b,\cdot])\) from mean-zero \(W^{1,6}\) to mean-zero
\(W^{-1,6}\). It is an isomorphism: the perturbation is compact by
the compact embedding into continuous functions and \(b\in L^6\);
the kernel is trivial by testing against \(u\), Sobolev–Poincaré
and small \(\|b\|_3\). The implicit function theorem applies.
The \(H^1\) norm varies continuously by the curl equation and \(L^6\)
continuity. For closedness, transformations \(v\) have bounded
\(W^{1,6}\) by \(dv=vb-av\); compact uniform convergence along a
subsequence and weak convergence pass the gauge equation and the
small \(H^1\) bound to the limit. Local branches agree up to spatial
constants: a transformation \(u\) between small Coulomb representatives
satisfies \(du=ub'-bu\); applying \(\delta\) and testing against
\(u-\bar u\) bounds \(\|du\|_2^2\) by
\(C(\|b\|_3+\|b'\|_3)\|du\|_2^2\). Thus on the time interval local
branches glue after a time-only rotation imposing \(\int b_0=0\)
and matching at one overlap time. The temporal curvature equation
and \(\delta\partial_t b=0\) give
\(\delta d b_0=-\delta(R_{t\cdot}+[b,b_0])\) up to the bracket
sign convention; the same absorption proves the second bound.
The last bound in (3) follows from the covariant bound, the scalar
Kato inequality and Hölder. All curvature and Maxwell identities
here involve only weak first derivatives as in the cited double.

Put \(B_*(t)=\|b(t)\|_\infty+\|b_0(t)\|_\infty\). We claim
\[
                      \|B_*\|_{L^2_t}\le C_\epsilon N^\epsilon
                      \quad(\epsilon>0).                      \tag{4}
\]
Both potentials are order minus one Hodge operators applied to
components of \(G,\sigma G\) and products of potentials, by the
two elliptic equations above. The product contribution in sup norm
is \(O(K B_*)\) by \(L^6\to L^\infty\), hence absorbed. These norms
are finite a priori: the products first belong to \(L^3\), giving
\(W^{1,3}\) and all finite \(L^p\), then \(W^{1,6}\).

For a smooth dyadic Hodge band \(G_P\) on one-forms (identify spatial
two-forms by the spatial star), the contribution to \(B_*\) is at most
\[
                C P^{-1}\log(2P)\|G_P\|_\infty .              \tag{5}
\]
Indeed the kernel of the inverse derivative is bounded by \(Cr^{-2}\)
and its first derivative by \(Cr^{-3}\) near the diagonal, by the
elliptic parametrix. Within \(2/P\) integrate directly. Outside
\(1/P\) use a smooth cutoff and write \(G_P\) as a sum of first
derivatives of tensors bounded by \(CP^{-1}\|G_P\|_\infty\), by
\((d\delta+\delta d)\Delta_H^{-1}\) with a slightly enlarged smooth
band. The usual smooth dyadic multiplier kernel bound here is
\(C_m P^{3-1}(1+Pr)^{-m}\) for a first derivative of the band inverse
Laplacian, by smooth semiclassical elliptic functional calculus.
Integration by parts separately on the halves costs at most a logarithm
both in the volume and on the equator: the area in a radius \(r\)
ball is \(O(r^2)\). Smooth coefficient derivatives are harmless.
This proves (5) without treating multiplication by the wall sign as
a smooth operation. The bottom band costs a constant times \(\|G\|_2\).

Frequencies \(P>N^4\) in (5) sum to \(O(1)\) by Bernstein and (3).
The exact Hodge part at \(P\) has \(L^2\) norm at most
\(CP^{-1}B_* K\) by the two divergence equations. Thus its sum
in (5) is \(O(K B_*)\) by Bernstein and is absorbed. On the coexact
pair the first-order Maxwell evolution is unitary and splits into
Hodge half waves since curl squared is \(\Delta_H\). The source
in \(L^2_x\) is at most \(CK B_*\). On any interval \(I\) of length
\(h\le1\), Strichartz, Duhamel and Bernstein give
\[
 \|(G_P)_{\rm coex}\|_{L^2(I;L^\infty)}
 \le C_p P^{1+1/p}(K+K\sqrt h\,\|B_*\|_{L^2(I)})
\]
for arbitrarily large finite \(p\). Thus for any \(\delta>0\), by
choosing \(p\) large, (5) yields
\(\|B_*\|_{L^2(I)}\le C_\delta N^\delta(1+\sqrt h\,\|B_*\|_{L^2(I)})\).
Partition into \(O_\delta(N^{2\delta})\) equal intervals short enough
to absorb. Summing squares proves (4) with \(\epsilon=2\delta\).

## Flat spacetime estimates

Set \(\epsilon=10^{-5}\). In the signed integral on \([1/4,3/4]\)
smooth its time indicator at scale \(N^{-1/1000}\), costing
\(O(N^{2-1/2000})\) by (1) (bounded \(N\) is harmless).
Use a fixed finite partition into conformal Minkowski charts with
compact closure inside the unit slab. Near the equator the reflecting
surface is a spatial plane in these charts: center polar distance
\(r\) at a point of the equator and use flat coordinates
\((\sin t,\sin r\,\omega)/(\cos t+\cos r)\) with time translated
to the chart center. The equator is a great sphere through that point.
Away from the wall the sign is constant. Use sufficiently small charts.
Let \(U\) denote the flat two-form \(G\) times a fixed smooth cutoff
equal to one on the corresponding partition support, extended by zero.
Conformal invariance of both Maxwell equations in four dimensions gives
\[
 \|dU\|_{L^2_{t,x}}+\|\delta_{\rm Mink}U\|_{L^2_{t,x}}
          \le C N^\epsilon,\qquad
 \|U\|_{L^\infty_t L^2_x}\le C,\quad
 \|\partial U\|_{L^\infty_t L^2_x}\le CN .                    \tag{6}
\]
The first estimate uses (3)–(4) in cylinder coordinates, then bounded
Jacobian. For the last two, flat time slices on the support are
uniformly spacelike graphs in cylinder coordinates. They extend to
global such graphs in the slab: near the center their slope is small,
so cut off the deviation from the central spatial value on a slightly
larger ball. The Maxwell and covariant wave energy divergence laws in
the cited cone proof give fluxes \(O(K^2)\) and \(O(N^2)\) by (1)
and positivity on these graphs (the spatial currents have size at most
the energy density). To remove the connection use also
\(B_*\le CN\) pointwise from the elliptic \(L^6\) estimate on \(G\)
and product absorption. This argument does not restrict an \(L^2_t\)
estimate to a tilted slice.

Use spatial dyadic bands \(P\ge1\) in flat coordinates. Split the
electric and magnetic vectors into longitudinal and transverse parts.
The longitudinal part has spacetime \(L^2\) norm \(O(N^\epsilon/P)\)
by divergence for \(P>1\), and time derivative \(O(N^\epsilon)\)
in spacetime \(L^2\) by the evolution equation. Its \(L^4_{t,x}\)
norm is \(O(N^\epsilon)\) by spatial Bernstein \(P^{3/4}\) and
one-dimensional time interpolation. For \(P>N\) one also has
\[
       \|U_{P,\rm long}\|_4
       \le C P^{3/4}(N/P)^{1/2}(N^\epsilon/P)^{1/2}
\]
by (6). For summability simply sum the first bound up to
\(N^4\) and the second thereafter. The bottom band is bounded by (6).

The transverse part splits into two half waves with forcing of
\(L^2_{t,x}\) norm \(O(N^\epsilon)\). Its \(L^4_{t,x}\) norm is
\(O(P^{1/2}N^\epsilon)\) by flat Strichartz on the fixed time support.
For \(P>N\), subdivide adaptively: start a new interval whenever the
accumulated \(L^1L^2\) forcing reaches \(N/P\). There are at most
\(1+C N^\epsilon P/N\) intervals, each with bound \(CP^{1/2}N/P\).
Consequently
\[
 \|U_{P,\rm tr}\|_4\le C N^{1/2+\epsilon}(N/P)^{1/4}
 \quad(P>N),\qquad \|U\|_4\le C N^{1/2+2\epsilon}.             \tag{7}
\]

Keep only transverse bands \(N^{.92}\le P\le N^{1.02}\) and in
each wave sign keep modulations \(|\tau\mp|\xi||\le N^{.12}\).
Call the retained sum \(U^o\). For a dyadic modulation \(H\ge1\)
the spacetime Fourier \(L^2\) norm is \(O(N^\epsilon/H)\) by the
forced half-wave equation. On modulation below one use (6).
Writing the inverse transform as a superposition of free waves with
time phases \(e^{it\theta}\), Cauchy–Schwarz in modulation costs
\(O(H^{1/2})\); thus even replacing the Fourier amplitudes by their
absolute values costs at most \(CP^{1/2} N^\epsilon H^{-1/2}\)
in \(L^4\) by free Strichartz. Summing with (7) gives
\[
 \|U-U^o\|_4\le C N^{.497},\qquad
 \|\mathcal F^{-1}|\widehat {U^o}|\|_4\le C N^{.511}.         \tag{8}
\]
For vector sums the absolute-value estimate may equivalently be
applied separately to each sign and band and then summed. Also
\(\|\partial U^o\|_2\le CN\) by bounded overlap. Norms without
mixed subscripts in this section are spacetime norms.

## Wall and null cancellation

In the integral replace \(DG\) by the flat derivative of \(U\),
retaining the smooth changes of frames in the trilinear symbol.
The order-zero errors cost \(O(N^{1+5\epsilon})\) by (7) and
\(\|(1+|b|+|b_0|)G\|_2=O(N^\epsilon)\) in cylinder coordinates.
Replacing the two undifferentiated factors by \(U^o\) costs
\(O(N^{1.998})\) by (6)–(8): use the triangle inequality
\(\|U^o\|_4\le C N^{1/2+2\epsilon}\), not the estimate with
absolute Fourier amplitudes, in the cross term.

Replace the plane sign by its convolution in the normal spatial
coordinate with a Schwartz kernel of mass one, Fourier support
\([-N^{.75},N^{.75}]\), obtained by rescaling a fixed kernel.
The difference decays faster than any power of \(N^{.75}|x_n|\).
On a strip of width \(r\) about the plane each retained factor has
spacetime \(L^2\) norm on the fixed chart bounded by
\[
          C N^{.001}\sqrt r\,(N^{.65/2}+N^{(1.02-.65)/2}).
\]
Indeed for \(|\xi_n|\le N^{.65}\) use normal Bernstein and (6)
in spacetime \(L^2\). For larger normal frequencies use the same
free-wave superposition as above: on each parallel plane Plancherel
in time and tangential space changes \(\xi_n\) to \(\pm|\xi|\),
costing at most \(C N^{(1.02-.65)/2}\) in norm by its Jacobian,
splitting the two normal signs. The modulation sum costs \(O(N^\epsilon)\)
per band. Thus the sign error times one retained factor has \(L^2\)
norm \(O(N^{-.049})\) by summing dyadic strips starting at
\(r=N^{-.75}\). For the other retained factor use
\(\|U^o\|_{L^2_tL^\infty_x}\le C N^{1.022}\) on the fixed time
interval, by the free-wave superposition, nonendpoint Strichartz and
Bernstein with \(p\) sufficiently large as in (4). Pair with
\(\partial U\) in \(L^\infty_tL^2_x\) by (6). This costs
\(O(N^{1.973})\) without differentiating the wall.

All remaining coefficients are smooth compactly supported functions
with derivatives of order \(j\) bounded by \(C_jN^{.001j}\), times
either one or the smoothed sign. Truncate the compactly supported
part in spacetime frequency at \(N^{.1}\) by a smooth multiplier;
the discarded sup norm is \(O(N^{-10})\) by integration by parts.
For the sign, multiply the smoothed sign first by a fixed compact
normal cutoff equal to one on the original chart support. Its
one-dimensional Fourier transform has \(L^1\) norm \(O(\log N)\)
by the uniform \(L^1\) derivative bound and second derivative bound
\(O(N^{.75})\) in \(L^1\). Truncating this product at \(N^{.76}\)
likewise costs \(O(N^{-10})\) in sup norm by higher derivatives.
These replacements can be made successively with bounded sup norms.
Thus the total coefficient frequency has size \(O(N^{.76})\);
the Fourier \(L^1\) norm is \(O(N^{.006})\) by four-dimensional
volume up to \(N^{.001}\), integration by parts above it, and the
logarithmic factor.

Frequency support now permits restricting the differentiated factor
to \(|\xi|+|\tau|\le N^{1.03}\) for large \(N\). Its longitudinal
derivative costs \(O(N^\epsilon)\) in \(L^2\) by the divergence and
evolution equations. Transverse spatial frequencies below \(N^{.92}\)
cost \(O(N^{.92}+N^\epsilon)\) in derivative \(L^2\), again by
evolution. On transverse modulations above \(N^{.12}\) the derivative
costs \(O(N^{1.03-.12+\epsilon})\) by (6). These errors are all
acceptable by (7)–(8), using bounded coefficients. Only three
transverse nearly characteristic factors remain.

To preserve the tensor structure under coefficient truncation,
choose a fixed basis
of the finite-dimensional vector space of constant trilinear tensors
vanishing on all parallel null Maxwell inputs (including the derivative
covector in the third slot). Expand the chart tensor in this basis
before applying any scalar cutoffs, separately for the identity
and star parts of \(R\). Each belongs to the space pointwise:
for a common null covector \(l\), the two-forms are \(l\wedge a\)
with \(l\cdot a=0\), a space preserved by the Hodge star and by
conformal frame changes. The first contraction in \(H\) is proportional
to \(l_\mu l_\nu\) and cancels upon antisymmetrization; also
\(\sum_i R_{ti}l_i=0\) in the cylinder orthonormal frame. Thus each
constant basis tensor separately has the required cancellation.

For any contributing Fourier triple replace each time frequency by
its signed cone value, changing the total by \(O(N^{.12})\).
The three null covectors sum to \(O(N^{.76})\), and all spatial
lengths are at least a constant times \(N^{.92}\). Two time signs
agree and one is opposite. Writing the two like-signed lengths as
\(a,b\), the triangle deficit \(a+b-|\xi_1+\xi_2|\) is
\(O(N^{.76})\); by squaring, the two directions differ by
\(O(N^{-.08})\). The opposite direction after sign reversal obeys
the same bound by the vector sum. The transverse half-wave amplitudes
are exactly Maxwell polarizations for their respective cone signs
(this is the Fourier eigenspace equation for the free curl system).
Rotating their spatial directions to a common signed direction
changes normalized amplitudes by \(O(N^{-.08})\); the normalized
derivative covector incurs also \(O(N^{.12-.92})\). Multilinearity
and the preceding cancellation therefore gain \(O(N^{-.08})\)
against the product of absolute Fourier amplitudes with one derivative.
For each coefficient frequency, bound this absolute convolution by
Hölder after inverse transformation of the absolute amplitudes,
using (8) twice and Plancherel for the derivative. Summing signs
and integrating the coefficient transform costs at most
\[
               C N^{-.08+.006+2(.511)+1}.
\]
All errors are bounded by the right side of (2). This proves (2).

## Iteration

By comparability on unit slabs and the mean value theorem, (2) bounds
the increment of \((2+J)^{1/10000}\) by a constant (for bounded
\(J\) use comparability directly). Iterate in steps of length \(1/2\)
starting at \(1/4\), using only steps whose surrounding unit interval
is available. The two remaining end pieces have bounded length and
are covered by the original cone bound. Raising to power \(10000\)
proves the assertion. A polynomial upper bound still permits an
unbounded orbit on an infinite time interval.
