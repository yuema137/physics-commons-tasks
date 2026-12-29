# A necessary cooling scale for the zero-temperature strip description

Partial result for [PC-90716](https://github.com/OpenRSI-Foundation/physics-commons/issues/5695).
Use the exact half-filled square torus, forward rate one and vertical
Metropolis rates of the question. Let $\mathcal T_L$ be the row-constant
configurations in which each cyclic run of like rows has length at
least two. Let $D$ be site Hamming distance to this **entire** family.

**Theorem.** Uniformly for $\beta>0$ and integer $d\ge0$,
$$
 \mu_{\beta,L}(D\le d)
 \le C\left[
 \left(\frac{d+1}{L}\right)^{1/4}
 +\left(\frac{d+1}{L e^{-6\beta}}\right)^{1/2}
 \right].
 \tag{1}
$$
In particular at each fixed positive temperature even an arbitrary
$o(L)$-site repair to the zero-temperature support fails with probability
tending to one. More generally this holds for $d=o(L e^{-6\beta})$
if $L e^{-6\beta}\to\infty$. A stationary mass bounded away from zero
on the exact support requires $\beta\ge (\log L)/6-O(1)$.

**Baseline and scope.** [Submission 6899](https://github.com/OpenRSI-Foundation/physics-commons/issues/6899),
[fixed proof, Theorems 1--3](https://github.com/wwwbxy123/physics-commons-solutions/blob/65c82b329450f9a09dbcd687b5de861a7a69d70f/pc-90716/PROOF.md),
identifies $\mathcal T_L$ as the exact support when cooling first at
fixed size, obtains leakage $\Theta_L(e^{-8\beta})$ for even $L\ge6$,
and gives sufficient joint cooling $\beta\ge57 L^5\log L$ for concentration.
Those estimates do not give a necessary cooling scale. Here we exclude
an entire logarithmic cooling regime, including perturbations of the
templates. Counting instantaneous exits alone gives the smaller scale
$L e^{-12\beta}$ for a single strip. The improvement uses the lifetime
of a separated particle and hole and a stationary return bound. This
does **not** locate a sharp crossover or exclude dense and dilute phases
with defects. In particular neither the susceptibility divergence nor
the first Fourier mode question is decided.

## Return estimate

Write $q=e^{-12\beta}$. For a template $z$ let $K$ count unlike
vertical bonds per column. On an undisturbed template each such bond
costs 12 in energy: the occupied endpoint has three other occupied
neighbors and the empty one has none. Call a column clean if it equals
the whole vertical word of $z$. Starting within $d$ sites of $z$ leaves
at most $d$ unclean columns. At any later time each disjoint pair of
different columns costs at least one error against **every** row-constant
word, even a word chosen after observing the process.

We use independent rate-one Poisson clocks on the positive horizontal
and vertical bonds, with uniform acceptance marks. In disjoint slabs
of consecutive columns we can run independent auxiliary processes with
periodic horizontal boundary and the same internal clocks. For a slab
of width $W=\lceil A t\rceil$, $t\ge1$, the chance that *any* exterior
history can affect the central third by time $t$ is at most
$$
 C L W e^{-c A t}
 \tag{2}
$$
for a sufficiently large absolute $A$. Indeed a backwards chain of
clock rings from an output site to an exterior-dependent update must
have length at least $W/10$ (one update reads within distance two).
There are at most a constant number of choices per step for the next
ring's bond and input site. Each ordered list of $n$ rings has expected
number of realizations at most $t^n/n!$, also for repeated bonds by
Poisson factorial moments. Sum over $n\ge W/10$ and output sites,
adjusting the integer cutoff by a constant for boundary rings.

We will localize the output rows in (2) using the first birth.

Suppose $1/2\le Kqt^2\le1$, $t$ large. In a clean periodic slab, for
$1\le s\le t$, require the first accepted exchange to be in the central
eighth of the slab before time $s/4$. The density for a specified
interface bond at time $u$ is $q e^{-WKqu}$. This creates a hole in a
full run and a particle in an empty run. For the next $1/4$ unit require
exactly one forward move of the particle and no other change. This
has probability bounded below by a constant: the desired rate is one
and the total rate is at most $WKq+C$ because only a bounded number
of bonds have modified neighborhoods.

Thereafter allow the two defects to move vertically within their own
runs, and the particle right and hole left, suppressing other moves.
While the horizontal separation is positive and less than $W/8$,
annihilation is impossible. A new full-to-empty interface exchange
with both endpoints unchanged has energy cost at least 4: at worst
one lost neighbor of the source and one gained by the target. Once
separation is at least three the cost is at least 8, since a single
defect can modify at most one of the two neighbor counts. These are
all possible extra moves: within a run only the defect can move, and
an occupied empty-run endpoint opposite a vacant full-run endpoint
would require the same column. Thus suppressed rates total at most
$WKq+C$ initially and $WKq+Cq^{2/3}$ after separation reaches three.
Only a bounded number of interface bonds see either defect.

In the restricted process the horizontal move count has rate two
regardless of vertical motion. With uniformly positive probability
it reaches two additional steps within one unit (or extend this count
past the observation time), and has fewer than $W/16$ additional steps
up to time $t+1$, by increasing $A$. On these paths the integrated
suppressed rate up to observation is at most
$C+WKqt+Ctq^{2/3}\le C_A$ since $qt^2\le1$. The probability weight
for no suppressed move is the exponential of minus that integral,
by the elementary competing clocks formula. Consequently the auxiliary
probability of this successful history is at least $c_A s/t$.
The particle's column and its right neighbor differ on its row, both
in the central third.

Here is the promised refinement of (2). For each possible first
birth at column $x$, interface row $y$ and time $u$, the particle's
row at observation is within $A t/100$ of $y$ except on a set of
conditional probability at most $C e^{-cAt}$: in the restricted
process vertical moves have rate at most two, and killing only reduces
the unnormalized probability. Equivalently bound the joint event of
success and excessive displacement by that Poisson tail times the
first-birth density. For outputs in this row window the backwards
chain estimate has only $O(W^2)$ starting sites. Conditional on the
first birth, before $u$ only the independent low-mark clocks (marks
at most $q$) at template interfaces are forbidden; after $u$ clocks
are fresh. Thus the ring set is dominated by the original clocks
plus one inserted ring at $u$. A chain may use it once: for length $n$
replace $t^n/n!$ by $t^n/n!+n t^{n-1}/(n-1)!$ in the union bound.
The exponential bound still holds. Summing the insertion cost over
candidate births gives at most $WKqs\,C W^2 e^{-cAt}$, which is
$o(s/t)$ as $t\to\infty$ for fixed $A$. These chain tests stop on
reaching the slab edge and use only internal clocks. Thus independently
in each clean slab we certify different columns in the true process
with probability at least $c s/t$, uniformly for sufficiently large $t$.

## From returns to stationary mass

Put $T=(L/(d+1))^{1/4}$. We may suppose both $T$ and
$L\sqrt q/(d+1)$ exceed sufficiently large absolute constants,
otherwise (1) is trivial. For a stationary event $E$ and $n$ equally
spaced observations in $[0,t]$ at times $jt/n$, $0\le j<n$, we use
$$
 \mu(E)\le 1/n+\max_{1\le j<n}\sup_{\eta\in E}
       \Pr_\eta(X_{jt/n}\in E).
 \tag{3}
$$
Indeed the expected square of the number of visits is at least the
square of its mean, and each ordered distinct pair costs at most
$\mu(E)$ times the displayed return bound by stationarity.

First let $E$ mean distance at most $d$ to some template with
$Kq\ge T^{-2}$. Fix any witnessing template at the start. In each
clean pair of adjacent columns test a set of at least $cK$ interface
rows separated by at least six cyclically (greedy selection).
For each test insist on a single ring of mark at most $q$ on the
first column's interface bond and no other ring incident to the two
endpoints, their neighbors or the comparison site in the second
column during $[0,s]$. To ensure the initial neighbors are correct
use **four** consecutive clean columns with the middle two as the
pair. For $s\le1$ the test succeeds with probability at least $cqs$.
Use blocks of eight columns with the four clean columns centered,
discarding blocks containing any error. The tests use disjoint clocks
(increase the row spacing to ten if necessary). At least $cL$ blocks
remain; in each, the probability of different columns is at least
$c\min(1,Kqs)$. For $t=1$, $n=\lfloor T\rfloor$, the mean number of
certified pairs at every nonzero observation lag is at least
$cL/T^3=cT(d+1)$. Independence and the binomial lower-tail bound
make the return probability at most $\exp(-c' T(d+1))$. Thus (3)
costs $O(1/T)$ for this whole event.

For the remaining templates group $K$ by $k\le K<2k$ for dyadic
$k\ge1$, retaining only $Kq<T^{-2}$. In each nonempty group take
$t=(2kq)^{-1/2}>T/\sqrt2$, $B=L/t$ and
$$
 n=\left\lfloor\min\{t,\sqrt{B/(d+1)}\}\right\rfloor .
$$
Then $B/(d+1)$ is large by hypothesis. There are at least $c_A B$
disjoint clean slabs after discarding at most $d$ contaminated ones.
At each nonzero lag $s\ge t/n\ge1$ the mean number of independent
certificates is at least $c_A B/n\ge c_A n(d+1)$. Increasing the
absolute thresholds if needed, the probability of at most $d$ is
at most $\exp(-c'_A n(d+1))$. This bounds return even to the union
over all templates, since the pairs are disjoint. Applying (3) to
the group's event costs at most
$C(t^{-1}+\sqrt{(d+1)t/L})$.
The $t$'s are geometrically spaced between $T/\sqrt2$ and
$q^{-1/2}$. Summation gives
$C(T^{-1}+\sqrt{(d+1)/(L\sqrt q)})$, proving (1).
