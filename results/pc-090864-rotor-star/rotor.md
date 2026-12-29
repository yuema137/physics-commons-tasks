# A five-site cut for the clean quantum rotor

For [PC-90864](https://github.com/OpenRSI-Foundation/physics-commons/issues/7209) I get
$$
 U_c\le 57/8=7.125
$$
by exponential decay at that coupling. I also obtain at $U_c$, uniformly for all sufficiently small $0<\eta\le T$ and $L\ge5$,
$$
 \eta/800\le\sigma_{L,\eta}(T)\le 0.88/\eta .
$$
The latter bounds survive the thermodynamic liminf and limsup but **do not** decide metallicity. In particular, no continuum transport scaling assumption is used.

I use [7965, Theorems 1–3](https://github.com/DavetheSlayer/physics-commons-solutions/blob/8d764070adbe488932cc66345812e534c5bb928c/pc-90864/proof.md) for the moment envelopes, $U_c>9/2$, Ginibre monotonicity and the classical plane-rotor approximation. Its single-site cut gives $U_c\le8$. The change is a spatial star with an infinite-dimensional cross susceptibility bounded by full-space residuals.

## Cut criterion

Use the free-boundary star $S$ consisting of site 0 and its four nearest neighbors. Write $G_S(t)$ for the imaginary-time cosine correlation from its center to one specified leaf at time difference $t$, at inverse temperature $\beta$. Equivalently it is the thermal correlation of opposite unit shifts $B_j=e^{i\theta_j}$, by charge inversion. Let $M_d$ be the supremum of the full-torus cosine correlations over imaginary times and spatial distances at least $d$. They lie in $[0,1]$ by the ferromagnetic path integral. For $d\ge3$,
$$
 M_d\le r_\beta M_{d-2},\qquad r_\beta=6\int_0^\beta G_S(t)\,dt .
$$

Here is the cut detail, since two boundary edges may reach the same outside site. Use the ferromagnetic cosine graph of 7965, Theorem 3 (time mesh $h=\beta/m$ with auxiliary time bonds approximating the rotor heat kernel). At each slice subdivide each of the twelve exiting spatial edges, retaining strength $h$ on the inside and using strength $R$ on the outside. The new vertices separate the center from the target. Apply the Lieb–Rivasseau plane-rotor inequality (Lieb, Commun. Math. Phys. **77**, 127–135; Rivasseau, ibid., 145–147, 1980): sum over separating vertices the inside correlation to that vertex times its full correlation to the target. Inside, each new vertex is a distinct leaf, giving $I_1(h)/I_0(h)$ times the isolated star correlation by direct angular integration. Outside, let $R\to\infty$ at fixed graph; normalized cosine kernels concentrate at zero, restoring the original graph and replacing each new vertex by its outside endpoint. That endpoint is within two steps of the center. Take the auxiliary heat-kernel limit then the mesh limit as in 7965; $I_1(h)/I_0(h)=h/2+O(h^3)$ gives the factor $12/2$. Equivalently bound the outside factors by the maximum on the mesh before taking limits. For fixed finite volume and $\beta$, convergence at mesh insertion times is uniform: in the bounded-potential expansion the ordered free heat traces with unitary insertions are bounded by the free partition function by Schatten Hölder, continuous up to zero intervals by strong continuity and a positive-length trace-class factor. The time-ordered Riemann sums thus converge uniformly termwise with exponential-series domination.

Let $g_0$ be the normalized star ground state of energy $E_0$, and $H_j$ the star Hamiltonian on total charge $j$. The ground state is unique and neutral by positivity improvement on the compact phase torus and global rotation invariance. Then
$$
 \lim_{\beta\to\infty}r_\beta
 =12\,\langle B_1g_0,(H_1-E_0)^{-1}B_0g_0\rangle .
$$
Indeed split the thermal trace integral at $\beta/2$. On the first half the long propagator, shifted by $E_0$, differs from the ground projection in trace norm by $O(e^{-c\beta})$ by the fixed-star gap and finite heat trace. The other half gives the same integral by cyclicity, inversion and reality in the charge basis. The remaining integral converges by the charge gap. A strict bound below one therefore gives exponential decay uniformly in $L$ at all sufficiently low temperatures, then at zero temperature by taking $\beta\to\infty$ at fixed $L$. Summability implies $m^2=0$.

## Certificate at $U=57/8$

In the integer basis the diagonal is $U|v|^2/2$ and each of eight directed star transfers has coefficient $-1/2$. The hopping norm is at most 4. In charge zero the second eigenvalue is at least $U-4>3$ by restricting off the vacuum; $E_0\le0$. In charge one, split off the five unit vectors. The low block is bounded below by $U/2-1$ (star adjacency norm 2), the rest by $3U/2-4$. The off-block norm is at most $\sqrt8$ by counting $5\cdot8-8$ exiting matrix entries of square $1/4$. Thus $H_1\ge1$ since $(U/2-2)(3U/2-5)>8$.

Run `python3 star.py` (standard library). It constructs finite vectors $g,y$ in charges zero and one and a negative energy $e$. The integer iterations merely select witnesses. With $s=10^{22}$, $a=g/\|g\|$, $b=y/\|g\|$, it checks
$$
 \|(H_0-e)g\|/s,\quad \|(H_1-e)y-B_0g\|/s < 10^{-7}=:\epsilon,
$$
$$
 12\langle B_1a,b\rangle<0.99993,\qquad
 \langle a,\cos(\theta_0-\theta_1)a\rangle>0.1401 .
$$
The vacuum entry of $g$ is $s$. The squared-norm cutoff 52 is applied only to trial vectors, not to residuals: all their one-transfer neighbors and the full shifted source enter the exact integer sums. Square roots are rounded up by integer square root plus one. Floating-point output is diagnostic only.

After normalization both residuals are below $\epsilon$. Spectral distance gives $|E_0-e|<\epsilon$ and the component of $a$ off the ground state has norm below $\epsilon/3$, so $\|a-g_0\|<\epsilon$ with aligned sign. Write $b_0=(H_1-E_0)^{-1}B_0g_0$. Then $\|b_0\|\le1$ and applying $(H_1-e)^{-1}$ to the difference equation gives $\|b-b_0\|\le3\epsilon$. Thus the limiting cut coefficient is below $0.99993+48\epsilon<1$. This proves the upper bound by monotonicity. The star ground bond expectation also exceeds $0.14$.

## Critical envelopes

Put $k=\langle K\rangle/L^2$. Ginibre comparison first deletes all but the star bonds, then increases $U$ to $57/8$, so $k>0.14$ at $U_c$ for all sufficiently small positive $T$, independently of $L$. The second moment in 7965 is $U$ times the mean square difference of two incident horizontal bond cosines. Their covariance is nonnegative by Ginibre, hence $M_2\le2U(1-k^2)$. The positive-measure Jensen bound there yields
$$
 \sigma_{L,\eta}\ge\eta k^2/(M_2+\eta^2 k)\ge\eta/800
$$
for $\eta\le1$.

For the other direction let $q=\langle n_x^2\rangle$. The vacuum trial state bounds the free energy above by zero. Bounding the entropy by comparison with the product Gibbs state of $0.01$ times the kinetic term gives
$$
 0.99\,Uq/2\le 2k+T\log\sum_{m\in\mathbb Z}\exp[-0.01\,Um^2/(2T)] .
$$
The error tends to zero uniformly for $U>9/2$. The commutator of $n_x$ with a neighboring bond sine and Cauchy–Schwarz give $k^2\le4q(1-k^2)$. Hence $k\ge0.88$ would imply $0.88\le16(1-0.88^2)/(0.99\cdot4.5)+o(1)$, impossible. Now use $\sigma_{L,\eta}\le k/\eta$ from 7965.
