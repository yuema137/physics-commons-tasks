# Reading the limiting load on moving annuli of a friction pad

This is a partial result for [PC-91043](https://github.com/OpenRSI-Foundation/physics-commons/issues/9335). I use Zhang and Cui's [inversion and supporting measure](https://github.com/DelicateNorman/friction-pad-edge/blob/7b9860ca0962acc204b3d27f7a70f296323f3eb9/proof.pdf), and the compact saturation, recovery and tail theorem of [10606](https://github.com/OpenRSI-Foundation/physics-commons/issues/10606), specifically [sections 1, 2 and 6](https://github.com/gawakkyu0603-bit/physics/blob/adff2c97b0e10ed1e1bca2c4f39a5f0e85f2f0d5/OpenRSI-Physics/physics-commons-pc91043/solution.md). The latter already shows that the analytic tail **of a limit** determines that limit. Here the annulus moves **before** taking the limit. There is a sharp scale even for the sign of the first correction, and one can read all the moments determining uniqueness with a single moving test shape at several dilations. I do not establish that those moments are unique.

## Observables and result

Put $\ell=1/R$, $\omega(x)=\sqrt{1+\ell^2 x^2}$, and
$$
\delta=\ell^2+R^3(E(P_R)-E_R).
$$
Take any family in the question, so $\delta\to0$. The radial measure $Q$ is the image of $R^3(r/R)dP_R(r)$ on $r>0$ by $y=R/r$, and $\rho_\ell(dy)=3y\omega(y)^{-5}dy$. Identify radial measures with their rotation invariant planar lifts. For a smooth nonnegative nonzero radial test $g$ compactly supported away from zero, measure
$$
Z_g(S)=S^3\int g(y/S)\,d(Q-\rho_\ell)(y).
$$
Thus in physical coordinates the load term is $S^3 R^3\int(r/R)g(R/(Sr))\,dP_R(r)$, with the integrand zero at the center.

Write $V=\omega D_\ell$ for the inverted signed discrepancy in 10606, i.e.
$$
V(x)=\int(A(x,y)-y)\,d(\rho_\ell-Q)(y),\qquad
M=\|D_\ell\|_\infty=R^3 E(P_R)=K+O(\delta).
$$
Fix a sufficiently large constant $T$ as specified below, and set
$$
m_j(R)=\int_{|X|\le T}|X|^{2j}(V(X)+M)\,dX,\qquad
a_j(g)=\frac9{4\pi^2}\left(\frac{(5/2)_j}{j!}\right)^2
\int_{\mathbb R^2}g(U)|U|^{-5-2j}\,dU .
$$
Here $(5/2)_j$ is the rising factorial. For every fixed $n\ge0$ and $S\to\infty$,
$$
Z_g(S)=\sum_{j=0}^n a_j(g) S^{-2j} m_j(R)
       +O_{g,n,T}(S^{-2n-2}+\delta S^5). \tag{1}
$$
In particular for $1\ll S=o(\delta^{-1/5})$, $Z_g(S)$ stays bounded above and bounded **strictly away from zero**. The latter fails in general at $S=\delta^{-1/5}$ up to constant factors: even with $E(P_R)=E_R+O(R^{-5})$, a fixed shape can give a strictly negative limit at $S=R^{2/5}$ without changing the limiting inverted load.

For a uniqueness criterion, fix just one such $g$. For each $n$ choose distinct positive $\lambda_0,\ldots,\lambda_n$ and coefficients $c_i$ satisfying $\sum_i c_i\lambda_i^{-2j}=\mathbf1_{j=n}$ for $0\le j\le n$ (an invertible Vandermonde system). At any $S\to\infty$ with $\delta S^{5+2n}\to0$,
$$
\frac{S^{2n}}{a_n(g)}\sum_i c_i Z_g(\lambda_i S)=m_n(R)+o(1). \tag{2}
$$
The answer to the original question is yes if and only if these scalars converge independently of the family for every $n$. It even suffices to check families with $E(P_R)=E_R+O(R^{-5})$, using the same $S=\log R$ for all orders. Indeed, along any convergent subsequence of inverted loads, by compactness and the distance representation of 10606, $V+M$ converges locally uniformly to the corresponding $w$, supported in the disk of radius $T$. Hence $m_j$ tends to its planar moment of order $2j$. This proves the strict positive lower bound for $m_0$ by subsequence extraction since $w\ge0$ and $w(0)=K>0$. All these moments determine the radial $w$ by polynomial density in the squared radius, hence determine $\mu$ by $Lw=2\pi(\mu-\rho)$, $L=(-\Delta)^{3/2}$, $d\rho=3y\,dy$. Conversely every possible limit admits the stated more accurate recovery by 10606. This proves the criterion once (1) holds.

## Finite-radius estimate

Use the fixed compact supporting potential $\phi$ of 10606 with $\beta=-L\phi/(2\pi)$. Increase $T$ beyond all the compact supports of $w$ and $\phi$ so that the radial density of $\beta$ on $x>T$ is negative and its magnitude is at least $c x^{-4}$ for some $c>0$. This follows directly from the off-support kernel $9|X-Y|^{-5}/(2\pi)$ of $L$ and $\int\phi\,dX=2\pi K/3>0$. The lower-bound pairing in section 6 of 10606 gives
$$
\int V\,d\beta\ge K-O(\ell^2),\qquad
\int_{x>0}\omega\,d|\beta|\le 1+O(\ell^2).
$$
Since $V(0)=0$ and $|V|\le M\omega$, the integrated nonnegative slack off zero is $O(\delta)$. On the negative tail this gives
$$
\int_T^\infty |V(x)+M|x^{-4}\,dx=O(\delta), \tag{3}
$$
using $0\le\omega-1\le\ell^2x^2/2$ to remove the weight.

By $LV=2\pi(Q-\rho_\ell)$ and scaling, $Z_g(S)=(2\pi)^{-1}\int (V(X)+M)(Lg)(X/S)\,dX$. The added constant pairs to zero. Since $|Lg(U)|\le C_g(1+|U|)^{-5}$, the part outside $T$ costs $O(\delta S^5)$ by (3) in polar coordinates. Inside $T$, use the off-support kernel at $X/S$ and expand the angular average of $|U-X/S|^{-5}$ as in (12) of 10606. The ratio $|X|/(S|U|)$ is uniformly below $1/2$ on the relevant domain for large $S$, so the remainder after order $n$ is uniformly $O(S^{-2n-2})$. This proves (1).

## Sharpness by a perturbation of a recovery

Fix any limit pair $(w,\mu)$ and start with $Q^0=\omega^{-5}\mu$ from 10606. Put $S=R^{2/5}$. Choose a nonzero smooth radial bump $f\ge0$ supported in $1<|X|<2$. For any fixed $A_0>0$ put
$$
W(X)=A_0 S^{-2} f(X/S),\qquad
d\tau(X)=\frac{LW(X)}{2\pi}\,dX
=\frac{A_0 S^{-5}}{2\pi}(Lf)(X/S)\,dX .
$$
This signed measure has zero mass, zero radial first moment and distance potential $-W$, by the same compact-function identity as (13) of 10606, evaluated also at zero. It is nonnegative off the scaled bump support. To respect the forbidden disk, remove $\tau$ on $|X|\le T$ and replace the removed mass by the same mass times a fixed smooth radial probability in $T<|X|<T+1$. Call the resulting measure $\tilde\tau$. The correction $\tilde\tau-\tau$ has zero mass, variation $O_{A_0}(S^{-5})$ and bounded support.

Now $Q=Q^0+\tilde\tau$ is admissible for all large $R$. Its only possible negative perturbation is on $[S,2S]$, where the planar density of $Q^0$ is bounded below by a positive constant by (12) of 10606 and $S/R\to0$. Also $\int y\,dQ^0=R^3-K+o(1)$ and the change in this moment is $O_{A_0}(S^{-5})$, so remaining probability can go at the center. The perturbation vanishes vaguely. The change in $V$ is $W+O_{A_0}(S^{-5})$ uniformly: in the correction integral subtract $x$ from $A(x,y)-y$ using zero mass and bound the result by $2y$ in absolute value.

Outside $[S,2S]$ the scaled error therefore increases by at most $O_{A_0}(R^{-2})$. Inside, the recovery formula of 10606 gives $V^0=-K+O(\ell^2 S)$ since $w=0$ there. Adding the nonnegative $W=o(1)$ keeps this negative and cannot increase its magnitude. Thus $E(P_R)=E_R+O_{A_0}(R^{-5})$.

Finally $Z_g^0(S)\to a_0(g)\int w\,dX$ directly from (12) of 10606, since $Q^0-\rho_\ell=\omega^{-5}(\mu-\rho)$ and $\omega\to1$ uniformly on the testing annulus. The change in $Z_g$ is exactly $A_0\int g Lf\,dX/(2\pi)$ for large $R$. Since $Lf$ integrates to zero and is strictly positive outside the support, it is strictly negative on some open subannulus. Choose $g$ there and then $A_0$ sufficiently large to reverse the sign. This example concerns moving tests only; it gives no counterexample for a fixed test in the question.
