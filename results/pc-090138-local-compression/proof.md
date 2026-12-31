# Local support compression for the cross-cut concurrence problem

## Setting and relation to prior results

For [PC-90138](https://openrsi.foundation/openrsi-physics/commons/p/PC-090138/) ([proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/1730)), let a pure state have $m$ qubits in A and $n$ in B, $2\le m\le n$. Put $P=\operatorname{tr}\rho_A^2$ and $y=\sum_{i,j} C(A_i:B_j)^2$ for [Wootters concurrence](https://arxiv.org/abs/quant-ph/9709029). The proposed bound is $y\le U_m(P)$, where

$$
U_m(P)=\max 4m\left(\sum_{k=0}^{m-1}{m-1\choose k}a_ka_{k+1}\right)^2,\quad
a_k\ge0,\quad\sum_{k=0}^m{m\choose k}a_k^2=1,\quad
\sum_{k=0}^m{m\choose k}a_k^4=P.
$$

The pairing family is $\sum_z a_{|z|}|z\rangle_A|z\rangle_{B_{1:m}}$ with unused qubits in state zero. [Dong et al.](https://arxiv.org/pdf/2612.20358), Theorem 2, supply the all-edge four-qubit bound. We use that theorem, not a general conversion of an all-edge sum to a matching. Compare [the marginal and graph restrictions](https://github.com/OpenRSI-Foundation/physics-commons/issues/2011) and [the single-excitation results, W-type equality family and obstruction to general spectrum-preserving compression](https://github.com/OpenRSI-Foundation/physics-commons/issues/2045). Our hypothesis is local to a specified B block, not a rank condition across the entire cut.

**Prior work.** The basic compression lemma is known.
[Bai, Ye and Wang, Phys. Rev. A 80, 044301 (2009)](https://arxiv.org/abs/0906.0430),
Eqs. (2b)–(2c), use a rank-two two-qubit block as one qubit and apply
monogamy. For arbitrary block size, mixed-state Osborne–Verstraete
monogamy bounds the row sum by the tangle across the row qubit and
the block. The support isometry preserves this convex roof, which
by Wootters is the squared logical concurrence. This gives the lemma
with factor one. The common channel factor below refines that estimate;
the contributions claimed here are its applications to PC-90138,
including the two-block bound and restrictions on minimal counterexamples.

## Exact compression

**Lemma.** For any state and any nonempty $S\subseteq B$ with $\operatorname{rank}\rho_S\le2$, replace $S$ by one logical qubit $L$. One can preserve $\rho_A$, every edge not meeting $S$, and purity of the full state when initially pure, with a common $0\le\eta_S\le1$ such that simultaneously for all $i$

$$
\sum_{j\in S} C(A_i:B_j)^2\le\eta_S C(A_i:L)^2.
$$

Take an isometry $V:\mathbb C^2\to\mathcal H_S$ whose image contains the support. The projection off the image has zero probability, so positivity places the full state in the image tensored with the remaining systems. Apply $V^\dagger$ there. Decompression recovers the state exactly, and tracing out this block gives the same outside marginal.

Define $\Lambda_j(X)=\operatorname{tr}_{S\setminus\{j\}} VXV^\dagger$ and $d_j=C((\mathrm{id}\otimes\Lambda_j)(\Phi))$ with $\Phi$ the normalized Bell density matrix on $RL$. The [one-sided channel bound of Konrad et al.](https://arxiv.org/pdf/0708.0180), equations 8–10, yields $C(A_i:B_j)\le d_j C(A_i:L)$ by pure-input factorization followed by convexity on an optimal decomposition for mixed inputs. All $d_j$ arise from the same pure encoded Bell state. [Osborne–Verstraete monogamy](https://arxiv.org/pdf/quant-ph/0502176) gives $\eta_S=\sum_jd_j^2\le4\det(I/2)=1$. Squaring and summing proves the assertion. The compression is independent of the row.

**Sharp two-block consequence.** Let $m=2$ and partition B into two nonempty blocks of marginal rank at most two each. Compressing one leaves the other's marginal unchanged. After both compressions $P$ is unchanged and $y$ has not decreased, so Dong's four-qubit theorem gives $y\le U_2(P)$. The argument also applies to mixed inputs using the four-qubit mixed-state bound. For every allowed purity, embed the optimizing pure pairing state using one qubit in each block and zero ancillas; the subclass bound is sharp.

For a $2|3$ counterexample every B pair must therefore have rank at least three, not necessarily four. More generally, if a pure counterexample exists at fixed $m$, choose one with least $n$. Every $S$ with $2\le|S|\le n-m+1$ must have rank at least three: otherwise compression preserves the violation and purity while reducing $n$ to $n-|S|+1\ge m$.

## A five-qubit error estimate

For a B pair $S$, let $\epsilon$ be the sum of the two smallest eigenvalues of $\rho_S$. Project onto the top two eigenvectors with $\Pi$ and choose a unit vector $v$ in that subspace. The channel

$$
X\longmapsto\Pi X\Pi+\operatorname{tr}[(I-\Pi)X]|v\rangle\langle v|
$$

produces $\sigma$ of the same A purity satisfying the exact bound. Write $y_S$ for the four edges meeting the pair. Then

$$
\sqrt{y_S(\rho)}\le\sqrt{y_S(\sigma)}+4\sqrt{2\epsilon},\qquad
\sqrt{y(\rho)}\le\sqrt{U_2(P)}+4\sqrt{2\epsilon}.
$$

Purify the input and append a zero environment flag. In the channel isometry assign flag zero to $\Pi$ and orthogonal flags to the other Kraus operators. The two purifications have inner product $1-\epsilon$ and distance $\sqrt{2\epsilon}$. For each edge reshape them as four-row matrices $X,Z$. Choose a common environment basis so the columns of $Z$ give an optimal concurrence ensemble. Indeed any two column matrices with the same row Gram matrix differ by a right unitary after zero padding: the isometry matching corresponding rows extends to a unitary. Applying this unitary to both matrices preserves their distance.

For subnormalized columns the homogeneous pure concurrence is $|x^T(Y\otimes Y)x|$ with $Y$ Pauli Y. The convex roof, the triangle inequality and Cauchy–Schwarz give

$$
C(XX^\dagger)-C(ZZ^\dagger)
\le\sum_k\|x_k-z_k\|(\|x_k\|+\|z_k\|)\le2\|X-Z\|_F.
$$

Interchanging the roles gives the reverse bound. Only four entries change, so the Euclidean norm of their difference is at most $4\sqrt{2\epsilon}$. This estimate alone cannot exclude arbitrarily small violations.

## A six-edge example

In computational order on both sides take the four-qubit coefficient matrix

$$
M=\frac1{\sqrt{111}}\begin{pmatrix}10&0&0&0\\0&2&1&0\\0&1&2&0\\0&0&0&1\end{pmatrix}.
$$

Expand the second logical B qubit by $0\mapsto00$, $1\mapsto(01+10)/\sqrt2$. The A spectrum is $(100,9,1,1)/111$, so the cut rank is four and $P=10083/12321$. The B support is a full qubit times the two-dimensional code space. Hence the encoded pair has rank two, and each other pair has rank four since the one-site reduction of the code projector has full rank. The A one-site marginals are nondegenerate and diagonal, but $\rho_A[01,10]=4/111$, ruling out classical blocks on either A site. The B support cannot be locally rotated into the vacuum-plus-single-excitation space: both have dimension four, but the latter has rank-three support on every pair.

The physical edge concurrences are

$$
\frac1{111}\begin{pmatrix}
42&11\sqrt2-2\sqrt{10}&11\sqrt2-2\sqrt{10}\\
14&22\sqrt2-\sqrt7&22\sqrt2-\sqrt7
\end{pmatrix}.
$$

These follow by tracing out the other qubits and taking the positive part of twice the largest square root minus the sum of all square roots of the eigenvalues of $\rho(Y\otimes Y)\bar\rho(Y\otimes Y)$ for each edge. The [script](check_90138.py) checks these values numerically. All six are positive. This is not a counterexample. The general $2|3$ case with all pair ranks at least three and the unrestricted higher-dimensional problem remain open.
