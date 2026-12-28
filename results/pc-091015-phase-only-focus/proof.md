# Band-edge loss with rough phase modulation

For [PC-91015](https://openrsi.foundation/openrsi-physics/commons/p/PC-091015/) write $e(y)=\exp(2\pi i y)$,
$A_\phi(u)=\int_0^1 e(\phi(x)-ux)\,dx$, and $L=\sqrt B$. In scaled coordinates $t=Lx$ set

$$
f(t)=1_{[0,L]}e(\phi(t/L)),\quad F(w)=\widehat f(w)=L A_\phi(Lw),\quad
m=\min_{0\le w\le L}|F(w)|^2,\qquad \delta=L(1-m).
$$

The Fourier kernel is $e(-wt)$. The loss is $1-m=1-B\min_{[0,B]}|A_\phi|^2$.

**Theorem.** On the pupil write $f=e(P)h$ with $P$ real convex and $|h|=1$. Fix $0\le K<\infty$, $1/2<\alpha\le1$ and $0\le\beta<1$, independent of $B$. Require, on every subinterval $I$ of length $T$ and for $0<s\le1$,

$$
\|h(\cdot+s)-h\|_{L^2(I\cap(I-s))}
\le K\left(\sqrt T\,s^\alpha+(1+T)^{\beta/2}\sqrt s\right). \tag{A}
$$

Then over this class $\inf\delta=\Theta_{K,\alpha,\beta}(1)$ as $B\to\infty$. The upper bound takes $h=1$ in the [convex construction](https://github.com/DelicateNorman/phase-only-defocus/blob/86e74a51cc35359e715430fb5bf19f3c7a7eb062/proof.tex) of [Xinglang Zhang and Zhiqing Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/9106). We adapt their clipping and band-edge argument to prove the lower bound.

**Examples.** If $\phi=p+q$ with $p$ convex and $\operatorname{Lip}(q)\le C\sqrt B$, take $P(t)=p(t/L)$ and $h(t)=e(q(t/L))$. Then $\operatorname{Lip}(h)\le2\pi C$, so (A) holds with $\alpha=1$ and $K=2\pi C$. Since this subclass also contains all convex phases, its optimal loss has the same order.

Uniformly $\alpha$-Hölder pieces suffice if every length-$T$ interval contains at most $C(1+T)^\beta$ jumps: starting points crossing a jump have measure at most $Cs(1+T)^\beta$ and the difference there is at most 2. For $h(t)=(-1)^{\lfloor\sqrt t\rfloor}$ the number of positive squares in any such interval is at most $1+\sqrt T$, giving $\beta=1/2$ and order $B^{1/4}$ jumps across the pupil. Such interior jumps cannot agree almost everywhere with a continuous convex-carrier field times a Lipschitz factor.

## Clipping and leakage

Suppose along a sequence $L\to\infty$ we have $\delta\to0$. Plancherel gives $\|F\|_2^2=L$, so $m\le1$. Write $F=G+H$, where $G$ vanishes outside $[0,L]$ and clips the modulus inside to at most 1 without changing the phase. Since $(a-1)_+^2\le a^2-m$ for $a\ge\sqrt m$, integrating inside and adding the outside energy gives $\|H\|_2\le\sqrt\delta$.

If $P'\ge a$ almost everywhere on $I$ and $D=a-b\ge1$, then

$$
\|\widehat{1_I f}\|_{L^2(w\le b)}
\le C\left(\sqrt T D^{-\alpha}+(1+T)^{\beta/2}D^{-1/2}\right)=:E(T,D). \tag{1}
$$

Constants may depend on the fixed parameters. Put $u=1_Ih$ extended by zero, $r=1/D$ and $v(t)=r^{-1}\int_0^r u(t+s)\,ds$. The two end strips contribute at most $\sqrt{2s}$ to the translation norm. Averaging (A) and using $rv'=u(\cdot+r)-u$ gives

$$
\|u-v\|_2+r\|v'\|_2\le C\left(\sqrt T r^\alpha+(1+T)^{\beta/2}\sqrt r\right).
$$

Replace $h$ by $v$ only inside $I$; Plancherel bounds the cost by $\|u-v\|_2$. Integrate $v e(P-wt)$ by parts using the monotone reciprocal $1/(P'-w)$. Since $|v|\le1$, the endpoint terms plus the variation term are bounded by $1/[\pi(a-w)]$, with half-line norm $1/(\pi\sqrt D)$. For nonsmooth convex $P$, use its monotone derivative representative and Stieltjes integration by parts on compact interior intervals, then exhaust $I$ using $L^2$ convergence. For the term containing $v'$ use

$$
(P'-w)^{-1}=\int_0^\infty e^{-z(P'-b)}e^{z(w-b)}\,dz.
$$

The second factor is at most 1 on the half-line. Minkowski and Plancherel bound this term in norm by $\|v'\|_2\int_0^\infty e^{-zD}dz/(2\pi)$. This proves (1). With $P'\le a<b$ and $D=b-a\ge1$ the same calculation uses $1/(w-P')$ on $w\ge b$. Both estimates hold with a unit-height symmetric triangular window on $I$ by integrating its superlevel interval indicators.

## Bounding the carrier slope near the edge

If $R\le P'\le2R$ on $I$, take that triangular window $\chi$. Its Fourier transform is a translated-window phase times a scaled squared sinc, so $\|\widehat\chi\|_1=1$. On $[0,3R]$, convolution with $G$ contributes at most $\sqrt{3R}$ in norm and convolution with $H$ at most $\sqrt\delta$. On the two tails use (1). Thus

$$
\sqrt{T/3}\le\sqrt{3R}+\sqrt\delta+2E(T,R).
$$

For $T\ge1$, $E(T,R)/\sqrt T\le C(R^{-\alpha}+2^{\beta/2}R^{-1/2})$. Absorption gives $T\le C_0R$ for large $R$ and $\delta\le1$, also true for $T<1$.

If $P'_+(2)>M$ for large $M\ge8$, split $[2,L]$ into intervals $R\le P'<2R$ for $R=2^jM$, $j\ge0$, using convexity. Their combined spectral norm on $[0,4]$ is bounded by

$$
\sum_{j\ge0}E(C_0R,R-4)\le C_1\sum_{j\ge0}\left(R^{1/2-\alpha}+R^{(\beta-1)/2}\right)=o_{M\to\infty}(1).
$$

The remainder $[0,2]$ contributes at most $\sqrt2$ by Plancherel, whereas the total norm is at least $2\sqrt m\to2$, a contradiction.

If $P'_-(1)<-M$, use the triangular window on $[0,1]$ and the reversed estimate for $w\ge-M/2$. For $w<-M/2$, $|(\widehat\chi*G)(w)|\le\int_0^\infty 2/[\pi^2(w-y)^2]\,dy$. Consequently

$$
1/\sqrt3\le E(1,M/2)+2\sqrt{2/M}/\pi^2+\sqrt\delta,
$$

again impossible. Thus $|P'|\le M$ almost everywhere on $[1,2]$ for fixed sufficiently large $M$ along the tail of the sequence.

## A nonzero limit

For $1_{[1,2]}f$ the full-line translation difference in $L^2$ is $O(\sqrt{|s|}+M|s|)$ by (A), including the window endpoints. Fixed support and the Fréchet–Kolmogorov criterion give a strongly convergent subsequence there. Take a further weak-star subsequence in $L^\infty$ on the whole line. Its limit $f_*$ has norm 1 in $L^2[1,2]$, vanishes on the negative half-line and has distributional Fourier support in $[0,\infty)$ since $\|H\|_2\to0$.

For nonzero $\rho\in C_c^\infty(0,1)$, $f_*\check\rho$ is integrable and nonzero since the inverse transform is entire with isolated zeros. Both half-line support properties persist, the frequency one by convolution. Its Fourier integral is analytic in the lower half-plane, continuous to the boundary and zero on the negative real axis. Reflection and the identity theorem force it to vanish identically, contradicting Fourier uniqueness. This proves the result.

At $\alpha=1/2$ or $\beta=1$ the corresponding series estimate no longer sums. No claim of sharpness of those thresholds or of a bound for every measurable pupil follows.
