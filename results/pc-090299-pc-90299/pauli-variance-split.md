# Learning the low-variance support before reconstructing coherences

Partial result for [PC-90299](https://github.com/OpenRSI-Foundation/physics-commons/issues/2885). Write $d=2^N$, $b=7/4$, $\lambda=(97b)^{1/5}$. For $0<\varepsilon\le1$ there is a **nonadaptive** full-outcome Pauli-basis estimator with success probability at least $2/3$ and half trace-norm error at most $\varepsilon$, using
$$
O\!\left((N+1)r^2\varepsilon^{-4}\big[\lambda^N+r b^N\big]\right)
$$
copies for every state of rank at most $r$. Thus both limsup exponents are at most
$$
2\alpha+\max\{\log_2\lambda,\ \alpha+\log_2 b\}.
$$
Take the minimum with the previous curve. This strictly improves it throughout $0<\alpha\le1/2$ and beyond. In particular the new exponent at $1/2$ is $1+\log_2\lambda<2.482$.

**Comparison.** [Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/3121) control the top-$r$ mass of the shadow second moment. Their optimized upper curve in this range is $2\alpha+\log_2 3-u\log_2(3/2)$ where $h_2(u)=\alpha$, $u\le1/2$. For $\alpha\le1/2$ we have $u<1/8$, so the offset exceeds $1.511$, whereas here it is below $1.482$. The earlier variance statistic is sharp on product inputs; we avoid paying for the entire high-variance rows. The [hidden coherence](https://github.com/OpenRSI-Foundation/physics-commons/issues/4000) and [all-weight](https://github.com/OpenRSI-Foundation/physics-commons/issues/5379) lower bounds are not matched. Neither the exact exponents nor an adaptivity gap follows. We use the entire outcome, not the parity-only model discussed in [the correction](https://github.com/OpenRSI-Foundation/physics-commons/issues/8070).

## A scalar second moment

Preselect independent uniform axes at every site on every copy. With $P$ the observed one-site eigenprojector write $X=\bigotimes_j(3P_j-I)$. As in the previous upper bound,
$$
\mathbb E X=\rho,\quad \|X\|=d,\quad
V=\mathbb E X^2=5^N\Delta_{1/5}^{\otimes N}(\rho),\quad
\operatorname{Tr}V^4\le(3^4+2^4)^N=97^N,
$$
where $\|\cdot\|$ is operator norm and $\Delta_t(A)=tA+(1-t)\operatorname{Tr}(A)I/2$. The last bound uses [King, Theorem 3](https://arxiv.org/abs/quant-ph/0204172), multiplicativity of the depolarizing channel's maximal output 4-norm. Also $\|V\|\le3^N$ by expanding the tensor product of $A\mapsto A+2\operatorname{Tr}(A)I$ into marginals.

For arbitrary unit vectors $v,w$, including entangled ones, we claim
$$
\mathbb E|\langle v|X|w\rangle|^2\le b^N. \tag{1}
$$
Use three registers for the state and the two vectors. With $F_{ij}$ swapping registers $i,j$ on a site, the local operator whose tensor power is tested against $\rho\otimes[v]\otimes[w]$ (brackets denote projectors) is
$$
B=\left(\frac13\sum_{P} P\otimes(3P-I)\otimes(3P-I)\right) F_{23}
=\tfrac12(F_{12}+F_{13}+3F_{23}-2I)F_{23},
$$
where the sum runs over six outcomes. The first identity in the moment calculation uses $\operatorname{Tr}(([v]\otimes[w])(X\otimes X)F)=|\langle v|X|w\rangle|^2$ with the global swap. The displayed expansion follows by summing opposite signs on each axis. On three qubits $F_{12}+F_{13}+F_{23}=3\Pi_{\rm sym}$, since the antisymmetrizer vanishes. Hence
$$
0\le B=\tfrac32\Pi_{\rm sym}+2\Pi^-_{23}\le\tfrac32 I+\tfrac12\Pi^-_{23},
$$
where $\Pi^-_{23}$ is identity on the first register times a singlet projector. Tensor the positive upper bound. On a subset of $k$ sites the singlets form a maximally entangled projector between the two vector registers there. Its expectation on the product of their reduced states is at most $2^{-k}$. The binomial expansion gives $(3/2+1/4)^N$, proving (1).

In particular for any fixed orthogonal projector $P$ of rank $p$,
$$
\|\mathbb E(PXP)^2\|\le p b^N \tag{2}
$$
by summing (1) over an orthonormal basis of its range. We also have $\mathbb E(PXP)^2\preceq PVP$.

## Three independent batches

Set $T=\lambda^N$. Use fresh batches for the following classical calculations; no measurement depends on earlier data. For clarity, matrix Bernstein gives operator error at most $\eta$ with failure probability at most $1/12$ for the mean of independent Hermitian observations $Y$ with $\|Y\|\le L$, $\|\mathbb E Y^2\|\le v$, using $O((N+1)(v/\eta^2+L/\eta))$ copies. Centering doubles the norm bound at most and decreases the second moment in semidefinite order.

1. Estimate $V$ by the mean of $X^2$ to operator error $T$. Here $L=4^N$ and $v\le 4^N3^N$ since $X^4\preceq4^NX^2$. The cost is $O((N+1)T)$ since $\lambda^3>12$ and $\lambda^2>4$. Let $H$ project onto empirical eigenvalues above $2T$, and $Q=I-H$. On success $\|QVQ\|\le3T$ and, by eigenvalue perturbation,
$$
\operatorname{rank} H\le97^N/T^4=T/b^N.
$$
2. Estimate $Q\rho Q$ by averaging $QXQ$ to error $\eta=\varepsilon^2/(32r)$, using $v\le3T$, $L=d\le T$. In the range of $Q$, take $S$ to project onto the top $\min(r,\operatorname{rank}Q)$ algebraic eigenvalues of this estimate. Since the true compression has rank at most $r$, its compression to $Q-S$ has norm at most $2\eta$ by the min-max principle. Therefore for $P=H+S$ the discarded mass satisfies
$$
\tau=\operatorname{Tr}((I-P)\rho)\le 2r\eta=\varepsilon^2/16.
$$
The gentle projection bound gives $\|\rho-P\rho P\|_1\le2\sqrt\tau\le\varepsilon/2$. In particular no separate estimate of coherences with discarded directions is needed.
3. On the final batch average $PXP$ to operator error $\delta=\varepsilon/(8r)$. By (2) the second moment norm is at most $T+r b^N$. Return a nearest trace-one positive matrix of rank at most $r$ supported on $P$ in operator norm to this average. Such a minimizer exists by compactness; $P$ is nonzero. The comparator $P\rho P/(1-\tau)$ differs from $P\rho P$ in trace norm by $\tau$, but for an operator-norm fit we need a smaller error. Instead, if $\operatorname{rank}P\ge r$, add $\tau/r$ times a rank-$r$ projector in $P$ containing the support of $P\rho P$. This costs $\tau/r\le\delta$ in operator norm. If $\operatorname{rank}P<r$ then $P=I$ and $\tau=0$.

The fit thus differs from $P\rho P$ by at most $3\delta$ in operator norm and $6r\delta$ in trace norm. Together with the gentle bound this is below $2\varepsilon$. The three failure probabilities sum to at most $1/4$ by conditioning on successful earlier batches. All batch sizes are fixed beforehand from $N,r,\varepsilon$ and the indicated deterministic bounds. This proves the claim.
