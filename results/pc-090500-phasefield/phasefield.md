# Fixed phases and the usable field of an exactly returned catalyst

Partial results for [Qingyun Qian's revised single-qubit problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/3705). Use its full diamond error, worst-input expected total T cost, almost sure termination and pure branchwise return. Write $z=e^{i\theta}$, $L=\log_2(1/\epsilon)$, $K=\mathbb Q(\zeta_8)$.

**Without a catalyst** there is a fixed-target dichotomy:

* Exactly the unit phases in $K$ admit exact finite-expected-cost synthesis.
* For **every** other fixed phase, $\limsup C_\varnothing(\theta,\epsilon)/L\ge50/251$. For every algebraic phase outside $K$ this holds for the **lower** limit too.
* The lower limit can be zero for an inexact phase. In fact on a dense residual set the lower limit is zero and the upper limit is the full worst-angle coefficient $c_\varnothing$. Thus one may move the supremum outside the limsup and even use a single fixed angle, though not in general replace that limsup by a limit.

**With a fixed bank** replace $K$ in the dichotomy by the field $F$ below and divide the lower constants by $d=[F:K]$. The worst-angle lower limit is at least $100/(251d)$. If $F=K$, then uniformly in angle and accuracy
$$
0\le C_\varnothing-C_B\le O_B(1),\qquad c_B=c_\varnothing .
$$
This includes banks with arbitrarily large multiplier-field degree. Conversely, if $F\ne K$ there is a fixed phase at which the bank saves order $L$ cost. We also characterize exactly when the normalized lower limit vanishes by a Diophantine approximation condition.

**Comparison.** [Motlagh and Azad, Appendix B](https://arxiv.org/abs/2612.13839) prove worst-angle and angle-average lower bounds by population and singlet tests. [Denis Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/4380) introduces the multiplier field $E$ and typical branches; [Qingyun Qian](https://github.com/OpenRSI-Foundation/physics-commons/issues/5614) gives $100/(251[E:K])$ for the worst-angle lower limit. Neither a moving hard target nor an average bound implies a result for every fixed nonexact phase. We use both authors' branch estimates, not a new collision exponent. The normal-matrix viewpoint is related to [Amy et al., Theorem 1](https://arxiv.org/abs/2305.07720) on linear catalytic embeddings. Here necessity is for individual adaptive instruments with a prescribed bank, not an assumed embedding of an entire gate set. We do not determine the numerical worst-angle coefficient.

## 1. Which multipliers can survive termination?

Let $V$ be the smallest complex subspace defined over $K$ containing the bank vector $B$ (intersect the kernels of all $K$-rows killing it). Its orthogonal projection is over $K$ by the Gram formula. A $K$-linear matrix killing $B$ kills $V$. Put $W=\operatorname{span}_K\{B_j\}$ and $E=\{\lambda:\lambda W\subset W\}$, a finite extension by injectivity of nonzero multiplication. Each $\lambda\in E$ is represented by a unique matrix $X_\lambda$ over $K$ on $V$ with $X_\lambda B=\lambda B$: express each $\lambda B_j$ in the given coordinates, then restrict to $V$. The image lies in $V$ by testing the defining rows. Uniqueness gives a unital field representation. Define
$$
F=\{\lambda\in E:X_\lambda^\dagger B=\bar\lambda B\}.
$$
The adjoint on $V$ is over $K$, so for these elements $\bar\lambda\in E$ and $X_\lambda^\dagger=X_{\bar\lambda}$. Addition, multiplication and inversion show that $F$ is a conjugation-stable field and its representation preserves adjoints.

Fix the random seed and refine all terminal histories to individual Kraus maps, resolving discarded systems in computational bases. Circuit matrices are over $K$ with the usual gate phases. Almost surely in the seed we have termination and return for a basis of data inputs, hence by linearity and contractivity for their span. In particular, for each fixed basis input, with terminal history and output basis label jointly indexed by $j$, the bank matrices $M_j$ satisfy
$$
\sum_j M_j^\dagger M_j\le I,\quad M_jB=\lambda_jB,\quad \sum_j|\lambda_j|^2=1 .
$$
Zero vectors are included. These facts also hold for a fixed stabilizer test input. On $V$ these maps are $X_{\lambda_j}$, $\lambda_j\in E$.

**Claim:** all $\lambda_j\in F$. The family on $V$ has a simultaneous eigenbasis, since it commutes and each matrix satisfies a separable polynomial in characteristic zero. For any unit common eigenvector $v$ with eigenvalue list $\mu$, contractivity gives $\|\mu\|_2\le1$. The stacked map is isometric on $B$ and therefore preserves its inner products with all vectors (apply its positive defect to $B$). Thus
$$
\langle B,v\rangle=\langle B,v\rangle\sum_j\bar\lambda_j\mu_j .
$$
Whenever the overlap is nonzero, Cauchy forces $\mu=\lambda$. Testing the adjoint equation against the eigenbasis proves the claim. No termination hypothesis on a conjugate bank is needed.

If $F=K$, every restriction is scalar. Consequently one can substitute **any** unit vector in $V$ for the bank, with identical terminal maps on the data, branch probabilities and costs on every input including references. Choose a nonzero $K$-vector in $V$ and prepare its normalized ray at constant expected cost: clear denominators and write its coordinates as sums of eighth roots of unity. Prepare a uniform superposition over a power of two labels, compute a coordinate and phase for each summand by a finite reversible table and phase gates, flag unused labels, then postselect the used flag and the uniform label state. Repeat offline on failure. The resulting bank is internal workspace, discarded and reset at the end. This proves the additive comparison. If $V$ contains a computational basis vector there is no overhead.

For example take $r=2^b$ and $B$ proportional to $(1,\alpha,\ldots,\alpha^{r-1})$ with $\alpha=3^{1/r}$. The polynomial $X^r-3$ is Eisenstein at a prime above 3 in $K$ (only 2 ramifies), so $V$ is full and $[E:K]=r$. The conjugate columns replacing $\alpha$ by $\omega\alpha$ for $\omega^r=1$ are an eigenbasis for all multiplication matrices by applying the embeddings to the unnormalized column. Each overlaps the original column since the geometric sum has ratio $\alpha^2\omega$ of modulus greater than one. Hence every element of $F$ has all conjugates over $K$ equal and belongs to $K$. These banks save **no cost at any precision**, even though the previous degree penalty is maximal.

## 2. Exact phases and their cost

On the plus input an exact channel has only the target ray on nonzero terminal histories, so the ratio of two output amplitudes gives $z\in F$. Conversely for $z\in F$, $|z|=1$, the matrix $X_z$ is unitary on $V$. Extend it by identity on the orthogonal complement and control it on the data bit. The resulting unitary $U$ is over $K$ and implements the phase with exact bank return.

Any such fixed-size $K$-unitary can be executed with expected cost $O_B(1+\log_2 H(z))$ here, with $H$ absolute multiplicative Weil height. Indeed choose an integer $D\ge1$ clearing the entries of $U$ into $\mathbb Z[\zeta_8]$. One can take $\log D=O_B(1+\log H(z))$: in a fixed $K$-basis of $F$ the coordinates of $z$ are relative traces of $z$ times fixed trace-dual elements. Each coordinate has height bounded by a constant times a fixed power of $H(z)$ by the sum and product height inequalities, as do the entries of the linear representation and extension. An entry's primitive minimal polynomial leading coefficient clears it to an algebraic integer and is at most its height to its degree. Multiply these finitely many denominators.

Take the least $k$ with $2^k\ge D$ and write $4^k-D^2=\sum_{i=1}^4 a_i^2$ by four squares. Implement the isometry with stacked blocks
$$
2^{-k}(DU,\ a_1I,\ a_2I,\ a_3I,\ a_4I)^{\rm column}
$$
and zero padding. All entries are in $\mathbb Z[1/\sqrt2,i]$. The [Giles–Selinger column reduction, Lemmas 4–5 and Theorem 1](https://arxiv.org/abs/1212.0506) works directly on these orthonormal columns: reduce each to its coordinate vector using the remaining rows, then reverse the operations. At fixed dimension each denominator level uses a bounded number of elementary operations, each increasing other denominator exponents by at most a constant. Induction over the fixed column count gives $O_B(1+k)$ gates. The additional synthesis ancillas are clean. Measuring the block label succeeds with probability $D^2/4^k>1/4$; each failure is scalar identity, so reset the label and repeat. This counts all attempts, leaves the input untouched on failure and returns the bank on every terminal history.

## 3. Typical output height

Use the [fixed Titov reduction, Sections 3–4](https://github.com/DTitovAI/physics-commons-research/blob/799558b282cb4d7dfd726451b7bfd5d174358d2c/pc-90500-branch-count/proof.md) and [Qian's fixed collision estimate and two-input charging argument](https://github.com/QingyunQian/OpenProblemHunter/blob/4efe2ae1cfe928e781d6f8be67e19aa1f918d2d4/problems/PC-090500-result/proof.md). We spell out the inputs used. For a stabilizer test input and terminal cost $t$, strip the common factor $\sqrt{2^b w_h}$ from the two output-label matrices on each refined history, with $w_h$ a power of two from fair outcomes. The matrices $M_0,M_1$ so normalized are still over $K$ up to a common removable gate phase in $K$. This scaling preserves membership of the two eigenvalues $\lambda_0,\lambda_1$ in $F$ by Section 1 applied **before** normalization. Put $D_t=(\sqrt2)^{3t}$.

1. Every entry of $D_t M_i\otimes\overline{M_j}$ is integral over $\mathbb Z$ for either pair of labels: normalized stabilizer row dyads are stabilizer projectors times Paulis up to eighth roots.
2. Except on histories of total physical probability $O_B(\xi^t)$ for some $\xi<1$, both matrices and their images fixing $i=\sqrt{-1}$ and reversing $\sqrt2$ have squared operator norm at most $\beta=2^{2b}2^{-at}$, $a=49/200$. Everywhere the bound holds with $a=0$. This is precisely Qian's weighted estimate at each cost, including pruned adaptive trees; a final Hadamard can be included or omitted. It is uniform in the seed and protocol.

Thus for the output ray $P=[\lambda_0:\lambda_1]\in\mathbb P^1(F)$,
$$
H(P)^2=H([\lambda_i\bar\lambda_j]_{i,j})\le D_t\beta,\qquad
\log_2 H(P)\le b+\gamma t/4,\qquad \gamma=3-2a=251/100 .
$$
Indeed the Segre height factors by the local maximum norm, and conjugation preserves absolute height. Scale the four coordinates by $D_t$; they are algebraic integers by the tensor eigenvalue property. At every embedding the unscaled products have modulus at most $\beta$ by the two matrix norm bounds (the other two embeddings of $K$ are ordinary conjugates thereof). Hence the finite factors are at most one and the archimedean ones give the stated bound. The everywhere version uses $\gamma=3$.

The same inputs give the worst-angle lower limit $1/(\gamma d)$ directly: with final Hadamard the nonzero bit-one population is at least $\tfrac12 H(P)^{-4d}$ since $[F:\mathbb Q]=4d$ and the chosen complex place has weight $1/(2d)$. Indeed apply the height bound to $\lambda_0/\lambda_1$. Take $\theta=2\arcsin(\sqrt\epsilon L)$ as in the prior proofs. For $t\le(L-4\log_2 L)/(\gamma d)$ the population is zero or at least $4\epsilon L^2$ for large $L$, outside probability $o(1)$ by summing the tail above $\sqrt L$ and using the everywhere version below. Either population forces infidelity at least $\epsilon L^2$ by the sine double-angle inequality. Mean infidelity is at most $\epsilon/2$, hence the probability of such early stopping vanishes.

## 4. Fixed-target consequences

Use the plus input without the final Hadamard. Write $\Delta$ for pure-state trace distance (half trace norm). Fix $c>0$. Whenever $C_B(\theta,2^{-L})<cL$, for all sufficiently large $L$ there exists a ray $P_L$ such that
$$
\Delta(P_L,[1:z])\le L2^{-L/2},\qquad
\log_2 H(P_L)\le \gamma(c+\delta)L/4+o(L)
$$
for any fixed $\delta>0$. Indeed Markov leaves positive probability below $(c+\delta)L$; the typical-height exceptions above $\sqrt L$ and the distance exceptions by mean squared distance $\le2^{-L}/2$ have vanishing probability. Below $\sqrt L$ use the universal bound. This is a necessary condition, not a postselected implementation.

For distinct $P,Q$ over $F$, the determinant and product formula give
$$
\Delta(P,Q)\ge (2H(P)H(Q))^{-2d}.
$$
In fact divide the local determinant by the product of the two local maximum norms. This ratio is at most one at finite places and at most two at infinite places, and at most $2\Delta$ at the designated complex place. Multiply with normalized place weights.

If the limsup were strictly below $1/(2d\gamma)$, take $c+\delta$ below this threshold and apply the ray condition at every large integer $L$. Consecutive rays must be equal: their separation if distinct is at least $2^{-d\gamma(c+\delta)L-o(L)}$, contradicting the triangle inequality. The eventual constant ray forces $z\in F$. This proves the fixed-target dichotomy.

For algebraic $z\notin F$, use the number-field Roth theorem at one complex place (e.g. Bombieri and Gubler, *Heights in Diophantine Geometry*, Chapter 6): for each $\eta>0$ only finitely many $w\in F$ satisfy $|z-w|<H(w)^{-2d(2+\eta)}$. The weight of that place is $1/(2d)$. Near $[1:z]$ affine and trace distances are comparable. Thus even along a subsequence the ray condition is impossible for $c+\delta<1/(2d\gamma)$, by choosing $\eta$ small enough.

In particular if $F\ne K$, take a real $\alpha\in F\setminus K$ (take the real or imaginary part of an element outside $K$). Then $(1+i\alpha)/(1-i\alpha)$ is algebraic outside $K$, by inverting this transform. Its bank cost is bounded and its bank-free cost is $\Omega(L)$, and also $O(L)$ by rounding $\alpha$ to $O(L)$ binary places in the same transform and applying Section 2 over $K$. This proves the converse to uniform additive elimination, not a strict inequality of worst-angle coefficients.

More generally, for $z\notin F$ the normalized **lower** limit is zero if and only if there are $w_j\in F$ of unbounded height with $-\log|w_j-z|/\log H(w_j)\to\infty$. Necessity follows by the ray argument along a subsequence with expected cost $o(L)$, cutting at twice the mean plus one and using Northcott finiteness. For sufficiency choose $\omega=1$ or $i$ so $1+\omega z\ne0$. The unit phases
$$
u_j=\omega^{-1}(1+\omega w_j)/\overline{(1+\omega w_j)}
$$
are in $F$, have height at most $4H(w_j)^2$ and differ from $z$ by $O_z(|w_j-z|)$. Section 2 and diamond distance at most $2|u_j-z|$ give the result.

## 5. One fixed angle witnesses the worst limsup

This last assertion uses only dense exact phases of finite expected cost and composition. For any open arc, finitely many translates by exact phases cover the circle (rational points on the unit circle suffice). Hence the supremum cost on the arc differs from the global supremum by at most an arc-dependent constant. For each $r<c_B$ and each integer $N$, the angles with cost greater than $rL$ at **some** $L>N$ contain a dense open set: in any arc choose a harder angle at error $2^{-L}$ with a fixed margin in the coefficient. A neighborhood inherits the bound at error $2^{-L-1}$ by the triangle inequality, absorbing the one-bit shift. Conversely for each positive $r$ the angles with cost below $rL$ at some $L>N$ contain a dense open set by exact synthesis at dense phases and continuity of the target channel. Intersect the countably many open dense sets for rational thresholds and integer $N$. Baire's theorem gives the asserted residual oscillation for every fixed bank, not an angle-average claim.
