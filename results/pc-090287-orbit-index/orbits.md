# Counting photon-shell instabilities with the orbit constraints retained

For [Liang Yan's one-mode question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2742), I obtain an exact compact **radial** index test, including when orbital lengths are not uniformly bounded. Its difference from the Dirichlet radial comparison is a positive trace-class correction of **infinite rank**. I give two-sided norm error bounds and a sufficient trace inequality for uniqueness. This is partial: I do not prove the inequality for every thick shell or exhibit a second growing mode.

I use [Gundlach's stellar sector](https://arxiv.org/abs/1708.07191), the realization, reconstruction and instability theorem of [Xinglang Zhang and Zhiqing Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/2853) ([ZC, Sections 2–4](https://github.com/DelicateNorman/pc-90287/blob/df911cbbd30cc9e6c90c49b06f245a9bf148317e/submission/proof.md)), and compare with the radial Sturm bound in ZC (6) and [Qingyun Qian, Theorem 3](https://github.com/OpenRSI-Foundation/physics-commons/issues/2876). The distinction here is between imposing one integrated endpoint constraint and imposing the endpoint constraint on almost every orbit.

The index formula adapts the Einstein–Vlasov Birman–Schwinger principle
of [S. Günther, G. Rein and C. Straub](https://arxiv.org/abs/2204.10620),
Theorem 1.1, Definition 6.12, Proposition 6.14 and §6.3. Counting negative
directions by eigenvalues above one (with multiplicity), radial reduction
and projection onto the transport kernel are prior work. Here the
adaptation to massless shells uses the closure of the derivative range
without a uniform period bound. The orbitwise projection yields the
infinite-rank trace-class correction and the truncation bounds below.

## Setup

Use ZC notation on the shell \([i,o]\): metric lapse \(\alpha\), radial metric factor \(a\), \(c=\alpha/a,\ d=\alpha a,\ U=\alpha^2/r^2,\ v=\sqrt{1-U/Q},\ V=cv\). Integrate only over occupied bound orbits, writing \(I\) for the integral in \(dQ\) at fixed radius. Put \(W=-QK_Q\) for the integrated distribution \(K\), \(A=I(W/v),\ B=I(Wv),\ \kappa=8\pi^2/(rc^2)\). We use
\[
 d'/d=\kappa B,\quad A\in L^1(dr),\quad B\in L^\infty,\qquad
 R=8\pi^2 a^3\alpha(1+2r\alpha'/\alpha)/r^2>0 .
\]
These are ZC (1), (3), (6); all metric multipliers here are bounded, with \(\alpha,a\) bounded away from zero. Work on \(W>0\) in \(\mathcal X=L^2(dr\,dQ/(WV))\). On almost every orbit let \(d\sigma=dr/V\), with length \(\tau(Q)<\infty\), and let \(L=\partial_\sigma\) on the direct integral of \(H^1_0(0,\tau)\) with square-integrable derivative. Let \(\Pi\) denote orthogonal averaging in \(\sigma\), i.e. integration divided by \(\tau\), and \(\mathcal C=\Pi\mathcal X\).

In precisely the self-adjoint realization of ZC (4)–(8) the closed form on \(D(L)\) is
\[
 \mathcal E[\psi]=\|f\|^2_{\mathcal X}-\int_i^o R|I\psi/d|^2dr,\qquad
 f=\mathcal A\psi=L\psi-\kappa WVv I\psi .
\]
In particular the **odd** variable has both zero traces; no Dirichlet condition is applied to the adjoint derivative. I use ZC's count-preserving reconstruction: for growth rate \(\omega>0\), the even variable is \(-f/\omega\), \(r\delta a/a^3=-4\pi^2 I\psi/(d\omega)\) and the lapse constraint is integrated from infinity. Thus the radial metric variation vanishes in both vacua, the relative lapse is constant inside and zero outside, and the angular-momentum complement is nonnegative. No new boundary choice or stationary perturbation enters the count below.

## An invertible change of derivative

For arbitrary \(f\in\mathcal X\) define
\[
 Jf(r)=\int_i^r I(f/v)(s)\,\frac{ds}{\alpha(s)^2},\quad
 Tf=\sqrt R\,Jf,\quad Sf=f+\kappa WVv\,d\,Jf .
\]
Here \(T:\mathcal X\to L^2([i,o],dr)\). The representing vector of \(Jf(r)\) is \(h_r(s,Q)=\mathbf1_{s<r}W(Q)/d(s)\). Write
\[
 p=A/(\alpha^3 a),\quad b=\kappa^2 c I(Wv^3),\qquad
 \|h_r\|^2=\int_i^r p,\quad
 \|T\|_{\rm HS}^2=\int_i^o R(r)\int_i^r p(s)\,ds\,dr .
\]
All one-variable integrals below use \(dr\) unless otherwise indicated. In particular \(T\) is Hilbert-Schmidt. The inverse on the **entire** space is
\[
 S^{-1}g=g-\kappa WVv\,N_g,\qquad N_g(r)=\int_i^r I(g/v)(s)\,\frac{ds}{c(s)} .
\]
Indeed \(N_{Sf}=dJf\) by differentiation and the inner endpoint, and \((N_g/d)'=(J(S^{-1}g))'\) by the same identity. Cauchy–Schwarz gives
\[
 \|S\|\le M=1+\sqrt{\int p\ \int d^2 b},\qquad
 \|S^{-1}\|\le N=1+\sqrt{\int A/c\ \int b}.
\]
For \(g=L\psi\), the zero extension and inner traces give \(N_g=I\psi\) (ZC Section 3). Consequently \(S\mathcal A\psi=L\psi\), \(J\mathcal A\psi=I\psi/d\).

The exact statement at a possible separatrix is
\[
 \overline{\operatorname{ran}\mathcal A}=\ker(\Pi S)=:\mathcal F.
\]
Indeed \(\overline{\operatorname{ran}L}=\ker\Pi\): for a mean-zero vector first restrict to \(\tau\le n\), then take its primitive from the left end. This has both zero traces and norm at most \(n\) times the input norm. Remove the cutoff in the derivative norm and use bounded invertibility of \(S\). This argument does not assume that primitives on unbounded-length families are square integrable without truncation.

## Exact count and the correction

Let \(D=\Pi S:\mathcal X\to\mathcal C\), \(B_c=DD^*\) on \(\mathcal C\), and set
\[
 P=1-D^*B_c^{-1}D,\qquad \mathcal K=TPT^* .
\]
Since \(D^*w=S^*w\) on \(\mathcal C\), \(N^{-2}\le B_c\le M^2\) in operator order. Thus \(P\) projects onto \(\mathcal F\). My index formula is
\[
 \boxed{\displaystyle \operatorname{ind}H=\#\{\lambda_j(\mathcal K)>1\}}
\]
with multiplicities. In fact \(\mathcal A\) is injective by the Dirichlet derivative, and the form in its image is \(\|f\|^2-\|Tf\|^2\). Passing to the closure preserves the negative index: approximate a basis of any finite strictly negative subspace, using openness of negative definiteness of its Gram matrix. Apply the compact singular-value theorem to \(T|_{\mathcal F}\), then the form spectral theorem. Equality at 1 is not counted and is not asserted to give an actual zero mode.

The uncorrected kernel \(TT^*\) is \(\sqrt{R(r)R(s)}\int_i^{\min(r,s)}p\). Imposing only \(Jf(o)=0\) replaces \(P\) by \(P_0\), projection off \(h_o\), since \(\mathcal F\subset h_o^\perp\) by closure. This gives exactly the Dirichlet comparison: for a prescribed absolutely continuous \(m\) vanishing at both ends with \(\int |m'|^2/p<\infty\), the least norm preimage under \(J\) is \(f=(W/d)m'/p\), of squared norm \(\int |m'|^2/p\), by fiberwise Cauchy–Schwarz. Here \(p>0\) almost everywhere in the open shell by \(B>0\). Thus the corrected kernel is smaller in positive operator order, not just an alternative derivation of the same Sturm bound.

In fact \(T(P_0-P)T^*\) has infinite rank. To see this first show that \(TD^*\) is injective. For an orbit constant \(w=w(Q)\in\mathcal C\), direct adjunction gives
\[
 S^*w=w+(W/d)F,\qquad
 F(r)=\int_r^o \kappa d\, I(vw)\,ds .
\]
If \(TS^*w=0\), then \(I(w/v)=-AF/d\) almost everywhere. Put \(Z=I(vw)\). Differentiating the zero-extended \(v\) gives
\[
 F'=-\kappa d Z,\qquad Z'=-\frac{U'}{2U}\big(-AF/d-Z\big),\qquad F(o)=Z(o)=0 .
\]
Indeed \(\int I(|w|/v)\,dr<\infty\) by Cauchy–Schwarz and \(\int A<\infty\); each regular orbit has zero endpoint values for \(v\), with derivative bounded by a constant times \(1/v\). Thus the weak derivative and terminal trace follow by extension across the edges. Integrable-coefficient uniqueness gives \(Z=F=0\).

On the inner branch of the single well this implies the Abel transform
\(\int_U^{Q_1}\sqrt Q\, w(Q)(Q-U)^{-1/2}dQ=0\) for almost every \(U\) between the bottom and the cutoff \(Q_1\), extending \(w\) by zero on omitted labels. The change of null sets is valid since \(U(r)\) is Lipschitz and covers the interval. The input is integrable: \(\int W\,dQ<\infty\) and \(\tau\) is bounded below by the travel length of a common interior segment away from bottom energies, and near the bottom by nondegeneracy of the minimum (ZC Section 2; interval width is of order square root of excess energy and speed at most that order). Applying the Abel integral again gives \(\pi\int_U^{Q_1}\sqrt Q\,w(Q)dQ=0\), hence \(w=0\). Now \(\mathcal C\) is infinite dimensional since the nonzero weight occupies a positive-measure set. So \(TD^* B_c^{-1}DT^*\) has infinite rank, and removing the single endpoint correction cannot make it finite rank. This proves the claim; it need not imply strict improvement in every eigenvalue.

## A sufficient test and two-sided truncation

For instance let \(u=raWv\) be ZC's strict negative test and \(f_*=\mathcal Au=\alpha W(1-r\alpha'/\alpha)\). A sufficient condition for exactly one growing mode is
\[
 \int_i^o R(r)\|P h_r\|^2dr
 \ \le\ 1+\|Tf_*\|^2/\|f_*\|^2 .
\]
The left side is the trace of \(\mathcal K\); the quotient is a lower bound on its largest eigenvalue, strictly above one. Hence a second eigenvalue above one is impossible.

More generally, use \(P_n=(1-D^*D/M^2)^n\) for integers \(n\ge1\). On \(\mathcal F^\perp\) the spectrum of \(D^*D\) lies in \([N^{-2},M^2]\) by the bound for \(DD^*\). Thus \(0\le P_n-P\le \rho^n I,\ \rho=1-(MN)^{-2}\).
For any finite interval partition replace \(h_r\) on cell \([a,b]\) by \(h_a\), keeping the exact factor \(\sqrt R\), to obtain \(T_h\). Set
\[
 \delta^2=\sum_{[a,b]}\left(\int_a^b R\right)\left(\int_a^b p\right),\qquad C=\|T\|_{\rm HS}.
\]
Then \(\|T-T_h\|_{\rm HS}\le\delta,\ \|T_h\|_{\rm HS}\le C\). The finite matrix with entries
\[
 \sqrt{\int_{a_i}^{b_i} R\int_{a_j}^{b_j} R}\,
 \langle h_{a_i},P_n h_{a_j}\rangle
\]
represents \(T_hP_nT_h^*\) on the normalized weighted cell indicators. Pad its eigenvalue list by zeros. Every ordered eigenvalue differs from its exact counterpart by at most
\[
 2C\delta+C^2\rho^n .
\]
This follows by telescoping the two factors and the projection, even in trace norm. It controls the omitted infinite-dimensional part; numerical quadrature errors in the matrix would have to be bounded separately. Refinement and increasing \(n\) make the displayed error vanish. Thus a second eigenvalue strictly on either side of one admits a finite separating test given sufficiently accurate integral enclosures. This does not decide a threshold equality or furnish a uniform gap over all backgrounds.
