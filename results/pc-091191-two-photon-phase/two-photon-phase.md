# Temporal phase cannot improve the two-photon optimum

**Partial result.** In the [single-mode stimulated photon addition problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/10719) one has
$$P_2^{\mathbb C}=P_2^{\mathbb R}.$$
In fact every target not real up to constant phase has optimized probability strictly below the real supremum. No assertion is made for $N\ge3$ or about attainment.

I use the reduction and real trial of [Zhang and Cui, §§26 and 29](https://github.com/DelicateNorman/stimulated-mode-loss/blob/700f6b751236a3097f41d490933594b33658fafe/proof.md) and the real/imaginary decomposition in [the previous partial submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/11504). I rederive the identities needed below and do not rely on the disputed exclusion region or Hessian claim. The new steps are the two-scale inequality and a cancellation obtained by projecting onto zero-mean derivatives.

## Reduction

Set $r=s/2$, $F(r)=\sqrt2 f(2r)$, $H(r)=\sqrt2 h(2r)$, and
$U(r)=\int_0^r\bar H(t)e^{-t/2}dt$, $T=U(\infty)$. In the scalar recurrence the zeroth coefficient of $b$ is $\sqrt2 U$. Integrating the first coefficient of $a$ by the integrating factor $e^{r/2}$ and then integrating $b'$ gives
$$A_2=\sqrt2\int F(r)\left[T\bar H(r)-e^{r/2}U(r)(T-U(r))\right]dr.$$
Put $v=e^{-r}$ and $Y(v)=T-U(r)$. Then $Y(0)=0$, $Y(1)=T$, $Y'(v)=e^{r/2}\bar H(r)$, and $\|Y'\|_2=1$. The map onto this class is surjective by the inverse substitution. Optimizing $F$ by Cauchy–Schwarz gives the probability $2\Phi[Y]$ with
$$\Phi[Y]=\int_0^1 |TY'-Y(T-Y)/v|^2\,dv.$$
These calculations extend by density: $\|Y\|_\infty\le\|Y'\|_2$ and Hardy's inequality $\|Y/v\|_2\le2\|Y'\|_2$ give continuity. For real $Y$ the optimizing input can be real.

Write $P=P_2^{\mathbb R}$. A useful bound is $P>0.996$. Indeed take
$Q=1000+2550v+2377v^2+2287v^3+1134v^4-655v^5-2626v^6$
and $Y' = Q/\|Q\|_2$. Integrating monomials gives
$$2\Phi[Y]=47742758341640670156872436743/47907034792293775715455511946.$$

Rotate so $T\ge0$, and write $Y=u+iw$, $u=Tv+\eta$, with $\eta,w\in H^1_0(0,1)$ real. Set $\gamma^2=\|\eta'\|_2^2$, $a=T^2+\gamma^2$, $b=\|w'\|_2^2$, so $a+b=1$. For any real bridge $g$,
$$g(v)^2\le v(1-v)\|g'\|_2^2,\qquad I(g):=\int g^4/v^2\le \|g'\|_2^4/3,$$
by Cauchy–Schwarz on both sides of $v$. Expanding the square and integrating the $ww'$ term by parts yields
$$
\Phi[Y]=\Phi[u]+T^2 b+\mathcal B+I(w),\quad
\mathcal B=\int\frac{w^2}{v}\left[-2T^2(2-v)+4T(\eta-\eta')+2\eta^2/v\right].
$$
Indeed the coefficient of $w^2$ after integration is $-4Tu'/v+2u^2/v^2$. Integrations by parts can first be made on smooth bridges and passed to the limit by Hardy's inequality and the bridge bound.

## A two-scale inequality

Let $g$ be a real bridge with $\|g'\|_2=1$, $k(v)=g(v)^2/v$, extended by zero beyond one. Then
$$\int k^2\le \frac9{10}\int (1-v/2)k.$$
To see this, put $D(v)=\frac9{10}(1-v/2)k(v)-k(v)^2$. We prove $D(v)+D(2v)\ge0$. For $1/2\le v<1$ this follows from $k(v)\le1-v$. For $0<v<1/2$, set $x=g(v)/\sqrt v$, $y=g(2v)/\sqrt v$, $t=v/(1-2v)$. Cauchy–Schwarz on the three consecutive intervals gives
$$E=x^2+(y-x)^2+t y^2\le1.$$
It suffices to prove
$$\tfrac9{10}\big[(1-v/2)x^2+(1-v)y^2/2\big]E\ge x^4+y^4/4.$$
For $x\ne0$ multiply the difference by $40(1+2t)/x^4$ and set $r=y/x$. The result is
$$
\begin{aligned}
&8(r^2-9r/4+3/2)^2+(15r^2/2-18r+14)\\
&+t\left[16(r^2-9r/8)^2+(423r^2/4-108r+28)\right]
+t^2(54+18r^2)r^2 .
\end{aligned}
$$
Both parenthesized quadratics are positive by negative discriminants. Continuity handles $x=0$. Integrating the paired inequality gives $(3/2)\int D\ge0$.

## Cancellation in the mixed term

Assume $b>0$ and use the preceding lemma with $g=w/\sqrt b$. Write $K=\int k$, $M=\int vk$, $L=2K-M>0$, $G(s)=\int_s^1 k(v)dv$. Put $J=\int k(\eta-\eta')$. Fubini gives $J=\int(G-k)\eta'$. Since $\int\eta'=0$, subtract the mean $M-K$ before applying Cauchy–Schwarz:
$$
J^2\le\gamma^2\left(\int k^2+\int G^2-K^2-(M-K)^2\right)
\le\gamma^2\left(\int k^2-L(K-M)\right).
$$
Here $2\int Gk=K^2$ and $\int G^2\le K\int G=KM$. Completing the square in $T$ and using $\eta^2/v\le(1-v)\gamma^2$ now gives
$$
\mathcal B/b\le 2J^2/L+2\gamma^2(K-M)
\le 2\gamma^2\int k^2/L\le 0.9\gamma^2 .
$$
Consequently
$$\Phi[Y]\le \Phi[u]+(a-0.1\gamma^2)b+b^2/3.$$
If $\gamma^2\ge a/25$, use $\Phi[u]\le Pa^2/2$ by homogeneity. The mixed coefficient is at most $0.996a<Pa$ for $a>0$, and $1/3<P/2$. Hence $\Phi[Y]<P/2$ for $b>0$, including $a=0$ by the last term.

## Small real deviation

For $\gamma^2\le a/25$ and $a>0$, normalize the real part temporarily to $a=1$, so $\gamma\le1/5$. For real $u$, integrating the derivative cross term gives
$$\Phi[u]=T^2-T^4/3+\int (u^4-4Tu^3/3)/v^2.$$
Substitution of $u=Tv+\eta$ gives
$$
T^2-2T^4/3-4T^3\int(1-v)\eta
+2T^2\int (3v-2)\eta^2/v
+4T\int(v-1/3)\eta^3/v^2+I(\eta).
$$
The first two terms together are at most $216/625$ since $24/25\le T^2\le1$. The linear term is at most $4\gamma/\sqrt{45}<3/25$ by pairing $\eta'$ with $(1-v)^2/2-1/6$. The quadratic term is at most $2\gamma^2\int_{2/3}^1(1-v)dv\le1/225$. For the cubic term use
$$\int (v-1/3)^2\eta^2/v^2\le(4/9+1/6)\gamma^2$$
by Hardy and the bridge bound. Thus its absolute value is at most $4\sqrt{11/54}\gamma^3\le2/125$ by Cauchy–Schwarz with $I(\eta)$. Finally $I(\eta)\le1/1875$. The sum is below $0.487$.

Undoing the normalization gives
$$\Phi[Y]\le0.487a^2+ab+b^2/3<0.498(a+b)^2<P/2,$$
since the difference in the middle is a positive definite quadratic form. This completes the strict comparison whenever $b>0$. For $b=0$ the real supremum bounds the result directly, and real modes are a subset of complex modes. No maximizing sequence needs to converge.
