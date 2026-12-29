# Three passes on one free isostatic scaffold

For [PC-91187](https://github.com/OpenRSI-Foundation/physics-commons/issues/10597)
I obtain
\[
 \liminf_{N\to\infty}\frac{\log_2\log_2(1/g_N)}{N}\ \ge\ \frac12 .
 \tag{1}
\]
There is also a matching obstruction for clusters with a simple
arithmetic scaffold and a forest of remaining contacts, specified
in Section 5. The unrestricted upper bound is not settled here.

I use the support columns, seed and first track from
[Zhang and Cui, Sections 5–9](https://github.com/DelicateNorman/isostatic-sphere-gaps/blob/fec6aa43cd165005860b948dc10288ea7b541e88/proof.md).
Their construction uses four particles per squaring asymptotically
and gives \(1/4\). The new feature is **serial reuse**: the small
displacement turns around twice, rather than starting three
independent tracks. Two turns with just six linear transfers suffice.
All scaffold particles are free spheres in the rigidity calculation.

## 1. Coordinates

Work at diameter \(\sqrt2\), dividing all coordinates by \(\sqrt2\)
at the end. Let \(n\) be a sufficiently large even integer,
\(p_i=i\bmod 2\in\{0,1\},\ s_i=1-2p_i\). The scaffold consists of
the columns \(-3\le i\le n\)
\[
 A_i=(i,1-p_i,-1),\quad B_i=(i,p_i,-2),\quad C_i=(i,1-p_i,-3),
\]
and
\[
 E=(-2,0,0),\quad F=(-1,-1,0),\quad G=(-2,-1,-1),
 \quad P=(-2,1,1)/3 .
\]
There is no terminal probe. Below is the ordered list of remaining
particles, giving a **reference** position \(V\), initial direction
\(d\) and two scaffold anchors. Entries in a range are taken in
the indicated order.

| name | \(V\) | \(d\) | anchors |
|---|---|---|---|
| \(X_i,\ i=1,\ldots,n\) | \((i,p_i,0)\) | \((-1,s_i,1)\) | \(A_{i-1},A_i\) |
| \(U\) | \((n+1,0,-1)\) | \((-1,-1,1)\) | \(B_n,A_n\) |
| \(V_*\) | \((n+1,1,-2)\) | \((1,-1,1)\) | \(B_n,A_n\) |
| \(W\) | \((n+1,0,-3)\) | \((1,1,1)\) | \(B_n,C_n\) |
| \(D_n\) | \((n,0,-4)\) | \((1,-1,1)\) | \(C_{n-1},C_n\) |
| \(D_i,\ i=n-1,\ldots,-3\) | \((i,p_i,-4)\) | \((1,s_i,-1)\) | \(C_i,C_{i+1}\) |
| \(H\) | \((-3,2,-3)\) | \((-1,-1,-1)\) | \(B_{-3},C_{-2}\) |
| \(S_i,\ i=-2,\ldots,n\) | \((i,2,-2-p_i)\) | \((-1,1,-s_i)\) | \(B_{i-1},C_i\) if even; \(C_{i-1},B_i\) if odd |

For each row let \(a,b\) be the vectors **from** \(V\) to its
anchors. They have squared length 2, dot product 1, and both
are perpendicular to \(d\), with \(|d|^2=3\). The actual centre is
\[
 V+h(t),\qquad h(t)=td+\frac{1-\sqrt{1-2t^2}}{2}(a+b).
 \tag{2}
\]
Indeed \(|a+b|^2=6\) and \(2a\cdot h=2b\cdot h=|h|^2\), so both
anchor contacts are exact. **For the first track only** we instead
use the equivalent circle coordinate of Zhang and Cui,
\[
 X_i(t)=(i-t,p_i+s_i t,z(t)),\qquad
 z(t)=\sqrt{1+2t-2t^2}-1 .
 \tag{3}
\]
Its derivative at zero is the listed \(d\). All later parameters
are determined by contact with the immediately preceding particle.

## 2. Launch and transfers

For the first track take \(t_1=(5-\sqrt{10})/6\) to touch \(P\):
three times the squared-distance excess is \(4-8(t+z(t))\).
For successive \(X_i,X_{i+1}\) the contact equation is
\[
 2t^2+2T^2-4T+(z(t)-z(T))^2=0.
\]
Since \(0<z'<1\) on \(0<t<1/3\), the left side decreases
strictly on \([0,t]\) from positive to negative, with derivative
at most \(-8/3\). Its root satisfies \(t^2/2<T<.9t^2\).
In particular the input \(t_n\) to the first turn is at most
\(t_1^{2^{n-1}}\).

For any successive pair from \(X_n\) onward put \(e=V_{\rm next}-V\).
Then \(|e|^2=2,\ e\cdot d_{\rm next}=-2\). The transfers with
\(e\cdot d=-2\) are exactly
\[
 X_n\to U,\quad U\to V_*,\quad W\to D_n,\quad D_n\to D_{n-1},
 \quad D_{-3}\to H,\quad H\to S_{-2}.
\]
All others have \(e\cdot d=0\) and \(e\cdot(a+b)=0\) at the
departing site. These tests follow by subtraction in the table:
the latter cases are \(V_*\to W\), the ordinary descending
\(D\) steps and the ascending \(S\) steps. For instance at \(V_*\)
the step is \((0,-1,-1)\) and the anchor sum is \((-2,-1,1)\).

The next parameter solves
\[
         |e+h_{\rm next}(T)-h(t)|^2-2=0,
\]
using the displacement from (3) at \(X_n\). The derivative in
\(T\) at zero is \(-4\). The implicit branch in the six linear
cases is \(T=t+O(t^2)\). In the remaining cases \(e\cdot h(t)=0\)
exactly, so the left side at \(T=0\) is \(3t^2+O(t^4)\), giving
\(T=3t^2/4+O(t^3)\). All tests are uniform since there are
only finitely many relative geometries. Thus for small positive
inputs every step has positive output and nonzero derivative of
the constraint in \(T\); the linear steps cost at most \(2t\)
and the quadratic steps at most \(t^2\). The entire tail stays
small because \(64t_n\to0\).

## 3. No hidden contacts

The scaffold excluding \(P\) and all the reference sites are
distinct integer points of even coordinate sum. Apart from
reference neighbors at distance \(\sqrt2\), their distances are
at least 2. For clarity, here is the complete list of **extra**
scaffold neighbors of the reference sites besides their two
anchors, not counting \(P\):

| sites | extra neighbors |
|---|---|
| \(X_i\) | \(A_{i+1}\) if present |
| \(U,W,D_n,H\) | none |
| \(V_*\) | \(C_n\) |
| \(D_i,\ i<n\) | \(C_{i-1}\) if present |
| \(S_i\) even | \(A_i\), and \(B_{i+1}\) if present |
| \(S_i\) odd | \(C_{i+1}\) if present |

In each case the vector to the extra neighbor has dot product
\(-2\) with \(d\), so squared distances increase by \(4t+O(t^2)\).
On the first track the increase is exactly \(4t\). The only
nonconsecutive reference neighbors within the ordered list are
\[
          (V_*,S_n),\qquad (D_i,S_i)\quad
                     (-1\le i\le n-1,\ i\ {\rm odd}).
\]
In each ordered pair the step vector has dot products \(-2,+2\)
with the respective directions. The increase is
\(4(t+T)+O((t+T)^2)>0\) regardless of relative scales.
Both lists can be checked by taking the twelve permutations of
\((\pm1,\pm1,0)\) at each reference site: within ordinary tracks
only the adjacent indices can occur, and across the lower and
side tracks a vertical difference of one requires odd side index,
forcing equal indices since the transverse difference is at least
one. The exceptional site at index \(-3\) there is the intended
successor \(H\).

For distances initially at least 2, two first-track sites at
index separation at least two have first-coordinate separation
at least two by decreasing parameters. Otherwise at most one
displacement is not uniformly \(o(1)\); it is bounded by
\(\sqrt3/3<2-\sqrt2\) by (3). This covers all the non-neighbor
checks except \(P\). Its scaffold contacts are as in Section 4;
it touches \(X_1\) and has first-coordinate distance greater
than two to later \(X_i\). The right turn is far away and the
bottom and side tracks have vertical separation at least
\(7/3-o(1)\) from \(P\).

## 4. Rank and rate

For completeness the scaffold certificate from the original
construction works unchanged with the columns stopped at \(n\).
Order columns \(-3,\ldots,0\) as \(A,B,C\) each, then \(E,F,G\).
The 15 sites have 39 contacts. The rigidity minor deleting
zero-based columns \(38,40,41,42,43,44\) has absolute determinant
8192. A reproducible calculation is to loop over pairs \(i<j\)
at squared distance 2, inserting \(r_i-r_j\) at site \(i\) and
its negative at \(j\) in an otherwise zero row, delete the
specified columns and use integer elimination. Next insert
\(B_i,A_i,C_i\) in that order in each positive column. Their
earlier neighbors are respectively the whole previous column,
\((A_{i-1},B_{i-1},B_i)\), and \((C_{i-1},B_{i-1},B_i)\).
All three absolute determinants are 2. The seed \(P\) touches
only \(A_{-1},E,F\) on the scaffold with absolute determinant
2, by direct substitution.

Each new track particle has exactly three earlier contacts.
The two anchor rows in its own coordinates are independent
and their common kernel is tangent to the circle. The derivative
of the third constraint along that tangent is nonzero by Section 2
(for \(X_1\) use \(1+z'>0\)). Thus each insertion increases
rank by three, by block triangularity. Along with Section 3
this proves exact contact count and rank \(3k-6\). The scaffold
has \(3n+16\) particles and the moving list \(3n+11\), giving
\(k=6n+27\).

There are \(2n+5\) quadratic transfers after \(X_n\):
one at \(V_*\), \(n+2\) from \(D_{n-1}\) through \(D_{-3}\),
and \(n+2\) on the side track. Even charging all six linear
factors before these squarings, the final parameter is at most
\((64t_n)^{2^{2n+5}}\). The extra neighbor \(A_n\) of \(S_n\)
therefore gives a strictly positive unit-diameter gap at most
\(\exp(-c\,2^{3n})\) for an absolute \(c>0\), by the first-order
increase in Section 3. Successive even \(n\)'s cost just 12 more
spheres, proving (1).

## 5. A matching upper bound with scaffold and cycle budgets

Here is a structural limitation on further gains from such reuse.
In an admissible \(k\)-sphere cluster suppose a subset of at least
three noncollinear centres, in diameter-\(\sqrt2\) coordinates
after a rigid motion, is rational with each numerator and denominator
of bit length at most \(k^C\) for fixed \(C\). Call this the scaffold;
it need not itself be rigid. Let \(m\) be the number of remaining
vertices, and \(r\) the cycle rank (edges minus vertices plus
components) of their induced contact graph. Every positive gap
in diameter units satisfies
\[
                 \log_2\log_2(1/g)\le m+r+O_C(\log k)              \tag{6}
\]
for \(g\le1/2\). Thus among clusters admitting such a scaffold
with \(m+r\le k/2\) the rate is **exactly \(1/2\)**, for example
with \(C=2\): the construction above has a path as remaining
graph. In particular to exceed this rate with at least half
the sites on a polynomial-bit rational scaffold one needs
extensive cycle rank off it.

To prove (6), adapt the lifted sparse resultant of
[Qian, PCR-11912, Sections 2–4](https://github.com/QingyunQian/OpenProblemHunter/blob/f036c949aecb91122478276ddf61825a242c89d7/problems/soft-matter/PC-091187-sparse-resultant/proof.md),
which gives the unrestricted upper exponent \(2.717328\ldots\).
Freeze the scaffold **only for this elimination**. The remaining
columns of the rigidity matrix have full rank \(3m\): any kernel
vector extended by zeros is a rigid motion vanishing at three
noncollinear points. Select \(3m\) independent contact rows.
For two scaffold endpoints the gap bound is immediate by rational
arithmetic, so assume \(m>0\) and at least one query endpoint
off the scaffold.

Introduce \(w_i=p_i\cdot p_i\) for the remaining vertices, using
one quadratic per block of four variables. A retained contact
between blocks has equation \(w_i+w_j-2p_i\cdot p_j-2=0\);
one to the scaffold is affine in just one block. The \(4m\)
equations have nonsingular Jacobian by eliminating the \(dw_i\).
Add an output equation for squared query distance minus \(2\)
minus \(t\). Translate coordinates individually by 1 or 2 to
make the solution coordinates nonzero and clear denominators.
Coefficient bit lengths are polynomial in \(k\).

Use all lattice points in the polytopes \(2\Delta_i\) for
quadratics, \(\Delta_i+\Delta_j\) for internal contacts,
\(\Delta_i\) for external contacts and \(2\Delta\) for output,
with coordinate simplices including zero and \(\Delta\) the
whole-space simplex. As in PCR-11912 these form an essential
family of index one: each subset without output has dimension
at least its size by row independence, and the output has
full dimension and includes all coordinate units.

In each omitted-block mixed volume, enlarge the output if
present to \(2\sum_i\Delta_i\). Multilinearity selects a block
per equation, needing four selections at every vertex with
unit mixed volume before scalar factors. Quadratics cost at
most \(2^m\), output at most \(2m\). After the output choice
the remaining choices are orientations of internal edges with
**specified** indegrees. There are at most \(2^r\): choose
directions off a spanning forest and then peel leaves, each
remaining direction being forced or impossible. Deleting edges
cannot increase cycle rank. Consequently every block degree is
at most \(2m\,2^{m+r}\).

By the sparse degree formula and
[Sombra's height bound](https://arxiv.org/abs/math/0211449)
the log coefficient maximum of the primitive resultant is
at most the sum over blocks of degree times log support size.
The same order bounds log coefficient one-norm by counting
monomials. Perturb every input coefficient independently by
\(\delta u_{i,\alpha}\). The specialized resultant in \(t,\delta,u\)
is not identically zero (set \(\delta=1\) and vary all inputs)
and has log one-norm at most \(k^{O_C(1)}2^{m+r}\) by the degree
and bit bounds. For fixed perturbations the implicit function
theorem in block coordinates and \(t\) continues the solution,
so the first nonzero coefficient in \(\delta\) vanishes at the
original \(t\) for every \(u\). Extract a nonzero coefficient
polynomial in \(t\) by taking a monomial in \(u\). Removing powers
of \(t\) leaves integer constant term of modulus at least one.
Thus for \(0<t<1\) its reciprocal is at most the polynomial
one-norm. Since \(t=2g(2+g)\), this proves (6), the case
\(t\ge1\) being immediate. No such scaffold/cycle restriction
is known here for arbitrary admissible clusters.
