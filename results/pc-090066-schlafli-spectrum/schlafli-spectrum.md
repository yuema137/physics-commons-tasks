# The Schmidt-spectrum price of avoiding a 27-vertex separation

Partial result for [PC-90066](https://github.com/OpenRSI-Foundation/physics-commons/issues/1012). Write $G$ for the complement of the Schläfli graph. For **every** finite-dimensional zero-error code on $G^{\boxtimes k}$ with $M$ messages and Bob marginal $\rho$, including arbitrary POVMs,
$$
M\le C_t^k\,2^{H_t(\rho)-H_2(\rho)},\qquad
C_t=\left(\frac{9^t+6\cdot6^t}{27^t}\right)^{1/(1-t)},\quad 0\le t<1.
$$
Here $H_t=\log_2\operatorname{Tr}\rho^t/(1-t)$, with $H_0$ log rank. There is no restriction on dimension as a function of blocklength.

Thus either $n_{\min}\le27$ or **every** sequence approaching theta on this graph must satisfy
$$
H_0-H_2\ge(\log_2(9/7)-o(1))k,\qquad
H_{1/4}-H_2\ge(0.12099-o(1))k .
$$
Indeed $\vartheta(G)=9$ and $C_{1/4}<8.276$. In the second alternative arbitrary assistance beats maximally entangled assistance with arbitrary POVMs by a capacity factor at least $9/7$. Even allowing $H_{1/4}-H_2=o(k)$ only gives rate base at most $8.276$. The positive-order constraint is not implied by log rank minus collision entropy: a spectrum with mass $1-2^{-4k}$ on one entry and the rest spread uniformly over $2^k$ others has linear log rank but vanishing $H_{1/4}$. The assertion concerns shared pure states via their Schmidt probabilities, or directly the common marginal in the code formulation.

**Comparison.** [Li, Propositions 8–9 and Theorem 10](https://arxiv.org/abs/2612.15316v1) distinguishes the fractional Haemers rank quantity from a trace-norm upper bound valid without a resource penalty. For this graph the rank-seven fit below gives scalar trace-square-root cost $(3+6\sqrt6)^2/27>9$. [The strongly regular obstruction](https://github.com/OpenRSI-Foundation/physics-commons/issues/1112) rules out even joint edge-pattern block certificates at all powers for this order; [the commuting-fit result](https://github.com/OpenRSI-Foundation/physics-commons/issues/1190) and [four-deletion rigidity](https://github.com/OpenRSI-Foundation/physics-commons/issues/1288) concern certificate classes. Here we bound the codes themselves, interpolating from rank with an explicit penalty for nonuniform assistance. This is not an unconditional separation: the model allows spectra with large entropy differences. Neither endpoint of the unrestricted bracket is changed.

## A code inequality

Let $F$ be a Hermitian fit with unit diagonal, zero on distinct nonneighbors and $|F_{xy}|\le1$. Take the code formulation in [Li, Section II](https://arxiv.org/abs/2612.15316v1): positive semidefinite $\rho_i^x$ sum over $x$ to the same density matrix $\rho$ for every message $i$, and $\rho_i^x\rho_j^y=0$ for distinct messages on equal or confusable symbols. Define the Hermitian block matrix
$$
B_{ix,jy}=F_{xy}\sqrt{\rho_i^x}\sqrt{\rho_j^y}.
$$
It is an orthogonal direct sum of message blocks $B_i$, since zero products of positive matrices also give zero products of their square roots. For each message
$$
\operatorname{Tr}B_i=1,\qquad
\operatorname{Tr}|B_i|^2=\sum_{x,y}|F_{xy}|^2\operatorname{Tr}(\rho_i^x\rho_i^y)
\le\operatorname{Tr}\rho^2.
$$
By scalar Hölder on the singular values,
$$
1\le\|B_i\|_1^{2-t}\le(\operatorname{Tr}|B_i|^t)(\operatorname{Tr}|B_i|^2)^{1-t}.
$$
The zeroth moment counts nonzero singular values. Hence $\operatorname{Tr}|B|^t\ge M\,2^{(1-t)H_2(\rho)}$.

For the reverse direction restrict to the support of $\rho$, put $E_i^x=\rho^{-1/2}\rho_i^x\rho^{-1/2}$ and write $\sqrt{\rho_i^x}=D_i^x\sqrt\rho$ with $D_i^x=\sqrt{\rho_i^x}\rho^{-1/2}$. Thus $(D_i^x)^\dagger D_i^x=E_i^x$. The map $D$ sending $(v_x)_x$ to $(D_i^x v_x)_{i,x}$ satisfies $B=D(F\otimes\rho)D^\dagger$.

Choose an orthonormal eigenbasis $f_j$ of $F$ with eigenvalues $\lambda_j$, and let $(e_a,p_a)$ be eigenvectors and eigenvalues of $\rho$. Suppose the eigenvectors $f_j$ have constant coordinate modulus $1/\sqrt n$ on the $n$ vertices. Then $\|D(f_j\otimes e_a)\|^2=M/n$ by POVM completeness. More generally it is enough that each spectral projection has constant diagonal: within each eigenspace the **average** of these squared norms is $M/n$ for each $a$.

Expand $B$ into the corresponding signed rank-one terms. For $0<t<1$ the sum of the $t$-powers of singular values is subadditive: for any $u>0$, $\sum_l\min(s_l(X),u)=\inf_Y(\|X-Y\|_1+u\,\mathrm{rank}(Y))$ by best low-rank approximation in trace norm. The right side is subadditive by adding approximants. Integrate against $t(1-t)u^{t-2}\,du$ on the positive half-line. Applying this inequality and concavity within each eigenspace gives
$$
\operatorname{Tr}|B|^t
\le\sum_{j,a}|\lambda_j|^t p_a^t\|D(f_j\otimes e_a)\|^{2t}
\le(M/n)^t\operatorname{Tr}|F|^t\operatorname{Tr}\rho^t.
$$
At zero use rank subadditivity directly. Combining bounds and taking the $1/(1-t)$ power proves the claimed formula with constant $(n^{-t}\operatorname{Tr}|F|^t)^{1/(1-t)}$ for one use. The assumptions persist under tensor powers: spectral projectors are sums of tensor projectors, and the fit remains entrywise bounded by one.

## The graph

Use the standard 27 lines model: vertices $a_i,b_i$ for $1\le i\le6$ and $c_{ij}$ for two-element subsets. Join $a_i$ to $b_j$ for $i\ne j$, join either indexed letter to subsets containing its index, and join disjoint subsets. There are no other edges. Counting common neighbors gives parameters $(27,10,1,5)$, so adjacency $A$ has eigenvalues $10,1,-5$ with multiplicities $1,20,6$. The fit $I-A$ has constant-diagonal spectral projectors (all in the span of $I,A,J$), giving the stated $C_t$. For theta, $(I+(J-I-A)/2)/27$ is a trace-one positive primal matrix vanishing on edges with objective 9, and $9I+(9/5)A-J$ is positive semidefinite, giving the matching upper bound. Applying the code inequality and taking logarithms proves the dichotomy.
