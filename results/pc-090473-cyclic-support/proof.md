# PC-90473 — The full random-support range on every cyclic grid

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090473/)
and [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/3706).
This is a partial answer to [Zhang and Zhang, §6.2](https://arxiv.org/abs/2611.40405).
[Titov, submission 4240](https://github.com/OpenRSI-Foundation/physics-commons/issues/4240)
reached fixed density caps below the root of $(1-p)^4=p^3$ on general
fixed-dimensional grids and every admissible support on prime cyclic grids.
We build on the inverse-derivative interpolation vector of
[his §2](https://github.com/DTitovAI/physics-commons-research/blob/19bc5d0bcd352308b011a230dffaabbe6144c2af/pc-90473-progressions/proof.md).
The new steps are to retain two interpolation directions and count
simultaneous zeros by deleting two sites. No primality or density gap is needed.

**Theorem.** Let $\Gamma=\mathbb Z_N,\ N\ge3$, and let $T$ be uniform
of size $1\le t\le R=\lfloor N/2\rfloor+1$. Call it bad if the real
autocorrelation Jacobian fails to have full column rank generically. Then
$$
 \Pr(T\text{ bad})\le
 \min\left\{\frac{\binom{t-1}{2}}{N-2},\frac{4(t-2)_+}{(t+1)(t+2)}\right\}.
$$
In particular the failure probability is uniformly $O(N^{-1/3})$
and is $O_\delta(1/N)$ uniformly for $t\ge\delta N$ with fixed
$\delta>0$, including the endpoint.
This applies as well to products of pairwise coprime cyclic factors by
group isomorphism. It does not settle noncyclic grids in general.

## 1. Two directions instead of one

Use $u_i=\exp(2\pi\mathrm i i/N)$, with $i$ a site index, and
$X_j=\sum_{i\in T}x_i u_i^j$, and similarly for other vectors.
The Fourier transform of the derivative in a tangent $y$ is
$X_jY_{-j}+X_{-j}Y_j$. This is polynomial complexification, **not**
Hermitian conjugation. A single complex point with trivial complex
kernel certifies a nonzero minor of the original real polynomial matrix,
so its real zero set is null.

Suppose $t\ge2$. Let
$$
 D(z)=\prod_{i\in T}(z-u_i),\qquad
 C(z)=\prod_{i\notin T}(z-u_i)=\sum_{j=0}^{m}c_j z^j,\qquad m=N-t,
$$
with missing coefficients set to zero. Put
$h_i=1/(u_iD'(u_i))$ and $g_i=u_i h_i$ on $T$.
Denote their transforms by $H,G$. Then
$$
 H_1=\cdots=H_{t-1}=0,\quad H_t=1,\quad
 G_j=H_{j+1},\qquad H_{-j}=c_j\quad(0\le j<N).
$$
The first two identities compare leading coefficients in the interpolation
of $1,z,\ldots,z^{t-1}$ at the $t$ nodes. For the last identity expand
$-1/D(z)=C(z)/(1-z^N)$ at zero using simple partial fractions.
In particular $H_0=c_0\ne0$.

**Criterion.** If no pair $c_{j-1},c_j$ vanishes simultaneously for
$1\le j\le t-1$, the support is good.

Indeed take $x=h+s g$. Frequency zero forces $Y_0=0$.
For $1\le j\le t-2$, $X_j=0$ and $X_{-j}=c_j+s c_{j-1}$
is nonzero outside finitely many choices of $s$. Thus $Y_j=0$
there. These $t-1$ consecutive vanishing moments leave precisely
$\mathbb C g$ by Vandermonde rank and $G_{t-1}=1$.
At $j=t-1$ the derivative on $g$ is
$$
 X_jG_{-j}+X_{-j}G_j=c_j+2s c_{j-1}.
$$
It too is nonzero for generic $s$. In particular at the even endpoint
$j=N/2=m+1$, this is $2s$, not a separate pair of frequencies.
This proves the criterion including $t=2$.

## 2. Two-deletion count

Write $U=\{u_i:i\notin T\}$ and $e_j(U)$ for elementary symmetric
functions, $e_0=1$, zero outside $0,\ldots,m$.
Since the roots are unit complex numbers,
$e_{m-j}=e_m\overline{e_j}$. Thus $c_j=0$ iff $e_j=0$ in range.
Since $t-1\le m+1$ and $c_0,c_m\ne0$, discard all pairs touching
either coefficient, including $j=m+1$ if present. For the remaining pairs we can
therefore reflect $j$ to $\min(j,m+1-j)$; it suffices to consider
$2\le j\le \min(t-1,\lfloor(m+1)/2\rfloor)$.

Fix such a $j$ and suppose $e_{j-1}(U)=e_j(U)=0$.
Call $a\in U$ usable if $e_{j-2}(U\setminus\{a\})\ne0$.
At least $m-j+2$ sites are usable, because
$$
 e_{j-2}(U\setminus\{a\})
   =\sum_{\ell=0}^{j-2}(-a)^\ell e_{j-2-\ell}(U)
$$
is evaluation of a fixed degree $j-2$ polynomial with nonzero leading coefficient.

Delete two distinct usable sites $a,b$, and set $E_i=e_i(U\setminus\{a,b\})$.
The deleted pair is recoverable from the remainder alone. Indeed, writing
$s=a+b,\ v=ab$, the equations are
$$
 E_{j-1}+sE_{j-2}+vE_{j-3}=0,\qquad
 E_j+sE_{j-1}+vE_{j-2}=0.
$$
The determinant for $s,v$ is
$$
 E_{j-2}^2-E_{j-3}E_{j-1}
 =(E_{j-2}+aE_{j-3})(E_{j-2}+bE_{j-3})\ne0
$$
by the first equation and usability. Hence $z^2-sz+v$ recovers both
roots unordered. This includes $j=2$ with $E_{-1}=0$.

For this fixed $j$, the map from $U$ marked with an **unordered**
pair of usable sites to the remaining $(m-2)$-subset is injective. Thus
$$
 \Pr[e_{j-1}=e_j=0]\le
 \frac{\binom N{m-2}}{\binom N m\binom{m-j+2}2}
 =\frac{2m(m-1)}{(t+1)(t+2)(m-j+2)(m-j+1)}
 \le\frac{8}{(t+1)(t+2)} .
$$
There are at most $t-2$ tests. **For the sharper factor 4 in the
theorem**, split them using a telescoping sum instead of bounding each
term separately. With $L=\min(t-1,\lfloor(m+1)/2\rfloor)\ge2$,
$$
 \sum_{j=2}^L\frac{2m(m-1)}{(m-j+2)(m-j+1)}
 =\frac{2(m-1)(L-1)}{m-L+1}\le 4(t-2).
$$
An empty range contributes zero.

Finally choose a uniform anchor in $T$. Conditional on that anchor the
other sites are uniform without replacement. Each pair among them has
probability at most $1/(N-2)$ of being reflections about the anchor.
If no pair collides, the point mass there gives nonzero Jacobian columns
with disjoint row supports. This also handles $t=1$. Splitting at
$t=N^{1/3}$ gives the uniform rate.

The random-support conclusion cannot in general be replaced by one
for every support: for $N=6,\ T=\{0,2,4\}$, odd shifts have zero rows
and shifts 2 and 4 have identical rows, so rank is at most 2.

**Dyadic corollary.** For $N=2^r\ge4$ at $t=N/2+1$ every support
is good: $m=2^{r-1}-1$, and reduction of a primitive root to 1 modulo
2 is valid since $\Phi_N(z)=z^{N/2}+1$. The complement polynomial
reduces to $(1+z)^m=1+z+\cdots+z^m$ in characteristic two.

**Diagnostics, not proof.** `python3 -B cyclic_check.py` enumerates
all $3\le N\le16,\ 2\le t\le R$. It reduces symmetric sums modulo
the cyclotomic polynomial, checks marked-deletion injectivity and counts,
and checks the original Jacobian directly modulo a splitting prime on
supports passing the criterion. No modular skips occurred. A failed
coefficient criterion does not imply a bad support. No uniform inverse
constant or global uniqueness is asserted.
