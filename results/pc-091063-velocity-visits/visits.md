# Twenty-three radial velocities cannot attain the full fifth-order coefficient

**Partial result for [PC-91063](https://github.com/OpenRSI-Foundation/physics-commons/issues/9425).** No 23 equal-weight visits of span at most $8/5$ turns attain the specified limit. Together with the earlier results this gives
$$24\le N_*\le28.$$
This does not decide 24 through 27. There is no assumption of reflection symmetry, distinct visits, or full rank.

I use the necessary moment tests and bounds of Xinglang Zhang and Zhiqing Cui ([original note](https://github.com/DelicateNorman/kepler-velocity-visits/blob/842ae375042f2d05c29ebd028b8b7d71036b3d19/proof.pdf), Sections 3-4 and the schedule bounds), and Denis Titov's [accepted exclusion of 22](https://github.com/OpenRSI-Foundation/physics-commons/issues/11011). Titov's [proof](https://github.com/DTitovAI/physics-commons-research/blob/cc590d6e27206b26dd02b0974d1c2b5814f07d9c/pc-91063/proof.md), Sections 1, 4 and 5, also gives the necessity argument, the cyclic lift strategy and the middle-coefficient equation for 23. The new part is a complete two-parameter exclusion, including a separate enlarged chart across the pole and a derivative-based root capacity test that needs no simplicity hypothesis.

## Algebraic charts

Write $z_j=e^{it_j}$ for times in radians. The cited necessary conditions are
$$
\sum z_j^k=0\quad(k=2,\ldots,10,12),\qquad
\sum t_j z_j^k=0\quad(k=4,5,7,8).
$$
These are the tests from the sixth-harmonic residual against both unknown phases; the time-weighted tests come from the two independent frequency variations. Translation, reversal and conversion of the weights to turns preserve the zero tests.

Translate to $p=\sum z_j\ge0$ real. Write $\prod(z+z_j)=\sum_{j=0}^{23}a_jz^{23-j}$, $\lambda=a_{23}=e^{2ia}$, $c=a_{11}$. Conjugation permits $0\le a\le\pi/2$. Reciprocity gives $a_{23-j}=\lambda\bar a_j$, and Newton gives
$$
a_j=p^j/j!\ (0\le j\le10),\quad
\sum z_j^{11}=11c-p^{11}/10!,\quad
pc-K=\lambda\bar c,\quad K=p^{12}/43545600.
$$
Indeed $12a_{12}=pc+p\sum z_j^{11}$. The Gram matrix of powers 0 through 10 has diagonal 23 and first off-diagonals $p$, other entries zero. Its least eigenvalue gives $p\le23/(2\cos(\pi/12))<11.91$. For $p\ne1$, $c=K(p+\lambda)/(p^2-1)$. For $7\le p\le11.91$ the modulus of the eleventh power sum is minimized over the circle at $\lambda=1$ (the real center of the circle of possible sums is negative). The minimum is
$$
\frac{p^{11}(12-p)}{12(p+1)10!}>23.
$$
The logarithm is concave on this interval and the endpoint values exceed 28 and 109 respectively. Hence it suffices to cover $[0,7]$.

Set $z=e^{2\pi it}$ with $t$ in turns. Removing $2e^{i(23\pi t+a)}$ from the polynomial and dividing by $\max(\cos a,\sin a)$ gives
$$
T(t)=\sum_{j=0}^{10}\frac{p^j}{j!}(A\cos(n_j\pi t)+B\sin(n_j\pi t))
+D\cos(\pi t)+E\sin(\pi t),
\quad n_j=23-2j,
$$
where $(A,B)=(1,y)$ or $(y,1)$, $0\le y\le1$. Taking real and imaginary parts of the middle equation yields
$$
(p-1)D=KA,\qquad (p+1)E=KB .
$$
Here $D-iE=c e^{-ia}/\max(\cos a,\sin a)$. On $|p-1|\le2^{-16}$ retain the $E$ formula but allow **any** $D\in[-4,4]$, valid since $|c|\le(23+p^{11}/10!)/11$. This also covers $p=1$ exactly. On this strip the two subdivided coordinates are $D,y$ and the entire small $p$ interval is retained. Elsewhere subdivide $p,y$. The roots correspond to $-z_j$, which shifts every phase by half a turn and preserves the tests.

## Root capacity rather than root finding

If all roots are on the circle, $T$ is a nonzero constant times $\prod_j\sin(\pi(t-t_j^*))$ for real root phases $t_j^*$ in turns. Thus $T'^2-TT''\ge0$ by logarithmic differentiation away from zeros and continuity. A strict interval violation at even one point rejects the cell. Otherwise the verifier covers all possible roots on one turn, as follows.

* Use 256 equal closed grid intervals and derivatives in $x=24\pi t$. The table at their centers contains orders 0 through 8. All normalized angular frequencies have modulus below one. A bound for **every** derivative is 24 on the special strip, 60 for ordinary $p\le3$, and 3000 for the upper chart described below. These follow by summing absolute coefficients: the first sum costs at most $2e^p$, the two middle terms for $p<3$ off the strip cost less than 1 in total (check endpoints and $12/11$); above 3 they cost less than 110 before rescaling.
* The upper chart, with original slab midpoint $P\ge3$, multiplies $T$ by $(p^2-1)/(P^2-1)$, positive and below 1.03. This avoids cancellation in the parameter derivatives. `setup` expands in $p-P$ by binomial coefficients. For the cosine/sine middle terms the polynomial added before division by $P^2-1$ is $K(p)(p-\mathrm{sign})$, with sign $-1,+1$ respectively. Its degree-$d$ coefficient for $d\le12$ is $11P^{12-d}(P-\mathrm{sign}+Pd/(13-d))/((12-d)!d!)$; the last is $1/43545600$. For the lower chart `mid` encloses the rational coefficients directly. `prepare` uses interval Horner evaluation on the entire cell.
* The first grid rejection uses the absolute Taylor bound through degree eight with ninth-order remainder. In `gather` Taylor translation to a dyadic subinterval center for derivative $d\le4$ starts Horner with the interval $[-\mathrm{tail},\mathrm{tail}]$ for the remainder derivative of order nine. Starting with the order-five bound, propagate ranges down from order four to zero by adding half-width in $x$ times the next derivative bound. The two bits for each order mark strict positive and strict negative signs. Discard only on a strict sign at order zero. The depth and width heuristics affect only when to **retain** an uncertain arc.
* Merge touching retained arcs, intersecting sign masks. On wrapping the seam swap signs because $T(t+1)=-T(t)$. If derivative $m$ has strict sign throughout an arc there are at most $m$ roots including multiplicity by Rolle's theorem. Sum these capacities. Below 23 the cell is impossible; above 23 or without sufficient certification subdivide the parameter cell. At exactly 23 every capacity must be filled, so repeat the arc that many times. This handles collisions without a lower separation bound.

## All possible time lifts

Write $[l_j,r_j]$ for the ordered arcs, $t_j$ now their midpoint in turns, and $S=\sum_j(r_j-l_j)/2$. Subdivide if $S>0.019$. For every candidate earliest index $i$ start with representatives lifted by $\mathbf1_{j<i}$. Order equal phases with the earliest copy first in cyclic order. Since the span is at most 1.6, only one further turn can be added per other index, and only if
$$
l_j+\mathbf1_{j<i}-r_i\le0.6 .
$$
The code rounds this test out. Center the weights at the fixed $t_i+0.8$; translations disappear by the ordinary moments. True centered weights have absolute value at most $0.8+S$. Thus replacing true phases by midpoints changes either real coordinate of a weighted sum at frequency $k$ by at most
$$
(1+2\pi(0.8+S)k)S\le(1+5.16k)S.
$$
The first term covers the weight error itself. The optional turns simply add the corresponding eight-dimensional trigonometric vectors. Split the optional list in half and enumerate both subset lists. Hash the second list by the first coordinate using `int(64+5*x)`; check all buckets between the two allowed endpoints and then all eight coordinates for the same pair. There are at most ten summands on that side (otherwise the parameter cell is split), so the buckets are in range. A surviving candidate triggers subdivision, never acceptance.

## Reproduction and arithmetic

Run in a directory with an ordinary C++17 compiler, IEEE binary64 round-to-nearest, no fast math, and at least 8 MiB stack:

```
c++ -std=c++17 -O3 -ffp-contract=off visits.cpp -o visits
./visits
```

`Ball(v,e)` represents $[v-e,v+e]$. For clarity on outward rounding: `up` adds $10^{-14}(1+|x|)$; `enclose` also includes $10^{-15}$ times the center magnitude for its one rounded operation. The nonnegative radius expressions for addition, multiplication and scalar division use at most six operations per bound, with relative roundoff at most $2^{-53}$ per operation. The same padding covers `mag` and the grid Taylor majorant steps. In `mid` the inverse radius is $e/(|v|(|v|-e))$; the positive difference is exact by Sterbenz when close and otherwise has ordinary relative error. Even allowing ten rounded operations, $(1-2^{-53})^{-10}-1<1.2\cdot10^{-15}$, below the padding. The absolute padding also covers subnormal rounding. All slab and bisection endpoints are dyadic and exactly representable at the reached depths; the scalar factors $P^2-1$, $2P$ and factorials are exact. The stored $\pi$ interval includes the true constant. Cosine reduces by an integer number of ball-valued turns, checks magnitude below 3.15, and uses degree 36 with error at most $3.15^{38}/38!<10^{-23}$.

Only the subset stage uses unpadded midpoint sums: each trigonometric radius is checked below $10^{-10}$. Even with 23 weights of magnitude below 2 and 20 additional unit summands, this costs below $6.6\cdot10^{-9}$. The at most 100 elementary rounded operations per coordinate at magnitudes below 100 contribute below $2\cdot10^{-12}$. The $10^{-8}$ additive slack therefore also leaves room for rounding the search endpoints and bucket arithmetic (the affine bucket map is monotone and applied before truncation). Failure to resolve a cell aborts the proof.

The last numeric line in my run was `112 45664 36955 29961 20` (last slab, cumulative visited cells, full-capacity cells, lift searches, maximum parameter depth), followed by `23 excluded`. Slabs 0 through 111 cover the sixteenths of $[0,7]$ with the two edges trimmed at the special strip, and slab 112 is that closed strip. Counts are diagnostic; the proof requires exhaustion without failure.
