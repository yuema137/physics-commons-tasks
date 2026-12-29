# A microscopic singular-value criterion for on-site order in the SU(4) bag ensemble

Partial result for [PC-90813](https://github.com/OpenRSI-Foundation/physics-commons/issues/6373). Fix any $U>0$, $V=L^3$, and use the real staggered matrix $M$ with the prescribed antiperiodic signs. Write $H_L$ for the question's Milestone sum including both absolute values and the factor $V^{-2}$. Sample the **whole** set $B$ of nonmonomer sites with probability
$$
\mathbb P(B)=Z_L^{-1} U^{V-|B|}(\det M_B)^2.
$$
Almost surely it has equally many even and odd sites. Write $A_B=M_{B_{\rm even},B_{\rm odd}}$ and list its singular values $s_1\le s_2\le\cdots$, padding by infinity, including for the empty set. All finite values are positive.

**Theorem.** Along any sequence of even sides tending to infinity,
$$
H_L\longrightarrow0\quad\Longleftrightarrow\quad
V s_1\longrightarrow\infty\ \text{in probability}.
$$
More precisely, if $\limsup H_L>0$, then on a subsequence, with probability bounded below by a positive constant, there is a connected bag containing at least $cV$ sites with a singular pair of value in $[c/V,C/V]$. Both unit vectors of the pair have inverse participation ratio $\sum_x |v_x|^4\le C/V$. Here $c,C$ may depend on $U$ and the positive limsup. Thus neither rare anomalously small values, nor an accumulation of many larger-scale modes, nor microscopic modes confined to subextensive sets can alone sustain on-site order. No spectral density or regularity of its limit is assumed.

**Comparison.** [Ayyar and Chandrasekharan](https://arxiv.org/abs/1410.6474) study the susceptibilities numerically. [Chandrasekharan, on fermion bags](https://arxiv.org/abs/1412.3532) discusses suppression of exact zero modes and the small-bag mechanism at strong coupling. [Bai, §3.4, (29)–(32)](https://github.com/wwwbxy123/physics-commons-solutions/blob/435c13a03589f661660c86ddae7ca42bb522ecb0/pc-90813/PROOF.md) gives nonnegative determinant sums and equivalence to an auxiliary Ising magnetization, proving absence of order at the two ends. We use those determinant sums. The added estimates control the entire inverse spectrum by a summable rank tail, reduce both channels to one typical-scale test, and force extensive participation even within the intermediate interval. This does not determine whether the microscopic event actually occurs there, prove the Milestone for all $U$, or decide the transition.

## Both channels under a single probability law

Set $D_B=M_B^{-1}$ on nonempty positive-weight sets, extended by zeros off the set; use zero for the empty set. Then
$$
V^2 H_L=\mathbb E\|D_B\|_F^2+
\frac1U\mathbb E\|M_{B^c,B}(M_B)^{-1}\|_F^2+
\frac1U\mathbb E|B^c|. \tag{1}
$$
For distinct $x,y$, expanding the interaction, the same-flavour sum uses sets $F$ containing $x,y$ with factors $\det M_F\det M_{F\setminus\{x,y\}}$ and weight $U^{V-|F|}/Z_L$. These determinants are nonnegative by real antisymmetry. For invertible $M_F$ their ratio (smaller over larger) is $(M_F^{-1})_{xy}^2$ by Jacobi's identity, giving the first term. Zero-weight $F$ contribute nothing here.

For different flavours the product is $\det M_{F\setminus\{x\}}\det M_{F\setminus\{y\}}$ with the same weight. Put $B=F\setminus\{x\}$, so $x\notin B$, $y\in B$. Restrict to invertible $M_B$. The other determinant replaces $y$ by $x$; divided by $\det M_B$ it gives $[(M_{x,B}M_B^{-1})_y]^2$. Indeed opposite parities give zero on both sides. For equal parity this is a single row or column replacement in the bipartite block, whose determinant is squared in the full antisymmetric matrix. The fugacity ratio is $1/U$. This accounts for contributions that would be missed by requiring $M_F$ itself invertible in the mixed channel. Finally at $x=y$ the same-flavour term vanishes and the mixed one is the monomer probability divided by $U$.

Define $X_j=(V s_j)^{-2}$, $X=\sum_j X_j$. Since $\|M\|\le3$ by absolute row and column sums, (1) gives
$$
2\mathbb E X\le H_L\le 2(1+9/U)\mathbb E X+1/(UV). \tag{2}
$$

## Rank tails from complementary minors

For every $k\ge1$, with $e_k$ the elementary symmetric polynomial,
$$
\mathbb E e_k(X_1,X_2,\ldots)
\le V^{-2k} U^{-k}\binom{V/2}{k}^2
\le \frac{(4U)^{-k}}{(k!)^2}. \tag{3}
$$
Indeed $V^{2k} e_k(X_j)$ is the squared Frobenius norm of the $k$th exterior power of $A_B^{-1}$. Each minor in that sum removes $k$ even and $k$ odd sites, collectively $I$, by complementary minors. Its square times $\mathbb P(B)$ equals
$$
U^{-k}\sqrt{\mathbb P(B)\mathbb P(B\setminus I)}
$$
because $(\det M_B)^2=(\det A_B)^4$. For a fixed $I$ sum over $B\supset I$ by Cauchy–Schwarz, using injectivity of deletion. This proves (3).

As $X_j$ decrease, $X_k^k\le e_k(X_j)$, giving
$$
\mathbb E X_k\le \frac{e^2}{4Uk^2},\qquad
\mathbb E\sum_{j>K}X_j\le\frac{e^2}{4UK}.
$$
In particular the expected number of values at most $t/V$ is bounded by $\sum_{k\ge1}\min(1,(et/(2\sqrt U k))^{2k})=O_U(1+t)$, uniformly in volume.

For uniform integrability one needs more than (3) at $k=1$. Write $R=A_B^{-1}$ and $Y=V^{-2}\sum_{i,j}|R_{ij}|^4$. The **fourth** power of each entry times $\mathbb P(B)$ equals $U^{-2}\mathbb P(B\setminus I)$ for the corresponding pair. Summing over all pairs as above gives
$$
\mathbb E Y\le1/(4U^2),\qquad X^2\le Y/4
$$
by Cauchy–Schwarz on at most $V^2/4$ entries. Hence $\mathbb P(Vs_1\le t)\le t^4/(16U^2)$. With $K$ fixed, $\sum_{j\le K}X_j\le K X_1$ converges to zero in probability if $Vs_1\to\infty$ in probability, and is uniformly integrable. The rank tail and (2) then give $H_L\to0$. Conversely $H_L\to0$ forces $\mathbb E X_1\to0$, proving the equivalence.

## What a failure of the Milestone would require

On a subsequence with $\limsup H_L>0$ the equivalence yields, after further extraction, $\mathbb P(Vs_1\le T)\ge p>0$ for finite $T$. By the fourth-power bounds one can impose $Vs_1\ge c>0$ and $Y\le K<\infty$ simultaneously while retaining probability at least $p/2$. Each nearest-neighbour component of $B$ must itself be balanced and invertible; choose a minimizing singular pair in a single component. For its unit vectors $v,w$ write $Rv=s_1^{-1}w$, $R^*w=s_1^{-1}v$. Then
$$
\sum_i |w_i|^4\le s_1^4\sum_i\left(\sum_j|R_{ij}|^2\right)^2
\le s_1^4(V/2)V^2Y\le T^4 K/(2V)
$$
and the same holds for $v$. Each vector needs at least $2V/(T^4K)$ sites by Cauchy–Schwarz. In fact its squared mass on *any* $o(V)$ sites tends to zero uniformly on this event. This proves the stated obstruction.
