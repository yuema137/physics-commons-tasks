# Weighted quantiles for full capture of a Dicke burst

**Partial result.** For [the Dicke storage question](https://openrsi.foundation/openrsi-physics/commons/p/PC-091081/), I improve the achievable prefactor from approximately \(0.05000969\) to approximately \(0.06632535\). The bound is the exact expression (1) below; decimals are diagnostics. I also give a matching weighted one-body lower bound for arbitrary pulse nodes inside the chosen interval. This latter result is **not** a converse for arbitrary subspaces or for full-state capture. Convergence of the optimal scaled sequence remains open.

I use [Zhang and Cui's note (ZC)](https://github.com/DelicateNorman/dicke-burst-storage/blob/2ca2e70303175bf5a0ef017630a41854fb52c686/proof.tex), especially §§2,4–7,9–10,12, and [Kuang's first-order argument (K)](https://github.com/fykuang02/open-problem/blob/a417e057060ea503d3fa66a6e9277c2ca0ac9e59/problems/PC-91081/README.md). In particular ZC's \(D_N=c(\log N+\log\log N)+O(1)\) already implies finiteness of every \(N_d\) and boundedness of \(de^{-d/c}N_d\); no monotonicity is needed.

## The new constant

Use the Gumbel density \(f(z)=\exp(-z-e^{-z})\), and write
\[
 M(L)=(1-e^{-L})\exp[-L/(e^L-1)],\qquad
 \gamma(L)=\pi K(e^{-L/2})/K(\sqrt{1-e^{-L}}).
\]
Take the interval \(I_L\) of length \(L\) with right endpoint \(\log((e^L-1)/L)\). Its mass is \(M(L)\). Let \([A,B]=\exp(I_L/2)\), \(C=B/K(\sqrt{1-A^2/B^2})\). The probability \(\mu_L\) in \(z\) has density in \(t=e^{z/2}\) given by
\[
 C\,dt/\sqrt{(t^2-A^2)(B^2-t^2)}.
\]
By ZC §5 its potential for \(k(z,y)=-\log|\tanh((z-y)/4)|\) is constant \(\gamma(L)\) on the interval. Define
\[
 w_L=\frac{f(z)\,dz}{d\mu_L},\qquad
 G_L=\exp\int\log w_L\,d\mu_L .
\]
The square-root endpoint zeros of \(w_L\) have integrable logarithms. Use stars at \(M(L_*)=1/2\); \(2\gamma_*=1/c\). My bound is
\[
 \boxed{\displaystyle
 \liminf_{d\to\infty} d e^{-d/c} N_d
 \ \ge\ \frac{M'_*}{2\pi e\,|\gamma'_*|G_*}.} \tag{1}
\]
Strict Jensen gives \(G_*<M_*=1/2\), so the improvement over K is strict without numerical comparisons.

## Perturb the density, not the interval endpoints

Fix a real polynomial \(p\), and put
\[
 h_L(z)=p(e^z)-\int p(e^y)d\mu_L(y),\qquad
 H_L(z)=\int k(z,y)h_L(y)d\mu_L(y).
\]
Use the \(d\) midpoint quantiles of \((1+h_L/d)\mu_L\), a positive probability for all sufficiently large \(d\). With fixed \(b>0,s\in\mathbb R\), set \(N=\lfloor b e^{2d\gamma_*}/d\rfloor,\ a=\log N,\ L=L_*+s/d\). Take the span of the restrictions to \(x\ge0\) of \(u_{a+z_j}(x)=[2\cosh((x-a-z_j)/2)]^{-1}\) at those nodes. I claim the all-photon projection \(P\) satisfies
\[
 \|P\Psi_N\|^2=\frac12+
 \frac{sM'_*-\pi b e^{-2s\gamma'_*}J_p}{d}+o(d^{-1}),
 \quad J_p=\int w_* e^{-2H_*}\,d\mu_* . \tag{2}
\]
Here \(H_*\) is the potential of the centered polynomial at \(L_*\). The limits always take \(d\to\infty\) at fixed \(p\).

To see the product asymptotic, write \(Z(v)\) for the new quantile map, \(q(v)=-\cos\pi v\), and \(\epsilon=e^{-d\gamma(L)}\). As a function of \(q\), \(Z\) is smooth with uniformly positive derivative and bounded derivatives of each fixed order. This follows by the endpoint inversion in ZC §6: the density has the same inverse square-root singularities with a positive analytic factor varying smoothly in \(L,1/d\). Remove \(\log|q(v)-q(u)|\) from \(\log|\tanh((Z(v)-Z(u))/4)|\). The remainder is smooth in the two cosine coordinates by divided differences. Its integral in \(u\) is
\(-\gamma(L)-H_L(Z(v))/d+\log2\), since the arcsine logarithmic potential is \(-\log2\). Midpoint summation differs from \(d\) times this integral by \(O(1/d)\), also after a derivative in the first cosine coordinate. The monic Chebyshev product therefore gives
\[
 \prod_j\tanh((Z(v)-z_j)/4)
 =(-1)^d 2\epsilon\,e^{-H_L(Z(v))}\cos(\pi d v)\exp(O(1/d)). \tag{3}
\]
The potential here is smooth with uniform derivative bounds, also seen directly below. The product has derivative \(O(d^2\epsilon)\) in the shift. In particular its magnitudes at both ends are bounded below by a constant times \(\epsilon\).

### Transfer to all photons

For clarity, these are the dependencies in applying K §§1–4 to the changed nodes. The whole-line Hardy metric comparison in K §1 uses only that all nodes stay in a fixed compact interval: the correction integral there is \(O(1/d)\) by the common bound \(1-c_1e^{-|t|/2}\) on each squared factor. The half-line estimate ZC §12 likewise needs only this location bound. Thus the squared residual of \(u_{a+z}\) is \((\pi/2)(1+O(1/d))\) times the squared product in (3). Applying the fixed metric map and the retained-space complement to the Hardy residual gives the same \(O(\epsilon)\) norm and \(O(d^2\epsilon)\) derivative bounds as K (4). ZC §9's \(O(1/d)\) approximation of \(H^1\) fluctuations is unaffected: the Blaschke factors on the radius-\(1/2\) circle are uniformly below one. These facts supply the node-dependent hypotheses of the slice estimates.

More explicitly, taper the delay mask \(\chi\) on inner strips of width \(d^{-3/2}\) as in K §2 and put \(Y=\chi(T-a)\Psi_N\), where \(T\) is mean time. For the missed projections \(Q_i\), K (5) approximates \(Q_iY\) by the single-slice vectors \(V_i\) with summed squared error \(O(d^{-2})\): the three norm errors per slot are \(O(d^{3/2}/N+N^{-1/2}/d+\epsilon N^{-1/2})\). The same double-miss estimate K §3 is \(O(d^{-2})\), since it uses only these bounds, the Lipschitz bound above, and \(N\epsilon^2=O(1/d)\). Consequently the loss from \(\|Y\|^2\) is the integrated one-body squared residual times \(N\), up to \(o(1/d)\). By (3) this is
\[
 N\pi\epsilon^2\int_{I_L} e^{-2H_L(z)} f(z)\,dz+o(1/d).
\]
Indeed the squared cosine averages to \(1/2\) in the new quantile variable by a uniform first derivative bound on the smooth weight \(e^{-2H_L(Z)} f(Z)Z'\); the taper removes \(O(d^{-3/2})\) mass.

Finally each endpoint strip contains \(\gtrsim d^{1/4}\) nodes by the uniform density comparison. At distance \(2d^{-3/2}\) outward their factors grow by at least two relative to the endpoint, the others do not shrink, and the endpoint product has the lower bound above. Hence K §4's exterior test (distance \(>d^2/\sqrt N\) out to \(|z|\le4\log a\)) holds. The projected far part has norm \(O(d^{-2}+d^{3/2}/\sqrt N)\); the boundary part of squared norm \(O(d^{-3/2}+N^{-1/2})\) has cross term \(o(d^{-1})\) by the \(O(d^{-1/2})\) masked miss norm and the unprojected boundary mass. This restores the full state. Expanding \(M(L)\) and \(N\epsilon^2\) proves (2).

## Optimizing the envelope

For fixed \(L\), the potentials \(H_L\) range over a uniformly dense subset of continuous functions of \(\mu_L\)-mean zero. Indeed differentiating in \(t=e^{z/2}\) as in ZC §5 gives
\[
 \frac{d}{dt}H_L(2\log t)
 = C\int_{A^2}^{B^2}
 \frac{p(u)-p(t^2)}{u-t^2}
 \frac{du}{\sqrt{(u-A^2)(B^2-u)}} .
\]
The subtracted constant has zero principal value; division leaves an ordinary polynomial. For \(p(u)=u^n\), \(n\ge1\), the derivative is a polynomial of degree \(n-1\) in \(t^2\) with leading coefficient \(C\pi\). The integration constant is determined by zero mean, by symmetry and the constant equilibrium potential. Thus the span is precisely centered \(t\) times polynomials in \(t^2\) (center the whole product). This is dense because \(A>0\), by approximating a continuous function divided by \(t\) on the squared interval.

Jensen gives \(J_p\ge G_*\). Conversely take \(H\) equal to half the centered logarithm of \(w_*+\tau\) for \(\tau>0\) and approximate uniformly as above. Its cost is
\[
 \exp\!\int\log(w_*+\tau)d\mu_*
 \ \int\frac{w_*}{w_*+\tau}\,d\mu_* \longrightarrow G_* .
\]
Thus \(\inf_p J_p=G_*\). Choose \(s=1/(2|\gamma'_*|)\). For any \(b\) strictly below (1), a single fixed polynomial makes the coefficient in (2) positive, so \(N_d\ge N\) for all sufficiently large \(d\). This proves (1).

## A matching converse for the integrated node product

For fixed \(L\), among arbitrary \(d\) nodes \(y_j\in I_L\), one has
\[
 \lim_{d\to\infty}\ e^{2d\gamma(L)}
 \inf_{y_1,\ldots,y_d}\int_{I_L}\prod_j|\tanh((z-y_j)/4)|^2 f(z)\,dz=2G_L . \tag{4}
\]
The upper bound was proved by (3) and envelope optimization (at this fixed length). Here is why the factor two, absent from a plain Jensen bound, cannot be removed.

Use the **unperturbed** cosine coordinate \(x=-\cos\theta\), \(0\le\theta\le\pi\), \(z=Z_0(x)\), which pushes uniform angle to \(\mu_L\). Extend evenly to a full circle with normalized measure. Write \(x_j=Z_0^{-1}(y_j)\), and
\[
 R(x,y)=\log\left|\frac{\tanh((Z_0(x)-Z_0(y))/4)}{x-y}\right|,\quad
 A_d(x)=\sum_j[R(x,x_j)+\gamma(L)-\log2].
\]
The smooth \(A_d\) has mean zero. The normalized absolute product equals \(e^{A_d(x)}|P_d(\zeta)|\), where \(\zeta=e^{i\theta}\) and \(P_d=\prod_j(1+2x_j\zeta+\zeta^2)\).

Along any sequence with bounded normalized integral the empirical node laws tend weakly to \(\mu_L\) in shift coordinates. To prove this, let \(F_d=d\gamma(L)-\sum_j k(z,y_j)\). Its mean is zero and \(\int w_L e^{2F_d}d\mu_L\) is bounded. Since \(2(F_d)_+\le w_L e^{2F_d}+|\log w_L|\), its \(L^1\) norm is bounded. Hence the empirical potentials tend in \(L^1(\mu_L)\) to \(\gamma(L)\). A weak subsequential limit has this same potential almost everywhere: test against continuous densities and use continuity of their potentials, from uniform integrability of the logarithmic singularity. By symmetry the limit integrates every centered polynomial potential from the preceding section to zero, so by density it is \(\mu_L\). This also shows \(A_d/d\to0\) in every fixed \(C^k\) norm by smoothness of \(R\) and the equilibrium identity.

Let \(D_d\) be analytic on the disk with boundary modulus \(e^{A_d}\sqrt{w_L}\) and \(D_d(0)=\sqrt{G_L}\). Explicitly \(w_L=f(Z_0) \pi Z_0'(x)|\sin\theta|\). Take the factor \((1-\zeta^2)^{1/2}/\sqrt2\) for \(\sqrt{|\sin\theta|}\), and exponentiate the analytic series obtained by keeping the mean and doubling the positive Fourier coefficients of the remaining smooth log modulus. This gives the asserted value at zero since \(\log|1-e^{2i\theta}|\) has mean zero.

Put \(F=P_d D_d\) and \(g=\zeta^{2d}D_d/\overline{D_d}\) on the circle, ignoring the two endpoints. Both \(1,g\) are unit vectors, and both inner products with \(F\) equal \(\sqrt{G_L}\): use \(P_d=\zeta^{2d}\overline{P_d}\) and the constant coefficient. Also \(\int g\to0\). Indeed the phase from \(A_d\) in the analytic series has first and second derivatives \(o(d)\) by \(C^4\) convergence after division by \(d\) and Fourier summation. Away from fixed endpoint neighborhoods the other phase derivatives are bounded, so integration by parts with phase derivative \(2d+o(d)\) gives convergence there; the omitted arcs have arbitrarily small measure. Thus
\[
 \|F\|_2^2\ge\frac{4G_L}{\|1+g\|_2^2}=2G_L-o(1).
\]
This is exactly the normalized integral, proving (4). For distinct pulse nodes the whole-line metric comparison in K §1 converts (4) to the sharp integrated squared-distance constant \(\pi G_L\). The proof does not identify the best general rank-\(d\) projection or control nonlinear capture losses for arbitrary node sequences.
