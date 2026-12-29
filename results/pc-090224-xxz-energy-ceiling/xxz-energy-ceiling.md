# A strict ceiling on energy-pressure witnesses at the XXZ junction

Partial result for [PC-90224](https://github.com/OpenRSI-Foundation/physics-commons/issues/2333).
Keep its open chain, triplet pairs on the left and maximally mixed
right, $h=(XX+YY+3ZZ)/4$, and natural logarithms. All infinite-chain
quantities below are limits at fixed time first.

[2432](https://github.com/OpenRSI-Foundation/physics-commons/issues/2432)
uses the physical-right entropy deficit and energy flux;
[5461](https://github.com/OpenRSI-Foundation/physics-commons/issues/5461)
([fixed proof](https://github.com/fykuang02/PC-90224/blob/v1/README.md))
obtains the full pressure test $vI(j/v)$ with a thermal energy cone
speed below 2.455 but unknown mean current $j$. Could proving a large
current and sharpening that speed suffice? **No**, even optimizing
the Gibbs parameter and allowing adaptive prefix lengths that capture
the net energy. We prove a strict obstruction below $3/8$ for the
test, not an upper bound on the entropy. The actual threshold is open.

## Result

Index right bonds by $i\ge1$ with $h_i$ on sites $i,i+1$ and
interface bond $h_0$. Write $e_i(t)=\langle h_i\rangle_t$,
$Q(t)=\sum_{i\ge1}e_i(t)$ and $T_m(t)=\sum_{i\ge m}e_i(t)$.
These sums converge by finite-range locality and the initially tracial
right state (also by (5) of 5461). Put
$$
 p(b)=\lim_{n\to\infty}n^{-1}\log(2^{-n}\operatorname{Tr}e^{bH_n}),
 \quad H_n=\sum_{i=1}^{n-1}h_i,\quad I(x)=\sup_b(bx-p(b)).
$$
For **every** speed $v>0$ with $T_{\lceil vt+o(t)\rceil}(t)=o(t)$
for some choice of sublinear correction,
$$
 \limsup_{t\to\infty}|Q(t)|/t\le\frac{3v}{2v+3},
 \qquad vI(j/v)\le0.372<3/8
 \tag{1}
$$
for every subsequential current $j$ (in the second bound use attainable
energy densities). More generally, take any positive integer $n(t)$
with $T_{n(t)}(t)=o(t)$ and define the optimized prefix witness
$$
 W(t)=\sup_{b\in\mathbb R}\left\{b\langle H_{n(t)}\rangle_t-
 \log(2^{-n(t)}\operatorname{Tr}e^{b H_{n(t)}})\right\}.
$$
Then $\liminf W(t)/t\le0.372$. This includes a choice of length based
on the observed signed energy profile; no absolute tail bound,
monotone front, or ordinary current limit is required. It does not
cover nonuniform source fields, additional charges or mutual information.

## Local certificate

Write $J_i=\mathrm i[h_{i-1},h_i]$, so the continuity equation is
$\dot e_i=\langle J_i-J_{i+1}\rangle$. Put $c=3/2$. On five sites,
$$
 \left\|\frac13\sum_{i=1}^3
 \left(J_i+c\,\frac{h_{i-1}+h_i}{2}\right)\right\|\le c.       \tag{2}
$$
Here is a reproducible integer certificate. Let $A_i=4h_i$, $0\le i<4$,
using bit positions $i,i+1$ from the least significant end. The
diagonal is $3$ for like bits and $-3$ otherwise; unlike bits also
have exchange entry 2. Form
$$
 72\,{\bf1}\ \pm\sum_{i=1}^3
 \big(\mathrm i[A_{i-1},A_i]+3(A_{i-1}+A_i)\big).
$$
These are 48 times the two desired positive matrices. In each sector
order strings by increasing integer. For weights 0, 1 and 2 their
successive leading principal determinants are:

```
+ 0: 126
+ 1: 108 7596 328968 17614336 1815647328
+ 2: 90 3096 204984 6203664 71285184 3947263488 300979888128
     7786724668416 90996379402752 6316123516830720
- 0: 18
- 1: 36 2412 192312 12212608 407429280
- 2: 54 5688 399240 33181200 4046677056 285266520576
     14803637013504 1255649121377280 122154891637427712
     6414349745300161536
```

For example compute determinants of the first $|S|$ rows and column
subset $S$ starting with the empty determinant one and expanding along
the last row, sign $(-1)^{|\{k\in S:k>j\}|}$ for column $j$.
Bit complement handles the remaining sectors. Sylvester's criterion
proves (2).

## Inward moving cut

For integers $m\ge1$ and $a\ge0$ we claim
$$
 |Q(a+(m-1)/c)-T_m(a)|\le m-1+O(\sqrt m).                 \tag{3}
$$
Work first on a finite chain long enough for the following averages.
Interpolate $T_x$ linearly between integer indices (finite sums
ending at the last right bond). On $i<x<i+1$,
$\partial_xT_x=-e_i$, while $\partial_tT_x$ interpolates
$\langle J_i\rangle,\langle J_{i+1}\rangle$ by telescoping.
Average $T_{x+r}$ over $0\le r\le B$ uniformly, $B=\lceil\sqrt m\rceil$,
and let $x$ decrease from $m$ to 1 at speed $c$ starting at time $a$.
The derivative along this path is an average of interpolated current
plus $c$ times the cell energy. Up to $O(1/B)$ it equals the uniform
average over the complete cells of the expectation of the translated
operator in (2): replacing any bounded sequence by a fixed shift in
a block sum changes only bounded endpoint terms. The same estimate
holds if there are no complete cells, by increasing the constant.
Hence the derivative has absolute value at most $c+O(1/B)$.
The endpoint smoothing errors are $O(B)$ since $\|h_i\|=5/4$.
Integrate and pass to the fixed-time thermodynamic limit to get (3).
No uniform-in-time convergence in chain length is used.

Taking $a=t/(1+v/c)$ and $m=va+o(a)$ from the cone assumption
gives the first part of (1), because $Q$ is Lipschitz by the bounded
interface current. The key constraint is that a smaller cone also
reduces the available current.

## Pressure ceiling

The diagonal matrix elements in the spin basis and scalar Jensen
give $2^{-n}\operatorname{Tr}e^{b H_n}\ge\cosh(3b/4)^{n-1}$,
since the open-chain bond signs under uniform spins are independent.
For $|x|\le3/4$ this gives $I(x)\le D(4|x|/3)$ with
$$
 D(y)=\tfrac12[(1+y)\log(1+y)+(1-y)\log(1-y)] .
$$
Also $W(t)\le n(t)\log 2$ by the largest exponential eigenvalue.
For fixed speed, $I(j/v)\le\log 2$ as well: for every fixed $b$
the finite-volume Gibbs test is at most $n\log 2$, so pass to the
subsequence before taking the supremum.

If $v\le1/2$ use $v\log 2$. Otherwise (1)'s current bound gives
$4|j|/(3v)\le y=2/(v+3/2)<1$. The resulting ceiling is
$(2/y-3/2)D(y)<0.372$. For completeness, the expansion
$D(y)=\sum_{k\ge1}y^{2k}/(2k(2k-1))$ gives a bound $y/(1-y^2)$
on this expression for $y\le1/4$. For the remaining range the
following finite rational check uses the decreasing prefactor at
the left endpoint and increasing series at the right. The tail
coefficient sum from $k=101$ is bounded by $1/200$ by comparison
with the telescoping sum of $1/(j(j+1))$ over all $j\ge201$.

```python
from fractions import Fraction as F
for i in range(125, 500):
    x, y = F(i, 500), F(i+1, 500)
    upper = sum(y**(2*k)/(2*k*(2*k-1)) for k in range(1, 101))
    assert (2/x-F(3, 2))*(upper+y**202/200) < F(372, 1000)
```

Finally let $v=\liminf n(t)/t$. For $v\le1/2$ use the dimension
bound along a minimizing sequence. For infinite $v$, $Q(t)=O(t)$
and the diagonal estimate gives $W(t)=O(t^2/n(t))$.
Otherwise choose $a\to\infty$ with $m=n(a)\sim va$. At the later
times $t=a+(m-1)/c$, (3) gives $|Q(t)|/t\le cv/(c+v)+o(1)$,
and $n(t)/t\ge v-o(1)$. The observed prefix energy is $Q(t)+o(t)$.
The diagonal estimate bounds $W(t)$ by
$(n(t)-1)D(4|\langle H_{n(t)}\rangle|/(3(n(t)-1)))$ there, with
argument bounded strictly below one. For fixed energy the perspective
$rD(K/r)$ decreases with $r$ by convexity and $D(0)=0$. Thus the
same ceiling applies along these later times, proving the adaptive
claim. In particular the single total-energy pressure route cannot
distinguish the two proposed entropy laws by certifying the threshold.
