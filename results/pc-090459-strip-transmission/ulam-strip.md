# PC-90459 — finite strip transmission

Use Zhang and Cui, [3596, §§3–4](https://github.com/DelicateNorman/golden-ulam-records/blob/7679d8305af657e0566489ede46ac51ce9ff84bf/proof.md):
one period is $BA$ where $A,B$ reflect in cells cut by $\mathbb Z,s+b\mathbb Z$,
$b=(1+\sqrt5)/2$. Start with $z$ uniform in $(0,1)$, independently of
$s=(b-1)(|v_0|/2-1/2)$. At minima the speed is
$2|\lfloor z\rfloor+|v_0|/2|$. We use the uniform-in-regular-position
escape estimate in [4279, §§2–6](https://github.com/DTitovAI/physics-commons-research/blob/292260bc7d2698a8ac6d2b919e55a80d2471f479/pc-90459-energy-records/proof.md).
Its proof concerns all confined regular finite segments, not just launches in
cell zero. The full-measure conclusion extends from the physical phase
interval to a whole $b$-period by countably many integer translations
of the spatial origin (each fixed translation only enlarges the box by
a fixed amount). Exclude also $s\in\mathbb Q+\mathbb Q b$.

## Single channel lemma

In a strip $I=(a,a+R)$, $a,R$ integers, $R>2b$, let
$P_L,P_R$ consist of points whose $B$ image lies outside on the indicated
side. Each port is an interval: for a boundary cell with interior length
$d$, the port has length $\min(d,b-d)$ adjacent to the cell's interior
$B$ cut. For instance in $(0,R)$ with $0<s<b$ and last cut $v<R$,
the ports are $(\max(0,2s-b),s)$ and $(v,\min(R,2v+b-R))$. Start at a
port, apply $A$, then $B$, then $A$, etc., stopping just **before** the
first $B$ that would leave. The resulting port map is an involution.
On open itinerary intervals it is a reflection (odd number of reflections).
There is exactly one open itinerary interval going left to right and its
reverse. All other intervals reflect onto themselves.

Here are details. A connection from a grid cut to another grid cut,
starting with the opposite reflection and ending just before the target
cut's reflection, is impossible, even allowing the two outer integer
endpoints. Indeed, the coefficient of $s$ starts at 0 for an $A$ cut and
1 for a $B$ cut; $A$ negates it and $B$ sends it to $2-c$. Relative to the
next grid's coefficient its absolute difference is initially 1 and
increases by one per reflection. The same argument starts at any cell
center with the opposite reflection. There are no regular periodic paths:
each $BA$ contributes $2s$ plus an integer combination of $1,b$.

Let $m$ count full $B$ cells and $p$ count partial $B$ cells with center
inside. The interior stopping or branching marks are $R-1$ integer cuts,
$m+1$ interior $B$ cuts, and $p$ points where a partial $B$ cell switches
between exit and continuation (preimages of the two outer endpoints).
Each mark can split at most one port interval: trace uniquely backwards,
starting with the opposite reflection, until reaching an incoming port.
For a switch use the opposite of $B$. Termination follows from the
confined-segment estimate, also in reverse by reversing the alternating
word. A singularity on such a trace would give a forbidden connection.
Thus the number of itinerary intervals is at most
$2+(R-1)+(m+1)+p=R+m+p+2$. This counts even a mark at initial time;
the two port endpoints on each side do not require additional splits.

Each of the $R+m+p$ cell centers gives a self-return interval: start at
the center with the other reflection and trace to a port, then run the
trace backwards through the fixed center and out along the same trace.
The path avoids marks by the coefficient argument. It gives an interior
fixed point of the port reflection. Distinct centers give distinct
intervals since a reflection has only one fixed point and the middle
step of a fixed word is unique.

At least one through interval is necessary. Otherwise color regular
points by the common end of their two alternating continuations. There
are finitely many color intervals by the uniform time bound. Both colors
occur on the ports, and the color is invariant under either internal
reflection. At an interior color jump follow both alternating directions:
away from cuts a reflection transports a jump to a jump, unless it maps
to an outer endpoint, where the trace ends. A jump cannot map strictly
outside because such points are interior to a constant-color port.
Thus both traces end at cuts (including endpoints), since infinite
continuation in a finite jump set forces periodicity. This is a forbidden
connection, including the case when one direction ends immediately.
The two through intervals therefore use both remaining slots.

## Record consequence and missing estimate

Write $w_R(s)$ for the left-to-right width with $a=0$. In any fixed
strip, the sum of lengths of period-start copies of the through interval
before exit is at most $R$: they are disjoint by uniqueness of the last
entrance. In particular a channel with $n$ periods to exit has
$nw_R\le R$. The admissible entrance coordinates for a fixed word are
the intersection of affine inequalities, so the width can be computed
without sampling initial positions. With the left end fixed, these
entrance intervals are nested as the right end increases. A narrow gate
inside the strip bounds the width by its one-direction flux, by moving
the interval to its first crossing (or partitioning by crossing time).
Hence $w_R\le C/R$ by §6 of 3596.

Let $\bar w_R=b^{-1}\int_0^b w_R(s)\,ds$. For the original initial law,
$$
\Pr\{\max_{j\le N}|\lfloor z_j\rfloor|\ge 4R\}
\le {2b\over b-1}\,{N\over R}\bar w_R .
$$
Indeed enlarge to uniform phase modulo $b$, then translate the start
by a uniform independent integer from $0$ through $R-1$, translating
the phase by the same amount. The starting density conditional on the
new phase is $1/R$ on $(0,R)$, and remains bounded by $1/R$ at every
period by injectivity. An excursion to the right must make a complete
crossing of $(R,2R)$ after a last entrance; to the left use $(-2R,-R)$.
Neither strip can be jumped over. Sum over period starts in the relevant
incoming interval and integrate the translated phases.

More precisely the right side can be replaced by
$$
\frac{2b}{b-1}\,\frac1b\int_0^b
\min\left(1,\frac{(N-n_R(s))_+ w_R(s)}{R}\right)\,ds ,
$$
where $n_R(s)$ is the through time in $(0,R)$, identical in both
directions by reversal. Indeed the first possible entrance is at
period 1 and the last is at $N-n_R(s)$ in the corresponding translated
phase. Cap each conditional probability separately before integration.

It would suffice for every $0<\epsilon<1$ to prove
$\bar w_R\le\exp(-R^{1-\epsilon})$ eventually: use dyadic $R$ and
$N=\lfloor\exp(R^{1-\epsilon}/2)\rfloor$ and Borel–Cantelli. This
averaged condition is sufficient, not claimed necessary. The gate bound
alone recovers only the original polynomial tail.

## Two extremal passages and a pointwise criterion

Fix an integer $a\ge 2$. Use the strips $(a,a+R)$ and $(1-a-R,1-a)$
and denote the widths and periods from near entrance through far exit
by $w_R^\pm,n_R^\pm$, respectively. For each phase as above,
the following two statements are equivalent:

* In **every fixed bounded window**, uniformly over regular starts,
  the cell record is at most $(\log N)^{1+o(1)}$ as $N\to\infty$.
* For each fixed integer $a\ge 2$, in the strips $(a,a+R)$ and
  $(1-a-R,1-a)$ both passage times satisfy
  $\log n_R^\pm\ge R^{1-o(1)}$.

Indeed put the window between the two near ends. Any record beyond
the far ends requires one full passage, proving sufficiency by inversion.
Conversely the incoming ports lie in a bounded window depending only
on $a$. Choose any regular point in the open channel for each $R$;
the record at exit is at least $R$. The times tend to infinity by the
bounded step size. Apply the uniform estimate and invert. For the
original question only sufficiency is needed, and $a=2$ alone suffices.

Each family of passage times is realized by the prefixes of **one**
limiting itinerary per side. Indeed the near entrance intervals are
nested and shrink to a singleton in closure. Their through words are
prefixes since the first exit across a nearer far end must precede or
coincide with the farther exit. The nested words define a one-sided
germ if the limiting entrance is singular: take points approaching it
from the side of the nested open intervals. If it is interior to all
intervals, the actual forward path realizes every prefix. In particular
there is at most one regular entrance never returning across a given
integer boundary from a specified side: such an entrance must reach
arbitrarily far by 4279. Any two paths tending to $+\infty$ have the
same last entrance across a sufficiently high integer boundary and so
lie on the same orbit by invertibility; likewise for $-\infty$.
This does not restrict the number of recurrent paths with fast records.

For almost every phase the uniform criterion is unchanged if
$\log n_R^\pm$ is replaced by $\log(1/w_R^\pm)$. Indeed every endpoint
of a word interval is obtained by pulling a cut or outer endpoint back
through at most $2n+1$ reflections, including the possible initial port
test. Its coefficients in $1,b,s$ are integers of size $O_a(Rn)$,
since all visited cell indices are $O_a(R)$ and the multipliers are
signs. Apply the almost-sure linear-form bound of 3596 §8 to the
nonzero endpoint difference. Together with the disjoint-copy bound,
$$
 c_{s,a}(Rn)^{-3}\le w\le R/n .
$$
The constant factor three and additive $O_{s,a}(\log R)$ in logarithms
do not change the criterion. Also 4279 gives $\log n=O_{s,a}(R\log R)$
by confinement up to the penultimate step. Thus the missing direction
is specifically a lower bound on the length of the two nested words,
not a bound for all reflected excursions. Failure of this stronger
criterion alone would not disprove the almost-sure statement.

## Exploratory checks (not asymptotic evidence)

Original cut splitting with $s=0.13$, strip $(1,R)$, coordinate just
before the entering $B$ (thus times include that step), rechecked at
65 decimal digits:

| R | left endpoint | right endpoint | periods |
|---|---|---|---|
|4|0.6260679774997897|0.8780339887498948|3|
|8|0.6765778087482124|0.6924758424985279|9|
|12|0.6765778087482124|0.6924758424985279|32|
|16|0.6765778087482124|0.6766016018793941|561|

For 200 phases $(j+0.23)b/200$, $0\le j<200$, the exploratory upper
median widths at $R=8,12,16$ were about 0.00511, 0.000711, 0.0000372.
Runs truncated at 50000 aggregate iterations per phase were coded as
zero; these figures cannot bound the mean. Separately the cut from 0
was followed by splitting in phase at every grid hit through step 51:
on $(l,h)$ use $u=U+Vb$, split where $u-ts=iL$, $L=b$ for odd $t$
and 1 otherwise, and replace $u$ by $u-(2i+1)L$ on each piece with
$i=\lfloor(u-ts)/L\rfloor$. The floating run saw 54 interior splits
at step 51. No equidistribution of translated resonances is established.
