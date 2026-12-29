# A sharp first-order clearance test for three rounded folds

For [PC-91198](https://github.com/OpenRSI-Foundation/physics-commons/issues/10714)
let \(B(\delta)\) be the infimum of integrated squared second fundamental
form over smooth isometric embeddings of the unit-width flat Möbius strip
of length \(\sqrt3+\delta\), including its boundary. I prove
\[
                 \limsup_{\delta\downarrow0}\delta B(\delta)<83.04 .
\]
The main result is a two-sided contact test, not an estimate of the
unrestricted limit. It eliminates the free gap from the leading-order
optimization for the common-profile family of
[proposal 11395](https://github.com/OpenRSI-Foundation/physics-commons/issues/11395),
[fixed text, Sections 2–5](https://github.com/DavetheSlayer/physics-commons-solutions/blob/03bbb73e519158331389508c64846fe43439120b/pc-91198/proof.md).
That construction gives 86.426 using \(K<1/3\) and a prescribed gap.
The review there already pointed out the freedom to increase the gap
and supplied numerical evidence for a supercritical example. The issue
is to decide when *small* gaps work. The answer involves a truncated
moment at a matched height, not just the full moment \(K\).

## Test and consequences

Use the profiles of Section 3 there: smooth increasing \(\Phi\) from
0 to \(\pi\), strictly increasing in the interior, and smooth \(\zeta\)
with \(\|\zeta\|_\infty<1\), nonnegative in the first half.
Under \(t\mapsto1-t\) they transform to \(\pi-\Phi,-\zeta\);
all positive-order endpoint derivatives vanish and \(\zeta\) vanishes
at the endpoints. Write
\[
 M=\int_0^1\sin\Phi,\quad K=\int_0^1\zeta\cos\Phi,\quad
 J=\int_0^1(\Phi'/\pi)^2G(|\zeta|),\quad
 G(x)=\operatorname{atanh}(x)/x,\quad G(0)=1.
\]
Set \(f=1-\zeta,\ H(t)=\int_0^t f\sin\Phi,\ C(t)=\int_0^t f\cos\Phi\).
Thus \(H(1)=M,\ C(1)=-K\). Fix \(0<e<1,\ b=1+e\), and define
\[
 q=H^{-1}(M/b),\qquad d=(1+K)e/2,\qquad
 D=(1-K)/2+bC(q),\qquad g_* = d+\max(0,-D).
\]

**Theorem.** In the exact closure branch below with widths \(w,w,bw\)
and first gap \(wg\), every fixed \(g>g_*\) gives embeddings for all
sufficiently small positive \(w\). If \(d\le g<g_*\), the last turn
intersects the interior of the opposite panel for all sufficiently
small \(w\) whenever the parameter pieces fit. For \(g<d\) the pieces
overlap in the developed strip. Equality at the critical gap need not
be decided: the infimum of limiting costs over fixed admissible gaps
at these profiles and widths is exactly
\[
 \frac{4\pi^2}{3}(2+1/b)J
 \left[3(1-K)+(3-K)e/2+3\max(0,-D)\right].                 \tag{1}
\]
In particular as \(e\downarrow0\) the extra gap tends to
\((3K-1)_+/2\); this limiting penalty need not be present at positive
\(e\). Here and below a gap means the minimum flat length across the
width, not the centerline panel length.

## Construction and normalization

For clarity the closure calculation used from the fixed text is
specified here. Put \(\ell=1/\sqrt3,\ h=\sqrt3/2\).
Starting with the identity frame and zero position, integrate
\(\gamma'=T,\ T'=\kappa N,\ U'=-m\kappa N,\ N'=\kappa(-T+mU)\)
in centerline arclength. On turn \(i=0,1,2\), with local coordinate
\(t\in[0,1]\), use
\[
 \lambda=(1,1,b),\quad p=(1,-1,1),\quad \eta=(1,-1,-1),\quad
 ds=\lambda_i w\,dt,\quad m_*=\ell+w r,\quad
 m=p_i(m_*+2\lambda_i w\int_0^t\zeta),\qquad
 \kappa=\frac{\eta_i(\pi+w a_i)\Phi'}{\pi\lambda_i w\sqrt{1+m^2}} .
\]
Panel \(i\) follows turn \(i\), has constant frame and length
\(L_i=m_*+wg_i,\ g_0=g\). A turn maps developed points
\((s+ym,y)\) to \(\gamma(s)+yW(s)\), \(W=mT+U,\ |y|\le1/2\).
Panels use the affine isometry between the slanted end rulings, **not**
a constant slope required to match both rulings. The seam reverses
\(y\). The turn derivatives in \((s,y)\) are
\((1+2yp_i\zeta)T,W\), giving an isometry with positive coordinate
Jacobian. Flat endpoint jets give smooth joins. The minimum developed
panel lengths are \(wg_i\).

Here are details to reproduce the first variations. At zero width the
successive incoming tangents are
\((1,0),(-1/2,h),(-1/2,-h)\), the normals \((-1)^i e_z\), and
the unit ruling axes \(A_i=(1/2,h),(1,0),(1/2,-h)\), respectively.
The frame closes to \(\operatorname{diag}(1,-1,-1)\) and the centerline
closes. The infinitesimal spatial rotations and turn translations
(coefficients of \(w\)) are
\[
 R_i=-\eta_i a_i A_i-\tfrac32(r+\lambda_iK)e_z,\qquad
 P_i=\lambda_i(p_i A_i/2+\eta_i(-1)^i h M e_z).
\]
Indeed the body angular velocity in \(t\) is
\(-\eta_i(1+wa_i/\pi)\Phi'(m,1,0)/\sqrt{1+m^2}\).
In its axis variation the cosine term integrates to zero by reflection,
and \(\int_0^1(\int_0^t\zeta)\Phi'\sin\Phi=K\) by parts.
Add the \(R_i\), and separately sum
\(P_i+(r+g_i)T_{i+1}+\ell(\sum_{j\le i}R_j)\times T_{i+1}\)
using zero-width tangents cyclically. Setting both sums to zero gives
\[
 a_0=a_1=-a_2=hM(1-e),\quad r=-K(1+e/3),\quad
 g_1=g_2=g-d                                             \tag{2}
\]
at zero width. The Jacobian of the two sums in
\((a_0,a_1,a_2,g_1,g_2,r)\) has determinant \(27/8\).
The exact rotation error in local rotation coordinates and translation
error, divided by \(w\), extend smoothly by integration of their
width derivatives (the rescaled ODE is smooth). Thus (2) has an exact
smooth continuation with errors \(O(w)\). In what follows leading
gaps always refer to (2).

Panel 2 lies in \(z=0\) by closure. In horizontal coordinates \(X,Y\)
the other panel heights divided by \(whM\), up to \(O(w)\), are
\[
 Z_0=1+(1-e)(\sqrt3 X-Y)/2,\qquad
 Z_1=(3+e)/2+(1-e)(\sqrt3 X+Y)/2 .
\]
These follow by tilting the planes by the cumulative \(R_i\) and
using the turn translations at the joins. The common limiting triangle
has vertices \(V_0=(\ell/2,1/2),V_1=-V_0,V_2=(-h,1/2)\).
Both \(Z_0\) and \(Z_1-Z_0\) are at least \(e\) there, hence
panels cannot intersect. All expansions on compact parameter domains
below are uniform, also in first derivatives, by smooth dependence.

## Opposite-panel contact

On a limiting turn ruling the normalized height interpolates between
the two adjacent panel heights: its derivative in \(t\) is
\(\lambda_i\eta_i(-1)^i(1+2yp_i\zeta)\sin\Phi/M\).
Thus turns 0 and 1 miss their opposite panels by the preceding
ordering. Turn 2 runs from the top to the bottom along the edge
from \(V_2\) to \(V_1\) as \(y\) increases. Put
\[
 H_y(t)=\int_0^t(1+2y\zeta)\sin\Phi,\qquad
 C_y(t)=\int_0^t(1+2y\zeta)\cos\Phi .
\]
At contact with the plane of panel 0 the limiting parameter \(t_y\)
must satisfy
\[
 b H_y(t_y)= M[1-(1-e)(y+1/2)] .                         \tag{3}
\]
It is unique and interior. If \(Y_0\) is transverse position in
panel 0's affine frame, measured from its centerline, then on turn 2
\[
 \frac{Y_0+1/2}{wh}
 = bK+e/2-g-1/2+bKy-bC_y(t)+O(w).                       \tag{4}
\]
For example at the start of turn 2 project the turn 1 translation
and panel 1 displacement on the transverse vector of panel 0.
The former gives \(-wh/2+O(w^2)\); the latter gives
\(L_1[-h-3w(r+K)/4]+O(w^2)\) by the relative rotation \(R_1\).
The initial ruling projects to \(wh bK+O(w^2)\) by the same rotation.
Integrating the projected turn derivative gives the last integral.

Crucially \(C_y(t_y)\) is **concave** in \(y\). It equals
\[
 \inf_{v\in\mathbb R}\left\{vH_y(t_y)+
 \int_0^1(1+2y\zeta)(\cos\Phi-v\sin\Phi)_+\,dt\right\}.
\]
Indeed \(v=\cot\Phi(t_y)\) realizes equality, and (3) makes each
competitor affine. Hence the largest limiting penetration in (4)
occurs at an endpoint. At \(-1/2\) we have \(t_y=q\); at \(1/2\)
we have \(1-q\) and \(C_{1/2}(1-q)=K+C(q)\) by reflection.
Both values of (4) are precisely \(-(g-d+D)\).
Strict negativity excludes contact, even for sequences approaching
the corners. Strict positivity persists at a fixed interior \(y\)
near an endpoint. The actual plane crossing then exists by the simple
root in (3), and falls inside panel 0: the limiting edge point is
strictly between its ends, and (4) puts it on the inward side.
This proves the obstruction, not merely failure of a separating plane.

## Contact between turns

Two consecutive turns meet in projection in the limit only at the
tight corner of their intervening panel \(i\). Use its longitudinal
coordinate \(x\) increasing along the strip and transverse coordinate
outward toward that corner (reverse transverse sign when necessary).
At the seam continue with the reversed strip coordinate. Traverse
both turns **away** from the panel, with \(u=1-t\) on the first,
\(u=t\) on the second. Let \(l,r'\) be their width multipliers.
At a possible collision the transverse distances from their respective
tight material edges are \(wP,wQ\) with bounded \(P,Q\ge0\):
at the join rulings the longitudinal separation is
\(wg_i+m_*w(P+Q)\), and moving along either turn costs only \(O(w)\).

Define
\[
 A(u)=\tfrac14\int_0^u f(1+3\cos\Phi),\qquad
 S(u)=\tfrac h2\int_0^u f(1-\cos\Phi).
\]
Relative to the tight join points, in units of \(w\), the two
longitudinal offsets are \(-\ell P-lA(u),\ \ell Q+r'A(v)\);
the inward distances are \(P+lS(u),\ Q+r'S(v)\), up to \(O(w)\).
Indeed at the tight edges the speed factor is \(f\) on both
outward traversals by reflection; the outgoing longitudinal tangent
projection before reversing is \((1-3\cos\Phi(t))/4\) and the
incoming one is \((1+3\cos\Phi(t))/4\). The inward projections
on the traversals are both \(h(1-\cos\Phi(u))/2\) in local time.
The absolute normal distances from the panel in the same units are
\(hlH(u),hr'H(v)\) to leading order. For panel 0 the signs are
opposite, forcing both times to zero in any collision limit, impossible
since \(g>0\).

For panels 1 and 2 relabel the multipliers as \(1,b\) and their times
as \(u,v\). In a collision limit \(H(u)=bH(v)=z\in[0,M]\).
Now \(S/H\) is increasing as a weighted average of
\((h/2)\tan(\Phi/2)\), so \(S(u)\ge bS(v)\) (also at zero by
continuity of the products). Matching inward distances forces
\(P+Q\ge S(u)-bS(v)\). Consequently the limiting longitudinal
gap divided by \(w\) is at least
\[
 g-d+(A+\ell S)(u)+b(A-\ell S)(v)
 = g-d+\tfrac12\int_0^u f(1+\cos\Phi)+bC(v).
\]
As a function of \(z\) this is concave: the two nonconstant terms
have decreasing derivatives \(\tfrac12\cot(\Phi(u)/2)\) and
\(\cot\Phi(v)\) in the interior. Its endpoint values are \(g-d\)
and \(g-d+D\), both strictly positive. Compactness thus rules out
every sequence of such collisions.

For completeness each individual turn is injective. Equal axial
projections on \(A_i\) force \(|\Delta y|=O(w|\Delta t|)\)
since \(W=2\ell A_i+O(w)\). The transverse-to-axis contribution
of this change of \(y\) is \(O(w^2|\Delta t|)\). At fixed \(y\)
the perpendicular derivative divided by \(w\) is, in the incoming
perpendicular tangent and signed normal basis,
\(\lambda_i(1+2yp_i\zeta)(\cos\Phi,\sin\Phi)+O(w)\).
Its interval averages have norms uniformly bounded below: the
limiting averages extend continuously to the diagonal, are nonzero
there and have positive second component off the diagonal.
Finally relative to either adjacent plane the normalized normal
displacement from the join has strict limiting sign away from that
join by the sine integral. Near the join, integrating
\(T'=\kappa N\) from that end gives a strict one-sided normal
component of \(T\) since \(N\) has positive dot product with its
endpoint value and the turning angle is strictly monotone. The
positive speed factor preserves separation. This covers the boundary
and the identified seam as well.

## Cost and explicit profiles

Summing lengths and integrating curvature gives
\[
 \delta=w[3(1-K)+3g-2Ke]+O(w^2),\qquad
 E=\frac{4\pi^2}{3w}(2+1/b)J+O(1).
\]
Indeed the turn energy density in \(ds\,dy\) is
\((1+m^2)^2\kappa^2/(1+ym')\) by the frame equations.
The length derivative is positive for \(g\ge d\), so **every**
sufficiently small excess occurs. Taking \(g\downarrow g_*\) after
the small-width limit proves (1).

Use limiting profiles \(\Phi=\pi t,\ \zeta=c\cos(\pi t)\). Then
\(K=c/2,\ J=\arcsin(c)/c\) by integrating the power series of
\(G\) with the even cosine moments. With \(a=\pi(1-q)\),
\(x=1-\cos a\), direct integration gives
\[
 x+c(x-x^2/2)=2e/b,\qquad
 C(q)=-c/2+[\sin a+c(a+\sin a\cos a)/2]/\pi .
\]
For \((c,e)=(9/10,11/200)\), \(2e/[b(1+c)]\le x\le2e/b<1\)
gives \(\sin a>.326\). With \(s=.326\), the bracket is at least
\(s+c(s-s^3/2)\) since \(a\ge\sin a,\ \cos a\ge1-\sin^2 a\)
and the resulting polynomial is increasing. Using \(\pi<22/7\)
gives \(D>.0029\). Also \(\arcsin c<1.12\) by the degree-seven
lower Taylor polynomial for sine. Substitution in (1) with
\(\pi<355/113\) gives \(<83.039\). The same checks with
\((c,e,s)=(3/4,1/100,.15)\) give \(D>.017\), so in particular
the review's gap \(g=(1+K)e\) works.

To realize these strict inequalities multiply \(\zeta\) by
\(\exp[-\rho/(t(1-t))]\) and take \(\Phi'\) proportional to this
same cutoff with integral \(\pi\), extending by zero at the ends.
As \(\rho\downarrow0\) dominated convergence gives convergence of
the moments and uniform convergence of the primitives; strict
monotonicity of the limiting \(H\) gives convergence of \(q\).
Thus fixed smooth profiles and fixed strictly feasible gaps realize
the stated strict bound. No classification of unrestricted competitors,
matching lower bound, or existence of the unrestricted limit follows.
