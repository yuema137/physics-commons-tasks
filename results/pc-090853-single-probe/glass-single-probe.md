# One-bit boundary comparison and finite-scale freezing bounds for multispin ferromagnets

Partial result for [PC-90853](https://github.com/OpenRSI-Foundation/physics-commons/issues/7060). Each site carries $k$ Ising bits, all $2^k$ values allowed. Write $V=\mathbb Z^3\times\{1,\ldots,k\}$ and $\sigma_E=\prod_{i\in E}\sigma_i$. Consider translation-invariant finite energies $-\sum_E J_E\sigma_E$, $J_E\ge0$, of spatial sup-norm range $R\ge1$ (integer). Assume every singleton and every pair of distinct bits within that range, including within a site, has coupling at least $u>0$. Higher terms can be absent and need not have even degree. No FKG assumption is made.

**Results.** In a finite box, the deficit of any fixed local moment relative to plus boundary is bounded by a constant times the magnetization deficit at **one prescribed bit**, even away from the observable, uniformly over exterior configurations. Consequently, holding all other coefficients fixed and adding a field $h\ge0$ only to bit type 1 at each site:

1. Except at most countably many $h$, the only translation-invariant Gibbs state is the plus state, extreme among all Gibbs states.
2. For every bounded real local $f$ and $H>0$, the finite-distance freezing variance of the problem satisfies
   $$
   \int_0^H \sup_{\mu\in\mathcal G_{\rm TI}(h)}
   \operatorname{Var}_\mu\!\left(\mathbb E_\mu[f\mid\mathcal F_n]\right)\,dh
   \le C_{f,H}n^{-1/2}.
   $$
   Here $\mathcal F_n$ is the exterior of $[-n,n]^3$, and the supremum is taken separately at each field. The proof also bounds the spatially averaged boundary effect with a worst-case exterior chosen separately at each field.

## Scope and prior results

The qualitative instability of nonnegative multispin systems is **not** the novelty. C.-E. Pfister, [Commun. Math. Phys. 86 (1982), 375–390](https://doi.org/10.1007/BF01212175), §4, treats regular inverse temperatures (scaling the entire energy). Positive fields on every bit trivialize the internal character symmetry, so adding those fields and then slightly rescaling all terms already suffices for the stability obstruction. More strongly, Proposition 4.2 propagates positive equality with the plus state on a set of characters to the subgroup they generate. Thus even at fixed higher couplings, differentiability along a common positive field on **all** bits suffices: domination and the pressure slope force equality on all singletons, whose plus expectations are positive by GKS (at least the isolated-field values). These generate every Walsh character. The same argument covers a ray increasing all fields and pairs. In particular the qualitative single-species conclusion for $k=1$ needs no added pairs by that argument.

In contrast, one prescribed bit generates only itself and the constant, and even all translates of type 1 do not generate type 2 when $k>1$. The comparison below transfers a **nonzero deficit** beyond that subgroup using positive pairs, with a finite-box constant and no equilibrium assumption on the exterior. The quantitative freezing estimate concerns the approach to the tail, not just its limit. Compare [the existing contribution, Theorem 4](https://github.com/OpenRSI-Foundation/physics-commons/issues/7966), which includes weak-field magnetization pinning for the benchmark. Our hypotheses can be arranged there at any finite inverse temperature by adding arbitrarily small positive fields and pairs at fixed range, but the finite-scale bound is not asserted for that model in a field alone. Neither general signed interactions nor the full existence question are settled.

## Local source replacement

In a box write $\Delta_A=\langle\sigma_A\rangle_+-\langle\sigma_A\rangle_\eta$ for plus versus arbitrary boundary $\eta$. Fix nonempty finite $A$, a bit $o$, and a cube $B$ of sites with all bits containing $A$ and $o$. Require the $2R$ neighborhood of $B$ inside the box. We prove
$$
0\le\Delta_A\le C_{B}\Delta_{\{o\}}.
$$
Constants can be chosen uniformly over $0\le h\le H$ and translations of the geometry.

After boundary substitution the two exponents have coefficients $a_E,b_E$ on nonempty interior sets, with $a_E\ge |b_E|$. Omit constants. For the two copies $\sigma,\tau$ put $D=\{i:\sigma_i\ne\tau_i\}$. At fixed $D$ the joint exponent has coefficients
$$
c_E(D)=a_E+(-1)^{|D\cap E|}b_E\ge0
$$
on $\sigma_E$. The observable difference is $2\sigma_A$ if $|D\cap A|$ is odd and zero otherwise. Expand each exponential as $\cosh c_E(1+\sigma_E\tanh c_E)$ and sum over $\sigma$. Up to a common positive factor independent of $A$, $\Delta_A$ is the sum of
$$
w(D,F)=\prod_E\cosh c_E(D)\prod_{E\in F}\tanh c_E(D)
$$
over $D$ and families of selected supports $F$ with $|D\cap A|$ odd and $\partial F:=\mathop{\triangle}_{E\in F}E=A$ (symmetric difference). This is the usual doubled-system domination argument. Keep only positive weights. In the bulk $a_E=b_E$ is the actual coupling, so every selected bulk edge meets $D$ evenly.

Let $L$ be the outer collar of $B$ of width $R$. Remove from $F$ every edge meeting $B$ and every singleton in $L$, calling the removed family $M$. These are bulk positions. Then
$$
\partial M=A\triangle Q,\qquad Q\subseteq L,\qquad |Q\cap D|\text{ odd}.
$$
Indeed only removed edges contributed at $B$, and the parity on $D$ of their combined boundary is even. Set $D'=D\cup B$. No retained edge changes coefficient.

For each $i\in Q\setminus D$ insert its singleton. For each $i\in Q\cap D$ insert a pair to a fixed nearest bit in $B$ (spatial sup-distance). These meet $D'$ evenly. Their boundary is $Q\triangle U$ for an odd-cardinality set $U\subseteq B$. On a fixed spanning tree of allowed pairs inside $B$, insert edges with boundary $U\triangle\{o\}$ by taking the symmetric difference of paths from members of $U$ to $o$. Both endpoints of every tree edge belong to $D'$.

The resulting $F'$ has boundary $\{o\}$, with $o\in D'$. All inserted edges have coefficient at least $2u$. Only a fixed list of $m$ edge positions (those meeting $B$ and collar singletons) can change selection or coefficient. If $K$ bounds their couplings over the field interval, the old weight is at most $[\cosh(2K)/\tanh(2u)]^m$ times the new one. Each output has at most $2^{|B|+m}$ preimages, counting bits in $|B|$. The product of these bounds gives $C_B$. No uniformity in separation or as $u\downarrow0$ is required.

## Infinite-volume implication

Plus box moments decrease under enlargement by conditioning and domination. Walsh inversion, cofinality and finite range give a translation-invariant DLR limit $\mu_+$. Conditioning any Gibbs state on the exterior and passing to the limit gives the same comparison against $\mu_+$. Maximality of every moment implies extremality of $\mu_+$: both summands in any convex splitting into Gibbs states must attain every maximum and hence coincide.

By the Gibbs variational principle (Georgii, *Gibbs Measures and Phase Transitions*, 2nd ed., Ch. 15), the type-1 magnetization of any translation-invariant Gibbs state is a supporting slope of the pressure per site in $h$. At differentiability all such states therefore agree with $\mu_+$ at $o=(0,1)$. The comparison gives equality on all cylinders. Convexity leaves at most countably many exceptions. This excludes (G1) together with (G3), without needing (G2).

## Quantitative approach to the tail

Take a cube $\Lambda$ of side $n$ and write $p_\eta(h)=|\Lambda|^{-1}\log Z_\eta(h)$, using all terms meeting the cube. Only crossing terms differ, hence $|p_\eta-p_+|\le b/n$ uniformly in $\eta,h$ for a fixed $b$ (at most a constant times $n^2$ translates cross). Derivatives are averages of the type-1 magnetizations. For $\delta>0$, convexity gives
$$
0\le |\Lambda|^{-1}\sum_{x\in\Lambda}\Delta_{\{(x,1)\}}
=p_+'(h)-p_\eta'(h)
\le p_+'(h)-p_+'(h-\delta)+2b/(n\delta)=:D_n(h).
$$
Indeed use the backward secant for $p_\eta$ and then that for $p_+$. Negative comparison fields in the secant cause no problem: only convexity and the surface bound are used there. Since $|p_+'|\le1$, integration on $[0,H]$ gives at most $2\delta+2Hb/(n\delta)$ even after taking the supremum over boundaries **inside** the integral.

Choose $B$ to contain the support of $f$ and $(0,1)$, and let $I$ consist of translations $x$ with $x+B$ and its $2R$ neighborhood inside $\Lambda$. For large $n$, $|I|\ge|\Lambda|/2$. Write $f_x$ for the translate. Walsh expansion and the comparison imply for every boundary
$$
|\langle f_x\rangle_\eta-\langle f_x\rangle_+|
\le C_B\|\widehat f\|_1\Delta_{\{(x,1)\}},\quad x\in I.
$$
Thus the spatial mean over $I$ of the absolute differences is at most $2C_B\|\widehat f\|_1D_n(h)$, using nonnegativity even outside $I$.

For any translation-invariant Gibbs state $\mu$, the cube $x+[-n,n]^3$ contains $\Lambda$ for each $x\in I$. Conditioning on its exterior therefore gives no larger variance than conditioning on $\Lambda^c$. By translation invariance the former variance is exactly the target at the origin. For the latter use the DLR equation and bound variance by mean squared distance from the constant $\langle f_x\rangle_+$. Each square is at most $2\|f\|_\infty$ times the absolute difference just estimated. Averaging over $x\in I$ and then the common random boundary under $\mu$ bounds the target by
$$
4\|f\|_\infty C_B\|\widehat f\|_1D_n(h).
$$
The supremum is measurable: the exterior conditional expectation is a finite-range box kernel, so the variance is continuous in field and state on the compact graph of translation-invariant DLR states over $[0,H]$. Integrating with $\delta=n^{-1/2}$ proves the claim, increasing the constant for finitely many small $n$. The bound is field-averaged, not a uniform rate at each fixed field.
