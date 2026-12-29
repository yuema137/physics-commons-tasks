# A moving-frame density bound for the Minkowski octahedron packing

Partial result for [PC-841](https://openrsi.foundation/openrsi-physics/commons/p/PC-000841/).
Put $O=\{x:\|x\|_1\le1\}$ and
$$
B=\tfrac13\begin{pmatrix}2&-1&-3\\3&-2&1\\1&3&-2\end{pmatrix},
\qquad |\det B|=38/27 .
$$
Use Euclidean and Frobenius norms unless indicated otherwise.

**Theorem.** There are absolute constants $\epsilon_0,c>0$ with the following
property. Let $X_i+Q_i O$, $i\in\mathbb Z^3$, be a packing with
$Q_i\in SO(3)$. For just the three positive coordinate steps $e$, assume
$$
|X_{i+e}-X_i-Q_i Be|+\|Q_{i+e}-Q_i\|\le\epsilon\le\epsilon_0 .
\tag{1}
$$
Then the upper occupied fraction is at most $18/19$. In fact for
$I_R=\{i:X_i\in[-R,R]^3\}$ and $R\ge1$,
$$
|\det B|\left(\# I_R+c\sum_{i\in I_R}\sum_e
 (|X_{i+e}-X_i-Q_i Be|^2+\|Q_{i+e}-Q_i\|)\right)
\le (2R)^3+O(R^2).
\tag{2}
$$
All constants are uniform. In particular a uniformly positive mean
local defect forces a strict density loss.

The [bounded-perturbation theorem](https://github.com/OpenRSI-Foundation/physics-commons/issues/635)
and its [radius extension](https://github.com/OpenRSI-Foundation/physics-commons/issues/2790)
use $X_i=ABi+u_i$ with $\|A-I\|,\sup|u_i|,\sup\|Q_i-I\|$
all at most $10^{-4}$ or, in the extension, $1/25$.
We use their face, triangle, and homogeneous strain calculations below.
Our result is not a radius improvement: the local tolerance is unspecified.
It removes the global affine approximation, bounded offsets and common
orientation neighborhood. The new steps are a cube kernel calculation,
a cancellation for the moving frames and an estimate on actual image
volumes. Compare the local comparison framework of
[Kallus and Kusner](https://arxiv.org/abs/1509.02241).
We do not handle arbitrary two-particle cells, defects in the indexing,
or the unrestricted conjecture.

## Local data

Write $a,b,c'$ for the three coordinate steps (use $c'$ to distinguish
the third step from the constant in (2)). In the following order take
$$
s=a,b,c',a+b,b+c',c'+a,a+b+c',\quad
d_s=Bs,\quad n_s=\operatorname{sgn}d_s,\quad
38w_s=9,9,9,6,6,6,12 .
$$
Thus $n_s\cdot d_s=2$, $\sum_s w_s n_s d_s^t=I$ by multiplication.
Write $\Delta_s f_i=f_{i+s}-f_i$. On every edge of type $s$ put
$$
T_s(i)=\tfrac12(Q_i+Q_{i+s})n_s\cdot\Delta_s X_i-2 .
$$
By (1), on any fixed finite stencil all frames differ by $O(\epsilon)$
and each edge differs from its reference vector rotated by any frame
there by $O(\epsilon)$. Constants below depend only on fixed stencils and $B$.

We recall why $T_s(i)\ge |(Q_i-Q_{i+s})n_s|/32$.
Set $D=\Delta_s X_i$, $p=Q_i n_s$, $q=Q_{i+s}n_s$,
and choose $y$ opposite $p-q$ of length $1/32$ (zero if equal).
On $D/2+y+t(p+q)$ relative to $X_i$, the facing planes occur at
$$
t_1=(1-p\cdot(D/2+y))/(3+p\cdot q),\quad
t_2=(-1-q\cdot(-D/2+y))/(3+p\cdot q).
$$
Both are $O(\epsilon)$ since $y\perp p+q$. Throughout the intervening
segment the respective body coordinates are within $1/32+O(\epsilon)$
of $\pm d_s/2$, whose entries have magnitude at least $1/6$.
Hence $t_2<t_1$ would give interior overlap. Subtraction proves the claim.

For the index cube $i+[0,1]^3$ let $L_i$ be the sum of $T$ on all
19 edges of the listed types contained in it (12 sides, six positive
face diagonals and one body diagonal). Then
$$
0\le L_i=O(\epsilon),\qquad
\max_{v\in\{0,1\}^3}\|Q_{i+v}-Q_i\|\le C L_i .
\tag{3}
$$
Indeed on each $a,b$ square both $a$ sides and the diagonal control
differences on $n_a=n_{a+b}$. By paths these control both $b$ sides
on $n_a$, while the $b$ sides themselves control $n_b$. Control on
two nonparallel normals controls the rotation difference, since the
third vector can be taken to be their cross product. Cycle the letters.

## A cube, not a homogeneous strain

On the eight corners set $u(v)=Q_i^t(X_{i+v}-X_i)-Bv$.
By (3), every linear form $n_s\cdot(u(v+s)-u(v))$ on the 19 edges
is $O(L_i)$, by replacing both endpoint frames in $T$ by $Q_i$.
The common kernel, with $u(0)=0$, consists **only** of $u(v)=KBv$
where $n_s^t Kd_s=0$ for all seven steps. Indeed $n_a\cdot u$
is constant on each $a,b$ square by its two sides parallel to $a$
and its diagonal. So it depends only on the third bit. Cyclically,
with $N$ having rows $n_a^t,n_b^t,n_{c'}^t$, one gets
$$
NKB=\begin{pmatrix}0&0&x\\y&0&0\\0&z&0\end{pmatrix},\qquad
x+y+z=0 ,
$$
where the last constraint follows from the body diagonal and
$n_{a+b+c'}=n_a+n_b+n_{c'}$. The matrix $N$ is invertible.
Direct substitution of $K=N^{-1}(NKB)B^{-1}$ gives
$\operatorname{tr}K=0$ and
$-\operatorname{tr}(K^2)/2=(4/13)\|K\|^2$.

Project the corner data orthogonally onto this kernel, obtaining $K_i$.
The linear edge map has a positive minimum norm on the unit sphere
of the orthogonal complement. Thus
$$
\|K_i\|=O(\epsilon),\qquad \max_v|u(v)-K_iBv|\le C L_i .
\tag{4}
$$
Interpolate $F(Bi)=X_i$ affinely on the six tetrahedra per cube
given by all orders of adding the three steps. This agrees on common
faces. For each order $\pi$ let $G_{i,\pi}$ be the physical gradient
and $H_{i,\pi}=Q_i^tG_{i,\pi}-I$. By (4),
$H_{i,\pi}=K_i+O(L_i)$. Expanding the determinant gives
$$
\det G_{i,\pi}\ge1+\operatorname{tr}H_{i,\pi}
+\tfrac15\|K_i\|^2-C\epsilon L_i .
\tag{5}
$$
Indeed the quadratic term changes by $O(\epsilon L_i)$ upon replacing
$H$ by $K_i$, and the cubic is $O(\epsilon)(\|K_i\|^2+L_i^2)$.

## Cancellation of frame drift

Use a bar for the average over the six orders. For each $s$ let
$A_s$ average over offsets $v$ with $v,v+s$ in the unit cube.
Write $D_{i,v,s}=\Delta_s X_{i+v}$ and
$P_{i,v,s}=(Q_{i+v}+Q_{i+v+s})/2$.
The trace identity gives exactly
$$
\operatorname{tr}\bar H_i-\sum_s w_s A_s T_s(i+v)
=\sum_s w_s\left[
 Q_i n_s\cdot E_{i,s}
+ A_s\big((Q_i-P_{i,v,s})n_s\cdot D_{i,v,s}\big)\right],
\quad E_{i,s}=\bar G_i d_s-A_s D_{i,v,s}.
\tag{6}
$$
For a finite index set $I$ denote by $b(I)$ the number of sites within
index sup distance 3 of both $I$ and its complement. We show that
the sum of (6) over $I$ is bounded in absolute value by
$$
C\epsilon\sum_{i\in I}L_i+C b(I).
\tag{7}
$$
Here the centering in (6) matters: an arbitrary single choice of
edges would leave first-order rotation terms.

First, as a linear combination of corner values of $X$, $E_{i,s}$
annihilates all affine data. Its coefficients are antisymmetric under
$v\mapsto{\bf1}-v$: reversing a path reflects each forward increment,
and the edge average has the same symmetry. It thus annihilates all
quadratics as well (use coordinates centered on the cube). On the
eight bits the monomials of degree at most two span dimension seven,
so $E_{i,s}$ is a constant multiple of
$\Delta_a\Delta_b\Delta_{c'}X_i$. Sum by parts once, shifting
$\Delta_a$ to $Q$. The remaining second difference of $X$ is
$O(\epsilon)$ by (1), while each first difference of $Q$ is bounded
by (3). The boundary terms are bounded by $C b(I)$ since only
differences of $X$ occur. This gives (7) for the first term.

In the other term replace $D_{i,v,s}$ by $Q_i d_s$ at cost
$O(\epsilon L_i)$ by (3). Let $M_i$ average all eight corner frames.
Replacing $Q_i$ by $M_i$ **in the difference** $Q_i-P_{i,v,s}$
costs $O(\epsilon L_i)$ after summing with weights: the removed term is
$$
\sum_s w_s (Q_i-M_i)n_s\cdot Q_i d_s
=\operatorname{tr}(I-Q_i^t M_i)
=\tfrac12\operatorname{avg}_v\|Q_i-Q_{i+v}\|^2 .
$$
For each $s$, $M_i-A_s P_{i,v,s}$ is a corner stencil on $Q$
annihilating affine data: both averages have mass one and barycenter
${\bf1}/2$. Expanding each shift as a product of $1+\Delta_e$
therefore leaves only mixed differences of order at least two.
Sum one difference by parts onto $Q_i d_s$, costing $O(\epsilon)$
by (1); the remaining differences of $Q$ are $O(L_i)$ by (3).
As before, a bounded shift of the summation set changes the bound by
at most $C b(I)$. This proves (7) without any control of absolute offsets.

Each of the at most four parallel edges per type receives weight at
least $\min w_s/4$. Thus (5)--(7), for sufficiently small $\epsilon_0$,
give
$$
\sum_{i\in I}\overline{\det G}_{i}
\ge \# I+c_1\sum_{i\in I}(L_i+\|K_i\|^2)-C b(I)
\tag{8}
$$
for an absolute $c_1>0$. By (3)--(4) the sum in (2) is controlled
by this defect sum.

## Counting in physical space

The interpolation is globally one-to-one. Here are details to avoid
assuming this from positivity of the determinants. In every ball of a
fixed small radius about any point, gradients differ from one rotation
by $O(\epsilon)$: the ball meets only a bounded stencil of cubes,
and (1) connects their frames. After undoing the rotation the map
on the ball is identity plus a function of Lipschitz constant below
$1/2$, by integration along segments. Thus it is injective there
and its image contains the concentric target ball about the image
of the center of half the radius, by contraction. These uniform inverse
charts give unique path lifting by subdivision into arcs of diameter
less than half that radius. In particular the map is onto. Lifts from
a fixed point vary continuously under a homotopy with fixed starting
point: use a common sufficiently fine subdivision by uniform continuity
and continue in the same open inverse charts for nearby paths.
Thus a loop contracts with lifted endpoint fixed, since the fiber is
discrete. Applying this to the image of a path between any two preimages
gives injectivity.

The images of cubes based in $I_R$ have disjoint interiors, total
volume $|\det B|\sum_{i\in I_R}\overline{\det G}_i$, and lie in
$[-R-C,R+C]^3$. Also $b(I_R)=O(R^2)$: the corresponding centers
lie in a bounded boundary layer by (1), and contain disjoint open
inballs of radius $1/\sqrt3$ about them. This proves (2) by (8).
Applying it at $R+1$ and using $\operatorname{vol}O=4/3$ proves the
claimed limsup bound.

## Why a single reference orientation need not exist

For small $t>0$ take $U(x)$ to be rotation about the vertical axis
through angle $t\log(1+|x|)$ in radians. Set
$Q_i=U(Bi)$ and $X_i=(1+20t)U(Bi)Bi$.
The derivative of $x\mapsto U(x)x$ differs from $U(x)$ in operator
norm by at most $t$, and its inverse is the same twist with $-t$.
Thus (1) holds with $O(t)$, but the rotations wind indefinitely, even
modulo the finite symmetries of $O$ (along a lattice ray angle increments
tend to zero and the angles diverge). No global small rotation neighborhood
works. Nor can the centers be a bounded perturbation of one linear
map in these labels: divide by the index along a nonvertical ray.

To check packing, reference separations of length at least two stay
at least two by the inverse Lipschitz bound $(1+t)/(1+20t)$.
For shorter separations $d=B(j-i)$, one has $\|d\|_1\ge2$:
$\max |(B^{-1})_{kl}|=33/38$ reduces any violation to the 26 nonzero
triples of sup norm one, whose norms are $2$ or $10/3$.
Use $n=Q_i\operatorname{sgn}(d)$, choosing either sign at zeros.
Since $\|U(x)-U(y)\|_{\rm op}\le t|x-y|$, the projection of the
center difference on $n$ is at least
$(1+20t)(2-4\sqrt3\,t)$ by integrating the derivative along the segment
(error at most $t|d|+t|d|^2/2$ before projection and dilation).
The sum of support values is at most $2+2\sqrt3\,t$ by the same
rotation bound. This proves separation for small $t$. Thus even
arbitrarily slow unbounded twisting is a genuine packing regime of
the theorem, not merely a formal choice of frames.
