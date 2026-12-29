# The finite part of the planar plasma pressure at collapse

Partial result for [PC-90725](https://github.com/OpenRSI-Foundation/physics-commons/issues/5725). Use the neutral square ensemble of the question with length unit one, and let $\gamma$ denote Euler's constant.

**Theorem.** For each $z>0$,
$$
\lim_{\beta\uparrow2}\left[\beta p(\beta,z)-\frac{2\pi z^2}{2-\beta}\right]
=\pi z^2(1-2\gamma-2\log(\pi z)).
$$
In fact at $z=1$ the pole-subtracted log partition function per area extends **uniformly Lipschitz in $\beta\in[3/2,2]$, independently of all square sides $L\ge1$**. At the endpoint it is a finite-part integral plus a regularized Cauchy determinant, given below. Thus collapse and the thermodynamic limit commute after subtraction. In particular the error in the finite-part formula is $O(2-\beta)$, and the one-sided derivatives of $\beta p(\beta,1)$ are $2\pi/(2-\beta)^2+O(1)$. These derivatives exist by convexity of the original log partition functions in $\beta$ and passage to the limit. This last assertion is not obtained by differentiating a pressure asymptotic.

[Bai, Theorem 2](https://github.com/wwwbxy123/physics-commons-solutions/blob/6b9b651aaebbc9d65c82d594b5d2899ece6cd3e1/pc-90725/PROOF.md) bounds the remainder at unit activity between $-150$ and $2800$. That proves the independent-pair pole but does not decide whether the excess has a limit or even its sign. Here it converges to a strictly negative constant, about $-7.67771$. The proof uses Bai's short-distance split, with a uniform comparison of the remaining long field, then computes the bulk limit without a boundary condition on the fermions. This is not the exact equation of state at any interior coupling. Expanding the proposed $P$ gives the same finite part (use $\psi(1/2)=-\gamma-2\log2$, $\psi(1)=-\gamma$ and $\psi(x+1)=\psi(x)+1/x$). The general activity assertion follows from the question's exact scaling $z^{4/(4-\beta)}$.

## 1. Removing the short-distance singularity

Write $\Omega=\Lambda_L$, $V=L^2$, and take $3/2\le\beta<2$. We give details of the uniformity needed from the short-field expansion, since a bound on the remainder alone would not permit taking its limit. Fix a sufficiently large constant $M$. Let $X$ be the real Gaussian field pinned to zero at the origin with stationary increments given by spectral density
$$
d\mu(k)=2\pi\frac{M^2}{|k|^2(|k|^2+M^2)}\frac{d^2k}{(2\pi)^2}.
$$
That is, pair $e^{ikx}-1$ with $e^{iky}-1$ in $L^2(\mu)$. Its increment variance at distance $r$ is $O_M(r^2(1+|\log r|))$ for $r\le1$, by splitting at $1/r$. Use a continuous version and an independent uniform angle $\theta$. Write $F_\lambda=\theta+\sqrt\lambda X$.

Set $a_\beta=(Me^\gamma/2)^{\beta/2}$, $U_\beta(r)=a_\beta^2(e^{\beta K_0(Mr)}-1)$, where $K_0$ is the modified Bessel function. For real $z$ near $[0,1]$ the representation is
$$
\Xi_L(\beta,z)=\exp\left(z^2\iint_{\Omega^2}U_\beta(|x-y|)\,dx\,dy\right)
\,\mathbb E\exp W_{\beta,z}(F_\beta),
\qquad W_{\beta,z}(F)=B_{\beta,z}(F)-z^2 D_\beta(F),
$$
$$
D_\beta(F)=\iint_{\Omega^2} U_\beta(|x-y|)(1-\cos(F(x)-F(y)))\,dx\,dy .
$$
$B$ is the integrated connected exponential series of the short field with covariance $\beta K_0(Mr)$ and activity $za_\beta$ per sign, omitting just the opposite-sign pair. More explicitly its $n$th term is $z^n/n!$ times the integral, summed over signs $\sigma_i=\pm1$, of the connected kernel times $\exp(i\sum\sigma_i F(x_i))$. The connected kernel is the ordinary joint cumulant formed from subset moments
$$
a_\beta^{|I|}\exp\left(-\beta\sum_{i<j\in I}\sigma_i\sigma_j K_0(M|x_i-x_j|)\right).
$$
For $|z|\le 3/2$ the absolute kernel norms after division by $n!$ and inclusion of $|z|^n$ are summable even with factor $n^2$, uniformly after division by $V$. They converge in this norm as $\beta\uparrow2$, uniformly in $L$, in the sense of the sum of norms of differences. In particular $B$ is bounded by $CV$, with directional derivatives of orders one and two bounded by $CV$ for directions of sup norm at most one.

Here is a verification. Use the heat-flow recursion (14)–(16) of [Bai, §§2–3](https://github.com/wwwbxy123/physics-commons-solutions/blob/6b9b651aaebbc9d65c82d594b5d2899ece6cd3e1/pc-90725/PROOF.md), in coordinates $Mx$ and time $M^2t$, factoring out $a_\beta$ per vertex. Equivalently, at time $t$ use covariance $\beta C_t$ with
$$
C_t(x)=\int_0^t e^{-s-|x|^2/(4s)}\,\frac{ds}{2s},
\qquad z_t=\exp(\beta E_1(t)/4),\qquad E_1(t)=\int_t^\infty e^{-s}\,ds/s.
$$
Start the integral at a positive cutoff $\eta$ and keep $z_t$ as written for $t\ge\eta$. The connected kernels at $t$ use $z_t$ in place of $a_\beta$ and $C_t$ in place of $K_0$. For $n\ge2$ they start at zero. For each unordered bipartition $I,J$, the recursion integrates from $\eta$ to $t$ the product of the two smaller kernels at $s$, times
$$
-\beta\sum_{i\in I,j\in J}\sigma_i\sigma_j\dot C_s(x_i-x_j)
\ \cdot\ \exp\left(-\tfrac\beta2\sum_{i,j}\sigma_i\sigma_j(C_t-C_s)(x_i-x_j)\right).
$$
This follows also by differentiating the moment-partition identity: the within-block terms give the integrating factor, the cross terms join two blocks. The exponential is at most one, and for three vertices at most $C(v_s/v_t)^{3/8}$, $v_s=\min(s,1)$. Indeed for $f=C_t-C_s$ the signed quadratic sum is at least $f(0)-2\log2$: for mixed signs use the triangle inequality and $f(r)-f(2r)\le\log2$ by the heat integral. Also $f(0)\ge\frac12\log(v_t/v_s)-C$.

For precision, bound absolute kernels by common nonnegative envelopes, integrating all but one pinned vertex over the plane and summing all but its sign. The singleton costs $C v_s^{-1/2}$. A charged pair costs $C v_s^{-1}\min(1,2C_s(r))$, of bounded integral. A neutral pair costs $C v_s^{-1}U_s^*(r)$ where $U_s^*=\exp(2C_s(r))-1$ (uncut covariance). It must be kept together with the joining edge. For $s\le1$,
$$
\int U_s^*(r)\min(1,r/\sqrt s)\,d^2r\le Cs,
$$
by $2C_s(r)\le E_1(r^2/(4s))$ and scaling. For $s>1$ use $C_s\le K_0$ to get the bound $C$ with weight $\min(1,r)$. The joining heat kernel has $L^1$ norm $Ce^{-s}$; a neutral pair gives a translated difference, costing the extra factor $C\min(1,r/\sqrt s)$, and two neutral pairs give the product of these factors by the first and second Gaussian derivative bounds. Integrate the relative translation of the two blocks first, then their internal coordinates. Thus **each pair costs a constant** in a join, including when the pinned vertex belongs to it. These bounds use the absolute value *after* taking the neutral differences, which are independent of $\beta$ apart from a scalar.

Consequently for $n\ge3$ an envelope of pinned integral at most $n! b_n v_t^{n/2-1}$ suffices. For three vertices integrate $Ce^{-s}v_s^{-1/2}(v_s/v_t)^{3/8}$; for $n\ge4$ integrate $e^{-s}v_s^{n/2-2}$, at most $C v_t^{n/2-1}/n$. The cross sum has at most $j(n-j)$ terms for sizes $j,n-j$, with bounded extra sign factors. Hence one can take $b_1,b_2,b_3$ large fixed constants (the second for joins only) and
$$
n b_n=C\sum_{j=1}^{n-1}j b_j(n-j)b_{n-j}\quad(n\ge4).
$$
This grows at most exponentially by the Catalan recursion for $n b_n$. The envelopes are obtained recursively by integrating these absolute joins, with the displayed common damping bounds and uncut pair majorants. They dominate pointwise off diagonals for all cutoffs and couplings in the closed interval. At $t=\infty$ restore $a_\beta^n M^{-2(n-1)}$; since $a_\beta=O(M)$ choose $M$ large enough for geometric summability. Pointwise continuity off diagonals in the explicit cumulants and dominated convergence in relative coordinates give the asserted norm continuity, also when removing the cutoff.

To see the representation, exponentiate the connected series at fixed $\beta<2$ (now the neutral pair itself is integrable). At each degree this restores the subset moments. Averaging the angle enforces neutrality. The increment variance divided by two is $K_0(Mr)+\log(Me^\gamma r/2)$ by the Fourier Green function or the heat integral. Thus the Gaussian average cancels the short covariance and the activity factors, giving exactly the question's coefficients. This reasoning also applies with an added deterministic real phase $f$ and any $3/2\le\lambda\le2$ replacing the low variance parameter $\beta$: the resulting coefficients before the phase factors are nonnegative. In particular the averaged partition function is maximal at $f=0$. Absolute convergence there follows by exponentiating the integrated absolute series for fixed $\beta<2$.

The scalar
$$
V^{-1}\iint U_\beta-2\pi/(2-\beta)
$$
converges uniformly in $L\ge1$: subtract ${\bf1}_{r<1}r^{-\beta}$ from $U_\beta$ using $K_0(Mr)=-\log(Me^\gamma r/2)+O_M(r^2(1+|\log r|))$ near zero and exponential decay at infinity. The normalized overlap of two translated squares differs from one by $O(r)$ for $r<1$, uniformly.

We record the stronger, Lipschitz version of the kernel estimate. Differentiate at fixed positive cutoff before passing to the limit. A differentiated singleton costs at most $C v_s^{-1/2-\nu}$, with $\nu=1/8$, by absorbing $1+|\log v_s|$. For a differentiated pair the joined cost is at most $C v_s^{-\nu}$: the additional covariance factor on the charged side is bounded using $u e^{-u}\le C\min(1,u)$; on the neutral side replace $U_s^*$ in the weighted integral by $C_s e^{2C_s}$. This is still integrable with the same scaling, since the extra logarithm is harmless against the linear difference weight. These statements also bound the differentiated charged pair alone at final time. Differentiating the joining edge costs a bounded ratio. For the integrating factor write it as $e^{-\beta R}$, $R\ge0$; then $R e^{-\beta R}\le C e^{-R}$, retaining $(v_s/v_t)^{1/4}$ in the three-vertex case. Thus the differentiated three-vertex integral costs at most $C v_t^{1/2-\nu}$. For larger orders the time integral with one differentiated factor is bounded by $C v_t^{n/2-1-\nu}/n$ since the exponent at zero is at least $-\nu$. The same Catalan majorant, enlarging its constant for the four product-rule terms and bounding differentiated and undifferentiated kernels together, applies with the loss of $v_t^{-\nu}$ only for differentiated kernels. This loss disappears at final time. Differentiating the restored activity gives only a factor $O_M(n)$. Passing the resulting difference bounds through the cutoff limit proves the uniform Lipschitz estimate for $B/V$.

The scalar estimate above is likewise Lipschitz: differentiating the small-distance difference adds at most a logarithmic factor to its integrable bound, also for the overlap error. In particular $\partial_\beta U_\beta$ is bounded near zero by $C_M r^{-2}(1+|\log r|)$ and decays exponentially at infinity.

## 2. The long field: a volume-uniform comparison

Let $Z_{\beta,\lambda}(f)=\mathbb E e^{W_{\beta,1}(F_\lambda+f)}$, and denote expectation tilted by this weight at zero by brackets. The maximum property implies
$$
\langle (F_\lambda(x)-F_\lambda(y))^2\rangle
\le \lambda\,\mathbb E(X(x)-X(y))^2.
$$
Indeed Gaussian exponential tilting by a real linear increment produces a deterministic shift and the usual Gaussian moment generating factor, so the tilted moment generating function is at most the free one. For two short parameters at fixed $\lambda$, Jensen's inequality in either tilted measure brackets the log ratio by the two expectations of the difference of the exponents. The $B$ difference per area tends uniformly to zero by §1. The $D$ difference per area is bounded by
$$
C\int |U_\beta-U_{\beta'}|\min(1,r^2(1+|\log r|))\,d^2r=O(|\beta-\beta'|)
$$
by the derivative bound. Together with the Lipschitz estimate on $B/V$ this controls the entire short-parameter change.

For the variance change write
$$
Q(f)=-Z_{\beta,\lambda}''(0)[f,f]/Z_{\beta,\lambda}(0)\ge0 .
$$
It is unchanged by adding constants. Differentiating the Gaussian average gives
$$
-\partial_\lambda\log Z_{\beta,\lambda}(0)
=\tfrac12\int\left[Q(\cos(k\cdot x))+Q(\sin(k\cdot x))\right]\,d\mu(k).
$$
For fixed $\beta<2,L$ this formula follows by finite Gaussian sums approximating the pinned spectral integral, using directions $\cos(k\cdot x)-1,\sin(k\cdot x)$. Indeed the exponent and its first two derivatives are bounded for bounded directions, with finite integrated kernels. Truncate frequencies and approximate by simple functions in $k$ on annuli; the fields converge in mean square at each point, and the directional second derivatives under the integral are dominated by $C_{\beta,L}\min(1,|k|^2 L^2)$ using comparable radii in each cell. Dominated convergence in the integrated derivative formula suffices.

For $|k|\ge1$ discard the nonpositive squared first derivative contribution to $Q$. The $B$ bound and the second derivative of $D$ give
$$
Q(f)\le CV\left(1+\int U_\beta(r)\min(4,|k|^2r^2)\,d^2r\right)
\le CV(1+\log(1+|k|))
$$
for either trigonometric function. This is integrable against the high-frequency spectral measure.

For $|k|\le1$, a smooth compactly supported extension $g$ agreeing with $f$ modulo constants on the box gives
$$
Q(f)\le (2\pi\lambda)^{-1}\int_{\mathbb R^2}(|\nabla g|^2+M^{-2}|\Delta g|^2).
$$
Indeed shifting the underlying Gaussian by $g-g(0)$ has Cameron–Martin squared cost at most this quantity by the spectral density and Plancherel. Twice differentiating the shift density leaves this cost minus a nonnegative tilted second moment. Take $g=(f-f(0))\chi(x/L)$ for a fixed smooth cutoff equal to one on the unit square. Since $|f-f(0)|\le C|k|L$ there and on the enlarged support, the cost is at most $CV|k|^2$. This is integrable even at zero. Thus the log expectation per area is uniformly Lipschitz in $\lambda$. Combining the two comparisons proves the claimed uniform Cauchy property.

## 3. Identifying the finite-box endpoint

Let $T$ on complex $L^2(\Omega)$ have kernel $1/(x-y)$, identifying the plane with $\mathbb C$. Define
$$
J_L=\lim_{\beta\uparrow2}\left[\iint_{\Omega^2}|x-y|^{-\beta}-2\pi V/(2-\beta)\right].
$$
We claim
$$
\lim_{\beta\uparrow2}e^{-2\pi Vz^2/(2-\beta)}\Xi_L(\beta,z)
=e^{z^2 J_L}\det{}_2(1+z^2TT^*) .
$$
Here $\det_2(1+A)=\prod(1+\lambda_i)e^{-\lambda_i}$ for the positive operator at real $z$, extended analytically. The Schatten bound needed below is proved in §4.

For fixed $L$ the left side converges analytically on $|z|<3/2$. In fact use §1 with the same pinned field for all parameters. Almost surely the field is Hölder of any exponent below one by Gaussian increment bounds. The dipole functional converges and is dominated by a random variable with all exponential moments: for sufficiently small $r_0$, its part at $r<r_0$ is at most $C_M V r_0^{2\alpha}\|X\|_{C^\alpha}^2$ for fixed $0<\alpha<1$, and the rest is bounded deterministically. Use Fernique's theorem (or a slightly larger Hölder exponent for separability), choosing $r_0$ for each desired moment. Thus one can take limits in the Taylor coefficients of the logarithm at zero.

We detail why no diagonal terms survive in degrees $n\ge3$. The log coefficients of the averaged exponential are finite sums over partitions into short-field blocks, taking the joint cumulant over the long field of the block variables (the ordinary log moment generating identity). Scalar subtractions affect only degree two. A neutral two-point block in a cumulant of at least two blocks can be replaced by its phase minus one, since constants drop out. Its absolute integrand is then bounded by $C_L r^{-2+\alpha}\|X\|_{C^\alpha}$ for $r<1$, plus an integrable bounded-distance remainder. The other blocks have the absolute envelopes of §1. Products use disjoint variables, and the Hölder norm has all moments. This proves dominated convergence for the integrated log coefficients after summing signs, not just pointwise convergence away from collisions.

Off diagonals the log coefficients are the connected parts of the original neutral moments. At $\beta=2$ the moment with $j$ charges of each sign is $|\det(1/(x_i-y_k))|^2$ by the Cauchy identity. Expanding both determinants, disjoint alternating cycles factor, so the logarithm retains one cycle: fixing one matching gives $j!$ choices and the relative permutation has $(j-1)!$ choices and sign $(-1)^{j-1}$. Thus for $j\ge2$ the coefficient of $z^{2j}$ is $(-1)^{j-1}{\rm Tr}((TT^*)^j)/j$, with odd coefficients zero. The cycle integrals are absolutely convergent: convolution of two truncated absolute Cauchy kernels is bounded on the box by $C_L(1+|\log |x-y||)$ by splitting at twice the separation, hence is Hilbert–Schmidt. Truncation and dominated convergence justify the trace formula. Degree two is exactly $J_L$ after subtraction. This proves the claim near zero and then throughout the disk by analytic continuation.

## 4. Computing the bulk constant

Smooth the Cauchy kernel by the heat multiplier $e^{-\eta |k|^2}$ before compression to the square. The resulting $T_\eta$ has kernel $(1-e^{-|x-y|^2/(4\eta)})/(x-y)$, by radial integration of $\bar\partial(1/x)=\pi\delta_0$. Its multiplier has modulus $2\pi e^{-\eta|k|^2}/|k|$. Schur's test gives $\|T-T_\eta\|\le C\sqrt\eta$. Both operators have singular values bounded by $CL/\sqrt j$: the first by Schur's test, and the rest by the uniform gradient bound $2\pi$ from Plancherel and projection onto low Neumann modes of the square (the $j$th positive eigenvalue is at least $cj/L^2$). In particular $TT^*$ is Hilbert–Schmidt. For $G(x)=\log(1+x^2)-x^2$ we have $|G'(x)|\le2\min(x,x^3)$ on $x\ge0$. Summing the singular-value perturbation bound, splitting at $j\sim L^2$, gives
$$
V^{-1}|\log\det{}_2(1+TT^*)-\log\det{}_2(1+T_\eta T_\eta^*)|\le C\sqrt\eta.
$$
In the finite-part radial integral replace the overlap fraction by one on the difference kernel $[2e^{-r^2/(4\eta)}-e^{-r^2/(2\eta)}]/r^2$, costing $O(\sqrt\eta/L)$. The constant term of $\int_\delta^\infty e^{-ar^2}dr/r$ after adding $\log\delta$ is $-(\gamma+\log a)/2$; hence
$$
\frac{J_L-\|T_\eta\|_{\rm HS}^2}{V}
=\pi[\log(4\eta)-\gamma+\log2]+O(\sqrt\eta/L).
$$

For fixed $\eta>0$,
$$
\lim_{L\to\infty}V^{-1}\log\det(1+T_\eta T_\eta^*)
=\frac1{4\pi}\int_0^\infty\log(1+4\pi^2 e^{-2\eta t}/t)\,dt .
$$
To verify this, first cut the multiplier smoothly away from zero and infinity. Its inverse transform is Schwartz, so normalized traces of powers converge to their symbol integrals by translating one vertex of each cycle and using dominated convergence on relative coordinates. Approximate $\log(1+x)/x$ uniformly on the bounded spectral interval by polynomials. Removing the frequency cutoffs costs at most the $L^1(d^2k/(2\pi)^2)$ norm of the discarded multiplier: the compressed difference is an integral of rank-one plane-wave operators of trace norm $V$, and $x\mapsto\log(1+x^2)$ is one-Lipschitz on singular values (use the trace norm singular-value inequality). This also controls the limiting symbol integrals.

With $a=4\pi^2$, the last integral including its prefactor is
$$
\frac a{4\pi}(1-\gamma-\log(2\eta a))+o(1).
$$
Indeed on $[0,R]$ let $\eta\downarrow0$ first, obtaining $(R+a)\log(R+a)-R\log R-a\log a$ before the prefactor. On the tail linearization gives $a E_1(2\eta R)+O(a^2/R)$; then send $R$ to infinity. Adding the finite-part difference cancels $\log\eta$ and gives $\pi(1-2\gamma-2\log\pi)$. Section 2 permits passing this finite-box endpoint through the thermodynamic limit, proving the theorem.
