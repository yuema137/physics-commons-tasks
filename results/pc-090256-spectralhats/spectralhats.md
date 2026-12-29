# A subquadratic comparison for arbitrary weighted swap Hamiltonians

For $H=\sum_{i<j}w_{ij}(I-P_{ij})$ with arbitrary $w_{ij}\ge0$, let
$E_\lambda$ be its minimum on the Specht module of shape $\lambda$.
For every $\sigma\unrhd\tau$ on $n$ sites we have
$$
E_\sigma\le 1024 n^{3/2} E_\tau .
$$
This includes disconnected supports and zero energies. The constant is not optimized.

This is a partial result on [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2501).
[Alon](https://arxiv.org/abs/2610.22151), Theorem 1.4, gives loss $n^3$;
the [spectral cut note accompanying the question](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/eabaa0e009a49a6a42100c2bf376bf4324272b0d/exchange/cut.md)
gives $\binom n2$. We use its disjoint-union argument and Alon's unconditional
gap bounds. The block results [here](https://github.com/OpenRSI-Foundation/physics-commons/issues/2655)
and [here](https://github.com/OpenRSI-Foundation/physics-commons/issues/2909)
use extra structure, notably uniform cross rates. Without any such structure,
quadratic-order inversions are impossible: even along sequences with arbitrary
rate contrasts and varying shapes the loss divided by $n^2$ tends to zero.
The conjectured constant $3/2$ remains open.

## Trial states from disjoint functions

Write $L$ for the ordinary weighted Laplacian. Suppose $r=n-\sigma_1>0$
and there are $r$ unit vectors $f_i$ on the sites with pairwise disjoint
supports and each of sum zero. Then
$$
E_\sigma\le\sum_{i=1}^r\langle f_i,L f_i\rangle. \tag{1}
$$
Here it matters that we can target the specified shape, not just some
constituent of a tensor power.

In $(\mathbb C^n)^{\otimes r}$ let the site group act diagonally by
permutation matrices and $S_r$ permute the slots. The slot orbit of
$f_1\otimes\cdots\otimes f_r$ is orthonormal and spans a regular slot
representation. Take a unit vector there of slot type
$\mu=(\sigma_2,\sigma_3,\ldots)$. It is supported on injective tuples.
The injective-tuple space is the coset module on $S_n/S_{n-r}$, with
the right action on the remaining $r$ letters giving the slot action.
Thus the possible site types $\lambda$ at slot type $\mu$ are exactly
those with $\lambda/\mu$ a horizontal strip of size $n-r$: indeed the
slot multiplicity space for site type $\lambda$ is the $S_{n-r}$-fixed
part of the dual Specht module, so this is Pieri's rule. In particular
$\lambda_1\ge n-r$.

Conversely each orbit tensor expands into products of differences
$e_{a_i}-e_{b_i}$ with all $2r$ sites distinct, by zero sums and disjoint
supports. Each product transforms by sign under each of $r$ disjoint
site transpositions. Such vectors have only site types with
$\lambda_1\le n-r$: induce from $S_2^r$ and $n-2r$ singleton factors,
using vertical Pieri $r$ times and adding $n-2r$ single boxes.
Thus $\lambda_1=n-r$, and horizontal interlacing
$\lambda_{i+1}\le\mu_i$ forces equality throughout by summing.
Our vector has site type $\sigma$.

For each site swap matrix $T$, $I-T^{\otimes r}\le\sum_i(I-T_i)$
where $T_i$ acts in slot $i$ alone: diagonalize the commuting involutions.
After weighting and summing, the right side becomes $\sum_i L_i$.
Its compression to the orbit basis is scalar with value the right side
of (1), since distinct permutations differ in at least two slots. This proves (1).

## Cut or trial state

Induct on $n$, the singleton and trivial sectors being immediate. For any
cut into sizes $a\le b$, let $W$ be its total crossing weight. We have
$$
E_\sigma\le 1024 b^{3/2}E_\tau+2W. \tag{2}
$$
Indeed delete the crossing edges. In the restriction of $\tau$ choose a
minimizing constituent $\alpha\boxtimes\beta$ for the resulting tensor
sum. The subgroup permuting within row blocks of $\alpha,\beta$ fixes
a nonzero vector there. By Young's rule $\tau$ dominates the sorted
block sizes, hence so does $\sigma$. Project a nonzero such fixed vector
in $\sigma$ onto a constituent where it survives. By Young's rule on
each side the two shapes dominate $\alpha,\beta$ respectively. Apply
induction on both sides, use positivity of the deleted terms in $\tau$,
and restore them at cost at most $2W$ in $\sigma$. This also settles
disconnected graphs by taking $W=0$.

For connected support take a real mean-zero gap eigenvector $v$ of $L$
with eigenvalue $\gamma$, scaled to range one. Write $k=n-\tau_1\ge r$.
By Alon's Theorem 1.7 (with its proof constant) and Proposition 5.9,
respectively,
$$
E_\tau\ge\frac{k\gamma}{6\log 3}\quad(k\le n/2),\qquad
E_\tau\ge\frac{k\gamma}{4\log(2n)}\quad(\text{all }k).
$$
Let $d$ be the largest consecutive gap of the sorted values of $v$.
Cut there. Summing $Lv=\gamma v$ on the smaller side gives
$Wd\le a\gamma$, since all crossing differences have one sign and
$|v_i|\le1$. As $n^{3/2}-b^{3/2}\ge a\sqrt n$, it suffices in (2)
to pay $2W\le1024 a\sqrt n E_\tau$.

* If $k>n/2$, use $1/d\le n-1$ to get
  $2W\le16a\log(2n)E_\tau$, sufficient since $\log(2n)\le2\sqrt n$.
* If $k\le n/2$ and $k\ge\sqrt n$, the same gap estimate gives
  $2W\le12(\log 3)a(n/k) E_\tau$.
* If $k\le n/2$, $k<\sqrt n$ and $d\ge1/(4k)$, then
  $2W\le48(\log 3)a E_\tau$.

In the remaining case do not cut. Divide the range into $2r$ equal
intervals and use triangular hats $h_j$, zero outside their intervals
and linear from zero at either end to one at the midpoint.
Each $g_j=h_j(v)$ has norm at least $1/2$: a site lies within $d/2$
of the midpoint and the slopes have magnitude $4r$. The vector of
all hats is $4r$-Lipschitz in Euclidean norm by integrating its
piecewise derivative. Thus
$$
\sum_j\langle g_j,Lg_j\rangle
\le16r^2\langle v,Lv\rangle\le16r^2n\gamma .
$$
Normalize the hats, increasing this bound by at most four. In each
successive pair of normalized hats choose a unit linear combination
of sum zero. Its energy is at most the trace of $L$ compressed to
that orthonormal pair, by positivity. The resulting $r$ functions
have disjoint supports, so (1) gives
$$
E_\sigma\le64r^2n\gamma
\le384(\log 3)nk E_\tau\le1024n^{3/2}E_\tau .
$$
This closes the induction.
