# First order on a non-Hilbert-Schmidt arc of the 3D IPDSAW critical curve

Partial result for [PC-90948](https://github.com/OpenRSI-Foundation/physics-commons/issues/8471).
We use the model, existence of the excess free energy $F$, and the
critical-curve facts in [den Hollander and Petrelis, Theorems 4.1--4.3](https://arxiv.org/abs/2612.32509):
$\beta_c$ is continuous, positive, starts above the planar critical
point $\beta_*$ and tends to zero. Their Theorem 4.8 proves first
order in regions where the balanced kernel is Hilbert-Schmidt (HS).
[9012](https://github.com/OpenRSI-Foundation/physics-commons/issues/9012)
and [9145](https://github.com/OpenRSI-Foundation/physics-commons/issues/9145)
give strong-coupling scale bounds and negative slopes in extended
windows, the latter up to each fixed $c e^{-\alpha}$, $c<4$, for
large $\alpha$, not at the actual critical point.

**Theorem.** There is a nonempty open interval of positive $\alpha$
on which the balanced zero-excess kernel at $\beta_c(\alpha)$ is
**not HS**, yet $D^-_\beta F(\alpha,\beta_c(\alpha))<0$.
We give an implicit location below. This removes the HS requirement
across its actual exponential summability boundary, not just across
a sufficient-condition line. It does not settle all couplings.

## Blocks and the crossing

Use the [stack identity of Zhang and Cui, (2)](https://github.com/DelicateNorman/pc-90948/blob/2a0cb1b33a6a5575ff022f2781868608c0e88e38/submission/proof.md).
For $N$ stretches $l_i$ write $h_0=0$, $h_i=\sum_{j\le i}l_j$.
Column $i$ is the integer interval with endpoints $h_{i-1},h_i$.
Write $t=N+\sum|l_i|$, $b=N+\frac12\sum_{i=0}^N|l_i+l_{i+1}|$
with zero exterior stretches, $d(x,y)$ for the summed column
symmetric-difference sizes with empty padding, and $R$ for reversal
and negation of stretches. Set
$$
 K(x,y)=\exp[-\beta(b(x)+b(y))/2-\alpha d(x,y)/2],
 \quad M=e^{-\alpha} R K,\quad
 g(x)=\exp[-(\beta b(x)+\alpha t(x))/2].
$$
Here $R$ acts by row permutation. Summing normalized walks of all
lengths gives $\sum_{r\ge1}\langle g,M^{r-1}g\rangle$ by nonnegative
summation. Adding a length price $C$ means replacing $M,g$ by
$D_C M D_C,D_Cg$, $D_C(x)=e^{-Ct(x)/2}$. The resulting series
converges for $C>F$ and diverges for $C<F$ by the defining limit.

Write $K_N$ for the square block with both column counts $N$, and
$$
 p(\alpha,\beta)=\limsup_N N^{-1}\log\|K_N\|_{\rm HS}^2 .
$$
This is finite and convex on the positive quadrant by Holder and
the bounds
$$
 e^{-2\beta N}\le\|K_N\|_{\rm HS}^2\le
 \left(\sum_{x:N}e^{-\beta b(x)}\right)^2\le\Gamma_\beta^{2N},
 \qquad \Gamma_a=e^{-a}\sum_{k\in\mathbb Z}e^{-a|k|/2}.
$$
The last bound sums successive stretches dropping the final cost.
In particular $p$ is continuous there. Keeping the diagonal gives
$p\ge\log\Gamma_{2\beta}$: the diagonal sum is
$\Gamma_{2\beta}^N\mathbb E e^{-\beta |S_N|}$ for the sum of $N$
iid symmetric increments proportional to $e^{-\beta |k|}$, by
alternating the stretch signs; Jensen gives a subexponential loss.
Since $\Gamma_{\beta_*}=1$, $p(\alpha,\beta_c(\alpha))$ is negative
for small $\alpha>0$ and positive for all sufficiently large $\alpha$.
Let $\alpha_0$ be the infimum of the positive set along this curve.
At $\alpha_0$ we have $p=0$. Wherever $p>0$ the full kernel cannot
be HS. Conversely $p<0$ implies HS: $K$ is Gram by the tensor
product representation of $e^{-\alpha d/2}$ with two unit vectors
of mutual inner product $e^{-\alpha/2}$ per site. For finite sections
with Gram factors $U_N$ the squared cross-block HS norm is
$\operatorname{Tr}(U_N U_N^* U_{N'} U_{N'}^*)$, bounded by
$\|K_N\|_{\rm HS}\|K_{N'}\|_{\rm HS}$, then pass to the limit.

We show that at **every** critical point with $\alpha>0,p=0$,
$$
 \limsup_N N^{-1}\log\|K_N\|_{\rm op}<0 .                 \tag{1}
$$
The left side is also finite convex (use nonnegative unit test
vectors and Holder), hence continuous. Thus (1) persists in a
neighborhood, meeting the open set $p>0$ along the curve in a
nonempty open interval. We prove below that (1) gives first order.

## Atypical pairs with few close endpoints

Fix the critical point. We first need exponential decay of
$G_N=\sum_{x:N}e^{-\beta b(x)-\alpha t(x)}$.
Since $d(x,y)\le t(x)+t(y)$, $M$ dominates the rank-one kernel
$e^{-\alpha}g\otimes g$ entrywise. If any finite restriction of
this lower bound had eigenvalue greater than one, a small positive
length price would preserve this and force $F>0$. Hence
$\sum_N G_N\le e^\alpha$.
In fact $G_N=\langle v,T^{N-1}v\rangle$ with
$$
 a(k)=e^{-\beta-\alpha(1+|k|)},\quad v(k)=\sqrt{a(k)}e^{-\beta|k|/2},
 \qquad T(k,l)=\sqrt{a(k)a(l)}e^{-\beta|k+l|/2}.
$$
This symmetric compact strictly positive matrix has a positive top
eigenvector. The odd-$N$ terms force $\|T\|<1$ by summability.
Consequently a run of $r$ columns with full length penalty, even
dropping both boundary stretch interactions, sums to at most
$C e^{-cr}$ per pattern, using $\sqrt a$ in place of $v$.

For a fixed large integer $D$ call two endpoints close when their
heights differ by at most $D$. We claim that except for squared
kernel mass $O(e^{-\gamma N})$, there are at least $\eta N$
distinct pairs of close interior heights $(h_i(x),h_j(y))$ with
$|i-j|\le1$, for some $\eta,\gamma>0$.

Indeed total distance above $DN\epsilon$ costs at most
$e^{-\alpha DN\epsilon}\Gamma_\beta^{2N}$, where $\epsilon>0$
will be small and then $D$ large. Otherwise at most $\epsilon N$
columns have distance greater than $D$. In any remaining overlapping
column the two lower endpoints are close by the interval distance
formula. Each index pair can serve at most two columns, and only
the first and last columns can use exterior indices. Thus if there
are fewer than $\epsilon N$ close pairs, all but at most $4\epsilon N$
columns for large $N$ are disjoint. On disjoint columns the distance
is the full sum of lengths. For a prescribed exceptional set of size
$k\le4\epsilon N$, drop its distance penalties, retaining the full
penalty elsewhere and then dropping the disjointness constraint.
Sum from left to right: a regular run has the preceding exponential
bound uniformly in its incoming stretch, while each exceptional
stretch costs at most $\Gamma_\beta$ by keeping its incoming
interaction. Formally apply these uniform row-sum bounds from the
last block backwards, dropping the final endpoint cost. For two
patterns the result is at most $C^{k+1}e^{-2c(N-k)}$ after enlarging
$C$. Summing over the $\binom Nk$ choices still decays exponentially
for sufficiently small $\epsilon$. This proves the claim with
$\eta=\epsilon$.

## A local loss of operator norm

Consider releasing just one interior height $u=h_i(x)$ and one
$v=h_j(y)$ with $|i-j|\le1$, holding the others fixed. Let $B(u,v)$
be the resulting positive matrix of weights $K$, up to a common
factor. It has finite HS norm by the stretch cost. We claim uniformly
in all fixed data
$$
 \|B\|_{\rm op}^2\le\|B\|_{\rm HS}^2-
 c_D\sum_{|u-v|\le D}B(u,v)^2 .                            \tag{2}
$$
Changing either height by one changes two interval endpoints and
changes $b$ by at most a constant (use $l_i+l_{i+1}=h_{i+1}-h_{i-1}$).
Thus weights within bounded coordinate distance are comparable.

For each close entry choose a nearby adjacent two-by-two minor as
follows. In a shared column let $a,b'$ be the fixed other endpoints.
Moving the variable endpoint from $k$ to $k+1$ changes its interval
indicator by $+\mathbf1_{k+1}$ if the other endpoint is at most $k$,
and by $-\mathbf1_k$ otherwise. The mixed forward difference of
$\log B$ is $\alpha$ times the sum over shared columns of the inner
products of the two indicator changes, since only the intersection
terms couple the variables. Try the minor starting at $(u,u)$.
If in any shared column the other endpoints are on the same side
of the cut between $u,u+1$, the sum is positive (all terms are zero
or one). Otherwise choose one shared column. If $a\le u<b'$ use
$(u,u+1)$: the first change adds site $u+1$, and the second removes
it provided $b'>u+1$. In the borderline case $b'=u+1$ instead use
$(u+1,u+1)$, where both add. For $b'\le u<a$ interchange the roles.
At offset one all nonzero inner products are negative, so there is
no cancellation. Thus a minor within distance $D+2$ in each coordinate
has log cross ratio of magnitude at least $\alpha$.

All four entries are comparable with the original entry. Its minor
therefore has determinant of magnitude at least a constant times the
original entry squared, so its smaller singular value is at least a
constant times the original entry. Any rank-one approximation incurs
at least that squared error on the minor. Each matrix position is
used only $O_D(1)$ times. Sum and minimize the squared HS error over
rank-one approximations to obtain (2).

## Tensorization

Use the twelve schedules specified by $j-i\in\{-1,0,1\}$ and
$i\bmod4$, keeping both indices interior. For each schedule freeze
all heights except those in its pairs. This partitions rows and
columns separately into fibers. Each rectangular fiber block is a
constant times a tensor product of the local matrices above: the
stretch penalties have range two in heights and an interval comparison
uses endpoints at distance at most one. No term couples distinct
released pairs.

Under the squared entries normalized within a block, closeness events
of the released pairs are independent, with probabilities $p_i$.
Call the block good for its schedule if $\sum p_i\ge\eta N/24$.
By (2) its squared operator norm is at most
$e^{-c_D\eta N/24}$ times its squared HS norm (reduce $c_D$ if
needed). The matrix retaining just good blocks has squared operator
norm at most the sum of these squared block norms by Cauchy-Schwarz
on the two fiber indices. Thus it has exponentially small operator
norm since $p(\alpha,\beta)=0$.

Within bad blocks, the squared mass fraction with at least $\eta N/12$
actual close pairs in that schedule is exponentially small by the
independent Bernoulli Chernoff bound. Sum over blocks using again
$\|K_N\|_{\rm HS}^2=e^{o(N)}$ as an upper bound. Outside the union
of good blocks over all schedules, entries therefore have exponentially
small total squared mass: either the atypical-pair estimate applies
or some bad schedule has at least $\eta N/12$ close pairs. Entrywise
domination by the sum of the twelve good-block matrices and this
remainder proves (1).

## From (1) to the critical derivative

At any critical point satisfying (1), decrease $\beta$ slightly to
$\beta'>0$ retaining (1). The Gram bound for cross-block operator
norms is $\sqrt{\|K_N\|_{\rm op}\|K_{N'}\|_{\rm op}}$ by factoring
the Gram blocks. Hence the full kernel at $\beta'$ is bounded by
summable block norms and compact since each fixed block is HS.
The same holds at $\beta$. Moreover $t\le N(1+2b)\le3b^2$
by telescoping alternating stretches. Thus polynomial weights in
$t$ on either side at $\beta$ are absorbed entrywise by the
$\beta'$ kernel up to constants, yielding bounded operators.

The compact positive matrix $M$ has strictly positive entries, so
its spectral radius $\rho>0$ is a simple isolated eigenvalue with
strictly positive right and left eigenvectors $v,u$ (Perron-Jentzsch).
It must equal one. If larger, a finite compression has radius above
one by norm approximation and isolated spectral stability, impossible
at $F=0$ by a small length price. If smaller, it remains smaller
under a slight decrease in $\beta$ by norm continuity (use the slack
at $\beta'$ and $b$ weights). The endpoint $g$ stays square summable
there by the strict planar bound $\|T\|<1$ and continuity. The
unpriced series would converge below criticality, a contradiction.

Normalize $\langle u,v\rangle=1$ and put
$\pi(x)=u(x)v(x)$. Both $b,t$ have finite $\pi$-means by the
weighted operator bounds and $Mv=v$. At $\beta-\delta$ with length
price $C=k\delta$, the transfer matrix is
$$
 M_\delta=e^{\delta(b-kt)/2} M e^{\delta(b-kt)/2}.
$$
It has right norm derivative at zero given by the two linear terms:
Taylor's remainder on entries is bounded by a constant times
$\delta^2(1+t(x)+t(y))^2$ times the kernel with $\beta$ decreased
by $\delta$, uniformly absorbed by the slack. Simple eigenvalue
perturbation gives derivative $\pi(b)-k\pi(t)>0$ for
$k=\pi(b)/(2\pi(t))$. Thus for all sufficiently small $\delta>0$
a finite compression has radius above one and its positive endpoints
force divergence of the priced series. This gives
$F(\alpha,\beta_c-\delta)\ge k\delta$, proving the asserted strict
left derivative at the actual critical point.
