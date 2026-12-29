# A necessary density of uncovered qubits for beating the Bell-product magic exponent

Partial result for [PC-90420](https://github.com/OpenRSI-Foundation/physics-commons/issues/3509). Call a site of a pure stabilizer **covered** if its stabilizer group contains a weight-one or weight-two element acting nontrivially there. Count the other sites by $b(\sigma)$. This is invariant under local Cliffords and permutations. It does not bound the size of an entangled component.

**Theorem.** For any integer budgets $0\le b_n\le n$ with $b_n=o(n)$, restricting each atom in the physical signed decomposition of $H^{\otimes n}$ to $b(\sigma)\le b_n$ gives limiting cost per copy exactly $\alpha^*=1.2836407269\ldots$, the Bell-product exponent. More quantitatively, a decomposition of cost $L$ obeys
$$
(\alpha^*)^n\le\sum_\sigma |c_\sigma|\,\gamma^{b(\sigma)}
\le L\,\gamma^{\max_{c_\sigma\ne0} b(\sigma)},\qquad
\gamma=\frac{\sqrt{1+2a^2}}{d}>1,
$$
where $a=1.9034875108\ldots$ is the positive root of $3a^3-2\sqrt2 a^2-4a-2\sqrt2=0$, $u=a(1+i)/\sqrt2$, $d=|1+u|=(1+4a^4)^{1/4}$. Thus any exponential improvement requires a positive density of sites lacking **any** such local check in some atom. This does not decide whether unrestricted atoms achieve an improvement.

**Comparison.** [The previous result, Theorems 1–3](https://github.com/OpenRSI-Foundation/physics-commons/issues/3967), proves a real-axis second-moment bound giving $1.27614237\ldots$ universally and the exact Bell-product exponent, unchanged by including all blocks through eight. Its complex evaluation test is the starting point here. Our family allows, for example, *any* stabilizer on $m$ logical qubits encoded by $|j\rangle\mapsto |jj\rangle$ on every site. A connected graph state remains entangled across every bipartition after this encoding: cutting a pair leaves a shared unbiased bit, and whole-pair cuts preserve the original Schmidt ranks. Thus these atoms need not factor into bounded blocks. The proof below also allows disjoint factors of up to eight qubits for free by applying the prior evaluation bound separately to each such factor and counting uncovered sites only on the remainder.

## Complex compression estimate

For a single-qubit complex matrix $B$, define $K(B)$ as the maximum of $\|B\|_F/\sqrt2$ and the absolute values of all four entries in each of the three Pauli eigenbases (same basis on both sides). For a stabilizer code projector $\Pi$ of rank $2^k$,
$$
2^{-k}\left\|\Pi\left(\bigotimes_j B_j\right)\Pi\right\|_F^2
\le \prod_j K(B_j)^2. \tag{1}
$$
Here the matrices need not be Hermitian. To prove this use the first-site split of the real second-moment argument in the previous result. For completeness let $A$ denote the remaining tensor. The subgroup trivial on the first site defines a code $V$ on the rest. Ignoring signs, the first-site image has binary dimension zero, one or two.

* At zero the site is free and the normalized squared norm acquires exactly $\|B_1\|_F^2/2$.
* At one the additional generator is $P\otimes g$. In the $P$ basis the code is the direct sum of the two eigenspaces $V_\pm$ of $g$ in $V$, tagged by the corresponding first-site eigenvectors. Zero spaces are allowed. Its dimension is $\dim V$. The four blocks of $A$ compressed to $V$ are multiplied entrywise by the four corresponding scalars of $B_1$, proving the step without requiring the two off-diagonal blocks to have equal norms.
* At two the lifts of $X,Z$ have anticommuting Pauli tails on $V$. They identify $V$ with a qubit times a residual space (diagonalize one tail and exchange its eigenspaces by the other). The code fixes a Bell pair between that qubit and the first site. Expand the compression of $A$ on $V$ as $\sum_P P\otimes A_P$ for $P=I,X,Y,Z$. Its normalized squared norm is $\sum_P\|A_P\|_F^2$ divided by the residual dimension. Bell contraction replaces this tuple by $\sum_P \operatorname{Tr}(B_1^tP) A_P/2$, whose squared coefficient norm is $\|B_1\|_F^2/2$. Cauchy–Schwarz proves the step.

Induction from the empty tensor proves (1). For the physical matrix $M=I+u(X+Z)$, $K(M)=\sqrt{1+2a^2}>d$, so applying (1) directly would lose exponentially.

## Packing and encoding

Remove singleton factors first; their expectations have modulus at most $d$. Join sites admitting a two-site check. Checks on two different edges incident at a vertex have the same axis there by commutation. Multiplying the checks then supplies the third edge, so each nontrivial connected component is complete. A component of size two needs only one chosen check even if there are several. Partition each component into pairs and at most one triple. On every group of size $t=2,3$ the state is supported on a repetition space in local Pauli bases: the check signs can be absorbed by exchanging the two basis vectors on individual sites, using a spanning tree. This decoding is Clifford (local basis changes and controlled NOTs), so stripping fixed ancillas leaves a pure stabilizer on the logical sites and the uncovered singles. No independence of logical sites is assumed.

We show that the compression $B$ of $M^{\otimes t}$ to each such logical qubit satisfies
$$
K(B)\le d^t. \tag{2}
$$
Let $p$ be the number of group sites whose check axis is $X$ or $Z$, the others having axis $Y$. Write $B=A I+V Z+W X+T Y$. Its two diagonal entries are
$$
D_\pm=A\pm V=(1\pm u)^{p-j}(1\mp u)^j,\qquad 0\le j\le p.
$$
Indeed each active site contributes diagonal entries $1\pm u$ in some order, each other site contributes ones. The off-diagonals are $u^t$ times conjugate constants of modulus $2^{(t-p)/2}$: the transverse Pauli components at active sites have one nonzero sign, and at the others two signs. Thus up to exchanging and signing transverse axes, $(W,T)=(C,0)$ for $t-p$ even and $(C/\sqrt2,C/\sqrt2)$ for $t-p$ odd, with $C=2^{(t-p)/2}u^t$. All basis choices here are Clifford.

Here are details verifying (2). Put $s=|1-u|$. The three tests are:
$$
\tfrac12(|D_+|^2+|D_-|^2)+|C|^2,\qquad
|A\pm L|^2,\qquad |L\pm iL'|^2
$$
must each be at most $d^{2t}$, where $L,L'$ are distinct indexed components of $(V,W,T)$.

For $p=0$, the first test is $1+(2a^2)^t\le d^{2t}$ by the $\ell_t$ versus $\ell_2$ norm of $(1,2a^2)$. The last test is at most $|C|^2$. The middle test for pairs uses $|1\pm2u^2|=d^2$; for triples it is bounded in modulus by $1+2a^3<d^3$.

For $p>0$ the following table gives strict upper bounds **before squaring**, excluding the computational diagonal entries $D_\pm$, already bounded by $d^t$. The first column bounds the square root of the first test. The next two use triangle inequalities, with $w=\max(|W|,|T|)$; the two transverse components together give at most $|C|$ in the last test because their phases agree modulo $\pi$.

|$(t,p)$|normalized Frobenius|$\lvert A\rvert+w$|$\lvert V\rvert+w$|
|---|---:|---:|---:|
|$(2,1)$|5.6|4.7|5.6|
|$(2,2)$|6.5|use exact values|use exact values|
|$(3,1)$|14.0|14.9|15.8|
|$(3,2)$|11.4|10.8|10.8|
|$(3,3)$|16.0|18.3|18.3|

For reproduction, $1.9034<a<1.9035$ by substitution, $2.704<d<2.705$, $s<1.390$. Use $(|D_+|^2+|D_-|^2)/2\le(d^{2p}+s^{2p})/2$, $|A|,|V|\le(d^p+s^p)/2$ for $p=3$; for $p=1$ use $A=1,V=\pm u$ and for $p=2$ use $A=1\pm u^2$, $V=0$ or $\pm2u$. For $(2,2)$ the transverse diagonals are among $1,1\pm2u^2,1\pm u^2$; the only nontrivial off-diagonal check is $|\pm2u\pm i u^2|^2\le4a^2+a^4+2\sqrt2 a^3<d^4$. This proves (2).

Applying (1) to the decoded stabilizer proves $|\operatorname{Tr}(\sigma M^{\otimes n})|\le d^{n-b(\sigma)}K(M)^{b(\sigma)}$. The target expectation is $(1+\sqrt2 u)^n$, with $|1+\sqrt2 u|/d=\alpha^*$ by the previous Bell-product theorem. The triangle inequality gives the asserted cost bound. Products of one-site and Bell stabilizers are covered, so their physical decompositions give the matching limiting upper bound.
