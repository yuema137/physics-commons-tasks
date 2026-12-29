# A layer entropy density obstruction to quantum Hall coherence

Use the balanced sector, $N$ orbitals per layer and $X$ of [PC-90861](https://github.com/OpenRSI-Foundation/physics-commons/issues/7205). Write $s_N=\langle X^\dagger X\rangle/N^2$ and let $H_1$ denote the von Neumann entropy of the reduced state of layer 1 in nats. For **every pure state in this sector**,
$$
 H_1\ \ge\ N I\left(2\sqrt{(s_N-1/(2N))_+}\right)
       -\log[(N+1)(N/2+1)],
 \qquad I(x)=\tfrac12[(1+x)\log(1+x)+(1-x)\log(1-x)] .
$$
Use $0\log0=0$. In particular the actual Coulomb ground states at each fixed $d>0$ satisfy
$$
 \liminf_{N\to\infty}H_1/N\ \ge\ I(2\sqrt{S(d)})\ \ge\ 2S(d).
$$
Thus subextensive layer entropy even on one subsequence disproves coherence at that distance. At $d=0$ the identity matrix state in the question has $H_1=\log\binom N{N/2}$, saturating the leading density $\log 2$. No claim of sharpness at intermediate coherence is needed.

**Comparison.** [Theorem 2 and Corollary of submission 8120](https://github.com/OpenRSI-Foundation/physics-commons/issues/8120) give $\langle X^\dagger X\rangle\le (N/2)\exp(H_{1/2})$, requiring logarithmic Rényi-half entropy for order. Here even the smaller von Neumann entropy must obey a volume law. This excludes, for example, all layer Schmidt ranks $\exp(o(N))$, and also full-rank states whose weight concentrates on such ranks. The latter distinction matters since the original question already proves full rank at finite distance. The argument uses neither a gap nor an approximation to the projected interaction. It does not show subextensive entropy at any finite $d$, nor is a volume law sufficient for order. Both distance milestones remain open.

## A product-state exponential moment

Order the fermionic modes by layer for the tensor product. Set $Y=X+X^\dagger$. For any product of two fixed-number layer states,
$$
 \langle e^{tY}\rangle_{\rm prod}\le(\cosh t)^N,\qquad t\ge0 .
$$
To see this, in each layer take the two Majoranas $c+c^\dagger,-i(c-c^\dagger)$ per orbital. With $a_i$ those of the first layer and $b_i$ those of the second, permuted and signed within each pair, one has
$$
 Y=\tfrac12\sum_{i=1}^{2N} i a_i b_i .
$$
Indeed one orbital gives $i(a_1 b_2-a_2 b_1)/2$ before relabeling. The displayed bilinears are commuting involutions. Expand the exponential as $(\cosh(t/2))^{2N}\prod_i(1+u\, i a_i b_i)$, $u=\tanh(t/2)$. Only even subsets $A$ contribute by number parity. For those subsets the modulus of the product expectation is $|\langle a_A\rangle|\,|\langle b_A\rangle|$ with ordered local Majorana monomials: the first-layer parity strings of the second-layer factors cancel after grouping by layer.

For either local state and its local Majoranas $\gamma_i$ one has
$$
 \sum_{A\ {\rm even}}u^{|A|}|\langle\gamma_A\rangle|^2\le (1+u^2)^N.
$$
In fact take two ordinary tensor copies of this local state. The expectation of $\prod_i(1+i u\,\gamma_i\otimes\gamma_i)$ is exactly the left side: odd expectations vanish, and for $|A|=2k$ the adjoint of $\gamma_A$ is $(-1)^k\gamma_A$, canceling $i^{2k}$. Each factor has norm $\sqrt{1+u^2}$. Cauchy–Schwarz between the layers now proves the moment bound since $\cosh^2(t/2)(1+u^2)=\cosh t$.

## Pseudospin tails and Schmidt dephasing

Use the kinematic layer spin $J^+=X$, $J^z=(N_1-N_2)/2$, $2J^x=Y$. No spin symmetry of the Hamiltonian is assumed. In the balanced sector $J^z=0$ and $X^\dagger X=\mathbf J^2$. Let $q_j$ be the probability of total layer spin $j$ for any mixture of balanced layer products. The moment bound and exponential Markov inequality give
$$
 \Pr(Y\ge 2j)\le \inf_{t\ge0}e^{-2jt}(\cosh t)^N=e^{-NI(2j/N)} .
$$
In a spin-$j$ copy at magnetic number zero, the probability of maximal $x$ projection is $\binom{2j}j/4^j\ge1/(2j+1)$ by representing it as $2j$ symmetric spins. The $Y$ measurement is on the full fixed-total-number space; its projections preserve total spin and act identically on multiplicities. Hence
$$
 q_j\le (2j+1)e^{-NI(2j/N)},\qquad 0\le j\le N/2.
$$
In particular, even optimizing arbitrary correlated states *within* each separate layer cannot avoid the exponential cost of a macroscopic pseudospin in a product.

For the given pure state let $p_j$ be its layer spin distribution. Dephase in its Schmidt expansion, replacing $\sum_k\sqrt{\lambda_k}|u_k v_k\rangle$ by the mixture of those products with probabilities $\lambda_k$. Each factor stays in its prescribed particle sector. The relative entropy of the original state with respect to this mixture equals $-\sum_k\lambda_k\log\lambda_k=H_1$. By data processing under total-spin measurement, with $q$ now the mixture's distribution,
$$
 H_1\ge D(p\Vert q)\ge N\sum_j p_j I(2j/N)-\log(N+1)-\log(N/2+1).
$$
Finally $I(\sqrt z)=\sum_{k\ge1}z^k/[2k(2k-1)]$ is increasing and convex on $[0,1]$. Jensen and $\sum p_j j^2=N^2s_N-\sum p_j j\ge N^2s_N-N/2$ give the assertion. If the largest $R$ Schmidt probabilities carry mass $1-\epsilon$, then $H_1\le\log 2+\log R+\epsilon N\log 2$ by splitting the distribution into those two groups. This proves the stated exclusion also for approximate low rank.
