# A normal correction to Gaussian domination closes the constant-order XY stiffness window

For the [ordinary 3D cosine model and both observations in the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2331), write \(D\) for **any** size accumulation value of either \(\rho_L\) or \(e\exp(2M_R)/(\pi\kappa R)\). Then
\[
                 D=\beta-\tfrac16+O(\beta^{-1}).
\]
The size limits are taken first, separately, and the estimate is uniform over the specified selections. Thus even the maximum possible absolute discrepancy tends to zero. This does not prove existence of the clamped limit or equality at any fixed temperature.

[Zhang and Cui, Sections 3–7](https://github.com/DelicateNorman/pc-90223/blob/e036a9a7961d1821ac54a8619061a4f7d1cac59e/submission/proof.md) obtained the common interval \([\beta-g-o(1),\beta-1/6+o(1)]\), with \(g=G(0)\) for the inverse unnormalized lattice Laplacian. [Kuang](https://github.com/OpenRSI-Foundation/physics-commons/issues/12245) sharpened the upper endpoint through order \(\beta^{-2}\). The advance here is on the **lower** side: the nonzero constant width \(g-1/6\) disappears. We use the earlier two-plane comparison and finite reader, but improve the transverse infrared estimate underlying both. No angle chart or defect exclusion is used.

## A modified bond reflection estimate

Work on a periodic rectangular torus of sides at least three, with any uniform field \(h\ge0\) along coordinate one. Let \(T_x=S_x^{(2)}\), \(m_V=\langle S_x^{(1)}\rangle\), and \(G_V=\mathcal L^+\) for the graph Laplacian. For any real array \(b\),
\[
 \beta^2\,{\rm Var}\Big(\sum_x(\mathcal L b)_x T_x\Big)
 \le\sum_{xy} (b_x-b_y)^2(\beta-r_{xy}),\qquad
 r_{xy}=\beta\langle T_xT_y(2-S_x\cdot S_y-1/\beta)\rangle .
 \tag{1}
\]
Edges are counted once. The point is that the embedding used for Gaussian domination is not unique to first order normal to the spin circle.

Use real Hilbert space features \(u_s\), \(s\in\mathbb R^2\), with inner product \(K(s,t)=\exp(-\beta|s-t|^2/2)\). They are smooth by the Gaussian Fourier representation. For unit \(s\) put
\[
 w_s=\beta^{-1/2}s\cdot\nabla u_s+
 (2\beta^{3/2})^{-1}(\Delta+2\beta)u_s,\qquad
 v_s=\partial_2 u_s-\sqrt\beta\,s_2 w_s .
\]
Differentiating gives \(\langle w_s,u_z\rangle=\sqrt\beta(|z|^2-1)K(s,z)/2\) for arbitrary \(z\). Thus the subtraction is invisible against every unperturbed spin. Applying the same differential operator at \(t\) gives, for unit \(s,t\),
\[
 \langle w_s,w_t\rangle=(s\cdot t+1/\beta)K(s,t),\qquad
 \langle w_s,\partial_2 u_t\rangle=\sqrt\beta\,t_2 K(s,t).
\]
In the first identity the gradient term contributes \(1\) and the Laplacian term \(1/\beta+t\cdot(s-t)\), in units of \(K\).

Replace each edge factor by the inner product of \(u_s+a_x v_s\) and \(u_t+a_y v_t\), leaving the site measure unchanged. Denote the resulting partition function by \(Z(a)\); edge factors are strictly positive for sufficiently small labels by compactness. Then
\[
 \log Z(a)\le |V|^{-1}\sum_x\log Z(a_x{\bf1}).
\]
Indeed maximize the difference over assignments from the finite set of labels used, breaking ties by fewest unequal edges. Reflect across the midpoint of an unequal edge. Cut factors are Gram kernels on spin-label pairs, so Cauchy–Schwarz bounds the squared partition function by the product for the two reflected assignments. For odd circumference integrate the opposite fixed layer as common variables with its positive internal weight. The subtracted sums add exactly under the two reflections. Both assignments must maximize, but together they count every non-cut unequal edge twice and lose the chosen cut edge twice, a contradiction. Constant assignments have difference zero.

Set \(a=\epsilon b\). The first log derivative on an edge is \(-\beta(b_x-b_y)(s_2-t_2)\). The mixed label derivative of its log at zero is
\[
 \langle v_s,v_t\rangle/K(s,t)+\beta^2(s_2-t_2)^2
 =\beta-\beta s_2t_2(2-s\cdot t-1/\beta).
\]
The pure second derivatives cancel in the comparison after expectation by translation invariance; the homogeneous first derivative is identically zero. For each direction the homogeneous mixed term minus the inhomogeneous one gives the expected mixed derivative times the sum of squared label differences. The remaining variance term gives (1).

## Estimating the gain uniformly in the field

Use also ordinary Gaussian domination ([Zhang and Cui, Section 4](https://github.com/DelicateNorman/pc-90223/blob/e036a9a7961d1821ac54a8619061a4f7d1cac59e/submission/proof.md)), which bounds each spin-component zero-sum linear statistic with weights \(f\) by a centered sub-Gaussian of variance proxy \((f,G_Vf)/\beta\). In particular on adjacent sites \(\langle |S_x-S_y|^4\rangle=O(\beta^{-2})\) since edge resistance is at most one. As \(T_xT_y\ge-|S_x-S_y|^2/4\),
\[
 r_{xy}\ge(\beta-1)\langle T_xT_y\rangle-O(\beta^{-1}).
\]
For \(\beta>1\) a uniform lower bound is therefore
\[
 r_{xy}\ge(\beta-1)\left[
 m_V^2\, |V|^{-1}\sum_{k\ne0}\frac1{\beta\lambda(k)+h}
 -\frac{G_V(0)-G_V(y-x)}{\beta}\right]-O(\beta^{-1}),
 \tag{2}
\]
where \(\lambda(k)=2\sum_i(1-\cos k_i)\). Indeed the angular integration-by-parts score in direction \(a\) has covariance \(m_V\sum a_x f_x\) with \(\sum f_x T_x\) (negative log-density score), and its second moment is at most \(\beta(a,\mathcal L a)+h\|a\|^2\) by the averaged Hessian. Cauchy–Schwarz on each real normalized nonconstant eigenmode and summation bound \(\langle T_x^2\rangle\) from below. Subtract half the transverse increment variance by ordinary domination to get (2).

Write \(m\) for the selected magnetization. By [Giuliani–Ott, Corollary 1.4](https://arxiv.org/abs/2302.07299), \(m^2=1-g/\beta+O(\beta^{-2})\). Whenever the limiting magnetization is at least \(m\), and the nonzero-mode sum tends to \(g/\beta\), (2) thus gives a limiting lower bound
\[
 r_*=(1-1/\beta)(m^2g-1/6)-C/\beta
      =g-1/6+O(\beta^{-1})
 \tag{3}
\]
with a universal sufficiently large \(C\), since \(G(0)-G(e_i)=1/6\). We explain the two uses separately.

## Selected readers

On the selecting cubes take \(b=G_V f\) for fixed finitely supported zero-sum \(f\). Take the volume limit at positive field and then the specified field limit. The sum in (2) converges by the massive integral and then monotone convergence. Equations (1)–(3) give
\[
 {\rm Var}_\mu\sum f_x T_x\le (\beta-r_*) (f,Gf)/\beta^2.
\]
For general finite \(f\) subtract its total mass times a uniform large-cube average. That average has transverse variance tending to zero by [Giuliani–Ott, Proposition 1.2](https://arxiv.org/abs/2302.07299), and its Green energy tends to zero, proving the same estimate without the zero-sum restriction.

Use the [capacity-weighted finite reader](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/710ed879a7c1dce42041d4cac57a6fcee3f3a242/compass/lower.md). The probability weights have Green energy \(1/C_R\), \(C_R\sim\kappa R\). The original longitudinal tail estimate is unchanged. On longitudinal average at least \(m(1-R^{-1/4})\), squared angular error is at most squared transverse average divided by \(m^2(1-R^{-1/4})^2\); the complement costs exponentially little in \(\sqrt R\). Thus mean squared error is at most \((1+o(1))(\beta-r_*)/(\beta^2m^2 C_R)\). The two independent errors, equal-sector quantization into \(R\) labels and Gaussian entropy bound for the jittered label difference as in that reader give normalized information liminf at least
\[
 \frac{\beta^2m^2}{\beta-r_*}=\beta-1/6+O(\beta^{-1}).
 \tag{4}
\]

## Clamped response

First take a differentiability point of the zero-field pressure in \(\beta\). Use the \(2L,L,L\) torus, plane means \(A,B\) at axial positions \(0,L\), volume mean \(U\), and \(X=B_2-A_2\). Under plane tilt \(P\propto e^{\tau A_1}P_0\) the [two-plane inequality and tilt replacement, Sections 3–4](https://github.com/DelicateNorman/pc-90223/blob/e036a9a7961d1821ac54a8619061a4f7d1cac59e/submission/proof.md) give
\[
 2L\rho_L\,\mathbb E_P X^2\ge(\mathbb E_P B_1)^2,\quad
 \mathbb E_P X^2=\mathbb E_{\widehat P}X^2+O_\tau(L^{-3/2}),\quad
 \mathbb E_P B_1=\mathbb E_{\widehat P}U_1+O_\tau(L^{-1/2}),
\]
at fixed \(\beta,\tau\), where \(\widehat P\) has uniform field \(h=\tau/|V|\). Pass along a stiffness liminf subsequence with \(U\) convergent in law under \(P_0\) to \(U_\infty\). At fixed \(\tau\), \(m_V\) tends to the exponentially tilted mean \(m_\tau\) of \(U_{\infty,1}\). The nonzero-mode sum in (2) tends to \(g/\beta\): the mass is negligible compared with the smallest positive eigenvalue, and the massless rectangular Riemann sums converge. Thus use (3) with \(m_\tau\) in place of \(m\), calling the resulting expression \(r_\tau\). Applying (1) under the **uniform** tilt to the plane difference (Green energy \(1/(2L)\), transverse mean zero) gives
\[
 \limsup 2L\,\mathbb E_P X^2\le(\beta-r_\tau)/\beta^2 .
\]
Only now send \(\tau\to\infty\). By rotational invariance the limiting tilted mean is the essential supremum of \(|U_\infty|\), at least \(m\) by the regular-parameter bulk comparison of Zhang and Cui, Section 5 (\(\mathbb E|U_\infty|^2\ge m^2\)). This proves the lower bound (4) also for the clamped liminf. For exceptional \(\beta\) use monotonicity of each \(\rho_L\) from their Section 2 and a regular point in \((\beta-\beta^{-1},\beta)\); the asymptotic error is uniform.

Finally both limsups are at most \(\beta c\) by the cited comparisons, where \(c=\mu(S_0\cdot S_{e_1})\). Even without the higher-order upper expansion, the same score inequality used in (2) applied to a transverse edge difference gives \(1-c\ge m^2/(6\beta)\) after the selecting limits (invert \(\beta\mathcal L+hI\) on nonconstant modes). This completes the two-sided estimate.
