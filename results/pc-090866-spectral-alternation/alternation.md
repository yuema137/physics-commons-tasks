# Large cross-sections force many large sign alternations on a bounded spectral window

Use [the exact class and normalization of the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/7219). Write
$$
 F(t)=\frac{A(s+i0,t)-A(s-i0,t)}{2i},\qquad
 M=F(0)=\frac{\sqrt{s(s-4)}}{8\pi}\sigma(s),\qquad
 \rho(s,y)=\operatorname{Im} F(y+i0).
$$
Here $s$ is a fixed large real energy. A sign alternation is counted on an ordered list of points, not by counting zeros with multiplicities.

**Theorem.** There are absolute $b,c>0$ and amplitude-dependent constants $C,S,H$ such that whenever $s>S$ and $\sigma(s)>H$, there are at least $b\sqrt{\sigma(s)}$ ordered points in
$$
 4<y<4\exp\big(C\log s/\sqrt{\sigma(s)}\big)
$$
with strictly alternating signs of $\rho(s,y)$ and with
$$
 |\rho(s,y)|>M\exp(c\sqrt{\sigma(s)})
$$
at every selected point.

In particular if $\sigma(s)\ge c_0\log^2 s$ eventually, a **single fixed finite** interval $(4,T)$ must contain $\Omega(\log s)$ alternating peaks exceeding $s^{1+\epsilon}$ in absolute value at **every** sufficiently large energy, for some $\epsilon>0$. Even a uniform bound on the number of sign changes over the whole positive cut forces bounded cross-section, ruling out Milestone 2 in that subclass. For $\sigma(s)\gtrsim\log s$ the required window is at most $4\exp(O(\sqrt{\log s}))$.

The positive-double-spectrum obstruction reviewed by [Kupsch, §3.1](https://arxiv.org/abs/0801.4871) does not cover sign-changing spectra. [The pending Revision 2, Theorem 4](https://github.com/DavetheSlayer/physics-commons-solutions/blob/543b88b9dc42dae0b9c7fc4c44b0eeb45f59b037/pc-90866/proof.md) discusses cancellation of large positive and negative weighted masses; a mass condition alone permits even two separated lobes. We use neither that claim nor a Mandelstam double-integral representation. The new restriction concerns alternation, size and location simultaneously. It does not exclude amplitudes with the required oscillations or settle existence.

## A large coefficient

By properties 1–2, $F$ is holomorphic off the cuts $(-\infty,-s]$ and $[4,\infty)$, real analytic in the reflection sense, and bounded by $C_A(1+s+|t|)^n$. Holomorphy follows also by local boundedness and pointwise convergence of the defining boundary limits on the slit domain. The boundary jumps are twice $i$ times the respective imaginary parts. At $s>16$ the Legendre expansion has weights
$$
 w_l=2\sqrt{s/(s-4)}(2l+1)\operatorname{Im}a_l(s)
$$
with $0\le w_l\le 3(2l+1)$ by property 5, and $\sum w_l=M$. The expansion converges analytically near the physical segment by analyticity in a surrounding ellipse. Hence $|F(t)|\le M$ on $[-1,0]$. We do not need to weaken any class hypothesis; the proof uses only this subset of them.

Set $k=\lfloor\sqrt{\sigma(s)}/200\rfloor$ and take $H,S$ sufficiently large below. At least $M/2$ of the weights lie at $l\ge L=\sqrt{s\sigma(s)}/20$: below this threshold their sum is at most $3(L+1)^2$, whereas $M\sim s\sigma(s)/(8\pi)$. Using the Legendre Taylor coefficients with argument $1+2t/(s-4)$ gives
$$
 4^k[t^k]F=\sum_{l\ge k}w_l\frac{4^k(l+k)!}{(l-k)!(s-4)^k(k!)^2}
 \ \ge\ \tfrac12 M\,100^k. \tag{1}
$$
Indeed $l\ge L$ implies $l-k\ge l/2$ and $l^2/(sk^2)\ge100$. This also implies $k=O_A(\log s)$ by Cauchy on $|t|=1$.

## Controlling lower moments from the physical segment

Put $j=\lfloor k/100\rfloor>2n+4$, $x_i=i/(2j)$ for $0\le i\le2j$, $z=4/y$ and
$$
 Q(z)=\prod_{i=0}^{2j}(1+x_i z/4),\qquad
 d\nu(y)=\frac{\operatorname{Im}F(y+i0)}{\pi y}\frac{z^j}{Q(z)}\,dy
$$
on the two cuts. With $D_{2j}$ denoting the divided difference at the nodes $-x_i$, for $0\le p\le j$,
$$
 \int z^p\,d\nu=4^{2j}D_{2j}\big[(t/4)^{j-p}F(t)\big].
$$
This follows by deforming the contour for the divided difference, whose denominator is $\prod_i(t+x_i)$; the large circle vanishes since $j>n$, and threshold arcs vanish by local boundedness. The explicit nodal formula bounds the absolute value by
$$
 4^{2j} M (2j)^{2j}2^{2j}/(2j)!\le M(8e)^{2j}. \tag{2}
$$
Likewise $4^k[t^k]F=\int z^{k-j}Q(z)\,d\nu$ by the ordinary Taylor contour.

Choose $T=4\exp(C\log s/\sqrt{\sigma(s)})$ with $C$ sufficiently large depending on $n$. In both identities the parts outside $(4,T)$ have absolute integrals at most $M$ for large $s$. Indeed for $y\ge T$, $Q\ge1$ and the integral for the moments is bounded by
$$
 C_A'(1+s)^n (4/T)^{j-n}
$$
using $(1+s+y)^n\le C_n(1+s)^n y^n$. The Taylor integral uses $k$ instead of $j$. Since $j-n\ge c_1\sqrt{\sigma(s)}$ with absolute $c_1>0$ after increasing $H$, this suffices. On $y\le-s$, $Q^{-1}\le(1-1/s)^{-2j-1}=O(1)$ since $k=O_A(\log s)$, and the same estimate with $T$ replaced by $s$ suffices by increasing $H$. No sign on the crossed cut is assumed.

Restrict $\nu$ further to the set $E$ in $(4,T)$ where $|\rho(s,y)|>M e^k$, writing $\nu_E$ for the restriction. The deleted small values cost at most $M e^k/(\pi j)$ in each moment by integrating $(4/y)^j\,dy/y$, and at most $M e^k/(\pi k)$ in the Taylor integral. In particular
$$
 \max_{0\le p\le j}\left|\int z^p\,d\nu_E\right|\le 3M e^k,\qquad
 \left|\int z^{k-j}Q(z)\,d\nu_E\right|\ge M100^k/3. \tag{3}
$$

## Alternation by interpolation

Suppose $E$ has at most $j$ sign changes in order. In the $z$ coordinate choose $m\le j$ distinct separating points $r_i\in[0,1]$ between consecutive sign runs. Such separators exist by taking the endpoints of the runs in the ordered set; continuity separates opposite values above the strict threshold. Thus $P(z)=\prod_{i=1}^m(z-r_i)$ makes $P\,d\nu_E$ one-signed. The empty case is already impossible by (3). Use the coefficient $\ell^1$ norm, so $\|P\|_1\le2^m$ and
$$
 \int |P|\,d|\nu_E|\le 2^m\,3M e^k .
$$
Write $G(z)=z^{k-j}Q(z)$. On interpolating $G$ at the $m$ points by its Newton polynomial $R$ of degree below $m$,
$$
 \|R\|_1\le 2^m D_*,\qquad |G-R|\le D_* |P|\quad(0\le z\le1),\qquad
 D_*=(5/4)^{2j+1}2^{k+j+1}.
$$
Indeed $\deg G\le k+j+1$, $\|G\|_1\le(5/4)^{2j+1}$, so every divided difference through order $m$ is bounded by $D_*$ by the derivative formula and the binomial bound. Newton basis products have coefficient norms at most $2^i$ at order $i$. For $m=0$ take $R=0$. Consequently
$$
 \left|\int G\,d\nu_E\right|\le 6M e^k 2^m D_* < M100^k/3
$$
for large $k$, contradicting (3). Thus even the retained large values must alternate more than $j$ times. Taking smaller absolute constants $b,c$ to absorb the floors proves the result.
