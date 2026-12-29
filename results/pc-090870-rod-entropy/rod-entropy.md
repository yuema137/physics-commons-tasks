# An entropy bound at arbitrary times and the size of a possible ergodicity obstruction

Partial results for [PC-90870](https://github.com/OpenRSI-Foundation/physics-commons/issues/7226). Use the deterministic harmonic rods and exactly the compactly supported continuous iid preparation of that question. Write $e=e(g)$, let $\theta,m_e$ be the stated temperature and physical thermal law, and let $q$ be the thermal law in contracted coordinates $(y,w)=(s-F_\rho(s)+1/2,u)$, where $F_\rho$ is the CDF of the thermal spatial density. Put $h(f)=-\int f\log f$ and $\Delta=h(q)-h(g)$. Let $\mu_N(t)$ be the empirical measure of $(x_i/N,v_i/N)$.

**Theorem 1 (no time restriction).** For every $\epsilon>0$, with probability tending to one,
$$
 \lim_{T\to\infty}\frac1T\int_0^T W_2^2(\mu_N(t),m_e)\,dt
 \le 2\theta\Delta+\epsilon .
$$
The same probability bound holds uniformly for any deterministic averaging horizon $T>0$, and at any deterministic observation time. This is uniformity of probabilities, not a simultaneous assertion over trajectories at all times.

**Theorem 2 (necessary for a counterexample).** If the proposed thermalization fails for a given $g$, there are $a,c,C>0$ and infinitely many $N$ with the following property. Within $|u-e|\le C/\sqrt N$ there is a measurable set of relative energy densities $u=E_{\rm rel}/N^3$ of Lebesgue measure at least $c/\sqrt N$ on which an invariant event has relative microcanonical probability $b_N(u)$ satisfying, for every fixed $\epsilon>0$ and all sufficiently large such $N$,
$$
 \exp[-N(\Delta+\epsilon)]\ \le\ b_N(u)\
 \le\ \exp[-N(a/(2\theta)-\epsilon)] . \tag{1}
$$
Here $a$ is a fixed positive threshold on a squared transport discrepancy. In particular the bad energies would occupy a positive fraction of the natural fluctuation window, and the invariant part could not be superexponentially rare. This strengthens the implication to Milestone 2, not an unconditional assertion of nonergodicity.

The exact mechanical and thermal change of coordinates is also used in [the virial and Vlasov results](https://github.com/OpenRSI-Foundation/physics-commons/issues/8003) and [the one-observable criterion](https://github.com/OpenRSI-Foundation/physics-commons/issues/8900). We use volume preservation rather than a trajectory approximation.

## 1. Coordinates and entropy

Work with all labelings of the contracted variables, with the usual product Lebesgue measure. Sorting positions with their velocities and then adding $a_i=(i-(N+1)/2)/N$ recovers the physical scaled coordinates. This is piecewise a permutation and translation. Symmetric sets have volume $N!$ times the ordered-chamber volume; for dynamics one may retain the initial permutation. This convention preserves volume and has initial density $\prod g(y_i,w_i)$. Subtracting both sample means gives the relative subspace of dimension $2N-2$. In these variables
$$
 e_N=\frac1{2N}\sum_i(y_i^2+w_i^2)
   +\frac1{4N^2}\sum_{i,j}|y_i-y_j|+\frac{1-N^{-2}}{24}.
$$
On the relative subspace this is the relative energy density. For a probability law $f$ write $\mathcal E(f)$ for the analogous expression with integrals and constant $1/24$. For diffuse spatial marginal, let $\mathcal P f$ add the spatial CDF minus $1/2$ to position. Then $\mathcal E(f)$ is half the physical second moment.

We need the strengthened entropy inequality
$$
 h(f)\le h(q)+\frac{\mathcal E(f)-e}{\theta}
             -\frac{W_2^2(\mathcal P f,m_e)}{2\theta} . \tag{2}
$$
Here $f$ has a density and finite second moment. To see it, transport $q$ to $f$ by the increasing spatial rearrangement $T(y)$ followed by the increasing conditional velocity rearrangement $V_y(w)$ from the Gaussian. The spatial density $r$ of $q$ is $\rho/(1-\rho)$ at the corresponding physical point $S(y)=y+F_r(y)-1/2$. Differentiating the thermal equation gives $(\log r)'=-S/\theta$. Thus
$$
 h(f)-h(q)\le \theta^{-1}\mathbb E_q[S(y)(T(y)-y)+w(V_y(w)-w)] .
$$
Indeed for each one-dimensional increasing transport $T$ from a smooth source density $r$ to a density, the entropy gain is $\int r\log T'$ by the a.e. quantile derivative formula. It is bounded by $\int r(T'-1)\le-\int r'(T-y)$: singular increments of the monotone map have nonnegative sign. Integration by parts uses smooth cutoffs tending to one with uniformly bounded derivatives; the boundary error vanishes by integrability of $|T-y|$. Apply also conditionally and use the entropy chain rule (equivalently decompose relative entropy to a product Gaussian; infinite divergence makes (2) trivial). The physical displacement in this coupling is exactly $(T-y,V_y-w)$ because spatial ranks agree. Expanding the difference of squared norms proves (2). In particular $\Delta\ge0$.

## 2. An energy-shell volume bound

Write $D_N=W_2^2(\mu_N,m_e)$. For any sequence $\delta_N\downarrow0$ and fixed $s\ge0$, the full contracted volume satisfies
$$
 \limsup_N N^{-1}\log\operatorname{Vol}
 \{|e_N-e|\le\delta_N,\ D_N\ge s\}
 \le h(q)-s/(2\theta). \tag{3}
$$
The same holds for thresholds tending to $s$. We give details since weak convergence need not preserve energy.

The contracted empirical measures have bounded second moments and thus lie in a compact set for $W_1$ after taking closure. For a converging sequence with limit $f$ of finite entropy and a density, the CDFs converge uniformly, so physical empirical measures converge weakly to $\mathcal P f$. The midpoint rank differs from the empirical CDF rank by $1/(2N)$ at distinct positions; ties can be discarded as a null set. Put $b=e-\mathcal E(f)\ge0$ by lower semicontinuity. Then
$$
 \limsup D_N\le W_2^2(\mathcal P f,m_e)+2b .
$$
Indeed couple the physical empirical laws to their limit with almost sure convergence and glue to an optimal coupling with $m_e$. The cross moment converges by truncating the thermal coordinate in $L^2$ and using uniform integrability of the first moments. Only the physical second moment can have a defect. Hence (2) gives $h(f)\le h(q)-s/(2\theta)$.

To pass to volumes take the iid reference density $Z_\beta^{-1}\exp(-\beta |z|^2/2)$ on contracted pairs. On the shell the inverse product density is at most $Z_\beta^N\exp(N\beta(e+\delta_N))$. Apply Sanov's closed-set upper bound in the weak topology to the closure of the union of the indicated empirical sets for $N\ge M$, then let $M\to\infty$. These nested compact sets retain only subsequential limits; lower semicontinuity of relative entropy gives the limiting infimum. Limits singular or of entropy $-\infty$ have infinite rate. For any other limit the resulting exponent is at most $h(f)+\beta e$. Sending $\beta\downarrow0$ proves (3).

For the preparation, with probability tending to one the joint density is at most $\exp[N(-h(g)+\eta)]$ for any $\eta>0$ by the iid law of large numbers, and the initial energy lies in a shrinking shell of probability tending to one. Restrict the initial measure to these good data, without renormalizing. The density bound and shell are preserved at each time. Thus for $s>2\theta\Delta$, choosing $\eta$ small, (3) gives exponentially small mass above $s$ at any fixed time uniformly in that time. The observable is bounded on the shell. Integrate its positive excess above $s$, apply Markov's inequality and pass also to the infinite average by bounded convergence and Birkhoff on a finite invariant energy sublevel. This proves Theorem 1.

## 3. Relative microcanonical estimates

Let $V_N(u)$ be sublevel volume on the centered contracted subspace and let $D_N^0$ denote the physical discrepancy after centering. Uniformly for $|u-e|\le C/\sqrt N$ we have
$$
 N^{-1}\log V_N'(u)=h(q)+o(1),\qquad
 \Pr_u(D_N^0\ge s)\le\exp[N(-s/(2\theta)+o(1))] . \tag{4}
$$
Here $\Pr_u$ is normalized coarea measure, equivalently the relative microcanonical law for symmetric events. We detail the volume comparison.

In polar coordinates on the centered subspace the energy is $c_N+A(\omega)t+B(\omega)t^2$ at radius $t$, with $c_N=(1-N^{-2})/24$, $A\ge0$, $B=1/(2N)$. At levels in a fixed compact neighborhood of $e$ above the minimum,
$$
 u-c_N\le t\,\partial_t e_N\le2(u-c_N).
$$
Thus $V_N'(u)$ is between constant multiples of $N V_N(u)$ by polar integration. A set of surface directions extended radially down to $(1-1/N)t$ has volume between constant multiples of its unnormalized coarea mass divided by $N$. The energy changes by $O(1/N)$ and the empirical $W_2$ distance by $O(1/N)$ since ranks stay fixed and $t=O(\sqrt N)$. Thicken in the two orthonormal center directions by a unit disk; this changes physical positions and velocities by a common translation of norm at most $1/\sqrt N$ and energy by at most $1/(2N)$. Formula (3) now bounds the unnormalized bad mass and the whole surface mass from above.

For the lower bound sample iid contracted pairs from $q$. With probability tending to one their energy is within $N^{-1/4}$ of $e$ and their product density is at most $\exp[N(-h(q)+\eta)]$. The energy assertion follows from finite fourth moments and the $O(1/N)$ variance of the pair average (only overlapping pairs contribute). The two orthonormal center coordinates on that sublevel occupy area $O(N)$. Removing them only decreases energy, so $V_N(e+N^{-1/4})\ge \exp[N(h(q)-\eta-o(1))]$. Scaling every centered vector by $(u-c_N)/(e+N^{-1/4}-c_N)$ for $u$ in the specified window takes this sublevel into $V_N(u)$ by convexity, with volume factor $\exp[-o(N)]$. Let $\eta$ decrease to zero. This proves (4).

For the invariant event $\mathcal B_N=\{\overline{D_N^0}\ge a\}$, apply Jensen to the positive part above $s<a$ and use microcanonical invariance. The probability is at most a fixed multiple of $\Pr_u(D_N^0\ge s)/(a-s)$ since the discrepancy is bounded on these shells. Taking $s$ arbitrarily close to $a$ proves the upper bound of (1) for almost every energy, uniformly up to null sets.

## 4. How many energy levels a failure would require

A failure for a bounded continuous test implies along a subsequence $\Pr_g(\mathcal B_N)\ge b_0>0$ for some $a>0$. Indeed the center translates by a vector of constant norm tending to zero in probability, and the test integral is continuous at $m_e$ in $W_2$. Split the time integral into distances below a fixed tolerance and the remaining fraction, bounded by the mean squared centered distance divided by the squared tolerance (allowing half the tolerance for the center). For sufficiently large $C$ the relative energy lies in $|u-e|\le C/\sqrt N$ except with probability below $b_0/4$ by the same overlapping-pair variance bound, the $O(1/N)$ bias and the $O(1/N)$ expected center energy density.

We record an anti-concentration detail for arbitrary continuous compactly supported $g$. For any measurable energy set $A$,
$$
             \Pr_g(E_{\rm rel}/N^3\in A)\le C_g\sqrt N\,|A|+o(1), \tag{5}
$$
with uniform error. Split $g$ into a mixture containing a positive weight of a uniform rectangle, possible by continuity. Pair the unsorted iid draws in advance. Retain pairs with both draws from this component and velocity midpoint in the middle half of the rectangle's velocity interval. With probability $1-o(1)$ there are at least $c_g N$ such independent pairs. Condition on component labels, positions, retained pair midpoints, selection indicators and all unretained velocities. The retained half-differences are independent uniform variables on symmetric intervals of radii in a fixed compact subset of $(0,\infty)$. The center is fixed and their contribution to relative energy density is $N^{-1}\sum D_i^2$.

For radius $b$ the characteristic function of one square is $\int_0^1 e^{itb^2x^2}dx$. Its modulus is bounded uniformly by $e^{-c t^2}$ near zero by the variance bound, strictly below one on compact annuli by continuity and nonlattice support, and by $C/\sqrt{|t|}$ at infinity by splitting at $|t|^{-1/2}$ and integrating by parts. Thus the product for $k$ retained pairs has integral $O(k^{-1/2})$ (start the last range where $C/\sqrt{|t|}<1/2$). Fourier inversion and scaling by $N$ give (5).

Finally choose $\eta_N\downarrow0$ slowly enough that the initial density bound with $\eta_N$ has probability $1-o(1)$. The two center coordinates of the initial support occupy area $O(N)$. Hence on the window, for good initial data, the probability mass of $\mathcal B_N$ per unit relative energy is bounded above by
$$
 O(N)e^{N(-h(g)+\eta_N)}V_N'(u)b_N(u)
 \le e^{N(\Delta+o(1))}b_N(u).
$$
Discard energies with $b_N(u)<e^{-N(\Delta+\epsilon_N)}$ for $\epsilon_N\downarrow0$ sufficiently slowly to absorb this uniform error and leave exponentially vanishing mass in $N\epsilon_N$. A fixed positive initial probability remains. By (5) the remaining energies have length at least $c/\sqrt N$, proving (1).

These arguments neither force the entropy deficit to vanish for fixed $g$ nor construct any exceptional invariant event of positive probability. The requested universal thermalization and both unconditional milestones remain unresolved.
