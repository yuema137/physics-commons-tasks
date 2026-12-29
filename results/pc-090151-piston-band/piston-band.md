# A slow-velocity band improves the mechanical entropy deficit

**Partial result for [PC-90151](https://github.com/OpenRSI-Foundation/physics-commons/issues/1695).**
Write $b=c_\epsilon$ for the slow clock, $\beta_a=1/T_a$,
$\delta=\beta_R-\beta_L>0$, and $j=A_\epsilon(S)$. For the specified
preparation, at sufficiently small depths and $S\ge A/\delta^2$,
$$
 j\le C_* - c\,\delta b + C/(\delta S). \tag{1}
$$
Constants can be chosen uniformly as both temperatures approach the
same positive finite value, with the other data fixed. Here $C_*$ is
the two-marginal ceiling of [Yu and Qian, 3661](https://github.com/OpenRSI-Foundation/physics-commons/issues/3661).
This improves the order $\delta b^2$ deficit of
[Feng-Yuan Kuang, 5586, v1](https://github.com/fykuang02/PC-90151/blob/18070867c6c267c9c99d8f34e9b1568421c8c436/README.md)
(K below). The gain still vanishes with depth. Neither the inner
long-time limit nor interchange is proved.

We retain K's signed-position entropy and first transport test. The
new ingredients are a homogeneous marginal perturbation and a second
transport test localized to $|v|\le b$, where the slow-time streaming
speed is bounded. No regularity or existence of an optimizing density
is needed.

## Entropy slack

Use K's notation: $m$ is the time-averaged right energy law, $\gamma$
the right bath energy law (gamma with shape $1/2$ and scale $T_R$),
$w(x,y)=1+\sqrt x+\sqrt y$, and
$$
 g(x)=\int (x-y)w(x,y)\,\gamma(dy),\qquad k=m(g).
$$
Let $D(m)$ be the relative entropy of $m(dx)w(x,y)\gamma(dy)$
against its swap, and $F_R(q)$ its infimum at output $q$ over
probabilities of finite $3/2$ moment. $F_L$ is the corresponding
left cost with input sign. Put $U(q)=F_L(q)+F_R(q)-\delta q$;
$C_*$ is the positive root. Let $\mu$ be the averaged law of the
end piston position $u$ measured from its left wall and signed
velocity $v$, $\lambda$ its position law, and $\mu_*$ the product
of $\lambda$, energy law $m$ and uniform sign, with $x=v^2/2$.
Write $E=\mathcal H(\mu\mid\mu_*)$.

We recall exactly the prior estimates used. By K (2),(3),(5) and
the scalar estimates following (6), $m(x^{3/2})\le C$, $m=f\gamma$
with $f>0$ almost everywhere, and for any $\beta>0$
$$
 F_L(j)+D(m)+E\le D_0(\beta)/S+(\beta-\beta_L)j+(\beta_R-\beta)k,
$$
where $D_0$ is bounded on compact positive inverse-temperature intervals.
It suffices to take $j\ge C_*/2\ge c\delta$; also $j\le B_L$,
the maximum left input drift. On $[C_*/2,C_*]$,
$U(j)\ge-C\delta(C_*-j)$; above the root $U(j)\ge c\delta(j-C_*)$.
The right cost has secant slopes bounded above on $[0,B_L]$ by
$b'<\beta_R$ with a uniform gap near equilibrium.

Choose $t=F'_{R,-}(j)$. Then $c\delta\le t\le b'$:
indeed $t\ge F_R(j)/j\ge c j$ by K (6) applied to $g$ with
its small parameter proportional to $j$ (the gamma mean is zero
and $j$ is bounded). Put $P=tj-F_R(j)\ge0$. The supporting line
also holds at negative flux since there $tq-P\le0$. Hence for
any nonnegative finite measure $\nu$ with finite $3/2$ moment,
$$
 \mathcal L(\nu)=D(\nu)-t\nu(g)+P\nu(1)\ge0,
$$
by homogeneity, using the same pair entropy for finite measures.
Taking $\beta=\beta_R-t$ gives the retained slack
$$
 U(j)+E+\mathcal L(m)\le C/S. \tag{2}
$$

## The marginal cost of filling the slow band

Set $I=[0,b^2/2]$, $p=m(I)$, $q=\gamma(I)\asymp b$, and
$$
 a(x)=\int w(x,y)\gamma(dy),\quad d(x)=\int w(x,y)m(dy),\quad
 R=\int_I (a f-d)\,d\gamma .
$$
On $I$, $1\le a,d\le C$ and $g\le-c_0<0$ for small enough $b$.
For $0<s\le1/2$ multiply $f$ on $I$ by $1-s$, without
renormalizing, to obtain $m_s$. We claim
$$
 \mathcal L(m)\ge s(2R+c_0 t p)-Cs^2(p+q). \tag{3}
$$
Indeed $D(m)=\iint w f(x)\log(f(x)/f(y))\,d\gamma(x)d\gamma(y)$.
The negative derivative at zero of $D(m_s)$ is
$$
 \int_I\left[a f\log f - f\int w(x,y)\log f(y)\,\gamma(dy)
                       +a f-d\right]\,d\gamma(x).
$$
Jensen bounds the inner logarithmic integral above by $a\log(d/a)$.
Since $z\log(z/y)\ge z-y$, this derivative with reversed sign is
at least $2R$. The second derivative is bounded by $C(p+q)$:
only cross-band pairs contribute, with factors $f(x)/(1-s)$
for $x\in I,y\notin I$ and $f(x)/(1-s)^2$ for $x\notin I,y\in I$
besides the kernel. All expansions are integrable: K (5) controls
weighted $f\log f$, and finite pair entropy then controls the negative
part of $\log f$ with weight $d$, the positive part being bounded by
$f$ with the same weight. The linear terms add at least $c_0tp$ to
the negative derivative. Now $\mathcal L(m_s)\ge0$ proves (3).

## A transport test with bounded streaming speed

Let $\lambda_0=\sqrt{4\rho^2-1}$ and $\psi(u)=(u-\lambda_0/4)_+^2$.
By K (9) and its ensuing position estimate, unless $E$ exceeds a
fixed positive constant, $\lambda(\psi)\ge c>0$ for $A$ large.
The excluded case already gives the required slack. Test the actual
motion with $\psi(u){\bf1}_I(x)$. It vanishes at contacts and is
unchanged by wall reflections. The energy indicator is constant
on free flights and needs no velocity differentiation. The sum of
streaming and bath terms is
$$
 G=\psi'(u)(v/b){\bf1}_I(x)+
 \psi(u)\left[\int_I w(x,y)\gamma(dy)-a(x){\bf1}_I(x)\right].
$$
Thus $|\mu G|\le C/S$ by the bounded endpoint terms and
$\mu_*G=-\lambda(\psi)R$ by sign symmetry. Since
$|G|\le C({\bf1}_I(x)+q(1+\sqrt x))$, both second moments are
bounded by $C(p+q^2)$ by the shared energy marginal. Cauchy-Schwarz
on the difference of square roots and the entropy bound on squared
Hellinger distance give
$$
 |R|\le C\sqrt{E(p+q^2)}+C/S. \tag{4}
$$

If $p\le\eta q$ for a sufficiently small fixed $\eta>0$, then
$R\le-q/2$, so (4) gives $E\ge c q-C/S$ by Young's inequality.
Otherwise $p+q\le C p$. Inserting (4) into (3) and absorbing
$Cs\sqrt{Ep}$ by $E/2+Cs^2p$ gives
$$
 \mathcal L(m)+E/2\ge c_0stp-Cs^2p-C s/S.
$$
Choose $s$ a sufficiently small fixed multiple of $t$ (bounded above).
In either case $E+\mathcal L(m)\ge c\delta^2 b-C/S$.
By (2), $U(j)\le-c\delta^2 b+C/S$. Below the root this gives
(1) by the stated slope estimate. Above the root it first gives
$\delta^2 b\le C/S$ and $j-C_*\le C/(\delta S)$, hence (1)
after enlarging the remainder constant. The range $j<C_*/2$
is immediate from $C_*\ge c\delta$.
