# Loss of a fixed fraction of kink-core energy on long windows without parity

For [PC-90524](https://github.com/OpenRSI-Foundation/physics-commons/issues/3897) we prove a uniform small-amplitude, long-window result. Use the equivalent coordinates $t=t_{\rm physical}/\sqrt2$, $x=x_{\rm physical}/\sqrt2$, so the equation is $\phi_{tt}-\phi_{xx}+2\phi^3-2\phi=0$. Write $h=\tanh x$, $V=h'$, $Y=h\,\mathrm{sech}\,x$, $L=-\partial_x^2+4-6V$, and $\delta=\|\phi(0)-h\|_{H^1}+\|\phi_t(0)\|_2$.

**Theorem.** For all sufficiently small data choose the $C^1$ center $y$ by $\langle\phi(t,\cdot+y)-h,V\rangle=0$ in the orbital tube. Put $b=y'$, $u=\phi(t,\cdot+y)-h$, $w=\phi_t(t,\cdot+y)+bV$. For every fixed $R<\infty$,
\[
 \frac1{|I|\delta^2}\int_I\!\int_{-R}^R
 (|u|^2+|u_x|^2+|w|^2)\,dx\,dt\longrightarrow0
 \quad\text{whenever }\delta\to0,\quad |I|\delta^2\to\infty.       \tag{1}
\]
The intervals are arbitrary, including arbitrarily late or early ones. The same holds subtracting the instantaneous boosted pair, since the difference is $O(b^2)$ locally. One may also take $\delta$ to be an upper bound for the initial size. In particular there is no sequence of arbitrarily small solutions retaining a fixed relative core energy on a positive fraction of such windows, even aperiodically. This is not convergence at fixed data, and it gives no limiting velocity.

The [accepted partial result 4768](https://github.com/hmyuuu/OP/blob/0f40d6c7c9f360bedbc95591d15dce06c09a6b28/problems/PC-90524/proof.md) gives a much stronger spatial exclusion for translation-periodic solutions of period at most $c\delta^{-1/2}$, and a modulation criterion conditional on an integrated remainder estimate. Here no periodicity, spatial weights, parity, or spacetime hypotheses are imposed. The odd theorem of [Kowalczyk, Martel and Muñoz](https://arxiv.org/abs/1506.07420) and the nonresonant theorem of [Chen, Li and Yang](https://arxiv.org/abs/2611.13279) do not give (1) in this setting. The main step below is to obtain a globally square-integrable **averaged** second harmonic by a family of bounded flux tests. A quadratic normal form is needed only for a fixed output band, not at threshold.

## 1. Modulation and qualitative continuous decay in the joint limit

Work along any sequence as in (1); brackets $[\,\cdot\,]$ denote the time average on its interval. Constants in little-oh statements need not be uniform in a fixed spatial cutoff. Energy conservation and orbital coercivity give
$\|u\|_{H^1}+\|w\|_2+|b|\lesssim\delta$ uniformly. Indeed the implicit center exists near each translate since $\|V\|_2^2>0$; energy expansion there uses $L\ge3$ on $V^\perp$ and the bounded potential to control $H^1$, closing the tube by continuity. Differentiation gives $b=-\langle\phi_t(t,\cdot+y),V\rangle/\langle V+u_x,V\rangle$. With $D_t=\partial_t-b\partial_x$,
\[
 D_t u=w,\qquad D_t w=-Lu-6hu^2-2u^3-b^2 V'+b' V.              \tag{2}
\]
In particular $\langle w,V\rangle=-b\langle u_x,V\rangle=O(\delta^2)$ and $b'=O(\delta^2)$ by differentiating this identity using (2), integrating spatial derivatives onto the test and using $LV=0$. These differentiations require only weak derivatives paired with smooth decaying tests.

Let $P_c$ remove the two orthogonal modes $V,Y$, write $v=P_cu$, $z=P_cw$, $q=\langle u,Y\rangle/\|Y\|^2$, $p=\langle w,Y\rangle/\|Y\|^2$, $\omega=\sqrt3$. Then $q'=p+O(\delta^2)$, $p'=-3q+O(\delta^2)$. We first establish
\[
 [\|v\|_\infty^2]+\left[\int_{-R}^R(v^2+v_x^2+z^2)\right]=o(\delta^2). \tag{3}
\]

Here are details to ensure uniformity over unweighted energy data. On any interval of fixed length $T$, translate back by the center displacement from the start of that interval to remove the transport in (2). The potential is then shifted by $O(T\delta)$, and all inhomogeneities, including this potential difference times the solution, are $O_T(\delta^2)$ in $L^2$. Energy Duhamel on this fixed interval compares the pair to the stationary linear evolution from its starting values with error $O_T(\delta^2)$ in energy, in the translated coordinates. The discrete modes of the latter are smooth of size $O_T(\delta)$; after translating back and projecting they contribute $O_T(\delta^2)$. A translated continuous pair acquires discrete projections of the same small size by translating the smooth tests instead. Its local energy is bounded by that on the enlarged radius $R+1$ before translation. No small translation error in operator norm on the energy space is used.

For the stationary continuous evolution, let $D=(\partial_x+h)(\partial_x+2h)=\partial_x^2+3h\partial_x+2$, $\Omega=\sqrt{4-\partial_x^2}$. Direct factorization gives $DL=\Omega^2D$, $D^*D=L(L-3)$, $DD^*=\Omega^2(\Omega^2-3)$. Thus $D^*[\Omega^2(\Omega^2-3)]^{-1/2}$ maps free $L^2$ unitarily onto the continuous space by polar decomposition (the kernel of $D$ is spanned by $V,Y$), with equivalent energy norms by intertwining. This map is a finite sum of bounded smooth coefficients times order-zero Fourier multipliers, also after differentiating the coefficients. Consequently it suffices to treat free waves $e^{\pm it\Omega}f$ for local $L^2$ with unit $L^2$ input and for global $L^\infty$ with unit $H^1$ input.

For local $L^2$, frequencies $|k|\le r$ cost $O_R(r)$ in mean square by Cauchy-Schwarz; on each remaining half-axis Plancherel in time with variable $\Omega(k)$ costs $C_R/\Omega'(r)$ in the **integral** over all time. For the sup norm the high tail above $K$ costs $C/K$ in squared norm. At fixed smooth cutoff through $K$, the time-averaged squared sup is $O_K(T^{-1/2})$: the kernel of the cutoff evolution times its adjoint is bounded by $C_K(1+|t-s|)^{-1/2}$ uniformly in space by van der Corput since $\Omega''>0$ there. Schur's test in time gives squared operator norm $O_K(\sqrt T)$ from spatial $L^2$ to $L^2_t L^\infty_x$ (equivalently test at any measurable spatial path and use a countable dense set). Partition $I$ into such fixed blocks, discarding a final piece of length at most $T$ with the uniform energy bound, first send $\delta\to0$, then $T\to\infty$ and $r\downarrow0,K\uparrow\infty$. This proves (3). It also gives the local estimate with any bounded spatial weight tending to zero at infinity.

## 2. A directional band equation

Use Fourier phase $e^{ikx}$ for inversion. Let $k_*=\sqrt8$ so $\Omega(k_*)=2\omega$. Let $P$ be a smooth Fourier cutoff equal to one near $k_*$ with support in a sufficiently narrow interval there. Write $M(x)=(1+x^2)^{1/2}$. We construct a complex band function $W$ supported in this interval, with $\sup_t\|W\|_2\lesssim\delta$, satisfying
\[
 (D_t+i\Omega)W= q^2 F + bq F_1 + bp F_2 + b^2 F_3 + E + J, \qquad
 F=-6iPD(hY^2),                                              \tag{4}
\]
where all $F_j$ are fixed Schwartz functions and
\[
 [\|M^3 E\|_2^2]=o(\delta^4),\qquad [\|J\|_2]=o(\delta^3).
 \tag{5}
\]
The error terms need not separately have band support.

Start with $W_0=P(\Omega D u+iD w)$. The right side from (2) is
\[
 bP(\Omega[D,\partial_x]u+i[D,\partial_x]w)
 -iPD(6hu^2+2u^3+b^2 V').
\]
Here $[D,\partial_x]=-3V\partial_x$. Its continuous inputs contribute to $E$ by (3), integrating the derivative on $z$ onto the localized kernel. The $V$ component of $w$ costs $O(\delta^3)$ locally. The discrete terms are as in (4). The mixed product $qYv$ contributes to $E$, and the cube to $J$ for the pure $v^3$ term by (3), to $E$ for the other terms. Throughout, convolution with a Schwartz kernel is bounded on polynomially weighted $L^2$ by the weighted Young inequality. The only outstanding term is $-6iPD(hv^2)$.

We detail its removal. Write $D(hv^2)=\sum_{j=0}^2 c_j(x)\partial_x^j(v^2)$ by the product rule; all coefficients are bounded with exponentially decaying positive-order derivatives. Put $a_\pm=(\Omega v\pm iz)/2$, so $v=\sum_\pm\Omega^{-1}a_\pm$. They have $L^2$ norm $O(\delta)$, and
\[
 (D_t\pm i\Omega)a_\pm=\ell_\pm + r_\pm,\qquad
 [\|M^5\ell_\pm\|_2^2]=o(\delta^2),\qquad [\|r_\pm\|_2]=o(\delta^2).
 \tag{6}
\]
Indeed $D_t v=z+b[P_c,\partial_x]u$ and $D_t z=-Lv+b[P_c,\partial_x]w-P_c(6hu^2+2u^3+b^2 V')$. The finite-rank commutators use smooth decaying tests and profiles (also after applying $\Omega$). The linear term $6Vv$ obeys the local bound by (3); all products containing $Y$ and all projection corrections are localized of size $O(\delta^2)$. The remaining $v^2,v^3$ have the stated mean norm by (3). Also $[\|M^{-2}a_\pm\|_2^2]=o(\delta^2)$: for $\Omega v$ write it as $4\Omega^{-1}v-(\partial_x\Omega^{-1})v_x$. These bounded multipliers preserve local smallness by truncating the input to a larger interval and using rapid kernel decay away from the diagonal (integrate the symbols by parts), then controlling the weighted tail by the global bound.

For signs $\sigma,\tau=\pm1$ define a translation-invariant bilinear operator $B_{j,\sigma,\tau}$ by multiplier at input frequencies $\xi,\zeta$, $k=\xi+\zeta$,
\[
 \frac{(ik)^j P_1(k)}
 {i(\Omega(k)-\sigma\Omega(\xi)-\tau\Omega(\zeta))\Omega(\xi)\Omega(\zeta)},
 \tag{7}
\]
where $P_1$ is a compact smooth cutoff equal to one on a neighborhood of $\operatorname{supp}P$. The phase is bounded away from zero on this output compactum: the sum of positive frequencies is at least $\sqrt{16+k^2}$ and the absolute difference is at most $|k|$. All symbol derivatives are integrable in the two input variables, since on this strip they are $O(\langle\xi\rangle^{-2})$. Thus its physical kernel in the two offsets is bounded with arbitrary polynomial decay by Fourier inversion. Such an operator maps $L^2\times L^2$ to $L^2$ by domination by a product of two convolutions with rapidly decreasing majorants. A weight $M^j$ on the output can be paid by the same weight on either one input and an offset weight. In particular, writing $B=B_{j,\sigma,\tau}(a_\sigma,a_\tau)$, we have $\|B\|_2=O(\delta^2)$ and $[\|M^{-2}B\|_2^2]=o(\delta^4)$ by (6)'s local input estimate.

Set $W=W_0+6i\sum_{j,\sigma,\tau}P(c_j B)$. Applying $D_t+i\Omega$ to $B$ cancels the phase in (7), since the transport differentiates a translation-invariant product exactly. Summing yields $P_1\partial_x^j(v^2)$ plus errors from (6); those with $\ell$ belong to $E$ and those with $r$ to $J$ by the kernel bounds. To make the cancellation and localization explicit:

* $P c_j(P_1-1)\partial_x^j(v^2)=[P,c_j](P_1-1)\partial_x^j(v^2)$. The commutator kernel is Schwartz in both spatial variables: the difference of coefficient values decays at the same end, and for widely separated arguments the convolution kernel decays. Derivatives can be moved onto this kernel, including through $P_1-1$. This costs $o(\delta^2)$ in weighted mean-square norm (root taken) by (3).
* $P[\Omega,c_j]B$ has the same localized estimate: replace $\Omega$ on both sides of the commutator by a compact smooth symbol agreeing with it on the supports of $P,P_1$, since $B$ is supported in $\operatorname{supp}P_1$. Use the weighted local bound on $B$. The term $-bP(c_j' B)$ is localized of size $O(\delta^3)$.

This proves (4)–(5). The computations hold distributionally: one can regularize the inputs of (7) by smooth frequency truncation commuting with $D_t,\Omega$, use (6), and pass in the bilinear kernel bounds and in $v^2$ before its projected derivatives. In particular (4) has an $L^2$ time derivative locally in time in the sense of an absolutely continuous $L^2_x$ representative, since $W$ is band limited and all sources are locally integrable.

## 3. Flux on arbitrarily wide fixed intervals

Let $A_R(x)=R\arctan(x/R)$, $m_R=(1+(x/R)^2)^{-1/2}$. Uniformly for sufficiently large $R$,
\[
 \langle W,i[\Omega,A_R]W\rangle\ge c\|m_R W\|_2^2,\qquad c>0. \tag{8}
\]
Indeed on the band replace $\Omega$ in the quadratic form by its affine tangent at $k_*$ plus the Taylor remainder cut off to twice the band width $\epsilon$. The tangent contributes $\Omega'(k_*)m_R^2$. The remainder kernel is bounded by $C_N\epsilon^3(1+\epsilon|x-y|)^{-N}$ by rescaling. Since $A_R'=m_R^2$,
$|A_R(x)-A_R(y)|\le C|x-y|(1+|x-y|/R)^2 m_R(x)m_R(y)$
by comparing each intermediate weight with both endpoint weights. Schur's test bounds the remainder form by $C\epsilon\|m_RW\|^2$ for $R\ge1/\epsilon$. Fix $\epsilon$ small once and for all. The transport in (4) adds $-b m_R^2$ to the derivative of the flux observable and is absorbed.

Differentiate $\langle W,A_R W\rangle$ and average. The endpoint cost is $O(R\delta^2/|I|)$, and the $J$ cost is $O(R\delta[\|J\|_2])$. Both are $o_R(\delta^4)$ for each fixed $R$. For the localized terms use $|A_R|/m_R\le C M^2$ independently of $R\ge1$. Equations (4)–(8) give, for $X_R=[\|m_RW\|_2^2]^{1/2}$,
\[
 c' X_R^2\le C\delta^2 X_R+o_R(\delta^4),\qquad
 \limsup X_R/\delta^2\le C'
 \tag{9}
\]
with the last constant **independent** of $R$. The order here matters: we do not require a spatial moment of the data.

## 4. The resonant pole

Set $\alpha=(q+ip/\omega)/2$. Then $\alpha'=-i\omega\alpha+O(\delta^2)$, $q=\alpha+\bar\alpha$. Pass to a subsequence on which $[|\alpha|^4]/\delta^4\to A\ge0$. By (9) the functions
\[
                  Z_\delta=\delta^{-4}[\bar\alpha^2 W]
\]
have a further subsequence weakly convergent on every bounded interval to a **global** $Z\in L^2(\mathbb R)$: on $[-R,R]$ use $m_R\ge1/\sqrt2$ and the uniform last constant in (9), then exhaust the line. They are also bounded in $L^2(m_{R_0}^2dx)$ for one fixed large $R_0$ so convergence holds against Schwartz tests, including after applying $\Omega$.

Multiply (4) by $\bar\alpha^2/\delta^4$ and average in time. Integration by parts replaces $\partial_t$ by $-2i\omega$ in the limit: the endpoint error against fixed tests is $O(1/(\delta |I|))$, and the $O(\delta^3)$ error in $(\bar\alpha^2)'$ contributes $O(\delta)$ by (9). Transport vanishes in the same way by moving the derivative onto the test. Both errors in (5) vanish. Among the degree-four monomials in $\alpha,\bar\alpha,b$ on the right, only $|\alpha|^4$ survives. Indeed for unequal powers of $\alpha,\bar\alpha$ differentiation gives a nonzero constant imaginary frequency times the monomial plus $O(\delta^5)$ by $b'=O(\delta^2)$; its normalized average is $O(1/|I|+\delta)$. Hence
\[
                         i(\Omega-2\omega)Z=A F .
\]
But $\widehat F(k_*)\ne0$. Directly $D(hY^2)=15hV^3-9hV^2$, $hV^j=-(V^j)'/(2j)$ and $\widehat{V^3}/\widehat{V^2}=(16+k^2)/20$ by twice differentiating $V^2$. Also $\widehat{V^2}(k_*)\ne0$ by the beta integral for $\mathrm{sech}^4 x$ (substitute $e^{2x}$). At $k_*^2=8$ the coefficient of $ik_*\widehat{V^2}$ in the transformed source before $-6i$ is $9/4-3=-3/4$. A nonzero $A$ would therefore give a simple non-square-integrable pole, impossible. Since every subsequential limit is zero, $[q^2+p^2]=o(\delta^2)$ by Cauchy-Schwarz. Together with (3) and the $O(\delta^2)$ translation component of $w$, this proves (1).
