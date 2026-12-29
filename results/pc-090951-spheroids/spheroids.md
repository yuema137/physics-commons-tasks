# Two-flight timing variance on all spheroids

**Partial result.** For every ellipsoid of revolution, with no restriction on its axis ratio, the common-collision law of [the problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/8520) satisfies
$$
B_p\ge (1+p)/8\qquad (0\le p\le 3/10),
$$
with equality only for a ball. In particular this gives $5/32$ at one quarter. This does not address arbitrary convex cavities or triaxial ellipsoids.

We use the decomposition of [Zhang and Cui, Section 2](https://github.com/DelicateNorman/cosine-echo/blob/07a2f7fef3f29df282defb508fbbb62724d43aa1/proof.md) and the spheroid parametrization in [their stability paper, borderline probability section](https://github.com/DelicateNorman/pc-90951/blob/1ccfa6c8dd842327b0f11cff06c761eedda149ea/submission/proof.md), also submitted as [the local stability and diameter result](https://github.com/OpenRSI-Foundation/physics-commons/issues/9686). Here the nonlocal comparison follows from a positive integral for the mirror loss, a relative quadrature bound, and interpolation in log aspect parameter.

## Exact moments

Up to similarities take $x_1^2+x_2^2+r x_3^2\le1$ with $r>0$. Write $\delta=r-1$, $q(x)=\sqrt{1+\delta x^2}$,
$S=\int_0^1q(x)\,dx$, $J=\int_0^1 dx/q(x)$. Then $S=(\sqrt r+J)/2$, and $J$ is $\operatorname{asinh}(\sqrt\delta)/\sqrt\delta$ for $\delta>0$, $\arcsin(\sqrt{-\delta})/\sqrt{-\delta}$ for $\delta<0$, and one at zero.

Let $f=\operatorname{Var}(L)/\mu^2-1/8$, $g=\operatorname{Var}_x\mathbb E[L\mid x]/\mu^2$ and $d=\mathbb E(L_+-L_-)^2/(2\mu^2)$, where $L_\pm$ are the specularly paired lengths. The diffuse covariance is $\mu^2g$ by conditional independence, not independence of wall points. The mirror covariance is $\operatorname{Var}(L)-\mu^2d$. Thus
$$
B_p-(1+p)/8=(1+p)f+(1-p)g-pd. \tag{1}
$$
The absolute scaled height $x=\sqrt r\,|x_3|$ at the collision has density $q(x)/S$ by the surface element; $\mu=4/(3S)$. For fixed flight direction $u$, the cosine law projected onto $u^\perp$ is uniform on the projected ellipse, and the directional weight is proportional to its area $\pi q(|u_3|)/\sqrt r$ by linear transformation of the ball. Completing the square along $u$ gives chord length $2\sqrt{1-\rho^2}/q(|u_3|)$ at normalized elliptical radius $\rho$, whose square radius is uniform. Hence $\mathbb E L^2=2J/S$, and
$$
f=\tfrac98(SJ-1)=\tfrac9{16}\delta^2 F,\qquad
F=\int_{[0,1]^2}\frac{(x^2-z^2)^2}{q(x)q(z)(q(x)+q(z))^2}\,dx\,dz.
$$
Indeed symmetrize $q(x)/q(z)-1$. In particular $F(1)=2/45$ (argument $r$), and $f>0$ off the ball.

Use the absolute axial normal component $t=\sqrt r\,x/q(x)$, so $dt/dx=\sqrt r/q(x)^3$ and $q(x)^2=(1+(1/r-1)t^2)^{-1}$. For cosine $c$ and uniform tangent azimuth $\phi$, put
$$
B=c^2t^2,\qquad V=(1-c^2)(1-t^2)\cos^2\phi,\qquad
A_\pm=1+\delta(\sqrt B\pm\sqrt V)^2.
$$
Up to interchange the paired lengths are $2cq(x)/A_\pm$, by the quadratic intersection equation. In particular the difference of denominators squared is $16\delta^2 BV$. Using density $2c\,dc$ and writing angle brackets for the uniform azimuth average gives
$$
d=36 S\delta^2 I,\quad
I=\int_0^1\!\!\int_0^1
\frac{c^3}{\sqrt r\,(1+(1/r-1)t^2)^3}
\left\langle\frac{BV}{(A_+ A_-)^2}\right\rangle dc\,dt.
$$
Consequently $d/f=R(r)=64SI/F$ off the ball, with a nonsingular integral definition at the ball.

## Reduction to 25 nodes

Use $r_j=(5/4)^j$, $-14\le j\le10$. Outside this range $f>3/28$: the endpoint checks are given below and $SJ$ increases away from one on each side. Indeed for $x>z$ the ratio $q(x)/q(z)$ increases with $r$ and crosses one at $r=1$; symmetrize the ratio and its reciprocal. Both reflection branches have mean total length $2\mu$, so discarding the mirror variance gives $B_p\ge(1-p)(1/8+f)>(1+p)/8$ there for $p\le3/10$.

In the central range let derivatives refer to $s=\log r$. For a positive integral, the second derivative of its log equals the average log curvature of the integrand plus the variance of its log slope, under the normalized integrand. Ignore fixed zero sets of measure zero; differentiation is justified by bounded smooth parameter factors on the compact range. Each $\log(1-a+ae^{\pm s})$, $0\le a\le1$, has curvature in $[0,1/4]$. Thus $\log S$ is convex, and $(\log I)''\ge-7/4$ from the three normal factors and four direction factors (the squared axial direction components are in $[0,1]$). In $F$ each $\log q$ and $\log(q(x)+q(z))$ is convex with slope in $[0,1/2]$. Hence the integrand's log curvature is nonpositive and its slope lies in $[-2,0]$, of variance at most one. Therefore $(\log R)''\ge-11/4$. Convex interpolation after adding $11s^2/8$ gives
$$
\sup R\le \max_j R(r_j)\exp\!\left(\tfrac{11}{32}\log^2(5/4)\right) \tag{2}
$$
on the central interval.

## Relative quadrature certificate

The accompanying `spheroids.py` uses Python 3 and `python-flint==0.6.0` with 100-bit Arb balls. Run `python3 -I spheroids.py`. The bounds below concern the exact integral, not a convergence test.

For each node $r\ne1$ choose $l$ with $T_{l+1}((r+1)/|r-1|)>500$, where $T_m$ is the Chebyshev polynomial of the first kind. On either interval with endpoints $1,r$ or $1,1/r$, the reciprocal admits a degree-$l$ polynomial of relative error at most $1/500$. Indeed for endpoints $a<b$ take
$$
P(x)=\frac{1-T_{l+1}((a+b-2x)/(b-a))/T_{l+1}((a+b)/(b-a))}{x}.
$$
The numerator vanishes at zero. At $r=1$ use the constant one. Replace the seven reciprocal factors of $I$ by these polynomials, using the same polynomial for both direction arguments. The resulting integrand is between $(499/500)^7$ and $(501/500)^7$ times the original one.

Set $y=c^2$, so $c^3dc=y\,dy/2$. The modified integrand is polynomial in $t^2,y,\cos^2\phi$ of respective degrees at most $7l+2,4l+3,4l+1$. Indeed the direction product is symmetric under changing either square-root sign, of total degree at most $4l$ in $B,V$; the normal factors add $3l$ in $t^2$. Use these positive rules:

* For $t$ take the positive half of the $2\lfloor(7l+4)/2\rfloor$-point Gauss–Legendre rule on $[-1,1]$, using evenness.
* For $y$ take $\lfloor(4l+5)/2\rfloor$ Gauss–Legendre nodes mapped to $[0,1]$.
* Average at $\phi=(2i+1)\pi/(4m)$, $0\le i<m=\lfloor(4l+3)/2\rfloor$. Midpoint averaging annihilates $\cos(2j\phi)$ for $1\le j<2m$, giving exactness through degree $2m-1$ in $\cos^2\phi$.

Thus the product rule integrates the modified polynomial exactly. By positivity its value $Q$ on the **original** integrand satisfies $I\le(501/499)^7 Q$. The script verifies at both extreme nodes $f>3/28$, and at all 25 nodes $64SQ/F<41/10$, using $F=2(SJ-1)/\delta^2$ away from one. The largest sampled quotient is between $4.0494$ and $4.0495$. Combining with (2) yields
$$
R\le\tfrac{41}{10}(501/499)^7\exp\!\left(\tfrac{11}{32}\log^2(5/4)\right)
<4.290<13/3.
$$
Now (1) and $g\ge0$ give strict positivity of the gap off the ball for $0\le p\le3/10$. On the ball the mirror lengths coincide and the conditional mean is constant, so (1) gives equality.
