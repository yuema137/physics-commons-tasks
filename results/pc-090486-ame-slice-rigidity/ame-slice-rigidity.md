# One Reed–Solomon slice forces rigidity near the minimal-support AME frontier

Partial result for [PC-90486](https://github.com/OpenRSI-Foundation/physics-commons/issues/3637). Use the alphabet of size $q$, a prime power at least 1024. Put $h=\lfloor\sqrt q/2\rfloor$. An array of dimension $k$ means an index-one orthogonal array of strength $k$ with $q^k$ rows. Shortening fixes a symbol in a column and then deletes that column. Equivalence allows arbitrary independent symbol permutations and column permutations. GRS means evaluations of homogeneous binary forms of degree $k-1$ at distinct projective-line points, with nonzero column multipliers.

**Theorem.** Suppose an array of length $N\ge q+1$ and dimension $\lfloor N/2\rfloor$ has **even one** shortening by $j\le h$ columns equivalent to GRS. Then $N=q+1$ and the entire array is equivalent to projective GRS.

Thus the exact maximal party count among supports with even one such slice is $q+1$, attained by the usual projective evaluation construction. In particular every candidate beating this length, even with completely nonlinear encoding, must avoid GRS on **every** slice through depth $h$. This rules out retaining a single such seed while freely redesigning all other slices. It does not establish the unrestricted upper bound.

**Comparison.** [The order-nine result](https://github.com/OpenRSI-Foundation/physics-commons/issues/4587) uses a classification of small nets. [Kokkala–Krotov–Östergård, Theorem III.6](https://arxiv.org/abs/1411.5822) uses linearity of all specified three-variable restrictions over prime alphabets. [Alderson–Bruen–Silverman](https://arxiv.org/abs/math/0507604) study extensions of linear codes by a coordinate at fixed dimension. Here only one slice is prescribed, and undoing a shortening adds a coordinate **and** multiplies the row count by $q$. The input from [Fan, Theorem 1.1.1(ii), v4](https://arxiv.org/abs/2610.31460v4) classifies individual deep holes, not simultaneous choices for the other rows. The key below is that different missing evaluation points cannot be mixed, first within a fiber and then across fibers.

## The deep-hole input

Write $r=N-\lfloor N/2\rfloor$. Since the proposed slice has length at most $q+1$, $N\le q+1+h$. At any intermediate length $n\le q+1$ we have $n\ge q+1-h$, dimension $k=n-r$, and both $k,r$ exceed $q/3$. For $n\le q$ move a missing point to infinity and remove column multipliers, giving the space $C$ of degree $<k$ evaluations on $D\subseteq\mathbb F_q$, $|D|=n$. Write $M=\mathbb P^1(\mathbb F_q)\setminus D$, $m=|M|=q+1-n$.

Fan's theorem applies here and also at dimension $r-1$ on the same set: $q-n+\sqrt{q\ln(4q)}\le q/6$ (divide by $q$ and bound at 1024), and neither dimension nor redundancy is 2 or 3. Thus every word at distance $n-k$ from $C$ is, modulo $C$, a nonzero multiple of exactly one of
$$
g_\infty(x)=x^k,\qquad g_b(x)=1/(x-b)\quad(b\in M\setminus\{\infty\}).
$$
Uniqueness of the direction also follows by clearing denominators and counting roots.

Equivalently, for a matrix with columns the degree-$(l-1)$ projective evaluation vectors at $D$, an extra column preserving independence of every $l$ columns must be projectively one of the missing points, when Fan applies at dimension $n-l$. Indeed its kernel code is a scaled degree-$<n-l$ evaluation code (Lagrange interpolation gives multipliers $1/\prod_{y\ne x}(x-y)$). A preimage of the extra column must have distance $l$ from the kernel, since fewer than $l$ columns cannot span it. There are at most $m$ projective syndromes by the classification, and the $m$ missing points already work by Vandermonde. In particular a full projective curve of length $q+1$ cannot be extended at these middle dimensions: delete one point first and apply the same argument at length $q$, where the deleted point is the only possibility.

## Undoing one shortening

Let a parent of dimension $k+1$ and length $n+1$ have the indicated GRS slice at symbol zero of the new column. Extend the slice relabelings to the whole parent. Delete the new column without fixing it to get $P$, with $q^{k+1}$ distinct rows. Each row outside $C$ agrees with any row of $C$ in at most $k$ places, and interpolating on any $k$ places attains $k$. Thus each outside row has a direction $b\in M$ as above. If $n=q+1$ this is already impossible: a parity-check matrix of projective GRS is itself a scaled projective evaluation matrix of dimension $r$ (by homogeneous interpolation, or summing products of degrees totaling at most $q-1$ over the field and including infinity). The outside syndrome would extend that full curve, just ruled out. Hence take $n\le q$.

### Selecting coordinates

For each nontrivial complex multiplicative character $\chi$ consider the columns of functions on $D$
$$
v_b(x)=\chi(1/(x-b)),\qquad v_\infty(x)=1.
$$
There is a common subset $R\subset D$ of size $r-1$ on which these $m$ columns have full rank for **every** such character. To see this, on the whole affine field extend the finite-pole columns by zero at the pole. Distinct finite columns have inner product $-1$ by the fractional-linear change of variable; each has squared norm $q-1$ and is orthogonal to the constant column. Hence the full Gram matrix is at least $(q-m)I$. Deleting the $m-1$ missing affine rows subtracts a positive matrix of trace at most $m(m-1)$, so the remaining Gram matrix is at least $(q-m^2)I\ge(3q/4)I$.

Sample $r-1$ times independently from $D$. For a current nullspace of dimension $u$, the squared norms of row functionals restricted to this space sum to at least $3qu/4$, and each is at most $m$. Thus the chance of lowering the nullity by one at the next sample is at least $3u/(4m)$. The expected final nullity is at most $m\exp(-3(r-1)/(4m))$. Summing over characters gives less than one: $qm\exp(-3(r-1)/(4m))\le q^{3/2}\exp(-0.74\sqrt q)<1$ for $q\ge1024$. Remove duplicate samples and pad to size $r-1$.

### A common direction

Put $J=D\setminus R$, of size $k+1$. Fix any $k$ coordinates $S\subset J$ to arbitrary values. The resulting fiber in $P$ has $q$ rows, exactly one of them a word $f$ of $C$. Subtract $f$. Each remaining row vanishes on $S$, so at $x\notin S$ it has the form
$$
\prod_{s\in S}(x-s)\cdot c\,w_b(x),\quad
w_b(x)=1/(x-b),\quad w_\infty(x)=1,\quad c\ne0.
$$
Indeed multiply by the denominator, if present, and use the $k$ roots. For each $b$ let $E_b$ be the set of its coefficients $c$; there are no repetitions within a direction. For every $x\in R$, the scaled sets $w_b(x)E_b$ partition $\mathbb F_q^\times$, because projection on $S\cup\{x\}$ is bijective. Applying $\chi$ and summing gives
$$
\sum_b v_b(x)\sum_{c\in E_b}\chi(c)=0.
$$
Full rank forces every inner sum to vanish for every nontrivial character. Fourier inversion on the multiplicative group makes each indicator constant. Exactly one direction therefore occurs in this fiber.

Index $P$ by its $J$-values. Each axis line in this grid has one point of $C$ and a common direction on all others. In a coordinate two-plane the $C$ points form a permutation matrix. The incidence graph of horizontal and vertical lines joined at non-$C$ points is a complete bipartite graph minus a perfect matching, hence connected. Thus all lines in that plane have the same direction. Parallel lines can be linked by moving one fixed coordinate at a time, so the direction $b$ is global.

### Recovering the deleted column

By size, $P=C+\mathbb F_q g_b$. After multiplying by $x-b$ for finite $b$ (no change for infinity), this is the full degree-$\le k$ evaluation space on $D$, and the zero slice is the hyperplane $L_b=0$ of evaluation at $b$ (leading coefficient for infinity). Denote the restored symbol as a function of the polynomial by $F$.

For any nonzero symbol $z$, expand $1_{F=z}$ in additive characters on the coefficient space. Use frequencies $\lambda$ that are field-linear functionals composed with a fixed nontrivial additive character; these exhaust the characters by nondegeneracy. For every $k$-set of evaluation positions the indicator sums to one along each fiber of those evaluations. Hence a nonzero frequency in its support cannot lie in the span of any such $k$ evaluations: it would be constant along the fibers and summing over the quotient would give zero Fourier coefficient. By the extra-column criterion above with $l=k+1$, all remaining frequencies lie on lines $\mathbb F_q L_a$ for $a\in M$.

Restrict to $L_b=0$, where the indicator vanishes. The nonzero frequencies from all lines other than $b$ restrict to distinct nontrivial characters, since any three different evaluations are independent and the annihilator of this hyperplane is $\mathbb F_q L_b$. Their coefficients must vanish. Thus every indicator depends only on $L_b$, and equal symbol counts force $F$ to be a permutation of $L_b$. The parent itself is equivalent to GRS.

Undo the prescribed shortenings in reverse order. Each step is forced until length $q+1$, and a further step is impossible. Conversely at length $q+1$ every choice of $\lfloor(q+1)/2\rfloor$ evaluations is bijective by the root bound. Equal amplitudes on the resulting rows give all required maximally mixed reductions: every projected word occurs once and complementary coordinates distinguish the rows. The support is exactly $q^{\lfloor(q+1)/2\rfloor}$, without ancillas.
