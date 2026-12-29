# A many-momentum obstruction to failure of sixfold order

This is a partial result for [PC-90789](https://github.com/OpenRSI-Foundation/physics-commons/issues/5808). We use the problem's Hamiltonian, local frames, periodic volumes and observable without a field. Fix $0<j_a\le1$. Write $G=F/L\mathbb Z^3$, $m=|G|=4L^3$, and use the three primitive translations $a_i=2(\mathbf b_0-\mathbf b_i)$, $1\le i\le3$. For a character $k$ of $G$ put $|k|_*=\max_i|\arg k(a_i)|$ in principal angles. Parity means the eigenvalue of $\exp(i\pi\sum_i S_i^z)$.

**Theorem.** For all sufficiently large $S$ and $L\ge S^2$, take any simultaneous translation and parity eigenvector $g$ of norm one in the ground space. Let $K_g$ count distinct momentum transfers
\[
 0<|k|_*\le S^{-11/8}
\]
for which the sector with momentum that of $g$ shifted by $k$, and **opposite parity**, contains an eigenvalue in $[E_0,E_0+S^{-5}]$. Then
\[
 1-\langle g,\mathcal O_L g\rangle/S^6
 \ \le\ C_j\left[S^{-1}+
 (C\sqrt{K_g+1})^{K_g} S^{-1/8}\right]. \tag{1}
\]
In particular, if the normalized sixth moment is at most $1-\epsilon$ for even one ground state, pure or mixed, some such $g$ has at least
$\lfloor (\log S)/(10\log\log S)\rfloor$ distinct nonzero transfers for large enough $S$ depending on $\epsilon,j_a$. They can all be required to be visible from this **same** $g$ by the Fourier modes of the local observable specified below or their adjoints. Zero energy is included: if the ground rank is bounded, all but a bounded number must be strictly positive transitions. Without a rank hypothesis the conclusion is about low-energy sectors, not necessarily positive gaps.

Thus the Task follows under a spectral sparsity condition: for all sufficiently large fixed $S$ and all sufficiently large $L$ depending on $S$, fewer than this many sectors for every $g$ suffice. Even arbitrarily small gaps at a fixed number of exceptional momenta, as well as unrestricted zero-transfer degeneracy, are permitted. Conversely a counterexample forces an unbounded number of soft sectors along thermodynamic subsequences at arbitrarily large fixed spins. We do not establish sparsity.

**Comparison.** [6456](https://github.com/OpenRSI-Foundation/physics-commons/issues/6456) proves Milestone 2 and selection through scale $S^{1/5}$. [6850](https://github.com/OpenRSI-Foundation/physics-commons/issues/6850) proves selection on $o(S^{3/2})$ patches and an unconditional upper bound of order $\sqrt S$ for a positive transition of a zero-momentum, parity-even angular observable. We use its [coherent measurement bounds](https://github.com/JD-AI-Research-Labs/physics-commons-pc90789/blob/a0f582a7d4fadcb5e3b50db3f7356b6a226e10e1/patches.md), not a gap assumption. The new point is that a few anomalously soft modes cannot account for a macroscopic loss of order. Two ingredients are a local polynomial flat at all six selected directions and a quantitative obstruction to sparse Fourier support of a slowly varying discrete label.

## From a quantum ground vector to a label

Use the product coherent measurement of 6850 on $g$, with planar complex outcomes $U_{x,n}$ and nearest sixth roots $V_{x,n}$ (fixed tie rule). Translation averaging does not change this law since $g$ has definite momentum. By (16) and the discrete-label estimate there, for $L\ge S^2$,
\[
 \mathbb E|U_{x,n}-V_{x,n}|^2\le C_j/S,\qquad
 \Pr(V_{x,n}\ne V_{y,l})\le C_j(S^{-1}+d((x,n),(y,l))S^{-3/2}),
 \tag{2}
\]
where $d$ is graph distance. Write $V_x=V_{x,0}$, $\bar V=m^{-1}\sum_x V_x$. The coherent sixth moment of the full planar mean differs from $\langle\mathcal O_L\rangle/S^6$ after taking real parts by $O(1/S)$, by the one-site moment formula there including repeated indices. For any sixth root $v$ and $|u|\le1$,
$1-\operatorname{Re}u^6\le 6(1-|u|)+C|u-v|^2$ (expand at $v$). The mean radial loss of the individual outcomes is $O_j(1/S)$ by (16) of 6850. The Taylor estimate for averaging $u^6$ on the disk costs at most 15 times the empirical complex variance, which is at most the mean square distance to $\bar V$. By (2) within each cell this gives
\[
 1-\langle\mathcal O_L\rangle/S^6\le C_j/S+C\mathbb E(1-|\bar V|^2). \tag{3}
\]

Normalize Fourier coefficients by $1/m$, with $\widehat V(k)=m^{-1}\sum_x\overline{k(x)}V_x$. For $R=S^{-11/8}$,
\[
 \sum_{|k|_*>R}\mathbb E|\widehat V(k)|^2\le C_j S^{-1/8}. \tag{4}
\]
Indeed average the squared translation differences along each $a_i$ for steps $1,\ldots,\lceil 10/R\rceil$. Each step of the primitive translation costs at most two graph edges between sublattice-zero sites. By (2) the cost is $O_j(S^{-1}+R^{-1}S^{-3/2})$. In Parseval the multiplier averaged over steps is at least one for the offending coordinate by the geometric sum and $|1-e^{it}|\ge2|t|/\pi$ for $|t|\le\pi$.

## A low first moment in the odd channel

At sublattice zero write $A_x=S_{x,0}^+/S$, $p(u)=(7u-u^7)/6$, $B_x=p(A_x)$ and $B(k)=m^{-1}\sum_x\overline{k(x)}B_x$. The observable is odd and $p(v)=v$, $p'(v)=0$ at every sixth root. For **any** set $D$ of characters,
\[
 \sum_{k\in D}\mathbb E|\widehat V(k)|^2
 \le 2\sum_{k\in D}\|B(k)g\|^2+C_j/S. \tag{5}
\]
To verify this, use the polynomial $p_S$ obtained by dividing the coefficient of $u^l$ in $p$ by $\prod_{r=1}^l 2S/(2S+1+r)$. Its coherent integral is exactly $B_x$. It differs uniformly from $p$ by $O(1/S)$, so by (2) the expected mean squared difference between $p_S(U_{x,0})$ and $V_x$ is $O_j(1/S)$. Use Parseval. In the squared Fourier norm of the former, all off-site moments agree exactly with the spin products. The diagonal discrepancies are $O(1/S)$ per site before Fourier normalization. Here is a useful justification: for bounded fixed-degree polynomials of the three normalized spin coordinates, expectations equal the coherent expectations of the commuting polynomials up to $O(1/S)$, uniformly in the state. Indeed the coherent integral sends the unit sphere coordinates $u_i$ to $T_i=S^i/(S+1)$; in the isometry $W$ of the coherent measurement into outcome space, $\sum_i W^*u_i(1-WW^*)u_i W=1-\sum_i T_i^2=1/(S+1)$. Hence each off-diagonal block of multiplication by $u_i$ relative to $WW^*$ is $O(S^{-1/2})$; every excursion out and back in a finite product costs $O(1/S)$. Rescaling to $S^i/S$ changes the error by the same order. Thus the diagonal discrepancy costs $O(1/(mS))$ per Fourier mode, proving (5).

We next show, uniformly in $k$,
\[
 \langle[B(k)^\dagger,[H,B(k)]]\rangle\le C_j/(mS). \tag{6}
\]
Only the two endpoints of a bond can occur in its double commutator, and only one is on sublattice zero. For normalized spin coordinates $T=S^i/S$ the commutation relation is $[T_i,T_l]=i\sum_r\varepsilon_{ilr}T_r/S$ (here indices are components at one site). Thus for each incident bond $S^2 h_{xy}$ the resulting polynomial is, up to operator norm $O_j(1/S)$, the commuting polynomial
$-\{\bar p,\{h_{xy},p\}\}$ evaluated in any fixed ordering, with $\{t_i,t_l\}=\sum_r\varepsilon_{ilr}t_r$. This follows by expanding each bracket by Leibniz before reordering, so the two factors $1/S$ cancel $S^2$ and any reorder costs another $1/S$. With $u=t_x+it_y$ denoting the planar coordinate at the acted-on site, the two terms apart from sign are
\[
 |p'(u)|^2\{\bar u,\{h_{xy},u\}\}
 \overline{p'(u)}p''(u)\{\bar u,u\}\{h_{xy},u\}.
\]
The remaining brackets are bounded and $|\{\bar u,u\}|=2|t_z|$. Under the coherent law both $\mathbb E|p'(u)|^2$ and $\mathbb E t_z^2$ are $O_j(1/S)$ by (2) and $1-|u|^2\le 2(1-\operatorname{Re}u^6)$. The preceding coherent polynomial estimate proves the bound per bond; summing $6m$ bonds with factor $m^{-2}$ proves (6).

The double commutator in (6) is the sum of the nonnegative excitation energies of $B(k)g$ and $B(k)^\dagger g$ as quadratic forms of $H-E_0$. Define $D_0$ to consist of the nonzero $|k|_*\le R$ for which the projection of $B(k)g$ onto $[E_0,E_0+S^{-5}]$ is nonzero. Its size $K$ is at most $K_g$ (use the character convention for translation eigenvalues, or invert all characters). There are at most $C m R^3$ characters in the window: each $a_i$ has order dividing $2L$, the three values determine the character and $LR\ge1$. On the remaining nonzero modes of the window, (6) gives total squared norm at most $C_j S^4 R^3=C_j S^{-1/8}$. Combining (4) and (5),
\[
 \mathbb E\sum_{k\notin D_0\cup\{0\}}|\widehat V(k)|^2\le C_j S^{-1/8}. \tag{7}
\]

In fact we may require simultaneous visibility to the ordinary normalized raising mode $A(k)$ defined by the same Fourier convention. The coherent polynomial estimate and (2) give
$\sum_k\|(A(k)-B(k))g\|^2=m^{-1}\sum_x\|(A_x-B_x)g\|^2=O_j(1/S)$,
since $p(v)=v$ on the labels. Delete from $D_0$ those modes for which the low-energy projection of $A(k)g$ vanishes. On the deleted modes the low-energy part of $B(k)g$ costs at most this squared difference in total, and its high-energy part is bounded as before by (6). Hence (7) still holds for the reduced set, which we use from now on.

## Discrete labels cannot be supported on a few slow characters

For each outcome let $P$ be the Fourier projection of $V$ onto $D_0\cup\{0\}$ and let $e$ be the mean square of $V-P$. If $K=0$ then $1-|\bar V|^2=e$. Otherwise set $\delta=1/(4\sqrt K)$ and call $t\in G$ good if $\max_{k\in D_0}|1-k(t)|\le\delta$. For good $t$,
\[
 \sup_x |P(x+t)-P(x)|\le\delta\sqrt K\le1/4
\]
by Parseval and $|V|=1$. Since distinct labels are at least one apart, the fraction of sites with $V(x+t)\ne V(x)$ is at most $Ce$ by the squared triangle inequality.

If $R\le\delta$, the good steps include all primitive generators. Every translation is a sum of at most $2(C/\delta)^K$ good steps: along a shortest path in this Cayley graph, the even-numbered vertices have pairwise character images at sup chordal distance greater than $\delta$, since otherwise there is a shortcut. Partition the $K$ circles into arcs of length at most $\delta$ to bound this packing. The mismatch fraction is subadditive under composition by translation invariance of counting measure. Averaging the resulting bound over every translation and using $|V(x+t)-V(x)|^2\le4\,1_{V(x+t)\ne V(x)}$ gives
\[
 1-|\bar V|^2\le (C\sqrt{K+1})^K e
\]
after increasing the absolute constant. Apply (7) and (3). If $R>\delta$, then $K>S^{11/4}/16$ and (1) is trivial. This proves (1) even with $K$ in place of $K_g$.

For $K\le(\log S)/(10\log\log S)$ the amplification is at most $S^{1/20+o(1)}$, so the right side tends to zero uniformly in $L\ge S^2$. Finally $\mathcal O_L$ commutes with translations and parity, and the ground projection commutes with both. Dephasing a general ground state in these sectors and decomposing the blocks into pure states preserves its sixth moment on average. At least one constituent has moment no larger than that average. This proves the stated implication for arbitrary ground states in the required volume-first regime.
