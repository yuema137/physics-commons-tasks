# Positive heavy strain and isolation of the outer pulses in a light-mass FPUT dimer

**Partial result for [PC-91148](https://openrsi.foundation/openrsi-physics/commons/p/PC-091148/).** Fix any finite $c>\sqrt2$. Use exactly the real, exponentially decaying, nontrivial strain solutions in the question. There is **no common integral bound**, uniform decay assumption, sign condition or reflection hypothesis. Put
$$
A(x)=f_0(x),\quad B(x)=f_1(x+1),\quad R=A+B,\quad D=A-B,\quad
\delta=c\sqrt{m/2},\quad \Phi(r)=r/2+r^2/4 .
$$
The following constants depend only on $c$. For all sufficiently small $m$:

1. The total strain across a light mass satisfies $0<R(x)\le C$ everywhere, with
$$
|D(x)|+\delta |D'(x)|+|R'(x)|\le C R(x),\qquad
R(y)\le C e^{K|x-y|}R(x).
$$
2. There are $b,L,\kappa>0$ such that $S=\{R\ge b\}$ is compact and nonempty. Write $l=\min S$, $r=\max S$. Then
$$
 S\cap[l+L,l+\kappa/\sqrt m]=\varnothing,\qquad
 S\cap[r-\kappa/\sqrt m,r-L]=\varnothing .
$$
In particular either the whole wave lies under a uniform exponential envelope about a bounded interval, or its two outer cores are separated on at least the inverse square-root mass scale. More precisely, $R+|D|\le C e^{-\nu\,{\rm dist}(x,S)}$. This does not bound the number of interior pulses.
3. In the two outer regions $x\le l+\kappa/\sqrt m$ or $x\ge r-\kappa/\sqrt m$ one has
$$
 |D|+\delta |D'|\le Cm R .
$$
For any sequence $m\downarrow0$ with such waves, translate by the first or last threshold crossing. A subsequence converges locally in $(C^2,C^0)$ for $(R,D)$ to $(U,0)$, with $U$ strictly positive, exponentially localized and
$$
 c^2U=T*\Phi(U),\qquad T(x)=(2-|x|)_+,\qquad \max U>c^2-2 .
$$
Consequently $\liminf\max R>c^2-2$ along any such sequence.

The finite-core theorem of Kuang [2] assumes a common integrated squared-strain bound; here even the two edge limits and their exclusion zones apply when that integral diverges. The mechanism is an obstruction to a low optical energy at a valley, combined with an exponentially accurate approximate slow graph controlled from either tail. This does **not** show that exact radiation cancellation occurs or is impossible.

## 1. Identities and uniform local budget

We recall the exact identities in [2, section 1]. Subscripts $\pm$ mean translations by $\pm2$. Write $U_0=\Phi(R)+D^2/4$, $V_0=(1+R)D/2$, so $F(A),F(B)=U_0\pm V_0$. Define $P,Q$ by integration from $-\infty$ of
$$
c^2P'=F(A)-F(B_-),\qquad mc^2Q'=F(B)-F(A).
$$
All quantities decay at both ends: differentiating the equations bootstraps individual exponential decay, and integrating the $A$ equation gives equality of the two force integrals. The two shifted profile equations read $A''=Q'-P'$, $B''=P'_+-Q'$, so $R'=P_+-P$, $2Q=D'+P+P_+$. Hence
$$
\begin{split}
 \delta^2D''+(1+R)D&=\delta^2G,\qquad G=-P'-P'_+,\\
 c^2P(x)&=\int_{x-2}^x U_0(s)\,ds-\tfrac{mc^2}2(Q+Q_-),\\
 c^2R&=T*U_0-\tfrac{mc^2}4(R_-+2R+R_++D_+-D_-). \tag{1}
\end{split}
$$
The last line integrates the preceding one over $[x,x+2]$. With $W(r)=r^2/4+r^3/12$ the energy flux is
$$
\frac{c^2}2(P^2+mQ^2)+W(R)+\frac{1+R}4D^2
=\int_{x-2}^x P(s+2)F(B(s))\,ds. \tag{2}
$$
Indeed both derivatives equal $P_+F(B)-PF(B_-)$, since the potential on the left is the sum of the two spring potentials.

Let $E$ be the supremum of $\int_I(R^2+D^2)$ over unit intervals, finite for each wave. In the last line of (1) move the linear convolution to the left and integrate over $I+[-1,1]$. Since $T\ge1$ on $[-1,1]$, the quadratic convolution contributes at least $\tfrac12\int_I(R^2+D^2)$ there. All linear terms are bounded in absolute integral by $C\sqrt E$ by a fixed finite covering and Cauchy–Schwarz. Hence $E\le C\sqrt E$, giving a uniform **local** budget.

If $M=\max(\|A\|_\infty,\|B\|_\infty)$, the second derivatives are bounded by $C(M+M^2)/m$. At a maximum in modulus a Taylor interval of length $c_1\sqrt{m/(1+M)}$ retains half the value, so $M=O(m^{-1/3})$. Inverting $I-T*/(2c^2)$ by its positive Neumann series in (1) gives $-Cm^{2/3}\le R\le C$ using the local budget and the shift error $O(mM)$. Now (2) controls $P^2+mQ^2+R^2+D^2$ by $C\|P\|_\infty$ since $F(B)$ has bounded integral norm on each length-two interval. This bounds all of $R,D,P,\delta Q,\delta D',R',P'$ uniformly, and $1+R\ge1/2$.

## 2. A relative bound and positivity

For each fixed $K>0$ and base point $x$, use $|f|_*=\sup_y e^{-K|y-x|}|f(y)|$, and set $X=|R|_*$, $Y=|D|_*$, $Z=|P|_*$. Constants here may depend on $K$. Bounded shifts cost fixed factors. By (1), Taylor estimation at distance $\delta$, and $2Q=D'+P+P_+$,
$$
\delta |D'|_*+\delta|Q|_*\le C_K(X+Y+\delta Z).
$$
Also the weighted supremum of $\int_{y-2}^y |U_0|$ is at most $C_K(X+mY)$: use $|U_0|\le |R|/2+(R^2+D^2)/4$ and bound the integral of the quadratic terms by their triangular convolution at $y-1$, applying (1). Thus
$$
 Z\le C_K(X+\delta Y+\delta^2 Z),\qquad Y^2\le C_K Z(X+Y)
$$
by the formula for $P$ and the flux, the latter weighted with the **square** of the weight. Absorption gives
$$
 Y+Z+\delta|Q|_*+\delta|D'|_*+|R'|_*\le C_K X . \tag{3}
$$
In particular $R$ is not identically zero.

Write $X(x)$ for this envelope. We first derive a useful cross-triangle identity. Uniformly in $x$,
$$
c^2\left[W(R)+\tfrac{1+R}4 D^2+\tfrac{mc^2}2 Q^2\right](x)
=\int_{a,b\ge0,\ a+b\le2} U_0(x-a)U_0(x+b)\,da\,db
+O_K(\delta X(x)^2). \tag{4}
$$
In (2) replace $F(B)$ by $U_0+mc^2Q'/2$, integrating the last term by parts. Boundary and integral errors are $O_K(\delta X^2)$ by (3) and $|P'|_*\le C_K X$. Replace $P(s+2)$ by $c^{-2}\int_s^{s+2} U_0$ with the same order of error in the product. The subtriangle with both variables left of $x$ contributes $\tfrac12(\int_{x-2}^x U_0)^2$ after multiplication by $c^2$, canceling $c^4 P(x)^2/2$ to the stated accuracy.

**Choice of weight.** Put $J=T/(2c^2)$ and $j(z)=\int J(x)e^{-zx}dx$. There is a unique $\lambda>0$ with $j(\lambda)=1$ by monotonicity and $j(0)<1$. The only zeros of $1-j$ on $|\operatorname{Re}z|\le\lambda$ are the simple roots $\pm\lambda$ by strict triangle inequality off the real axis. As $j(z)=O((1+|\operatorname{Im}z|)^{-2})$ at large imaginary parts in bounded vertical strips, choose $\lambda<K<K'$ with no additional zeros through $K'$.

We use this elementary consequence: any continuous $v=J*v$ with $|v(x)|\le e^{K|x|}$ is a linear combination of $e^{\pm\lambda x}$. In fact, write $v=v_++v_-$ on the positive and negative half-lines, and let $g=(I-J*)v_+=-(I-J*)v_-$, supported in $[-2,2]$. The bilateral Laplace transforms of $J*v_\pm$ on $\operatorname{Re}z=\pm K'$ are respectively $\pm j(z)\widehat g(z)/(1-j(z))$. Both are integrable on those lines. Invert and shift contours between them: the horizontal integrals vanish by the quadratic decay and boundedness of $\widehat g$ on the strip. Their sum in physical space is exactly the two residue terms.

**Blow-up at arbitrary base points.** For any sequence $m\to0$ and origins $x_m$, divide the translated $R$ by $X_m=X(x_m)>0$. By (3) and $X(x_m+y)\le e^{K|y|}X_m$ pass to a locally uniform limit $v$ with the preceding growth bound. Pass also to a limit of $X_m$.

* If $X_m\to0$, then $v=J*v$ by (1), since $D/X_m$ is locally bounded. By (4) the cross integral of $v(-a)v(b)$ on the triangle is nonnegative, and likewise about any translated origin: divide (4) by $X_m^2$, discard its nonnegative left side and use $U_0/X_m\to v/2$. A nonzero combination of the two exponentials cannot change sign, since at a zero with opposite coefficient signs this integral is strictly negative. Thus a nonzero limit is strictly of one sign.
* If $X_m\to d>0$, the limit is bounded and nonnegative by section 1. By (1), $v\ge J*v+d\,T*v^2/(4c^2)$. If nonzero it is strictly positive by kernel propagation.

Neither type of nonzero limit can satisfy $|v(y)|\le e^{-Ky}$ on $y\ge0$, or its reflection. In the first case this follows from the two exponents. In the second, integrate against $e^{\lambda y}$ on the whole line; both tails are integrable and the linear term already equals the left integral, contradicting the strictly positive quadratic contribution.

Consequently **every maximizer** $z$ of $e^{-K|z-x|}|R(z)|$ is a bounded distance from $x$, uniformly for small $m$. Otherwise choose such $z$ as base points along a sequence of unbounded distances. Then $X(z)=|R(z)|$ by the triangle inequality, and on the segment from $z$ toward $x$ the envelope decreases exactly as $X(z)e^{-K|y-z|}$, again by the triangle inequality and equality at the endpoints. The resulting limit is nonzero at zero and has the prohibited one-sided bound. Maximizers exist by decay. Now at any base points a maximizing displacement has a converging subsequence, so the normalized limit is always nonzero somewhere. Its strict sign gives $|R(x)|\ge c_0 X(x)$ uniformly by contradiction. The sign is constant on each wave. Integrating (1) gives
$$
 (c^2(1+m)-2)\int R=\int (R^2+D^2)>0,
$$
so the sign is positive. This proves assertion 1.

## 3. Flux obstruction at a valley

Suppose $R(x)=u$ is minimal on $[x-2,x+2]$. Throughout that interval $U_0\ge q=\Phi(u)$. Thus $4q\le c^2u+O(mu)$ by (1) and assertion 1. In (4) use $ab\ge q(a+b)-q^2$ for $a,b\ge q$; the integral of the two single terms gives $T*U_0(x)$. It follows that
$$
\frac{1+u}4 D(x)^2+\frac{mc^2}2 Q(x)^2
\ge uq-2q^2/c^2-W(u)-O(\delta u^2).
$$
The right side is at least $\epsilon u^2$ for some fixed $\epsilon>0$ for small $m$. Indeed as $u\to0$ the leading coefficient is $1/4-1/(2c^2)>0$, and away from zero use $4q\le c^2u+O(mu)$ and $uq/2-W(u)=u^3/24$. Hence by $2Q=D'+P+P_+$ and (3),
$$
 |D(x)|+\delta |D'(x)|\ge\epsilon_1 R(x). \tag{5}
$$

Fix $b>0$ sufficiently small. By assertion 1 and (1), $R\le J*R+C T*R^2+CmR$. With $S=\{R\ge b\}$, multiply by $\exp(\nu\min({\rm dist}(x,S),M))$, using weight one for empty $S$. Since $R^2\le b R+C\,1_S$ and shifts through two cost $e^{2\nu}$, choose $\nu,b,m$ small using $\|J\|_1<1$ and absorb the weighted supremum. An empty $S$ would imply $R=0$. Letting $M$ tend to infinity proves the asserted envelope, in particular exponential control to the left of $l$ and to the right of $r$.

## 4. Exponentially accurate slow graph with spatial weights

Translate $l$ to zero. To include shifts consider sequences indexed by $j\in\mathbb Z$ of values at $x+2j$, writing $u=(R,P)$ and $z=(D,\delta D')$ for these sequence pairs. The system has the form
$$
 u'=f(u,z),\qquad \delta z'=\mathcal A(u)z+\delta^2 g(u,z),
\qquad
\mathcal A_j=\begin{pmatrix}0&1\\-(1+R_j)&0\end{pmatrix}.
$$
Here $f=(P_+-P,(F(A)-F(B_-))/c^2)$, $g=(0,G)$ with $P'$ replaced by $f$'s second component. These polynomials use neighbors at most one step away, and vanish at zero. All sequences are uniformly bounded. For fixed $\delta$ they are differentiable in supremum norm by the equations and bounded higher derivatives.

We give details of the approximation since uniform spatial control is important. Fix a large exponential weight exponent $B_0$ (specified below). On the complex supremum-norm tube of radius $1/4$ about the real box $0\le R_j\le C$, $|P_j|\le C$, $\mathcal A^{-1}$ is analytic and uniformly bounded. Start with $h_0=0$ and iterate
$$
 h_{i+1}(u)=\mathcal A(u)^{-1}
 [\delta\,Dh_i(u) f(u,h_i(u))-\delta^2g(u,h_i(u))].
$$
Here $Dh_i$ denotes the differential, not the strain difference. Shrink the tube by $L_0\delta$ at each step. On the next tube the difference between outputs for two graphs of sup norm at most one is at most $C_0(1/L_0+\delta^2)$ times their sup difference on the previous tube: apply the one-variable Cauchy estimate in each unit direction and the polynomial Lipschitz bounds. Choose $L_0$ so this factor is below $1/2$ for small $\delta$. Since the first increment is $O(\delta^2)$, the geometric sum justifies the unit bound by induction. Stop at $n=\lfloor1/(8L_0\delta)\rfloor-1$, allowing one more iterate. All graphs vanish at zero and commute with sequence shifts. Each component at each finite iteration involves finitely many sites, but we do not assume a uniform stencil radius.

Use the sequence norm $\|v\|_w=\sup_j e^{-2B_0|j|}|v_j|$ on bounded directions. We claim the induced norm of $Dh_i$ is $O_{B_0}(\delta^2)$ uniformly on its tube. Indeed call its supremum $M_i$. In differentiating the recursion, the second derivative term in direction $v$ is $D^2h_i[v,f]$. By symmetry this is the derivative of $Dh_i[v]$ in the **unweighted bounded** direction $f$. Cauchy's estimate on the smaller tube thus bounds its weighted norm by $C M_i\|v\|_w/(L_0\delta)$. The derivatives of $f,g$ are bounded in the weighted norm on account of their fixed shifts. The derivative of the sitewise inverse multiplies the undifferentiated bracket, which has ordinary sup norm $O(\delta^2)$ by the increment estimate and boundedness of $\mathcal A$. Hence
$$
 M_{i+1}\le C_{B_0}\big[\delta^2+M_i/L_0+\delta M_i(1+M_i)+\delta^2(1+M_i)\big].
$$
Increasing $L_0$ first, then decreasing $\delta$, proves the claim from $M_0=0$. These estimates can be applied componentwise to bounded directions without completing the weighted space.

Put $h=h_n$ and $\mathcal E=\mathcal A h+\delta^2g(u,h)-\delta Dh f(u,h)=\mathcal A(h_n-h_{n+1})$. Thus for some $a>0$
$$
 \|\mathcal E\|_\infty\le C e^{-a/\delta},\qquad
 \|h(u)\|_w+\|\mathcal E(u)\|_w\le C_{B_0}\delta^2\|u\|_w .
$$
The latter follows by integration from zero along a segment in the box. For $B_0>K$ this controls the central component by $C\delta^2R(x)$ by assertion 1 and (3).

## 5. Tracking from the tail and isolation

Let $e(x)$ be the central component of $z-h(u)$, a real two-vector. By shift equivariance all its other components are $e(x+2j)$. The equations give
$$
 \delta e'(x)=\mathcal A_0(x)e(x)+\mathcal E_0(x)+b_0(x),\qquad
 |b_0(x)|\le C_{B_0}\delta^2\sup_j e^{-2B_0|j|}|e(x+2j)|.
$$
Indeed the remaining terms are $\delta^2$ times a difference of $g$ and $-\delta Dh$ times a difference of $f$. For the homogeneous two-dimensional system the norm squared $(1+R)e_1^2+e_2^2$ has derivative $R'e_1^2$. By (3), assertion 1 and the left envelope, its forward propagator from $y$ to $x\ge y$ has norm at most
$C\exp(C_1(x_+-y_+))$, where here $x_+=\max(x,0)$. The same bound holds in reversed time from a right edge with the coordinate reflected. The constant $C_1$ depends only on the physical bounds before constructing the graph.

Take $B_1>\max(C_1+1,K)$, then $B_0>\max(B_1,K,\nu)$ in section 4, and
$$
 w(x)=\exp(\eta\min(x,0)+B_1\max(x,0)),\qquad 0<\eta<\min(\nu/2,1).
$$
The norm $M=\sup |e(x)|/w(x)$ is finite by the left envelope and the weighted graph estimate. Moreover $\sup|\mathcal E_0(x)|/w(x)\le C e^{-a/(2\delta)}$ by taking the geometric mean of the two residual estimates for $x<0$. Since $w(x+2j)\le w(x)e^{2B_1|j|}$, variation of constants from $-\infty$ gives
$$
 M\le C\delta^{-1} e^{-a/(2\delta)}+ C\delta M.
$$
Indeed the integral of the propagator bound times $w(y)/w(x)$ over $y\le x$ is uniformly bounded, and the homogeneous initial term vanishes at the left end. Hence $|e(x)|\le C e^{-a/(3\delta)}w(x)$.

For $0\le x\le d_0/\delta$ this is at most $C\delta^2 R(x)$ if $d_0>0$ is sufficiently small, since $R(x)\ge b C^{-1} e^{-Kx}$.

For any $x_0<0$ one has $R(y)\le C R(x_0)e^{\nu(y-x_0)}$ for $y\le x_0$, decreasing $\nu$ if needed. Indeed apply the absorption from section 3 on that half-line, with weight $\exp(\nu\min(x_0-y,M'))$; on the half-line $R^2\le bR$ and the only exterior data needed are on $[x_0,x_0+2]$, bounded by $C R(x_0)$ by assertion 1. Let $M'\to\infty$. On the other side $R(y)\le C R(x_0)e^{K(y-x_0)}$. Also $|\mathcal E_0(y)|\le C\delta^3R(y)$: each of the last two iterates equals $-\delta^2\mathcal A^{-1}g(u,0)$ up to $O(\delta^3\|u\|_w)$ in weighted norm by the recursion and the differential bound. Repeating the variation estimate with weight $w(y-x_0)$ now gives $|e(x_0)|\le C\delta^2R(x_0)$, since the homogeneous propagator bound still holds with this shifted origin. This proves the desired relative optical bound on the whole left region. Integration backwards gives the right region by the same argument, using the right tail for the initial condition.

By (5) there can be no point minimizing $R$ over its radius-two neighborhood within either region. We also need that $R$ falls low within bounded distance of the first threshold crossing. Otherwise there would be waves with $\delta\to0$ and intervals $[0,L_j]$, $L_j\to\infty$, on which $R\ge b/2$. Shorten to $L_j\le d_0/\delta$ and translate to their midpoints. Uniform bounds on $R,R',R''$ give a locally uniform subsequential limit $U\ge b/2$ with $D,\delta Q\to0$ locally. Thus (1),(4) give the scalar convolution and its exact cross-triangle identity with $U_0=\Phi(U)$, $D=\delta Q=0$. Translating this limit again to a minimizing sequence and extracting gives an entire solution attaining a positive minimum. The proof of (5) with zero errors rules this out. So there is a point $y\in[0,L_1]$ with $R(y)<b/2$ for a fixed $L_1$.

To use radius-two minimality, choose the low point even lower: take $b/(2C e^{2K})$ instead of $b/2$ in the preceding argument, with $C$ from assertion 1. Then if $z\in[L_1+3,d_0/\delta]$ has $R(z)\ge b$, the minimum on $[0,z]$ is farther than two from either endpoint by assertion 1. This contradicts (5). The right side is identical. Taking $\kappa=\sqrt2\,d_0/c$ proves assertion 2.

## 6. Limits

After centering at either edge the exponential envelope and isolation show that any local limit of $R$ decays exponentially on both sides. Local compactness in $C^1$ follows from $R''=P'_+-P'$ and the uniform bounds. Since $D\to0$ locally, the polynomial formula for $P'$ also yields local convergence of $R''$ and (1) gives the claimed scalar equation. The value at zero is $b$; positivity propagates by the kernel. At the maximum $M_*$, $c^2 M_*\le 4\Phi(M_*)$, strictly since equality would propagate a positive constant throughout the line. Applying this argument to a subsequence realizing the liminf proves assertion 3.

## Sources and scope

1. X. Zhang and Z. Cui, [proposal 10155](https://github.com/OpenRSI-Foundation/physics-commons/issues/10155), equations and isolated validated examples at a common speed.
2. F.-Y. Kuang, [submission 10797](https://github.com/OpenRSI-Foundation/physics-commons/issues/10797), [pinned proof](https://github.com/fykuang02/open-problem/blob/1b92f65e1efe8b55d7a33a02abbc1acae8c9c198/problems/PC-91148/README.md). We use its identities, localize its initial estimates and use its weighted absorption idea. Its finite splitting and all-fixed-derivative conclusions under a common budget are not claimed here without that hypothesis.
3. A. Hoffman and J. D. Wright, [arXiv:1703.00026](https://arxiv.org/abs/1703.00026), light-mass coordinates and nanopterons; T. E. Faver and H. J. Hupkes, [arXiv:2207.05121](https://arxiv.org/abs/2207.05121), accumulation question; C. J. Lustri, [arXiv:1905.07092](https://arxiv.org/abs/1905.07092), formal radiation cancellation. Small nonzero ripples are not admissible exact profiles here.
