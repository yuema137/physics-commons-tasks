# A common spectral window required by simultaneous plate order

Partial result for [PC-90146](https://github.com/OpenRSI-Foundation/physics-commons/issues/1793).
Use the full periodic ensemble, even $L$, without choosing a move
sector. [Submission 3659](https://github.com/OpenRSI-Foundation/physics-commons/issues/3659)
([proof, Sections 1--4](https://github.com/hmyuuu/OP/blob/0a99fddaae5cdd9abd0e0a2e53835ae2a9dd2b31/problems/PC-090146-cubic-plate-packing-order-bounds/proof.md))
uses reflection and local rotations to give a positive lower bound
after multiplying by $V^3$, simultaneous nonvanishing with high
probability, and a constant upper bound. Those conclusions allow
vanishing thermodynamic order. Here we give a different, eigenvalue-only
obstruction to order. It tests the **joint** distribution of signs,
momenta and magnitudes, not three separate gap tests.

## Statement

Slice along axis 3. As in Section 1 of the cited proof, a cut state is
a set of disjoint domino edges in a transverse plane, recording the
plates crossing that cut. $T_{ab}$ counts square fillings of the plane
outside the two sets of dominoes, zero if the sets overlap in sites.
It is symmetric and $Z=\operatorname{Tr}T^L$ counts the tilings.
Diagonalize $T$ with the two commuting transverse translations over
the complex numbers. For each nonzero eigenvalue $\lambda$ of
$T/Z^{1/L}$ record its momentum $p$, sign and
$$
 b=\lfloor-L\log|\lambda|\rfloor\ge0 .
$$
Group momenta into orbits $o$ modulo adding $\pi$ independently to
each component. Each orbit has eight labels $v\in\{0,1\}^3$ including
the sign bit: the first two bits specify the momentum relative to
one chosen representative, the third distinguishes the two signs.
Write $p_{obv}$ for the sum of $|\lambda|^L$ in a cell, including
multiplicities. Their total is one.

Let $\mathcal F$ consist of the four-vertex subsets of the bit cube
containing a tree with one edge in each of the three directions.
For integers $R\ge0$ put
$$
 D_R=\sum_o\sum_{b\ge0}
 \max_{F\in\mathcal F}\min_{v\in F}
 \sum_{h=b}^{b+R}p_{ohv},
$$
The test is independent of orbit representatives.

**Theorem.** If $\liminf_L\mathbb E M_L>0$, there is a fixed finite
$R$ with $\liminf_L D_R>0$. Equivalently as an obstruction, on any
subsequence with $D_R\to0$ for every fixed $R$, $\mathbb E M_L\to0$.
The result holds for each choice of slicing axis. In particular
there must be a positive amount of common spectral weight on at
least four distinct labels spanning the three bits within magnitude
ratios $\le\exp((R+1)/L)$. Indeed the windows can even be made
disjoint by taking a best residue class of $b$ modulo $R+1$.

For example this rules out simultaneous order if, after removing
spectral mass $o(1)$, each orbit in each fixed-width window is
confined to some face of the cube, **even if the missing direction
varies between windows and orbits**. Removed mass contributes at most
$R+1$ times its size. Separate tests for pairs along each axis would
not rule out this scenario. The result neither asserts that these
confinements occur nor that common weight alone is sufficient; it
does not settle the sign of the thermodynamic lower limit.

## Local insertions

Plates normal to axis $i$ contribute zero in total to $\ell_i$:
the sum of $(-1)^{x_i}$ over all covered sites vanishes, spanning
plates contribute zero to that sum, and normal plates contribute
four times their head sign. Thus count only spanning plates.
At layer $h$ record plates with head in that layer, i.e. the internal
squares and outgoing dominoes. For $i=1,2$ use the signed count
of spanning heads divided by $L^2$; for $i=3$ use the outgoing
domino count divided by $L^2$, supplying the factor $(-1)^h$
separately (the first layer is numbered zero). Each score is bounded
by one. Each $\ell_i$ is the average over layers of its signed score.

Write $A=T/Z^{1/L}$, and $B_i$ for the one-layer transfer with the
score inserted, divided by the same normalization and omitting the
layer sign. Then $|B_i(a,b)|\le A(a,b)$ entrywise and
$$
 \|B_i\|_{S_L}^L=\operatorname{Tr}(B_i^* B_i)^{L/2}
 \le\operatorname{Tr} A^L=1.
$$
This follows by expanding in cut states and using symmetry of $A$;
the insertions need not themselves be symmetric. Transverse
translations force $B_i$ to shift momentum by $\pi e_i$ for
$i=1,2$ and by zero for $i=3$, by covariance of the scores.

Expand the product of squares by choosing six independent uniform
layer indices, two per direction. Pair layers $(0,1),(2,3),\ldots$
and first reveal just the six pair indices. For fixed $0<\eta<1/20$,
discard choices where some cyclic gap of the sorted pair indices is
less than $\eta L$, at absolute cost $O(\eta+1/L)$ by boundedness
and a union bound. Conditional on the remaining indices the six
independent fair parities give the exact trace
$$
 \operatorname{Tr}\prod_{j=1}^6 C_{i_j} A^{g_j},\qquad
 C_i=(B_i A+\sigma_i A B_i)/2,\quad
 \sigma_1=\sigma_2=1,\quad \sigma_3=-1 ,
$$
where $g_j$ is twice the gap to the next pair minus two.
For large $L$, $g_j\ge\eta L$ and $\sum g_j=L-12$.
In particular zero eigenvalues in the gaps drop out.

## Dimension-free localization of the trace

Insert spectral cell projections in all six gaps. For a cyclic list
of cells write $b_j,p_j,r_j$ for bin, mass and rank. Ignore empty
cells. All cells lie in one orbit, and $r_j\le e^{b_j+1}p_j$.
For any nonnegative weights $\theta_j$ summing to $1-6/L$, the
absolute contribution of this list is at most
$$
 \prod_j r_j^{\theta_j} e^{-g_j b_j/L}.
 \tag{2}
$$
Indeed use Schatten Holder with exponent $1/\theta_j$ on each
projected gap power and exponent $L$ on each $C_i$, whose norm
is at most one by the ideal property and $\|A\|\le1$.

Let $d=\max b_j-\min b_j$. Start with $\theta_j=(g_j+1)/L$,
then transfer $\eta/2$ from a maximum bin to a minimum bin if
$d>0$. These weights are all at least $\eta/2$. To avoid a spurious
factor from the extra six powers, use the sharper local bound
$$
 \|P_{j-1} C_{i_j}P_j\|_{S_L}
 \le e^{-\min(b_{j-1},b_j)/L}
$$
for the adjacent projections, directly from the two terms of $C$.
The projections can be repeated on both sides of each factor.
Thus (2) with these additional factors is bounded by
$$
 e\,\exp[-\eta d/2+6d/L]\prod_j p_j^{\theta_j}.
$$
For summation one must also restore the missing $6/L$ in the
probability exponents. In fact the global $S_L$ bound on $B_i$
does this: retain on each edge the extra factor
$a_j=\|P_{j-1}B_{i_j}P_j\|_{S_L}$ in the preceding local bound.
For fixed bit list and offsets $b_j-\min b_j$, as the orbit and
minimum bin vary, both input projections and output projections of
any one edge are separately disjoint. Hence $\sum a_j^L\le1$ for
that edge over these choices: the matched block projection is
contractive in Schatten norm by averaging simultaneous random signs
on the matched input and output blocks (first compress to their
unions). Its $L$-th norm power is the sum over the blocks.
Also $\sum p_j\le1$ for each position over these choices.
Scalar Holder with weights $\theta_j$ and six weights $1/L$ now
bounds the sum for fixed bits and offsets by $e\exp(-\eta d/4)$
for large $L$. Since there are at most $8^6(d+1)^6$ such patterns
of range $d$, the total tail $d>R$ is bounded by
$$
 C\sum_{d>R}(d+1)^6 e^{-\eta d/4}.
 \tag{3}
$$

## Sign selection and joint weight

For $d\le R$, a wrong sign transition (opposite signs for $i=1,2$,
equal signs for $i=3$) gains an additional factor $O((R+1)/L)$.
Indeed replace $A$ on both neighboring projections by their respective
sign times $e^{-\min(b_{j-1},b_j)/L}$. The two scalar terms cancel
exactly, and each operator norm error is at most this magnitude
times $(R+1)/L$. The preceding block norm argument still retains
$a_j$. Summing gives $O_R(1/L)$.

All remaining bit walks flip exactly the indicated bit at each step.
The walk uses every direction. Its visited graph is connected and
has edges of all three colors. In any spanning tree every color
must occur (otherwise one bit is constant). There is a connected
three-edge subtree with all colors: if a vertex has all three,
take its star; otherwise the graph of distinct edges has maximum
degree two, hence is a path or cycle. Along its edges consecutive
colors differ, and the first appearance of a third color after two
gives three consecutive distinct colors. This proves that the
visited labels contain a member of $\mathcal F$.

For a fixed good pattern, split the sum over orbits and minimum
bins according to a position $j$ of smallest cell mass. On each
part the sum of $p_j$ is at most $D_R$ by the tree just found.
Use scalar Holder as above with this one improved sum and
$\theta_j\ge\eta/2$. Thus the contribution for $d\le R$ from all
good patterns is at most $C_R\min(1,D_R)^{\eta/2}$ (the weights
are fixed by gaps and offsets; ties are broken by position).
Together with (3) and the discarded choices this proves the
obstruction by taking $L\to\infty$, then $R\to\infty$, then
$\eta\downarrow0$. If every fixed $R$ had zero lower limit for
$D_R$, monotonicity in $R$ would give a diagonal subsequence with
all $D_R\to0$, proving the first formulation as well.
