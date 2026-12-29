# Nonhomogeneous Dirichlet stress: independent cancellation

This replaces the appeal to (4.13) in §5 of v1. The qualification after (4.17) in [1809.02149](https://arxiv.org/abs/1809.02149) matters: the scalar response varies along the boundary. Only the **choice of local counterterms** is taken from (4.8); the following calculation uses the Einstein equation and varies the local action, not the spatially constant scalar formula. Set the AdS radius to one.

Use outward Gaussian coordinate \(\rho=-\log z_{\rm FG}\), \(e=\exp(-2\rho)\), \(g=d\rho^2+\gamma\), \(K=\gamma^{-1}\partial_\rho\gamma/2\) in mixed indices. Below a dot is \(\partial_\rho\). Write
\[
 e\gamma=g_0+e g_2+O(e^2\,{\rm poly}(\rho)),\quad
 K=I+e k+e^2 l(\rho)+O(e^3\,{\rm poly}(\rho)),\quad
 \log X^I=e s_I+O(e^2\,{\rm poly}(\rho)),\qquad s_I=\alpha_I\rho+\beta_I .
\]
Here \(k=-g_0^{-1}g_2\); the coefficients can depend smoothly on all tangential coordinates. In the example \(\alpha=(-2,1,1)2c/3\), \(\beta=(-2,1,1)(E+N)/3\). The expansion follows by the defining-function change in §5: at each positive order the radial integration of a decaying exponential times a polynomial gives another such term; tangential coordinates are transported on the normals. Only the displayed orders are needed. The explicit functions have differentiable expansions to arbitrary finite order, uniformly in smooth polar patches. In particular \(F^I_{\rho i}=O(e\,{\rm poly}(\rho))\), \(F^I_{ij}=F^I_{0ij}+O(e\,{\rm poly}(\rho))\).

Let \(P=\frac12({\rm Ric}_0-R_0 I/6)\), \(\tau={\rm tr}P\), and \(M^i{}_j=\bar Q_{IJ}F_0^{I\,ik}F^J_{0jk}\), \(\bar Q_{IJ}=\delta_{IJ}/2\). In the STU conventions of LNO (5)–(9), the tangential Einstein equation is
\[
 {\rm Ric}[\gamma]^i{}_j-\dot K^i{}_j-({\rm tr}K)K^i{}_j
 =-4I+e^2[-\tfrac23\sum_I s_I^2 I+M-\tfrac16{\rm tr}(M)I]+O(e^3{\rm poly}(\rho)).
\]
Indeed the potential contributes \(-\frac43\sum_I1/X^I\), with \(\sum\log X^I=0\). A raised tangential derivative of a scalar is \(O(e^2{\rm poly}(\rho))\), a lower one \(O(e{\rm poly}(\rho))\); radial Maxwell legs in this mixed equation likewise start at order \(e^3\). These estimates include derivatives of \(\beta(y)\).

At order \(e\), \(k=P\). Write \({\rm Ric}[\gamma]^i{}_j=e{\rm Ric}_0^i{}_j+e^2 R_1^i{}_j+\cdots\); \(R_1\) is the mixed Ricci variation at metric perturbation \(-P_{ij}\). At order \(e^2\)
\[
 \dot l+{\rm tr}(l)I=R_1-\tau P+\tfrac23\sum s_I^2 I-M+\tfrac16{\rm tr}(M)I .
\]
Thus, with TF denoting trace-free part, the divergent polynomials in \(l\) are
\[
 l_{\rm TF}=\rho(R_1-\tau P-M)_{\rm TF}+O(1),\qquad
 {\rm tr}l=\tfrac23\sum s_I^2-\tfrac13\sum s_I\dot s_I+O(1).
\]
The bounded pieces have limits: the trace solves a constant-coefficient first-order equation with polynomial forcing and exponentially decaying remainder, and the trace-free derivative after subtraction is integrable.

For the mixed stress use the Brown–York bracket \(K-{\rm tr}(K)I\), adding local action densities \(B\) by \(-2\gamma^{ik}\delta\int\sqrt{|\gamma|}B/(\sqrt{|\gamma|}\delta\gamma^{kj})\). Overall normalization and sign do not affect finiteness. Choose
\[
 B=W-(W-3)/(2\rho)+R[\gamma]/4+
 \rho\big({\rm Ric}^2-R^2/3-2Q_{IJ}F^I_{ij}F^{Jij}\big)/8,\qquad W=\sum X^I .
\]
Using the full \(\Xi\) of (4.11) instead of \(1/4\) makes no difference: \(\Xi-1/4=O(e^2{\rm poly}(\rho))\) by the scalar constraint, and both its mixed Hessian and its product with mixed Ricci are \(O(e^3{\rm poly}(\rho))\). Tangential kinetic counterterms quadratic in scalar derivatives are of the same suppressed order; no term linear in a scalar is required by the explicit cancellation below. The metric derivative is at fixed scalar and gauge fields. The constant and order-\(e\) coefficients cancel by \(k=P\). At order \(e^2\) the scalar part of the isotropic divergence is
\[
 -\tfrac34{\rm tr}l+\tfrac12\sum s_I^2-\tfrac1{4\rho}\sum s_I^2
 =\tfrac14\sum(s_I\dot s_I-s_I^2/\rho)+O(1),
\]
finite even when \(\beta_I\) varies. The log density has trace-free metric variation in four dimensions. Explicitly its curvature part has mixed Euler derivative \(4(R_1-\tau P)_{\rm TF}\). To check the factor and ordering, variation of mixed Ricci gives
\[
 (R_1-\tau P)_{\rm TF}=
 \left[2P^2+\tfrac12\big(\Box P_{ij}+\nabla_i\nabla_j\tau
 -2\nabla_a\nabla_{(i}P_{j)}{}^a\big)\right]_{\rm TF}
\]
with one index raised after differentiation. Integration by parts of \(2{\rm Ric}^{ij}\delta{\rm Ric}_{ij}-2R\delta R/3\), including the inverse metrics in the contractions, gives four times this expression; the trace vanishes by the contracted Bianchi identity. The gauge part contributes \(-4M_{\rm TF}\). Hence the log counterterm cancels the displayed \(\rho\) term of \(l_{\rm TF}\) exactly. The remaining bracket divided by \(e^2\) has a finite limit, the mixed boundary stress. This is a direct cancellation for this family, not an assumption that the normalizable mode is constant.

Finally the static slicing and all fields can be kept independent of static time through the normal-coordinate change. The induced metric is block-static and the first field strength purely spatial; the remaining curvatures vanish. The stress above has no mixed time-space entries (also true for the curvature variations by time reflection), and is stationary. Therefore the divergence of its contraction with the static time generator is zero directly by the density formula for divergence. Equivalently the time component of the diffeomorphism Ward identity has no scalar work term, since \(\mathcal L_K\alpha_I=0\), no electric work term since \(i_K F_0^I=0\), and no gauge anomaly since all \(C_{IJK}F_0^J\wedge F_0^K=0\). The charge on the compact, smooth lens section is finite and conserved.
