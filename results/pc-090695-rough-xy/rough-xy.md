# Mesoscopic Brownian roughness in the three-dimensional random-field XY model

This is a partial result for [the periodic model](https://github.com/OpenRSI-Foundation/physics-commons/issues/5345). Use its joint law (iid uniform field directions, then the normalized Gibbs law), and Euclidean lengths. Write spins as complex numbers of modulus one.

Let $H\downarrow0$, $\beta\ge 2H^{-4}\log(32\pi/H^4)$ and $L\ge H^{-2}$. For any $R\to\infty$ with
$$H\sqrt R\,(1+|\log H|)^{15}\to0,$$
the field
$$
X_R(t)=\frac{\operatorname{Arg}(\overline S_0 S_{\lfloor Rt\rfloor})}{H\sqrt R}
$$
(principal argument) converges in finite-dimensional distributions and in law in local $L^2(\mathbb R^3)$ to a centered real Gaussian field with covariance
$$
\frac{|t|+|u|-|t-u|}{16\pi}.
$$
The limit is independent of the initial spin in joint convergence. In particular on each ray it is Brownian motion with variance rate $1/(8\pi)$. For **every** sequence $|x|=R$ in this range,
$$
1-G_{\beta,H,L}(x) \sim H^2 |x|/(16\pi).
$$
Thus the same equivalent holds for either thermodynamic envelope of the deficit. At distances $H^{-a}$ for $0<a<2$ this determines both sides and the amplitude of the vanishing deficit, not just persistence of order.

The input is Yixiong Chen's [accepted weak-field estimate](https://github.com/OpenRSI-Foundation/physics-commons/issues/6365), specifically intermediate results in the [fixed proof](https://github.com/Schuture/physics-commons-solutions/blob/cffaa2f99cf57da920998b82dc384f441bead586/PC-90695-random-field-xy/Solution.lean). Its stated bound is $G\ge1/2$ out to $cH^{-a}$ for each $a<2$ at sufficiently low temperature. Even its linearization projects onto a **random**, potentially field-dependent tangent; treating the direction as independent without proof would not give the asymptotic. We remove this dependence below. Neither the Imry-Ma crossover itself nor the fixed-positive-field large-distance alternatives are settled here.

## Linearization input

Take the largest integer $J$ with $H8^{J/2}(J+1)^3\le1$, and put $\Lambda=J+1$, $m=8^{-J}$. Then $\Lambda\asymp|\log H|$, $H8^{J/2}\Lambda^4\ge1$ eventually by maximality, and $179e^{-100\Lambda/8}\le H^2$ eventually by the same comparison. Thus `Par` holds (including $\Lambda\ge10^8$ eventually), $8^J\le L$, and $mR\le H^2\Lambda^8 R=o(1)$. The thermal hypothesis of `E_bound` holds because $(6+H)/16+1/2<1$.

With $\Delta$ the sum of three unnormalized second differences set $\Psi=(m^2-\Delta)^{-1}n$, $P_s z=(z-s^2\bar z)/2$. For $b=2^q e_i$, $0\le q\le3J$, the cited `E_bound` followed by `rm_bound` gives
$$
\|S_{y+b}-S_y-H P_{S_y}(\Psi_{y+b}-\Psi_y)\|_2
\le 2 |b| H^2\Lambda^{15}. \tag{1}
$$
Indeed `GG_eq`, `mu`, `Gj` give the stated resolvent, `inc` subtracts the original kernel from its translate by $b$, `Dl` convolves that difference with $n$, `VV` is $S_0^2$, and `rm` is the expression on the left before taking the norm `nm`. The bound is $2^q\Lambda^2(E+H^2)$ with $E=H^2\Lambda^{13}$; translation uses joint stationarity. These two cited estimates are the only non-elementary model inputs.

## Unprojected increments

Let $D_y(b)=\Psi_{y+b}-\Psi_y$. Its mean square is
$$
V(b)=L^{-3}\sum_k\frac{2(1-\cos(k\cdot b))}{(m^2+4\sum_i\sin^2(k_i/2))^2},
$$
with $k$ in the centered torus dual grid of spacing $2\pi/L$. In particular $V(b)\le C|b|$ for $1\le |b|\le L/2$: on dyadic shells of radius $s$ the contribution is at most $C\min(1,s^2|b|^2)/s$ by counting grid points, omitting zero. Independence and centering also give $\mathbb E|D_y(b)|^4\le C V(b)^2$ by expanding and retaining only repeated indices.

For $b/R\to t$, rescaling $p=Rk$ yields
$$
V(b)/R\longrightarrow \int_{\mathbb R^3}
\frac{2(1-\cos(p\cdot t))}{|p|^4}\frac{dp}{(2\pi)^3}
= |t|/(4\pi).
$$
Indeed the mesh tends to zero, the integrands converge uniformly on compact annuli, and the same shell bound gives tails $O(\epsilon+1/M)$ outside $\epsilon\le|p|\le M$. For the integral, align one axis with $t$ and integrate out the two transverse variables to get $\pi/p_\parallel^2$ for the denominator integral, then use $\int_{\mathbb R}(1-\cos v)v^{-2}dv=\pi$.

Consequently $D_0(b)/\sqrt R$ converges jointly for any finite list of such displacements to a two-component Gaussian field $Z(t)$ with independent coordinates each having the covariance in the statement. Indeed each coordinate has half the total variance, and polarization uses stationary increments. Each single site's coefficient before normalization is bounded by $2L^{-3}\sum_{k\ne0}(4\sum_i\sin^2(k_i/2))^{-1}=O(1)$ by shell counting. Thus the bounded independent summands satisfy Lindeberg after normalization, including for arbitrary fixed linear combinations.

## Freezing and removing the tangent

For $|b|\le A R$ with any fixed $A$, use a coordinate path with binary step lengths (reverse a positive step for a negative one, keeping its original projection anchor). All steps are allowed in (1) eventually. Their square roots sum to at most $C\sqrt{|b|}$ by geometric summation. Thus
$$
\|S_{y+b}-S_y\|_2\le C(H\sqrt{|b|}+H^2\Lambda^{15}|b|)\le C_A H\sqrt{|b|}.
$$
Replace all projection anchors on the path by $S_y$. For an anchor $S_v$, $\|S_v-S_y\|_4\le (2\|S_v-S_y\|_2)^{1/2}=o(1)$ uniformly. Since $P_s$ is Lipschitz in $s$, the fourth moment bound and Holder's inequality cost $o(H\sqrt R)$ in total in $L^2$. The summed error in (1) is also $o(H\sqrt R)$. Telescoping gives
$$
(S_{y+b}-S_y)/(H\sqrt R)=P_{S_y}D_y(b)/\sqrt R+o_{L^2}(1). \tag{2}
$$

Write $W_y$ for the list of normalized unprojected increments based at $y$, with displacements $b_j/R\to t_j$. For bounded Lipschitz $f,g$, stationarity and spin freezing give, for fixed integers $K,B>0$ and $y_l=\lfloor lBR\rfloor e_1$,
$$
\mathbb E f(S_0)g(W_0)=
\mathbb E f(S_0)K^{-1}\sum_{l=1}^K g(W_{y_l})+o(1).
$$
For fixed $K,B$ the list converges jointly to increments $Z(lBe_1+t_j)-Z(lBe_1)$ by subtracting increments from zero. As $B\to\infty$ distinct lists become independent: cross covariances are mixed second differences of the Euclidean norm at separation at least $B$, hence $O(1/B)$ by its Hessian. Therefore the limiting variance of the average, first letting $H\to0$ then $B\to\infty$, is at most $\|g\|_\infty^2/K$. Cauchy-Schwarz and then $K\to\infty$ prove asymptotic independence from $S_0$, which is exactly uniform by rotation symmetry. No spatial mixing of the Gibbs law is used.

Now (2) gives the claimed Gaussian limit for the signed tangent component, since projection onto any independent unit direction gives the same scalar law. The squared normalized chords are uniformly integrable along each sequence by (2), the fourth moment estimate and the vanishing $L^2$ error. The principal angle differs from its sine by $o_{L^2}(H\sqrt R)$: their difference divided by chord length is bounded and tends to zero in probability (set the ratio to zero at coincidence). This proves finite-dimensional convergence. Taking second moments in (2) gives the asserted deficit by $2(1-G)=\mathbb E|S_x-S_0|^2$, passing to subsequences of $x/R$ on the unit sphere. Uniformity over allowed $L$ follows from the sequential statement.

Finally, on any bounded cube approximate the normalized sine field by its values at the lower corners of mesh-$\delta$ cells. The expected squared $L^2$ error is $O(\delta+1/R)$ by the spin increment bound. The same approximation for the continuous Gaussian version costs $O(\delta)$ by its variogram (continuity follows by Gaussian higher moments). Finite-dimensional convergence and then vanishing mesh give convergence in law on the cube. Replacing sine by angle costs vanishing mean squared integral by the preceding angle estimate and dominated convergence, using the spin bound and $|\operatorname{Arg}z|\le(\pi/2)|z-1|$ on the circle. Exhausting space by cubes proves the local claim.
