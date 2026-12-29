# Strict reverse Robin comparison on Cartesian products of convex domains

**Theorem.** Let $U\subset\mathbb R^a$ and $V\subset\mathbb R^b$ be bounded open convex domains, $a,b\ge1$, and $B$ an equal-volume ball in dimension $d=a+b$. For every $\beta>0$,
$$
\lambda_1^{-\beta}(U\times V)<\lambda_1^{-\beta}(B).
$$
No comparison with a ball is assumed for either factor. One may group any number of orthogonal factors into two. The result is partial for [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/7740); it does not cover general indecomposable convex domains or general simply connected planar domains.

We use the mixed-shell comparison of [Gavitone, Krejčiřík and Paoli, Lemma 1](https://arxiv.org/abs/2606.24341). The point is to obtain a uniform estimate for each factor with only **half** the quadratic coupling term, and pay for the linear losses by the volume ratio of a product of balls to a ball. The [earlier submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/8592) includes boxes, not required as input here. See also [Laugesen, Theorem 3.1(ii)](https://arxiv.org/abs/1905.07658) for optimization among boxes, and [Ferone, Nitsch and Trombetti](https://arxiv.org/abs/1307.3788) for local comparison. We make no novelty claim for boxes.

## 1. The factor estimate

Write $\omega_k$ for unit ball volume and $E(D)=-\lambda_1^{-\beta}(D)$. If $D$ is convex in dimension $k$ and $|D|=\omega_k R^k$, then
$$
E(D)\ge \frac{\beta^2}{2}+(k-c_k)\frac{\beta}{R},
\qquad c_2=\frac{11}{100},\quad c_3=\frac3{20},\quad
c_k=\frac14\ \text{otherwise}. \tag{1}
$$
Scale to $R=1$. For $k\ge2$, set $y=|\partial D|/(k\omega_k)\ge1$. The cited shell lemma bounds $E(D)$ from below by the negative of the lowest mixed eigenvalue on $l<r<h$, with $h=y^{1/(k-1)}$, $h^k-l^k=1$, outer Robin parameter $-\beta$ and inner Neumann condition. For $l=0$ take the ball. For $k=1$ use the half-interval $[0,1]$ with $l=0,h=1,y=1$ and even extension.

For a radial trial $u$ with $u'=\beta v u$ and $v(h)=1$, integration of $(r^{k-1}vu^2)'$ gives
$$
\frac{E(D)}{\beta}\ge
\frac{\int_l^h(v'+(k-1)v/r+\beta v^2)u^2r^{k-1}\,dr
       +l^{k-1}v(l)u(l)^2}{\int_l^h u^2r^{k-1}\,dr}.
$$
Use $l^0=1$. No Neumann condition on trials is necessary. Taking $v=1$ gives
$$
E(D)/\beta\ge \beta+B,\qquad B=(k-1)/h .
$$
Next take $v=y(r^k-l^k)/r^{k-1}$, interpreted by continuity at zero. It increases from zero to one and its radial divergence is $ky$. Since $u^2$ and $v^2$ are increasing, their covariance in normalized radial volume is nonnegative. Changing variable to $x=r^k-l^k$ therefore gives, for $k\ge2$,
$$
E(D)/\beta\ge A+\beta J_k(y),\qquad A=ky,\qquad
J_k(y)=\int_0^1\frac{x^2\,dx}{[1-y^{-k/(k-1)}(1-x)]^{2(k-1)/k}} .
$$
For $k=1$ the same estimate holds with $A=1,J_1=1/3$. In every case $J_k\ge1/3$. Taking three quarters of this last bound with $J_k$ replaced by $1/3$ and one quarter of the exponential bound yields
$$
E(D)/\beta-\beta/2\ge (3A+B)/4\ge k-1/4. \tag{2}
$$
Indeed the right side before minimization increases in $y\ge1$ for $k\ge2$.

For the two exceptional dimensions use
$$
J_k(y)\ge\frac{k}{k+2}-\frac{k^2}{k+2}(y-1).
$$
To see this, apply the tangent inequality for the negative power at denominator base $x$, use $1-y^{-k/(k-1)}\le k(y-1)/(k-1)$ and integrate $x^{2/k}-2(y-1)x^{2/k-1}(1-x)$.

For $k=3$ and $y\le1.05$ this gives $J_3\ge0.51$, enough for (1). For $y\ge1.05$ use $(3A+B)/4\ge(9\cdot1.05+2/\sqrt{1.05})/4>2.85$. For $k=2$ and $y\ge1.11$ use $(6\cdot1.11+1/1.11)/4>1.89$. Otherwise write $\delta=y-1\in[0,0.11]$. We have
$$
E(D)/\beta-\beta/2\ge
\max(A-\delta\beta,B+\beta/2)
\ge A-\frac{\delta(A-B)}{1/2+\delta}.
$$
The last step takes the intersection of the lines. Since $A-B\le2.22-1/1.11<1.32$, the result is at least $2-0.64\delta>1.89$. This proves (1) by scaling back.

## 2. The volume gain

Normalize $|U\times V|=\omega_d$ and denote the two volume radii by $R_a,R_b$ (separately labeled even when the dimensions coincide). Product trials give $E(U\times V)\ge E(U)+E(V)$, by Fubini on the two face families; their intersection has zero boundary measure. Weighted AM–GM in (1) gives
$$
E(U\times V)\ge\beta^2+d\beta
\left[\frac{\omega_a\omega_b}{\omega_{a+b}}
(1-c_a/a)^a(1-c_b/b)^b\right]^{1/d}. \tag{3}
$$
The bracket exceeds one unless $a=b=1$. Indeed $\omega_a\omega_b/\omega_{a+b}=\Gamma(1+(a+b)/2)/[\Gamma(1+a/2)\Gamma(1+b/2)]$ increases in either index by log convexity. Each correction is at least $3/4$ by Bernoulli. For both dimensions at least two the volume ratio is at least $2$; for one equal to one and the other at least four it is at least $15/8$. The two remaining brackets are
$$
\tfrac32\cdot\tfrac34(189/200)^2>1,\qquad
\tfrac{16}{3\pi}\cdot\tfrac34(19/20)^3>1 .
$$
On the unit ball, completing the square with $\nabla u-\beta x u$ gives $E(B)\le\beta^2+d\beta$, since $|x|\le1$ and $x\cdot n=1$ on the boundary. This proves strict comparison in all dimensions $d\ge3$.

## 3. The rectangle for completeness

With area $\pi$, the interval bounds before averaging in (2) give
$$
E(U\times V)\ge\max(2\beta^2,\; 4\beta/\sqrt\pi+2\beta^2/3).
$$
For $\beta>2$ use the first bound and $E(B)\le\beta^2+2\beta$. For $0<\beta\le2$ we give the short estimate $E(B)\le2\beta+3\beta^2/4$. Indeed set $g(t)=t I_1(t)/I_0(t)$ for the modified Bessel functions; the positive disk eigenfunction $I_0(tr)$ gives $t^2=E(B)$ when $g(t)=\beta$. We have $t g'=t^2-g^2>0$ by the Bessel equation and $I_1<I_0$ from their cosine integrals. By the series $g=t^2/2-t^4/16+O(t^6)$, the difference $D=t^2-2g-3g^2/4$ starts negative. At a zero with $0<g\le2$ one has $tD'=g^2(-1+3g/8)<0$, impossible at a first zero. The second interval bound now strictly beats the disk since $4/\sqrt\pi>2+2/12$. This completes the proof.
