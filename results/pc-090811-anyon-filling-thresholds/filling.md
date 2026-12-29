# Necessity of the two lowest-Landau-level filling thresholds for ideal anyons

Use the unit-density Dirichlet squares, symmetric magnetic gauge and Friedrichs form of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/6368).

**Result.** For $0<\alpha\le1$,
$$
 \liminf_{N\to\infty} E_N(\alpha,B)/N>|B|
 \qquad\text{if}\qquad -2\pi\alpha<B<2\pi(2-\alpha).
$$
Together with [the earlier solution, Theorems 1 and 3](https://github.com/wwwbxy123/physics-commons-solutions/blob/21b1e39a2d7953cc3f7e16d80f30d9dc1e023aea/pc-90811/PROOF.md), this gives an if and only if: the two rays given there are the entire equality set. In particular for the statistics in the question the exact two thresholds in field magnitude are $2\pi(1-1/n)$ on the negative side and $2\pi(1+1/n)$ on the positive side. The previous construction shows sufficiency by confined Laughlin states. Necessity here is for arbitrary states, including sequences that only approach saturation in energy density and need not have any global lowest-level projection bound. The strict inequality compares with $|B|$, **not** with the positive zero-field energy; it does not prove a Meissner cusp.

## Reduction to local zero modes

For $B\le0$ put $\beta=\alpha$, $b=|B|$. For $B>0$ conjugate the wave function and then multiply by $\prod_{i<j}e^{-2i\arg(z_i-z_j)}$ in complex coordinates. This converts the form to statistics $\beta=2-\alpha$ and field $-b$, preserves symmetry and maps the cores bijectively (the phase gradient cancels the added two flux units). Thus $0<\beta<2$. Write $D$ for the transformed derivatives and $P_j=D_{j,1}+iD_{j,2}$. The core commutator gives
$$
 q-bN=\sum_j\|P_j\Psi\|^2
$$
for normalized states. Suppose some sequence of normalized core states has $N\to\infty$ and $q/N\to b$. We show $b\ge2\pi\beta$.

Fix a square $Q$ of side $S$ centered at zero and a concentric square $Q'$ of side $S-4R$, where $R>4$, $S>4R$. Extend states by zero. Sample a square center uniformly in the original square enlarged to side $\sqrt N+2S$. Condition on the labels inside its translated $Q$ and on all exterior positions, using the probabilities from $|\Psi|^2$. Translate back and normalize each nonzero slice, denoting the local state by $f$, the number inside by $k$, and its expected number in $Q'$ by $m(f)$. All exterior statistical potentials in $Q$ are gradients of smooth single-valued phases since the square is simply connected; remove these and the constant magnetic translation term by a gauge, identical for each local particle. For almost every slice no exterior particle lies on the boundary. The slice is symmetric and has no imposed wall condition on $Q$.

Write $q_Q(f)$ and $p_Q(f)$ for the sums of squared local $D$ and $P$ norms respectively, using only the $k$ particles. No commutator identity on the local box is required. Fubini gives
$$
 \mathbb E k\to S^2,\qquad \mathbb E m(f)\to (S-4R)^2,\qquad
 \mathbb E q_Q(f)\to b S^2,\qquad \mathbb E p_Q(f)\to0.
$$
Indeed each particle or its kinetic integrand is included with probability $S^2/(\sqrt N+2S)^2$ and similarly for the inner square.

For fixed $S$ we have $\sup_N\mathbb E k^2<\infty$. The zero-field local Neumann form is bounded below by $c_\beta k(k-1)/S^2$ for normalized slices, by [Lundholm–Seiringer, Lemmas 4.3, 4.5 and 4.8](https://arxiv.org/abs/1712.06218) and subdivision as in §2 of the earlier solution. Explicitly reduce $\beta$ to $\min(\beta,2-\beta)$ at zero field. The linear estimate $c(k-1)_+$ on the unit square applied on a grid of $d^2$ subsquares gives $c d^2(k-d^2)/S^2$ by the same exterior gauge removal, with $d=\max(1,\lfloor\sqrt{k/2}\rfloor)$. Adding the bounded external potential gives $q_Q\ge c_\beta k(k-1)/(2S^2)-C b^2 S^2 k$. The vacuum is assigned zero energies.

For fixed $k$ and bounded $q_Q$, normalized slices form a relatively compact set in $L^2(Q^k)$. Indeed their moduli are bounded in $H^1$ by diamagnetism, so along a subsequence they converge strongly in $L^2$, controlling mass near collisions and walls. Off those sets the potential is locally bounded, and ordinary interior Rellich compactness followed by exhaustion gives strong convergence of the states. The limit has finite covariant kinetic integral off collisions by lower semicontinuity. If $p_Q\to0$ it satisfies $P_j f=0$ there for every $j$.

## A density inequality for local zero modes

For any such normalized zero mode,
$$
 |f|^2=e^{-b\sum_j |z_j|^2/2}\prod_{i<j}|z_i-z_j|^{2\beta}|F(z)|^2
$$
with $F$ holomorphic throughout $Q^k$. Indeed dividing $f$ by the positive square root of the explicit factors gives the Cauchy–Riemann equations off the diagonals. Near a single diagonal use relative coordinate $w=z_i-z_j$ and the midpoint. Symmetry gives only even Laurent powers of $w$. Factoring out all smooth nonvanishing weights locally, the relative radial derivative of $|w|^\beta F$ is square integrable: the mutual flux is tangential, the remaining potentials and derivatives of the smooth factors are bounded. A Laurent term of degree $l\le-2$ would give the divergent radial integral $(\beta+l)^2\int_0^\epsilon r^{2(\beta+l)-1}dr$ by angular orthogonality. Thus all negative coefficients vanish (first almost everywhere in the other variables, then identically). The remaining intersections of distinct diagonals are removable by Hartogs extension in complex codimension at least two.

Put $K_R(x)=\log^+(R/|x|)$. Move just particle $i$ around a circle of radius $R$ centered at its position in $Q'$. Jensen's formula in this variable yields, almost everywhere under $|f|^2$,
$$
 2\beta\sum_{j\ne i} K_R(z_i-z_j)
 \le bR^2/2+\fint_0^{2\pi}
 \log\frac{|f(z_1,\ldots,z_i+Re^{it},\ldots)|^2}{|f(z)|^2}\,dt .
$$
The Gaussian contributes $-bR^2/2$, the bracket factors give the displayed logarithms and the holomorphic factor has nonnegative mean log increment. Integrate over configurations with $z_i\in Q'$ against $|f|^2$. The log term contributes at most one by $\log u\le u$ and translation inside $Q$. Summing and keeping only inner pairs gives
$$
 2\beta\,\mathbb E_f\sum_{i\ne j:\ z_i,z_j\in Q'} K_R(z_i-z_j)
 \le (bR^2/2+1) k. \tag{1}
$$

For any $h$ points in $Q'$ their ordered distinct-pair sum on the left before multiplication by $2\beta$ is at least
$$
 \frac{\pi(R-4)^2}{2S^2}h^2-C(1+\log R)h . \tag{2}
$$
To verify this, smear each by uniform probability on a unit disk and periodize $K_{R-4}$ on the square torus of side $S$. Its Fourier coefficients are nonnegative: distributionally $-\Delta K_a=2\pi(\delta_0-\sigma_a)$ with $\sigma_a$ uniform probability on the radius-$a$ circle. Its integral is $\pi a^2/2$. Keeping only the constant Fourier mode in the smeared quadratic form gives the first term in (2). There is no image interaction by the margin of $Q'$, and each self term costs at most $C(1+\log R)$ by integrability. For a distinct pair at distance $d\ge R-2$ the smeared term is zero. Otherwise all displaced distances are below $R$, so $\log(R/|x-y|)$ majorizes the smeared integrand. The superharmonic mean inequality twice bounds its average by $\log(R/d)$, proving (2).

Consequently Jensen's inequality on the random inner count yields
$$
 m(f)^2\le A k,\qquad
 A=\frac{S^2[bR^2/2+1+C\beta(1+\log R)]}{\beta\pi(R-4)^2}. \tag{3}
$$

## Passing back to approximate saturation

For any fixed $M$ restrict to slices with $k\le M$, $q_Q\le M$. On this set $m(f)\le\sqrt{Ak}+o(1)$ uniformly as $p_Q\downarrow0$: otherwise the compactness above gives a normalized zero mode contradicting (3), since the inner count is a bounded multiplication operator for fixed $k$. The probability that $p_Q$ exceeds any fixed positive tolerance tends to zero. The discarded expectation of $m(f)\le k$ on $\{k>M\}\cup\{q_Q>M\}$ tends to zero uniformly as $M\to\infty$ by the second moment and Markov's inequality. Taking expectations, first passing to the thermodynamic limit, then removing the cutoff, gives
$$
 (S-4R)^2\le \sqrt A\, S .
$$
First send $S\to\infty$ at fixed $R$, then $R\to\infty$. This forces $1\le b/(2\pi\beta)$ after squaring. Thus no saturating sequence exists below the threshold. The global commutator lower bound and core approximation give the claimed strict liminf.
