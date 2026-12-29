# A two-path insertion bound for locally free bridges

Use the group, positive weights, word distance and length \(2m\) bridge of
[PC-90266](https://github.com/OpenRSI-Foundation/physics-commons/issues/2588).
Write \(P\) for the symmetric walk operator, \(\rho=\|P\|\),
\(q_j(x)=\rho^{-j}p_j(x)\), \(a_j=q_{2j}(e)=\|q_j\|_2^2\) and
\(D_k=|X_k|\). Constants may depend on the fixed width and weights.

**Result.** At every fixed width \(n\ge4\) and all the stated weights,
\[
 a_m\le C m^{-3/2}.                                                   \tag{1}
\]
More specifically, for every sufficiently large \(m\) and every
\(m/2\le k\le3m/2\),
\[
 \mathbb E_m D_k\ \ge\ c\sum_{j=0}^{\lfloor m/8\rfloor}(j+1)a_j
 \ \ge\ c' m^2 a_m.                                                   \tag{2}
\]
Putting \(B_m=m^{3/2}a_m\), we obtain the pointwise comparison
\[
 c B_m^2\le \frac{\mathbb E_m R_m^2}{2m}
 \le C(1+\log^+(1/B_m)).                                             \tag{3}
\]
Thus even along a subsequence, returns of order at least
\(\rho^{2m}m^{-3/2}\) force diffusive squared gyration, with no local
limit asymptotic or doubling assumption. Sublinear squared gyration
along any subsequence requires \(B_m\to0\) there. Unconditionally, with
\(d=\lceil n/2\rceil\),
\[
 \mathbb E_m R_m^2\ge c(m/\log m)^{1/d}.                              \tag{4}
\]

The [proposal's escape estimate](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/e245dbb0419660cfed5ad6534f5348e39971374b/braidwalk/escape.md)
used \(a_m=O(1/m)\) and gave exponent \(2/(3d)\).
[The four-generator solution](https://github.com/DelicateNorman/pc-90266/blob/83a78c9d986ee2f047d11af954d298f9bdf958c6/submission/proof.md)
proves a positive limit and precise returns for \(n=4\). In particular
the power in (1) cannot be improved across the class. For equal weights
(1) is the return bound in [Tang, Conjecture 1.1](https://arxiv.org/abs/2106.03174)
for these Cayley graphs. The new input is (2), not a local limit theorem.
We do not establish a matching lower return bound in general, exclude
subdiffusion when \(B_m\to0\), or prove convergence at the remaining widths.

## A bounded-multiplicity join

Recall the [reduced trace normal form](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/e245dbb0419660cfed5ad6534f5348e39971374b/braidwalk/traces.md):
cancel inverse letters separated only by letters independent of their
index (index difference at least two). The reduced word is unique up to
adjacent independent swaps. Indeed disjoint eligible cancellations
preserve one another, and overlapping ones leave the same letter up to
swaps; termination gives confluence. The order of dependent occurrences
is preserved by swaps.

Given reduced elements \(x,y\), insert a word \(h\) of length \(b=2n-1\)
with indices
\[
 1,2,\ldots,n-1,n,n-1,\ldots,2,1.
\]
Use positive signs except at the two ends. At the left choose the sign
to prevent cancellation with \(x\), and similarly at the right with
\(y\), breaking ties positively. Only one sign can be forbidden on
each side since occurrences of index one are ordered. Every subsequent
letter on the way in from either end is shielded from that side by its
preceding dependent neighbor. Repeated indices inside the chain are
separated by a dependent letter and the chain contains every index.
Hence \(z=xhy\) is reduced as written.

Every occurrence in \(x\) precedes the peak \(n\) in the trace order:
it precedes the same index on the ascent, including the peak itself
for index \(n\). Likewise all of \(y\) follows the peak. The chain is
totally ordered. Thus in **any** reduced representative of \(z\) the
peak has position \(|x|+n\). Given \(z\), the peak position and the
two signs, split immediately before and after that occurrence. The
prefix represents \(x\) times the ascending part before the peak;
the suffix represents the descending part after the peak times \(y\).
Removing those parts by group multiplication recovers \(x,y\), even
though their letters may interleave with the chain. There are at most
\(4|z|\) possible pairs.

## First arrivals and a fixed time budget

Weight a path of length \(i\) by its walk probability times \(\rho^{-i}\).
Write \(f_i(x)\) for the total such weight of paths first hitting \(x\)
at time \(i\), including \(f_0(e)=1\). Put \(Z=\sum_j q_j(e)<\infty\).
For clarity, finiteness is the return argument in the proposal cited
above: \(\rho<1\) by splitting off a positive multiple of the simple
walk on the free pair \(g_1,g_2\) (tree norm \(\sqrt3/2\)).
For \(0<t<1/\rho\) let \(Z_t=\sum t^jp_j(e)\) and let \(h_s\) be
the weighted first-hit series to a neighbor \(s\). Reversal gives the
same series back by symmetry of the Green kernel and constant diagonal.
Loops at the identity avoiding \(s\) have weight \(Z_t(1-h_s^2)\)
by splitting at the first visit to \(s\). Bracketing these loops by
steps from and back to \(s\) gives first returns there, so
\(t^2p_1(s)^2 Z_t(1-h_s^2)\le1\). Divergence would force all \(h_s\to1\),
contradicting \(t\sum_s p_1(s)h_s=1-1/Z_t\) at the limit.

Take \(r=\lfloor m/4\rfloor\) and \(m\) large enough that \(r+b\le m/2\).
Represent a closed path cut at \(k\) by two paths from \(e\) to the
same \(z\), of lengths \(k\) and \(2m-k\), reversing the second segment.
Their total normalized weight is \(a_m\). Construct such paths by:

1. Taking two first arrivals at \(x\) of lengths \(i,j\le r\).
2. Appending the same chain \(h(x,y)\) to both.
3. Appending two paths of displacement \(y\) of respective lengths
   \(k-i-b\) and \(2m-k-j-b\).

The chain pair costs at most a fixed factor in a lower bound since
every signed letter has positive weight. For a given output pair the
previous join bound leaves at most \(4|z|\) choices; once \(x,y,h\)
are recovered the two first-hit times are forced by the output paths.
This is why there is no additional time multiplicity. Summing over
\(y\) after bounding the chain weights below gives by convolution
\[
 4 a_m\mathbb E_m D_k
 \ \ge\ c\sum_x\sum_{i,j\le r} f_i(x)f_j(x)
 q_{2m-i-j-2b}(e).
\]
Nonzero terms have \(i,j\) of equal parity by the homomorphism sending
each generator to one modulo two. Since \(a_l\) is nonincreasing by
spectral calculus, the last factor is at least \(a_m\). First-hit
decomposition gives \(\sum_{i\le r}q_i(x)\le Z\sum_{i\le r}f_i(x)\).
Consequently
\[
 \mathbb E_m D_k\ge c\sum_x\Big(\sum_{i\le r}q_i(x)\Big)^2
 =c\sum_{i,j\le r}q_{i+j}(e)
 \ge c\sum_{\ell\le r/2}(2\ell+1)a_\ell .
\]
This proves (2). Jensen and cyclic invariance
\(\mathbb E_m R_m^2=(4m)^{-1}\sum_{k<2m}\mathbb E_m D_k^2\)
give the lower side of (3).

## Closing the estimate at record times

We detail a single-cut version of the
[proposal's propagation argument](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/e245dbb0419660cfed5ad6534f5348e39971374b/braidwalk/maximum.md).
Set \(M_m=\max_{1\le j\le m}B_j\), \(A=\log(M_m/B_m)\ge0\).
For \(1\le l\le m\),
\[
 \sqrt{a_l/a_m}\le e^{A/2}(m/l)^{3/4}.
\]
For \(T=P/\rho\), the identity \(T^s=\mathbb E T_{|S_s|}(T)\)
uses Chebyshev polynomials and a sum \(S_s\) of independent fair signs
(apply the cosine identity on the spectrum). Restricting to
\(|S_s|\le u\) gives a contraction of propagation at most \(u\)
with operator error at most \(2e^{-u^2/(2s)}\). Thus for
\(U_l(v)=\|1_{\{|x|>v\}}q_l\|_2\),
\[
 U_{l+s}(v+u)\le U_l(v)+2e^{-u^2/(2s)}\sqrt{a_l}.
\]
For any \(1\le k\le m\) halve recursively from \(k\) to one by taking
\(l=\lfloor(l+s)/2\rfloor\) at each split. At split number \(h\)
starting with zero, \(s\le m2^{-h}\) and \(l\ge k/2^{h+2}\).
Use \(u=\sqrt{2s(A+2\log(m/k)+3h+v+2)}\), \(v\ge0\), at that split.
The errors divided by \(\sqrt{a_m}\) sum to at most \(Ce^{-v}\)
by the displayed ratio. Starting with \(U_1(1)=0\), the total radius
is at most \(C\sqrt{m(1+A+\log(m/k)+v)}\) by geometric summation.
The bridge tail at this radius is at most \(Ce^{-v}\) by
Cauchy--Schwarz since \(\sqrt{a_{2m-k}}\le\sqrt{a_m}\).
Integration yields
\[
 \mathbb E_m D_k^2\le Cm(1+A+\log(m/k)).
\]
At any record \(B_m=M_m\), use \(k=m\) and (2) to get
\(c m^4 a_m^2\le Cm\). Thus every record is bounded, including
the finitely many small times by enlarging the constant. This proves
(1). Averaging the last estimate by time reversal and using
\(\sum_{k=1}^m\log(m/k)\le m\) proves the upper side of (3).

Finally the proposal's escape estimate before its last substitution
is \(\Pr_m(D_k\le u)\le C(u+2)^{3d}a_{\lfloor m/\log m\rfloor}\)
on the middle half. It uses only the rapid decay ball estimate and
log-convexity of the returns. Inserting (1) and choosing
\(u=\lfloor c(m/\log m)^{1/(2d)}\rfloor\) with small fixed \(c\)
makes this probability at most one half for large \(m\). The cyclic
formula proves (4).
