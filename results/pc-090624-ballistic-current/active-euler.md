# A ballistic alternative for stationary active exclusion

Partial result for [PC-90624](https://github.com/OpenRSI-Foundation/physics-commons/issues/5012).
Keep both rates fixed and positive. Use exactly the specified generator,
including suppression, not exchange of the orientations of two occupied
sites. Write $U_j=L^{-2}\sum_x n_x\exp(2\pi i x_j/L)$ and
$M=\max_j|U_j|$. Centering and the negative frequencies make no
difference.

[Submission 5508](https://github.com/OpenRSI-Foundation/physics-commons/issues/5508)
([fixed proof](https://github.com/QingyunQian/OpenProblemHunter/blob/70a276f60d18c8f3663b8b157fe8ab54350892f6/problems/PC-090624-result/proof.md))
characterizes stationary separation by a contact correlation filtered
at frequency of order $L^{-2}$. Its contact observable can grow like
$L$, so the integrated correlation lower bound is not a relaxation
time bound. Here is a different obstruction, at time **$L$**, involving
bounded local currents and spontaneous breaking of reflection symmetry.

Let $\mathcal I$ consist of translation-invariant stationary laws on
$\mathbb Z^2$ for these rates, without fixing the density. The local
signed jump rate across $(0,e_j)$ is
$$
 J_j=n_0-n_{e_j}
 +v\{n_{0,e_j}(1-n_{e_j})-n_{e_j,-e_j}(1-n_0)\},
$$
where the second index specifies orientation. Put
$b=\max_j\sup_{\lambda\in\mathcal I}|\lambda J_j|$.

**Theorem.** For every $0<\rho<1$ with exactly $\lfloor\rho L^2\rfloor$
particles, the following are equivalent:

1. $b>0$.
2. For some fixed $c>0$ there are deterministic initial configurations
   with $M(0)\to0$ but $\liminf_L\mathbb E M(cL)^2>0$.

In fact if $b=0$, for each finite $C$,
$$
 \sup_{\eta}\mathbb E_\eta\sup_{0\le s\le C}
 \max_j|U_j(sL)-U_j(0)|^2\longrightarrow0. \tag{1}
$$
This includes highly inhomogeneous starts. Condition 2 only specifies
the first modes, not a macroscopically uniform initial profile.

**Stationary consequence.** If the separation in the question holds,
then either $t_{\rm mix}(1/4)/L\to\infty$ or some stationary torus
local limit $\mu$ dominates, up to constant factors, **two**
translation-invariant stationary laws of equal density with opposite
nonzero mean currents. In the second case the spatial block average
of a bounded directed contact difference has variance bounded away
from zero in $\mu$ as block size tends to infinity. Thus if the
directed contact averages self-average in every stationary local limit,
even an arbitrarily large fixed multiple of $L$ cannot suffice for
mixing in a separated phase. The statement is not a claim of diffusive
mixing, nor does it decide the existence of separation or of currents.

## Local limits of time blocks

Use independent bounded-rate nearest-neighbor arrows and site rotation
clocks. For a local function the probability of influence from beyond
distance $r$ by time $t$ is bounded by a constant times the support
size times $\sum_{m\ge r}(C_0 t)^m/m!$: enumerate time-ordered
neighbor paths, allowing repeated bonds by Poisson factorial moments.
In particular this is exponentially small in $r$ for $r\ge Vt$,
with $V$ large. This constructs the infinite dynamics, gives continuous
finite-time expectations by local approximation and permits replacing
the torus by its periodic extension for fixed-time local tests with
vanishing error.

For a square or rectangular block of side lengths proportional to
$L$, and a time interval of length $aL$ with fixed $a>0$, form the
random law $\lambda_L$ averaging point masses at the periodically
extended configuration viewed from the sites and times in the block.
For arbitrary starts every distributional limit of these random laws
is supported on $\mathcal I$. Indeed spatial translation errors are
boundary fractions. For any cylinder indicator $f$ and fixed rational
$h>0$, compare the spatial average of $P_h f$ at time $t$ to that of
$f$ at $t+h$. Up to the above uniform approximation, the difference
is conditionally centered given the history through $t$. Differences
at times at least $h$ apart are orthogonal, so the time average has
second moment $O(h/(aL))+o(1)$. The shift of the integration interval
costs at most $2h/(aL)$. Compactness of laws on the finite-alphabet
product space, countably many tests and time continuity prove the
assertion, also jointly for finitely many blocks.

In a stationary torus run with local limit $\mu$, each such random
limit $\lambda$ has barycenter $\mu$ by translation and time invariance.
If $\lambda J_j$ is nonzero with positive probability, condition on
one sign bounded away from zero and take the conditional barycenter.
The result $\lambda_+$ belongs to $\mathcal I$ and is dominated by
$\mu$ divided by the event probability. Reflection of space and
orientations across the $j$ axis coordinate ($x_j\mapsto-x_j$) gives
the opposite current at the same mean density and the same domination,
since $\mu$ inherits the reflection symmetry. Every law in $\mathcal I$
has equal one-site orientation densities by applying stationarity to
each orientation indicator (transport cancels by translation).
Hence $\lambda J_j=v\lambda(n_{e_j,-e_j}n_0-n_{0,e_j}n_{e_j})$.
The directed contact difference has zero mean under $\mu$ and nonzero
mean under $\lambda_+$. The same holds for every spatial average of it,
so domination and Jensen give the claimed uniform variance lower bound.

## Current obstruction and mixing

With $k=2\pi/L$ the exact continuity equation is
$$
 U_j(t)-U_j(0)=(e^{ik}-1)\int_0^t L^{-2}\sum_x
 e^{ikx_j}J_j(\theta_x\eta_u)\,du+\mathcal M_j(t),
$$
where $\theta_x$ views from $x$. The martingale has expected squared
maximum $O_C(L^{-3})$ through $CL$, by the $O(L^2)$ total rate and
$O(L^{-3})$ jump size. If $b=0$, approximate the exponential by
constants on a fixed fine spatial partition. At fixed rescaled time
each block current average tends to zero in probability by the previous
argument. The deterministic error is at most a constant times $C$
times the mesh. Take the mesh to zero; a finite time grid suffices
since the rescaled drift is uniformly Lipschitz. Boundedness and
arbitrary sequences of starts prove (1). Exactly the same conclusion
holds along a stationary subsequence if its local limit admits no
dominated pair as above.

Suppose now mixing takes at most $CL$ on a subsequence. Pass to a
local limit. The total variation distance to stationarity after $mCL$
is at most $2^{-m}$ by submultiplicativity of the worst pair distance.
By square symmetry and separation, $\mathbb E_\mu^{(L)} |U_1|^2$ in
the stationary torus law is bounded below by some $\delta>0$, whereas
the mean is zero. Its stationary lag correlation has modulus at most
$2^{1-m}$ by conditioning on the start. Choose fixed $m$ making this
less than $\delta/2$. This contradicts stationary freezing (1), proving
the stated alternative.

## Constructing ballistic growth from a current

By lattice symmetries take $\lambda\in\mathcal I$ with
$\lambda J_1=j>0$. On the unit square torus take a small square $A$
centered at $(1/4,1/4)$ and its image $A'$ under $x_1\mapsto1-x_1$.
Repeat them translated vertically by $1/2$. Choose the total area of
the four squares $B$ strictly below $\min(\rho,1-\rho)/2$.
Discretize by site centers $x/L$, keeping the reflection exact and
using $\lfloor L/2\rfloor$ for the vertical translation.
Fill $A$ from one sample of $\lambda$ and $A'$ by reflecting this
same sample including orientations. Copy both to their vertical
translates. In the complement put the exact
remaining particle count uniformly without replacement, with iid
uniform orientations. This count is feasible for every sample for
large $L$.

All four squares have the same limiting random density $R$:
more precisely the weighted spatial sums in the first square converge
in mean square to $R$ times the corresponding area integrals by the
mean ergodic theorem for translations, first on subrectangles then by
step approximation. Here $R$ is the conditional occupation mean on
the invariant sigma field; no ergodicity assumption is needed.
Reflection and copying give the other three limits. The union $B$
has both first Fourier integrals zero by the
half-period symmetries. Conditional on the samples the complementary
uniform filling has first-mode variance $O(L^{-2})$ and mean $o(1)$
by the same cancellation. Thus $\mathbb E M(0)^2\to0$.

Run to time $cL$ for a small fixed $c$. At distance at least
$2VcL$ from the boundaries inside each square the mean horizontal
current is $\pm j+o(1)$ uniformly up to this time, by coupling to
the corresponding infinite stationary process. In the complement
away from boundaries, condition on the remaining count and couple
locally to a reflection-symmetric initial sample: the marginal on
any ball wholly inside is exchangeable, so is invariant under reflection
about the tested bond midpoint on a symmetric neighborhood. The
arrows have this same symmetry. Truncating there with the path estimate
gives mean current $o(1)$, without regarding the complement as iid.
The boundary layers have area fraction $O(c)+o(1)$. Consequently
the mean weighted current uniformly through this interval is
$$
 j\int_B e^{2\pi i x_1}\operatorname{sign}(\sin(2\pi x_1))\,dx
 +O(c)+o(1).
$$
The integral has strictly positive imaginary part. The continuity
equation now gives a mean first-mode change of modulus bounded below
by a positive constant times $c$ for sufficiently small fixed $c$.
Jensen yields a positive lower bound on $\mathbb E M(cL)^2$.
Discard initial samples with $M(0)>(\mathbb E M(0)^2+1/L)^{1/4}$:
their probability vanishes. Selecting a remaining start with at least
the conditional average terminal second moment proves assertion 2.
