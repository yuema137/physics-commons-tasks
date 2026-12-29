# A global stretched-exponential upper bound for five cosine rotors at equilibrium

Partial solution of [PC-90587](https://github.com/OpenRSI-Foundation/physics-commons/issues/4169). Take all four $W_i=-\cos$, arbitrary positive frictions, and $T_1=T_5=1/\beta>0$. Write $P_t$ for the stated semigroup and $\pi=Z^{-1}e^{-\beta H}\,dq\,dp$. Then for every $0\le\theta_1<\beta$ and $\theta_2>\theta_1$,
$$
 \sup_{|f|\le e^{\theta_1 H}}|P_t f(x)-\pi f|
 \le C e^{\theta_2 H(x)}\exp(-c t^{1/9}),\qquad t\ge0. \tag{1}
$$
Constants may depend on the temperatures, frictions and weights. There are **no momentum or nonresonance restrictions**. The Gibbs probability is the unique invariant probability.

[Cuneo and Eckmann, Theorem 1.3](https://arxiv.org/abs/1504.04964) prove a weighted upper bound with exponent $1/2$ for four rotors including unequal baths. For five, [PCR-4993](https://github.com/OpenRSI-Foundation/physics-commons/issues/4993), [PCR-5410](https://github.com/OpenRSI-Foundation/physics-commons/issues/5410) and [PCR-5587](https://github.com/OpenRSI-Foundation/physics-commons/issues/5587) establish persistence, equilibrium **lower** bounds and a central cooling law. In particular [Kuang's side Poisson argument](https://github.com/fykuang02/PC-90587/blob/v1/README.md) uses polynomial Malliavin estimates for isolated side pairs. We give an explicit observation cost for the full chain and turn it into an upper bound by controlling a gradient by the **one-step variance**, not just by the size of the observable. This proves the equal-temperature case of milestone 2. It neither reaches $1/4$ nor proves existence for unequal temperatures.

## 1. Simultaneous transmission on a positive fraction of time

Work on $[0,1]$, lifting angles. Set $R=1+|p(0)|$, $z_i=q_{i+1}-q_i$, $c_i=\cos z_i$. Use a random $K\ge2$ with moments of all orders independent of the starting point. Below, polynomial losses in $K$ mean bounds $CK^C$ with deterministic constants; positive polynomial lower bounds mean $cK^{-C}$. We may enlarge $K$ by fixed powers. We prove that on **every** interval $J\subset[0,1]$ of a given fixed length $l_0>0$, there is a set of measure at least $cK^{-C}$ on which
$$
 |c_1|,\ |c_2|\ge cK^{-C}. \tag{2}
$$
The reflected assertion holds for $c_4,c_3$. This step and the covariance bound do not need equal temperatures.

First, on every interval $I$ of length $l\le1$,
$$
 \sup_I |c_1|\ge c K^{-C}l^3 .
 \tag{3}
$$
Indeed in distributions
$$
 z_1''+\gamma_1 z_1'=\gamma_1 p_2(0)+b(t)-\sigma_1\dot B^1,\qquad
 |b|\le C,\quad \sigma_1=\sqrt{2\gamma_1T_1},
$$
since $|p_2(t)-p_2(0)|\le2$. Fix a nonzero smooth mean-zero bump supported inside $(0,1)$, of unit $L^2$ norm. For integer $N$ and each dyadic interval of length $d$, subdivide into $N/d$ equal intervals of length $s=d^2/N$. On these use translated rescaled bumps of unit $L^2$ norm. Their Brownian integrals are independent standard normals within this subdivision. The probability that none has absolute value at least one is at most $e^{-cN/d}$. Summing over dyadic intervals gives $Ce^{-c'N}$, so there is a random integer $N$ with exponential tail for which all intervals pass, simultaneously for both baths. Take $N$ above a deterministic constant so the bounded term tested against a bump costs at most $\sigma_1/2$ (and likewise on the right). Every $I$ contains a dyadic interval of length at least $l/4$. If $\sup_I|c_1|<1/2$, continuity traps $z_1$ within $C\sup_I|c_1|$ of one fixed zero of cosine. Integrating by parts against the successful bump gives $\sigma_1/2\le C\sup_I|c_1|\,s^{-3/2}$. This proves (3). Take $K$ to include $N$ and both Brownian suprema.

We need a measure version: on every $I$, $|c_1|$ exceeds $c(l/K)^C$ on a set of length at least $c(l/K)^C$. Write
$$
 z_1'=a-b_0 e^{-\gamma_1 t}+O(K),\qquad a=p_2(0),\quad b_0=p_1(0).
$$
This follows from the explicit thermostatted equation by integration by parts. Put $D=|a|+|b_0|$. If $D\le C_0 K/l^2$, (3) and the derivative bound give the assertion by taking a one-sided neighborhood of a maximum. Otherwise the deterministic part has constant sign and magnitude at least $cDl$ on a subinterval of length at least $cl$: if $|b_0|\le D/4$ this holds throughout, and otherwise its derivative has magnitude at least $cD$. Thus on that subinterval $cDl\le |z_1'|\le CD$ by taking $C_0$ large. The swept angle exceeds $4\pi$, and a fixed fraction of it has $|\cos|\ge1/2$, giving time at least $cl^2$. This proves the measure assertion uniformly over intervals.

Now $|z_2''|\le4$. If $|z_2'(0)|$ exceeds a sufficiently large constant depending on $l_0$, then on $J$ the phase is monotone with speed comparable to $|z_2'(0)|$. The measure where $|c_2|<\eta$ is at most $C\eta$ for $0<\eta<1/2$, by counting periods including the two end pieces. Choose $\eta$ smaller than half the preceding measure lower bound divided by $C$. Otherwise $|z_2'|$ is bounded by a fixed constant. If $\sup_J |c_2|=\epsilon<1/2$, $z_2$ stays within $C\epsilon$ of a fixed cosine zero with sine $\sigma=\pm1$. Multiply
$$
 z_2''=\sin z_3-2\sin z_2+\sin z_1
$$
by $\sigma$ and a nonnegative smooth cutoff supported in $J$ equal to one on its middle half. Twice integrating by parts using proximity to that constant zero gives
$$
 \int_{\text{middle half}}(1-\sigma\sin z_1)\,dt\le C\epsilon
$$
since $1-\sigma\sin z_3\ge0$ and $1-\sigma\sin z_2=O(\epsilon^2)$. But $1-\sigma\sin z_1\ge c_1^2/2$. The measure assertion forces $\sup_J|c_2|\ge cK^{-C}$. By bounded derivative it remains at least half that large on an interval of length $cK^{-C}$ inside $J$. Applying the measure assertion there proves (2). Reflection reverses the chain with the same equations for the reflected differences.

## 2. A uniform observation inequality

Let $J_t$ be the spatial Jacobian of the stochastic flow, $\Sigma$ its constant noise matrix, and
$$
 A h=\int_0^1 J_s^{-1}\Sigma h(s)\,ds,\qquad
 h\in L^2([0,1];\mathbb R^2).
$$
We show
$$
 AA^*\ \ge\ cK^{-C}R^{-8} I . \tag{4}
$$
For any unit vector $v$, write $(b,a)=J_s^{-t}v$ (inverse transpose, angle components first). With $\Gamma$ the diagonal friction matrix and $L(s)$ the symmetric derivative of the interaction force with respect to angles,
$$
 b'=-L a,\qquad a'=-b+\Gamma a,\qquad a''=La+\Gamma a'.
$$
The off-diagonals of $L$ are the successive $c_i$. The coefficients are bounded, so $|(a,a')|$ is bounded above and below by positive constants and $|a''|\le C$. Some component $a_j$ has fixed sign and $|a_j|\ge c$ on an interval of fixed length $l_0$: at time zero either a component is large or a derivative is large and stays of that sign for a fixed time. These constants are uniform in $v$.

Use the nearer bath, taking the left for $j=3$, and relabel by reflection if needed so $j\le3$. The observation is $\int(\sigma_1^2 a_1^2+\sigma_5^2 a_5^2)$. Since $|c_i'|\le CKR$, partition the selected interval into equal cells of length $r\asymp cK^{-C}/R$, small enough that on each cell meeting the good set (2) both cosines keep their signs and are at least $\eta=cK^{-C}$ in magnitude. The total length of those cells is at least $cK^{-C}$. On each such cell we claim
$$
 \|a_1\|_{L^2(\mathrm{cell})}\ge c\eta^{C} r^{4+1/2}. \tag{5}
$$
For $j=1$ this is immediate. For $j=2$, test $a_1''-\gamma_1 a_1'-L_{11}a_1=c_1a_2$ against a nonnegative smooth unit-integral bump on the cell. The right side has absolute average at least $c\eta$; integration by parts bounds the left by $Cr^{-5/2}\|a_1\|_2$.

For $j=3$, test $a_2''-L_{22}a_2=c_1a_1+c_2a_3$ the same way. Either $\|a_1\|_2\ge c\eta r^{1/2}$ or $m=\sup_{\rm cell}|a_2|\ge c\eta r^2$. In the latter case $\sup|a_2'|\le 2m/r+Cr$ by the mean value theorem and the second derivative bound. On a subinterval of length $c\eta r$ it therefore keeps sign with magnitude at least $m/2$. Testing the first equation on that subinterval yields $\|a_1\|_2\ge c(\eta r)^{5/2}\eta m$, proving (5). Squaring and summing proves (4) simultaneously for all directions. In particular no separate estimates for resonant momenta are required.

## 3. From observation to one-step variance

We use standard Wiener integration by parts; see [Hairer, Theorem 3.2 and Propositions 3.5–3.6](https://arxiv.org/abs/1103.1998). Write $\mathcal D$ for Wiener differentiation and $\delta_W$ for its adjoint. All positive-order spatial derivatives of the drift are bounded and the noise is additive. The first variational equations and Gronwall give deterministic uniform bounds for $J_s,J_s^{-1},\mathcal D X_s$ on the unit interval, where $X_s$ is the full state. Differentiating those equations inductively gives the same for all positive-order Wiener derivatives of the flow and the Jacobians, in kernel sup norm. In particular $\mathcal D A$ is bounded in Hilbert-Schmidt norm. By (4) inverse covariances have moments of every order bounded polynomially in $R$; differentiation of the inverse gives polynomial bounds also for all their fixed-order Wiener derivatives.

Put $B=A^*(AA^*)^{-1}$. Then $\|B\|\le CK^C R^4$, and
$$
 dB=(I-BA)(dA)^*(AA^*)^{-1}-B(dA)B .
$$
Since $BA$ is an orthogonal projection, $\|\mathcal D B\|\le CK^C R^8$ in Hilbert-Schmidt norm. These differentiations can equivalently be justified by regularizing $AA^*$ by $\epsilon I$ and passing to the limit using its inverse moments. For a unit initial direction $v$, $\mathcal D X_1=J_1 A$ and $ABv=v$. Thus
$$
 \partial_v P_1 f(x)=\mathbb E[(f(X_1)-P_1 f(x))\,\delta_W(Bv)] .
$$
The divergence has mean zero and second moment at most $\mathbb E(\|Bv\|^2+\|\mathcal D(Bv)\|^2)\le CR^{16}$. Consequently
$$
 |\nabla P_1 f|^2\le CR^{16}(P_1 f^2-(P_1 f)^2). \tag{6}
$$
Smooth bounded tests suffice in the following argument, with extension by approximation.

## 4. Global relaxation in Gibbs mean

Now use equal temperatures. Invariance follows from Hamiltonian volume and energy preservation and the two Gaussian thermostat generators (equivalently integrate the generator against Gibbs; the drift is globally Lipschitz with bounded derivatives and the Gaussian tails justify cutoffs). The Gibbs law satisfies a Poincaré inequality by the product Gaussian and torus inequalities and bounded density ratio to their product.

For centered $|f|\le1$ set $v_n=\pi[(P_n f)^2]$. Apply Poincaré to $P_{n+1}f$ and integrate (6) with input $P_n f$. On $R\le L$ use invariance and nonnegativity of the variance, and on the complement use the Gaussian tail times $R^{16}$. Thus for $L\ge2$
$$
 v_{n+1}\le C L^{16}(v_n-v_{n+1})+Ce^{-cL^2}.
$$
Iterating with one fixed cutoff yields $v_n\le C(e^{-cn/L^{16}}+e^{-cL^2})$. Take $L=2+n^{1/18}$. By contraction this gives
$$
 \|P_t f-\pi f\|_{L^2(\pi)}\le C e^{-ct^{1/9}}\|f\|_\infty
$$
for real times, and bounded measurable tests by $L^2$ approximation.

## 5. Pointwise exponential weights

Write $H_0=H+4\ge0$. For $0<\alpha<\beta$ we have the one-step density estimate with respect to angle and momentum Lebesgue measure
$$
 p_1(x,y)\le C(1+|p(x)|)^C e^{\alpha H_0(x)-\alpha H_0(y)}. \tag{7}
$$
Here are details of the weight dependence. For $\alpha<\alpha'<\beta$, Itô's formula gives $P_s e^{\alpha'H_0}\le e^{Cs}e^{\alpha'H_0}$ by localization, since the coefficient of each noisy squared momentum is negative. The Wiener derivatives of $G=e^{\alpha H_0(X_1)}$ of every fixed order are bounded by this exponential with exponent $\alpha$ times a polynomial in terminal momentum. More precisely for $1<r<\beta/\alpha$, their $L^r$ norms are at most $C R^C e^{\alpha H_0(x)}$: use Hölder with $r<r'<\beta/\alpha$, the preceding estimate at $r'\alpha$, and polynomial moment bounds on terminal momentum from the flow equation.

For clarity, the weighted integration by parts can use the standard Meyer inequality $\|\delta_W u\|_{\mathbb D^{m,p}}\le C_{m,p}\|u\|_{\mathbb D^{m+1,p}}$ for $1<p<\infty$ (Nualart, *The Malliavin Calculus and Related Topics*, second edition, §1.5). For terminal coordinate $j$ take $u_j=B J_1^{-1}e_j$, so $\mathcal D X_1\,u_j=e_j$. All its fixed Sobolev norms at finite exponents are polynomial in $R$ by (4). Each integration by parts replaces a weight $G_0$ by $\delta_W(G_0u_j)$. By the product rule, Hölder and the inequality just stated, any fixed finite number of replacements retains an $L^1$ bound $CR^C e^{\alpha H_0(x)}$: start with arbitrarily many derivatives at some $r>1$ as above and decrease the exponent by small increments staying above one. This uses no $L^2$ restriction on $G$. Testing on Fourier characters of $\mathbb T^5\times\mathbb R^5$ and integrating by parts twelve times in a largest frequency coordinate bounds the weighted characteristic function by that same bound times $(1+|\xi|)^{-12}$. Fourier inversion gives (7).

Choose $\theta_1<\alpha<\min(\beta,\theta_2)$. For $|f|\le e^{\theta_1H_0}$ set $g=P_t f-\pi f$. We claim
$$
 \int |g(y)|e^{-\alpha H_0(y)}\,dy\le C e^{-ct^{1/9}}.
$$
Indeed truncate $f$ to $H_0\le \epsilon t^{1/9}$. For that part the Gibbs $L^2$ estimate costs an extra factor $e^{\theta_1\epsilon t^{1/9}}$. For the discarded part the Gibbs $L^1$ norm after centering and evolving is at most $Ce^{-c\epsilon t^{1/9}}$ by invariance. Thus $\|g\|_{L^1(\pi)}$ decays at the stated rate for small fixed $\epsilon$. Also $\|g\|_{L^s(\pi)}$ is uniformly bounded for every finite $s>1$ with $s\theta_1<\beta$. Choose $\beta/\alpha<p<s$ and interpolate to get the same type of decay in $L^p(\pi)$. Hölder against $e^{(\beta-\alpha)H_0}$ proves the claim.

Applying (7) to $P_1g$ and absorbing the polynomial into $e^{(\theta_2-\alpha)H_0(x)}$ proves (1) for times at least one. Shorter times follow directly from the exponential moment bound, and the constant energy shift changes only the prefactor. Total variation convergence at every point implies uniqueness by bounded convergence against any invariant law.

The covariance estimate is insensitive to different positive bath temperatures, but the Gibbs Poincaré and tail step is not. It cannot be used to assume a nonequilibrium stationary probability into existence.
