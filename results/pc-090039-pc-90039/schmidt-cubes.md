# Parallel two-level rotations and a full-orbit local bound for stabilizer purity

Partial results on [PC-90039](https://openrsi.foundation/openrsi-physics/commons/p/PC-090039/).
Use the problem's sign-free Pauli strings and $F_2=2^{-N}\sum_P
\langle\psi|P|\psi\rangle^4$. Write $M$ for the diagonal of the
nonincreasing Schmidt amplitudes, padded with zeros. We allow unequal
registers by adjoining leading zero qubits to the smaller one and
extending its local unitary by identity. This preserves the functional
by multiplicativity. Thus both label spaces can be written as
$G=\mathbb F_2^n$. Let $C=U M V^t$ be the coefficient matrix of the
state and put
$$
H_A=UMU^\dagger,\qquad H_B=\overline V M V^t .
$$
These are the positive square roots of $CC^\dagger,C^\dagger C$.

**Theorem.** At every Schmidt rank and for every spectrum:

1. The desired global comparison $F_2(C)\le F_2(M)$ holds if each of
   $H_A,H_B$ is block diagonal on pairs $\{x,x+t\}$ for a nonzero
   binary vector $t$ which can be different on the two sides. The
   allocation of eigenvalues to pairs is arbitrary. In particular each
   side can permute its eigenvectors into the pairs and apply independently
   chosen complex $U(2)$ rotations in all pairs, including pairs straddling
   the original support. Local Clifford postprocessing is free.
2. Without any restriction on the local unitaries, the sorted state
   is a strict local maximum on its orbit modulo global phase. More
   quantitatively, let $g$ be the smallest positive difference between
   distinct amplitudes including an additional zero, and
   $r_i=\|H_i-M\|_F$. If both $r_i\le g^4/64$, then
   $$
   F_2(C)\le F_2(M)-\frac{g^6}{8}(r_A^2+r_B^2).
   $$
   The radius for the reduced matrices does not depend on the number
   of unused qubits.

The paired reduction is [Sierant, Lemma 1](https://arxiv.org/abs/2609.13106v2).
The order-two simultaneous permutation inequality is prior work of
Cao et al.; see also [Nistal's integer-order comparison](https://github.com/jpbruneton/open_quantum_problems/issues/83).
We recall the sorting argument below. The [rank-eight theorem](https://github.com/OpenRSI-Foundation/physics-commons/issues/1196)
covers arbitrary embeddings for two spectral families, while
[the search and obstruction results](https://github.com/OpenRSI-Foundation/physics-commons/issues/1206)
and [fixed-isometry checker](https://github.com/OpenRSI-Foundation/physics-commons/issues/1416)
do not settle general rotations. Our first result excludes a continuous
class of simultaneous, independently controlled rotations at all ranks,
not just relabelings or a finite list of embeddings. The second rules
out arbitrarily close improving states for each fixed spectrum. Neither
allows iteration of the first comparison on a matrix already mixed in
another direction; the unrestricted global question remains open.

## Cube notation and paired reduction

For an amplitude function $f$ on a binary vector space, normalized or
not, let $P(f)$ denote its stabilizer purity polynomial. Then
$$
P(f)=\sum_{x,h_1,h_2,h_3}
\prod_{\omega\in\mathbb F_2^3}\mathcal C^{|\omega|}
 f(x+\omega_1h_1+\omega_2h_2+\omega_3h_3),
\tag{1}
$$
where $\mathcal C$ is complex conjugation. Indeed a Pauli with flip
$h_1$ and phase label $b$ has expectation, up to a fourth root of unity,
the Walsh coefficient of $\bar f(x) f(x+h_1)$. Take its absolute
fourth power and sum over $b$; orthogonality leaves four points with
zero XOR, parametrized by $x,h_2,h_3$, with alternating conjugations.
Conjugating the entire expression does not matter. We also write
$P(C)$ with the two indices viewed as one binary label. On a diagonal
matrix the sum reduces to the one-register polynomial on the diagonal.

We use the Gowers–Cauchy–Schwarz inequality: the absolute value of
the mixed cube sum with vertex functions $f_\omega$ is at most
$\prod_\omega P(f_\omega)^{1/8}$. Indeed, fixing the other two
increments, the two opposite faces have independent base points after
summing over the remaining increment. Cauchy–Schwarz bounds the sum
by the geometric mean of the two sums with a face copied to its
opposite; repeat in the other two directions. Also
$P(f)\le\|f\|_2^8$ by Pauli orthogonality and the bound on each
expectation by $\|f\|_2^2$.

The paired comparison is
$$
P(C)\le\sqrt{P(H_A)P(H_B)} .
\tag{2}
$$
Indeed the Pauli expectation is the trace product of
$M^{1/2}U^\dagger P U M^{1/2}$ and
$M^{1/2}V^t Q^t\overline V M^{1/2}$. The sum of fourth powers is
the Hilbert–Schmidt inner product of the two sums of fourth tensor
powers. Their squared norms with the same normalization are the
paired values, since transpose signs disappear.

## The eight-vertex comparison

Suppose $H$ is one paired matrix of part 1. After an invertible binary
change of basis put the pair bit last. For each common outer label $x$
the two-by-two Hermitian block has eigenvalues $a_x\ge b_x\ge0$.
Apply the inverse Bell preparation circuit on the last two physical
bits of the vectorized matrix (a Clifford transformation). Its four
amplitudes are the Pauli coefficients divided by $\sqrt2$ in the
trace convention, up to phases. Thus their absolute values are
$$
(s_x,d_x n_{x,1},d_x n_{x,2},d_x n_{x,3}),\quad
s_x=(a_x+b_x)/\sqrt2,\quad d_x=(a_x-b_x)/\sqrt2 ,
$$
where $n_x$ is a nonnegative unit vector in three dimensions by
Pauli orthogonality. The other register bits still agree. For a
diagonal block in decreasing order the amplitudes themselves are
$(s_x,d_x,0,0)$ in a fixed labeling.

Take absolute values in (1) and fix the affine cube of outer labels.
For its eight vertices $v$ the remaining two bits range over all affine
maps $l:\mathbb F_2^3\to\mathbb F_2^2$. We show that the sum of the
products of the selected entries cannot decrease when all $n_v$ are
replaced by $(1,0,0)$. Cubes containing $s_v=0$ vanish; otherwise
divide out $\prod s_v$. With $z_v=d_v/s_v\in[0,1]$, the difference
is separately affine in the eight $z_v$, even if we first treat
repeated vertices as independent. It suffices to take $z_v$ zero
or one. Write $S$ for the ones.

If $S$ is the entire cube, the mixed cube inequality on the two-bit
space bounds the sum by $(\sqrt2)^8=16$. This is attained after
replacement: all 16 affine maps into the fixed two-element subgroup
contribute one. Otherwise every contributing map vanishes off $S$.
The zero map contributes one. Rank-one maps have a nonzero fiber
which is an affine plane $D\subset S$. For each such plane their
total contribution is
$$
w_D=\sum_{c=1}^3\prod_{v\in D} n_{v,c}\le1
$$
by Hölder, and replacement gives one. Rank-two maps use six nonzero
vertices. Thus for $|S|<6$ we are done.

For a possible zero fiber $Z$ of size two, partition the remaining
vertices into the three other pairs parallel to $Z$. For pair $j$
with endpoints $v,v'$ put $p_{j,c}=n_{v,c}n_{v',c}$. Its row sum
is at most one by Cauchy–Schwarz. The six rank-two maps with this
zero fiber give exactly the permanent of the three rows: the quotient
by the pair direction has three nonzero differences which can be
permuted arbitrarily by an invertible binary map. View the rows as
independent color distributions with missing mass assigned to failure.
The permanent is the probability of three successful distinct colors.
For any two rows $i,j$ it is at most $1-p_i\cdot p_j=1-w_D$ for the
plane formed by those pairs. Hence it is at most the **average** of
the three plane losses. If $|S|=6$ there is one possible zero fiber.
If $|S|=7$ each plane in $S$ is charged exactly three times before
the division by three: the missing point is paired with any of the
three other points outside that plane, each direction parallel to it.
Thus all rank-two contributions are paid by the plane losses.
This proves the comparison, including degenerate outer cubes.

We have bounded $P(H)$ by the value for a diagonal permutation of $M$.
Sorting and (2) finish part 1.

## Sorting and a strict gradient inequality

For a nonnegative function $f$ split labels into pairs in direction
$t\ne0$, choosing the representative in each pair with zero in the
most significant nonzero bit of $t$. These representatives form a
linear complement. Write pair entries as $a_y+(-1)^b d_y$ for pair
bit $b$. With a fixed quotient cube, sum over the affine bit maps.
In the product expansion a subset of positions chosen for $d$ survives
only if its sign character is trivial on all affine maps. All surviving
coefficients are nonnegative. Thus replacing all $d_y$ by $|d_y|$
does not decrease (1). It sorts each pair in numerical order. Choosing
any inverted pair and its direction strictly decreases the index-weighted
sum of values; finitely many permutations suffice to reach sorted order.

Let $f=\mu$ now be sorted, and write $G_i=\partial_i P(\mu)$ on real
functions. We claim for $i<j$
$$
G_i-G_j\ge(\mu_i-\mu_j)^7 .
\tag{3}
$$
Root the cube at $i$ or $j$ and omit that vertex's factor; multiply
the difference of rooted sums by eight by cube symmetry. In the
preceding coordinates with $t=i+j$ (binary addition), the root bit
is zero or one. Sum over the three increment bits. A product of $d$'s
survives precisely when the selected nonroot positions XOR to zero
as vectors in $\mathbb F_2^3$; the root difference keeps only odd
cardinalities, with positive factor two. Every $a,d$ is nonnegative.
Taking just zero quotient increments and all seven nonroot positions
gives $8\cdot8\cdot2[(\mu_i-\mu_j)/2]^7$, proving (3).

## An unrestricted neighborhood

Let $H=WMW^\dagger$, $\nu=\operatorname{diag} H$, $r=\|H-M\|_F$.
Write $D_{ij}=|W_{ij}|^2$. Then $\nu=D\mu$ and
$r^2=\sum D_{ij}(\mu_i-\mu_j)^2$. By (3), $G-g^6\mu$ is decreasing
in the weak sense even at tied values. Rearrangement for doubly
stochastic matrices therefore gives
$$
G\cdot(\mu-\nu)\ge g^6\mu\cdot(\mu-\nu)=g^6r^2/2,\qquad
\|\mu-\nu\|_2\le\sum_{ij}D_{ij}|\mu_i-\mu_j|\le r^2/g .
$$
For $r\le g^4/64$, expanding the diagonal cube polynomial at $\mu$
costs at most $256 r^4/g^2$ beyond the linear term by the mixed cube
inequality, since $r^2/g\le1$. In expanding $P(H)$ around its diagonal,
terms with one, two or three off-diagonal factors vanish: the XOR of
the two labels is affine on the cube and, unless identically zero,
is nonzero on at least four vertices. Thus with diagonal norm at most
one and off-diagonal norm at most $r$, these remaining terms cost
at most $256r^4$. Together the errors are at most $g^6r^2/8$.
In particular $P(H)\le P(M)-g^6r^2/4$. Apply (2) and arithmetic
mean to get the stated two-sided estimate.

Finally if $r_A=r_B=0$, then $CC^\dagger=C^\dagger C=M^2$, so $C$
is block diagonal by equal singular values, zero on the null block.
This need not make $C$ diagonal at degeneracies. To check strictness
directly, set $v=|\operatorname{diag} C|$ and
$s=\|C-\operatorname{diag} C\|_F$. Then $v_i\le\mu_i$,
$\sum(\mu_i^2-v_i^2)=s^2$. Nonnegativity in (1), retaining only
constant cubes for the loss, gives
$$
P(M)-P(v)\ge\sum_i(\mu_i^8-v_i^8)\ge g^6 s^2 .
$$
The off-diagonal contribution is at most $256s^4$ as before. Thus
near $M$ equality requires $s=0$. For diagonal amplitudes of modulus
$\mu_i$, equality in the triangle bound in (1) requires every nonzero
term to have phase one. Taking all three increments equal to $i+j$
gives $4(\arg C_{ii}-\arg C_{jj})=0$ modulo $2\pi$ on positive
entries. Locally these phases must agree. This proves strictness
modulo the physically irrelevant overall phase.
