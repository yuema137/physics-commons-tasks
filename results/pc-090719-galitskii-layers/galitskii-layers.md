# Two endpoint logarithms in the canonical Galitskii integral

Partial result for [PC-90719, Beyond (a)](https://github.com/OpenRSI-Foundation/physics-commons/issues/5704). We prove the singular-integral limit required there, including a remainder and the next nonanalytic term. Put $W(\tau)=\Phi_2(\tau)/(3\pi^2)^{4/3}$ in the notation of the question. Then
\[
 W(\tau)=\frac{4(11-2\log2)}{35\pi^2}
 -\frac{2}{15}(7\log2-1)\tau^2
 -\frac{\pi^2}{10}\tau^4\log\tau+C_{\rm can}\tau^4
 +O(\tau^6(1+|\log\tau|)).                                      \tag{1}
\]
In fact there is an asymptotic expansion to every even order, with at most single logarithms. We give a finite-part formula below, not a fit. The coefficients through the logarithm are not new physical predictions: compare [How and Yip, (13)–(14), Table I](https://arxiv.org/abs/1804.06251) for the fixed-chemical-potential perturbative calculation, including the same logarithmic coefficient and a numerical fit for the regular fourth-order term. The point is to control the full principal value in the question without termwise Sommerfeld expansion at a singular surface, and to justify the remainder at fixed density.

If the microscopic expansion in Beyond (a) holds, the [ground-state theorem](https://arxiv.org/abs/2505.22340) makes the inner limit for either sign exactly $(W(\tau)-W(0))/\phi_0(\tau)$. Thus (1) proves the requested outer limit under precisely that expansion, with no uniformity in $\tau$ needed for its density remainder. We do **not** prove the microscopic expansion. [Chen, Wu and Zhang, Theorem 1.1](https://arxiv.org/abs/2505.23136v2) requires a shrinking reduced temperature, not the fixed positive one used here.

## Exact reduction

Let $X,Y,Z$ be independent copies of $\eta+\tau S$, where $S$ has logistic density $e^s/(1+e^s)^2$. Thus $n_\tau(k)=\Pr(X>|k|^2)$. At zero take all radii squared equal to one. The density equation is $\mathbb E X_+^{3/2}=1$. Define
\[
 H_Y(z)=\mathrm{PV}\int_{\mathbb R}\frac{(Y-y^2)_+}{z-y}\,dy
 =2z\sqrt Y+(Y-z^2)\log\left|\frac{z+\sqrt Y}{z-\sqrt Y}\right|
\]
for $Y>0$, with continuous endpoint values, and zero for $Y\le0$. The equality follows by polynomial division. Write $A_Y(t)=\int_0^t H_Y(\sqrt e)\,de$ for $t\ge0$. Then
\[
 W=\frac{3}{4\pi^2}\mathbb E K(X,Y,Z),\qquad
 K=2\int_0^{\min(X,Z)}\sqrt{Z-r}\,A_Y(X-r)\,dr,                 \tag{2}
\]
with zero if any threshold is nonpositive.

Indeed use $k_3-k_1=q\omega$, $q>0$, and write $z,u=z-q,y$ for the longitudinal components of $k_3,k_1,k_2$. Their ball thresholds are respectively $X,Z,Y$. The first two share a transverse vector of squared length $r$. Integrating the angles and transverse disks, the bare nine-dimensional integral becomes
\[
 4\pi^3\int_{u<z}(z-u)H_Y(z)
 \int_0^\infty 1_{\{z^2+r<X,\ u^2+r<Z\}}\,dr\,du\,dz
\]
averaged over the thresholds. For rigor first delete $|q(z-y)|\le b$; the Hilbert integral then has symmetric cutoff $b/q$. All such truncations are bounded by $CY_+$ uniformly in $z$: scale to $Y=1$, subtract the central value on distances below one using Lipschitz continuity, and use the $L^1$ bound outside. Hence the remaining integrals are dominated by polynomial moments, justifying passage to the limit. Reflection $(z,u)\mapsto(-z,-u)$ doubles this half-plane integral on extending to the full plane. The $u$ term then vanishes by parity, and integrating $u$ and setting $e=z^2$ gives $2\pi^3 K$. This proves (2) with the problem's prefactor.

## Local structure at three coincident thresholds

Put $B=Z-X$, $D=X-Y$. Near $(1,1,1)$ there are real analytic functions $R,U,V$ such that
\[
 K=R+U\log|D|+V\log|B|,
\quad
 U=\frac{\sqrt{Y+B}}3D^3+\frac{D^4}{8\sqrt{Y+B}}+O(D^5),
\quad
 V=-\frac{\sqrt Y}3 B^3-\frac{B^4}{24\sqrt Y}+O(B^5).          \tag{3}
\]
Products at zero are interpreted by continuity. In particular there is no singularity requiring a choice of order between the two differences.

To see this write the integral as $2\int_{\max(0,-B)}^X\sqrt{t+B}\,A_Y(t)\,dt$. Split at fixed small $c>0$ and at $1-c$. The middle part is analytic. At the upper end
\[
 H_Y(\sqrt t)=2\sqrt{tY}+(Y-t)\big(2\log(\sqrt t+\sqrt Y)-\log|t-Y|\big).
\]
Thus $A_Y(t)$ is analytic plus $\tfrac12(t-Y)^2\log|t-Y|$ there (the integration constant may be fixed at $1-c$). Expanding $\sqrt{t+B}$ about $Y$ and integrating yields $U$ above. Explicitly its series is
$\sum_{j\ge0}{1/2\choose j}(Y+B)^{1/2-j}D^{j+3}/(j+3)$.

At the lower end expand
\[
 A_Y(t)=\sum_{j\ge0} a_j(Y)t^{j+3/2}
 =\frac83\sqrt Y\,t^{3/2}-\frac8{15\sqrt Y}t^{5/2}+O(t^{7/2}),
\]
by the logarithm series. A monomial contributes to $V$ exactly
$-2a_j(Y){1/2\choose j+3}B^{j+3}$. Here it matters that there is no additional one-sided power. Indeed set $v=t+B/2$, $b=B/2$. The integrand before the factor $2a_j$ becomes $(v-b)^{j+1}\sqrt{v^2-b^2}$, starting at $|b|$. For the moments $I_l=\int_{|b|}^{c+b} v^l\sqrt{v^2-b^2}\,dv$ the base primitive is
$\tfrac12(v\sqrt{v^2-b^2}-b^2\log(v+\sqrt{v^2-b^2}))$.
For $l\ge1$ integration by parts gives
\[
 (l+2)I_l=(c+b)^{l-1}((c+b)^2-b^2)^{3/2}+(l-1)b^2 I_{l-2},
\]
omitting the last term at $l=1$. This gives analytic terms and a single log of $|b|$. Its coefficient is minus the $t^{-1}$ coefficient in the large-$t$ expansion of $t^{j+3/2}\sqrt{t+B}$: the primitive's log at the upper endpoint has that coefficient by differentiation at infinity, and the lower endpoint subtracts it times $\log|b|$. Equivalently the base log has the same coefficient at both endpoints in the recurrence. These expansions converge analytically after separating the log: on $|b|<c/8$ the recurrence bounds the analytic and log coefficients by $C_c(2c)^l$ separately, and binomial expansion of $(v-b)^{j+1}$ costs at most $C_c(3c)^{j+1}$ after summation. Choose $3c$ below the uniform radius of the series for $A_Y(t)/t^{3/2}$. This proves (3).

## Averaging and constants

First take $\eta=1$. Write $\mathbf 1=(1,1,1)$ and $\xi=(S_1,S_2,S_3)$ for independent standard logistics. For an analytic function $F$ denote its degree-$j$ Taylor term at $\mathbf1$ evaluated on $\xi$ by $F_j(\xi)$. In averaging (3) at $\mathbf1+\tau\xi$, replace the two logs by $\log\tau+\log|S_1-S_2|$ and $\log\tau+\log|S_3-S_1|$. Taylor expansion of the three analytic functions now works to arbitrary order: outside a fixed small neighborhood the error from (2) is exponentially small by polynomial growth, and the Taylor terms there also have exponentially small integrals by Cauchy-Schwarz, since differences have bounded densities and exponential tails. Inside, an order-$j$ remainder after degree $j-1$ is bounded in mean by $C_j\tau^j(1+|\log\tau|)$ by the same moments. Odd terms integrate to zero by simultaneous negation. For instance the regular fourth coefficient at $\eta=1$ is exactly
\[
 c_4=\frac3{4\pi^2}\mathbb E\left[R_4+U_4\log|S_1-S_2|+V_4\log|S_3-S_1|\right].    \tag{4}
\]
All inputs here are given by (2)–(3) and the convergent primitives above.

The logistic moment generating function $\pi s/\sin(\pi s)$ follows by the beta integral, giving variance $\pi^2/3$ and fourth moment $7\pi^4/15$. Each difference has fourth moment $8\pi^4/5$. Since $Y+B=Z-D$, the degree-four part of $U$ is $S_3(S_1-S_2)^3/6-(S_1-S_2)^4/24$, and that of $V$ is $-S_2(S_3-S_1)^3/6-(S_3-S_1)^4/24$. Thus each endpoint contributes $-\pi^2/20$ to the logarithmic coefficient of $W$.

For the quadratic term, $K$ is $C^2$ by (3) and homogeneous of degree $7/2$. At $\mathbf1$ its value $K_0$ and mixed derivatives are
\[
 K_0=\frac83\int_0^1 z(1-z^3)H_1(z)\,dz=\frac{16}{105}(11-2\log2),
\quad K_{XZ}=2\int_0^1 H_1(z)\,dz=\frac43(1+2\log2),
\quad K_{XY}+K_{ZY}=4 .
\]
For the mixed $XZ$ derivative differentiate the square root and the primitive in (2) once each, taking first $X<Z$ and then the diagonal by dominated convergence. For the last sum put $X=Z=p$; integration by parts gives $K(p,Y,p)=\tfrac43\int_0^p(p^{3/2}-e^{3/2})H_Y(\sqrt e)\,de$. Differentiate in $p$ then $Y$, using $\partial_Y H_Y(z)=\log|(z+\sqrt Y)/(z-\sqrt Y)|$ with locally integrable translated log, to get $4\int_0^1 z\log((1+z)/(1-z))\,dz=4$. All displayed integrals follow from the moments $L_j=\int_0^1 z^j\log((1+z)/(1-z))\,dz$, $L_0=2\log2,L_1=1,(j+1)L_j=(j-1)L_{j-2}+2/j$ for $j\ge2$ by parts.

Thus the constant and quadratic coefficients at $\eta=1$ are $c_0=3K_0/(4\pi^2)$ and $c_2=\tfrac18[(35/4)K_0-2(K_{XZ}+K_{XY}+K_{ZY})]$ by Euler homogeneity. Finally the density constraint gives
$\eta=1+a\tau^2+b\tau^4+O(\tau^6)$ with $a=-\pi^2/12,\ b=-\pi^4/80$, by expanding $\mathbb E(\eta+\tau S)_+^{3/2}$ using the same exponential localization (the derivative in $\eta$ tends to $3/2$; the expansion continues to all even orders). Homogeneity multiplies the fixed-$\eta=1$ formula at $\tau/\eta$ by $\eta^{7/2}$. The quadratic coefficient becomes $c_2+7ac_0/2=-2(7\log2-1)/15$ and
\[
 C_{\rm can}=c_4+\tfrac32 a c_2+(\tfrac72 b+\tfrac{35}8 a^2)c_0 .
\]
This proves (1) and the stated all-orders structure without differentiating a microscopic free-energy remainder.
