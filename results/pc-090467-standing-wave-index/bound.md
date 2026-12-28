# Excluding exact standing-wave transparency through index 3.61

**Partial result.** In the full class of [the problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/3677), every feasible index satisfies \(n>3.61\). Thus \(n_*\ge3.61\); no assertion about attainment or feasibility above this bound follows.

I use the certified endpoint inequalities of Zhang and Cui, [A permittivity barrier for exact standing-wave transparency](https://github.com/DelicateNorman/standing-wave-bound/tree/49e436b08c63b37c2dd88486073ed160e70bd635) (ZC, [submission 8473](https://github.com/OpenRSI-Foundation/physics-commons/issues/8473)). The new step is an integrated perturbation estimate on **actual** profiles, rather than the uniform estimate on the enlarged discretization class. It uses the full geometric range of ZC without extending their chord or signed comparison lemmas. The earlier [3.1 exclusion](https://github.com/OpenRSI-Foundation/physics-commons/issues/4241) and [constructive upper bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/4299) are not inputs.

## Endpoint input

ZC proved \(n^2>13.000001\) for every feasible index. Here we need only their exclusion of \(x=n^2\le13\). Suppose \(13<x\le13.0321\). Write \(R\) for the equatorial radius, \(t=R^{-2}\), \(s=r^2/R^2\), and \(H(s)\) for the upper height. Put \(L=\pi/2\). By ZC §§2–4 (`moments.tex`, `chord.tex`, `kernel.tex`), valid through 3.61, \(0<t<.84\), \(H\) belongs to their obstacle class and \(0\le H\le L\). Set

\[
 T(y,h)=\int_0^h\cos z\cos(\sqrt y z)\,dz,\quad T_j=\partial_y^j T,\quad
 W_a(s)=J_0(a\sqrt s).
\]

With height argument \(H(s)\) suppressed, let \(G=T(x), B=-T_1(x)\), \(y=x-a^2t\), \(k=.22\). Take \(a=4.6\) for mode \(m=1\), \(5.75\) for \(m=0\), and define

\[
 D_1=(T(y)-T(x))/(4t),\qquad D_0=T(y),\qquad
 I(x)=\int_0^1[(u+vs)G+(mk-4vt)B-W_aD_m]\,ds.
\]

The defining all-direction identity, averaged in azimuth and continued in \(a^2\), gives \(\int W_a T(y)=0\); its first two coefficients give \(\int G=\int(sG-4tB)=0\). Hence \(I(x)=0\) in mode zero and \(4tI(x)=\int(W_a+ks)G\le0\) in mode one by ZC's signed comparison.

In contrast, at **fixed** \(t,H,u,v,m\), ZC's certificate proposition and tables (`tests.tex`, `certificate.tex`, `audit.tex`, rows 3–12) give \(10^6 I(13)\ge M\) below. This needs no feasibility at 13: the proposition applies to every profile in their obstacle class. Each strip starts at the previous right endpoint (initially zero); either row works at a shared endpoint. Only the first two rows below use mode one. \(C\) and the last column are new bounds explained below; decimals are exact.

Each \(M\) is ZC's **Net** rounded down independently from its exact rational value in millionths, not the difference of the displayed Minimum and Loss columns. We cite the original certificate without rerunning it.

|ZC row|right endpoint \(b\)|\(u\)|\(v\)|\(M\)|\(C\)|loss ceiling in millionths|
|---:|---:|---:|---:|---:|---:|---:|
|3|.05|-.078|.22|1222|—|1146|
|4|.1|-.053|.20|1459|—|1167|
|5|.2|-.28|.31|2661|.115|2042|
|6|.25|-.20|.23|8581|.26|3759|
|7|.35|.31|-.33|12308|.26|4025|
|8|.45|1.23|-1.26|28479|.35|7355|
|9|.55|2.60|-2.52|54152|.57|13606|
|10|.65|5.33|-5.31|72073|.89|25099|
|11|.75|10.65|-11.1|93410|1.36|46613|
|12|.84|20|-21.5|155291|1.95|82896|

## Integrated perturbation

First, \(\int_0^1|W_a|\,ds<.4\) for both phases. Indeed Cauchy–Schwarz bounds its square by \(J_0(a)^2+J_1(a)^2\), by differentiating \(r^2[J_0(ar)^2+J_1(ar)^2]\) and using \(s=r^2\). Bounds for \((|J_0|,|J_1|)\) are \((.297,.257)\) and \((.077,.319)\), respectively, from consecutive partial sums through indices 17 and 18 of \(\sum_{i\ge0}(-1)^i(a/2)^{2i+d}/[i!(i+d)!]\) for order \(d=0,1\); the tails alternate with decreasing magnitude.

For \(13\le X\le13.0321\), put \(q=\sqrt X\). Then
\[
 |T_1(X,h)|=\left|\int_0^h z\cos z\sin(qz)\,dz\right|/(2q)<.054.
\]
Indeed the sine changes sign only once before \(L\), at \(.86<\pi/q<.88\). The positive mass is at most \(.88^2/2\); the negative mass in absolute value is at most \(L-1-(.86^2/2-.86^4/8)\) by \(\cos z\ge1-z^2/2\). Use the larger, not the sum, and \(q>3.6\).

For any \(p>0\), \(|\sin u-u\cos u|\le\sqrt{1+u^2}\le u+1/(2u)\) for \(u>0\) gives
\[
 |T_2(p^2,h)|\le\frac{1}{4p^3}\int_0^h z\cos z\sqrt{1+p^2z^2}\,dz
 \le\frac{L^2-2}{4p^2}+\frac1{8p^4}.
\]
This is below .010 for \(p\ge3.6\) and .012 for \(p\ge3.29\). In mode one \(X-ra^2t\ge13-4.6^2(.1)>3.29^2\) for \(0\le r\le1\). Differentiating \(D_1=-(a^2/4)\int_0^1 T_1(X-ra^2t)\,dr\) therefore costs at most \(5.29(.012)\), uniformly even as \(t\downarrow0\).

In mode zero \(C\) bounds \(|T_1(X-a^2t,h)|\). In row 5 the square root exceeds 2.5, so use \((L-1)/5\). For rows 6–12 put \(w=\max(0,5.75^2 b-13)\). For nonnegative arguments use \(|\sin u|\le |u|\); for negative ones expand the hyperbolic sine. Since \(\cos z\le L-z\), in both cases a bound is
\[
 \sum_{i\ge0}\frac{(i+1)w^i L^{2i+4}}{(2i+4)!}.
\]
Replace \(L\) by 1.571, sum indices 0–12 and add twice term 13; subsequent ratios are below \(1/2\) since \(w<15\). This yields the indicated upper bounds.

Finally, for \(U=\max(|u|,|u+v|)\), differentiation at fixed profile gives
\[
 |I'(X)|\le .054U+.010(.22m+4|v|b)
 +.4\begin{cases}5.29(.012)&m=1,\\C&m=0.\end{cases}
\]
Multiplication by 32100 and rounding up gives the last column. It is strictly below \(M\) throughout. Thus \(I(x)\ge76\cdot10^{-6}>0\), a contradiction. The accompanying `check.py` checks only the new arithmetic, taking the published endpoint margins as input; it is not a replay of the ZC path certificate.
