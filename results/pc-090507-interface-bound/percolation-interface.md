# A uniform axial comparison up to bond density 6/25

Partial result for [PC-90507](https://github.com/OpenRSI-Foundation/physics-commons/issues/3762). In independent nearest-neighbor bond percolation on the infinite square lattice, let $\tau_p(n)$ denote unrestricted connection from the origin to $(0,n)$.

**Theorem.** For every $0<p\le6/25$ and every $n\ge1$,
$$
                       \tau_p(n+1)<0.94\,\tau_p(n).
$$
This is an explicit all-distance low-density range. It is not a solution at intermediate densities. [De Lima, Procacci and Sanchis](https://arxiv.org/abs/1504.06549) prove monotonicity for sufficiently small density; [Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/4418) gives uniform endpoint asymptotics and high-density monotonicity. [Shmalo](https://github.com/yspennstate/planar-bond-percolation-connection-inequalities) treats the first two steps at all densities. We use an interface second moment with a marked nonbacktracking walk, not a finite-volume extrapolation.

## 1. Two matching interfaces

Let $b=1$ for odd $n$, $b=2$ for even $n$, and $m=(n-b)/2$. In a half-plane of depth coordinates $(x,j)\in\mathbb Z\times\mathbb Z_{\ge0}$ let $A$ be the set of boundary abscissas connected within the half-plane to $(0,m)$. Set
$$
 f(x)=\Pr(x\in A),\qquad f_h(x)=\Pr(x,x+h\in A),\qquad S=\sum_x f(x)^2>0 .
$$
All these sums are finite since $3p<1$ and open simple paths are bounded by nonbacktracking walk sums.

For distance $n$, take two facing disjoint half-planes with boundaries $b$ apart, roots at depth $m$ aligned at zero. Their boundary sets are independent copies. Count matches $N$ where both copies contain $x$ and all $b$ intervening straight bonds are open. A match suffices for connection. Independence gives
$$
 \mathbb E N=p^b S,\qquad
 \mathbb E N^2=p^b S+p^{2b}\sum_{h\ne0}\|f_h\|_2^2 .
$$
We prove below that the sum is at most $4S$. Thus Cauchy–Schwarz gives
$$
                  \tau_p(n)\ge p^b S/(1+4p^b). \tag{1}
$$

For distance $n+1$ move the two boundaries to separation $b+1$, keeping the same root depths. Along a simple connecting path take the first step from the lower boundary into the gap and the last step from the gap into the upper boundary. These are distinct vertical edges. The initial and final pieces stay in their respective half-planes, and the intervening path connects points of vertical separation $b-1$, with **no** restriction on leaving the gap. The five pieces have disjoint edge witnesses. By the BK inequality, a union bound over the two abscissas, and Cauchy–Schwarz,
$$
 \tau_p(n+1)\le p^2\sum_{x,y} f(x) f(y)\Pr(0\leftrightarrow(y-x,b-1))
 \le p^2 S\,G_{b-1},
$$
where $G_j$ is the sum of $p^{\rm length}$ over full-plane nonbacktracking walks from zero ending anywhere on row $j$, including the empty walk at $j=0$. Empty path events are allowed. BK on infinite sets follows by finite exhaustion.

## 2. The interface estimate

Let $W_j(h)$ count with weights $p^{\rm length}$ all half-plane nonbacktracking walks from $(0,0)$ to $(h,0)$ with one marked visit to depth $j$, counting each choice separately. Define $W(h)=\sum_{j\ge0}p^{-j}W_j(h)$. We claim
$$
                    \|f_h\|_2\le\sqrt S\,W(h)\quad(h\ne0). \tag{2}
$$
Indeed a tree joining the root and the two distinct boundary points has a branch vertex $(z,j)$, possibly a terminal. Its arms from this vertex to the two boundary points concatenate in reverse-first order to a simple path with a marked vertex. For each fixed pair of such arms, the root connects to the branch using no arm edge. By independence this costs at most the probability of that connection times the weight of the arms. The branch connection probability is at most $p^{-j}f(z)$: intersect it with the increasing event that the vertical column to $(z,0)$ is open and apply Harris's inequality. For fixed $h$ sum over translated marked paths, using the triangle inequality in $\ell^2(dx)$: each translate of $f$ has norm $\sqrt S$. Enlarging simple paths to nonbacktracking walks gives (2). The nonbacktracking constraint **at the mark** is important.

## 3. Computing the walk sum

Use Fourier variable $t$ horizontally and write
$$
 a=1+3p^2-2p\cos t,\quad R=\sqrt{a^2-4p^2},\quad
 \lambda=2p/(a+R),\quad B=(1-p^2)/(a-p^2-p\lambda).
$$
The Fourier transform of the half-plane walk sum from depth $j$ to the boundary is $F_j=B\lambda^j$. For clarity, if $F(v)$ counts all walks to a target with Fourier weights and $F_{v,w}$ those taking first edge $vw$, then
$$
 F_{v,w}=p(F(w)-F_{w,v})=\frac{p}{1-p^2}(F(w)-pF(v)).
$$
Summing and including the empty walk gives $aF_j=p(F_{j-1}+F_{j+1})$ inside and $(a-p^2)F_0-pF_1=1-p^2$ at the boundary. Boundedness selects the smaller root. On the full plane the same recurrence with two neighbors at zero gives
$$
                  G_j=(1-p^2)\lambda(0)^j/R(0).
$$

At the marked vertex take two outgoing walks, allowing either to be empty, and remove the pairs using the same first edge. Summing over the horizontal location of the mark is an autocorrelation, so the transform at depth $j$ is $|F_j|^2$ minus the sum of squared first-edge transforms. The two horizontal neighbors give factors $e^{\pm it}$, the deeper neighbor $\lambda$, and the shallower neighbor $\lambda^{-1}$ only for $j>0$. Summing the geometric series with ratio $\lambda^2/p$ therefore gives
$$
 \widehat W(t)=\frac{B^2}{1-\lambda^2/p}
 \left[1-\frac{p^2[2(1+p^2-2p\cos t)+(\lambda-p)^2]
                    +p(1-p\lambda)^2}{(1-p^2)^2}\right]. \tag{3}
$$
It suffices to evaluate at $p=6/25$: each marked walk has length at least $2j$, so every weight $p^{\rm length-j}$ is nondecreasing. At this endpoint $\lambda(t)\le\lambda(0)<0.403$, justifying absolute summability by bounding the unrestricted arm pairs at zero frequency. The same domination then holds at smaller $p$.

## 4. A twelve-point upper certificate

At $p=6/25$, $G_0<1.89$, $G_1<0.76$. The coefficients of $\widehat W-1$ are nonnegative since the marked empty walk contributes one. By grouping their squares by residue modulo twelve and then using finite Parseval,
$$
 \sum_{h\ne0} W(h)^2
 \le \frac1{12}\sum_{j=0}^{11}|\widehat W(j\pi/6)-1|^2 <4.
$$
Indeed in order $j=0,\ldots,6$ upper bounds for the absolute values are
$$
                5.63,\quad 2.49,\quad .32,\quad .41,\quad .66,\quad .76,\quad .78 .
$$
The remaining five follow by symmetry. The accompanying `interface-check.py` verifies these strict rational enclosures by integer square roots. This is an upper bound with aliasing, not a quadrature approximation.

Now (2) gives the estimate used in (1). The ratio is bounded for odd $n$ by $p(1+4p)G_0\le(6/25)(1+24/25)1.89<0.94$ and for even $n$ by $(1+4p^2)G_1\le(1+144/625)0.76<0.94$. This proves the theorem. Keeping $G_j$ at the actual density also gives the quantitative uniform bound $\tau_p(n+1)/(p\tau_p(n))\le1+O(p)$ as $p\downarrow0$, with lower bound one by Harris's inequality.
