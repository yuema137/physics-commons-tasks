# PC-90350: uniqueness up to a scale ratio of 31, and finite-period exclusions beyond it

**Partial result.** In the two-component Hernquist problem of [proposal 3252](https://github.com/OpenRSI-Foundation/physics-commons/issues/3252), four orbits are impossible, indeed the two frequencies determine at most one turning pair, for every mass ratio and every period if

$$
                         1/31\le\beta<1.
$$

There are additional effective exclusions below this range. Put $T=\tau\sqrt{1+\mu}$ and

$$
 B(r)=\frac{1+4/(2r+1)}{(1+1/r)^2},\qquad
 T_-(r,\mu)=r^{3/2}\sqrt{\frac{1+\mu}{B(r)+\mu}}.
$$

The same uniqueness conclusion holds in each of these rows:

| scale | period condition |
|---|---|
| $\beta\ge1/32$ | $T\le T_-(2/5,\mu)$ or $T\ge (17/5)\sqrt{3/5}$ |
| $\beta\ge1/35$ | $T\le T_-(1/4,\mu)$ |
| $\beta\ge1/40$ | $T\le T_-(1/6,\mu)$ |

All statements include critical target levels: the fixed-period derivative is strictly positive in the regions asserted. Neither a limiting orbit nor a sample of periods is used in the proof. The universal at-most-three question remains open outside the proved regions and earlier results.

**Relation to previous work.** Use the regularization of Zhang and Cui's [proposal note, §§2–4](https://github.com/DelicateNorman/three-isofrequency-orbits/blob/a24fb30f34b37de672b6ab6288769ef9e5dd6fc3/proof.md) and their [issue 3385, §§2–3](https://github.com/DelicateNorman/pc-90350-phase/blob/21afe3c1e1db2902521d88dd4d5d95386d6aa7b1/submission/proof.md). They prove an all-period sufficient condition
$2\sqrt\beta[(\mu/\beta)^{1/4}+(\beta/\mu)^{1/4}]\ge1+\beta$, which for $\mu=\beta$ stops at the scale ratio $7+4\sqrt3$. They also prove a long-period three-orbit theorem. [Issue 6815](https://github.com/OpenRSI-Foundation/physics-commons/issues/6815) corrects references for a different, nonquantitative finiteness claim; that claim is not used. Here we retain two positive contributions from motion along the period curve: the change of the relative component weights and the curvature term from the angular anomaly. A quantitative period-slope bound and a weighted average estimate reduce the proof to a two-variable rational certificate independent of mass.

For example, $\mu=\beta=1/32$, $T=2/5$ satisfies the first row ($T_-(2/5,1/32)>0.47$) but neither the previous mass condition nor the proposal's short-period test $T^{2/3}\le2\beta/(\beta^{-1/2}-\beta^{1/2})$. The scale-only theorem also covers $\mu=\beta=1/31$ at $T=1$ and at every other positive $T$.

## 1. Coordinates and the period slope

Consider $\Phi(r)=-1/(r+1)-\mu/(r+\beta)$, $0<\beta<1,\ \mu>0$, with positive angular momentum and $0<a<b<\infty$ the distinct turning radii. Scale the masses to $(m_1,m_2)=(1,\mu)/(1+\mu)$ and use $(d_1,d_2)=(1,\beta)$. This changes the period variable to $T$ and preserves the unwrapped angular advance $q$. Set

$$
 R=(a+b)/2,\quad e=(b-a)/(b+a),\quad z=1-e^2,\quad y=Rz,
 \quad x=1+e\cos\theta,\quad \delta_i=d_i/R.
$$

Brackets denote uniform averaging on $0\le\theta\le\pi$. Write

$$
 F=\sum_i m_i F_i,\qquad F_i=\frac{z+2\delta_i x/(x+\delta_i)}{z+2\delta_i+\delta_i^2},
 \qquad T=R^{3/2}\langle x F^{-1/2}\rangle.
$$

For the angle put $D_i=y^2+2d_i y+d_i^2z$,
$\alpha_i=(m_i/D_i)/\sum_j(m_j/D_j)$ and

$$
 u_i=\frac{d_i}{y+d_i x},\qquad K=\sum_i\alpha_i u_i,\qquad
 q=\langle(1+2K)^{-1/2}\rangle .
$$

These are the two regular averages of the cited notes: the time anomaly uses $r=Rx$ and the angle anomaly $r=y/x$, after factoring the radial speed squared as $(b-r)(r-a)F(r/R)/(Rr^2)$. The integration variables in the two averages are independent. All differentiations below are in the regular interior $0<z<1$.

At fixed $z$, $T$ increases from zero to infinity in $R$ with $\partial_{\log R}\log T\ge1/2$, since $\partial_{\log R}\log F_i\le2$. Thus at fixed $T$ there is a single curve $R(z)$. We need an explicit lower bound for

$$
 \gamma=\frac{d\log z}{d\log y}\bigg|_T .
$$

**Slope lemma.** On this curve $dy/dz>0$ and

$$
 \gamma>g(z):=\frac{1}{1+\max(1/5,\sqrt{z/(8+z)})}.
 \tag{1}
$$

First, at fixed coefficients, $f=x/\sqrt F$ is increasing and concave. Indeed put $v_i=x(F_i)_x/F_i$, use weights $m_i F_i/F$ denoted by an overbar, and note $0<v_i\le\delta_i/(x+\delta_i)$. Then $xf'/f=1-\overline v/2$ and

$$
 -x^2 f''/f=\overline{v_i\delta_i/(x+\delta_i)}-\tfrac34\overline v^{\,2}>0
$$

where the last square is the square of the mean. By integration by parts the anomaly contribution to $\partial_{\log z}\langle f\rangle$ is $-(z/2)\langle\sin^2\theta\,f''\rangle>0$.
Write $A=\partial_{\log R}\log T|_z$ and $D=\partial_{\log z}\log T|_R$. We have $A-D>0$: at fixed $y$ the numerator of each $F_i$ increases in $z$ at fixed $x$, and its denominator has logarithmic derivative at most two. Thus the explicit contribution to $\partial_{\log z}\log T|_y$ is at most $-3/2+1$. The anomaly adds at most $1/6$ by $-x^2 f''/f\le\overline v-3\overline v^{\,2}/4\le1/3$ and $z\sin^2\theta\le x^2$. This proves $D-A<0$ and $\gamma=A/(A-D)$.

For any $0\le c\le5$, with $x$ held fixed,

$$
 (\partial_{\log R}+c\partial_{\log z})\log F_i
 \le 2+c\,\frac z{z+2x}.
 \tag{2}
$$

It suffices to prove this for $c=5$ since the coefficient of $c$ on the left minus that on the right need not be positive but the inequality for $c=0$ is already known. Put $w=z/x,\ t=\delta_i/x$. For $c=5$ the left side minus the right is

$$
 \frac{10w+(8w-4)t}{(1+t)(w+(w+2)t)(w+2)}
 -\frac{7w+2t}{w+2t+xt^2}.
$$

Raise the first numerator to $10w+8wt$ and replace $x$ by 2 in the last denominator. On clearing denominators the second fraction minus the first has coefficients in ascending $t$ powers

$$
 7w^3+4w^2,\quad14w^3+36w^2+12w,\quad
 7w^3+32w^2+4w+8,\quad 2(w-2)^2 .
$$

The inequality passes to $\log F$ by averaging. Weighting by increasing $f$ can only lower the mean of the decreasing $z/(z+2x)$, whose unweighted mean is $\sqrt{z/(8+z)}$ by the elementary integral of $1/(a+b\cos\theta)$. Hence

$$
 A+cD>\tfrac12(1-c\sqrt{z/(8+z)})
$$

for $c>0$ using the positive anomaly term. Taking $c=\min(5,\sqrt{(8+z)/z})$ proves (1).

## 2. A mass-independent obstruction to reversal

Write $\alpha=\alpha_1$, $t=y+x$, $s=y+\beta x$, $\Psi=(1+2K)^{-3/2}$ and $M_j=\sum_i\alpha_i u_i^j$. Take derivatives in $\log y$ along the period curve. At fixed $x$,

$$
 \frac{dK}{d\log y}=-\frac{\alpha y}{t^2}
 -\frac{(1-\alpha)\beta y}{s^2}
 +\frac{\alpha(1-\alpha)y}{ts}C_\gamma ,
$$

where $C_\gamma=(1-\beta)d\log(D_2/D_1)/d\log y$. Using $D_i=z(a+d_i)(b+d_i)$ gives

$$
 C_\gamma=(1-\beta)^2
 \frac{ab(a+b)+(2-\gamma)(1+\beta)ab+(1-\gamma)\beta(a+b)}
 {(a+1)(b+1)(a+\beta)(b+\beta)}.
$$

In particular $C_\gamma<C_g$ by (1). In $y,z$ the latter is

$$
 C_g=\frac{(1-\beta)^2 y[2y^2+(2-g)(1+\beta)yz+2(1-g)\beta z]}
 {(y^2+2y+z)(y^2+2\beta y+\beta^2z)}. \tag{3}
$$

The derivative of $q$ is the average of $-\Psi\,dK/d\log y$ from fixed $x$ **plus**

$$
 \frac{\gamma z}{2}\left\langle \sin^2\theta\,\Psi
 \left(2M_3-\frac{3M_2^2}{1+2K}\right)\right\rangle .
$$

This is the same integration by parts as above. By $M_2^2\le K M_3$, $K\le1/t$ and $M_3\ge\alpha/t^3$, the expression in parentheses is at least $\alpha(2t+1)/(t^3(t+2))$.

Let $H=\Psi/t^2$, use $\mathbb E_H$ for the average weighted by $H$, and set $W=1/\mathbb E_H(t/s)$. Since
$(\log H)'=3M_2/(1+2K)-2/t<0$ in $x$, whereas $t/s$ increases concavely, we have
$W\ge w_0=(y+\beta)/(y+1)$ by opposite ordering and Jensen.

**Angular estimate.** Put $t_0=1+y$ and $D_0=1-(1-z)/t_0^2$. Then

$$
 \frac{\gamma z}{2y}
 \frac{\langle\sin^2\theta\,\Psi t^{-3}(2t+1)/(t+2)\rangle}{\langle H\rangle}
 \ \ge\ G:=\frac{g z(2y+3)}{4y(1+y)(y+3)}D_0^{3/2}.
 \tag{4}
$$

For the numerator, $J(x)=\Psi t^{-3}(2t+1)/(t+2)$ is log-convex:

$$
 (\log J)''=\frac3{t^2}-\frac{6M_3}{1+2K}
 +\frac{6M_2^2}{(1+2K)^2}-\frac4{(2t+1)^2}+\frac1{(t+2)^2}.
$$

Multiplying by $t^2$ and using $t M_3\le M_2$ bounds this below by $2-6l+6l^2>0$ with $l=tM_2/(1+2K)$. The $\sin^2$-weighted mean of $x$ is 1, so the numerator average is at least $J(1)/2$.

For the denominator, $(1+2K(x))/(1+2K(1))$ is a convex combination with constant weights of $1,t_0/t,(y+\beta)/s$. Apply convexity of the power $-3/2$. Thus $H/H(1)$ is bounded by a convex combination of expressions

$$
 (1+h\cos\theta)^{-2}(1+k\cos\theta)^{3/2},
 \qquad h=e/t_0,\quad 0\le k\le h .
$$

Indeed $\beta e/(y+\beta)\le h$. The mean is convex in $k$, so its maximum is at an endpoint. At zero it is $(1-h^2)^{-3/2}$ by differentiation of the elementary integral above. At $h$ it is the mean of the fourth root of $(1+h\cos\theta)^{-2}$, no greater by Jensen since the latter unrooted mean is at least one. This proves $\langle H\rangle\le H(1)D_0^{-3/2}$, hence (4).

Divide the advance derivative by $y\langle H\rangle$ and use $\mathbb E_H[(t/s)^2]\ge1/W^2$. If it is nonpositive, necessarily

$$
 C_g>\frac{(1+G)W}{1-\alpha}+\frac{\beta}{\alpha W}
 \ \ge\ (1+G)W+\frac{\beta}{W}+2\sqrt{\beta(1+G)} .
$$

Consequently it is sufficient for strict increase to verify

$$
 C_g\le \mathcal B:=2\sqrt{\beta(1+G)}
 +\min_{w\ge w_0}\left((1+G)w+\frac\beta w\right).
 \tag{5}
$$

This is a pointwise test along a fixed-period family; it does not suppose that fixed-$z$ partial derivatives are positive.

## 3. Monotonicity and exact finite certificate

At fixed $y,z$, $\mathcal B$ increases with $\beta$ because both the objective and lower constraint do. Conversely $C_g$ decreases: in the turning-radius formula remove the positive factor $(1-\beta)^2/((a+1)(b+1))$, leaving $(A+B\beta)/(ab+(a+b)\beta+\beta^2)$, where $A=ab(a+b+2-g)$, $B=(2-g)ab+(1-g)(a+b)$. The constant coefficient of the numerator of its derivative is
$B ab-A(a+b)=ab[(2-g)ab-(a+b)^2-(a+b)]<0$, and the other coefficients are negative. It therefore suffices to check the smallest $\beta$ of each row.

For $y\ge8$, dropping the negative $\gamma$ term gives
$C_g\le (1-\beta)^2\sum_{r=a,b}r/((r+1)(r+\beta))\le4/y\le1/2<4\sqrt\beta\le\mathcal B$.
The companion `hernquist.py` checks $[0,8]\times[0,1]$ by rational bisection in $(y,z)$ with only the physical interior required. Run `python3 -IB hernquist.py` (standard library, assertions enabled).

On $[l,r]\times[p,q]$ take a lower bound on $g$ at $q$ (the square root in its denominator is rounded up). In (4) replace $z$ by $p$, the increasing factor $(2y+3)/(y+3)$ and $D_0$ by their lower-end values, and $y(1+y)$ in the denominator by $r(1+r)$. Use $w_0(l)$ in the constraint in (5). The minimum is at this endpoint if $(1+G)w_0(l)^2\ge\beta$ with the lowered $G$, otherwise at the unconstrained minimum. All positive square roots are rounded down on a $10^{-12}$ grid except as specified for $g$. This gives the constant lower bound `H` on $\mathcal B$ for the cell.

Subtract the numerator of (3) with lowered $g$ from `H` times its denominator. Substitute $y=(l+rv)/(1+v)$ and multiply by $(1+v)^4$. For each power of $v$ the resulting coefficient is $d_0+d_1z+d_2z^2$ as in `certify`. Substituting $z=(p+qu)/(1+u)$ and multiplying by $(1+u)^2$ gives three coefficients. The code checks they are nonnegative (the middle one divided by two). This suffices for all $u,v\ge0$ and extends to the cell endpoints by continuity of the polynomial. No division at $y=z=0$ is needed.

The output columns are scale denominator, lower and upper $R$ cutoffs, and (certified leaves, leaves entirely inside the omitted open $R$ interval, maximum depth):

```text
31 None None (279, 0, 16)
32 2/5 6/5 (918, 283, 24)
35 1/4 None (302, 205, 23)
40 1/6 None (113, 116, 19)
```

The first row proves strict increase everywhere. In the second row any nonpositive derivative requires $2/5<R=y/z<6/5$; in the last two rows respectively $R>1/4$ and $R>1/6$ are necessary. The omitted cells satisfy the indicated strict inequalities on their entire physical part. Failure to certify at the depth limit raises an error.

## 4. Converting radius cutoffs to periods

At fixed $z$, $T$ increases strictly with $R$. At $R=r$ we have $F_2\le1$ and $F_1\le B(r)$ by increasing $x$ to 2 then $z$ to 1 in the first component. Thus $T(r,z)\ge T_-(r,\mu)$ since $\langle x\rangle=1$. Also $F_i\ge2x/(2+1/r)^2$ by dropping the common $z$ in numerator and denominator and using $x\le2$, $\delta_i\le1/r$. Hence $T(r,z)\le(2r+1)\sqrt{r/2}$ by concavity of the square root. In particular $T\ge (17/5)\sqrt{3/5}$ implies $R\ge6/5$. This proves the stated period conditions. Since $y$ is strictly increasing with $z$, positivity throughout the corresponding curve yields at most one preimage, including for data at any putative critical level.
