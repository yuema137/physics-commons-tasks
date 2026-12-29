# The slow-trap coefficient as a convergent height pressure

For [PC-91051](https://github.com/OpenRSI-Foundation/physics-commons/issues/9229).
We use the homogeneous reduction of [Zhang and Cui, Sections 1--5](https://github.com/DelicateNorman/slow-trap-survival/blob/34d3d1d3b45d8aeb44900f39fe4a01ba2b4f1d67/proof.tex)
as input, not a static-trap approximation. [The earlier partial result](https://github.com/OpenRSI-Foundation/physics-commons/issues/10378)
([fixed proof](https://github.com/fykuang02/open-problem/blob/34fc8ed90f12afde5feca90421367adfb9ac7a6c/problems/PC-91051/README.md))
gives differing Airy and continuous-box bounds. Here the two comparisons
use the same pressure in the small-mesh limit. In particular the walls
are integrated over, not optimized as a single deterministic trial.

## Formula

Let $R$ be two independent BES(3) paths from zero on the two half-lines.
For mesh $0<h<1/2$ use cells $I_i=[ih,(i+1)h]$, and put
$$
 r_j(s)=\inf_{u\in I_j}R(u-s),\quad
 H_n(y)=\sum_{i=0}^{n-1}\int_{I_i}
 \mathbb E_R\max_{0\le j<n}\{y_j-y_i-r_j(s)\}\,ds .
$$
The own-cell term is zero. Define
$$
 P(h)=\limsup_{n\to\infty}\frac1n\log
 \int_{y_0=0} e^{-H_n(y)}\,dy_1\cdots dy_{n-1}.
$$
Below we show the limsup is a limit and give a stationary variational
formula. With the $A,d$ of the question, the answer is
$$
 \boxed{\displaystyle
 \lim_{\varepsilon\downarrow0}\frac{Ad-F(\varepsilon)}{\varepsilon^{2/3}}
 =2A\lim_{h\downarrow0}\frac{\log h+P(h)}h .}
 \tag{1}
$$
Both limits exist and are finite. More precisely the quantity on the
right before the mesh limit is a lower bound on the lower limiting
coefficient, and the upper limiting coefficient exceeds this bound by
at most $C A(h+\sqrt{h\log(2/h)})$. No numerical extremization is needed.

## 1. Removing a height cutoff

For fixed $h$ write $P_M^-,P_M^+$ for the liminf and limsup of the
same normalized log integral with **all** $n$ coordinates integrated
in $[-M,M]$. We claim
$$
 P(h)=\sup_M P_M^-=\sup_M P_M^+
 =\sup_\nu\{\mathfrak s(\nu)-e(\nu)\}.                       \tag{2}
$$
Here $\nu$ ranges over stationary laws of real increments
$Y_{i+1}-Y_i$, $i\in\mathbb Z$, $Y_0=0$, with finite first absolute
moment. $\mathfrak s$ is the differential entropy rate of the increments
(singular laws have entropy minus infinity), and $e$ is the expected
cell-zero summand with the maximum extended to a supremum over all
integer indices. Infinite energy gives value minus infinity.
Constants in this section may depend on $h$.

First, subtracting the initial height bounds the cutoff integral by
$2M$ times the pinned integral. The pinned integral is at least
$e^{-hn}$ by taking remaining heights in $[0,1]$. Also
$$
 H_n\ge (h/2)\sum_{i=0}^{n-2}|y_{i+1}-y_i|-C_h n.
$$
Indeed take the average of the positive parts from the two neighbors
(missing terms zero), using the finite expected local Bessel maximum.
This gives a finite upper pressure. Under the pinned Gibbs density the
expected energy is at most $n-1$: $H_n$ is convex, nonnegative and
zero at the origin, so the integral at multiplier $0<a<1$ is at most
$a^{-(n-1)}$ times the integral at one by dilation. Differentiate at one.
Thus the mean absolute increment averaged over positions is bounded.

Here are details of the variational upper bound to handle possible
escape of first moments. Pass to a limsup subsequence of the pinned
integrals. Translate the increment vector to a uniformly random root,
extending by zeros off its interval. Tightness on each finite window
and a diagonal subsequence give a stationary limit $\nu$ of finite
first moment. The liminf of mean energy per cell is at least $e(\nu)$:
restrict to a fixed neighborhood of the root, truncate the nonnegative
cost, discard boundary roots, then increase both cutoffs. The finite
neighborhood functional is continuous by the Lipschitz maximum bound.

For entropy, compare the $n-1$ increments to independent variables of
density $f_a(x)=(a/2)e^{-a|x|}$, $a>0$. The liminf of relative entropy
per site is at least $D(\nu_{[1,k]}\Vert f_a^{\otimes k})/k$ for each
$k$: partition into disjoint $k$-blocks, drop end pieces, average the
$k$ offsets, use convexity on the full blocks and lower semicontinuity.
The law averaged over full blocks has the same local limit as the
random root. Since the change to increments has Jacobian one, ordinary
entropy per site has limsup at most
$$
 \log(2/a)+a C_h-D(\nu_{[1,k]}\Vert f_a^{\otimes k})/k
 \le \mathfrak s_k(\nu)/k+a C_h ,
$$
where $\mathfrak s_k$ is block entropy. Let $a\downarrow0$, then take
the infimum over $k$ (entropy subadditivity). Log integral equals
entropy minus mean energy, proving $P(h)\le\sup_\nu(\mathfrak s-e)$.

### A sub-quarter-power estimate

For any such stationary increment law of finite energy,
$$
 \frac1n\sum_{j=1}^n\mathbb E|Y_j|=o(n^{1/4}).              \tag{3}
$$
To see this take $s$ uniform in $I_0$, independent of $Y,R$, and let
$Z=\sup_j(Y_j-r_j(s))$. Then $\mathbb E Z=e(\nu)/h<\infty$.
For $n\le j<2n$, $n$ large, and $1\le u\le\sqrt n$, condition on
$Y,s$. For the subset of indices with $Y_j>2u$ let $f$ be its
fraction among these $n$ indices. The chance that at least one of
their left endpoint radii $R(jh-s)$ is at most $u$ is at least
$c_h f u/\sqrt n$. Indeed the mean hit count is at least
$c_h fn u^3/n^{3/2}$ by the three-dimensional Gaussian density.
Given a hit, the conditional probability of another $k$ steps later
is bounded by $\min(1,C_h u^3 k^{-3/2})$ by the transition density
of the underlying Brownian motion. The sum over $k$ is $O_h(u^2)$.
The second moment bound and Cauchy-Schwarz give the stated probability,
also for an arbitrary sparse subset. Hence
$$
 n^{-1}\sum_{j=n}^{2n-1}\Pr(Y_j>2u)
 \le C_h\sqrt n\,\Pr(Z>u)/u.
$$
For $u\ge\sqrt n$ the left side is at most $C_h\Pr(Z>u)$ by testing
one index at a time. Integrating from $\eta n^{1/4}$ to $\sqrt n$
costs at most $C_h n^{1/4}\mathbb E[(Z-\eta n^{1/4})_+]/\eta$,
and the remaining upper tail costs $o(1)$. Let $\eta\downarrow0$.
Negative indices obey the same estimates, and $Y_{-j}$ has the law
of $-Y_j$ by stationary increments. Summing dyadic shells proves (3).

### Soft confinement and concatenation

Choose $M_n\to\infty$ with $M_n=o(n^{1/4})$ but dominating the left
side of (3) by a diverging factor. Transform a length-$n$ sample by
$y_i=M_n\tanh(Y_i/M_n)+U$, with an independent uniform $U$ on
$[0,1]$. Its entropy is at least
$\mathfrak s_{n-1}(\nu)-2\sum_{i<n}\mathbb E|Y_i|/M_n$
by the triangular change of variables starting at $y_0=U$.
The internal energy cannot increase: the map is increasing and
1-Lipschitz, and only positive differences can contribute. Its mean
is therefore at most $ne(\nu)$.

Concatenate independent blocks of this law, now with $n$ fixed. All
heights are bounded by $M=M_n+1$. For a point at distance $r$ from
the nearer end of its block, the excess over the internal cost is at
most $2M\Pr(\inf_{|u|\ge r}R(u)\le2M)\le C M^2/\sqrt r$ by radial
hitting probability and $\mathbb E[1/R(r)]=\sqrt{2/(\pi r)}$.
This costs $O_h(M^2\sqrt n)=o(n)$ per block. A final incomplete block
can use independent uniform heights on $[0,1]$, at bounded cost for
fixed $n$. The entropy lower bound on log integral (Jensen applied
with this trial density) proves $\sup_M P_M^-\ge\mathfrak s-e$ by
first taking total length to infinity and then $n\to\infty$.
This proves (2), including convergence of the pinned pressure since
its liminf dominates every $P_M^-$.

## 2. Brownian block extrema

Put $\delta=\varepsilon^{2/3}$, $\tau=h/\delta$, $w=\pi^{2/3}$,
$\lambda(l)=\pi^2/(2l^2)$. Then $w+\lambda(w)=d$, $\lambda'(w)=-1$.
On a time block of length $\tau$ write the two extrema as
$$
 \max X=w/2+\delta y,\qquad -\min X=w/2+\delta z,\qquad
 l=w+\delta(y+z)>0 .
$$
Let $K_{y,z}$ be the joint density kernel in $dy\,dz$ and terminal
position, as a function of starting position. It is $\delta^2$
times the mixed derivative in the two outward wall coordinates of
the killed heat kernel on this interval. This follows by taking
rectangular differences of the survival kernel; the kernel vanishes
at either endpoint, as does its derivative in the opposite wall
there, so there are no boundary atoms. Extrema almost surely differ
from both endpoint values. Set $K=0$ for invalid intervals and put
$$
 Q_{y,z}=e^{\tau(\lambda(w)-(l-w))}K_{y,z}.
$$
At fixed mesh as $\delta\downarrow0$ we need
$$
 \sup_{y,z}\|Q_{y,z}\|_{2\to2}\le h^2(1+o(1)),\qquad
 Q_{y,z}\to h^2\varphi_w\otimes\varphi_w
 \quad\text{on compact height sets},                       \tag{4}
$$
where $\varphi_w$ is the normalized positive ground sine on the
centered interval. The latter convergence holds uniformly for kernel
arguments in any closed interior subinterval.

For detail, with left endpoint $a$, expand the kernel before
differentiating as
$\sum_{k\ge1} e^{-\tau k^2\lambda(l)}\varphi_k(x)\varphi_k(x')$,
$\varphi_k(x)=\sqrt{2/l}\sin(k\pi(x-a)/l)$ on the interval.
For interior arguments, derivatives of order $j\le2$ of the product
of sines including normalization are bounded by $C k^j l^{-1-j}$.
Thus with $u=\tau/l^2$, the supremum kernel bound multiplied by $l$
for the normalized mixed derivative is at most
$$
 C\delta^2 l^{-2}e^{\tau(d-l)}
 \sum_{k\ge1} (k^2+k^3u+k^4u^2)e^{-\pi^2 k^2 u/2}.
 \tag{5}
$$
For $u\ge1$ the sum is $O((1+u)^2 e^{-\pi^2u/2})$; for $u<1$ it is
$O(u^{-3/2})$ by integral comparison. Hence outside any fixed
neighborhood of $w$ the bound vanishes uniformly: $l+\lambda(l)-d$
is strictly positive away from $w$ and grows like $l^{-2}$ at zero,
and for $l>\sqrt\tau$ the exponential in (5) beats the polynomial.
Near $w$ the leading rank-one term has operator norm
$$
 h^2\lambda'(l)^2 e^{-\tau(l+\lambda(l)-d)};
$$
the other differentiated terms for $k=1$ are $O_h(\delta)$ in
operator norm and higher modes are exponentially small. Shrinking
the neighborhood proves (4), with the compact assertion following
from $\tau(l+\lambda(l)-d)=O_h(\delta)$ there. Also at each fixed
$h,\delta$ the bound (5), denoted by $B(l)$, decays exponentially
at infinity and faster than any power at zero. In particular the
initial row $Q_{y,z}(0,\cdot)$ has norm bounded by $B(l)/\sqrt l$
and vanishes unless the interval contains zero, and
$\|Q_{y,z}{\bf1}\|_2\le\sqrt l B(l)$.

## 3. Mesh comparison and the order of limits

Use the homogeneous partition function $Z_\varepsilon(T)$ of the
cited reduction: its exponent is minus the time integral of
$\mathbb E_R\sum_{\pm}\sup_{0\le t\le T}(\pm X_t-\varepsilon R(t-s))$.
The centering terms $\mp X_s$ cancel. Its negative log rate is
$c_\varepsilon=F(\varepsilon)/A$. Take $T=n\tau$ and rescale time
by $\delta$. The Bessel penalty becomes $\delta R$ in law. In cell
$i$ use the two wall heights $y_i,z_i$ above.

For a single wall, after subtracting the own-cell extremum, the
integrated cost in scaled units is at most $H_n(y)$, by using cell
infima of $R$. It is at least
$$
 H_n^{(1+\alpha)}(y)-nh\,b(h,\alpha),
 \qquad b(h,\alpha)\le C\sqrt{h\log(2/\alpha)},\quad 0<\alpha<1 ,
 \tag{6}
$$
where the superscript multiplies every $r_j$ by that factor. Indeed
test the time of each cell extremum. At each source time the error
is bounded in expectation by the positive part of the supremum over
cells of $\operatorname{osc}_{I_j}R(\cdot-s)-\alpha r_j(s)$.
For clarity, scale to unit mesh. In a cell at distance $k\ge1$ from
the origin on either side use the radius $r$ at the near endpoint
and the independent maximum Brownian displacement $D$ in the cell.
The error there is at most $3D-\alpha r$, and
$\Pr(r\le x)\le Cx^3 k^{-3/2}$. Thus for $u\ge1$ the union tail
is at most $C\alpha^{-3} e^{-cu^2}$ by conditioning on $D$ and
summing $k^{-3/2}$; the bounded number of cells near zero use the
Gaussian maximum tail directly. Integrating the minimum of this
bound and one gives (6), uniformly in source location and horizon.

The own-cell extrema contribute $\tau\sum_i l_i$ to the total cost.
Consequently multiplying $Z_\varepsilon(T)$ by $e^{dT}$ gives the
following brackets by the Markov property. In both integrals use
Lebesgue measure in all heights and the nonnegative factor
$(Q_{y_0,z_0}\cdots Q_{y_{n-1},z_{n-1}}{\bf1})(0)$.
For the lower bound multiply by $e^{-H_n(y)-H_n(z)}$; for the upper
bound multiply by
$e^{2nh b(h,\alpha)-H_n^{(1+\alpha)}(y)-H_n^{(1+\alpha)}(z)}$.

For the lower bound restrict heights to $[-M,M]$ and all intermediate
and final positions to a closed interval strictly inside the optimal
box containing zero in its interior. By (4) each kernel dominates
$(1-o(1))h^2\varphi_w(x)\varphi_w(x')$ there. The position integral
costs the log of the retained ground-state mass per step, up to
endpoint factors. First send $n\to\infty$ at fixed $\delta,h,M$,
then $\delta\downarrow0$, expand the interior interval and use (2).
This gives
$$
 \liminf_{\delta\downarrow0}(d-c_\varepsilon)/\delta
 \ge 2(\log h+P(h))/h .                                    \tag{7}
$$

For the upper bound use the operator norms (4) on all internal blocks.
The last block applied to one has uniformly bounded norm at fixed
$h,\delta$ by (5). The first row norm is integrable over the two
initial heights: at width $l$ the admissible left endpoints have
length $l$, with Jacobian $\delta^{-2}$ in the change to width and
left endpoint. After these estimates drop all subsequent interval
constraints. Subtract the two initial heights separately, pinning
both fields. For $c=1+\alpha$ the pinned integral with $H_n^{(c)}$
is at most $c^{n-1}$ times the original by $y=c y'$,
$H_n^{(c)}(c y')=cH_n(y')\ge H_n(y')$. Thus taking $n\to\infty$
first, then $\delta\downarrow0$, gives
$$
 \limsup_{\delta\downarrow0}(d-c_\varepsilon)/\delta
 \le 2(\log h+P(h))/h+2\log(1+\alpha)/h+2b(h,\alpha).
$$
The rate conversion in both bounds is $T\delta=nh$. For each fixed
mesh these are finite brackets by Section 1. Set $\alpha=h^2$ and
send $h\downarrow0$. The brackets coalesce, proving (1) and the
claimed mesh convergence without any joint choice of observation
time and trap speed.
