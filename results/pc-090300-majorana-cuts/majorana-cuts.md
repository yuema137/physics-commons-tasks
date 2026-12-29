# Near-quadratic copy cost across intermittent quantum bottlenecks

For [PC-90300](https://github.com/OpenRSI-Foundation/physics-commons/issues/2887), take any fixed partition of the $N$ rounds into blocks of length at most $b$. Keep the full $K=n^3$ allowance inside every block. Let $r_i$ be the **expected rank** of the conditional incoming register at block $i$ on the maximally mixed source, conditioned on the classical history (expectation over that same history). A final measurement can be included in the last block. Then, with absolute constants,
$$
1\ \lesssim\ 2^b\,N b\,\frac{(1+\log n)^2}{n^2}
 + (5/3)^b\,\frac{\sum_i(r_i-1)}{M},
\qquad M=[n(2n-1)]^2 .
$$
In particular, if the mean cut rank is at most $n^2$, any $b=o(\log n)$ forces $N\ge n^{2-o(1)}$; constant $b$ gives $\Omega(n^2/\log^2 n)$. No reset to a known state, fixed measurement basis, source support condition, or restriction on adaptive instruments is required. For example one can retain an arbitrary $n^2$-dimensional quantum backbone forever and expand to $n^3$ between cuts. For $b=\lfloor\sqrt{\log n}\rfloor$ the fraction of rounds with an imposed bottleneck can vanish.

There is also an unconditional necessary condition: for any fixed $0<\delta<1$, a protocol with $N\le n^{2-\delta}$ must have average expected rank $\Omega(n^{2+\delta})$ over the incoming registers (apply the inequality with $b=1$). More strongly, it cannot even have a regularly spaced subsequence at spacing $o(\log n)$ with mean rank $n^2$ or less, counting the initial cut and including the final short block.

**Comparison.** [Tao–Shen, Eq. (118)](https://arxiv.org/abs/2611.05792v1) charges a native term of order $K/M$ at every round, giving only $\Omega(n)$ at $n^3$ even if only alternate rounds use this dimension. [Quantum Memory Fano, Theorem 2.8](https://arxiv.org/abs/2612.21355v1) proves the sharp logarithmically enhanced bound up to $O(\sqrt n)$ dimension. The [Clifford](https://github.com/OpenRSI-Foundation/physics-commons/issues/3180), [Gaussian](https://github.com/OpenRSI-Foundation/physics-commons/issues/3183) and [sparse conjugation](https://github.com/OpenRSI-Foundation/physics-commons/issues/4674) results restrict source rows. Here even completely unrestricted measurements can occur on every round. The gain over simply grouping copies is essential: a collective measurement on a two-copy block can Bell-measure the entire source, which is not available to a sequential block. We use the sequential structure for the symmetric response but charge native directions only at the cuts. The result does not establish $\Omega(n^2)$ for unrestricted persistent memory.

## Proof

Use the null $\tau=I/D$ and alternatives $\rho_g=(I+\theta C_g)/D$ with $\theta=1/3$. Testing whether the maximum estimate exceeds $1/6$ gives gap at least $1/3$ against each alternative. The $C_g$ are traceless and orthonormal in normalized trace. Pad shorter runs by ignoring copies.

At any history the null register support contains the support under each alternative: domination of the past input states by a finite multiple of the null survives every classical-quantum channel, also almost everywhere for general outcome spaces. Restrict the block input to this null support of dimension $r$. Write $l\le b$ for the block length and $\mathcal N_g,\mathcal N_0$ for the two channels from this input to the full block transcript and outgoing register. For any fixed pure input $u$, denote the null output by $\sigma$, and the output change by $\delta_g$. Define the squared response
$$
J_\sigma(\delta)=\sup_{X=X^\dagger}
\frac{(\operatorname{Tr}\delta X)^2}{\operatorname{Tr}\sigma X^2},
$$
omitting zero denominators. All tests respect the classical record. It contracts under channels by the Schwarz inequality for the adjoint. For traceless changes the denominator can equivalently be centered by subtracting the squared mean.

### Sequential block response

Use the one-copy positive profile $\zeta(K)$ of [Tao–Shen, Definition 2.1](https://arxiv.org/abs/2611.05792v1) with uniform weights. Their Lemma 6.3, specifically (36)–(41), gives average squared response at most $\theta^2\zeta(K)$ for a single changed copy with fixed pure incoming register and output dimension at most $K$ per record. It holds for mixed input independent of $g$ too: reveal an input pure-state decomposition, then forget the label. Section 9, Eqs. (108)–(110), gives $\zeta(n^3)=O((1+\log n)^2/n^2)$: use moment order $p=\lceil 3\log n\rceil+2$ in the bound $(K\widehat H_p(4n))^{2/p}/(24M)$ with $\widehat H_p(4n)\le [4(1+e)pn]^p$.

Telescope the output by changing copies **from last to first**. At position $j$ the prefix is null, independent of $g$. The suffix is an arbitrary channel depending on $g$, applied equally to the two outputs at that position. Thus the change $\Delta_{jg}$ has average squared response at most $\theta^2\zeta(K)$ relative to the output with only the suffix changed. This reference is bounded above by $(1+\theta)^{l-j}\sigma$ by input domination. The variational formula and Cauchy-Schwarz on the $l$ changes give
$$
\frac1M\sum_g J_\sigma(\delta_g)
\le l^2(1+\theta)^{l-1}\theta^2\zeta(K).
$$
This step would fail for an unrestricted joint block POVM, because the system after the changed copy need not fit in $K$.

### Native directions only at the input cut

We detail the block version of the variance argument of [Tao–Shen, Lemmas 6.1–6.4](https://arxiv.org/abs/2611.05792v1). The centered block perturbations
$$G_g=(I+\theta C_g)^{\otimes l}-I$$
are mutually orthogonal in normalized trace and have squared norm $v=(1+\theta^2)^l-1$. Their shifted versions are bounded below by $mI$, $m=(1-\theta)^l$. Both facts follow by tensor multiplication.

In a null Stinespring isometry $V$ purify the maximally mixed block, keeping the purifying register inaccessible. Write $\widehat X$ for an output test on the dilation, $w=Vu$, and $R_g=I+G_g^T$ acting on the purifier. Then $V^\dagger R_g V=I$, $R_g$ commutes with all lifted tests, and $\mathcal N_g^*(X)=V^\dagger R_g\widehat X V$. On the real Hilbert space of centered test vectors $\widehat Xw$ (take the closure with real inner product), let $F$ be projection into $V(u^\perp)$, of real rank at most $2r-2$. Let $c_g$ represent the response functional $\operatorname{Tr}\delta_g X$ there. It is the projection of $(R_g-I)w$, so $\|c_g\|^2=J_\sigma(\delta_g)$. Those unprojected vectors are orthogonal of squared norm $v$ and orthogonal to the range of $V$. Thus Bessel's inequality gives
$$
C=M^{-1}\sum_g |c_g\rangle\langle c_g|\preceq(v/M)\Delta,\qquad
\Delta=I-F^\dagger F .
$$
In particular $|\operatorname{Tr}\delta_g X|^2\le b_g\|(I-VV^\dagger)\widehat Xw\|^2$ even for uncentered tests, where $b_g=\langle c_g,\Delta^+c_g\rangle$. Diagonalizing the finite-rank $F^\dagger F$, each eigenvalue $t\in(0,1)$ adds at most $t v/M$ to $\operatorname{Tr}C$ in the average of $b_g$, and $t=1$ carries no response. Hence
$$
\frac1M\sum_g b_g\le l^2(1+\theta)^{l-1}\theta^2\zeta(K)+(2r-2)v/M.
$$

For completeness let $0\le H_g\le I$ be any outgoing test, $T=I-H_g/8$, $X=T^{-1}$, $f(H)=8((I-H/8)^{-1}-I)$. With $y=(V^\dagger R_g\widehat T V)^{-1}u$, expansion of the square gives
$$
\frac{\langle u,f(\mathcal N_g^*H_g)u\rangle-\operatorname{Tr}\sigma f(H_g)}8
=\operatorname{Tr}\delta_g X-
\| (R_g\widehat T)^{1/2}(\widehat Xw-Vy)\|^2 .
$$
The loss is at least $(7m/8)\|(I-VV^\dagger)\widehat Xw\|^2$. Completing the square bounds the drift by $O(b_g/m)$. This estimate averages over labels for any common input, by decomposing a mixed null register into pure states. All arguments with general records use bounded measurable tests, Hilbert space closures and the same Stinespring representation; the single-copy Kraus bound integrates with respect to a dominating outcome measure as in Tao–Shen.

Pull the final test backwards separately through each alternative channel, evaluating $f$ along the null histories. At each cut compress the incoming test to the conditional null support **before** applying $f$, and use that same compressed test as the previous block's outgoing test. This preserves alternative expectations by support containment. The unscaled drifts telescope: the initial expectation is at least the alternative acceptance probability since $f(H)\succeq H$, while the terminal expectation exceeds the null acceptance probability by at most $1/7$. Thus total average drift is at least $1/3-1/7$. Summing the bounds uses $\sum l^2\le Nb$ and the null expected ranks. Since $(1+\theta)/(1-\theta)=2$ and $(1+\theta^2)/(1-\theta)=5/3$, this proves the asserted estimate.
