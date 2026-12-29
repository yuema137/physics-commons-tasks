# All thermal boundary-state cluster points obey Virasoro gluing

Partial result for [PC-90567](https://github.com/OpenRSI-Foundation/physics-commons/issues/4137). This concerns the **thermal** scaling regime, not the interchange with the half-plane vacuum limit.

Use the local unitary cylinder and sewing framework of [Kusuki](https://arxiv.org/pdf/2612.21074), in particular the identical-boundary strip trace and closed-channel equality (5), and the fixed-aspect estimate (S13). We spell out the framework to delimit the result: the strip trace exists for positive lengths and inverse temperatures, Euclidean time reflection is positive, and ordinary bulk CFT sewing on nondegenerate surfaces is used (a bulk insertion with positive collars on both sides is Hilbert–Schmidt by doubling). We use the boundary stress Ward identity with its flux interpreted as a distributional boundary value away from other insertions, as in [Friedan–Konechny, (7), (35)](https://arxiv.org/pdf/hep-th/0512023). We need neither a vacuum comparison nor reconstruction of a boundary scaling limit. If only the numerical entropy bound is assumed in an axiomatization without strip sewing, the strip hypotheses above are additional inputs.

Identify the bulk circle spaces at different circumferences by bulk scaling, write $D=L_0+\bar L_0$, and normalize $b_\beta=|B_\beta\rangle/z_B(\beta)$ to vacuum coefficient one. The following hold as $\beta\to\infty$:

1. Every sequence has a subsequence with $e^{-aD}b_\beta\to e^{-aD}b$ strongly **for every** $a>0$. This gives simultaneous subsequential convergence of normalized separated bulk correlators at fixed cylinder coordinates, including descendants.
2. Every such $b$ satisfies
$$
(L_n-\bar L_{-n})b=0\qquad(n\in\mathbb Z)
$$
in finite-energy matrix elements. In particular every fixed finite set of gluing defects tends to zero along the full trajectory, not just at selected low-dissipation scales.

[Qian and Yu's revised result](https://github.com/QingyunQian/OpenProblemHunter/blob/0c9026a5a16693f84ac0e973ed98e257f7c0d643/problems/PC-090567-trace-window-bound/README.md) controls thermal trace windows and obtains vacuum gluing under extra comparison and local reconstruction. Kusuki's (27) gives vanishing boundary heat capacity, not itself convergence of bulk states or mode gluing. Here the new exclusion is that **no** thermal subsequence at fixed aspect can retain a nonzero stress mismatch in any bulk circle channel. In particular this rules out escape from compactness of the normalized states after arbitrarily short fixed positive bulk propagation. It does not identify distinct glued states or assert that every formal glued state is a physical boundary.

## From one aspect ratio to every collar

Subtract the constant boundary energy as in Kusuki S1 B; this changes neither $b_\beta$ nor normalized correlators. Equations (S12)–(S13) give $z_B(\beta)\to e^{s_*}>0$ and $Z(u_0\beta,\beta)\le C$ at one fixed $u_0>0$ for sufficiently large $\beta$ (the bulk exponential is constant at fixed ratio). For $0<u<u_0$ put $q=u_0/u$, $L=u\beta$, $\beta'=\beta/q$. At this **same width**, the time-independent strip Hamiltonian gives
$$
Z(L,\beta)=\operatorname{Tr}\big[(e^{-\beta'H_{BB}(L)})^q\big]
\le Z(L,\beta')^q\le C^q ,
$$
where the trace on the left means the trace of the operator power, by the positive eigenvalue sum. Larger ratios are immediate by monotonicity after subtraction of the bulk vacuum energy. Thus for every fixed $u>0$,
$$
\|e^{-\pi uD}b_\beta\|^2=
e^{-\pi cu/6} Z(u\beta,\beta)/z_B(\beta)^2\le C_u .
$$
Applying half the collar first, then using compactness of the remaining heat operator and a diagonal subsequence proves assertion 1. Equivalently the tail above energy $M$ at collar $a$ is bounded in norm by $C_{a/(2\pi)}^{1/2} e^{-aM/2}$. A cut between boundary and insertions pairs such a vector with a fixed bulk Hilbert vector, of finite norm by reflection and sewing. This also applies to reflected pairs of separated bulk insertions; on compact separated configurations the norm bound is locally uniform. No equicontinuity of the boundary couplings is involved.

## Transferring the thermal estimate to the flux

Use dimensionless coordinates $x>0$, $t\bmod 2\pi$ with length unit $h=\beta/(2\pi)$, and rescale bulk fields accordingly. Let $\Theta=h(\theta-\langle\theta\rangle)$ and use dimensionless stress tensors. With $C_\beta$ the physical connected trace covariance, the gradient formula and spectral positivity give, for $0<y\le\beta/2$,
$$
\frac{8y^3}{3\beta}C_\beta(y)\le -\frac{ds}{d\log\beta}\longrightarrow0
$$
by the window argument and Kusuki (27). Hence the reflected squared norm of $\Theta$ tends to zero uniformly for reflected separations bounded away from coincidence in angular units.

Fix a single bulk insertion $O(X,0)$, $X>0$, and a compact time arc avoiding $0$. In the following expectations use the normalized cylinder. Reflection Cauchy–Schwarz gives
$$
\sup_t|\langle\Theta(t)O(X,0)\rangle|\to0 .
$$
Indeed take a reflecting time diameter separating the two times, with both reflected separations bounded below (bisect the shorter arc); the reflected bulk norm is bounded by assertion 1's collar estimate. The same argument gives
$$
\sup_{0<x<X/2,\,t}|\langle T_{\pm}(x,t)O(X,0)\rangle|\le C_{O,X,\mathrm{arc}}
$$
for either chiral stress. For this last estimate one must **not** use a collar shrinking with $x$. Instead the reflected norm involves two stresses of the same chirality: time reflection with adjoint preserves each Hermitian Minkowski light-cone component. Their thermal two-point function is the bulk cylinder one. Indeed common translation in $t$ leaves it invariant; chirality makes the common $x$ derivative a multiple of that derivative, so shift both stresses to infinity and project onto the unique closed-channel vacuum. The shift is justified at each fixed $\beta$ by a positive collar and the circle gap. Scalar Casimir terms cause no difficulty.

Let $F_\beta(x,t)$ denote the correlator with the flux $T_{xt}$ instead of $T_\pm$. For a smooth test $\phi$ supported in the arc, bulk conservation and the preceding uniform bound imply
$$
|\langle F_\beta(x)-F_\beta(0),\phi\rangle|
\le C x\|\phi'\|_1,\qquad 0<x<X/2 .
$$
Indeed integrate $\partial_x T_{xt}=-\partial_t T_{tt}$ from an interior slice and take its lower endpoint to zero. By the boundary Ward identity the pairing at zero is, up to conventions, the pairing of $\partial_t\langle\Theta(t)O(X,0)\rangle$ with $\phi$, hence tends to zero. Passing first to a cluster at fixed $x$, then to $x=0$, proves vanishing on the punctured time circle. The order of these limits is important.

## Removing the puncture and detecting every mode

We detail why an undetected distribution at $t=0$ cannot remain. For a single $O$ the cluster flux has a real analytic trace in $t$ at $x=0$. Write $o_i=\langle0|O(0,0)|i\rangle$ in a joint energy-spin basis with energy $d_i$ and spin $s_i$. The row $(o_i e^{-a d_i})$ is square summable for every $a>0$ by bulk two-point sewing. The cluster $b$ is spin zero by time translation. Dropping the common nonzero normalization of the flux, its mode $n$ at $0<x<X$ has expansion (choose the Fourier sign accordingly)
$$
\sum_{i:s_i=-n} o_i e^{-(X-x)d_i}
\langle i|(L_n-\bar L_{-n})e^{-xD}b\rangle .
$$
The two stress Casimir shifts cancel. For either term the input energy is $d_i+n$ or $d_i-n$, hence lies between zero and $2d_i$ because $|n|=|s_i|\le d_i$. For any $a>0$ each stress matrix entry from $j$ to $i$ is bounded by $C_a e^{a(d_i+d_j)}$: take the bulk stress between collars $a$ on both sides, use its Hilbert–Schmidt norm, and Fourier project in angle. The constant scalar shift for mode zero can be included. Likewise $|b_j|\le C_a e^{a d_j}$ and $|o_i|\le C_a e^{a d_i}$. With $0\le x\le X/2$ the absolute double series, even weighted by $e^{\eta|n|}$, is summable for sufficiently small $a,\eta>0$: its summand is bounded by $C e^{-(X/2-6a-\eta)d_i}$ and $d_i+d_j\le3d_i$, so two positive-temperature bulk traces suffice. This proves the analytic trace assertion without any regularity of a boundary field in the cluster.

Thus vanishing off one point is vanishing everywhere. At $x=0$ each Fourier coefficient is zero for **every** $X>0$. Uniqueness of the discrete Laplace expansion in $X$ separates each energy eigenspace (successively extract the lowest remaining energy). At each energy the rows from bulk local fields including descendants span its dual by the bulk state-operator correspondence: in radial quantization the outgoing vacuum with the reflected insertion at unit radius gives the state translated from the origin, whose projection to its original level is unchanged. Cylinder-to-plane descendant transformations are triangular and invertible, so finite linear combinations suffice. Hence every finite-energy matrix element of the gluing defect vanishes. Since each such entry only uses finite levels, compactness proves assertion 2 for the full family of defects.

The estimates deteriorate as the collar shrinks. Vacuum observations at distance $R$ with $\beta/R\to\infty$ require precisely such shrinking collars. The proof therefore neither replaces the vacuum comparison of the earlier work nor establishes vacuum reconstruction or uniqueness along conformal moduli.
