# A boundary-norm certificate for maximal lens disks

PC-91004, partial result, v1. For integers $m\ge10^6$, $1\le N\le m/11$, $n=1+mN$, I obtain
$$
R_n\ge\frac{6}{25m},\qquad C_*\ge\frac{6}{25\sqrt{11}}>0.07236.
$$
Take $N=\lfloor m/11\rfloor$ for the second assertion. This increases the earlier asymptotic lower constant $47/(250\sqrt{11})$ by a factor $60/47$. It does not match [Yohtaro Soga's upper bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/9791) $C_*<0.432$.

I use the staggered rings, local coordinates, and regular-value saturation argument of Xinglang Zhang and Zhiqing Cui ([proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/8983), [pinned note](https://github.com/DelicateNorman/maximal-lens-disks/blob/96e0546ff0f12e88aed922b3e943d77d20804354/proof.tex), sections 1 and 5-9 and [refinement](https://github.com/DelicateNorman/maximal-lens-disks/blob/96e0546ff0f12e88aed922b3e943d77d20804354/refine.py)). The [finite-scale certificate in PR 12182](https://github.com/OpenRSI-Foundation/physics-commons/pull/12182) concerns a different threshold and reports $0.17026049/m$. Here the change is to separate **degree** from **distance to the boundary image**. The outward component is used only for an unperturbed model; the source can consume the full vector norm. Also, on the restrictive outer radial face of an interior box the next two rings help rather than hurt.

## One lens

Write $L=5.46$, $s_i=\exp((i-N)L/m)$ for $0\le i\le N$. Use a central mass $s_0^2$ and put mass $s_j^2-s_{j-1}^2$ equally on the $m$ sites with $z^m=(-1)^j(s_{j-1}s_j)^{m/2}$ for $1\le j\le N$. These masses are strictly positive, at distinct sites, and sum to one. For gap $i$ use
$$
w=t+\mathrm i\theta,\qquad z=s_i\exp((w+\mathrm i(\pi i+2\pi k))/m),\quad 0\le k<m .
$$
For source $u$ let $D=mz\,\overline{f(z)-u}/(2s_i^2)$. The vector $(\Re D,-\Im D)$ is an orientation-preserving complex multiple of $f(z)-u$ in orientation-preserving coordinates. Its local index at each regular zero is therefore the lens parity. Logarithmically differentiating the ring polynomial and subtracting the enclosed mass $s_i^2$ gives
$$
D=\frac m2(e^{2t/m}-1)-\sum_{p=1-i}^{N-i}c_p A_p(w)-\frac{mz\bar u}{2s_i^2},
\qquad c_p=\int_{(p-1)L}^{pL} e^{2s/m}\,ds,
$$
$$
A_p(w)=\frac{1}{1-(-1)^p e^{(p-1/2)L-w}}-\mathbf1_{p\le0}.
$$

Let $q=e^{-L/2}$. Replace the first term by $t$, omit the source and retain just $p=0,1$ when present with coefficients $L$. In an interior gap this gives
$$
D_I=t-L\left(\frac{q e^{-w}}{1-qe^{-w}}+\frac{qe^w}{1+qe^w}\right).
$$
At $i=N$ use $D_O$ keeping only the first fraction. At $i=0$ keep only the second. Reflection $w\mapsto\mathrm i\pi-w$ negates $D_I$ and exchanges the two edge models with sign reversed; indeed $A_{1-p}(\mathrm i\pi-w)=-A_p(w)$.

Use these closed rectangles in every sector:

| gap | radial interval | angular interval |
|---|---|---|
| interior | $[0.32,1.72]$ | $[-0.71,0.71]$ |
| outer | $[-1.5,0]$ | $[\pi-1,\pi+1]$ |

Also use the reflected interior rectangle in every interior gap, and the reflected outer rectangle at the inner edge. There are $2mN=2n-2$ disjoint patches: the radial deviations are less than $L/2$, and the half-widths are less than $\pi/2$. All avoid poles.

## Boundary inequalities

In the displayed boxes put $a=qe^{-t}$, $b=qe^t$, $y$ the absolute angular deviation from the box center, $c=\cos y$. Both $a,b<0.37$. Set
$$
P(x,c)=\frac{xc+x^2}{1+2xc+x^2},\qquad
M(x,c)=\frac{xc-x^2}{1-2xc+x^2}.
$$
The model radial and upper angular components are
$$
H_I=t-L[M(a,c)+P(b,c)],\quad
K_I=L\sin y\left[\frac b{1+2bc+b^2}-\frac a{1-2ac+a^2}\right],
$$
$$
H_O=t+LP(a,c),\qquad K_O=L\sin y\,\frac a{1+2ac+a^2}.
$$
On the lower half the angular sign reverses. The attached rational checker proves:

1. The corresponding model vector points strictly outward in the normal component on every face. Thus it has degree one by straight-line homotopy to the displacement from the rectangle center.
2. On all faces except the interior right face, $\sqrt{H^2+K^2}>0.1975+0.0235(a+b)$.
3. On the interior right face $H_I>0.1975$.

For reproducibility, `rings.py` bounds $P,M$ by monotonicity in $c$ and in $x$ on the used intervals (for $M$ it checks $c(1+x^2)>2x$ using the least $c$ and greatest $x$). Both $x/(1\pm2xc+x^2)$ increase in $x<1$; the difference in $K_I$ decreases with $c$. If its lower bound is nonpositive, zero is used for the lower bound on the **absolute** angular component. For radial intervals $[d,e]$ use $\max(d,-e,0)$. Taylor polynomials through order 40 have error at most $2|x|^{41}/41!$ for $|x|\le5.5$ by the geometric tail; endpoints are rounded outward. The dyadic recursion accepts only whole closed intervals and fails if depth is exhausted. Running `python3 -I rings.py` (standard library) gives accepted counts in left, right, upper order:
```
interior [1, 1, 76]
edge [1, 1, 1]
```

## Homotopy with the exact field

Put $M_0=10^6$. On every patch the radial Taylor error plus both nearest coefficient errors are bounded by
$$
\frac{1.72^2}{M_0}e^{3.44/M_0}
+2L(e^{2L/M_0}-1)\frac{37}{63}<0.0001.
$$
The source term for the entire closed disk $|u|\le0.24/m$ is bounded by $0.12\exp(L/11+1.72/M_0)<0.1972$.

For $p=-j,1+j$ with $j\ge1$, the small geometric parameters in $A_p$ have moduli $aq^{2j},bq^{2j}$ respectively and $c_p\le L e^{2(j+1)L/M_0}$. Hence their total error is at most
$$
(a+b)\frac{Lq^2 e^{6L/M_0}}{(1-0.37q^2)(1-q^2 e^{2L/M_0})}<0.0235(a+b),
$$
where the exponent 6 is a harmless enlargement. Missing rings only reduce this majorant. Keeping just $j\ge2$ costs less than $0.0235(0.74)q^2 e^{2L/M_0}<0.00008$. These estimates are symmetric under the reflection, which swaps the two sides.

On the interior right face the $j=1$ terms in $D$ when present are **positive in real part**: up to positive coefficients they are $\xi/(1+\xi)$ with $\xi=q^3 e^{-w}$ and $\eta/(1-\eta)$ with $\eta=q^3e^w$. Indeed $\cos\theta>|\eta|$ for $|\theta|\le0.71$, by $\cos\theta\ge1-\theta^2/2$ and $|\eta|<0.37$. This sign persists as an outward contribution on the reflected face. Thus throughout the straight-line homotopy from model to exact vector the outward component there is greater than $0.1975-0.1972-0.0001-0.00008>0$. On every other face the model norm exceeds the perturbation norm by the preceding inequalities. No boundary zero occurs and each exact degree remains one. Strict slack allows a slightly larger open source disk for this same lens.

## Saturation and exclusion of singular images

For a regular source in that open disk write $P_+,P_-$ for parity counts. The outer winding of $f-u$ is one and each small counterclockwise pole winding is one, so $P_+-P_-=1-n$. The [Khavinson-Neumann theorem](https://arxiv.org/abs/math/0401188) gives $P_++P_-\le5n-5$, hence $P_+\le2n-2$. The disjoint degree-one patches force equality, exactly one positive and no negative image in each, and no positives elsewhere.

As in Zhang and Cui, any singular image lies off the boundaries. Both signs occur arbitrarily close to it by openness of the nonconstant holomorphic $r'$ at a point with $|r'|=1$. Choose a nearby negative point if inside a patch or a positive point if outside all patches, still mapping into the open disk. The inverse function theorem and Sard's theorem give a regular source retaining that prohibited image parity in the same region, a contradiction. Thus every source in the closed disk has all $5n-5$ images regular, with no lens adjustment.
