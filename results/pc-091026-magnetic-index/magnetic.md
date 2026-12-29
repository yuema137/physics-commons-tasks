# One magnetic negative direction on all sufficiently large-radius branches

**Partial result for [PC-91026](https://github.com/OpenRSI-Foundation/physics-commons/issues/9155).** There is an absolute $\delta>0$ such that **every** background in the question with
$$
0<\epsilon=R^{-2}<\delta,\qquad 0<\lambda=R^{-4}/b^2<\delta
$$
has constrained real magnetic index one and trivial form kernel in the energy completion below. In particular, for each fixed $b>0$, this holds for all sufficiently large $R$, without a neighborhood restriction on the profile. This does not assert branch uniqueness, give an effective threshold, or decide the question at arbitrary parameters.

Xinglang Zhang and Zhiqing Cui's [pinned note](https://github.com/DelicateNorman/colored-index/blob/9773e85afdbf136469791b2bac7777460d189fe6/proof.md) proves existence and the local index result near the rational Schwarzschild profile. I use their constrained Hessian (4) and their nodal cut and persistence argument (Sections 6-7). The additional steps are compactness across all branches, in particular a rescaling exclusion at infinity, and a negative test that works at every possible limiting profile. No classification of Schwarzschild solutions is needed.

## Uniform bounds

Use the question's variables and put $p=w'$, $f(w)=w(w^2-1)$, $A_0=x^2(1-x)$. We have $|w|\le1$: an interior maximum above one or minimum below minus one contradicts the equation at that extremum. Equality at an interior point would give a constant by local uniqueness (the coefficient of $p'$ after division by $SP$ is $A H_r>0$, with $H_r=1-2\lambda x^4PU$). The flux $SPAp$ vanishes at both ends and decreases before the node and increases after it. Thus $p<0$ in the interior.

Assume $\lambda\le1$. From $H_r>0$ we get $\lambda x^4 U<1+\lambda x^4 V$, so $P\ge1/3$. Also $S$ is nonincreasing, $M\ge1$ and $A\le A_0$. Write $F=-PAp$. Integration from the horizon gives $F(x)\le1-x$ since $|f|\le1$ and $S(y)\le S(x)$ for $y\ge x$. For $0<x\le1/2$ we also have
$$
F(x)\le9x.
$$
Indeed, for $x\le y\le2x$, $S(y)F(y)\ge S(x)(F(x)-x)$. If $F(x)>x$, then $-p(y)\ge(F(x)-x)/(4x^2)$ in the interior of this interval. Integrate and use total variation at most two.

Wherever $N\ge(1-x)/2$ in the interior these bounds give $x|p|\le108$ (use $9x$ on the left half and $1-x$ on the right). Hence $L\le U+V\le C=108^2+1$. For $2\epsilon C<1/2$ the comparison holds everywhere: near the horizon $-N'(1)=1-2\epsilon L(1)>1/2$ as $U(1)=0$, and on any horizon interval of validity,
$$
M(x)-1\le2\epsilon C(1-x),\qquad N(x)\ge(1-2\epsilon C)(1-x).
$$
This precludes a first interior loss. Consequently along **any** sequence with $(\epsilon,\lambda)\to(0,0)$,
$$
M\to1,\quad N/(1-x)\to1,\quad P\to1,\quad S\to1
$$
uniformly, the last by $|(\log S)'|\le2\epsilon\,108^2 x$ and $S(0)=1$.

## No transition can escape to infinity

Let $x_j$ be the unique point where $w_j=1/2$. It stays away from 1 by the derivative bound on the right half and $w_j(1)<0$. Suppose along a subsequence $x_j\to0$. Set $u_j(t)=w_j(x_j e^t)$, with coefficients below evaluated at $x_j e^t$. On each fixed compact real interval eventually
$$
|\dot u_j|\le108,\qquad
Y_j=S_jP_jN_j\dot u_j,\qquad \dot Y_j+Y_j=S_jP_j f(u_j).
$$
Both $u_j,Y_j$ are uniformly bounded and equicontinuous there. Their subsequential locally uniform limits on the real line satisfy $Y=\dot u$ and
$$
\ddot u+\dot u=f(u),\qquad u(0)=1/2.
$$
Here $N_j\to1$ on those rescaled intervals. The limit is nonincreasing and bounded in $[-1,1]$. At each end $\dot u\to0$ by integrability of $|\dot u|$ and bounded acceleration, and $f(u)\to0$ since otherwise the acceleration would approach a nonzero constant. Thus the left limit is 1 and the right limit is either $-1$ or 0. The former is impossible since $\dot u^2/2-(1-u^2)^2/4$ decreases with derivative $-\dot u^2$ and would have equal end values. In the latter case $u$ remains positive by uniqueness, but $z=e^{t/2}u$ satisfies
$$
z''+(3/4-u^2)z=0 .
$$
The coefficient is eventually at least $1/2$, excluding a positive solution on a half-line (its derivative must become negative and then keep decreasing). This proves the exclusion.

## The remaining limits

Extract a subsequence with $x_j\to c\in(0,1)$ and $w_j\to W$ locally uniformly on $(0,1]$ by the derivative bound. The fluxes converge by integration from 1, so
$$
A_0 W'(x)=-\int_x^1 f(W(y))\,dy,\qquad W(c)=1/2,\quad W(1)\le0,
$$
with derivative convergence in the open interval on compact sets. In particular $W'$ is bounded near 1. If $W(1)=0$, on $[a,1]$ the flux formula gives $|W'|\le a^{-2}\sup_{[a,1]}|W|$, forcing $W=0$ there for $a$ close to 1, and everywhere by uniqueness. Thus $W(1)<0$. The same estimate with $W+1$ and a Lipschitz constant for $f$ excludes $W(1)=-1$.

At zero the monotone limit $\ell=W(0+)\ge1/2$ must satisfy $f(\ell)=0$: $A_0W'\to0$ by $x|W'|\le108$, hence $A_0 W'=\int_0^x f(W)$, and otherwise $W'\sim f(\ell)/x$ contradicts boundedness. Thus $\ell=1$. Monotonicity and $w_j(0)=1$ now upgrade convergence to uniform on $[0,1]$ by first taking a small fixed left collar. There is exactly one zero $d$ of $W$, simple by interior uniqueness.

## A negative test independent of the limiting branch

Put $\rho=\sqrt{A_0}=x\sqrt{1-x}$ and use $ds/dx=1/\rho$ with $s(1)=0$. With dots now denoting $s$ derivatives, $h=\rho'(x)$, the limiting equation and its differentiated version for $y=\dot W$ read
$$
\ddot W+h\dot W=f(W),\qquad
-\ddot y-h\dot y+f'(W)y=\dot h\,y,\qquad
\dot h=\rho\rho''<0 .
$$
Indeed $\rho''=-(1-x)^{-1/2}-x(1-x)^{-3/2}/4$. The limiting form is
$$
Q_0[v]=\int_0^1(A_0v'^2+f'(W)v^2)\,dx
=\int_{-\infty}^0\rho(\dot v^2+f'(W)v^2)\,ds.
$$
The function $y=\rho W'$ and $\dot y=f(W)-hy$ are bounded at both ends, with $y=O(\sqrt{1-x})$ at 1. Therefore $\rho y\dot y$ vanishes at both ends and $\dot h\, y^2$ is bounded. Integration by parts gives
$$
Q_0[y]=\int_0^1\dot h\,y^2\,dx<0.
$$
This really gives a compact test: cut off $y$ on collars of width $2\eta$ at both ends, with cutoff slopes $O(1/\eta)$. The added squared derivative cost is $O(\eta)$ since $A_0y^2=O(x^2)$ on the left and $O((1-x)^2)$ on the right. This gives convergence in the completion $\mathcal V$ of the compact smooth tests under $\int(A_0v'^2+v^2)\,dx$ as squared norm. Fix one such negative compact test $v_-$.

## Transfer to the constrained mass

For compact tests vanishing at $d$, integrating the equation for $W$ on each side gives
$$
Q_0[v]=\int A_0W^2((v/W)')^2\,dx+2\int W^2v^2\,dx .
$$
The boundary term at $d$ vanishes by simplicity. This lower bound by the second integral extends to the closed cut in $\mathcal V$ by interior trace continuity and subtracting a fixed bump times the trace from approximants. As in Zhang and Cui, the cut is coercive: otherwise unit vectors there with $Q_0\to0$ satisfy $Wv\to0$ in $L^2$. Off a fixed interior neighborhood of $d$ this forces $v\to0$ in $L^2$; inside, local $H^1$ compactness gives the same conclusion since $W$ vanishes only at one point. The derivative norm then also tends to zero, a contradiction.

For clarity the constrained form used here, with $D=f(w)+2\epsilon x^3APp^3$, is
$$
Q[v]=\int SP\left[A v'^2+(3w^2-1)v^2+
8\epsilon x^3 APp^2vv'-2\lambda x^4P(Ap v'+Dv)^2\right]dx.
$$
Indeed the first mass variation obeys $(S\mu)'=-4\epsilon(SPApv)'$ with zero horizon datum. Thus $\mu=-4\epsilon PApv$. In the second variation of $U+V$ the half-Hessian at fixed variation pair $(\mu,v)$ is $A v'^2+(3w^2-1)v^2-2x^3p\mu v'$ and the first differential is $2(Apv'+Dv)$. Differentiating the logarithm and integrating the second mass equation with factor $S$ gives the displayed form, including the metric term.

The bounds above give $D=O(1)$, $|Ap|\le108\sqrt{A_0}$ and $x^3Ap^2\le108^2\sqrt{A_0}$ uniformly. Thus the last two terms are bounded in absolute integral by $O(\epsilon+\lambda)\|v\|_{\mathcal V}^2$. The first two converge in form norm by uniform convergence of $SP,A/A_0,w$. Consequently for all sufficiently late members of this subsequence the **fixed** cut at $d$ remains coercive and $v_-$ remains negative. This gives index exactly one on the prescribed tests. A kernel vector in the completion minus a multiple of $v_-$ chosen to cancel its trace lies on the cut with nonpositive form, hence vanishes; $v_-$ itself is not in the kernel.

Any failure of the stated small-parameter theorem would yield a sequence of failures tending to $(0,0)$, contradicting this subsequence argument. No conclusion about the separate phase sector or dynamical stability is used.
