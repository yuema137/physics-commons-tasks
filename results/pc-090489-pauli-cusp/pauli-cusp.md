# When does the unassisted Pauli capacity saturate the dephasing bound near zero?

**Partial result for [the full Pauli simplex](https://github.com/OpenRSI-Foundation/physics-commons/issues/3647).** Move the largest probability to the identity and the largest remaining one to $X$. Write
$$
p_I=(1+x)/2,\quad p_X=(1-x)/2-e,\quad e=p_Y+p_Z,\qquad
C(x)=1-h_2((1-x)/2).
$$
Consider arbitrary paths with $x\downarrow0$. There is no independence requirement between the bit and phase errors on one use. Uses are memoryless.

**Theorem 1.** For the unrestricted unassisted quantum capacity,
$$
\frac{Q}{C(x)}\longrightarrow1
\quad\Longleftrightarrow\quad e=o(x^2).
$$
In particular in this regime $Q\sim x^2/(2\ln2)$. For $\eta=e/x^2\to0$ the relative deficit is $O(\eta\ln(1/\eta))$ (zero at $e=0$). Conversely, for $0<x\le1/10$,
$$
Q\le C(x)\left(1-\min\{1,e/(2x^2)\}\right). \tag{1}
$$

**Theorem 2.** Put $L=\ln(1/x^2)$ and $e=c x^2/L$ for fixed $c>1/2$. Then the optimized one-use coherent information is zero for all sufficiently small $x$, yet $Q\sim x^2/(2\ln2)$. For the ordinary computational-basis repetition input of length $m$, let $R_m$ be its coherent information per use, without truncating negative values. If $\ln m/L\to\alpha\in[0,1)$ then
$$
\frac{R_m}{C(x)}\longrightarrow 1-2c(1-\alpha).
$$
In particular the **first positive** such length has $\ln m_{\min}/L\to1-1/(2c)$. This length statement is not a converse for arbitrary encoders. The capacity statement is. The split of $e$ can be arbitrary, including $p_Y=p_Z=e/2$ for full rank.

**Comparison.** [Smith and Smolin](https://arxiv.org/abs/quant-ph/0604107), in “Repetition Lengths for Almost Bitflip Channels”, analyze repetition coding near hashing for independent errors and discuss lengths around the inverse phase probability. We instead retain soft information in blocks with $mx^2\to0$, not nearly decoded bits. [The one-use optimum](https://github.com/OpenRSI-Foundation/physics-commons/issues/4332) gives $\max(0,1-H(p))$; [the anticommuting-ball result](https://github.com/OpenRSI-Foundation/physics-commons/issues/5430) does not optimize these commuting repetition checks. [Gaussian threshold results](https://arxiv.org/abs/2612.35474) address positivity, which alone does not give the normalized limiting rate. The two exact hashing regions of [Bhalerao et al., Appendix A](https://arxiv.org/abs/2612.22841) do not cover Theorem 2: total error tends to one half and $e\gg(x+2e)^8$. Thus even where single-letter optimization gives zero, the *full leading term* of the dephasing upper bound survives. We do not determine exact capacity at general fixed probabilities or the full zero boundary.

## Converse

The method of upper bounding by a degradable extension is standard; see also [Zhu, Zhu and Wang, Theorem 10](https://arxiv.org/abs/2303.07228). Their displayed Pauli bound alone tends to $1-2(1/2)=0$ at this endpoint but at $e=0$ gives $x$, rather than the required quadratic scale. Here the split keeps the largest probability fixed, so the nonzero branch already has the correct quadratic capacity.

Use the [two-qubit symmetric extension criterion](https://arxiv.org/abs/1310.3530) in its Pauli form from the proposal: antidegradability holds when $\sqrt{p_I}\le\sqrt{p_X}+\sqrt{p_Y}+\sqrt{p_Z}$. At fixed $x$ and fixed rare-error proportions this holds at $e_*=2x^2$ since
$$
\sqrt{p_I}-\sqrt{(1-x)/2-e_*}
=\frac{x+e_*}{\sqrt{p_I}+\sqrt{(1-x)/2-e_*}}
\le x+2x^2\le\sqrt{e_*}.
$$
The denominator exceeds one on the stated interval. For $e\ge e_*$ up to the actual value, $p_X$ remains at least each rare probability by the ordering at the endpoint. The sum of the three square roots is nondecreasing along this transfer from the largest error (differentiate, or use concavity under equalizing transfers). Thus the channel is antidegradable there.

For $0<e<e_*$ split the channel as the convex combination of the $e=0$ channel and the antidegradable one at $e_*$, weight $e/e_*$ on the latter. To justify the resulting upper bound without assuming convexity of $Q$, extend the antidegradable branch to a self-complementary channel. Indeed, from its dilation degrade the environment isometrically to a second output and a remainder; the two output marginals agree. Give the remainder to one side or the other in an equal coherent superposition with orthogonal branch flags on **both** sides, exchanging the two outputs and the padded remainder registers in the second branch. The resulting isometry is symmetric and either side recovers the original output by discarding extras. The extension is degradable with zero coherent information.

The bit-flip branch is degradable (its environment depends only on the conserved $X$-basis probabilities) with capacity $C(x)$ by covariance and concavity of coherent information for degradable channels. Flag the outer mixture on both receiver and environment as well. It is degradable by branchwise degradation, and the flag entropies cancel, so its single-letter capacity is $(1-e/e_*)C(x)$. Receiver postprocessing gives the original channel. This proves (1) by the standard degradable-channel capacity theorem, including the trivial pure bit-flip case. In particular saturation forces $e/x^2\to0$.

## A soft-information estimate

Write $U_i,V_i$ for the binary bit- and phase-flip indicators ($Y$ flips both). Then $\Pr(U_i=1)=(1-b)/2$ with $b=x+2p_Z$, and $\Pr(V_i=1)=e$. Use the equal mixture of $|0^m\rangle,|1^m\rangle$. The syndrome is the unordered pair $S=\{U^m,\overline{U^m}\}$ and the phase is $W=\bigoplus_i V_i$. With a Bell purification the syndrome, choice of bit pattern within the pair, and phase label orthogonal states; Bob alone has entropy $H(S)+1$. Consequently
$$
mR_m=1-H(U^m|S)-H(W|U^m)=I(B;Y^m)-H(W|U^m), \tag{2}
$$
where $B$ is a fair independent bit and $Y_i=B\oplus U_i$. Indeed $H(Y^m)=1+H(S)$. Positive $R_m$ is achievable without assistance by the quantum coding theorem applied to fixed blocks, with outer block count tending to infinity at each fixed channel.

Let $D_m$ be the relative entropy in bits of $Y^m$ from uniform. Then
$$
I(B;Y^m)=mC(b)-D_m,\qquad
0\le D_m\le\log_2\frac{(1+b^2)^m+(1-b^2)^m}{2}
\le\frac{(mb^2)^2}{2\ln2}.
$$
The middle bound is Jensen applied to the likelihood ratio under its own law: the uniform second moment of the average of the two product likelihood ratios is the displayed binomial average. The last step uses $\ln\cosh z\le z^2/2$. Also $D_1=0$.

For $me\to0$, $e>0$, and $b\to0$, uniformly in the split of the rare errors,
$$
H(W|U^m)=(1+o(1))me\log_2(1/(me)).
$$
The upper bound is $h_2(me)$ for $me\le1/2$. For the lower bound every conditional odd probability $q(U^m)$ is at most $3me$ by the union bound since each bit value has probability at least $1/3$ eventually. Its average is $(1-(1-2e)^m)/2=me(1+O(me))$. Use $h_2(q)\ge q\log_2(1/(3me))$.

## Matching limits

If $0<\eta=e/x^2\to0$, take $m=\lceil\eta/x^2\rceil$. When $m\ge2$, $mx^2\le2\eta$, $b/x\to1$ and $D_m/m=O(x^2\eta)$; when $m=1$ this loss vanishes. In both cases $\eta^2\le me\le\eta^2+e=o(1)$, so $h_2(me)/m=O(e\ln(1/\eta))$. Since $C(b)\ge C(x)$, (2) proves Theorem 1.

For Theorem 2, $1-H(p)=C(b)-H(V_1|U_1)$, which divided by $C(x)$ tends to $1-2c<0$. For the lengths in the statement, $mx^2\to0$, $D_m/m=o(x^2)$ and $\ln(1/(me))=(1-\alpha+o(1))L$. Substitution proves the claimed limit. For any exponent strictly between $1-1/(2c)$ and one, rounding $\exp(\alpha L)$ gives a positive witness eventually. A smaller limiting exponent for the first positive length along any subsequence would contradict the negative limit in (2), passing to a convergent subsequence of exponents. Finally $m=\lceil c/(Lx^2)\rceil$ from Theorem 1 attains the leading capacity, even though $me\to0$ and the inner block by itself carries vanishing information.
