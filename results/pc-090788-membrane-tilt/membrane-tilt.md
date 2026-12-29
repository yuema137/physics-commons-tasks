# Low-rank tilting beyond the square-root scale for a free tethered membrane

**Partial result for [PC-90788](https://github.com/OpenRSI-Foundation/physics-commons/issues/5807).**
Use precisely the pinned, free rhombus of the question, $K=\kappa=1$.
For sufficiently large $\beta$ and $L\ge 8$ we obtain
$$
 \langle R_G^2\rangle\ \ge c\min\{L^2,\beta^{7/6}/\log^3\beta\}.
 \tag{1}
$$
For $L\ge m=\lfloor\beta^{1/6}\rfloor$, **every** pair of faces satisfies
$$
 1-\langle n_\alpha\cdot n_\gamma\rangle
 \le C L^2\log(2L)\,\beta^{-7/6}\log^2\beta. \tag{2}
$$
For $L<m$ use $CL^2\log(2L)/\beta$ instead. Thus all pairs have correlation
tending uniformly to one for $L=o(\beta^{7/12}/\log^{3/2}\beta)$.
These are growing-window results, not order at all sizes or a positive
size exponent at fixed temperature.

We build on Xinyi Bai's [7020, Theorem 3 and §§2,7](https://github.com/wwwbxy123/physics-commons-solutions/blob/a15896d6fa2ff7a62703b74cf614c92aee60edd1/pc-90788/PROOF.md):
we use the small-size estimates there, $\langle H\rangle\le C L^2/\beta$,
and the resistance and discrete Stokes ideas. The previous bounds had
$\beta$ in place of $\beta^{7/6}/\log^3\beta$ in (1) and pointwise
error $CL^2\log(2L)/\beta$. The new step is to pay the entropy cost of
tilting just a few linear combinations of normal jumps, cancelling the
bulk Gaussian determinants without assuming a harmonic Gibbs law.
The [high-temperature result 6924](https://github.com/OpenRSI-Foundation/physics-commons/issues/6924)
is in a different regime.

## 1. Local estimates

Partition each coordinate interval of $L\ge m$ cells into intervals of
integer length in $[m,2m]$. The resulting rectangles $Q$ share their
boundary vertices (the skeleton). Let $X_Q$ list the length errors
$|r_i-r_j|-1$ on all its edges, weighted by $1/2$ on perimeter edges
and by one otherwise, and all vector differences of adjacent unit
normals within $Q$, with fixed signs. Put $H_Q=|X_Q|^2/2$.
Then $H-\sum H_Q$ consists of cross-interface bending and at least
half the stretching energy on the skeleton (that is, on perimeter edges).

On any such rectangle of scale $s$ (side lengths between $s$ and $2s$)
the face adjacency graph satisfies
$$
 \max_{f,g}|z_f-z_g|^2\le C\log(2s)\sum_{f\sim g}|z_f-z_g|^2. \tag{3}
$$
Indeed select the lower triangle in each cell. Neighboring selected
faces connect by paths of length two with bounded overlap; each remaining
face touches its selected one. On the rectangular cell grid the normalized
product cosine modes have sup norm $O(1/s)$ and nonconstant eigenvalues
$\ge c(k^2+l^2)/s^2$ (Bai, Lemma 2.3). Cauchy-Schwarz with these weights
gives (3) by summing reciprocal squared frequencies.

Write $p$ for the planar reference embedding, $D_f$ for the affine
gradient on a triangle in orthonormal material coordinates. Let $U_f$
denote $D_f r$. If $H_Q$ is sufficiently small,
$$
 \min_{R\in SO(3)}\max_f |U_f-RD_fp|
 \le C\sqrt{H_Q\log(2m)}. \tag{4}
$$
In fact the three squared lengths determine $U_f^TU_f$ by polarization,
so its distance from identity is bounded by the sum of the three absolute
length errors. For adjacent faces use the same unit material edge $e$
and its positive perpendicular. The first column $U_fe$ agrees, and
the second differs from $n_f\times U_fe$ by at most a constant times
the local length errors, by the Gram estimate and orientation. Thus
the sum of squared gradient jumps is $\le CH_Q$. Apply (3), then fit
one face by polar decomposition, completing the frame by its normal.

Let $J_Q$ be the derivative of $X_Q$ at $p$, and $J$ its restriction
to displacements zero on the perimeter, with $d$ free scalar coordinates.
For such displacements $v$,
$$
 \max_f |D_fv|\le C\sqrt{\log(2m)}\,|Jv|,\qquad
 c m^{-4} I\le J^TJ\le C I. \tag{5}
$$
Indeed the gradient jump estimate just proved, applied to $p+tv$ and
divided by $t^2$ in the limit, controls the oscillation by (3).
The mean gradient is zero by the boundary values. For the lower spectral
bound use the grid Dirichlet Poincare inequality
$\sum |v_i|^2\le Cm^2\sum_f|D_fv|^2$ (telescope each row), and
$\sum_f|D_fv|^2\le Cm^2\sum_{f\sim g}|D_fv-D_gv|^2$ by the same grid
comparison and the first nonzero cosine eigenvalue. The upper bound
follows by bounded local coefficients and overlap.

For any displacement $v$, not necessarily zero on the perimeter, with
$a=\max |D_fv|$ small, smoothness on a fixed neighborhood of the
reference triangles gives
$$
 |X_Q(p+v)-J_Qv|\le Cm a^2. \tag{6}
$$
This follows by Taylor expansion per residual, since each depends on
at most two gradients. The same estimates hold after proper rotation.

## 2. Comparing partition functions

For each block take any orthogonal projection $P_Q$ of rank at most
three on the normal-jump coordinates, extended by zero on stretches.
Let $Y$ list all cross-interface normal jumps, and set
$$
 W=|Y|^2+\sum_Q |P_QX_Q|^2,\qquad
 G_Q=(2\pi/\beta)^{d/2}\det(J^TJ)^{-1/2}.
$$
We prove, uniformly in these deterministic choices,
$$
 \log\langle e^{\beta W/4}\rangle\le C L^2\log^2\beta/m. \tag{7}
$$
Set $T=Dm^2\log\beta/\beta$ for a sufficiently large fixed $D$, and
$\epsilon=m^{-1}\log^2\beta$. Constants below may depend on $D$.
In particular $m\log(2m)\sqrt T=O(\epsilon)$.

**Upper integral.** Fix the skeleton. On $H_Q\le T$ choose a rotation
using only the boundary: orthonormalize the two deformed unit edge
directions at the lower left corner in the same way as the reference
directions, and complete by the cross product. By (4) this differs
from the fitting rotation by $O(\sqrt{H_Q\log(2m)})$ because the angle
is bounded away from degeneracy. If this frame is undefined the good
set is empty. Undo this rotation and a translation in the block.
This is a unit-Jacobian change of interior variables at fixed boundary.
The projection is conjugated by the corresponding target rotation.
By (4),(6) the linearization error is at most $C\epsilon|X_Q|$.
Consequently with $M=I-P_Q/2$ in the rotated coordinates,
$$
 H_Q-|P_QX_Q|^2/4
 \ge (1-C\epsilon)|M^{1/2}J_Qv|^2/2.
$$
Integrating the right-hand Gaussian over unrestricted interiors gives
at most $G_Q\exp(Cd\epsilon+C)$: boundary data give an affine shift
whose minimum cost is nonnegative, and the relative matrix
$(J^TJ)^{-1/2}J^TMJ(J^TJ)^{-1/2}$ has eigenvalues in $[1/2,1]$
with at most three different from one.

On $H_Q>T$ the tilted block energy is at least $H_Q/2$.
Extract $e^{-\beta T/4}$ and integrate $e^{-\beta H_Q/4}$ using
only horizontal edges from each interior row to its left boundary
anchor. The increments have unit Jacobian and each integral is
bounded by a constant for $\beta\ge1$. This costs at most
$e^{Cd-\beta T/4}\le G_Q$ for large enough $D$, by (5) and $d=O(m^2)$.
The remaining skeleton stretching integrates at cost $\exp(CL^2/m)$
using a spanning tree rooted at the pin, since the skeleton is connected
and has $O(L^2/m)$ vertices. Remaining cross bending is nonnegative.
Thus the tilted integral is bounded by $\prod G_Q$ times
$\exp(CL^2\epsilon)$.

**Lower integral.** Put each unpinned skeleton vertex within
$\beta^{-2}$ of its reference position. First consider the comparison
configuration with skeleton exactly at reference and interior
displacements $v_Q$ restricted by $|Jv_Q|^2\le T$.
By (5),(6), each internal energy is at most
$(1+C\epsilon)|Jv_Q|^2/2$. Every omitted cross jump has squared norm
bounded by a constant times the sum of squared displacements of the
two opposite vertices: the shared edge is fixed and all triangles
remain uniformly nondegenerate. Thus we may add to each block precision
a positive diagonal matrix $B_Q$ of norm $O(1)$ and rank $O(m)$ on
the first interior layer. Allowing the stated skeleton perturbations
changes each affected residual by $O(\beta^{-2})$ by local smoothness.
Using $(a+b)^2\le(1+\epsilon)a^2+(1+1/\epsilon)b^2$ gives
$$
 H\le \tfrac12\sum_Q v_Q^T[(1+C\epsilon)J^TJ+B_Q]v_Q
       + C L^2\beta^{-4}/\epsilon
$$
after enlarging the diagonal penalty. Under the Gaussian with this
precision times $\beta$, the expected $|Jv_Q|^2$ is at most $d/\beta$,
so each restriction retains at least half its integral. By (5) the
determinant penalty relative to $G_Q$ costs at most
$\exp(Cd\epsilon+Cm\log(2m))$ per block, since the relative added
matrix has rank $O(m)$ and norm $O(m^4)$. The skeleton volume costs
$\exp(CL^2\log\beta/m)$ in the denominator. This proves
$Z\ge e^{-CL^2\epsilon}\prod G_Q$, hence (7).

## 3. Testing one pair per large rectangle

Take disjoint groups of whole blocks forming rectangles of scale $s$.
In each select any two faces. By (3) their scalar difference is a
linear functional on the range of the face gradient with norm at most
$C\sqrt{\log(2s)}$. Extend by zero on the orthogonal complement to
obtain edge coefficients with this Euclidean norm. Apply the same
coefficients to each of the three components of the normals. Within
each block project onto the three component copies of the restricted
coefficient vector (zero if unused). Cross jumps are already in $Y$.
Cauchy-Schwarz in each rectangle and disjointness then give
$$
 \sum_{\rm rectangles}|n_\alpha-n_\gamma|^2\le C\log(2s) W.
$$
By Jensen and (7) the expectation is at most
$CL^2\epsilon\log(2s)/\beta$. The single whole rectangle proves (2).
For smaller patches the stated bound follows from Bai's Theorem 3(b).

## 4. Size

Let $s_0=\lfloor a\beta^{7/12}/\log^{3/2}\beta\rfloor$ for a small
fixed $a>0$. For $L\ge m$ partition each axis first into lengths in
$[s,2s]$ with $s=\min(L,s_0)$, then subdivide each into lengths in
$[m,2m]$. Averaging the preceding estimate over independent uniform
face pairs in the large rectangles $U$ yields
$$
 \sum_U \langle 1-|\bar n_U|^2\rangle
 \le CL^2\epsilon\log(2s)/\beta ,
$$
where $\bar n_U$ is the face mean. Divided by the number of rectangles
this is $O(a^2)$ for large $\beta$. Also the expected sum of all squared
length errors is $O(L^2/\beta)$ by Bai's Theorem 3(a).
Thus for any sufficiently small fixed $\eta>0$, choosing $a$ sufficiently
small, in expectation at least half the rectangles satisfy both
$1-|\bar n_U|^2\le\eta$ and sum of squared length errors $\le\eta s^2$
inside $U$ (interface edges count at most twice).

Here is the deterministic size estimate on such a rectangle. Put
$b=\bar n_U/|\bar n_U|$. The sum over its faces of $1-b\cdot n_f$
is $O(\eta s^2)$. All but $O(\eta s^2)$ faces have all lengths
within $1/10$ of one, so their areas are bounded above and below by
positive constants. The exceptional faces have total area $O(\eta s^2)$
by the squared-length bound and the triangle area inequality.
Take a nonnegative face weight $\phi\le1$ equal to one in the middle
third, zero at boundary faces, varying by $O(1/s)$ across neighbors
(a piecewise linear cutoff of cell coordinates suffices). It follows
that $\sum_f\phi_f b\cdot A_f\ge cs^2$ for oriented area vectors $A_f$,
for small enough $\eta$. For any center $z$ write
$2A_f=\sum_{ij\in\partial f}(r_i-z)\times(r_j-z)$ with oriented edges.
Interior edges cancel up to weight differences, and each cross product
can use $r_j-r_i$ as second factor. Cauchy-Schwarz gives
$$
 cs^2\le (C/s)\left(\sum_{i\in U}|r_i-z|^2\right)^{1/2}
                   \left(\sum_{ij\in U}|r_i-r_j|^2\right)^{1/2}
 \le C\left(\sum_{i\in U}|r_i-z|^2\right)^{1/2}.
$$
Use the global center of mass and sum the squared bounds, with vertex
multiplicity at most four. Taking expectations gives
$\langle R_G^2\rangle\ge cs^2$. For $L<m$ use Bai's Theorem 3(d).
This establishes (1).
