# Removing the two cutoffs in the thermal Fröhlich Kubo measure

Partial result for [PC-90810](https://github.com/OpenRSI-Foundation/physics-commons/issues/6360). Use exactly its Hamiltonians and fold the positive even Kubo–Mori spectral measure onto $[0,\infty)$, retaining both signs' weights. Denote it by $\nu_{L,\Lambda}$, so the regularized mobility is its integral against $\eta/(\eta^2+\omega^2)$.

**Theorem.** At every fixed $\alpha,\beta>0$ these measures have a unique probability limit $\nu$ both in the prescribed iterated limit and jointly as $L,\Lambda\to\infty$. The inner $L$ limit exists for each fixed cutoff. With $h=2\pi/\beta$ the mobility after the $L$ limit satisfies, for $\Lambda\ge 3$, $0<\eta\le h/2$,
$$
|\sigma_{\infty,\Lambda}(\eta)-\sigma(\eta)|
\le \frac{C_{\alpha,\beta}}{\eta}
 \left[(1+\log\Lambda)^{-\eta/h}+\Lambda^{-1/2}\right],
\qquad
\sigma(\eta)=\int\frac{\eta}{\eta^2+\omega^2}\,d\nu .
$$
Thus even absolute errors vanish, for example, for $\eta=h/\sqrt{\log\log\Lambda}$ as $\Lambda\to\infty$. Moreover
$$
\nu((R,\infty))\sim \frac{8\alpha}{9\pi}\coth(\beta/2)R^{-3/2}.
$$
No density assumption is needed. In particular all spectral moments of positive order below $3/2$ are finite and all at or above it diverge.

**Scope and comparison.** [Mishchenko et al.](https://arxiv.org/abs/1812.10336) give the diagrammatic Matsubara estimator and predict a high-frequency optical mobility $2\alpha\coth(\beta/2)/(3\omega^{5/2})$ by short intervals without vertex corrections. The tail above matches its integral in the question's normalization ($2/\pi$ times the positive-frequency optical weight). We justify the suppression of all off-diagonal chord terms, control arbitrary ultraviolet momenta uniformly in the volume, and give a quantitative continuation from cutoff Matsubara data to shrinking positive probes. The question's sum rule alone does not ensure either convergence or absence of spectral weight escaping to infinity. This eliminates the two inner liminf/limsup ambiguities, **not** the DC ambiguity. The estimate is not uniform down to zero at a fixed cutoff. We do not interchange weak coupling with DC, obtain a DC bound, or decide the activation milestone.

## 1. A positive momentum integral

Let $d=2\pi/L$, $c=2\sqrt2\,\pi\alpha/(2\pi)^3$ and
$$
D(r)=\frac{e^{-r}+e^{-(\beta-r)}}{1-e^{-\beta}},\qquad 0\le r\le\beta .
$$
Take $N$ labeled chords $(s_i,t_i,k_i)$ with $0<s_i<t_i<\beta$ and momenta in the question's cutoff set. Write $Q(u)=\sum_i k_i{\bf1}_{(s_i,t_i)}(u)$, $P(u)=p+Q(u)$, $p\in d\mathbb Z^3$. Use the following unnormalized positive measure summed over $N\ge0$:
$$
\frac{d^3\sum_p}{N!}\exp\left(-\tfrac12\int_0^\beta|P|^2\right)
\prod_i\left[c\,D(t_i-s_i)\,ds_i\,dt_i\,d^3
\sum_{k_i}\frac1{|k_i|^2}\right].
$$
The sums act on the entire integrand. With expectation under its normalization and $\xi_n=nh$,
$$
C_n:=\frac1{3\beta}\mathbb E\left|\int_0^\beta P(u)e^{i\xi_n u}du\right|^2
=\begin{cases}
\nu_{L,\Lambda}([0,\infty)),&n=0,\\
\displaystyle\int\frac{\omega^2}{\omega^2+\xi_n^2}\,d\nu_{L,\Lambda},&n\ge1 .
\end{cases} \tag{1}
$$

Indeed expand the thermal trace in the momentum and oscillator number basis, changing all oscillator signs first to make the off-diagonal entries of $-H$ nonnegative. The free electron propagates with momentum $P$ between jumps. Wick pairing the thermal oscillators gives opposite shifts at paired endpoints. For a prescribed first shift $k$, annihilating mode $k$ first contributes $e^{-r}/(1-e^{-\beta})$, creating mode $-k$ first contributes $e^{-(\beta-r)}/(1-e^{-\beta})$. The free phonon trace cancels. Ordering the endpoints and summing pairings gives the displayed $1/N!$ on independently labeled ordered pairs. Inserting two diagonal momenta at arbitrary times gives their path product. Time translation of the trace removes one integral with factor $\beta$, and integrating the remaining imaginary-time correlation in an energy basis gives (1), pairing opposite energy differences.

For justification one can compress to increasing finite boxes of the free basis before the ordered expansion. The nonnegative matrix path sums for the trace and insertions of absolute momentum increase to the full sums. The compressions converge in strong resolvent sense on the free core, and their fixed-time heat traces converge by min-max and the uniform form bound $H\ge H_0/2-C_{L,\Lambda}$, with $H_0$ free. Thus heat operators extended by zero converge in trace norm at positive times (positive strong convergence with convergence of traces). This identifies the sums for bounded diagonal insertions. For unbounded insertions the integrated absolute path products are bounded by $\beta\int|P|^2$ on each path, integrable by §2. On the operator side one may truncate momenta first: the time-integrated thermal quadratic form of a discarded self-adjoint part $A$ is bounded by $\beta\,{\rm Tr}(e^{-\beta H}A^2)$ by the logarithmic mean inequality, tending to zero for the momentum tails. Cauchy–Schwarz handles mixed terms. In the full positive sums the free oscillator pairing is valid at each finite order, by the Gaussian thermal Wick identity or differentiation of the oscillator generating function.

## 2. Uniform domination and removal of cutoffs

All following bounds allow replacing $1/2$ in the exponential by $1/4$, hence absorb the observable in (1) uniformly in $n$. First sum over $p$ by completing the square. The translated Gaussian sum times $d^3$ is bounded uniformly for $d\le1$ (and for each fixed $d$). What remains is bounded by a constant times
$$
\exp(-\kappa\|\sum k_i b_i\|_2^2),\qquad
b_i={\bf1}_{(s_i,t_i)}-(t_i-s_i)/\beta,\qquad \kappa=1/4 .
$$
Orthogonalize the time functions in label order. The squared residual length $a_i$ of $b_i$ perpendicular to the preceding span is at least $\delta_i/2$, where $\delta_i$ is the distance on the time circle from $s_i$ to the nearest earlier endpoint or to $t_i$. Indeed on the two arcs of length $\delta_i$ next to $s_i$ the approximant is constant and the target has a unit jump. Completing each square (equivalently using the triangular Gram–Schmidt decomposition) gives translated Gaussians with these coefficients.

Uniformly in the translation $y$, for $0<a\le\beta$, $d\le1$,
$$
d^3\sum_{k\ne0}|k|^{-2}e^{-\kappa a|k-y|^2}\le C_\beta a^{-1/2}.
$$
Inside $|k|\le a^{-1/2}$ sum in lattice shells; outside bound the inverse square by $a$ and sum the translated Gaussian. The sum restricted to $|k|>\Lambda$ also has bound $C_\beta\Lambda^{-2}a^{-3/2}$. Both estimates hold for Lebesgue integrals as well. In the forward Gram–Schmidt basis the $i$th coordinate is $\sqrt{a_i} k_i$ plus a linear combination of later momenta. Hence integrate **$k_1$ first**, then $k_2$, and so on, bounding each translated sum independently of later variables. The time integrations are in reverse order. A marked momentum for a tail bound may be labeled last.

For fixed $t_i$ and preceding endpoints, $\int ds_i\,\delta_i^{-1/2}\le C_\beta\sqrt i$ by integrating over the gaps and applying Cauchy–Schwarz. For a marked high momentum,
$$
\int ds_i\,\min(\delta_i^{-1/2},\Lambda^{-2}\delta_i^{-3/2})\le C i/\Lambda
$$
by splitting each gap at distance $\Lambda^{-2}$ from its ends. Thus the order-$N$ integral is bounded by $C_{\alpha,\beta}^{N+1}/\sqrt{N!}$, and requiring any momentum above $\Lambda$ costs at most an additional polynomial in $N$ times $1/\Lambda$. All these bounds hold also for the integrals with the observable, including the zero mode. The empty diagram bounds normalization away from zero.

At fixed cutoff and order the momentum sums converge to integrals by Riemann summation: small balls around the omitted origin cost $O(\epsilon)$ for radius $\epsilon$ by the same shell estimate, the cutoff sphere is null, and Gaussian $p$ tails are uniform for bounded momenta. This proves convergence of all $C_n$ and a uniform $O_{\alpha,\beta}(1/\Lambda)$ cutoff error after the volume limit. It also gives joint convergence by truncating at an intermediate fixed radius. In the continuum the conditional $p$ is Gaussian with mean $-\beta^{-1}\int Q$ and covariance $\beta^{-1}I$, so $C_0=1$.

## 3. Resolving the measure and positive probes

Pass to subsequential weak limits on $[0,\infty]$, using (1) with value one at infinity for the positive-mode test functions. Their limiting integrals tend to zero as $n\to\infty$ by the continuum path formula, Riemann–Lebesgue and §2. Thus no mass escapes. The argument also applies at fixed cutoff.

For a limiting probability measure let $S(z)=\int z/(z^2+\omega^2)\,d\nu$ on $\Re z>0$. This is analytic with $|S(z)|\le1/\Re z$ by partial fractions, and $S(nh)=(1-C_n)/(nh)$. For two candidate transforms consider their difference $F$ on $\Re z>\eta/2$, $0<\eta\le h/2$, with bound $4/\eta$. For nodes $jh$, $1\le j\le N$, write $b_j(z)=(z-jh)/(z+jh-\eta)$. Subtract the interpolant
$$
\sum_{j=1}^N F(jh)\prod_{i\ne j} \frac{b_i(z)}{b_i(jh)}.
$$
Its sup norm is at most $N8^N\max_{j\le N}|F(jh)|$, since $\prod_{i\ne j}(i+j)/|i-j|=\binom{N+j}{j}\binom Nj/2$. The remainder vanishes at the nodes so its value at $\eta$ is bounded by its sup norm times $\prod_{j=1}^N(1-\eta/(jh))\le (N+1)^{-\eta/h}$ by the disk Schwarz lemma after conformal mapping. Identical samples imply identical transforms and hence identical measures by Stieltjes uniqueness. Comparing the cutoff and full transforms instead, the sample differences are $O_{\alpha,\beta}(\Lambda^{-1})$. Taking $N=\lfloor\log\Lambda/(4\log 8)\rfloor$ for large $\Lambda$ gives the theorem's bound, increasing the constant for bounded $\Lambda$.

## 4. All-order spectral tail

In the continuum without cutoff integrate out $p$. Denote expectation of the resulting normalized chord ensemble by $\mathbb E_*$. For $\xi=nh>0$ put $Y_i=k_i(e^{i\xi t_i}-e^{i\xi s_i})$. Then $3\beta\xi^2 C_n=\mathbb E_*|\sum Y_i|^2$. In the sum of diagonal terms mark a chord; its factorial cancels to the unmarked background factorial. Conditional on that background write $q=\sum k_i b_i$, $v=r(1-r/\beta)$, $m=\int_s^{s+r}q(u)du$. The inserted momentum integral cancels the inverse square and equals
$$
\int e^{-v|k|^2/2-k\cdot m}\,d^3k
=(2\pi/v)^{3/2} e^{|m|^2/(2v)}.
$$
For each finite background the extra exponential tends to one at both ends $r=0,\beta$ uniformly in $s$, since $q$ is bounded and centered. **Domination requires care:** the exponent cancels part of the background action. The following estimate supplies uniform integrability.

For any unit vector $b$ in the centered time space, the background partition integral with $\|\sum k_i b_i\|^2$ replaced by $\|(1-b\otimes b)\sum k_i b_i\|^2$ need not admit the earlier gap bound for arbitrary $b$. Here $b$ is a normalized centered interval. Include its two endpoints as fixed earlier endpoints in §2, applying Gram–Schmidt with that vector first. The same estimate then costs $C^{N+1}\sqrt{(N+1)!}/N!$ at order $N$, uniformly in the inserted interval. Moreover restricting any background momentum to $|k|>K$ costs $O(1/K)$ after summation, also with any fixed polynomial in $N$. These are precisely bounds for integrating $e^{|m|^2/(2v)}$ under the original law. Truncating the order and the momenta proves that its expectation tends uniformly to one at the ends.

It follows that
$$
\mathbb E_*\sum |Y_i|^2
\sim c(2\pi)^{3/2}\,\beta\int_0^\beta
(1-\cos(\xi r))D(r)[r(1-r/\beta)]^{-3/2}dr
\sim c(2\pi)^{3/2}\,2\beta\sqrt{2\pi\xi}\coth(\beta/2).
$$
Indeed integration over the left endpoint gives length $\beta-r$, symmetrization uses $\xi\beta\in2\pi\mathbb Z$, and $\int_0^\infty(1-\cos x)x^{-3/2}dx=\sqrt{2\pi}$ by integration by parts.

For the off-diagonal sum first restrict to configurations with all momenta at most $K$. There its absolute expectation is bounded by $4K^2\mathbb E_*N^2$. On the complement, terms with both momenta above $K$ cost at most the expected sum of $N|Y_i|^2$ with **another** momentum above $K$. Marking $i$ and using the background tail estimate just proved bounds this by $O(\sqrt\xi/K)$ for large $\xi$. Terms with at least one momentum below or equal to $K$, on any configuration, cost $O_K(\xi^{1/4})$ in expectation by Cauchy–Schwarz, since $\mathbb E_*N\sum|Y_i|^2=O(\sqrt\xi)$ by the same insertion. Divide by $\sqrt\xi$ and then send $K\to\infty$. This proves
$$
C_n\sim (2\sqrt2\,\alpha/3)\coth(\beta/2)\,\xi_n^{-3/2}.
$$

Monotonicity of the spectral integral in (1) extends the asymptotic to continuous $\xi\to\infty$. For detail on the Tauberian step push $\nu$ forward by $\omega\mapsto x=\omega^2$ to $\rho$ and put $dU=x\,d\rho$. Its Stieltjes transform at $t=\xi^2$ is asymptotic to $a t^{-3/4}$ with $a=(2\sqrt2\,\alpha/3)\coth(\beta/2)$. Karamata's Stieltjes theorem yields $U([0,t])\sim a t^{1/4}/[\Gamma(5/4)\Gamma(3/4)]$. Integration by parts against $1/x$ on $(R^2,\infty)$ gives the claimed tail.
