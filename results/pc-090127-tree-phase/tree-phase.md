# A diameter-sensitive strong-coupling bound for the first Lee–Yang zero of covers

Partial result for [PC-90127](https://github.com/OpenRSI-Foundation/physics-commons/issues/1709). We use the uniform imaginary field, finite connected loopless base $G$ on $n\ge2$ vertices, positive finite couplings, and arbitrary finite covers with pulled-back couplings. Parallel edges are allowed. Write $F_G(t)=\sum_\sigma \exp(\sum_{uv}J_{uv}\sigma_u\sigma_v+it\sum_v\sigma_v)$, summing edges with multiplicity, and let $t_G$ be its first positive zero.

**Theorem.** Fix a spanning tree $T$. Put $\tau_f=\tanh J_f$ and define the normalized tree correlation sum
$$
 a_u=\frac1n\sum_{w\in V}\prod_{f\in T[u,w]}\tau_f ,
$$
where the empty path contributes one. Suppose every chord $e=uv$ satisfies
$$
 \tau_e \tan(\pi a_u/2)\tan(\pi a_v/2)\ \ge 1. \tag{1}
$$
Then every nontrivial cover satisfies $t_H\le\pi/(2n)<t_G$. Equality with the base occurs precisely for trivial covers.

In particular let $D$ be the diameter of $T$ and $\rho=\min_f\tau_f$ over **all** edges. If $\rho^D\ge3/5$, then every nontrivial cover satisfies
$$
 \frac{t_H}{t_G}<\frac{2\arctan(1/\sqrt\rho)}{\pi\rho^D}<1. \tag{2}
$$
Thus bounded spanning-tree diameter permits a coupling threshold independent of both order and cycle rank. The more precise test (1) depends on path products, not the total number of edges.

### Proof

Put $s=\pi/(2n)$. Pairing opposite spins gives the cosine form of the partition sum. For $0\le t\le s$ all terms on $G$ are nonnegative and those with nonconstant spins are strictly positive, so $t_G>s$.

Root $T$ at $u$. On the descendant subtree at $x$, let the spin at $x$ be fixed to $+1$ and omit the edge to its parent. The conditional sum is $R_x e^{i\theta_x}$ with $R_x>0$; fixing $-1$ conjugates it. For $0\le t\le s$ the phases satisfy
$$
 \theta_x=t+\sum_{y\text{ child of }x}g_{\tau_{xy}}(\theta_y),
 \qquad g_b(z)=\arctan(b\tan z).
$$
Indeed each child contributes $2R_y\cosh J_{xy}(\cos\theta_y+i\tau_{xy}\sin\theta_y)$. For $0\le z<\pi/2$ and $0<b<1$, we have $bz\le g_b(z)\le z$: the lower bound follows from $g_b'(z)=b/(\cos^2 z+b^2\sin^2 z)$, and the upper one is strict for $z>0$. Inductively each phase is bounded by the subtree size times $t$, strictly below $\pi/2$ even at the root since $n>1$ and the root has a child. Thus there is no phase ambiguity. Iterating the lower bound gives
$$
 \theta_u(t)\ge nt a_u .
$$
In particular $F_T(t)>0$ and $\sum_\sigma\sigma_u\exp(\sum_{f\in T}J_f\sigma_{f^-}\sigma_{f^+}+it\sum_w\sigma_w)=i F_T(t)\tan\theta_u(t)$, where $f^-,f^+$ are the endpoints. We may root the tree separately at either chord endpoint.

Use the two-tree witness of [Watanabe, Theorem 8.3](https://arxiv.org/abs/2612.02542). Label sheets along $T$, so its lifts are disjoint copies. Some chord $e=uv$ has a lift joining different copies, or all edges would stay within sheets and the cover would be trivial. Keep just those two trees and this single lift, forming $X$. By coupling monotonicity (Camia–Jiang–Newman, as stated in Watanabe, Theorem 2.10), setting all other couplings to zero gives $t_H\le t_X$; isolated vertices cannot increase the first zero of a product. This applies without connectivity of $H$.

Expanding the bridge weight as $\cosh J_e(1+\tau_e\sigma_u\sigma_v)$ gives exactly
$$
 F_X(t)=\cosh J_e\,F_T(t)^2
   [1-\tau_e\tan\theta_u(t)\tan\theta_v(t)] .
$$
At $s$, (1) makes this nonpositive. As $F_X(0)>0$, continuity proves the claim. Trivial covers give powers of $F_G$.

For (2), $a_u\ge\rho^D$ for all $u$. Since $\rho\ge\rho^D\ge3/5$ and $(3/5)\tan^2(3\pi/10)=(3/5)(1+2/\sqrt5)>1$, the time $t_*=\arctan(1/\sqrt\rho)/(n\rho^D)$ is less than $s$. The same bridge expression is already nonpositive at $t_*$, proving (2).

### Scope

Watanabe's Theorem 8.3 bounds the weight of all nonconstant configurations on the same witness; Theorem 8.5 allows arbitrary chords under a strong tree-product hypothesis. Here the new step is to retain the two endpoint phases and lower-bound them by tree correlation sums. The sufficient conditions are not claimed to be necessary. This is distinct from the low-rank and assembly results of [Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/2077) and does not use a small perturbation of a core as in [Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/4269).

* For $K_n$, $n\ge6$, take a star and $J_f=\log 3$ everywhere. Then $\rho=4/5$ and $\rho^2=16/25>3/5$. The product in Watanabe (8.2) is $(10/9)^{2n-1}>2$ for every spanning tree, and the left side of (8.5) is $2((10/9)^{n-1}-1)>1$. Cycle rank is $(n-1)(n-2)/2$ and the graph has no cut vertex.
* For simple bipartite cubic examples, join the roots of two disjoint full binary trees of equal depth $h\ge2$ by an edge, then add an alternating cycle through all leaves, alternating between trees. The leaf sets have opposite bipartition colors, and the two trees with the root edge form a spanning tree of diameter $2h+1$. With $n=2^{h+2}-2$ and rank $n/2+1$, it suffices to take $J_f\ge\operatorname{arctanh}((3/5)^{1/(2h+1)})=\tfrac12\log\log n+O(1)$ everywhere, instead of the order $\tfrac12\log n$ uniform threshold in (8.3). This does not settle fixed coupling on general cubic graphs.

As a small check, at $K_6$ with $J=\log 3$, direct spin summation at $s=\pi/12$ gives $0.00010226569834$ on the base and $-2.65636772839$ on the two stars joined at leaves. These are normalized by dividing by $\exp(\sum_f J_f)$ separately on each graph, i.e. summing $9^{-\#\text{disagreeing edges}}\cos(s\sum_v\sigma_v)$ over all spins. No numerical estimate is used in the proof.
