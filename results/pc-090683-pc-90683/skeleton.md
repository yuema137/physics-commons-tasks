# Uniform second derivatives on a polylogarithmic disk for the spherical three-dimensional gas

I use the Gaussian cutoff and two-frequency mean counterterm of [the problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/5320). Write $J_T=1+|\log T|$. There are absolute $A<\infty,c,T_0>0$ such that for $0<T<T_0$, $|g|\le c J_T^{-A}$, the **periodic-box** renormalized branch of [the earlier construction](https://github.com/Schuture/physics-commons-solutions/tree/a2eadabea65784b848de75799ad02daface0f770/PC-90683-fermi-liquid) satisfies all the uniform self-energy bounds including
$$
 \sup_{n,k}\max_{i,j=0,\ldots,3}|\partial_i\partial_j\Sigma(g;n,k)|\le C.
$$
The index zero denotes the forward Matsubara quotient, also when iterated. The earlier result gives analyticity and first derivatives on a polylogarithmic disk but the full uniform bounds only on power disks ($T^p$, $p>1/3$). Here the second-derivative domain exceeds every fixed power disk. This does not prove $A=1$ or extend the sharp-box convergence theorem.

The point is to use two quite different estimates at the **same** temperature. A bound losing a power of $T^{-1}$ is adequate for the analytic tail after $O(J_T)$ terms. Up to that order even factorial graph counts are affordable, but the graphs must gain one scale from curvature, and all two-leg insertions must be subtracted.

## 1. The rough bound available before taking the graph expansion

I specify the inputs from the linked version, in particular where one can retain second differences in its variable-number-of-scales proof. In `PolylogPeriodic.lean` use the parameters of `polylog_periodic`, so $T=s^{2J+2}$ and the construction on $|g|<s^{44}$ covers a disk of radius $2r=2c_0 J_T^{-a}$ for some fixed $a,c_0>0$. The connected amputated two-point function is $Y$, the full propagator $C+CYC$, and $\Gamma=Y/(1+CY)=\delta+\Sigma$ (`fz_G`); $|CY|\le1/2$ by the tuning and Lipschitz bounds. Here and below $C$ in a propagator expression denotes the free Fourier multiplier, otherwise a numerical constant.

On this disk the spatial second rectangular differences of $Y$, divided by the two step lengths, are bounded by $C/T$. To check this directly, in the proof of `fir_tuneU` retain conclusions `d4,d5` of `tuneU`: for the selected counterterm the finite-grid windows hold eventually on each compact subdisk, and the final symbols converge along tracking sequences to $Y$. Apply `torus_flowU` to those same grids with the admissible parameters used in `fz_flowU`. Before its weakening by `sy_lip`, the increment $j\to j+1$ has the `Sy` bound (lines 48438–48444; definitions `Sy`, `tt`):
$$
 |\Delta_i\Delta_l(A_{j+1}-A_j)|\le
 s^{2j+29}\frac{q_i q_l}{s^{4(j+1)}},
$$
where $\Delta$ is an undivided grid step, $q_i$ its physical mesh, including repeated indices. Sum the rectangle of steps for arbitrary grid displacements along axes, then sum $0\le j\le J$; the initial symbol is constant and the divided bound is at most $(J+1)s^{27}/T\le C/T$. Approximate any fixed rectangle by grid rectangles; the tracking conclusion applies to all four corners. No derivative convergence of the finite grids is needed.

Thus all spatial divided second differences of $\Gamma$ along axes (including mixed rectangles) are bounded by $C T^{-4}$, a deliberately loose bound. Indeed $Y$ is bounded and Lipschitz, $C$ and its first two spatial derivatives are $O(T^{-1}),O(T^{-2}),O(T^{-3})$ globally by the Gaussian formula, and the denominator has modulus at least $1/2$. Apply the ordinary difference product rule and $\Delta(1/f)=-(\Delta f)/(f_{\rm shifted} f)$. Mixed time-space and twice-time bounds follow already from the Lipschitz estimate with step $2\pi T$. These difference quotients are analytic in $g$. Below we pass to actual spatial derivatives by normally convergent series of smooth coefficients.

## 2. Formal skeleton recursion

Use ordinary Taylor coefficients, not derivatives in the coupling. At fixed $T$ the coefficients of $\Gamma$ are given by the usual one-particle irreducible (1PI) expansion. For clarity, the germ suffices: the earlier `polylog_periodic` also identifies a nonempty small disk with the sharp-box solution. At fixed order expand the normalized Grassmann integral by Wick's rule; disconnected vacuum parts cancel by the exponential formula. The integrable, bounded position propagator at fixed $T$ (rapid spatial decay) allows passage to infinite volume termwise by spanning-tree domination with one external position fixed. Equivalently these are the derivatives of the analytic limit by local uniform convergence. Cutting bridges in connected two-point graphs gives the geometric Dyson series, so the 1PI sum is $\Gamma$ by inversion (the Gaussian cutoff never vanishes). Signs are fixed by the convention $C/(1-C\Gamma)$; only absolute values after regrouping will be used.

Here are details of the regrouping. Besides the single counterterm, take quartic 1PI cores with no nonempty vertex subset avoiding the two external attachments and having exactly two edges out. Use full lines
$$
 C+C\Gamma C+C\Gamma C\Gamma C+\cdots .
$$
Subtract from each resulting core amplitude its two-frequency mean on the unit sphere. This gives the recursion for $\Gamma$, since the counterterm cancels precisely that mean. Rotational invariance holds order by order. In particular the one-vertex quartic tadpole, even with insertions, drops out.

Indeed in a bridgeless graph each nonempty subset avoiding the external attachments has cut size at least two. Intersecting two-cut subsets of that kind have two-cut union by cut submodularity. Thus maximal ones are disjoint and connected; two such maximal sets cannot be adjacent since their union would have cut at most two. Contract each to a line. The resulting graph is bridgeless and has no such two-cut subset (lift a purported subset including the insertions on all its internal lines). A bivalent vertex incident to an external leg would force a bridge unless it is the single counterterm graph. Within a removed piece every bridge separates the two ports, so the piece is a chain of 1PI insertions. Conversely expanding core lines by such chains recovers precisely these decompositions: a two-cut set meeting a proper nonempty set of internal core vertices would cut at least as many edges as that set in the core, since each crossing line supplies a disjoint crossing path. The ports are oriented by fermion number. Wick contractions factor on substitution: summing the labels of disjoint vertex groups cancels the multinomial against the expansion factorial, with two-leg subgraphs carrying their ordered external contractions (equivalently use labelled half-edges and divide by vertex factorials). Pairing signs multiply as for the Dyson chain, since moving an entire inserted vertex block past other fields has even parity, and the two port fields are contracted in line order. This explains why it is the *subtracted* $\Gamma$ inside the full lines. The argument is formal in each finite order; no convergence of a skeleton series is presumed.

## 3. A scale estimate for one core

Let $B_p$ bound the sup norms of $\Gamma_p=[g^p]\Gamma$ and all its first and second derivatives, including frequency quotients. Put
$$
 d(k)=\min(1,|k_0|+||\mathbf k|^2-1|).
$$
By the subtraction and the derivative bound, $|\Gamma_p(k)|\le C B_p d(k)$: compare first to the nearest point on the sphere and then to the two reference frequencies by telescoping. Under at most two Matsubara steps in either direction the scale changes by at most a fixed factor as $|k_0|\ge\pi T$. Consequently a line with $l$ insertions of orders $p_1,\ldots,p_l$ and $b\le2$ external derivatives is bounded by
$$
 C^{l+1}\Big(\prod B_{p_i}\Big)d^{-1-b}
 e^{-c(k_0^2+(|\mathbf k|^2-1)^2)} . \tag{1}
$$
This follows by the product rule, including its shifted difference version, using $|\partial^j C|\le C d^{-1-j}$ times Gaussian decay for $j\le2$. Each derivative on an insertion loses at most one scale per derivative. Polynomial factors in $l+1$ are absorbed in the exponential. Backward quotients on reversed lines have the same bounds.

For a core with $v\ge2$ vertices there are $2v-1$ lines and $v$ loops. Before differentiation insert a smooth dyadic partition on each line, with $O(J_T)$ choices $d_e$ per line. Use smooth annuli in $\sqrt{k_0^2+e^2}$ down to a final ball of radius comparable to $T$, with an outer cutoff complement at a fixed small radius assigned scale one. Their derivatives through order two cost $C d_e^{-b}$, so (1) still holds with $d_e$ in place of $d$. For frequency shifts the enlarged supports are still contained in $|k_0|+|e|\le C d_e$ except at the top; the final finitely many scales near $T$ can overlap.

For each assignment choose a maximum spanning tree (large $d_e$ first). Use chord momenta as independent variables, with counting measure $T\sum$ in time and normalized Lebesgue measure in space. Tree rerouting is a unimodular change of loop variables at each allowed external frequency: conservation gives odd frequencies on tree lines by the parity of the cut. Routing external momentum along the tree path and then differentiating gives at most $C v^2$ terms for two derivatives. Each chord costs at most $C d_e^2$ in volume, using its Gaussian at the top scale; the separate time and radial costs are each $O(d_e)$.

Write $\delta=\min d_e$. Before derivative losses, dropping tree restrictions gives the bound
$$
 \prod_e d_e^{-1}\prod_{\rm chords}d_e^2\le \delta . \tag{2}
$$
Indeed if all scales start at $\delta$ the product is $\delta$. Raising successively the higher-scale subsets, each proper high subgraph has exponent $2\,\#\text{loops}-\#\text{lines}$ by Kruskal's forest property. In a connected component with $f$ external half-edges this is $2-f/2\le0$. A proper component with two external half-edges would either give a prohibited insertion, a bridge if it contains just one original external leg, or the whole graph if it contains both. Missing internal lines count twice among the half-edges. Vacuum components are impossible by connectivity.

The two derivatives cost at most $C\delta^{-2}$. If the external attachments coincide there is no momentum dependence. Otherwise let $d_*$ be the smallest tree scale on their path; the derivative loss is actually at most $C d_*^{-2}$. Cutting that edge gives an odd cut by quartic parity, of size at least three by bridgelessness. Besides the tree edge it contains two distinct chords, both at scales $\le d_*$ by maximality. Retain the spatial shell condition on the tree edge. Conditional on other loop variables and the two chord radii, its vector is $\pm r_1 u_1\pm r_2 u_2+w$ with independent uniform sphere angles before constraints. For small $d_*$ the radii are bounded above and away from zero. The fraction with squared length within $C d_*$ of one is $O(d_*)$: integrate $u_2$ first using uniformity of its axial cosine to get $C d_*/|r_1 u_1+w|$, then use the spherical average of the inverse distance, $1/\max(r_1,|w|)$. For larger $d_*$ the trivial estimate suffices. Hence (2) with derivatives is at most $C\delta/d_*\le C$. No angular estimates on nested subgraphs have been multiplied. The same bound covers lower derivatives and the mean subtraction.

## 4. Summing a growing initial segment and the analytic tail

The estimates give, with an absolute $C_1$,
$$
 B_n\le (C_1 n J_T)^{C_1 n}\qquad(n\ge1). \tag{3}
$$
To spell out the count, unfold the recursion into an ordered tree of cores of sizes $v_i\ge2$, $\sum v_i=n$. The number of insertion links is less than $n$, and the total number of core lines is at most $2n$. For each size $v$ the labelled Wick pairings and choices of ports and spins cost at most $(C v)^{C v}$. All scale choices cost $(C J_T)^{2n}$, and (1) costs $C^{O(n)}$ beyond the child bounds. The ordered trees, sizes, and allocation of ordered children among lines cost at most $(C n)^{C n}$ (even recording parent, line and position for each child suffices). These estimates apply inductively to the actual sup norms, starting with $\Gamma_1=0$. Thus there is no repeated factor of the total order at each nesting depth.

For completeness, on $|g|\le r$ the divided spatial rectangles of $\Gamma_n$ are bounded by $C T^{-4}r^{-n}$ by Cauchy on the circle of radius $r$ in §1. Passing to zero steps gives the same bound on the smooth coefficient derivatives; the other second derivatives obey it as well. Thus inside that radius Taylor series may be differentiated twice (first differences are controlled the same way). Put $N=\lceil J_T\rceil$. For $|g|\le c J_T^{-A}$ with $A>\max(a+1,2C_1+2)$, the terms through $N$ sum uniformly by (3), while the rest cost at most
$$
 C T^{-4} (|g|/r)^{N+1}/(1-|g|/r)=o(1).
$$
The counterterm is independent of external momentum, so all second-derivative bounds transfer to $\Sigma$. The other clauses on the periodic disk are inherited from the cited construction.
