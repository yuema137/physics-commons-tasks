# An obstruction to saturating the amplitude-damping bound by count splitting

**Partial result for [the two-way quantum capacity problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/3031).** Fix decay $0<p<1$, put $\eta=1-p$, and use binary logarithms. The sector upper bound is
$$
B=\max_{0\le a\le1} [h(\eta a)-a h(p)]
=\log(1+\eta p^{p/\eta}),
$$
where $h$ is binary entropy. The ordinary LOCC capacity is not determined here.

The [accepted recursive construction](https://github.com/OpenRSI-Foundation/physics-commons/issues/3269) exceeds $0.93B$ throughout the open interval. [Pirandola v3](https://arxiv.org/abs/2611.29650v3), Appendix J, improves the half-damping value to about $0.307$ versus $B\simeq0.322$, including coherent counts at one or two losses. Comparisons of selected trees do not decide whether optimizing the trees at unbounded block size closes the gap. We show that **even the supremum over all block sizes and all exact-count trees, with arbitrary bounded-size or dilute-loss terminal improvements, is strictly below $B$**. The gap need not be uniform in $p$ or in the allowed terminal size. The restriction is on the recursion, not a new upper bound on general LOCC.

## Model and result

Start as in [Zhang and Cui, Sections 2–4](https://github.com/DelicateNorman/pc-90327/blob/74797320bf36d8e339a2a60f4683a76db141e62b/submission/proof.md) or Pirandola (J10)–(J14). A block of $n$ uses with $m$ excitations gives $k\sim{\rm Bin}(m,\eta)$ survivors. Conditional on $k$, the purification is uniform over partitions into holes, survivors and losses of sizes $n-m,k,m-k$, respectively, one register per part (Alice complements her label). Write
$$
z=((n-m)/n,k/n,(m-k)/n),\qquad
U(n,m,k)=\log\frac{\binom nk}{\binom mk}.
$$
The sector relative entropy bound $U$ is from Pirandola, Appendix C. It is invariant under exchanging the first two parts, i.e. $(m,k)\mapsto(n-k,n-m)$.

Use either orientation at each node. An exact split chooses $d$ sites containing $i$ excitations by the compatible-subset instrument. The two children have labels $(d,i,J)$ and $(n-d,m-i,k-J)$, with
$$
P(j)=\Pr(J=j)=\binom ij\binom{m-i}{k-j}/\binom mk .
$$
Allow all feasible $i$, both parts nonempty, and arbitrary history-dependent choices. The children are tensor factors conditional on the reports, since restricting the partition to each part gives two independent uniform sums. A terminal can take zero or the better-direction direct hashing yield
$$
H=\left[\log\frac{\max(\binom nm,\binom nk)}{\binom n{m-k}}\right]_+ .
$$
This is a rule for the credited yield, not a converse on all one-way codes.

**Theorem.** There exists $\epsilon>0$ depending only on $p$ such that for any fixed finite $M$ the following enlarged recursion has mean yield per use at most $B-\delta(p,M)$ for some $\delta(p,M)>0$. At every node with $n\le M$ **or** $\min z\le\epsilon$, allow immediate credit of the entire $U$. This includes arbitrary terminal processing there, since relative entropy is subadditive even for pooling such factors. Elsewhere use exact splits or the terminal rules above. Mixtures and time sharing of initial blocks obey the same bound.

Thus the result includes the published one- and two-loss coherent subtrees **without** a size cap (increase $M$ to at least $2/\epsilon$). More generally, even allowing exceptional stops for full $U$ in the remaining region, approaching $B$ requires a positive fraction of the original sites in expectation at such stops, for every fixed $M$. This last statement concerns replacing subtrees, not operations that bypass the sector representation.

## A uniform cost in the interior

For a split let $Q(j)=\binom dj\binom{n-d}{k-j}/\binom nk$. Substitution gives the exact deficit
$$
U-\mathbb E(U_1+U_2)=D(P\Vert Q).
$$
Here $P$ is supported where $Q>0$. Relabel the children so $d\le n/2$. For each fixed $\epsilon>0$, on $\min z\ge\epsilon$ and all sufficiently large $n$ we claim
$$
D(P\Vert Q)\ \ge\ c_\epsilon\,[1+(i-ad)^2/d],\qquad a=m/n,\quad b=k/n. \tag{1}
$$
The mean shift is $\Delta=(b/a)(i-ad)$. Under $Q$, $J$ samples $d$ zero-one entries without replacement from a population of mean $b$. The centered natural exponential moment at $u$ is at most $\exp(du^2/8)$: the mean product of $d$ distinct exponentiated entries is at most the $d$th power of their mean by Maclaurin's inequality, then apply Hoeffding's lemma. The entropy variational bound with test $u(J-bd)$ gives $D\ln2\ge 2\Delta^2/d$ by optimizing $u$.

For the constant term, suppose along a sequence $n\to\infty$ the divergence tends to zero. Then $\Delta=o(\sqrt d)$ and total variation tends to zero by Pinsker. Under both laws $W=(J-bd)/\sqrt d$ has uniformly bounded fourth moment: the same exponential estimate holds around the respective mean under $P$ with sample size $i\le d$ from $m$ entries, and the standardized shift tends to zero. Thus the second moments of $W$ must agree up to $o(1)$, by truncation. But the hypergeometric variances give
$$
\frac{\mathrm{Var}_Q J-\mathrm{Var}_P J}{d}
=b(1-b)\frac{n-d}{n-1}
-\frac{i}{d}\frac ba(1-b/a)\frac{m-i}{m-1}
=b^2(1/a-1)(1-d/n)+o(1).
$$
Indeed $i/d=a+o(1)$ even for bounded $d$. The last expression stays positive uniformly, and the squared standardized shift is negligible. This contradiction proves (1). The interior requirement matters: for $k=1$ and $i=ad$ the two laws coincide.

## Charging a whole tree

Let $a_*$ maximize $h(\eta a)-a h(p)$. It is unique and interior by strict concavity, positive maximum and zero endpoint values. Choose $\epsilon$ so $z_*=(1-a_*,\eta a_*,pa_*)$ has all coordinates above $2\epsilon$. Take a smooth function $0\le f\le1$ on the simplex, invariant under the first-two swap, supported in $\min z>\epsilon$ and equal to one on $\min z\ge2\epsilon$ (multiply three smooth cutoffs). Put
$$
T(n,z)=(n-N)_+ f(z)
$$
for a fixed integer $N\ge M$ large enough for (1) and the hashing estimate below.

At an interior split $nz=dz_1+(n-d)z_2$ in the chosen orientation. Taylor's inequality with bounded Hessian cancels the first-order terms, giving
$$
T-\mathbb E(T_1+T_2)
\le 2N+C_f\,\mathbb E[d\|z_1-z\|^2+(n-d)\|z_2-z\|^2]
\le 2N+C'_f[1+(i-ad)^2/d].
$$
For the first inequality trimming the children costs at most $2N$. For the second, the quadratic sum is at most twice its first term, bounded by a constant times $[(i-ad)^2+(J-bd)^2]/d$; use $\mathrm{Var}_P J\le d$ and the mean shift. In particular even peeling tiny pieces cannot evade the charge. When $T=0$ no positive drop is possible.

For hashing, writing $l=m-k$, the deficit $U-H$ is the minimum of $U$ and
$$
\log\frac{\binom nl}{\binom{n-k}l},\qquad
\log\frac{\binom nl}{\binom ml}.
$$
These follow by cancellation. Each of the three is at least $\epsilon n\log(1/(1-\epsilon))$ in the interior, by comparing successive factors of the binomials. Full-credit terminals have $T=0$.

It follows that for sufficiently small fixed $\lambda>0$ the function $U-\lambda T$ dominates terminal credits and dominates its expected sum on the children, by (1). Induction gives this bound on the entire expected yield, also when scheduling splits across several factors adaptively by summing the potentials. With exceptional full-credit stops add at most $\lambda$ times their expected total size, since $T\le n$.

## Strict separation after optimizing input blocks

For a uniform weight-$m$ input string $X$ and its classical surviving string $Y$, $\mathbb E_k U=I(X;Y)$: given $k$, the two entropies of $Y$ unconditionally on $X$ and conditionally on $X$ are the two log binomials, and $k$ is independent of $X$. Hence
$$
\mathbb E_k U/n\le h(\eta a)-a h(p)\le B
$$
by entropy subadditivity and independent damping. For each finite block the comparison with $B$ is strict: endpoints give zero, and for $0<m<n$ the output bits cannot be independent since all have positive mean but never all survive.

If the normalized root bounds $\mathbb E[U-\lambda T]/n$ tended to $B$, finite-block strictness would force $n\to\infty$, then uniqueness forces $a\to a_*$. Binomial concentration gives $z\to z_*$ in probability, so $\mathbb E T/n\to1$, contradicting the fixed subtraction $\lambda\mathbb E T/n$. This proves the uniform gap. With exceptions the normalized bound becomes $B-\delta+\lambda\,\mathbb E[\text{exceptional sites}]/n$. This proves the necessity assertion as well.

The obstruction does not cover coherent alternatives at extensive counts in large interior sectors, general quantum processing of interior leaves, or arbitrary LOCC circuits. Whether the sector ceiling is attainable by such means remains open.
