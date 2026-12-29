# Frozen-force response on a diverging time window for a fixed interacting continuum bath

Partial result for [PC-90649](https://github.com/OpenRSI-Foundation/physics-commons/issues/5013). Use the Hamiltonian and ordered limits there. Take $T=1$, $\nu=10^{-5}$ and
$$
 w(x)=\phi(x)=\begin{cases}\exp[-1/(1-|x|^2)]&|x|<1,\\0&|x|\ge1.\end{cases}
$$
These smooth nonlinear repulsions give stability with constant zero. Use microscopic time $t$, $U(t)=P(t)/\sqrt M$, $U(0)=v$ deterministic, and the prescribed pinned canonical bath. Write $F_0$ for the frozen force process and
$$
 C(s)=\mathbb E[F_0(s)F_0(0)^t],\qquad
 D_t=\int_0^t(1-s/t)C(s)\,ds .
$$

**Result.** The thermodynamic path laws exist at fixed $M\ge1$, including for every prescribed $v$, as do the frozen equilibrium dynamics. For some $c>0$, uniformly for $1\le t\le c(\log M)^{3/4}$ and $v$ in any fixed compact set, after the thermodynamic limit,
$$
 \frac M t\mathbb E[U(t)-v]=-D_t v+O(M^{-1/4}),\qquad
 \frac M{2t}\mathbb E[(U(t)-v)(U(t)-v)^t]=D_t+O(M^{-1/4}).
 \tag{1}
$$
In particular for $f\in C_b^3$ the rescaled one-step expectation $M\mathbb E[f(U(t))-f(v)]/t$ equals
$D_t:D^2 f(v)-(D_t v)\cdot\nabla f(v)+O_f(M^{-1/4})$. No decay or mixing assumption enters. The matrices $D_t$ are positive semidefinite, not asserted uniformly positive.

**Scope and baseline.** [Bodineau, Gallagher and Saint-Raymond, Theorems 1.1–1.3](https://arxiv.org/abs/1710.01610) obtain a much longer-scale kinetic and OU result for a different two-dimensional hard gas with joint rarefaction and mechanical scaling. [Plyukhin, equations (15) and (39)](https://arxiv.org/abs/0802.0172) discusses frozen-force replacement and the Markov approximation in mass expansions. We do not claim the formal coefficient as new. The issue addressed here is whether the actual deterministic, conditioned first and second increments have that common coefficient with errors smaller than the drift scale **uniformly on growing windows**, without postulating loss of memory or perturbing the density. We prove this for one fixed smooth interacting bath. The interval is microscopic compared with $M$; the estimate is not conditional on the past at later steps and cannot simply be iterated.

## Canonical local limit

We give details to avoid imposing an equivalence-of-ensembles hypothesis. Initially omit the pin. In the torus of volume $V$ let $\rho_{n,k}$ be factorial densities of $n$ particles, with $\rho_{n,0}=1$, zero for $k>n$. For large boxes $n\le K$, $K/V\le2\nu$. Inserting a point and integrating its position gives a partition integral ratio at least $V(1-5n/V)$ (use $1-\prod(1-g_i)\le\sum g_i$, $g=1-e^{-w}$, $\int g<5$). The same bound with one extra factor for the pin holds for the insertion from $n-1$ to $n$. Consequently $\rho_{n,k}\le(3\nu)^k$ also with the pin. On any ball of fixed radius $R$ this improves to
$$
 \rho_{n,k}\le(3\nu)^k e^{-c_R k^2+C_R k}
$$
when all displayed points are in the ball: retain their mutual factors and partition the ball into finitely many sets of diameter at most $1/2$.

For the unpinned law, inserting the first of $k$ displayed points and expanding its interactions with undisplayed particles gives
$$
 \rho_{n,k}(x,X)=\frac nV e^{-\sum_{y\in X}w(x-y)}
 \frac{H_{k-1}(x,X)}{H_0(x)},\quad
 H_j=\sum_{l\ge0}\frac{(-1)^l}{l!}\int\prod_{i=1}^l g(x-z_i)
 \rho_{n-1,j+l}(X,Z)\,dZ .
$$
The normalization follows from translation invariance at $k=1$; $H_0\ge1-5n/V$. This recursion contracts in the sup norm weighted by $b^{-k}$, $b=10^{-3}$, on actual inputs from two boxes compared locally. Indeed $|H_j|\le b^j e^{5b}$, differences are bounded by this times the input norm difference, and the quotient gives a factor at most
$(2\nu/b)(e^{5b}/0.99+e^{10b}/0.99^2)<1/10$
plus $O(|n/V-n'/V'|/b)$ in output norm. For displayed points in a fixed ball one needs inputs only in its unit enlargement. Iterate any fixed number of times before taking the two volumes large, then send the iteration count to infinity. The initial norm difference is at most two. This proves local convergence for every density sequence in the question. Inclusion-exclusion for exact point counts and positions converges absolutely by the factorial bound, giving local total variation convergence. The limiting law has intensity $\nu$. Multiplication by the bounded local weight $e^{-\sum\phi}$ and renormalization (denominator at least $1-5K/V$) gives precisely the pinned limit; Maxwell marks are independent. These canonical limits are the equilibrium states used below.

## Path estimates uniform in volume

All distances on a torus are periodic; take boxes large enough for the fixed local radii below. Constants may increase at each use. In the frozen dynamics the pinned law is stationary. In the mobile dynamics with an independent standard Gaussian $U(0)$, **relative** positions and all momenta are stationary, by first giving the tracer a uniform position, using Hamiltonian invariance, then translating. This does not assert stationarity at deterministic $v$.

For either stationary reference and $a\ge2$, $1\le H\le a^{3/4}$, except on probability $Ce^{-c_0 a}$, at all times in $[0,H]$ the number of bath particles within distance 5 of a relative point $p$, and each of their speeds, are bounded by
$$
 C\sqrt{a+\log(2+|p|)} .
 \tag{2}
$$
Also $|U|\le C\sqrt a$ in the mobile reference. To see this, use a unit net of bounded local multiplicity and a smooth cutoff equal to one within 7 and zero beyond 8 of each net point. For the count use the exponential of a small constant times the squared cutoff sum; for speeds use the sum of cutoffs times $e^{c|p_j|^2}$, where $p_j$ denotes momentum. Both observables and their time derivatives have bounded first absolute moments, uniformly per center. Indeed each derivative adds only polynomial factors in counts within 10, speeds there and tracer speed, by bounded forces per pair. The count tail follows from the improved factorial bound divided by $k!$, and the marks have Gaussian tails. The same argument works for $e^{c|U|^2}$. Bound the expected time supremum by the initial expectation plus the integral of absolute derivatives. Markov's inequality and summation with weights $(2+|p|)^{-5}$ give (2), absorbing $1+H$ into the exponential.

Here are details of the deterministic stability estimates we use. Include the tracer as label zero, and write $r_i$ for initial distance to the origin,
$$
 R_i=a^2+r_i,\qquad l_i=a+\log R_i .
$$
On (2), absolute displacements are at most $CH\sqrt{l_i}$. Indeed relative distance changes at speed at most $C\sqrt{a+\log(2+r)}$; the logarithm of $a^2+r$ changes at speed at most $C\sqrt a/a^2$, and tracer motion satisfies the same displacement bound. Thus for particles within 4 at any common time, $R_j/R_i$ is bounded above and below by absolute constants, $|l_i-l_j|\le C$, and each has at most $C\sqrt{l_i}$ such neighbors.

For position differences $d_i$ of two solutions while all differences are below one, the acceleration differences are bounded by
$$
 C\sqrt{l_i}\max_{j\sim i}|d_j|+s_i ,
 \tag{3}
$$
where neighbors include self and particles within 4 in the reference, and $s_i$ permits an extra forcing. Use lifted positions. The same estimate holds for linearized equations. For either sign the envelopes
$$
 W_i(t)=(R_i/a^2)^{\pm1}\exp[D t l_i^{1/4}]
$$
have bounded neighbor ratios for $H\le c_D a^{3/4}$: the difference of fourth roots is at most $C a^{-3/4}$, so take $D c_D\le1$. Choose $D$ large enough that $W_i''=D^2\sqrt{l_i}W_i$ dominates twice the neighbor term in (3). Thus initial position and velocity errors bounded by $bW_i(0), bW_i'(0)$ and forcing at most $b\sqrt{l_i}W_i$ give $|d_i|\le bW_i$ by the twice-integrated inequality and comparison (enlarge $D$ if necessary). With the minus sign $\sup_i W_i(t)\le e^{C H a^{1/4}}$ by differentiating in $\log R_i$. Velocity bounds follow by integrating (3). Constants and $c_D$ may be chosen for any fixed finite number of these comparisons.

**Deterministic initial velocity.** For each bath sample compare the trajectory at $v$ to that at a Gaussian initial $U(0)$ within radius $\exp[-C_1 H a^{1/4}]$ of $v$. The physical velocity discrepancy is no larger than this radius. On a good reference (3) with minus sign keeps position errors below $1/2$ throughout by continuation for large $C_1$. Speed errors are bounded by one as well: integrate (3), using $\sup_i\sqrt{l_i}W_i\le C\sqrt a\, e^{CHa^{1/4}}$. This comparison uses physical speeds, not a claim about the rescaled velocity error. Hence (2) with radius 2 and increased constants, and the physical tracer speed bound, hold for the prescribed trajectory if any such good reference exists. Independence of the bath and initial Gaussian bounds the probability of no such reference by
$$
 C_v\exp(-c_0 a+3C_1 H a^{1/4})\le C_v e^{-c_0 a/2}
$$
on reducing the universal time constant. The prefactor is uniform for $v$ in compact sets. In particular on $H\le c_*a^{3/4}$ the supremum of the actual force is bounded by $C\sqrt a$ except on this tail, for every larger $a$ as well.

**Passage to infinite volume.** For fixed $H$, let $a$ grow. These bounds give tightness of locally labeled paths: order labels by initial distance (ties have probability zero), or restrict to successive bounded initial balls. For bounded initial radii the speeds and accelerations are uniformly bounded on the good sets. Only bounded initial radii can reach a given compact region, since $CH\sqrt{l_i}=o(r_i)$; the tracer stays bounded. Local counts at time zero are tight. Arzelà–Ascoli and diagonal extraction therefore pass the integral equations to the limit, with finite neighbor sums locally; periodic copies do not enter a fixed compact region in the limit. More explicitly one can extract jointly with the least integer admissible bound parameter $a$ for the displacement, speed and neighbor bounds, which is tight by the preceding tails. Use open balls for upper count bounds in the limit. Enlarging fixed radii in (2) at the outset gives the bounds for any needed fixed neighbor radius.

Uniqueness in this growth class follows without small differences. For two solutions use the union of their neighbor lists in (3), since a pair force difference vanishes if both endpoints are out of range. The same bounds on degree and ratios hold for this union. With the plus envelope, the differences divided by $W_i$ tend uniformly to zero at spatial infinity by the displacement estimates. For each $b>0$ comparison with $bW_i$ thus reduces to finitely many labels, all others already satisfying the comparison. Let $b\downarrow0$. Take a common sufficiently large $a$ for the two paths. This proves uniqueness and hence convergence in law (couple subsequential limits given the same initial configuration). Integer horizons give consistent global dynamics; time reversal gives negative times as well. Stationarity of the reference laws passes to the limit in the indicated frames. Force moments on fixed intervals pass by the tails. All subsequent estimates are first made in finite boxes with volume-independent constants.

## The response calculation and its remainder

Put $\lambda=M^{-1/2}$. In lab coordinates the tracer starts with velocity $\lambda v$ and has acceleration $\lambda^2 F$. At $\lambda=0$ it is fixed. Let $G_v(t)$ denote the first derivative of the force at zero with the initial bath held fixed. The first tracer position variation is $tv$; the bath variation solves the linearized frozen equations driven by that displacement.

For clarity, on the frozen good event with parameter $a$, $H\le c_*a^{3/4}$, one has, with $K=C_v\exp(C H a^{1/4})$ and constants enlarged as needed,
$$
 \sup_{t\le H}|G_v(t)|\le K,\qquad
 \sup_{t\le H}|F(t)-F_0(t)-\lambda G_v(t)|\le\lambda^2 K
 \tag{4}
$$
when $\lambda K$ is sufficiently small. Here is the comparison in detail. With the minus envelope, the first variation has zero initial positions and only tracer initial speed $v$, so its positions are bounded by $(1+|v|)W_i$. The actual difference has initial speed $\lambda v$ and extra acceleration only at the tracer, bounded by $C\lambda^2\sqrt{l_0}$ until exit from unit differences. Thus its positions are bounded by $C_v\lambda W_i$, preventing exit. Subtract the first variation times $\lambda$. Bounded second derivatives of pair forces give a forcing at most $C_v\lambda^2\sqrt{l_i}W_i^2$ in addition to the tracer acceleration. Since $W_i^2\le e^{CHa^{1/4}}W_i$, another comparison with zero initial data bounds the remainder by $C_v\lambda^2 e^{CHa^{1/4}}W_i$. Taylor expansion of the tracer force over at most $C\sqrt{l_0}$ neighbors proves (4), absorbing polynomial factors into $K$.

The exact average of this variation is
$$
 \mathbb E G_v(t)=-\int_0^t C(s)v\,ds . \tag{5}
$$
Indeed in coordinates relative to the tracer the first-order generator perturbation on bath observables is $-v\cdot\sum_j\nabla_{x_j}$; the velocity feedback affects position only at order two. Differentiate the finite-dimensional flow by variation of constants, use frozen stationarity on the outer semigroup, and integrate the perturbation against the pinned Gibbs density. Its summed spatial logarithmic derivative is $-F_0(0)$ because bath pair terms cancel. This gives (5) with the displayed minus sign. All differentiations at fixed finite particle number and time are legitimate by bounded force derivatives. The frozen force has zero mean by the same integration, and $C$ is symmetric by momentum reversal.

Take $a=A\log M$ with $A$ fixed sufficiently large, then take $c$ in the theorem sufficiently small. On the good event $K\le M^{1/16}$ for large $M$. The exceptional sets do not spoil the expansion: for integer $n\ge\lfloor a\rfloor$ the frozen first variation is bounded on level $n+1$ by $C_v e^{CH(n+1)^{1/4}}$, while failure at level $n$ costs $Ce^{-c_0 n}$. Summing over first successful levels, reducing $c$ so $4CH(n+1)^{1/4}\le c_0 n/2$, controls its fourth moment on the exceptional set. For the actual and frozen forces use the $C\sqrt n$ bounds and exponential tails above, with Cauchy–Schwarz if the exceptional event concerns the other process. Thus by increasing $A$ and decreasing $c$ the discarded contributions to first and second moments can be made $O(M^{-4})$. The third absolute moment of either force supremum is $O_v(a^{3/2})$.

Finally $U(t)-v=\lambda\int_0^t F(s)\,ds$. Equations (4)–(5) give the mean in (1) with rescaled error $O_v(\lambda M^{1/16})$ plus negligible tails. In the second moment replacing the force by $F_0$ costs after rescaling at most $C_v t\lambda M^{1/16}(\sqrt a+1)$ plus negligible tails. Stationarity and symmetry give exactly $2tD_t$ for the frozen impulse second moment. Taylor's third-order remainder after rescaling is $O_f(\lambda t^2 a^{3/2})$. All are $O(M^{-1/4})$. Passing to the thermodynamic limit at each fixed mass uses the preceding path convergence and moment bounds; no derivative observable need be passed to the limit.

If the frozen correlation is absolutely integrable, $D_t$ tends to the proposed Green–Kubo matrix by dominated convergence. Neither integrability nor positive definiteness of that limit is proved here. In particular a single growing-window expansion is not a martingale problem on the mass time scale: decorrelation from previous windows, tightness there and the OU path law remain open.
