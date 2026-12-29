# A rotating family for the five-dimensional Gaussian random-field XY model

Use the Hamiltonian, Gaussian normalization and fixed boundary in [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/5701). Put $R=L+1$, $N=(2L+1)^5$, $q=\lambda\sqrt{\log(2R)}$.

**Partial result.** There are absolute $c,C>0$ such that if $Rq^2\le c$, then
$$
 1-\mathbb E\langle \sigma_0\cdot e_1\rangle
 \le C\left[q^2+R^4q^8+R^{-10}
                  +N\log(2\beta)/\beta\right],\qquad \beta\ge1.       \tag{1}
$$
At zero temperature omit the last term. In particular the magnetization tends to one along $R\to\infty$ with $R\le\lambda^{-a}$ for any fixed $0<a<2$ and $\beta/(N\log(2\beta))\to\infty$. There is a positive lower bound on growing boxes up to a small constant times $\lambda^{-2}/\log(1/\lambda)$ at sufficiently low box-dependent temperature. This does **not** take $R\to\infty$ at fixed disorder, even for ground states.

[Kuang's earlier result](https://github.com/OpenRSI-Foundation/physics-commons/issues/8952) gives control up to order $\lambda^{-1}$ at zero temperature. We use the cubic expansion in [its Section 4](https://github.com/fykuang02/open-problem/blob/cfe82d7e72035e653ec7e8dd84896043d942925e/problems/PC-90703/README.md), but need a uniform bound on the entire cubic field, not just a coefficient of the expected magnetization. Compare also the [three-dimensional correlation estimate](https://github.com/OpenRSI-Foundation/physics-commons/issues/6365) for translation-invariant laws with fixed-length random fields. Here the comparison is at the center of a pinned box. The key is to solve simultaneously for every boundary angle and use that family to compare even with configurations having winding.

## Linear estimates

Let $D$ be the oriented edge difference on zero-boundary functions, $H=D^*D$, $G=H^{-1}$, with counting measure. We use
$$
 \|G\|_{\infty\to\infty}\le CR^2,\quad
 \|DG\|_{\infty\to\infty}+\|GD^*\|_{\infty\to\infty}\le CR,\quad
 \|DGD^*\|_{\infty\to\infty}\le C\log(2R).                         \tag{2}
$$
Rows of $G$ have bounded $\ell^2$ norm. The matrix $|GD^*|\,|DG|$ (entrywise absolute values before multiplication) also has uniformly bounded row $\ell^2$ norms.

Here are details. Odd reflection across the coordinate boundary planes gives the mean-zero torus inverse of period $4R$ applied to the odd extension. Thus $G(x,y)$ is a signed sum of $2^5$ translates/reflections in $y$ of the torus Green kernel. This formula vanishes when either argument is on the boundary, so edge differences in either variable use the same formula up to orientation and shifts. On the torus with counting measure the centered heat kernel at $t\le R^2$ has $\ell^p$ norm at most $C(1+t)^{-5(1-1/p)/2}$ by the Fourier sum for the supremum and bounded one-norm. One difference costs an additional $(1+t)^{-1/2}$: in one dimension the one-norm of the difference is at most twice the maximum by unimodality (the outward differences satisfy the heat equation with antisymmetric ghost values at the two ends and nonnegative initial data). Use products and split time in half for convolution. Two differences follow by splitting again. Beyond $R^2$ the Fourier sum gives $CR^{-5(1-1/p)-j}e^{-ct/R^2}$ for $j$ differences, $0\le j\le2$. Integration gives (2) and the row $\ell^2$ bound. In particular a first difference of the torus Green kernel has bounded $\ell^{4/3}$ norm since $5/8+1/2>1$. For the absolute matrix product expand the two finite image sums, and sum over the intermediate edge base point on the full torus for an upper bound. Each term is a convolution up to translations and coordinate reflections, hence bounded in $\ell^2$ by Young's inequality with $4/3,4/3$. There are only boundedly many image and edge types.

## A uniformly small approximate family

For a boundary angle $s$ resolve the unit-variance field into independent longitudinal and transverse components $X,Y$ relative to $(\cos s,\sin s)$. Write
$$
 b=GY,\qquad c_2=-G(Xb),\qquad
 f=G[D^*(Db)^3/6-Xc_2-Yb^2/2],\qquad
 A_x(s)=s+\lambda b_x+\lambda^2(c_2)_x+\lambda^3 f_x .
$$
Boundary corrections are zero. All three coefficients have uniformly bounded second moments at every site. For $b$ this follows from (2), and for $c_2$ by conditioning on $Y$. For the last two terms of $f$, with $g_i=G(x,i)$, the expression is
$$
 \sum_{ij}g_iG(i,j) X_i X_j b_j-\tfrac12\sum_i g_iY_i b_i^2 .
$$
On Wick ordering, the terms $\sum_i g_i G(i,i)b_i$ cancel, leaving linear part $-\tfrac12\sum_i g_i\mathbb E[b_i^2]Y_i$. The cubic tensors before symmetrization have squared norms
$$
 \sum_{ij}g_i^2 G(i,j)^2 \mathbb E[b_j^2],
 \qquad \tfrac14\sum_i g_i^2(\mathbb E[b_i^2])^2 ,
$$
both bounded, and the Wick isometry costs at most $3!$. For the odd edge cubic use Gaussian Poincaré: its derivative in $Y_j$ has $L^2$ norm at most $C\sum_e |(GD^*)_{xe}|\,|(DG)_{ej}|$ since $(Db)_e$ has bounded fourth moment. The last assertion of (2) then suffices.

The coefficients are trigonometric polynomials of degree at most three. Apply Gaussian polynomial hypercontractivity $\|P\|_p\le(p-1)^{j/2}\|P\|_2$ for degree at most $j$ and $p\ge2$ at seven equispaced angles, with $p$ a sufficiently large multiple of $\log(2R)$. Markov's inequality and a union bound give, except on an event of probability $O(R^{-10})$, bounds $C(\log(2R))^{j/2}$ for each degree $j=1,2,3$ coefficient, also including the input field at degree one. By finite Fourier inversion these hold throughout $|\Im s|\le 2$ with adjusted constants. Work on this event below.

Let $\mathcal F$ be the angular gradient of the Hamiltonian:
$$
 \mathcal F_x(\theta)=\sum_{y\sim x}\sin(\theta_x-\theta_y)
 -\lambda\eta_x\cdot(-\sin\theta_x,\cos\theta_x).
$$
On $|\Im s|\le 1$ we have $A-s=O(q)$ with its first three derivatives (derivatives of the difference), and $r_x(s)=\mathcal F_x(A(s))=O(q^4)$ also with one derivative. Indeed the three displayed coefficients cancel the powers through degree three by Taylor expansion, with bounded degree of the graph and $\lambda|\eta_x|\le Cq$. Derivatives follow by the strip margin.

## Exact correction in the family coordinate

Seek $\Theta_x(s)=A_x(s+v_x(s))$, $v=0$ on the boundary. Use the norm $\|v\|_*=\|v\|_\infty+R\|Dv\|_\infty$ at fixed complex $s$, $|\Im s|\le1/2$. Multiply the equation at $x$ by $A_x'(s+v_x)$. With $u_x=s+v_x$, it becomes
$$
 Hv+D^*B(v)+P(v)+Q(v)=0,
 \qquad P_x=A_x'(u_x)r_x(u_x).
$$
To verify this, the additional contribution at $x$ from edge $xy$ beyond $P_x$ is
$$
 \int_{u_y}^{u_x} A_x'(u_x) A_y'(t)\cos(A_x(u_x)-A_y(t))\,dt .
$$
Replace the fixed $u_x$ in the integrand by $t$. The resulting integrand $a_{xy}(t)$ is symmetric in $x,y$, and $a_{xy}-1=O(q)$ with its derivative. Thus $B_{xy}=\int_{u_y}^{u_x}(a_{xy}(t)-1)\,dt$ in orientation $x-y$. The discarded terms summed at each site are $Q_x$. For $\|v\|_*,\|w\|_*\le m\le1/4$,
$$
 \|B(v)-B(w)\|_\infty\le Cq R^{-1}\|v-w\|_*,
 \quad \|P(v)-P(w)\|_\infty\le Cq^4\|v-w\|_*,
 \quad \|Q(v)-Q(w)\|_\infty\le CmR^{-2}\|v-w\|_* .
$$
Indeed parameterizing the segment by $t=u_y+\xi(u_x-u_y)$ writes each error as $(u_x-u_y)^2$ times a bounded function with bounded first derivatives, by the fundamental theorem of calculus in the fixed argument. The divergence term is a single difference times an average of $a-1$. These bounds require no derivatives of $v$ in $s$.

By (2) the fixed-point map $-G[D^*B+P+Q]$ has value at zero of norm at most $C_0 R^2q^4$ and Lipschitz constant at most $C(q\log(2R)+R^2q^4+m)$. Take $m=2C_0 R^2 q^4$. Since $\log(2R)/\sqrt R$ is bounded, $Rq^2$ sufficiently small makes this a contraction into the ball. Iteration from zero gives a real solution for real $s$, periodic $v$, and analyticity on the strip. Cauchy estimates give $\|v'\|_*\le C m$ on the real axis. In particular $\Theta_x(s+2\pi)=\Theta_x(s)+2\pi$, $\Theta_x'=1+O(q+m)$ and every site map is an increasing circle diffeomorphism. Neighboring lifts differ at equal arguments by $O(q+m/R)$.

## Comparison including winding

For a competitor with boundary angle zero write its angles as $\Theta_x(s_x)$ modulo $2\pi$, with $s_x\in[-\pi,\pi)$, zero at the boundary. For an edge let $F(s,t)=-\cos(\Theta_x(s)-\Theta_y(t))$. Define primitives $I_x,I_y$ on the real line, zero at zero, with derivatives $F_1(s,s),F_2(s,s)$ respectively (edge indices suppressed). Thus $I_x(s)+I_y(s)=F(s,s)-F(0,0)$. The sum of incident primitives at any interior site cancels the change in its field energy exactly by stationarity of the family, after integration in $s$. Therefore the total energy excess over $\Theta(0)$ is a sum of
$$
 F(s_x,s_y)-F(0,0)-I_x(s_x)-I_y(s_y).
$$
First shift $s_y$ by a multiple of $2\pi$ to $t$ with $|t-s_x|\le\pi$. The shifted expression is $\int_{s_x}^t [F_2(s_x,z)-F_2(z,z)]\,dz$. Since $F_{12}(s,z)=-\cos(s-z)+O(q+m)$ uniformly, this is $1-\cos(t-s_x)+O((q+m)|t-s_x|^2)$, at least a fixed positive multiple of $|e^{is_x}-e^{is_y}|^2$.

The period of either primitive is $O(q^2+m/R)$, **not** estimated by the size of $\Theta'-1$ alone. For example in $\int_0^{2\pi}\sin(\Theta_x-\Theta_y)\Theta_x'\,ds$ change variables to $z=s+v_x(s)$. Replacing the neighbor argument $s+v_y(s)$ by $z$ costs $O(m/R)$. The remaining integral is $\int_0^{2\pi}\sin(A_x(z)-A_y(z))A_x'(z)\,dz$ by periodicity. Its order-one-in-$\lambda$ term has zero mean since $b$ is a first harmonic; the rest is $O(q^2)$.

To bound the total period cost one must account for edges crossing the representative cut even with tiny circular separation. Instead choose the cut uniformly in $[\pi/2,3\pi/2]$, using representatives in $(\mathrm{cut}-2\pi,\mathrm{cut}]$ at every site. This leaves the physical energy and all site cancellations unchanged. The probability of needing a shift is at most $|t-s_x|/\pi$ (short arc length divided by $\pi$); if the arc meets the allowed cuts, at least one endpoint has circular distance at least $\pi/2$ from zero, except possibly for antipodal ties where the same bound on the larger distance holds. Thus with $z_x=e^{is_x}-1$ the expected absolute shift cost per edge is at most $C(q^2+m/R)|z_x-z_y|(|z_x|+|z_y|)$. Summing by Cauchy–Schwarz and Dirichlet Poincaré costs at most $C(Rq^2+m)\sum|Dz|^2$. For sufficiently small $Rq^2$ this proves
$$
 H^{\eta,\lambda}_L(\sigma)-H^{\eta,\lambda}_L(\Theta(0))\ge c_1\sum|Dz|^2 .
$$
In particular the configuration at zero is the unique minimizer on this event. By Dirichlet evaluation $|z_0|^2\le G(0,0)\sum|Dz|^2$, and the site maps are uniformly Lipschitz. Since $|\Theta_0(0)|\le C(q+m)$, the center deficit is bounded by $C(q^2+m^2)$ plus a constant times the energy excess.

Finally a product of angular intervals of radius $1/\beta$ around the minimizer has probability $(1/(\pi\beta))^N$ under the reference law and excess at most $CN/\beta$ by bounded local forces. The Gibbs variational inequality (nonnegative relative entropy) bounds the Gibbs mean excess by $CN\log(2\beta)/\beta$. On the exceptional disorder event the deficit is at most two. This proves (1).
