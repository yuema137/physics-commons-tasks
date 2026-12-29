# Measuring at the cut: the tied dynamical limit for arbitrary free edges

We use exactly the conventions of [PC-90881](https://github.com/OpenRSI-Foundation/physics-commons/issues/7306), in particular the minus sign in front of the retarded integral and the half-bond assignment for diagonals. We prove:

1. Under both bulk hypotheses the torus conductance has a limit, at arbitrary interaction strength.
2. For **every free model** in the question with gapped one-particle bulk at the chemical potential, the full dynamical assertion holds with $a_1=\lceil\eta^{-1/2}\rceil$. The static assertion of Milestone 1 also holds in this class. Both edge kernels are arbitrary within the free class. No assumptions on edge dispersion, number or multiplicity of crossings, or flat bands are needed.

This is partial. We do not prove the interacting edge statement. The index correspondence for free particles is classical; the issue here is the specified response and order of limits. [7973, revision 2](https://github.com/DavetheSlayer/physics-commons-solutions/blob/f915f58c93c2b58eefc71d0d3c5988fb0ba20998/pc-90881/proof.md) proves decoupling at the perturbing cut, treats special obstructions and gives a static QWZ calculation, but its Theorem 4 leaves a gapped remainder for the tied QWZ response. We use continuity at the **measured** strip instead. Its transverse current is far from the edge, and its density term comes with a factor $\eta$. This allows a spectral argument without dividing by any edge velocity.

## 1. Bulk limit

Take a smooth real even function $q$ vanishing near zero and equal to $1/s^2$ for $|s|\ge\Delta_0$. Write $q(s)=\int W(t)e^{its}\,dt$; $W$ is bounded and decays faster than any inverse power since $q$ and all its derivatives are integrable. On the periodic torus the spectral formula in the question is exactly
\[
 i\int W(t)\sum_x
 \langle[\tau_t(j_{2,x}),j_{1,0}]\rangle_L\,dt .                 \tag{1}
\]
Here the state is the torus ground state, and translations remove the volume denominator. Evenness gives the same denominator in the two orders. The finite-range Lieb–Robinson commutator bound for even local observables, combined with the trivial norm bound inside the cone, bounds the absolute spatial sum by $C(1+|t|)^2$ uniformly on the tori. At each fixed time its spatial tails outside radius $r$ tend uniformly to zero as $r\to\infty$. Dynamics on any fixed local observable converges in norm under local identification (equivalently truncate to a ball by the same bound and Duhamel). Local ground expectations converge by the two hypotheses as explained in the question. Thus (1) converges by dominated convergence. Denote its limit by $\sigma$. This argument uses no boundary assumption.

## 2. The other continuity identity

Write $\mathcal R(N,B)=-i\int_{-\infty}^0 e^{\eta t}\langle[N(t),B]\rangle\,dt$. Let $N_p$ be the density summed over **all** rows with weight $e^{-ipy_1}$, $b=a_1$, $D_b=n^{\le b}_0$, $I_b=j^{\le b}_{1,0}$ and $V_b=j_{2,(0,b)}$. For now work on the cylinder at allowed momentum. Set $d_p=1-e^{-ip}$. The point continuity equation, summed in the measured column, gives
\[
 \delta D_b=-I_b+j^{\le b}_{1,-1}-V_b .
\]
Indeed a diagonal bond contributes one half to each of the two paths around its plaquette, so the intermediate divergences cancel. Stationarity and integration by parts give $\mathcal R(N_p,\delta D_b)=i\langle[N_p,D_b]\rangle+\eta\mathcal R(N_p,D_b)$, with zero contact term. Translating the second current by one gives
\[
 -d_{-p}\mathcal R(N_p,I_b)
 =\mathcal R(N_p,V_b)+\eta\mathcal R(N_p,D_b).                  \tag{2}
\]
For fixed $\eta,b$, replacing the driving density of the question by $N_p$ has error tending uniformly to zero as $a\to\infty$ for $a<L/2$, all temperatures and momenta. Indeed sum the Lieb–Robinson bounds over omitted sites: up to time magnitude $(a-b-2)/(2v)$ the spatial tail costs at most $C_b(1+a)^2e^{-c(a-b)}$ after decreasing $c$, and thereafter integrate $C_b(1+|t|)^2e^{-\eta|t|}$. This is also the decoupling of 7973. We will evaluate (2) after the prescribed thermodynamic and zero-temperature limits.

## 3. Free response and locality of smooth kernels

Subtract $\mu$ in the single-particle operators. Fourier transform along the edge using waves $e^{ikx_1}$ and write $h(k)$ for the bottom half-plane fiber on rows $\mathbb N_0$, $h_\infty(k)$ for its full-line bulk counterpart. This wave convention may reverse the Bloch coordinates relative to the question; all signs below are fixed directly by the currents. Norms are bounded by a common $H_*$. A uniform gap $(-g,g)$ holds for every bulk fiber, by the bulk band gap (also forced in the free case by the torus hypothesis and density of its grids). Write $f_\beta(s)=(1+e^{\beta s})^{-1}$ and $f(s)=1_{s<0}+\frac12 1_{s=0}$.

Here is the fiber formula for the full driving density and a local bilinear $B$ based in column zero. Write $B(k+p,k)$ for its one-particle matrix from $k$ to $k+p$ with the longitudinal normalization $1/L$ stripped off. In particular it is the row projection for $D_b$ and has uniformly bounded rank and norm for a single row current. With $P_k$ the spectral resolution of $h(k)$, the thermodynamic formula is
\[
 \int_{\mathbb T}\frac{dk}{2\pi}\,
 \operatorname{tr}\left[
 \left(\iint K(s,t)\,dP_k(s)\,{\bf1}\,dP_{k+p}(t)\right)B(k+p,k)\right],
 \qquad K=-\frac{f_\beta(s)-f_\beta(t)}{s-t-i\eta}.              \tag{3}
\]
The identity between fibers is the density vertex. In finite volume this is the grid average with cylinder fibers: the CAR commutator of bilinears is the bilinear of the matrix commutator; integration gives $-i/(\eta+i(s-t))=-1/(s-t-i\eta)$. We also use (3) on the full line for the single bulk row current. The double integral for smooth kernels is understood by absolutely convergent separated Fourier series, not a positivity assertion about a joint spectral measure.

We give details of the locality estimates used below. Extend a smooth kernel on a neighborhood of the spectral square to a smooth periodic function on a larger square using a cutoff. Each Fourier term gives a product $e^{iu h(k)}e^{iv h(k+p)}$, with frequencies on a fixed lattice. Its norm is at most one, and one $p$ derivative costs $C|v|$ by Duhamel. In matrix elements within a fixed number of rows of row $b$, the half-line and bulk terms differ by $O_N((1+b)^{-N})$ after summation for every $N$, uniformly for families with bounded derivatives of all orders. The same holds for one $p$ derivative. Indeed when $|u|+|v|\le c b$, Taylor truncate both exponentials at degree $\lfloor b/4\rfloor$; the products agree by hopping range for large $b$ and the errors are exponentially small by the factorial tail for small fixed $c$. The differentiated series has the extra degree factor and the same conclusion. For larger frequencies use rapid Fourier decay. The fixed row vertex and its derivative are bounded. The same comparison to a finite cylinder applies for distance to the top boundary, with the bottom kept unchanged. Thus for fixed finite $\beta,\eta,b$, (3) follows also for any $p_L\to p$ by uniform convergence and continuous Riemann sums.

For fixed $\eta>0$ one may now replace $f_\beta$ by $f$ on the half-line. To see this, expand only the smooth reciprocal denominator in separated Fourier series. Each numerator term is a bounded one-variable spectral multiplier on its own side, converging strongly by spectral calculus even at zero. Finite-rank testing and dominated convergence in $k$ suffice. This step is after $L\to\infty$; it does not assign occupations by taking zero temperature on a finite strip.

## 4. Separating low transitions without edge regularity

We record an elementary uniform fact. For any $0<r<g$, $P_k([-r,r])$ has bounded rank uniformly in $k$ and its normalized eigenvectors have exponentially small tails beyond row $b$, uniformly. In fact the extension $J$ by zero to the full line satisfies $h_\infty J-Jh=C_k$ with range supported on a fixed finite set of rows near zero and uniformly bounded norm. Subdivide $[-r,r]$ into finitely many intervals of half-length less than $(g-r)/2$ centered in this gap. On each spectral subspace $C_k$ is injective, since the bulk operator minus the interval center is bounded below in norm by $g-r$, whereas the half-line difference on this subspace has norm at most the half-length. This bounds rank. For an eigenvector at $s$, $J\psi=(h_\infty-s)^{-1}C_k\psi$. Exponential decay follows by the geometric series for $((h_\infty-s)^2)^{-1}$ after division by a fixed upper bound on the squared norm, using the uniform lower bound and finite range.

Take a smooth cutoff $\chi(s-t)$ equal to one near zero and supported in $|s-t|<g/4$. Split the zero-temperature kernel in (3) into its $\chi$ and $1-\chi$ parts. In the former, whenever the numerator is nonzero both energies belong to $[-g/4,g/4]$. Hence for the vertical current the contribution is $O(e^{-cb}/\eta)$ by the preceding rank and localization bounds. For $D_b$ **multiplied by $\eta$** the integrand is uniformly bounded by a constant independent of $b,\eta,p$. For fixed $k,p$ it tends to zero as $\eta\downarrow0$ even with varying $b$: there are finitely many eigenvalue pairs, the factor $\eta/(s-t-i\eta)$ vanishes for unequal energies, and for equal energies the numerator is exactly zero. This proves convergence by domination, including flat bands and coincident crossings. Measurability follows also from the spectral calculus by bounded pointwise approximation.

In the $1-\chi$ part the reciprocal with cutoff has uniform smooth bounds down to $\eta=0$. Its separated expansion with the two bounded Fermi multipliers gives an $O(b+1)$ bound for $D_b$, so its contribution in (2) vanishes for the tied $b$. For $V_b$ replace $f$ by a smooth function equal to it outside $(-g/2,g/2)$. This costs $O(e^{-cb})$: in every Fourier term the difference is a bounded multiplier supported on the localized subspace adjacent to the tested row on the left or on the right. The other exponential has norm one. The resulting smooth kernel agrees with the original on bulk spectra (the omitted low part is zero there). Section 3 now compares the vertical response to that of a single row in the infinite bulk, with arbitrarily rapid power decay in $b$. In particular, writing $R_2^{\rm bulk}(\eta,p)$ for this bulk response,
\[
 \mathcal R(N_p,V_b)-R_2^{\rm bulk}(\eta,p)
 =O_N((1+b)^{-N})+O(e^{-cb}(1+\eta^{-1})).
\]
The bulk kernel on its spectral support can be taken smooth uniformly down to $\eta=0$. Thus at every fixed nonzero small $p$ the tied limit of the left-hand response $\mathcal R(N_p,I_b)$ in (2) is
\[
                       -R_2^{\rm bulk}(0,p)/d_{-p}.             \tag{4}
\]

## 5. Identifying the coefficient and sign

In the periodic bulk use the density and current Fourier sums at momentum $(p,0)$, denoted $N_p,J_{\alpha,p}$. Translation invariance replaces a tested row current by $J_{2,-p}/L^2$ in the expectation. The continuity equation gives $i[H,N_p]=-d_p J_{1,p}$. In one-particle matrix elements with energy difference $s-t$ the density vertex is therefore $i d_p J_{1,p}/(s-t)$ for unequal energies. At zero temperature only occupied-to-empty or reversed pairs contribute, separated by at least $2g$. Thus
\[
 R_2^{\rm bulk}(0,p)=d_p\,C(p),\qquad
 C(p)=\lim_{L\to\infty}\frac{-i}{L^2}
 \sum_{\alpha,\nu}
 \frac{f(s_\alpha)-f(s_\nu)}{(s_\alpha-s_\nu)^2}
 (J_{1,p_L})_{\alpha\nu}(J_{2,-p_L})_{\nu\alpha},               \tag{5}
\]
where the currents on the right are one-particle matrices, $p_L\to p$, and equal-occupation terms are zero. The limit is the continuous two-dimensional Bloch integral: the scalar kernel can be extended smoothly through the gap and near the diagonal on the spectral product, so the same Fourier expansion works even at band degeneracies. Fourier transforming the bulk row formula in the second direction gives the same integral. At $p=0$ the occupied-empty terms and their reversals give exactly the question's $i(J_2J_1-J_1J_2)$ ordering over the squared excitation energy, since only single particle-hole states couple to a bilinear from the filled sea. Thus $C(0)=\sigma$. Since $-d_p/d_{-p}=e^{-ip}$, (4) tends to $\sigma$, not its negative.

For clarity about quantifiers, choose $p^*$ by continuity of $e^{-ip}C(p)$, then $\eta^*(p)$ by Sections 3–4 after division by the fixed $|d_{-p}|$. Choose $a^*$ by the uniform tail estimate of Section 2 and then $\beta^*$ by the strong convergence in Section 3 for the full drive at this fixed $\eta,p,b$. Each error may be made less than a quarter of the tolerance. The thermodynamic formula holds for every approximating grid sequence. This proves precisely the required limsup without interchanging the edge limits.

## 6. Static limit in the free class

At fixed finite $\beta$ instead take in (3) the smooth kernel
$K_\beta(s,t)=-(f_\beta(s)-f_\beta(t))/(s-t)$ with diagonal $-f_\beta'(s)$. Denote these responses by $R_\beta(B;p)$. At zero momentum this is the chemical-potential derivative of the current expectation, by the spectral calculus since the density vertex is the identity. The static version of (2) is
\[
                -d_{-p}R_\beta(I_b;p)=R_\beta(V_b;p).
\]
Indeed multiplying the divided difference by the energy difference in the measured commutator leaves only the density contact commutator, zero also on the diagonal. This identity passes from finite grids to all $p$ by Section 3. Differentiating at zero expresses the desired derivative as $\partial_p R_\beta(V_b;0)/i$. For each fixed $\beta$ this tends as $b\to\infty$ to the same expression for a bulk row by the differentiated locality estimate. No temperature-uniform comparison is needed.

On the bulk spectral product the static kernels converge with one momentum derivative of the resulting response to the zero-temperature kernel of (5). Explicitly, insert smooth one-variable cutoffs equal to one on the two spectral regions and supported in $s>g/2$ or $s<-g/2$. On opposite-sign rectangles the denominator is separated from zero; on same-sign rectangles use the integral of $-f_\beta'$ along the segment. All derivatives of the errors on these compact rectangles are exponentially small up to polynomial factors in $\beta$. The Fourier-series estimate of Section 3 therefore applies in $C^1$ in momentum. By (5), $\partial_p R_2^{\rm bulk}(0,0)=i\sigma$ where the derivative is in the second argument. This proves Milestone 1 for every free model in the stated class in the order $L$, then $b$, then $\beta$.

The rank and localization argument in Section 4 is for one-particle fibers. Neither it nor the equal-energy cancellation after the zero-temperature limit has been established here for general interacting half-plane states. Bulk uniqueness alone was used for the bulk limit, not as a substitute for these estimates.
