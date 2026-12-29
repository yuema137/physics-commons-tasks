# The square-root feedback law for antisymmetric qutrit distillation

**Partial result.** Use the state $\alpha=(I-F)/6$, target of $m$ Bell pairs and unconditional trace-distance criterion of [the problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/4155). Charge only Alice-to-Bob bits, with the public binary tree convention of [the joint-compression converse](https://github.com/OpenRSI-Foundation/physics-commons/issues/5887); Bob-to-Alice communication is free. No shared entanglement is supplied. All bit caps are worst case. The roles can be reversed.

For every integer sequence $b\to\infty$, $b\le n$, the achievable output size with $b$ bits through the **end** of the protocol is of order
$$
                         \sqrt{nb}.
$$
Specifically a universal positive constant times this quantity (rounded down) is achievable with vanishing error; above a sufficiently large universal multiple the Bell overlap tends to zero for arbitrary protocols. Equivalently, for $\sqrt n\ll m=o(n)$ the necessary and sufficient order of the directional communication is $m^2/n$ bits. No restrictions on local memory, filters, or number of rounds enter this converse.

There is also an intermediate version. Fix $0<R<1$, $k=\lfloor Rn\rfloor$. Require a cut with Bob's cumulative Kraus rank at most $2^k$ on every refined path and at most $b$ incoming bits so far, with unlimited two-way LOCC afterwards. The achievable **excess** over $k/2$ has order $\sqrt{nb}$, with constants allowed to depend on $R$. In particular the small positive feedback-rate gain over $R/2$ has order $\sqrt{b/n}$ in ebits per input. This does not assert such a gain at $R=1$.

## What was missing

The [prior bound, Eq. (1) and Section 4](https://github.com/JD-AI-Research-Labs/physics-commons-pc90578/blob/7e65be3a6e2d2591cd5c4b26bde9cd1e60bccf2d/proof.md) already gives both upper estimates. Indeed, writing $g=2m-k$ (use $k=m$ at output), $L=\log_2(12e)$, it bounds the overlap for $g>0$ by
$$
2^{b+1}\left(\sqrt{12}\,2^{-g/4}
+\exp[-g^2/(256nL^2)]+\sqrt6\,2^{-g/16}\right).
$$
For $g\ge C\sqrt{nb}$ take $C> \max(16,16L\sqrt{\ln 2})$ and use $\sqrt{nb}\ge b$. Each term vanishes. For the inverse statement, even if $b$ stays bounded, $g=m\gg\sqrt n$ makes this bound vanish when $b\le c m^2/n$ for sufficiently small fixed $c$ and $m=o(n)$. Conversely take $b=\lceil C' m^2/n\rceil$ for sufficiently large fixed $C'$ in the construction below and discard surplus pairs.

The prior achievability uses $k$ trials and reports individual successes after the cut, yielding first-order rate $R/2$. At output, individually reporting $b$ trials only gives order $b$. Neither this nor the factored-filter upper bounds [here](https://github.com/OpenRSI-Foundation/physics-commons/issues/4842) and [here](https://github.com/OpenRSI-Foundation/physics-commons/issues/5350) shows whether the square-root scale is attainable. For instance $\lfloor\sqrt n\rfloor$ bits suffice for order $n^{3/4}$ Bell pairs, not just order $\sqrt n$. The new ingredient is pooling the slight success biases selected with single bits **before** correcting the unreported erasures.

## Selecting blocks

Bob performs the matched-plane instrument of the proposal on every input, sending the plane labels. Alice tests membership in each announced plane. After local basis changes each success gives a Bell pair, each failure gives Bob a maximally mixed qubit with an erasure flag at Alice. Indeed of the three equiprobable antisymmetric coordinate pairs, the in-plane one survives Bob's projection with certainty and the other two with probability one half each, leaving orthogonal Bob coordinates and the same outside Alice coordinate. The common Kraus factor cancels on conditioning. Thus the flags are independent fair trials; conditional on the flags the surviving pairs are perfect and the failed positions are independent replacements.

To retain $k$ positions let $h=\min(k,n-k)$, $t=\min(b,h)$ and $\ell=\lfloor h/t\rfloor$ (we use only $h>0$, $b>0$). Make $t$ disjoint blocks of two halves of $\ell$ trials each. Alice sends one bit per block selecting the half with more successes, breaking ties to the left. Retain these halves and $k-t\ell$ fixed positions outside the blocks; there is room since $t\ell\le n-k$. Discard all other qubits. Conditional on the full flags the retained state still has the stated product form.

Let $S$ count retained successes. For independent half counts $X,Y$ the advantage in expectation per block is
$$
\mathbb E\max(X,Y)-\ell/2
=\tfrac12\mathbb E|X-Y|
=\tfrac{\ell}{2}{2\ell\choose\ell}4^{-\ell}\ge\sqrt\ell/4 .
$$
Indeed $X+\ell-Y$ is binomial with $2\ell$ fair trials; sum the positive deviations using $(j-\ell){2\ell\choose j}=\ell[{2\ell-1\choose j-1}-{2\ell-1\choose j}]$ and double. The central probability is at least $1/(2\sqrt\ell)$ by induction since its successive ratio $(2\ell+1)/(2\ell+2)$ is at least $\sqrt{\ell/(\ell+1)}$.

Changing one flag alters $S$ by at most one, even if the selected half changes. Bounded differences therefore gives
$$
\Pr[S<k/2+A]\le \exp(-2A^2/n),\qquad A=t\sqrt\ell/8 .
$$
Here $\mathbb E S\ge k/2+2A$ and $A^2\ge th/128$. For fixed interior $R$, $h=\Theta_R(n)$, $t=\Theta_R(b)$, so the error vanishes. At this cut Bob has only $k$ qubits, with all other local systems discarded or classical. Alice can now report the flags and the parties retain $\lfloor k/2+A\rfloor$ successes, preparing a fixed output on shortage. This proves the intermediate assertion.

## Output without reporting the retained flags

Take $k=\lfloor n/2\rfloor$ and $m=\lfloor A\rfloor$. Alice sends **nothing further**. We give the erasure-correction argument explicitly because the retained flags are neither independent nor identically distributed. For the ordinary independent erasure channel see [Bennett, DiVincenzo and Smolin](https://arxiv.org/abs/quant-ph/9701015).

For analysis let Alice fill erased positions with maximally mixed qubits. For a fixed erased set $E$ of size $q=k-S$, this is exactly $k$ Bell pairs with all qubits in $E$ on Alice's side completely depolarized. The latter channel is a uniform mixture of Paulis supported in $E$. Bob measures the conjugate of a random $[[k,m]]$ stabilizer's commuting generators on his halves and announces his syndrome. Equivalently choose a uniform Clifford conjugate of the code fixing the first $k-m$ qubits to zero, and measure the conjugates on Bob of the resulting checks. Before Alice's noise, each syndrome projects the Bell state onto a maximally entangled state of dimension $2^m$ between the corresponding code sector and its complex conjugate, by the transpose identity for Bell pairs. Alice's noise commutes with Bob's measurement.

For fixed $E$, if no nonidentity Pauli modulo phase supported in $E$ commutes with all checks, distinct errors there have distinct syndrome shifts: otherwise their quotient would commute. Alice measures her checks, subtracts Bob's announced syndrome and uses $E$ to correct the unique error. Both decode the announced sector in conjugate bases. No information about $E$ is required at Bob. On an uncorrectable set Alice may output a fixed local state; Bob still uses his normal decoder.

By Clifford transitivity on nonidentity Paulis, any given one commutes with all checks with probability
$$
\frac{2^{k+m}-1}{2^{2k}-1}\le 2^{m-k},
$$
since the reference checks exclude an $X$ component at each of $k-m$ positions. A union bound gives failure probability at most $2^{2q+m-k}$ over the code, pointwise in $E$. On $S\ge k/2+A$ this is at most $2^{-A}$. Averaging over flags fixes one code in advance with total failure probability at most
$$
                  \exp(-2A^2/n)+2^{-A}.
$$
This bounds unconditional half trace distance by convexity, with no postselection. Since $A=\Theta(\sqrt{nb})$ and $b\to\infty$, the output claim follows.

The protocol remains within the one-sided plane-filter class. It neither improves the unrestricted interval $[1/2,\log_2(5/3)]$ nor identifies the optimal leading feedback constant. It establishes that the directional communication obstruction for the original state has the correct order even allowing general two-way collective competitors.
