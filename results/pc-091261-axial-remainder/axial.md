# An eighth-order bound on the possible advantage of breaking axial symmetry

Partial result for [PC-91261](https://openrsi.foundation/openrsi-physics/commons/p/PC-091261/).
In the precise binary, static, isotropic problem of
[Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/11291),
there is an absolute $C$ such that for all sufficiently small $\chi>0$,
$$
 C_*\chi^7-C\chi^8 \le R_{\rm ax}(\chi)\le R(\chi)
 \le C_*\chi^7+C\chi^8,\qquad C_*=\frac{\pi}{69\,672\,960}.
$$
In particular $0\le R-R_{\rm ax}=O(\chi^8)$. The leading coefficient,
tilted-layer construction and qualitative equivalence are due to the
proposers; see their [fixed analysis](https://github.com/DelicateNorman/axial-casimir-repulsion/blob/cf80f0f5e2ec0b5836f50540a743f416c5172b4d/proof.md).
The new estimate uses a symmetric kernel cancellation and comparison
directly with a prescribed fill, without a weak-limit subsequence.
It does not establish equality or a strict gap at any fixed contrast.

## Setup

Use physical coordinates throughout. Set $v=e_3$, $h=1-x_3\ge1$,
$r=|x-v|$, $u=h/r$, $e=(x-v)/r$, $a=e-(e\cdot v)v$, $w=r^{-7/2}$.
All masks and fills are zero above the plane. Write $M$ also for the
indicator function, $A(M)=\int w^2 M$, and
$B(f)=-2\langle fD,P(fG)\rangle$. By Sections 3, 5–7 of the fixed analysis,
$$
 F_\chi(M)/\chi^2=-36\int (u/\chi)w^2 M+B(M)+O(\chi A(M)),
 \qquad A(M)=O(\chi^5)\ \text{if } F_\chi(M)\ge0.
$$
These uniform estimates use boundedness of $P$ on $L^2(r^{-1}dx)$
and the Neumann expansion; the second follows by placing at least half
the weighted mass in $u\lesssim\chi$. We will keep the linear cost
on the entire half-space, including the exterior of the grazing cone.

## A symmetric second-order kernel estimate

Put $T(f)=6\langle wf a,P(wf v)\rangle$. For any real $f$ supported in
$u\le\chi$,
$$
 |B(f)-T(f)|\le C\chi\|wf\|_2^2.                         \tag{1}
$$
Here and below it suffices to take bounded fills. Indeed the exact fields
in Section 3 give, on this cone,
$$
 D=r^{-4}(D_b+O(\chi)),\quad G=r^{-3}(G_b+O(\chi)),\quad
 D_b=-3(va^T+av^T),\quad G_b=3aa^T-I .
$$
The replacements cost the stated error by weighted boundedness and
duality. With $p=wf$ the remaining form is a sum of
$\langle p L_{i\ell}, P_{ij}(p H_{j\ell})\rangle$ with
$L=-2r^{-1/2}D_b$, $H=r^{1/2}G_b$. Replacing each product of
coefficients at $x,y$ by the average of the two same-point products
costs a kernel with factor
$$
 -\tfrac12(L_{i\ell}(x)-L_{i\ell}(y))(H_{j\ell}(x)-H_{j\ell}(y)),
$$
since $P_{ij}$ has an even kernel and the scalar input is the same on
both sides. The delta part cancels and the remaining kernel is locally
integrable (equivalently use symmetric principal-value truncations).

On comparable dyadic shells of radius $R$ the kernel in absolute value
is bounded by $C R^{-2}|x-y|^{-1}$, by the two Lipschitz differences
(use boundedness for separations comparable to $R$). On the cone its
row and column integrals are $O(\chi)$: the vertical thickness is
$O(\chi R)$ and the horizontal integral of inverse distance is $O(R)$.
For noncomparable shells $R<S$ separated by at least two dyadic steps,
the bound is $C(S/R)^{1/2} S^{-3}$. Each shell of radius $R$ has cone
volume $O(\chi R^3)$, so the block norm is $O(\chi R/S)$.
Summing these geometric bounds proves the error estimate for this step.
The same-point product is
$LH^T=6[(3|a|^2-1)va^T-av^T]$.
Since $P_{ij}=P_{ji}$ and $|a|^2=1-u^2$, the resulting form differs
from $T(f)$ by $O(\chi^2\|p\|_2^2)$ by ordinary contraction. This proves (1).

We need the following extension, writing $m=M1_{\{u\le\chi\}}$,
$l=M-m$, $J=\int (u/\chi)w^2 l$:
$$
 |B(M)-T(M)|\le C\chi A(m)+C\sqrt{\chi A(m)A(l)}+o(1)J.       \tag{2}
$$
To see this, first do the same symmetric replacement with the **exact**
angular coefficients $r^4D,r^3G$ in place of $D_b,G_b$. They are
smooth on the unit sphere. In the resulting same-point contraction
the difference from $T$ consists of terms
$\langle p\,O(u),P_{ij}p\rangle$, $p=wM$, by the above algebra
and the exact angular formulas. Call the double-difference kernel $K$.

For the core-core term use (1). For the mixed term of $K$, one shell
is cone restricted and the other unrestricted. On comparable shells
the squared kernel integrates to $O(\chi)$ since
$\int_{|x-y|\le CR}|x-y|^{-2}dy=O(R)$. On separated shells the
previous block bound becomes $O(\sqrt\chi R/S)$. Thus the mixed
operator norm is $O(\sqrt\chi)$. For the same-point terms it suffices
to show
$$
 \|1_{\{h\ge1\}}u P_{ij}(wm)\|_2\le C\sqrt\chi\|wm\|_2 .
$$
Indeed a coefficient on the core side already costs $O(\chi)$.
On comparable shells the output with $u\le 8\chi$ is handled by
contraction (take shell index difference at most one). In a dyadic
output band $d<u\le 2d$, $d\ge8\chi$, the vertical separation is
at least $c dR$ for comparable radii of scale $R$. The absolute
projection kernel integrated horizontally is then at most $C/(dR)$.
The input and output thicknesses are $O(\chi R)$ and $O(dR)$,
respectively. Schur's test gives norm $O(\sqrt{\chi/d})$ before,
and $O(\sqrt{\chi d})$ after, multiplication by $u$. Summing in $d$
is geometric. Separated shells use the same volume estimate as for
$K$ since their projection kernel is bounded by $C S^{-3}$.

Finally on $l$ alone split at $u=\sqrt\chi$. The part below this
cutoff has error $O(\sqrt\chi A(l))$ by (1) with cone width
$\sqrt\chi$. The rest has mass at most $\sqrt\chi J$; all terms
involving it cost $O(\chi^{1/4}J)$ by global weighted boundedness
of $B$, ordinary boundedness of $T$, and $A(l)\le J$. This proves (2)
with uniform little-oh.

## Testing against the optimal fill

Use the spherical fill $\theta=(1-12u/\chi)_+/2$.
The mixed terms of $T$ between $\theta$ and $M$ satisfy
$$
 |T(M)-T(M-\theta)+T(\theta)|
 \le C\chi^6+C\chi^3\sqrt{A(l)},\qquad |T(\theta)|\le C\chi^6.  \tag{3}
$$
Here are the estimates. For $p=w\theta$ or $w\theta a_i$, the
horizontal Fourier representation of $P_{i3}$ at frequency $k$
has vertical convolution kernel of magnitude
$|k_i|e^{-|k||h-h'|}/2$ (differentiate the one-dimensional Green
function). Consequently
$$
 \sup_h\|(P_{i3}p)(\cdot,h)\|_{L^2_\perp}
 \le \tfrac12\int\|\nabla_\perp p(\cdot,h')\|_{L^2_\perp}\,dh'
 \le C\chi^{7/2}.
$$
Indeed $|\nabla_\perp p|\le Cr^{-9/2}$ on $r\ge12h/\chi$, zero
elsewhere a.e.; the fill vanishes continuously at its radial edge.
For any core mask, $\|(wm)(\cdot,h)\|_{L^2_\perp}\le C(\chi/h)^{5/2}$,
also valid for $\theta$. This gives the $\chi^6$ terms. For the
exterior use instead
$$
 \|P_{i3}p\|_2\le C\int
 \big(\|p(\cdot,h)\|_{L^2_\perp}\|\nabla_\perp p(\cdot,h)\|_{L^2_\perp}\big)^{1/2}
 \,dh\le C\chi^3.
$$
This follows by Minkowski, since the vertical kernel has $L^2$ norm
at most $C|k|^{1/2}$, followed by horizontal Plancherel and
Cauchy–Schwarz. The two placements of the fill use self-adjointness
of $P_{i3}$. This proves (3).

## Comparison and recovery

For $f=M-\theta$, orthogonality of $a,v$ and $\|P-I/2\|=1/2$ give
$T(f)\le3\int w^2 f^2$. By (2), (3), $A(M)=O(\chi^5)$ and
Young's inequality, the scaled force for a nonnegative competitor is
at most
$$
 \int w^2[3(M-\theta)^2-36(u/\chi)M]+O(\chi^6)+2J.
$$
Indeed the mixed errors are at most $C\chi^3\sqrt{J}\le J+C'\chi^6$.
Since $M^2=M$, the bracket equals
$3\theta^2+[3-6\theta-36u/\chi]M$. The coefficient is nonpositive
everywhere and at most $-33u/\chi$ on the exterior, absorbing $2J$.
In spherical coordinates about the source,
$$
 3\int w^2\theta^2=\frac{3\pi}{8}\int_0^{\chi/12}
 u^4(1-12u/\chi)^2\,du=C_*\chi^5 ,
$$
using $r\ge1/u$. This gives the upper bound.

For the lower bound use the axial layer recovery of Sections 13–15
of the fixed proof, at each fixed small $\chi$, with fill $\theta$
and normal $(a/|a|+v)/\sqrt2$, writing $N$ for its rank-one projection.
The recovered second coefficient is
$$
 B(\theta)-2\int\theta(1-\theta)D:NG .
$$
This use on an unbounded fill is only a limit of bounded designs:
truncate radially in cylindrical coordinates and in height, then
approximate on each bounded rectangle by axial step fills in $[0,1]$.
The fills converge in $L^1(w^2dx)$ and $L^2(w^2dx)$ by bounded
approximation and exhaustion, so the linear and local integrals
converge for fixed $\chi$, and $B$ converges by weighted boundedness.
The uniform expansion error after layer averaging is bounded by
$C\chi\int w^2\theta=O(\chi^6)$ in scaled units, since the binary
weighted masses converge to that of the fill. No common period or
container is required.

By (1) and (3), $B(\theta)=O(\chi^6)$. The angular formulas above
give $-2D:NG=w^2(3+O(\chi))$ on the support. Thus the recovered
scaled force is within $O(\chi^6)$ of
$$
 \int w^2[3\theta(1-\theta)-36(u/\chi)\theta]
 =3\int w^2\theta^2.
$$
Multiplication by $\chi^2$ proves the claim for the two suprema.

