# A nonnegative Lennard-Jones bond needs repulsive backing on both sides

Partial result for [PC-90225](https://github.com/OpenRSI-Foundation/physics-commons/issues/2349), with $V(r)=r^{-12}-r^{-6}$ and $m=2^{1/6}$. Call a pair repulsive if its length is strictly below $m$; this is a force sign, not the sign of $V$.

**Theorem.** In a finite free three-dimensional ground state, every bond $AB$ of length $l\le1$ must be the middle edge of a path $C,A,B,D$ of four distinct particles with
$$
 |AC|,|BD|<m,\qquad (C-A)\cdot(B-A)<0,\qquad (D-B)\cdot(A-B)<0.
$$
Thus neither end can be terminal in the repulsive graph, and even additional repulsive neighbors all in the inward closed half-space at one end are insufficient. In particular strict separation holds if every repulsive component has diameter at most $\sqrt{2}\,(22/25)$: the obtuse angle at $A$ alone would give $|BC|^2>|AB|^2+|AC|^2$. It also holds if the repulsive graph has no simple three-edge path.

The underlying assertion only requires force balance at the two endpoints and minimum separation at least $(22/25)l$. Hence for a **shortest** bond it applies to any stationary configuration, without a prior distance bound. For arbitrary nonnegative-energy bonds in ground states I use the [three-contact result, theorem in §1](https://github.com/DelicateNorman/pc-90225-contact/blob/092b156f2ac7e49d48ef57785c4a7576e072077b/submission/proof.md), $d>22/25$, as an input, including for the diameter corollary. That [submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/2886) combines two endpoint forces with reinsertion to bound the minimum distance. Here the issue is different: can the attractive part **alone** balance one end at the sign threshold, even with unrestricted particle count? We show it cannot. This does not improve the unconditional distance constant or rule out two-sided compressive chains.

## Force reduction

Use units of $l$, taking $A=0,B=e_3$, and write $q=l^6\le1$, $\delta=22/25$. In these coordinates all particles are $\delta$-separated. Multiply the force on $A$ by $l^{13}/6$. Its axial component from $B$ is $q-2\le-1$, and from an external particle at cylindrical coordinates $(\rho,z)$ it is
$$
 z(q s^{-4}-2s^{-7}),\qquad s=\rho^2+z^2.
$$
The total positive contribution from $z\ge0$ is at most the sum of
$$
 W(\rho,z)=z(s^{-4}-2s^{-7})_+
$$
over that half-space. We prove this sum is **less than $0.999$**. The remaining positive force, greater than $2-q-0.999$, must come from $z<0$ with $q s^3<2$, exactly the required backing. Applying this at both ends gives distinct particles since the two exterior half-spaces are disjoint.

## Packing and tail

Use the quadratic Blichfeldt weight $K(y)=(1-2|y|^2/\delta^2)_+$. At every test center $u$,
$$
 \sum_i K(x_i-u)\le1 .
$$
Indeed for $n>0$ contributing points, $n\sum |x_i-u|^2\ge\sum_{i<j}|x_i-x_j|^2\ge n(n-1)\delta^2/2$. Unlike disjoint half-radius balls, these weights can overlap.

Put $R=\delta/\sqrt2$, so $\int K=8\pi R^3/15$. For $|x|>4$ use $F(x)=(x_3)_+|x|^{-8}$. On the ball of radius $R$ about $x$, this is subharmonic: on the positive side the Laplacian is $40x_3|x|^{-10}$, on the negative side zero, and the normal derivative jump across the plane is positive. Hence the $K$-weighted mean dominates $F(x)$ by spherical means. Summing and using the packing inequality gives
$$
 \sum_{|x_i|>4,\ z_i\ge0} W_i
 \le\frac{\int_{|y|>4-R}F(y)\,dy}{8\pi R^3/15}
 =\frac{15}{32R^3(4-R)^4}<0.015,
$$
using $0.622<R<0.623$.

## Interior certificate

Run `python3 lj-check.py` with assertions enabled and `lj-rings.txt` alongside it (standard library only). Each row gives a test circle radius $a$ and height $b$ in hundredths and a positive weight $w$ in millionths. Let $K_{a,b}$ be the uniform circular average of $K(x-u)$ with $u=(a\cos\theta,a\sin\theta,b)$. The two fixed particles already consume part of each circle's capacity. The checker establishes
$$
 \sum w[1-K_{a,b}(0)-K_{a,b}(e_3)]<0.984,\qquad
 \sum wK_{a,b}(\rho,z)\ge W(\rho,z)
$$
for $0\le\rho,z\le4,\ s\le16,\ s^3>2,\ \rho^2+(z-1)^2\ge\delta^2$. Summing over the external particles and integrating the packing inequality along each test circle proves the interior bound. The cost in millionths is about $980001.28$. The weights were found by sampled linear programming and augmented at the axis; no solver output other than these integers is trusted.

Here are details of the continuum check. For **any** $j=0,\ldots,256$ set $t=j/256$. Integrate the untruncated quadratic only on $[-\pi t,\pi t]$ and zero elsewhere to obtain
$$
 \delta^2 K_{a,b}\ge
 t[\delta^2-2(a^2+b^2)-2s+4bz]+4a\rho\,\sin(\pi t)/\pi .
$$
The floating angle computation only selects a checked integer. For $v=\min(t,1-t)$ the sine quotient is bounded below by the alternating polynomial through degree 15 in $v$ with terms $(-1)^i(\pi^2)^iv^{2i+1}/(2i+1)!$, using $9.869604<\pi^2<9.869605$ with the adverse endpoint in each term, then rounding down at scale $10^{10}$. The polynomial bound is nonnegative (already the linear and cubic terms dominate, and later paired terms are positive). Thus integer truncation is downward. The sum of the minorants is a separable concave quadratic in $\rho,z$; its minimum on a rectangle is at a corner. Circles too far to contribute are dropped with lower bound zero.

On the right use the upper height times the maximum of $(s^3-2)/s^7$ on the squared-radius interval. This function peaks at $s^3=7/2$, with value below $81/1000$; otherwise the appropriate endpoint suffices. The recursion discards only boxes wholly outside the required domain, accepts by the displayed comparison, or partitions into four equal closed boxes. Coordinates are integers at scale $H=100\cdot2^{16}$, $D=H^2\delta^2$, and the minorant denominator is $10^6 D\cdot10^{10}$. The run accepts 141119 comparison boxes with no unresolved box.
