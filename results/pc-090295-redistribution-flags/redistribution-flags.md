# Two cuts and a common auxiliary spectrum in quantum redistribution

Partial result for [PC-90295](https://github.com/OpenRSI-Foundation/physics-commons/issues/2868). Logs are binary. We use only Bell pairs, local operations and one quantum message, with no free classical channel. Fidelity below is root fidelity on the designated output.

## Sources and answer

Take arbitrary finite laws \(p(y,x),r(z|y,x),s(k|y,x)\). In local orthonormal bases take the pure state
\[
 \sum_{y,x,z,k}\sqrt{p(y,x)r(z|y,x)s(k|y,x)}
 |y,x,k\rangle_A |y\rangle_B |x,z,k\rangle_C |y,x,z\rangle_R .
\]
Thus Bob has a coherent flag, a second flag must be copied to him, a quantum payload entangled with the reference must move, and Alice must share a conditional pure state with Bob. Any alphabet may be trivial. Zero probabilities are omitted. Directly, \(S(BC)=H(Y,X,Z,K), S(BR)=H(Y,X,Z), S(B)=H(Y), S(BCR)=H(Y,X,K)\). Hence half the conditional mutual information is
\(a=H(Z|YX)+H(X|Y)/2\).

Under the displayed classical law set
\[
 T=-\tfrac12\log p(X|Y),\quad W=-\log r(Z|Y,X),\quad J=-\log s(K|Y,X),
 \quad d=E(T+J).
\]
Let \((V,U)\) be centered Gaussian with covariance of
\((W+T,E[J|Y,X]+T)\), and \(G\) independent centered Gaussian of variance \(E\,\mathrm{Var}(J|Y,X)\). Allow singular laws and point masses. Define
\[
 H(c)=\sup_{\mu} E_{V,U}\sqrt{\Pr_{G,L}\{V+|U+G+L|\le c\}},\qquad L\sim\mu
\]
with independent \(L\) of arbitrary probability law on the line. Then
\[
 q_n^\varepsilon=na+\sqrt n\,\inf\{c:H(c)\ge\sqrt{1-\varepsilon^2}\}+o(\sqrt n).
\]
In particular the square root is **inside** the average over reference fluctuations, and the same shift distribution must work for every reference branch.

The [Datta–Hsieh–Oppenheim bound](https://arxiv.org/abs/1409.4352) gives achievability, not a matching general converse. [Zhang and Cui](https://github.com/DelicateNorman/pc-90295/blob/403eb5d6515233b73cc9349870cd336b22887f5d/submission/proof.md) solve the decoupled-reference case; we use their interval-coloring idea for dilution. [Abdelhadi and Renes](https://arxiv.org/abs/1905.08268) treat ordinary quantum compression, without the simultaneous conditional entanglement task. The new step is matching two different reference groupings with a single discarded spectrum at positive communication rate. We do not solve arbitrary pure sources.

## Finite-block sandwich

Use strings throughout. Fix \(y\), the conditional type of \(x\) given \(y\), and the conditional type of \(z\) given \(y,x\). Call this a block. Write \(N\) for the number of possible \(x\)'s and \(Z_0\) for the number of possible \(z\)'s per \(x\) in it. Both choices are uniform within the block. The conditional Schmidt probabilities \(s_k\) (products for the string) are identical up to permutation across its \(x\)'s. Put \(t=\frac12\log N,\ w=\log Z_0\).

For \(e\) initial Bell pairs, \(D=2^e\), and any finite probability vector \(\lambda\), define
\[
 f_n(b;e,\lambda)=E_{\rm block}\sqrt{\Pr_{k,j}
 \{w+t+|-\log(s_k\lambda_j)+t-e|\le b\}},
\]
sampling independently from \(s,\lambda\) in each block. We show:

* Any \(q\)-qubit protocol achieves at most \(f_n(q+h;e,\lambda)+2\,2^{-h/2}\) for some common \(\lambda\), for every \(h>0\).
* For \(e\ge\lceil n\log|\mathcal X|/2\rceil\), root fidelity at least \(f_n(b;e,\lambda)-1/(n+2)\) is attainable with at most \(b+O(\log(n+2))\) qubits for \(b\ge0\), uniformly in the auxiliary dimensions.

**Converse.** Purify both local maps, retaining all environments. Projecting onto the pure designated target gives an environment vector whose norm is fidelity. Normalize it to obtain a single bipartite junk state with Schmidt probabilities \(\lambda\) (zero fidelity is trivial). Overlap with target times this state splits as a probability-weighted sum of normalized block overlaps because the reference labels are orthogonal and untouched. No measurement of the reference is made.

Write \(M=2^q,\ v=s_k\lambda_j\). The good event in the first bound is exactly
\[
 NZ_0/(DM\,2^h)\le v\le M\,2^h/(DZ_0).
\]
Its target component contributes at most its norm, the square root in \(f_n\).

For the small-\(v\) tail put the reference on Alice's side. Within a normalized block Bob starts with Schmidt rank \(D\), so ends with rank at most \(DM\). The projected target times junk has squared Schmidt coefficients \(v/(NZ_0)\), since the reference distinguishes every \(x,z\) and the \(k,j\) are Schmidt indices. Below the lower endpoint each is less than \(2^{-h}/(DM)\); projection onto the actual Bob support bounds the overlap by \(2^{-h/2}\).

For the large-\(v\) tail (excluding any already counted), first split the overlap further by \(x\) using the reference. Now put the reference on Bob's side. For fixed \(x\) the input is flat of Schmidt rank \(DZ_0\); the local \(k\) state initially lies entirely with Alice. After sending the message Alice's largest squared Schmidt coefficient is at most \(M/(DZ_0)\), by partial trace of the encoded Alice-plus-message marginal. The target on this cut has squared Schmidt coefficients \(v\), since the \(z\) entanglement is now internal to Bob's side. Above the upper endpoint its rank is at most \(DZ_0/(M2^h)\). Projecting the actual state onto this Alice support gives the other \(2^{-h/2}\) bound, also after averaging. The cut assignments only bound overlaps; no access to \(R\) is required.

**Coding.** Send the two conditional types coherently using \(O(\log(n+2))\) qubits. Bob already knows \(y\). Send the enumerated \(z\) index in \(\lceil w\rceil\) qubits, and copy the enumerated \(x\) index by coherent dense coding with \(m=\lceil t\rceil\) Bell pairs and \(m\) qubits (controlled Pauli encoding and inverse Bell basis transform). Alice retains \(x\). The original conditional \(k\)-pair is entirely local and can be unprepared controlled by \(y,x\). These are reversible basis changes on the source subspace: Alice retains no \(z\) or type record, and Bob can erase the types from \(y,x,z\) after decoding. The message fields can be padded to a single fixed size according to the types. The encoder needs no result of decoding.

There remain \(D'=2^{e-m}\) flat Schmidt terms. Prepare the normalized restriction of the desired \(k,j\) pair to the good event at threshold \(b\). If nonempty of mass \(P\), its probabilities are \(v/P\). For every retained term,
\[
 |-\log v-\log D'|\le b-w-t+1 .
\]
To control the normalization cost we omit blocks with tiny \(P\).

Partition the unit interval into \(D'\) equal intervals and separately into intervals of lengths \(v/P\). If \(P\ge(n+2)^{-2}\), every ratio of lengths across partitions lies between \(2^{-u}\) and \(2^u\) for \(u=b-w-t+1+2\log(n+2)\). The positive intersections form a bipartite graph of degree at most \(2^u+2\) (at most two boundary pieces); greedy edge coloring uses at most twice this many colors. From input index \(i\) Alice creates a superposition of output indices and edge colors with amplitudes \(\sqrt{D'\,\ell}\) for intersection lengths \(\ell\), sending the color. Distinct colors at each output ensure an isometry. Bob maps the normalized superposition of his \(i\) and color for each output to that output with blank workspace: these vectors are orthogonal by distinct colors at each input. This yields exactly the normalized restriction, with overlap \(\sqrt P\). Both sides control the construction by the same labels and leave no record beyond the target and junk. The total fits \(b+O(\log(n+2))\). For empty or omitted blocks use an orthogonal local failure flag and send padding. Thus the coding bound holds with an additive loss at most \(1/(n+2)\) in fidelity, which suffices below.

## Gaussian passage

Set \(V_n=(w+t-na)/\sqrt n,\ U_n=(t+\sum_i E[J|y_i,x_i]-nd)/\sqrt n\) and \(G_n=(\sum_i J_i-\sum_i E[J|y_i,x_i])/\sqrt n\). The log type sizes differ from their corresponding string surprisals by \(o_P(\sqrt n)\): the difference is the surprisal of the conditional type given its conditioning string, with expectation at most the log of a polynomial. Hence \((V_n,U_n)\Rightarrow(V,U)\) by the multivariate CLT. Conditional on any sequence of blocks with empirical \(YX\) frequencies tending to the true ones, \(G_n\Rightarrow G\) by the bounded independent summand CLT, or by zero variance. Its law depends only on those frequencies.

The remaining independent shift is \(L_n=(-\log\lambda_j-e+nd)/\sqrt n\). For the upper bound extract a weakly convergent subsequence of its laws on the compact extended line. Jointly couple the outer pair and empirical frequencies to converge almost surely by Skorokhod representation. For each such realization the inner product laws of \(G_n,L_n\) converge weakly. The closed event at limiting threshold \(c\) bounds the limsup of conditional probabilities whenever the scaled thresholds tend to \(c\) (first enlarge by any positive margin); infinite shifts cannot contribute since the other coordinates are finite. Reverse Fatou after square roots gives at most \(H(c)\), moving escaped mass to zero. Take \(h=\log(n+2)\).

Conversely every finite atomic shift law with masses \(p_i\) at \(l_i\) is realizable asymptotically: choose \(e\) linear with slope greater than both \(d\) and \(\log|\mathcal X|/2\), and split mass \(p_i\) equally among \(\lceil p_i 2^{e-nd+\sqrt n l_i}\rceil\) terms. General laws follow by finite weak approximation and a diagonal choice. The same coupling with the open event and Fatou gives liminf fidelity at least the value for a closed threshold \(c\) when coding at any strictly larger scaled threshold. Logarithmic overhead and the omitted-block loss vanish on the relevant scales.

For clarity the threshold inversion does not require continuous Gaussian densities. A maximizer exists by compactification as above. Unless \(V=U=G=0\) almost surely, for each fixed finite shift \(l\) the continuous function \(V+|U+G+l|\) has connected image on the Gaussian support and is unbounded above there (consider both signs along a nonzero direction in \((V,U+G)\)). Whenever it has positive probability at or below \(c\), every interval \((c,c')\), \(c'>c\), has positive probability. Integrating for a maximizer shows strict increase whenever \(H(c)>0\). Also \(H(c)\le\sqrt{\Pr(V\le c)}\) and \(H(c)\to1\) at positive infinity by choosing zero shift. In the all-zero case \(H\) is the unit step at zero. Thus below the stated infimum the converse excludes the tolerance, and above it a strictly smaller coding threshold already has strict fidelity slack. This proves the expansion, including singular cases.

## A positive-rate distinction

Let \(X\) be constant, \(Z\) uniform on two letters, and \(Y\) fair. Let \(K\) be deterministic for one flag and uniform on four letters for the other. Then \(a=1,V=G=0,U\) is standard normal. At every finite \(c>0\) the optimal single shift gives \(2\Phi(c)-1\), where \(\Phi\) is the standard normal CDF. A mixture placing mass \(1-\delta\) at zero and \(\delta\) at \(3c\) gives
\[
 \sqrt{1-\delta}\,[2\Phi(c)-1]+\sqrt\delta\,[\Phi(4c)-\Phi(2c)],
\]
strictly larger for small positive \(\delta\). This also beats the single-shift cost strictly at the prescribed tolerance by continuity of this two-atom expression locally with the shifts held fixed. The optimal coefficient is positive since Jensen gives \(H(c)\le\sqrt{2\Phi(c)-1}\) for \(c\ge0\). Thus even with a flat quantum payload and known coherent side flag, restricting the discarded purification to flat Schmidt spectrum changes the second-order optimization. The comparison concerns the auxiliary state in the overlap, not a requirement that physical discarded registers be pure.
