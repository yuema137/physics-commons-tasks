# Vanishing cross fields and subcritical contacts in minimizing flux trees

This is partial progress on [PC-90371](https://github.com/OpenRSI-Foundation/physics-commons/issues/3329). We work with every global minimizer of the stated half-space problem. Write $D=8/5$, $R=t^{5/7}$ for the length scale of a small positive depth $t$, and $\nu_i$ for the surface measures of paths arriving at the different atoms at that depth. The [accepted result 3575, Theorem A](https://github.com/hmyuuu/OP/blob/ee037cb2cc53637304b4fd492034ef12219ae5bb/problems/PC-090371-type1-branching-stray-field/proof.md) gives finite unscaled cross-field limits $c_{ij}$, with a planar tangent $c_{ij}\mathcal L^2$ and contact dimension at most $6/5$. We show **all those constants are zero**, and the contact dimension is strictly below one.

Specifically there are $0<\epsilon<1/2$ and $C<\infty$, allowed to depend on the minimizer but not the small cut, such that, for $0<r\le R$,
\[
 F_\times(r):=\sum_{i\ne j}(\nu_i\otimes\nu_j)\{|x-y|\le r\}
 \le C r^D (r/R)^{D-1+\epsilon}.                              \tag{1}
\]
Each branch support intersects the union of the other supports in a set of upper box dimension at most $1-\epsilon$. With $P_a$ the problem's Poisson kernel, for $0<a\le R$,
\[
 J_\times(a):=\sum_{i\ne j}\iint P_a(x-y)\,d\nu_i(x)d\nu_j(y)
 \le C R^{-2/5}(a/R)^{1/5+\epsilon}.                         \tag{2}
\]
In particular the Coulomb forces between different branches are absolutely integrable, a conclusion not available from a quadratic disk bound. The argument uses simultaneous mass transfers across the interface at many scales, not translations of the branches.

## Inputs and a mass-transfer inequality

Use the path representation, separation and estimates (5)–(6) of [3575, Section 2](https://github.com/hmyuuu/OP/blob/ee037cb2cc53637304b4fd492034ef12219ae5bb/problems/PC-090371-type1-branching-stray-field/proof.md). Specifically, a path through an atom has a unique subsequent tail almost surely; at any small length $u$ the groups at depth $u^{7/5}$ have masses comparable to $u^D$, trace diameters at most $Cu$, and each trace has lower ball mass $c r^D$ on its support for $r\le u$. The full trace has upper mass $Cr^D$. Groups at finer cuts refine those at coarser cuts. We use labels on paths, not a presupposed measurable partition of the surface.

Write $\Pi$ for the minimizing probability on paths and $B(\lambda,\mu)=\iint |x-y|^{-1}\,d\lambda(x)d\mu(y)$, $B(\lambda)=B(\lambda,\lambda)$. Let $f$ be any bounded real path function of zero mean, $\lambda=X(0)_\#(f\Pi)$ the signed trace. Denote by $d_A$ the integral of $f$ over the paths of a group $A$ at scale $u$. Then
\[
                    \sum_A d_A^2\le C u B(\lambda).             \tag{3}
\]
Indeed compare the two laws $(1\pm s f)\Pi$ for sufficiently small $s>0$, translating each entire competitor to restore centering. Expected path actions average to the old one, and induced velocity action costs no more. The mean boundary cost rises by $s^2B(\lambda)$. At an atom of mass $m$ with signed increment $d$, concavity saves at least $s^2d^2/(8m^{3/2})$ by the symmetric square-root inequality. Outside the depth interval $[u^{7/5}/2,u^{7/5}]$ simply keep nonnegativity of the saving. This comparison on the infinite interval is valid since the two excess perimeters are nonnegative and their average is bounded by the original integrable one. For each slice of the indicated interval the predecessors of $A$ have masses $m_l$ summing to $m_A$ and increments $d_l$ summing to $d_A$. Cauchy-Schwarz gives
\[
 \sum_l d_l^2/m_l^{3/2}\ge d_A^2/\sum_l m_l^{3/2}\ge d_A^2/m_A^{3/2}.
\]
Integrating and using $u^{7/5-3D/2}=u^{-1}$ proves (3). In particular the constant does not depend on the size of $\|f\|_\infty$; the admissible step $s$ need not be uniform.

## Critical packing across scales

Fix a branch and write $K$ for its trace support and $K'$ for the union of all other trace supports at scale $R$. Skip empty complements. Write
\[
             E_r=\{x\in K:\operatorname{dist}(x,K')\le r\}.
\]
For any $u\le R$, any disk of radius $u$, and any finite collection of dyadic levels $r=2^{-j}u$, $j\ge0$, choose at each level an arbitrary $r$-separated finite set $A_r$ in that disk intersected with $E_r$. We claim
\[
                         \sum_r r\,\# A_r\le C u.               \tag{4}
\]

For $x\in A_r$ choose $x'\in K'$ within $r$. Take the conditional path probability in the chosen branch with surface point in the closed disk of radius $r$ about $x$, and subtract the conditional probability in the complementary groups within radius $r$ of $x'$. Both normalizing masses are at least $cr^D$. Multiply the difference by $r$ and call its trace $\lambda_{r,x}$. It has zero mass, total variation at most $2r$, support in $B(x,2r)$ (using closed balls), and
\[
            |\lambda_{r,x}|(B(y,v))\le C r^{1-D}v^D .
\]
Sum these path perturbations over all chosen points and scales. This is $f\Pi$ with bounded $f$ for every finite choice. Its positive transfers are all in the chosen branch, its negative transfers outside. At the cut of length $u$, only boundedly many groups participate: they meet the disk enlarged to radius $3u$, hence their whole traces lie in a concentric disk of radius $Cu$, and each has mass at least $cu^D$. By refinement no group carries both signs. Thus, writing $M=\sum_r r\,\# A_r$ and $\lambda=\sum_{r,x}\lambda_{r,x}$, (3) implies
\[
                             M^2\le C u B(\lambda).             \tag{5}
\]

We show $B(\lambda)\le CM$. For a single dipole of scale $s$, its potential has sup norm bounded by $C$ and modulus of continuity $C(v/s)^{D-1}$ for displacement $v\le s$. Indeed integrate the growth bound in dyadic shells up to $O(v)$ about both poles, and use $Cv/d^2$ on shells of distance $d\gtrsim v$ up to $O(s)$, then the total variation bound farther out. These sums use $1<D<2$.

Fix a dipole at $(r,x)$ and sum absolute interactions with those at scale $s\ge r$. Within distance $8s$ of $x$ there are boundedly many centers by separation. Subtract the larger potential's value at $x$ using zero mass of the smaller dipole. This costs at most $C r(r/s)^{D-1}$ per pair (use the sup bound if $2r>s$), including the diagonal. At distances $d>8s$ subtract constants in **both** variables. The Hessian bound $C/d^3$ gives $Cr^2s^2/d^3$ per pair. There are at most $C(d/s)^2$ centers in a dyadic annulus, giving total far cost $Cr^2/s$ after summation. Thus all levels $s\ge r$ together cost at most $Cr$ for this fixed smaller dipole, by geometric summation. Counting both orders gives the claimed energy bound. Combining with (5) proves (4).

## Self-improvement and the observable

For the fixed branch take nested half-open dyadic squares with initial side $R$, and call a square of side $r$ active if it meets $E_r$. Ancestors of active squares are active. For every square $Q$ of side $u\le R$,
\[
 T(Q):=\sum_{\substack{Q'\subseteq Q\\Q'\ {\rm active}}}
                    \operatorname{side}(Q')\le C_0 u,           \tag{6}
\]
including $Q$ itself when active. In fact at each descendant level pick one witness per active square, and split by the two grid indices modulo three. Within each color the points are separated by at least the side length. The parent fits in a disk of radius $u$, so (4) applies to each color over arbitrary finite truncations. Pass to the limit and increase $C_0$ to at least two.

For active $Q$, the sum of $T$ over its children is $T(Q)-u\le(1-1/C_0)T(Q)$; for inactive $Q$ both sides vanish. Iterating and using that $K$ meets boundedly many initial squares gives at most $C(R/r)^{1-\epsilon}$ active squares at side $r$, for any sufficiently small fixed $\epsilon>0$ with $2^{-\epsilon}\ge1-1/C_0$. This covers $K\cap K'$ at every level and proves the box dimension claim. It even covers $E_r$, using the next larger dyadic side for intermediate radii.

For the chosen branch, the first endpoint of every pair counted against its complement lies in $E_r$. Each covering square carries at most $Cr^D$ and the second endpoint contributes at most $Cr^D$ for each first endpoint. Sum over $O(R^{-D})$ branches. This gives
$C R^{-D}(R/r)^{1-\epsilon}r^{2D}$, exactly (1). Since $2D-1+\epsilon=11/5+\epsilon>2$, dyadic summation also gives
\[
 \sum_{i\ne j}\iint |x-y|^{-2}\,d\nu_i(x)d\nu_j(y)\le C R^{D-2},
\]
using the full trace bound $Cr^D$ above $R$. For (2), sum $P_a\le Ca/(a+|x-y|)^3$ using (1) through $R$ and the full trace bound beyond. The exponent $11/5+\epsilon<3$ makes the first part dominated by distances of order $a$; the tail $CaR^{D-3}$ is smaller. This proves (2).

Consequently, for $2h\le R$, the error in replacing the normalized field integral by the sum of its within-branch terms is at most $C(h/R)^{3/5+\epsilon}$, by the Poisson semigroup. In particular no nonzero planar contact density survives at a fixed cut, and the unscaled cross contribution vanishes even along moving cuts with $h^{1/5+\epsilon}=o(R^{3/5+\epsilon})$. Nothing here forces the within-branch coefficients at successive scales to agree; the full limit remains open.
