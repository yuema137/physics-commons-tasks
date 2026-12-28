# Two positive-association results for uniform proper colorings

Let $f$ be a uniformly random proper $q$-coloring of a finite bipartite graph $G=(A,B;E)$, $q\ge3$. Define $X_a=1_{\{f(a)=1\}}$ on $A$ and $Y_b=1_{\{f(b)\ne1\}}$ on $B$. Association means nonnegative covariance for every pair of coordinatewise increasing real functions.

We address [Peled and Spinka, question (66)](https://arxiv.org/pdf/2001.11566#page=48), [PC-1541](https://openrsi.foundation/openrsi-physics/commons/p/PC-001541/). [Feng-Yuan Kuang](https://github.com/OpenRSI-Foundation/physics-commons/issues/7410) gives three-color results and a framework for gluing along an observed vertex. We use single-vertex gluing on either side in the first result. The second proof uses a different recursion. In both results isolated vertices are harmless independent variables.

We use the elementary product association inequality (Harris): increasing functions of independent variables are associated. For a single variable, twice the covariance is the expected product of the two function differences on independent copies. This is nonnegative. Induct by conditioning on one variable and applying total covariance, since conditional means are increasing.

## 1. Gluing bicliques

**Theorem.** If each nontrivial component starts as a complete bipartite graph and is enlarged by attaching a fresh complete bipartite graph at exactly one existing vertex at each step, then $(X,Y)$ is jointly associated. The vertex can lie on either side at each step.

First take one biclique, optionally conditioning on one bit of $(X,Y)$. Given the actual colors on $B$, the unpinned sites on $A$ independently choose uniformly from the same remaining palette. Conditioning on a bit on $A$ only changes that site's conditional distribution. Thus apart from any constant coordinate, $X$ is a mixture of independent Bernoulli vectors with a common random success probability. Given the probability, association holds by the product inequality. Increasing conditional means are increasing in that probability by a common-uniform coupling, so total covariance gives association of $X$. Interchanging sides and using the probability of a non-1 color gives association of $Y$.

On a biclique either $X=0$ or $Y=\mathbf1$. Thus on the support every increasing $F$ satisfies

$$
F(X,Y)=F(0,\mathbf1)+U_F(X)+V_F(Y),\qquad
U_F(x)=F(x,\mathbf1)-F(0,\mathbf1)\ge0,\quad
V_F(y)=F(0,y)-F(0,\mathbf1)\le0.
$$

Both terms are increasing. For another increasing $H$ the same-side covariances are nonnegative. Since $U_F(X)V_H(Y)=0$, their covariance is $-\mathbb E U_F\,\mathbb E V_H\ge0$, and likewise for the other cross term. This proves joint association both before and after pinning one bit.

At an attachment vertex $v$ let $Z_v$ denote its bit. Each old coloring has equally many extensions by color symmetry. Given the old coloring, the new indicators depend in law only on $Z_v$ because permutations fixing 1 act transitively on the other colors. This is the pinned law above. For every increasing function $h$ of the new bits, unpinned association on the fresh block gives

$$
\mathbb E[h\mid Z_v=1]-\mathbb E[h\mid Z_v=0]
=\frac{\operatorname{Cov}(h,Z_v)}{\Pr(Z_v=1)\Pr(Z_v=0)}\ge0.
$$

The conditional mean of an increasing function of all bits is therefore increasing in the old bits: first increase its old arguments, then increase the new-block law. The old marginal remains uniform. Total covariance and induction prove the claim, and independent components combine by the same argument.

## 2. Laminar neighborhoods

**Theorem.** If any two sets in $\{N(b):b\in B\}$ are nested or disjoint (equality allowed), then $X$ is associated. This statement makes no joint claim about $Y$.

Remove isolated vertices. Order the $B$ vertices in an inclusion forest with larger sets above smaller ones. Chain equal copies, attaching the first copy below the last copy of the smallest strict superset, if present. Hang each $a$ from the last copy of its smallest containing set. Its neighbors are exactly the path from the root to that node. Let $m_v$ count the sites hanging directly from $v$.

If strict ancestors use $d$ colors, the number $T_v(d)$ of subtree completions depends only on $d$ by symmetry. With $w$ running over children set

$$
H_v(k)=(q-k)^{m_v}\prod_w T_w(k),\qquad
T_v(d)=dH_v(d)+(q-d)H_v(d+1).
$$

The choices reuse a color or introduce a new one. Omit the second term at $q$ and take $0^0=1$. Every subtree contains a hanging site, so both sequences vanish at $q$ and are positive up to $q-1$ (when $d=0$ use a single color throughout the subtree on the $B$ side).

Both sequences are nonincreasing and log-concave. Products preserve these properties. For the transformation from $H$ to $T$, suppress subscripts. For $d\le q-2$,

$$
T(d)-T(d+1)=d[H(d)-H(d+1)]+(q-d-1)[H(d+1)-H(d+2)]\ge0.
$$

For $1\le d\le q-2$ set $r=H(d+1)/H(d)$ and $L=d+(q-d)r$. Log-concavity of $H$ bounds $H(d-1)\le H(d)/r$ and $H(d+2)\le H(d)r^2$. Hence

$$
T(d-1)\le H(d)(L-1+r)/r,\qquad T(d+1)\le H(d)r(L+1-r).
$$

The product is at most $H(d)^2[L^2-(1-r)^2]\le T(d)^2$. The final comparison follows from the zero endpoint. This proves the induction from the leaves.

Use state $\bot$ when color 1 has appeared on the path, otherwise the number of distinct colors used. Order the states $\bot<0<1<\cdots<q-1$ and start each tree at virtual parent state 0. From $d\ne\bot$ the probabilities of $\bot,d,d+1$ after adding $v$ are respectively

$$
p_d=H_v(d+1)/T_v(d),\qquad dH_v(d)/T_v(d),\qquad(q-d-1)p_d.
$$

Omit impossible zero-mass states. State $\bot$ is absorbing for the indicators. For $d\le q-2$,

$$
p_d=\left[q+d\left(H_v(d)/H_v(d+1)-1\right)\right]^{-1}.
$$

The ratio is nondecreasing and at least 1, so $p_d$ decreases weakly, with $p_{q-1}=0$. The kernel is stochastically increasing: for adjacent inputs the larger one falls to $\bot$ less often, and its smallest possible nonbottom output is at least the smaller input's largest nonbottom output.

Given the actual path colors, child subtrees and hanging sites are conditionally independent. Each indicator law depends only on the state: if 1 is absent permute the other colors to match palettes, and if present all descendant indicators vanish. Thus conditional independence persists given just the state. A hanging site's success probability is zero at $\bot$ and $1/(q-k)$ at state $k$. Using independent uniforms for inverse-distribution sampling at each step, with success in the upper tail, gives every output bit as an increasing function of independent variables. Product association proves the theorem.

## Scope

Each nontrivial connected laminar component has a maximal neighborhood covering its observed side, so its three-color conclusion is already covered by Kuang's result. For $q\ge4$, consider neighborhoods $12345,12345,12,34$ on five observed vertices (digits denote sets). The two universal neighbors ensure connectivity after removing any one vertex. The graph is not complete bipartite and cannot be built by single-vertex gluing. Both theorems imply association of the two all-1 pair events in their respective classes, not the unrestricted four-point claim.
