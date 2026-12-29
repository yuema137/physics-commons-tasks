# A reversed-interval contribution in the dilute two-cut XXZ quench

Consider the infinite-chain single Néel quench, Hamiltonian, natural logarithms and predicted function $F_\Delta(\zeta)$ (the full string integral) of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/5252). The following is a **joint-limit partial result**, not a counterexample at fixed anisotropy.

Fix $0<\alpha<2/5$, put $t=\Delta^\alpha$, and let the integer interval length $m$ satisfy $m/t\to r\in(0,\infty)$. Write $\mathbb E$ for integration over $0<p<\pi$ with probability density $2\sin^2 p/\pi$, and $V=4\sin p$. Then
$$
\lim_{\Delta\to\infty}\frac{\Delta^2 S_m(t)}{t\log\Delta}
=\mathbb E\min(V,r)+\frac{2-\alpha}{4}\mathbb E(V-r)_+ . \tag{1}
$$
Only the first term is obtained by substituting into $mF_\Delta(t/m)$ with the same normalization. Thus on rays $t/m>1/4$ in the limit there is a strictly positive excess at this scale. It comes from a **single** Schmidt weight: both walls are outside the interval, but the spins throughout the interval are reversed. The weight tends to zero, so this effect does not contradict a fixed-$\Delta$ Euler limit.

The one-cut strong-coupling law and its two-wall method are due to [the earlier submission, Steps 1–8](https://github.com/Schuture/physics-commons-solutions/blob/128ddad5086ccab3f4c7bdc3e38c3425a1137a95/PC-90669-xxz-entanglement/PROOF.md). That work reaches much longer times for a half-chain. Here a shorter time window allows a direct proof for overlapping cones, including the distribution of separations and the entropy of the enclosing pairs. For $r\ge4$ (1) gives $32/(3\pi)$, twice the one-cut coefficient. For the comparison only, use [(P1) of the dressing analysis](https://github.com/JD-AI-Research-Labs/physics-commons-pc90669/blob/9eae8f6221d73609198e7e44ae2860f8f02ba8d6/prediction.md), uniform on compact ray sets: the leading normalized term is
$$
2\int_{-\pi}^{\pi}\sin^2 p\,\min(4|\sin p|,r)\,\frac{dp}{2\pi}
=\mathbb E\min(V,r).
$$
This uses the mode-dependent cutoff, not a constant-slope extrapolation. The dynamical proof below uses no Bethe-state or relaxation assumption.

## A finite ring and a vector estimate

Write $u=1/\Delta$. We may compute on an even ring of length $L$ within two sites of $Ct$ for a sufficiently large fixed $C$ depending on $r$. The entropy error is exponentially small in $t$. Indeed in the interaction picture of the diagonal Ising bonds, each exchange has norm $1/2$ and support within four sites by commutativity. The observable on the interval is itself enlarged by at most one site on each side by the diagonal evolution. Cut the two bonds isolating the ring segment on the line and add the periodic bond; the interaction-picture generators differ only at the ends. The finite-range time-dependent Lieb–Robinson estimate, integrated by Duhamel, bounds the difference on any norm-one interval observable by $O((m+2)(1+t)e^{vt-(L-m)/2+O(1)})$ with absolute $v$ (use distance to the nearer end). This follows also by summing overlapping interaction paths: each extension has bounded multiplicity and length at most four, and weighting each step by $e^4$ absorbs the distance factor. Compare using the unmodified line propagation in the commutator, so a bond joining the ends causes no shortcut. Duality gives trace norm control, and entropy continuity costs at most a factor of order $m$ plus binary entropy. This argument takes the infinite-chain state first.

Up to a scalar the ring Hamiltonian is $D/u+F$, with $D$ half the number of parallel bonds and $F$ the exchange sum. Split $F=F_++F_0+F_-$ by change in $D$ (a flip on an antiparallel bond toggles its two neighbors). Let $\Omega$ be the Néel vector and $P=F_+\Omega$, the sum with amplitude $1/2$ of the $L$ reversed segments of length two. We claim, up to phases of modulus one,
$$
\psi(t)=a(\Omega-uP)+b u e^{-itF_0}P+E,\qquad
\|E\|=O(u^2 t^{5/2}). \tag{2}
$$
Here and below constants may depend on $C$. For details put $A=F_+-F_-$, so $[D,A]=F_++F_-$. Conjugate first by $e^{uA}$. The coefficient of $u$ is $[F_+,F_-]+[A,F_0]$. Remove the latter by a second conjugation $e^{u^2 B}$ with $B=[F_+,F_0]+[F_-,F_0]$, since $[D,B]=[A,F_0]$. Both generators are skew-adjoint. The result is
$$
D/u+F_0+uK+O_{\rm op}(Lu^2),\qquad K=[F_+,F_-].
$$
Indeed each fixed nested commutator is a sum of $O(L)$ bounded terms by overlapping supports; Taylor's integral remainder uses unitary conjugations. Duhamel thus costs $O(tLu^2)$. The displayed terms preserve $D$, and $K\Omega=-L\Omega/4$ since only undoing the flip returns to zero walls. The initial rotation gives $\Omega+uP+O(u^2L^2)$; in the two-wall term omitting $uK$ costs at most $O(u^2tL^{3/2})$ including its prefactor. The inverse rotation on the vacuum gives $\Omega-uP+O(u^2L^2)$ and on the pair term costs $O(u^2L^{3/2})$. These bounds prove (2).

## Separation and speed

Index a reversed segment by its first site and length $D_n=2(n+1)$, $0\le n\le L/2-2$. On the normalized uniform sums over first sites, $F_0$ is path adjacency: at each end the segment can grow or shrink by two with amplitude $1/2$, except that shrinking to zero or growing to the whole ring is forbidden. Consequently each segment has amplitude $f_n(t)/2$ in $e^{-itF_0}P$, where $f$ is the path walk from zero. We can use instead the half-line walk and discard lengths above $Mt$, with exponentially small vector error for large fixed $M$ and $C>2M+2r+10$. Indeed powers of adjacency agree until reaching the far boundary and the norm tail starting at degree $j$ is bounded by $\sum_{k\ge j}(2t)^k/k!$. The same bound controls large lengths and their first moments.

Under probabilities $|f_n|^2$ on the half-line, $D_n/t$ converges in distribution and first moment to $V$. To see this, embed by odd reflection at zero, sending site $n$ to $(\delta_{n+1}-\delta_{-n-1})/\sqrt2$ on the line. In Fourier space the evolved wave is the initial sine times $e^{-2it\cos p}$. The characteristic function of position divided by $t$ is the inner product with its translate by $\xi/t$ in momentum. Dominated convergence gives the law of $\pm2\sin p$ (sign by convention) under $2\sin^2p\,dp/(2\pi)$ on a full period. Taking twice the absolute value gives the claim, with uniform integrability from the power tail.

We also need a norm estimate. Define $h_j=f_{j/2-1}$ for positive even $j$, zero otherwise. The sine transform gives
$$
f_n=\frac2\pi\int_0^\pi \sin((n+1)p)\sin p\, e^{-2it\cos p}\,dp.
$$
Thus the matrices $(h_{i+j})_{i,j\ge1}$ have bounded operator norm uniformly in $t$: split into the two matching parity blocks and expand the sine of the sum into exponentials. Each bilinear form is bounded by a constant times the product of the two sequence norms by Cauchy–Schwarz and Fourier orthogonality on a full period. Truncation at $Mt$ changes this by exponentially little by the same power tail (at most $j$ entries per antidiagonal).

## Two cuts

Use the configuration matrix with rows on the interval and columns on its complement, labeled by subsets flipped relative to $\Omega$. Its singular values squared are the reduced eigenvalues. Segments of length at most $Mt$ can be counted on the line whenever they meet the interval, by the choice of $C$. Segments wholly on one side affect just the empty column or empty row. The remaining matrix splits into:

1. A proper nonempty prefix or suffix of the interval and a nonempty adjacent exterior piece. For length $D$ there are $2\min(m-1,D-1)$ choices. On each side the matrix is a restriction of $(h_{i+j})$ times $bu/2$, plus the length-two static term from (2). Hence its operator norm is $O(u)$ and its rank at most $2m$. Its squared Hilbert–Schmidt norm is
$$
q=\frac{u^2}4\sum_n 2\min(m-1,D_n-1)|f_n|^2+O(u^2)
=\frac{tu^2}2(\mathbb E\min(V,r)+o(1)).
$$
The static term affects only two entries.
2. The full reversed interval, with nonempty exterior on both sides. This is one row on columns disjoint from case 1. Its squared norm is
$$
w=\frac{u^2}4\sum_n (D_n-m-1)_+ |f_n|^2
=\frac{tu^2}4(\mathbb E(V-r)_++o(1)).
$$
Configurations with the full interval and just one exterior piece number at most two per length; put them in the error, of squared norm $O(u^2)$. For entropy control below, keep these entries in the full row until after bounding the high-rank tail.

Here are details of error bookkeeping. Write $\delta=u^2t^{5/2}$, $s=tu^2$. Before dropping the last one-sided entries the model matrix has rank at most $2m+4$ and differs from the exact one in Hilbert–Schmidt norm $O(\delta)$. Its empty row and column outside the vacuum entry have norms $O(\sqrt s)$ by (2) and $\|P\|=\sqrt L/2$. Replace the vacuum and these two arms by their rank-one completion, costing $O(s)$ since the vacuum entry has modulus one. Unitaries on each side within $O(\sqrt s)$ of identity move the completed factors to the vacuum axes, changing the remaining matrix by $O(s)$ in Hilbert–Schmidt norm. Now dropping the one-sided full-row entries costs $O(u)$. The resulting comparison matrix is a direct sum of one large scalar, the proper-prefix/suffix block and the enclosing row.

For clarity, let $R=2m+4$. Beyond the first $R$ singular values the exact squared mass is $O(\delta^2)$ by the original rank approximation. Its entropy is $O(\delta^2(m+|\log\delta|))=o(s\log\Delta)$ since $u^2t^5\to0$. On indices $2$ through $R$, the singular-value $\ell^2$ perturbation bound gives distance $O(\delta+s+u)=o(\sqrt s)$ from the direct sum. Both lists there have norm $O(\sqrt s)$, so their squared lists have $\ell^1$ distance $e=o(s)$. The entropy difference is at most $e\log(R/e)+O(e)=o(s\log\Delta)$ by scalar entropy continuity and concavity. The largest exact weight contributes $O(s)$ since the remaining mass is $O(s)$. This separates the high-dimensional error from the dropped row entries.

The proper block contributes $2q\log\Delta+O(s)$: its weights are at most a constant times $u^2$, and after division by $u^2$ the function $-x\log x$ is bounded on that compact range with only $O(t)$ entries. The enclosing row contributes $-w\log w=(2-\alpha)w\log\Delta+O(s)$ since $w/s$ is bounded. Adding proves (1). Neither the expansion nor the entropy error estimate permits taking $t\to\infty$ at fixed $\Delta$.
