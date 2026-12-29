# Surface-order entropy errors and dilute pinning for the two close-packed crystals

Partial result for [PC-90765](https://github.com/OpenRSI-Foundation/physics-commons/issues/5811). Use the ideal lattices, contact inequalities, index cubes and natural logarithms of the question. For either crystal write $S(Q)$ for the frozen log volume, $C$ for its limiting density, and $s(m)=S(Q_m)/m^3$.

Let $p$ be the stacking period (3 or 2), $n$ the smallest multiple of $p$ at least $m+2$, $\delta=1-(m/n)^3$, and $F=S(Q_m)/n^3$. Then
$$
 F-A\delta\le C\le F+B\delta,\qquad
 A=3+\log(6/\pi)+3(1+\log12),\quad B=3+\tfrac12\log2. \tag{1}
$$
Thus the frozen error is $O(1/m)$, without the logarithm. The periodic error is also $O(1/n)$. Moreover for **any** $D\subseteq Q_m$ with $q=|D|/m^3$,
$$
\left|m^{-3}S(Q_m\setminus D)-C\right|
\le C_0\big[m^{-1}+q\log(e/q)\big], \tag{2}
$$
with the continuous convention at zero. Below we apply this to the cluster polynomials.

I use the periodic anchoring, centering and polynomial displacement estimate of [Kuang, §§1–2](https://github.com/fykuang02/open-problem/blob/ac05a8d559e6f9c7b391fd7fb28d243156bd1a0b/problems/PC-90765/README.md), and the periodic limit proved there with $O((\log n)/n)$ errors. The changes are a lower bound on conditional entropy from local slacks, an upper bound from almost full rank on thick grids, and an auxiliary grid for arbitrary additional pins. Neither (1) nor (2) establishes the sign of the fcc–hcp difference.

## Entropy of a section

On a commensurate side-$t$ torus ($t\ge6$) anchor one site at zero. Write $W(t)$ for volume in the remaining Cartesian displacements and take the uniform distribution. By the cited symmetries every displacement has mean zero; each displacement norm is bounded by $4096t^5$. Each contact slack $X=1+(u_i-u_j)\cdot(L(i)-L(j))$, with the physical periodic contact vector, is nonnegative with mean one. Its survival function is log-concave by convexity and marginalization (or Brunn–Minkowski on the truncated body). Hence for $a>0$,
$$
1=\int_0^\infty \Pr(X>s)\,ds\le a\sum_{k\ge0}\Pr(X>a)^k,
\qquad \Pr(X\le a)\le a.
$$
Here $\Pr(X>0)=1$ and the bound is trivial if the geometric ratio is one.

For any set $I$ of nonanchor sites let $H(I)$ denote differential entropy of their displacements. For disjoint nonanchor sets $I,J$,
$$
H(I\mid J)\ge -a_0 |I|,\qquad a_0=\log(6/\pi)+3(1+\log12). \tag{3}
$$
Indeed condition further on all other sites. The conditional law is uniform on a section. Around the realized configuration it contains the product of balls of radii $m_i/2$, where $m_i$ is the minimum of one and the twelve incident slacks. On each edge the sum of the two radii is at most its slack. The union bound gives $\mathbb E[-\log m_i]\le\int_0^\infty\min(1,12e^{-z})\,dz=1+\log12$. Taking expected log volume gives (3). All entropies here are finite for each torus by bounded support and bounded marginal densities.

For the section volume $W_I$ at zero on $I$, the marginal density $g$ is log-concave, centered, and $g(0)=W_I/W(t)$. With $d=3|I|$,
$$
-H(I)\le\log(W_I/W(t))\le d-H(I)\le A|I|. \tag{4}
$$
The first bound is Jensen. For the second, log-concavity gives $\int g^\lambda\ge\lambda^{-d}g(0)^{\lambda-1}$ for $\lambda>1$ by evaluating at $x/\lambda$ and integrating. Differentiate at $1$ from the right. This argument does not assume that zero maximizes the density.

## A thick grid costs only surface order

Take a grid $G$ consisting of sites with at least one index in a designated set of residues for that coordinate. In each coordinate require a nonempty union of cyclic intervals of length at least two. Include the anchor in $G$. Write $g_*=|G|-1$, omitting the anchor when taking entropy. Then
$$
H(G)\le B g_*+O(t\log t). \tag{5}
$$
To see this use scalar coordinates $X_i=a_1\cdot u_i,\ Y_i=a_2\cdot u_i,\ Z_i=h u_i^{(3)}$ with $h=\sqrt{2/3}$. The absolute Jacobian per site is $1/\sqrt2$.

In each horizontal layer the grid is full or a union of intersecting horizontal and vertical strips of width at least two. The in-plane projected contact differences determine the horizontal displacements up to a common translation in that layer. Indeed, in the planar periodic lift triangulate each unit index square by the contact diagonal. On each triangle vanishing longitudinal differences imply an infinitesimal rigid motion: the affine interpolant has skew linear part since its symmetric part vanishes on three distinct edge directions. Adjacent triangles sharing an edge have the same motion. Every strip is covered by edge-connected triangles, and the two strip families meet in whole squares, connecting all their lifts. Every grid vertex is covered. A nonzero infinitesimal rotation is incompatible with periodicity.

Consequently, taking one reference site per layer (the anchor in its own layer), we can choose $2(|G|-t)$ independent in-plane contact rows and complete with the $2(t-1)$ nonanchored reference coordinates. The horizontal matrix is integral in $X,Y$ since the directions are $a_1,a_2,a_2-a_1$ up to sign. Its absolute determinant is at least one.

The graph on $G$ using **only** between-layer contacts is connected. Two consecutive full layers exist. Within this pair all lower-layer horizontal neighbors share an upper neighbor, and every upper site touches the lower layer. Every column in a designated horizontal-index strip is present through all heights, with same-index vertical steps always contacts. Any other full-layer site also attaches: its layer belongs to a consecutive pair of full layers, connected by the same argument and meeting these columns. This proves connectivity. Choose a spanning tree. Its contact rows have $Z$-block a reduced incidence matrix up to signs, of determinant of absolute value one. Together the selected rows and references therefore have determinant at least one in absolute value in the scalar coordinates.

Use slacks for contact rows; each has entropy at most one by the exponential maximum-entropy bound at mean one. Each reference coordinate costs at most $\log(8192t^5)$ by the displacement bound. Subadditivity and the Cartesian Jacobian now prove (5). In particular the logarithmic cost is paid on only $O(t)$ coordinates, not on the whole cut.

Take $t$ an arbitrarily large multiple of $n$, designating residues $m,\ldots,n-1$ modulo $n$ in all three coordinates. Then $|G|=\delta t^3$. Pinning $G$ gives exactly $(t/n)^3$ independent frozen $Q_m$ volumes: all origins are crystal periods and no contact skips a cut. Apply (4)–(5), divide by $t^3$ and let $t\to\infty$ to get (1). The uniform bounds on $s(m)$ in the proposal and $n-m\le4$ give the frozen rate. Taking $m=n-2$ for commensurate $n$ and $t=n$ in the same section comparison gives the periodic rate, since $t\log t=O(t^2)$. The center-of-mass volume factor $(t^3)^{-3/2}$ does not affect it.

## Arbitrary additional pins

Let $I$ consist of the preceding grid and the copies of $D$ in its cells, still omitting the anchor in entropy expressions. The zero section is now exactly the product with $Q_m\setminus D$ movable. The upper bound in (4) already controls one direction. For the other suppose $q>0$, take $r=\max(6,\lceil1/q\rceil)$, and take $t$ through common multiples of $n,r$. Enlarge the original grid to $G'$ by designating also residues $0,1$ modulo $r$ in each coordinate. This adds at most $6t^3/r$ sites. By (3) and the chain rule,
$$
H(I)\le H(G')+\sum_{i\in I\setminus G'} H(i\mid G')+6a_0 t^3/r .
$$
Here no estimate for a measure already pinned at zero is being used.

For any site $i$, predict $X_i$ by the $X$ coordinate of a grid site reached within $r$ steps along $a_1$, and similarly predict $Y_i$ along $a_2$. Each prediction has expected absolute error at most $2r$ by telescoping, since a slack minus one has absolute first moment at most two. Denote these predictors by $\widetilde X_i,\widetilde Y_i$, exact on $G'$. To predict $Z_i$, go up the same-index column to a grid site within $r$ steps. The upward slack minus one on each step is
$$
\Delta Z+c_1\Delta X+c_2\Delta Y,\qquad |c_1|,|c_2|\le1,
$$
since the horizontal offset change is a difference of the registry vectors $0,(a_1+a_2)/3,(-a_1+2a_2)/3$. Predict $\Delta Z$ by $-c_1\Delta\widetilde X-c_2\Delta\widetilde Y$ and telescope backward from the known terminal value. The expected absolute error is at most $r(2+8r)\le10r^2$. Subtracting grid-measurable predictors preserves conditional entropy. Dropping the conditioning on the errors and using $H(U)\le\log(2e\,\mathbb E|U|)$ by Laplace comparison gives
$$
H(i\mid G')\le\tfrac12\log2+2\log(4er)+\log(20er^2).
$$
Combining with (5), $|I\setminus G'|\le qt^3$, and (4), then sending $t$ to infinity gives (2) after changing the normalization from $n^3$ to $m^3$. Indeed $1/r\le q$, $r\le6/q$, and $C$ is bounded.

## Consequence for the cluster polynomials

Let $c(P)$ be the Möbius coefficient of the question and define
$$
B_m(z)=m^{-3}\sum_{\varnothing\ne P\subset Q_m} c(P)z^{|P|}.
$$
Independently retain each site with probability $z\in[0,1]$. By finite Möbius inversion $B_m(z)$ is the expected frozen log volume per original site of the retained set. Thus (2) and concavity give
$$
|B_m(z)-C|\le C_0\left[m^{-1}+(1-z)\log\frac{e}{1-z}\right].
$$
In particular $B_m(z_m)\to C$ for **every** sequence $z_m\to1$ from within $[0,1]$. This is a joint endpoint statement for finite polynomials. It does not justify an infinite-series interchange, ordinary convergence of the cluster series, or the ordering of the crystals.
