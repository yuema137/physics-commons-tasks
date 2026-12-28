# Two-branch interpolation for the coherence of four bases in dimension six

For exact orthonormal bases in complex dimension six, let $\mu$ be the largest absolute cross-basis inner product. I obtain

$$
\mu>1/\sqrt6+2^{-443\cdot10^{45}}.
$$

This bound uses strong unextendibility and also holds for three bases and one additional unit vector. Using only the exclusion of a quartet, the four-basis conclusion holds with exponent $181\cdot10^{66}$ instead. Both are global bounds, not estimates for a local family. Neither determines the optimum or makes the gap numerically useful. Neither claim extends to matrices satisfying only the numerical unitarity tolerance.

**Inputs and scope.** The problem is [the original proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/2439). I use strong unextendibility, or respectively Theorem 3, of [Cárdenes Wuttig and Tindall](https://arxiv.org/html/2611.06917v1) as external computer-assisted results, not independently rerun certificates. I build on [Zhang–Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/2719), [Yu, pinned proof §§1–6](https://github.com/hmyuuu/OP/blob/9c69c8f01b28638658f070b654c7fb2e237c950e/problems/PC-090252-approx-mub-d6-lower-bound/proof.md), and the [volume refinement](https://github.com/OpenRSI-Foundation/physics-commons/issues/3310) with exponents $6.26\cdot10^{47},2.50\cdot10^{68}$. The change is a two-branch perturbation with at least eight instead of five reference configurations, without increasing either volume bound. The [exact family](https://github.com/OpenRSI-Foundation/physics-commons/issues/3307) and [local refinement](https://github.com/OpenRSI-Foundation/physics-commons/issues/3312) are not used.

## Reduction and elimination input

Use Yu's equations (3)–(8). For clarity, fix the coordinate basis, keep five columns of each of $g=2,3$ other bases and for $g=2$ keep one extra vector. At scale $\sqrt6$ the three group references are $\mathbf1,w,u$. Each full group with reference $b$ has four other columns $b\odot(t_0,\ldots,t_4,-\sum_{i=0}^4t_i)$, where $t_0=1$ and all free entries of $t,w,u$ are phases. Normalize **both references at row 5** rather than row 0; this only changes column phases and gives the same root sets in a relabelled lattice chart. There are $n=16g+10$ variables. Use the sum $P$ of squared last-entry modulus-squared errors, squared absolute inner products within groups among reconstructed columns, and squared off-diagonal sums
$F(a,c)=\sum_{r\ne s}\bar a_r c_r a_s\bar c_s$
across groups.

At a zero, flatness and orthogonality hold and Parseval completes each five, contradicting the indicated input. Thus $m=\min P>0$. For $\delta=\mu^2-1/6$, Parseval bounds the original squared overlaps between $1/6-5\delta$ and $1/6+\delta$. Flattening costs at most $30\delta$ in unit-vector norm, and reconstructing the last entry costs at most $360\delta$ at scale $\sqrt6$ by reference orthogonality. Hence the three residual bounds are $2160\delta,2520\delta,26100\delta$ (ten changed terms in $F$, each costing at most $2160\delta$, plus $4500\delta$ from flattening). Their squared sum is below $2^{36}\delta^2$ for $\delta>0$. Thus $\mu-1/\sqrt6>2^{-19}\sqrt m$. Only $m<1$ needs consideration.

Use the sparse critical-value lemma of Yu §3: for symmetric support $A$ containing the support of $P$, zero and signed axes, put $R_i=\sum_{a\in A}|a_i|(|p_a|+1)$ for $i>0$, $R_0=1+\sum_{a\in A}(|p_a|+1)$, $p_a=[z^a]P$. If $\prod R_i\le 2^b$, $V$ bounds normalized hull volume, and a single nonnegative trigonometric polynomial supported on $A$ has $K$ distinct minimizers of $P$ as isolated zeros, then $m\ge 2^{-bV/K}$. The isolation condition, not just orbit size, is essential: a small separating linear perturbation of the isolator gives distinct critical values converging to $m$, hence multiplicity in the leading shift coefficient of the resultant. The isolator need not have integer coefficients.

## Two branches

Fix a minimizer. The five entries $w_0,\ldots,w_4$ cannot be constant since then $|\sum_{i=0}^5w_i|\ge4$. Nor can all be real: the sum would be an even integer. Both contradict $|F(\mathbf1,w)|=||\sum w_i|^2-6|<1$. Simultaneous permutations of the first five rows, conjugation of the whole sample, and permutations of reconstructed columns within groups all preserve $P$; renormalize $t_0$ after a row permutation.

Choose a linear function $L$ of the first five entries and two distinct values $\lambda_\pm$ as follows.

* If a nonreal entry can be fixed while leaving four nonconstant entries, place it at row 0 and take $L=w_0$. Use that sample and its conjugate as branch centers, permuting the other four positions.
* Otherwise the five consist of one nonreal entry and four equal real entries (two nonreal entries would permit fixing one unless the other four were constant, in which case fixing a member of the repeated nonreal class works). Take $L=\sum_{i<5}w_i$ and use the sample and its conjugate, permuting all five positions.

In either case the branch values are nonreal conjugates. On the $q=4$ or $5$ moving positions take the center and the $q-1$ transpositions along a tree joining unequal entries. If there is a singleton value use its position as the center of a star; otherwise the moving multiset is two pairs and use any spanning tree of the complete bipartite graph between them. Use conjugate choices in the other branch. Each branch has $q$ linearly independent vectors $w$: the differences from the center are nonzero multiples of the tree edge differences, and row 5 is one. Within each branch every moving position except possibly the star center has at most two possible values, and the moving sum is fixed.

Write $R_w,R_u,R_t$ for the sets of exponent differences of two entries in a block, including zero. The following construction yields a single nonnegative isolator:

1. Add $|(L-\lambda_+)(L-\lambda_-)|^2$. For all moving positions except one (omit the star center if present), interpolate the two allowed values separately by affine functions $a_i(L),b_i(L)$ at the two branch values, repeating a sole value if needed. Add $|(w_i-a_i(L))(w_i-b_i(L))|^2$. For $q=4$ also add the squared modulus of the difference between the moving sum and its affine interpolant in $L$. For $q=5$ the moving sum is $L$ itself, already fixed on each branch by the first term. Thus even the omitted star center is determined by subtraction, leaving finitely many $w$ at zeros. These terms have support in $2R_w=R_w+R_w$.
2. On each branch the conjugated reference vectors are independent. Interpolate each $u_i$ on its $q$ points by a linear form $M_{i,\pm}(\bar w)$. With $d_\pm$ the affine cardinal functions of $\lambda_\pm$, add
   $|u_i-\sum_\pm d_\pm(L)M_{i,\pm}(\bar w)|^2$ for $i<5$. The predictor uses only $R_w$ because it multiplies a linear expression by a **conjugate** linear one, with $w_5=1$. The square therefore uses only $2R_w$ and $R_w+R_u$. This fixes $u$ at every zero.
3. For each selected configuration $j$ in branch $s$ let $\ell_j$ be a linear form dual to its $w$ within that branch. For each full group let $T_{ja}$ be the span of the four truncated tensor squares $t_k\otimes t_k$ there at $j$. Add
   $|d_s(L)\ell_j(w)|^2\sum_a\sum_{t\text{ in }a}\|\Pi_{T_{ja}^{\perp}}(t\otimes t)\|^2$.
   Its support is contained in the union of $2R_w+2R_t$ over individual blocks. The selector equals one at its point and vanishes at the other selected points.

At $m<1$ each group's four reconstructed columns have Gram diagonals above five and off-diagonal moduli below one. They are independent, hence so are the truncated vectors by the linear reconstruction. In a basis extending these four vectors, membership of $t\otimes t$ in $T_{ja}$ forces all mixed products and the fifth diagonal to vanish. Thus $t$ is on one of four rays; $t_0=1$ fixes scale. The selected zeros are isolated because the references have finitely many choices and the corresponding selector remains positive nearby. Independent column permutations give
$$K\ge 8(4!)^g.$$

## Support and arithmetic

Take $A$ to be the support of $P$ enlarged by $R_w+R_u$ and all $2R_w+2R_t$. This includes signed axes and zero. Use $\rho(v)=\max(\sum v_i^+,\sum v_i^-)$, $W,U$ the reference exponents, $X_j$ the sum of the four block norms in group $j$. For $2R_w+2R_t$ we have $U=0,\rho(W)\le2$ and at most one nonzero $X_j$, bounded by two. This includes pure $2R_w$ terms by taking the $t$ exponent zero. For $R_w+R_u$ all $X_j$ vanish and $\rho(W),\rho(U)\le1$. Consequently all the refined constraints hold:

* For $g=2$, $X_1,X_2,\rho(U)\le2$, $X_1+X_2+\rho(U)\le4$, $X_1+\rho(U)+\rho(W)\le4$, $X_2+\rho(U)+\rho(W+U)\le4$.
* For $g=3$, $\sum X_j\le4$, $X_1+X_2+\rho(U)\le4$, $\rho(U)\le2$.
* In both cases $\rho(W+U/2)+\rho(U)/2\le2$.

For $P$ these follow since across-group squares contribute $(W,U)=(v,0),(0,v),(-v,v)$ for pairs $12,13,23$ respectively, $\rho(v)\le2$, and only participating groups cost up to two each. Within and modulus terms have no reference cost and total truncated cost at most two.

Counting differences of sums of two entries gives $|2R_w|=271$, $|2R_t|=131$ (separate positive and negative parts in the full zero-sum lattice). Thus at most $J=31^2+4g\cdot271\cdot131$ exponents are added. With Yu's hand one-norm bounds $H=1262908,3642612$ and exponent one-norm limits $D=12,16$, the mean of the $R_i$ is at most $(1+(1+D)(2H+J))/(n+1)$, below $2^{20},2^{22}$ respectively. AM–GM gives $b=860,1298$.

For reproducibility put $a=1-r/2$, $r=\rho(U)/2$. For $g=2$ at $x=X_1/2,y=X_2/2$ the $W$ volume fraction relative to radius two is at most $\min(a,2a-x,2a-y)^5$ by taking the smallest of three translated balls. Integrate the square $x,y\le a$ and the two wings $a<x\le1,y\le2a-x$ and its transpose. For $g=3$ use the radial share $z=(X_1+X_2)/4$ inside $\sum X_i\le4$ and the sheared $W$ ball. The resulting factors are
$$
B=5\int_0^1 r^4\left[a^{37}+32\int_a^1 x^{15}(2a-x)^{21}dx\right]dr,\quad
T=\frac{5\cdot48!}{31!16!}\int_0^1r^4a^5\int_0^a z^{31}(1-z)^{16}dz\,dr.
$$
The unit $\rho$ ball has normalized volume $\binom{2d}d$ by orthant decomposition; normalized volumes multiply for sums of norms by simplex integration. Hence
$$
V_2=\frac{42!\,2^{42}70^8 252^2}{16!^2 5!^2}B,\qquad
V_3=\frac{58!\,4^{48}2^{10}70^{12}252^2}{48!5!^2}T.
$$
The accompanying exact-arithmetic check gives $19+bV/(2K)<443\cdot10^{45},181\cdot10^{66}$ respectively, proving the claims.
