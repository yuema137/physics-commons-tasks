# A two-sided spin-wave estimate for the cubic quantum antiferromagnet

Partial result for [PC-90738, Milestone 2](https://github.com/OpenRSI-Foundation/physics-commons/issues/5735).
Use the question's even tori, nearest-neighbor exchange one, zero field
and zero twist. Write $t=\beta S$, $d\nu=dk/(2\pi)^3$ on the Brillouin
torus, $\gamma(k)=\sum_{j=1}^3\cos k_j/3$, and
$\omega(k)=6\sqrt{1-\gamma(k)^2}$. Put
$$
 g_t(x)=x/2+t^{-1}\log(1-e^{-tx}),\qquad g_\infty(x)=x/2 .
$$

**Theorem.** Uniformly in $1\le t\le\infty$ as $S\to\infty$,
$$
 \frac{f(S,t/S)+3S(S+1)}S
 =\int g_t(\omega)\,d\nu+O(S^{-1/4}\log^2 S),                 \tag{1}
$$
where the infinite endpoint denotes $e_0(S,0)$. In particular for
**every $0<\alpha<\delta<1/16$**,
$$
 \lim_{S\to\infty}\sup_{S^{\alpha-1}\le\beta\le S^{\delta-1}}
 \left|\beta^4 S^3(f(S,\beta)-e_0(S,0))
             +\frac{\pi^2}{45(2\sqrt3)^3}\right|=0.            \tag{2}
$$
This is an exact coefficient in a growing long-wavelength window,
not the full Milestone 2, whose upper endpoint in $\beta$ is 1.
It does not settle the fixed-spin limits or identify a velocity from
the field and twist derivatives.

[Bai, 6363](https://github.com/OpenRSI-Foundation/physics-commons/issues/6363)
gives a one-sided $f-e_0\le-10^{-36}S/t^4$ for $t\ge1$ and bounds
on the responses. Here the two sides match including the leading
constant in (2), but not uniformly up to arbitrarily large $t$.
For context see the ferromagnet box and boson methods of
[Correggi, Giuliani and Seiringer](https://arxiv.org/abs/1312.7873).
The antiferromagnetic difficulties here are the order-$S$ vacuum
energy, pairing instead of hopping, and the unrestricted orientation
in a free box. We pin just one spin by a trace inequality and use
three-dimensional resistance and an occupation-space partition to
control the rest.

## Normalization and harmonic comparison

Work throughout with the positive dimensionless bonds
$$
 Q_{ij}=\frac{(\mathbf S_i+\mathbf S_j)^2}{2S}
       =S+1+\mathbf S_i\cdot\mathbf S_j/S .
$$
The free energy per site for their sum at inverse temperature $t$ is
the left side of (1). Write $\mathcal F_t(A)=-t^{-1}\log\operatorname{Tr}
e^{-tA}$ for **total** free energy. Constants below are uniform in
$t\ge1$; it suffices to prove the bounds for finite $t$ and pass to
the limit.

Rotate one sublattice by $\pi$ about axis 2. In each local spin basis
use the number $i=S-S^3$ in the rotated frame (in the next formulas
$i,j$ denote occupations). The exact bond has diagonal
$i+j+1-ij/S$, and the matrix element to $(i+1,j+1)$ is
$$
 -\sqrt{(i+1)(j+1)}\sqrt{(1-i/(2S))(1-j/(2S))}.
$$
The reverse and these are the only off-diagonals. The harmonic bond
on full oscillator space is
$$
 Q^0_{xy}=n_x+n_y+1-a_xa_y-a_x^\dagger a_y^\dagger
 =[(q_x-q_y)^2+(p_x+p_y)^2]/2,
$$
with $[q_x,p_y]=i\delta_{xy}$. Its periodic sum has coordinate and
momentum matrices $6I-\mathrm{Adj}$ and $6I+\mathrm{Adj}$,
so the oscillator frequencies are $\omega(k)$, one per momentum.

For occupation cutoff $D<S$, on vectors supported on $i,j\le D$,
$$
                 Q\ \ge\ (1-D/S)Q^0-D/(2S).                  \tag{3}
$$
Indeed multiply the difference $Q-(1-D/S)Q^0$ by $S$. Its diagonal
is $D(i+j+1)-ij$; the forward off-diagonal magnitude is
$(D-w_{ij})\sqrt{(i+1)(j+1)}$ with
$w_{ij}=S-\sqrt{(S-i/2)(S-j/2)}\in[(i+j)/4,D]$.
For the reverse use $w_{i-1,j-1}$ when both indices are positive.
The sum of the two square roots is at most $i+j+1$ by AM-GM.
The subtracted $w$ terms together are at least
$(i+j-1)\sqrt{ij}/2\ge ij-D/2$ (also valid on the axes).
Missing entries at the cutoff only reduce the off-diagonal sum.
Row diagonal dominance proves (3). The cancellation of the diagonal
quartic term here avoids an error of order $D^2/S$.

## Lower bound: one pinned site

Tile a periodic torus by even cubes of side $\ell\ge4$, volume
$M=\ell^3$, taking multiples of $\ell$ in the thermodynamic limit.
Drop crossing bonds by positivity. In each open cube use a coherent
state upper symbol at a corner $o$ on the unrotated sublattice.
With normalized sphere measure, the resolution of identity has factor
$2S+1$ and the upper symbol of $\mathbf S_o$ is $(S+1)\mathbf u$
(by rotation covariance and the trace against $S_o^3$).
Consequently the box partition function is at most $2S+1$ times
the partition function on the remaining sites with $\mathbf u=\hat z$:
apply scalar Jensen to each eigenvector of the original operator
using the resolution and spectral measures of the symbol, then sum.
All directions give unitarily equivalent symbols. Each incident bond
becomes $(1+1/S)n_y$ in rotated coordinates. Denote the resulting
positive operator by $A$. The entropy cost per cube is at most
$t^{-1}\log(2S+1)$.

For each remaining site $x$ one has the form inequality
$$
                         n_x\le C(A+1).                       \tag{4}
$$
Indeed in original coordinates set $V_x=(-1)^{|x-o|_1}\mathbf S_x$
and $V_o=S\hat z$. The scalar graph inequality
$|v_x-v_o|^2\le C\sum_{ij\ {\rm edges}}|v_i-v_j|^2$ has a uniform
constant in a three-dimensional free cube. The normalized product
cosine eigenfunctions of the graph Laplacian are bounded by
$2^{3/2}/\sqrt M$ (one-dimensional modes proportional to
$\cos(\pi j(r+1/2)/\ell)$, $0\le j,r<\ell$), and the nonzero
eigenvalues are at least $c|j|^2/\ell^2$. Cauchy-Schwarz gives the
claim since $\ell^2 M^{-1}\sum_{0<|j|\le2\ell}|j|^{-2}=O(1)$.
Apply it to each component acting on a vector. The left squared
length divided by $2S$ is $n_x+1/2$ and an edge on the right
contributes either $Q_{ij}$ or $n_y+1/2$ at the pin. This proves (4).

## Simultaneous occupation localization

Take $K=\lceil M\log^2 S\rceil$, $D=2K<S$ for the scales below.
Choose a Lipschitz angle $\phi(n)$ equal to zero through $K$ and
$\pi/2$ from $2K$ onwards, linear between. In a fixed ordering
of the sites define diagonal functions
$$
 F_0=\prod_j\cos\phi(n_j),\qquad
 F_i=\sin\phi(n_i)\prod_{j<i}\cos\phi(n_j).
$$
They form a sum-of-squares partition of unity. Changing one occupation
by one changes the vector $F$ in Euclidean norm by at most $\pi/(2K)$:
the affected tail is a common prefactor times a sine and a cosine
times a unit vector. Thus each bond move changes $F$ by at most
$\pi/K$. A nonzero change requires at least one changed occupation
in $[K-1,2K+1]$, so its matrix element is at most $C\sqrt{KS}$
even if the other occupation is large. By bounding absolute row sums
of the error, using $1-F(n)\cdot F(n')=|F(n)-F(n')|^2/2$,
$$
 \left\|A-\sum_i F_i A F_i\right\|
                  \le C M\sqrt S/K^{3/2}.                     \tag{5}
$$
The index here includes zero. Each $i>0$ piece lives on $n_i\ge K$,
so by (4) its compressed energy is at least $cK-1$. We use (4)
separately, not a noncommutative maximum inequality.

Let $B$ be the harmonic operator on the other $M-1$ sites with
ordinary internal harmonic bonds and $n_y$ at each edge to the pin.
It has strictly positive oscillator frequencies, as verified below.
On the low piece (3) gives
$A\ge(1-D/S)B-CMD/S$. The map $\psi\mapsto(F_i\psi)_i$ is an
isometry into the sum of the support subspaces. By (5) and min-max,
the partition function of $A$, apart from the factor
$\exp(tCM\sqrt S/K^{3/2})$, is bounded by
$$
 e^{tCMD/S}\operatorname{Tr}e^{-t(1-D/S)B}
       + M(2S+1)^M e^{-t(cK-1)} .
$$
Indeed the full harmonic trace bounds its low-subspace compression
trace by min-max. The first term is at least $e^{-3tM}$ by the
oscillator vacuum; the second is smaller for large $S$, uniformly
for $t\ge1$. Also the vacuum has $B$ energy at most $3M$.
Concavity of $\mathcal F_t(\lambda B)$ in $\lambda$ bounds its loss
between $1-D/S$ and 1 by $O(MD/S)$: the derivative at $1-D/S$
is the oscillator thermal energy of $B$, at most $3M+2M/t$ for
$D/S\le1/2$, by the Bose formula. Hence the thermodynamic shifted
free energy per site is bounded below by
$$
 \mathcal F_t(B)/M-
 O\left(D/S+\sqrt S/K^{3/2}+\log(2S+1)/M\right).              \tag{6}
$$

## Pinned oscillator trace versus the bulk

In $B$ the coordinate matrix is the principal minor $D_o$ of the
free graph Laplacian deleting the pin; the momentum matrix is its
conjugate by the staggered signs. There is also a constant
$-\deg(o)/2$ from the pinned number operators. Both matrices have
spectra in $[c/M,12]$ by the graph estimate above, summing over $x$
with value zero at the pin. The frequencies are the singular values
of the product of their positive square roots, so lie in that same
interval. This follows by the canonical rescaling reducing the momentum
matrix to identity and orthogonally diagonalizing the remaining form.

Adjoin a decoupled unit oscillator at the pin. Compared with the
periodic matrices the two matrices now differ in rank $O(\ell^2)$
from boundary and pin changes. To see the consequence for frequency
counts, for positive coordinate and momentum matrices $U,V$ count
negative eigenvalues of
$$
                 \begin{pmatrix} U&xI\\ xI&V\end{pmatrix}.
$$
For $x>0$ the Schur complement and congruence by $V^{1/2}$ give
the number of frequencies strictly below $x$. The same is true on
the periodic side by simultaneous diagonalization, including both
zeros. Thus the two counting functions differ by $O(\ell^2)$
uniformly by rank interlacing. Clip frequencies below $\epsilon=c'/M$
to $\epsilon$ with small fixed $c'$. Only the periodic zeros need
clipping. Since $g_t$ is increasing with variation $O(1+\log M)$
on $[\epsilon,12]$ uniformly for $t\ge1$, the normalized trace
difference is $O((1+\log M)/\ell)$, including the bounded constant
and extra oscillator.

The clipped periodic sum differs from the continuum integral by
$O((1+\log\ell)/\ell)$. Indeed $\omega$ is Lipschitz, comparable to
distance to its two zeros there, and $g_t'(x)\le1/2+1/x$.
On mesh cubes away from the zeros the oscillation is at most
$C\ell^{-1}(1+1/\mathrm{dist})$, summable with normalized volume;
the bounded number of adjacent cubes costs $O((1+\log M)/M)$ by
log integrability. Taking $\ell$ even comparable to $S^{1/4}$,
(6) gives the lower side of (1), since $K\asymp S^{3/4}\log^2 S$.

## Upper bound: local truncation of a massive Gaussian state

On an even periodic torus add $\epsilon I$ to both harmonic matrices
with $0<\epsilon\le1$ (now a mass regulator independent of box size).
Use the oscillator Gibbs state at $t$ and take volume to infinity
before sending $\epsilon$ to zero. All fixed one-site number moments
are bounded uniformly in this order of limits for $t\ge1$. Indeed
with $u=6(1-\gamma)+\epsilon$, $v=6(1+\gamma)+\epsilon$, the
coordinate variance is the momentum average of
$\tfrac12\sqrt{v/u}\coth(t\sqrt{uv}/2)\le C(1+1/u)$, and likewise
with $u,v$ exchanged. The continuum bounds are integrable in three
dimensions; Wick's formula gives the moments. In estimates below
one may first take the torus sufficiently large for each regulator.

At each site embed the oscillator isometrically into a spin and an
environment: $|n\rangle\mapsto |n\rangle|0\rangle$ for $n\le2S$
and $|0\rangle|n\rangle$ otherwise. Trace out all environments.
By subadditivity the entropy loss per site is at most the single
environment entropy, $O(S^{-2}\log S)$: its mean number is at most
$\langle n^3\rangle/(2S)^2$, and the geometric distribution maximizes
entropy at fixed mean.

The shifted spin energy per bond of this trial state differs from
the original massless harmonic expectation by $O(1/S)$. In detail,
on both occupations $\le2S$ the diagonal difference is $-ij/S$
and the forward coefficient difference is bounded by
$(i+j)\sqrt{(i+1)(j+1)}/(2S)$, using
$1-\sqrt{(1-x)(1-y)}\le x+y$. Absolute off-diagonal density
entries are bounded by half the sum of the corresponding populations,
so the contribution is bounded by $C\langle(1+i+j)^2\rangle/S$.
The spin pullback does not connect this sector to overflow, and
on overflow its norm is $O(S)$, times probability $O(S^{-2})$.
All omitted harmonic entries have row or neighboring occupation sum
at least $2S-2$ and size $O(1+i+j)$ with bounded row degree; the
same second moment estimate applies. The uniform massless comparison
follows. The added regulator is positive, so the Gibbs variational
principle gives an upper bound by the massive harmonic free energy
per site plus $O(1/S)$. Its thermodynamic integral converges to the
right-hand integral of (1) by monotonicity and log integrability.

## Subtracting the vacuum

Subtract (1) at infinity from (1) at $t$ and multiply by $t^4$.
The error is $O(t^4 S^{-1/4}\log^2 S)$, uniformly vanishing in (2).
The remaining expression is $t^3\int\log(1-e^{-t\omega})d\nu$.
Near each of $0,(\pi,\pi,\pi)$, $\omega=2\sqrt3\,|k-k_*|+
O(|k-k_*|^3)$ in torus coordinates. Rescale by $t$ and use the
integrable majorant $-\log(1-e^{-c|q|})$ around each zero; the
complement is exponentially small. The two integrals give
$-\pi^2/[45(2\sqrt3)^3]$, proving (2).
