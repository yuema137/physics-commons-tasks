# An all-orders edge counting law for the two-flux Hofstadter chain

This is a partial result for [PC-90828](https://openrsi.foundation/openrsi-physics/commons/p/PC-090828/).
I use Xinyi Bai's [deterministic Theorem 5.2](https://github.com/wwwbxy123/physics-commons-solutions/blob/3ced5747be50c4f12a004311f71779f28821e8ea/pc-90828/PROOF.md)
from [PCR-7277](https://github.com/OpenRSI-Foundation/physics-commons/issues/7277),
not the two-sublattice large-deviation and interval argument in Section 6,
which the community record did not confirm. Even an edge interval by itself
would not specify how much density of states it carries.

## Result

Take $\alpha$ in $[.19414,.19430]\times[.45447,.45463]$,
$\omega=2\alpha\bmod 1$, with $\|j\omega\|_{\mathbb T^2,\infty}\ge 1/(5j)$
for every positive integer $j$, and assume $1,\omega_1,\omega_2$ rationally
independent. No dual Diophantine bound is needed. This includes Bai's
set of measure at least $2.53905\,10^{-8}$.
Use unit hopping and potential
$2\cos(2\pi(y_{s(m)}+m\alpha_{s(m)}))$, $s(m)=1$ on even sites and
$2$ on odd ones. Write $\mu$ for the density-of-states measure per site,
and $B$ for the top of the common spectrum. Translation by $2k$ adds
$k\omega$ to $y$. Thus minimality and norm continuity give the same
spectrum for all phases, including the original fibers and their shifted
swapped partners. The normalized Dirichlet counting measures converge weakly
to the average over Haar phase and the two site parities of the diagonal
spectral measures: use equidistribution on each polynomial moment, losing
only boundedly many boundary terms, then polynomial approximation on
$[-4,4]$. This also identifies the normalized measure for the original
model. Its support is the common spectrum by continuity of the diagonal
of every continuous function of the operator, covariance and positivity.
Phase translation by $(1/2,1/2)$ and alternating signs give reflection
symmetry of the measure.

For each fixed positive integer $p$,
$$
\mu((B-t,B])=\sum_{j=1}^p b_j t^j+O_p(t^{p+1}),\qquad
b_1=\frac{\pi}{\sqrt{\det A}}>0 .
$$
Here $A$ is the limit of the negative phase Hessians of the centered
finite-volume top eigenvalues at $x=(0,1/2)$, on Bai's scales.
Moreover every open spectral gap contained in $[B-t,B]$ has length
at most $C\exp(-c t^{-1/10})$ for small $t$. Both statements hold
at the lower edge by symmetry. We do not prove absence of smaller gaps,
absolute continuity, or the almost-everywhere interval assertion.

## Inputs and localization

Write $L=L_s$, $P=L_{s-1}$, $R=L_{s-2}$, with
$L_0=100,L_1=2000,L_{i+1}=2\lceil L_i^{1.35}/2\rceil$ for $i\ge1$.
Let $F_i(u)$ be the largest Dirichlet eigenvalue on $[-L_i,L_i]$
at phase $x+u$, and $B_i=F_i(0)$. Reflection makes $F_i$ even.
Here are precisely the inputs from Bai's Definition 5.1 and Theorem 5.2
at sufficiently large scales:

* Set $m_i=\lfloor1.05L_{i+1}+.55L_i\rfloor$,
  $\epsilon_i=1/(5\cdot2.01m_i)$, and
  $T_i=B_i-\delta_i$, $\delta_i=\nu_i\epsilon_i^2/16$ with
  $23.5\le\nu_i\le24$. At zero the first gap is at least
  $\delta_{i-1}/2\gtrsim L_i^{-2}$ and $-D^2F_i(0)\ge23.5 I$.
* Call $2k$ an $i$-peak if $\|y+k\omega-x\|_\infty<\epsilon_i$
  on the torus. A radius $L_i$ block with even center having no such
  peak within $1.1 L_i$ of its center has top below $T_i$ and inverse
  $(T_i-h)^{-1}_{ab}\le \exp(.05L_i^{.85}-.22|a-b|)$.

The latter entrywise bound persists on subintervals and at higher energies
by the nonnegative Neumann series after a common positive diagonal shift.
Distinct $i$-peaks are more than $2m_i$ sites apart by the simultaneous
bound. Also $B_i$ increases (non-strictly suffices) and $T_i$ increases
eventually by the scale ratios.

For a normalized eigenvector on any finite interval at energy $\lambda\ge T_i$,
each site $n$ at distance at least $L_i-2$ from every $i$-peak satisfies
$$
|\psi(n)|\le e^{-c L_i}
\bigl(|\psi(a-1)|+|\psi(b+1)|\bigr).
$$
Indeed if a peak is within $2L_i$, move the center from $n$ away from
it by $L_i/2$, rounding to an even site; otherwise take the nearest even
center. The block is good by separation. Intersect it with the finite
interval to get $[a,b]$, extending $\psi$ by zero. Each nonzero exterior
term acts through a boundary at distance at least $L_i/2-2$, so the
resolvent equation proves the estimate. Summed in squares over these
sites the bound is $O(e^{-c' L_i})$, since each nonzero exterior index
is used at most $O(L_i)$ times. Constants in exponential errors may
decrease below.

Apply this first at $s$, then inside each radius $L$ peak neighborhood
at $s-1$, then inside radius $P$ at $s-2$. The central peak persists,
and no other peak at the next finer step can interfere: for example
$2m_{s-1}>L+2P+4$ eventually, and likewise one step down.
Thus for $\lambda\ge T_s$ all but $O(e^{-cR})$ squared mass is inside
the disjoint radius $R$ boxes about $s$-peaks. The same error bounds
the sum of squared residuals of the restrictions at energy $\lambda$
on those boxes intersected with the finite interval: the exterior sites
at distance $R+1$ satisfy the last estimate. This argument also works
on a single centered radius $L$ interval with phase $x+u$,
$\|u\|_\infty<\epsilon_s$, where the central peak is the only relevant one.

## Stabilization of the phase jets

On $\|u\|_\infty\le L^{-4}$ we have $F_s(u)\ge T_s$ by the
$4\pi$ Lipschitz bound. Restricting its eigenvector as above gives
$$
0\le F_s(u)-F_{s-2}(u)\le C e^{-cR}.
$$
The lower bound is domain monotonicity; the upper follows from distance
to the smaller spectrum and retained norm. The same holds with $s-1$
instead of $s-2$ by squeezing. In particular $B_*=\lim B_i$ differs
from $B_s$ by $O(e^{-cR})$ by summation.

For every fixed order $k$, the derivatives at zero of $F_s$ converge
with error $O_k(e^{-c_kR})$. Indeed the first gap and the dimension-free
operator norm bound $O(\|u\|)$ on complex perturbations give a simple
holomorphic branch on a polydisk of radius $cL^{-2}$ by a resolvent
circle of radius one third of the gap. It is bounded by 5, so derivatives
of order $k+1$ on the half disk are $O_k(L^{2k+2})$, also for $F_{s-1}$.
For $k\ge1$ use mixed forward differences of mesh
$h=\exp(-cR/(2k+2))$ in the preceding real comparison:
the difference of derivatives is $O_k(h^{-k}e^{-cR}+hL^{2k+2})$.
Sum over consecutive scales. In particular $A\ge23.5I$.

## Counting, not just approximate spectrum

Choose $s$ largest with $4t\le\delta_s$. Then
$L^{-2(1.35)^2}\lesssim t\lesssim L^{-2.70}$, so
$R\gtrsim t^{-1/(2(1.35)^4)}\gtrsim t^{-1/10}$.
Write $f=F_{s-2}$, $U=\{\|u\|_\infty<\epsilon_s\}$.
Throughout $U$, $R^2\epsilon_s=o(1)$ since $2/(1.35)^2<1.35$.
Consequently the second level of the radius $R$ box is below
$B_*-cR^{-2}$ by Weyl's inequality. Also $f$ converges in Hessian
uniformly on $U$ to $-A$ (that is, $D^2 f\to -A$).
More generally it has uniformly bounded derivatives of each fixed order
there: expand about zero through degree $d$ using the bounded jets, with
remainder for the derivative of order $k\le d$ bounded by
$C_d R^{2(d+1)}\epsilon_s^{d+1-k}=o(1)$ for sufficiently large fixed $d$,
by the same complex disk estimate at scale $R$.

For $q$ within $t/2$ of $B_*-t$, put
$V(q)=|\{u\in U:f(u)>q\}|$ (Haar area).
For $\eta=e^{-c_0R}$ with $c_0$ sufficiently small we have
$$
\tfrac12 V(q)\ \le\ \mu((q,\infty))\
\le\ \tfrac12 V(q-\eta)+O(e^{-c_0 R}).
$$
First work in a long finite interval. For the lower bound use the top
vectors on all complete selected boxes with $f>q$; their supports
are separated by more than one bond. For the upper bound, each normalized
eigenvector above $q\ge T_s$ has squared mass $1-O(e^{-c_0 R})$
in the direct sum of box spectral subspaces above $q-\eta$:
use the squared residual estimate divided by $\eta^2$ and the discarded
mass estimate. Bessel's inequality bounds the number of such vectors
times this fraction by the sum of the ranks. Each complete box contributes
at most one, precisely when $f>q-\eta$; the at most two truncated boxes
cost $O(R)$ dimensions. Divide by length and use equidistribution at
even sites, giving the factor $1/2$. Level sets have area zero by strict
concavity; take the weak limit first at continuity points, then approach
from above. The identical upper argument for fixed $q>B_*$ gives zero
in the limit $s\to\infty$ since $f\le f(0)\le B_*$, while $B\ge B_*$
by trial vectors. Hence $B=B_*$.

Finally along every unit direction $v$ the loss
$f(0)-f(rv)$ is an even function with quadratic coefficient
$a(v)=v^T(-D^2 f(0))v/2$. Its radial derivative lies between $20r$
and $Cr$ for large $s$. The relevant contours are strictly inside $U$
since the loss on its boundary is at least $10\epsilon_s^2$.
Polar integration therefore bounds $V(q)-V(q')$ above and below by
positive constants times $q'-q$ for $q<q'$ in the indicated range.
The counting sandwich implies every gap there has length $O(e^{-c_0R})$.
Applying this at each depth up to $t$ (or at the midpoint of any proposed
gap, using its central half) proves the stated gap bound.

Expand the radial loss through order $2p$ with uniform $O_p(r^{2p+2})$
remainder. Invert the polynomial in $r^2$ to order $p$ at zero:
the linear coefficient is bounded away from zero, and the radial derivative
bound gives an $O_p(t^{p+1})$ error in squared radius. All coefficients
can be replaced by their limiting jets with exponentially small errors,
as can the depth $f(0)-(B-t)$ by $t$. Integrating half the squared radius
over angle and multiplying by the site factor $1/2$ proves the expansion.
The leading term is half the area of $u^TAu<2t$, as claimed.
