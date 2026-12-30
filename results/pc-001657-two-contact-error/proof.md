# PC-1657 · r351 · partial result

**English translation.** The [Chinese source](original-zh.txt) controls. See the [line map](README.md), [sources](SOURCES.md) and the separate [post hoc review](review/README.md).

### Statement

Consider $U_t+F(U)_x=0$ on $\mathbb R$ in physical conservation variables $U\in\mathbb R^2$. Assume that $F$ and one entropy–entropy flux pair $(\eta,J)$ are smooth near zero, $DJ=D\eta\,DF$, $D^2\eta(0)$ is positive definite, $DF$ is strictly hyperbolic there and both characteristic fields are linearly degenerate. Fix $T,R,M>0$ and a standard small-BV, $L^1$ semigroup domain. Let $U_0$ belong to that domain.

For any $0<r\le1$, let $V$ be measurable, with **every** spatial slice supported in $[-R,R]$ and uniformly sufficiently small spatial total variation. Require

$$
\|V(0)-U_0\|_1\le r,\qquad
\|V(t)-V(u)\|_1\le M|t-u|+r\quad(0\le t,u\le T).
$$

For **every** $0\le u<v\le T$ and **every** $\phi\in C_c^1(\mathbb R^2)$, put

$$
\begin{aligned}
\mathcal L_{u,v}(g,f;\phi)
&=\int_{\mathbb R}g(V(u,x))\phi(u,x)\,dx
-\int_{\mathbb R}g(V(v,x))\phi(v,x)\,dx\\
&\quad+\int_u^v\int_{\mathbb R}
\big[g(V)\phi_t+f(V)\phi_x\big]\,dx\,dt .
\end{aligned}
$$

For the two coordinate densities $U_i$ require

$$
|\mathcal L_{u,v}(U_i,F_i;\phi)|\le r(v-u+r)\|\phi\|_{W^{1,\infty}},\quad i=1,2.
$$

For every such **nonnegative** test require only

$$
\mathcal L_{u,v}(\eta,J;\phi)\ge-r(v-u+r)\|\phi\|_{W^{1,\infty}}.
$$

Then

$$
\sup_{0\le t\le T}\|V(t)-S_tU_0\|_1\le C r^{1/14}.
$$

The TV threshold and $C$ depend only on $T,R,M$, the local system, entropy pair and semigroup domain, not on the particular admissible $r,V,U_0$. No common support condition is imposed on $U_0$. There is no second entropy assumption.

### 1. Exact contact geometry

Take local first integrals $p,q$ of the fast and slow fields respectively, both zero at the origin. Transversality and flow boxes give smooth coordinates $U(p,q)$ with $U_p$ slow and $U_q$ fast. On a smaller rectangle the chart is bi-Lipschitz, the speeds are $\lambda(q),\mu(p)$, and $\min\mu-\max\lambda\ge g_0>0$. Along either coordinate edge, flux and entropy-flux differences equal the constant speed times the corresponding density differences. Thus the edges are exact contacts in either direction. We use Lipschitz stability of the standard semigroup, its inclusion of sufficiently small-TV integrable states, and propagation of finitely many separated contacts at their own speeds up to first meeting. We do not assume $V$ solves the system.

### 2. Adaptive initial slice

For an integer $m\ge2$, let $\nu$ be the sum of the variation measures of the two coordinates of $V(0)$. Use the first points where $\nu([-R,x])$ reaches or exceeds $j\nu(\mathbb R)/m$, $1\le j<m$, removing duplicates and adding both endpoints. If total variation is zero take the zero state. Each open cell has mass at most $\nu(\mathbb R)/m$; large atoms lie on cell edges. Sample both coordinates at the same Lebesgue point in each cell and set the exterior to zero. The step state $U^m$ has total coordinate jump strength $B\le\nu(\mathbb R)$ and

$$
\|V(0)-U^m\|_1\le C/m,\qquad
\int|V(0)-U^m|^2\,dx\le C/m^2. \tag{1}
$$

Change $p$ first, then $q$, at each edge, omitting zero jumps. The $N\le2(m+1)$ labels carry signed increments of their respective families, of magnitudes $\alpha_j$. Only unlike families exchange order. Each coordinate remains a prefix sum in its own family, so exterior states stay zero and intermediate states stay in the chart with physical TV at most $CB$. Choose TV small enough that all such staircases lie in the domain.

### 3. Signed cancellation

For a slow or fast label take $(w,z)=(p,q)$ or $(q,p)$ and $\sigma=+1$ or $-1$, respectively. Write $s(z)$ for its speed and $\tau(w)$ for the other speed. Differentiation in $w$ shows $G=F-sU$ and $P=J-s\eta$ depend only on $z$. At either adjacent reference state $i=(W_i,H)$ set

$$
\ell_i=D\eta_i,\quad C_i=\eta_i-\ell_i U_i,\quad
E_i=\eta-\ell_iU-C_i,\quad J_i=J-J(i)-\ell_i(F-F(i)).
$$

Here $U_i$ denotes the reference vector, not a coordinate density. Since $G'=(\tau-s)U_z-s'U$ is nonzero at the origin, take $k=s'(H)G'(H)^T/|G'(H)|^2$. Then $kG'(H)=s'(H)$ without dividing by $s'$. Let $\Delta$ denote evaluation at $z$ minus evaluation at $H$, $d=z-H$, $b=\Delta s$, and $j=F-s(H)U-G(H)=bU+\Delta G$, so $|j|\le C|d|$. Then

$$
\begin{aligned}
&(1+kU)(J_i-s(H)E_i)-kjE_i\\
&=(1+kU)(\Delta P-\ell_i\Delta G+bC_i)+(b-k\Delta G)E_i
=\sigma D_i d^2 . \tag{2}
\end{aligned}
$$

**Hold $w=W_i$ fixed and differentiate with respect to $z$**, keeping the reference state fixed. The derivative of the first bracket is $(\tau-s)(D\eta-\ell_i)U_z-s'E_i$. It vanishes at $H$ and its derivative there is $(\tau-s)U_z^TD^2\eta_iU_z$. The coefficient $b-k\Delta G$ and its derivative vanish there as well. Taylor's integral remainder yields a smooth quotient, positive at the all-zero state with value $|\tau-s|U_z^TD^2\eta(0)U_z/2$. Thus $D_i\ge c>0$ locally and $|D_L-D_R|\le C\alpha$ at common $V,H$. Set the regional weight $A=1-L_0\sum_{\rm left}\sigma_j\alpha_j$. Choose $L_0c>2C+1$ before shrinking TV. Then $1/2\le A\le3/2$ and $\sigma(A_LD_L-A_RD_R)\ge\alpha$.

### 4. A conservative coordinate on each segment

For a label starting at $X$ at time $u$, put $l=X+s(H)(t-u)$ and $\xi=x-l$. Pull $V,j$ back to this frame; a star denotes spatial convolution with a smooth compactly supported probability kernel of width $\delta=A_0\sqrt r$. Define

$$
y=\xi+k\int_0^\xi V^*(u,b)\,db-k\int_u^t j^*(\theta,\xi)\,d\theta .
$$

At fixed $\xi$, $y_t=-kj^*$ and $y_\xi=1+kV^*(t)-kR_t$, where $R_t=V^*(t)-V^*(u)+\int_u^t\partial_\xi j^*$. Testing conservation with the moving kernel and then with its convolution against compactly supported bounded sign tests gives

$$
\|R_t\|_\infty\le Cr(T+r)/\delta^2,\qquad
\|R_t\|_1\le Cr(T+r)/\delta .
$$

The constant $G(H)$ disappears under spatial differentiation. Taking $A_0$ large and amplitudes small gives $1/2\le y_\xi\le2$. BV translation bounds give spatial $L^1$ errors $O(\sqrt r)$ for $y_\xi-1-kV$ at each time and $y_t+kj$ almost everywhere in time. Take a smooth nondecreasing step $\chi$ transitioning on $[-a,a]$ with $\chi'\le C/a$, and set $\chi_j(t,x)=\chi(y(t,x-l))$. The center $y=0$ is unique, the transition stays within $2a$ of it, and its speed relative to $l$ is bounded by $2\|kj^*\|_\infty\le C(\mathrm{TV}(V)+B)<g_0/4$.

### 5. Separation and restart

Initially and after each exchange, push successive slots right to enforce gaps of at least $64a$, moving each by at most $64Na$. Adjacent same-family labels have identical $H,s,k$. At a common physical point their history integrals cancel; the anchored initial primitives differ by at least $32a$, hence centers stay at least $16a$ apart. A slow-left, fast-right pair separates. Stop when the first adjacent fast-left, slow-right gap reaches $8a$. Exchange all such adjacent inversions with gap at most $16a$; they are disjoint. Reuse the slots, restore spacing, update transverse values and restart from the current slice. Each exchange removes an inversion, hence at most $K\le1+N^2/4$ segments are needed. No exchange is necessary at terminal time. These are comparison labels, not tracked jumps of $V$.

### 6. Strip energy

With disjoint transitions form the nonnegative partition $1-\chi_1,\chi_1-\chi_2,\ldots,\chi_N$ denoted by $\pi_i$. Set $\mathcal E(t)=\int\sum_i A_i\pi_i E_i(V)\,dx$. Test the entropy with $\sum_i A_i\pi_i$ and conservation with $-\sum_i A_i\ell_i\pi_i$. Cut off in the common zero exterior where relative flux vanishes. Constants have zero residual. The combined test norm is at most $C/a$. For fixed $V$, compact Lipschitz tests follow by constant time extension beyond the two endpoints, cutoff and positive mollification, preserving nonnegativity, endpoint convergence and uniformly bounded derivatives converging almost everywhere.

Moving each boundary term to the left gives $\chi'$ times the left-minus-right weighted difference of $y_\xi(J_i-s(H)E_i)+y_t E_i$. Apply (2). Adjacent weighted density and normal-flux differences are $O(\alpha_j)$, so coordinate errors sum against strength, not label count. On every segment prefix $[u,v]$, with $\Delta t=v-u$,

$$
\mathcal E(v)+\sum_j\alpha_j\int_u^v\!\int\chi'(y_j)d_j^2\,dx\,dt
\le\mathcal E(u)+C\left[\Delta t\sqrt r/a+r(\Delta t+r)/a\right]. \tag{3}
$$

Here $\chi'$ is the scalar derivative and $\int\chi'(y_j)\,dx\le2$.

### 7. Hard interfaces and total cost

Use barycenters $Z_j=\int x\,\partial_x\chi_j\,dx$ as distinct hard interfaces, each within $2a$ of its center. For the hard state $W$ the weighted energy differs from the soft comparison by at most $CaB$. Across an exchange and push each label moves by $O(Na)$. The coordinates $p,q$ and the weight are their leftmost values plus prefix sums of the corresponding increments. Since the physical state $W=U(p,q)$ depends Lipschitz continuously on these coordinates in the chart, the changes in $W$ and the weight at each point are bounded by a constant times the sum of the strengths of labels sweeping across that point. Both the hard $L^1$ jump cost and the soft energy increase on the same slice of $V$ are at most $CNaB$ per restart, also for the initial push. Add (1) and (3) without iterating norm-equivalence factors:

$$
\sup\mathcal E+\sum_{\rm segments,\,j}\alpha_j\iint\chi'(y_j)d_j^2
\le CD,\qquad D=m^{-2}+KNa+\sqrt r/a+r/a+Kr^2/a . \tag{4}
$$

If $N=0$, test relative to zero directly for a bound $C(m^{-2}+r)$ on the energy. If $KNa\le1$, the supports of $W,V$ stay within radius $R+C(T+1)$. Local quadratic coercivity and Cauchy–Schwarz give $\|V-W\|_1\le C\sqrt D$, including either segment version at a restart.

### 8. Return to the semigroup

Integration by parts in moving coordinates gives $Z'_j-s_j=k_j\int\chi'(y_j)j^*\,dx$; equivalently differentiate the integral of a step minus the transition in a fixed large box in that frame. Using $|j|\le C|d|$, BV convolution error, (4) and $\sum_{\rm segments,\,j}\alpha_j\iint\chi'\le2TB$ yields

$$
\sum_{\rm segments,\,j}\alpha_j\int|Z'_j-s_j|\,dt\le C(\sqrt D+\sqrt r/a).
$$

Within a segment $W$ is Lipschitz in $L^1$. Almost everywhere its short-time distance quotient from the true evolution is at most $C\sum_j\alpha_j|Z'_j-s_j|$, since separated contacts propagate at their own speeds before meeting. Fix any terminal time $b\in[0,T]$. On each segment up to $b$, the curve $t\mapsto S_{b-t}W(t)$ is Lipschitz. By the semigroup law, its upper right metric derivative is bounded almost everywhere by the preceding short-time estimate times the semigroup Lipschitz constant. Integrate this derivative bound for the real-valued distance to a fixed point (take the curve's value at the start of the segment). Sum over segments and add $CKNa$ for restarts and $C(r+1/m+Na)$ for the initial comparison. Stability is not iterated at every restart. The argument can stop at any $b$, including an exchange time.

### 9. Balance and example

Take $m=\lceil r^{-1/14}\rceil$, $a=r^{5/14}$. Then $N=O(m)$, $K=O(m^2)$, $KNa=O(r^{1/7})$, $\sqrt r/a=r^{1/7}$, $r/a=r^{9/14}$ and $Kr^2/a=O(r^{3/2})$. Thus $D=O(r^{1/7})$ and the all-time error is $O(r^{1/14})$. For $r$ bounded away from zero, enlarge the constant using the support bound, initial error and stability relative to zero.

For a genuinely coupled example, let $g=1+2p-q$, $U=(p+q^2,q+p^2)/g$, $F=qU+(q^2,q)$, $\eta=(p^2+q^2)/g$ and $J=q\eta+q^2$. Then $F-(1+2p)U=-(p,p^2)$ and $J-(1+2p)\eta=-p^2$. The speeds $q$ and $1+2p$ each depend on the other coordinate, $DU(0)=I$ and $D_U^2\eta(0)=2I$. The proof does not require straight contact curves or this parametrization.
