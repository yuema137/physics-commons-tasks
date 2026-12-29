# A split tidal barrier and a countable stiff-layer reduction

PC-91256, v1, partial result. For every star in the question, without a stability cut,
$$
\Lambda>47/50,\qquad
0.94\le\inf_{\rm all}\Lambda=\inf_{\rm layers}\Lambda
\le\inf_{\rm linear}\Lambda<1.11336.
$$
Here the layers have central pressure 1 and $\rho=p+d_i$ with positive rational nondecreasing offsets and finitely many rational pressure breaks. Thus a strict counterexample, if one exists, already occurs among these finite stacks. This does **not** reduce their number of jumps to zero or prove equality with the linear infimum.

I use the variables, continuous jump prescription, vacuum positivity argument and upper trial of Zhang and Cui ([problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/11235), [pinned note](https://github.com/DelicateNorman/causal-tidal-floor/blob/498ea2bcfb68d135f4faa314ed2db0da33c70c20/proof.md)). I use Haoyu Sun's autonomous coordinates, compactness polynomial and vacuum-corrected flow ([submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/12137), [pinned proof](https://github.com/DavetheSlayer/physics-commons-solutions/blob/8efbc6f81ac7824ec263e99ceff31cd3cad938dd/pc-91256/proof.md), sections 2-4). The checker independently replays the requisite compactness inequalities. The new comparison replaces the high-field part of Sun's 0.594 barrier by a bivariate supersolution. Its coefficients were found numerically by linearizing the square from below and fitting on a mesh; no mesh or floating-point assumption enters the certificate.

## Variables and field bound

Use the problem's $u,v,w,D,a,Y$ and dot convention. Put
$$
x=u/(u+v),\quad b=(3u-w)/(w+v),\quad h=(w+v)/(u+v)=(1+2x)/(1+b).
$$
Monotone density and $\rho\ge p+\rho(0+)$ give $v\le w\le3u$, so $1/4\le x\le1$ and $2(1-x)\le h\le1+2x$. Direct differentiation gives
$$
\begin{aligned}
\dot a&=a[(1+a)h+1-2x-2a]=f,\\
\dot x&=h(ax+1-x)-(1+2x)(1-x)=g,\\
\dot b&=a+(2a-3)b+(\rho'-1)a(1+b),\\
\dot Y&=4+8ax-Y^2-LY,\quad L=-3-2ax+[h+2(1-x)](2-a).
\end{aligned}
$$
Only $b$ among $a,x,b,Y$ jumps, upwards in the outward direction.

For clarity here is the replay of Sun's bound $a<A=13401/10000$. Use $E=21/25$ and $H=5b+\sum_{i=2}^6 b^i(c_i+d_ix+e_ix^2)/500$ with `coeff` in `tide.py` from that work. On $[0,E]\times[0,1]$ the checker proves $H_b>0$ and
$$
\{F+H_b[H+(2H-3)b](1+b)\}/b^2>0,\quad
F=H_x(1+2x)[Hx-b(1-x)]-H[(1+H)(1+2x)+(1-2x-2H)(1+b)]
$$
by exact polynomial division (here $Hx$ denotes the product). At $b=E$ it proves $F>0$, $H<A$ and $H(2H+2x-1)-H_x(1+2x)(1-x)>0$. The latter is the slope of $F$ in $b$ with $H,H_x$ frozen at $E$.

Indeed $\delta=H(\min(b,E),x)-a$ has positive inward derivative at contact: multiply by $1+b$ and use the displayed tests on the uncapped and capped sides respectively, including either one-sided derivative at the kink. Here $b>0$ away from the center by strict decrease of density. At the center $a,b\to0$. The lower bound $G=H_b[a+(2a-3)b]+H_xg-f$ for $\dot\delta$ has $\partial_aG=3$ at $a=b=0$ uniformly in $x$. Thus near the center whenever $\delta\le0$, $G(a,b,x)\ge G(H,b,x)-\delta>-\delta$. Since $r\delta\to0$, a negative component cannot start there or later. Jumps cannot reduce $\delta$. This proves the field bound without needing a second-order central expansion of the equation of state.

## The new interior comparison

Write $z=ax=u/D$, $B=4+4z$, $Z=B-Y$, $J(u)=\int_0^u t^4/(1-2t)^3\,dt$. The coefficient $K=[h+2(1-x)](2-a)$ lies between 0 and 6. At $Y=1$ the vector field is $6+10z-K>0$, and its $Y$ derivative near the central limit is negative (limit $-5$), so $Y\ge1$ by comparison from log radius $-\infty$. Also
$$
\dot Z=4w/D^2+KY-(5+6z)Z+Z^2
$$
keeps $Z>0$ from its initial value 3. These bounds preclude poles. In vacuum $\dot Z=-(1/D+Y)Z$ and $Y\ge1$ continues, so $Z$ is integrable in log radius. Then $W=D^3Z/u^5$ obeys $\dot W=WZ$, giving $0<Q(R)=1/W(\infty)=1/(15\Lambda)$ for $Q=u^5/(D^3 Z)-J(u)$. These use the continuous $Y$ at interfaces and the surface, with no second surface correction.

Define $P=\sum_{i=0}^3 a^i(c_i+d_i(1-x)+e_i(1-x)^2)/10^6$ with rows
```
 4000884  -4032213  15000000
 6096337  11006255 -10179013
-3674346 -15000000  -9845637
  232937   5604549   6712471
```
On $0\le a\le A$, $1/4\le x\le1$ the checker proves
$$
P(0,x)>1,\qquad P_a f+P_x g+P^2+LP-4-8ax>0
$$
at both endpoints $h=2(1-x),1+2x$ of the control interval. The second expression is affine in $h$, hence positive throughout. At a first contact from below, $\dot P-\dot Y>0$ contradicts contact. Continuity and the incoming derivative suffice at every jump. Thus $Y<P$ throughout.

Set $Q_0=10/141=1/(15\cdot0.94)$ and $J_N=\sum_{i=0}^{30}\binom{i+2}{2}2^iu^{i+5}/(i+5)\le J$. For $z\ge T=26/25$ put $k=1+2z$, $u=z/k$. The checker verifies
$$
a^2 k^{35}\left[(4+4z-P(a,z/a))(Q_0+J_N(z/k))-z^5/k^2\right]>0
$$
after $a=z+(A-z)y$ on $[T,A]\times[0,1]$. This covers the whole high-field triangle since $z\le a$. As $u^5/D^3=z^5/k^2$, it gives $Q<Q_0$ pointwise there.

For $z\le T$ use Sun's first-contact test only up to $u=T/(1+2T)$. With $s=DZ$, direct differentiation gives
$$
\dot Q=-\frac{u^4 w}{D^5Z^2}\left[s^2-(5-4u)s+4u+\frac{uK}{w}D(4(1-u)-s)\right].
$$
Here $uK/w\ge2-A$ since $u(w+3v)-w(u+v)=v(3u-w)\ge0$, and $4(1-u)-s=DY>0$. Write $m_2=5-4u+(2-A)D$, $c_0=4u+4(1-u)(2-A)D$, $S=D^2(Q_0+J_N)$. The checker proves
$$
m_2 S-2u^5>0,\qquad u^{10}-m_2 S u^5+c_0 S^2>0.
$$
At $Q=Q_0$ one has $s\le u^5/S<m_2/2$, so the bracket is at least $s^2-m_2s+c_0>0$. A first hit from $Q(0+)=0$ is impossible by the incoming derivative. Combined with the high-field test this works for arbitrarily many crossings of the split and proves the stated floor.

## Reduction to rational stiff layers

Rescale $p,\rho$ by $1/p_c$ and $r,m$ by $\sqrt{p_c}$, preserving all dimensionless quantities. For $p_c=1$, approximate the positive monotone offset $\rho-p$ by monotone rational step functions on the uniform pressure grid of mesh $1/n$, for example sample left limits at right endpoints and round upwards to multiples of $1/n$. Merge equal neighbors. The resulting $\rho_n$ converge at all continuity points and are uniformly bounded above and away from zero. Near $p=1$ their oscillations relative to the central limit are uniformly small as the neighborhood shrinks and $n\to\infty$, by one-sided continuity there.

Here are details of continuous dependence at the singular center. Use $s=1-p$, $t=4\pi r^2$, $d=u/t$. Then $v=tp$, $w=t\rho$, $a=t(d+p)/(1-2td)$ and
$$
t_s=\frac{2(1-2td)}{(\rho+p)(d+p)},\qquad
d_s=\frac{t_s}{2t}(\rho-3d),\qquad
Y_s=\frac{t_s}{2t}(4+8ax-Y^2-LY).
$$
For each step law the initial linear segment gives the regular solution (equivalently the usual regular TOV center and regular Riccati branch); later pieces use ordinary continuation with continuous $t,d,Y$. No premature horizon or infinite radius intervenes: up to first zero, the field estimate above on every initial segment gives $1-2td\ge1/(1+2A)$, and $d$ is a weighted density average divided by three, bounded between uniform positive constants. Thus $t_s$ is uniformly bounded above and below by positive constants and $t\asymp s$. Together with $1\le Y<B$ this permits continuation through $s=1$ with finite radius and positive mass.

On any $[\epsilon,1]$ the three functions are uniformly bounded and Lipschitz, so subsequences converge locally uniformly by diagonal extraction; the equations pass to the limit in integral form by dominated convergence. The limiting central data are $t=0,d=\rho_c/3,Y=1$: the average formula gives the $d$ limit, and $L\to3$ uniformly in the joint small-$s$, large-$n$ limit since $(\rho+3p)/(d+p)\to3$. For any fixed $\eta>0$ the vector field at $Y=1+\eta$ is then negative, trapping the regular solutions below that value near the center.

For uniqueness of this limit, return to $t$ as independent variable near zero. For the target law, Lipschitz on its central piece, $d(t)=(2t^{3/2})^{-1}\int_0^t q^{1/2}\rho(p(q))\,dq$. Differences of $d$ are bounded by one third the density Lipschitz constant times the running supremum of pressure differences. The regular equation $p_t=-(\rho+p)(d+p)/(2(1-2td))$ then gives pressure uniqueness by Grönwall. With this background fixed, the difference of two $Y$ solutions has log-radius coefficient $-Y_1-Y_2-L\to-5$, so a bounded central difference must vanish. Ordinary uniqueness in $s$ on subsequent pieces finishes the argument. Thus the entire sequence converges at the surface, and positivity of $Z,Q$ gives convergence of $\Lambda$. The reverse infimum inequality is inclusion.

## Exact replay

Run `python3 -I tide.py` with Python 3.10+ and SymPy. The checker maps each rectangle to the unit square, converts monomials to tensor Bernstein coefficients using $\binom{i}{k}/\binom{n}{k}$, clears denominators by a positive scale, and uses midpoint de Casteljau subdivision. A box passes only when every coefficient is strictly positive, sufficient by the nonnegative partition of unity. The printed accepted box counts in order are `Hb 10`, `inward 25`, `clip 1`, `tail 1`, `field 1`, `center 1`, `soft 43`, `dense 22`, `low1 1`, `low2 1`, `high 1`.
