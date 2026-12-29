# The statistics cost of planar Coulomb jellium is below the zero-point scale

For the exact triangular tori of [PC-90854](https://github.com/OpenRSI-Foundation/physics-commons/issues/7066), let $E_B$ be the bottom with **no** permutation constraint and no spin. There is a constant independent of $L\ge2$ such that for all sufficiently large $r_s$,
$$
 0\le E_{\rm pol}-E\le E_{\rm pol}-E_B\le C N r_s^{-2}.
$$
In particular $\delta(r_s)=O(r_s^{-2})$. This excludes any spin dependence at the entire harmonic zero-point scale $r_s^{-3/2}$, including for a possible noncrystalline ground state. Indeed the same comparison holds between the unrestricted bottom and either statistics individually. Thus even subsequential coefficients at that scale must coincide, without assuming they exist as limits. By the field inequality in the question, fields with $h r_s^2\to\infty$ suffice for asymptotically complete polarization, even when $h=o(r_s^{-3/2})$.

**Comparison.** The question's best-known-result paragraph combines classical triangular optimality with localization to give $O(r_s^{-3/2})$; [submission 8182, Theorem 2](https://github.com/OpenRSI-Foundation/physics-commons/issues/8182) gives the explicit polarized trial bound relative to that lattice. Here we compare directly to the *quantum* bottom and do not use a classical minimizer. We pay at most the free Fermi energy scale for imposing statistics. This is not the exponential estimate of Milestone 1, does not order finite-volume spin sectors, and does not decide whether the thermodynamic difference is exactly zero.

## Rescaling and a close-pair estimate

Scale lengths by $r_s$ and multiply the Hamiltonian by $r_s$. Write $a=1/r_s$, $A=\pi N$ and
$$
 K=-\tfrac a2\sum_i\Delta_i+\sum_{i<j}v(x_i-x_j)
$$
with the same Fourier prescription on the rescaled torus. Denote torus distance by $r_{ij}$, and let $\psi$ be a real normalized symmetric ground function of the unrestricted operator. Such a function exists by compactness, taking absolute values and symmetrizing a nonnegative minimizer (the ground eigenspace is linear). Write $\mathbb E$ for integration against $\psi^2$. All constants below are uniform in $L$. By scaling the fixed-shape unit torus kernel and its smooth remainder at zero,
$$
 v(x)\ge-C/L,\quad |v(x)|\le C/r,\quad |\nabla^2v(x)|\le C/r^3
$$
with $r$ the distance to zero.

Translate a single particle by a random displacement with periodized Poisson law of height $t>0$ (Fourier multiplier $e^{-t|q|}$). If $v_t$ denotes the averaged kernel, then for $x\ne0$
$$
 v(x)-v_t(x)=\sum_{\ell\in\mathcal L}
 \left(\frac1{|x+\ell|}-\frac1{\sqrt{|x+\ell|^2+t^2}}\right)-\frac{2\pi t}{A},
$$
where $\mathcal L$ is the period lattice. This follows by integrating the periodized Poisson density $u/[2\pi(|x|^2+u^2)^{3/2}]$ from $0$ to $t$, multiplying by $2\pi$ and removing the zero mode. The image terms are nonnegative and the closest one is at least $(1-1/\sqrt2)/r$ for $r\le t$.

For any real Lipschitz cutoff $f$ on configuration space, the ground-state form identity for $f\psi$ and the variational principle for its translates in coordinate $i$ give
$$
 \mathbb E f^2\sum_{j\ne i}(v-v_t)(x_i-x_j)
 \le \tfrac a2\mathbb E|\nabla f|^2 . \tag{1}
$$
Here the weight is applied **before** translation. The kinetic energy is unchanged by translation, and trial functions need not be symmetric. With $f=1$ this gives
$$
 \mathbb E\sum_{j\ne i:r_{ij}\le t}1/r_{ij}\le Ct,\quad
 \mathbb E\#\{j\ne i:r_{ij}\le t\}\le Ct^2 . \tag{2}
$$
In particular, for $d_i=\min_{j\ne i}r_{ij}$, the probability of $d_i\le t$ is at most $Ct^2$. We need a stronger estimate to avoid a logarithmic loss. In (1) take Poisson height 1 and $f$ equal to 1 for $d_i\le b$, decreasing linearly to 0 at $2b$. For a fixed sufficiently small $b_0>0$ and $b\le b_0$, on its support the closest particle alone supplies $c/d_i$ even after subtracting the entire background $2\pi(N-1)/A$. Since $|\nabla d_i|^2\le2$ almost everywhere, (2) gives
$$
 \mathbb P(d_i\le b)\le C(a/b)\mathbb P(d_i\le2b)\le C ab .
$$
Summing over dyadic shells starting at $a$ now yields
$$
 \mathbb E[{\bf1}_{d_i\ge a}d_i^{-2}]\le C. \tag{3}
$$

## Marking and antisymmetrizing the separated coordinates

Choose Lipschitz $\theta$ equal to $0$ below 1 and $\pi/2$ above 2, with values in between. For every subset $B$ multiply $\psi$ by
$$
 f_B=\prod_{i\in B}\cos\theta(d_i/a)\prod_{i\notin B}\sin\theta(d_i/a).
$$
The squared weights sum to one. The sum of their squared gradients is $\sum_i|\nabla\theta(d_i/a)|^2$ by differentiating a tensor product of unit vectors. By (2) its expectation is $O(N)$. Hence the summed kinetic cost of this partition is $O(aN)$ by the product rule. Call $B$ bad and its complement good. A good coordinate is separated from **all** other original coordinates by at least $a$ on the support, while the mean number of bad coordinates is $O(Na^2)$.

Freeze the original bad positions $z=(x_i)_{i\in B}$, treating them as mixture parameters. Keep the good-coordinate function $(f_B\psi)(\,\cdot\,,z)$, discarding the nonnegative kinetic energy in the frozen variables. To antisymmetrize in the good coordinates, let
$$
 R_i=\tfrac18\min(1,\min_{j\ {\rm good},\, j\ne i} r_{ij})
$$
with empty minimum infinite. Attach to each good point a real normalized smooth bump in an auxiliary copy of the torus, centered there, scaled to radius $R_i$ from one fixed unit-disk bump. Multiply the good function by the normalized exterior product of all these bumps in label order. This vector changes sign under good permutations and has norm one by disjoint support. Its components in a fixed auxiliary basis are ordinary scalar antisymmetric trial functions; energies and norms below are summed over components.

The squared gradient of this vector, summed over physical coordinates, is bounded by $C\sum_{i\ {\rm good}}R_i^{-2}$. Indeed differentiated bumps for different slots stay in disjoint disks and each derivative is orthogonal to its own real normalized bump. The sum for slot $i$ costs at most $C(1+|\nabla R_i|^2)/R_i^2$ by scaling, with $|\nabla R_i|$ bounded in the full configuration metric. Radii can be floored at $a/8$ off the support to justify the Sobolev product rule. The cross term with the scalar gradient vanishes by constant norm. Since $R_i\ge\min(1,d_i)/8$ on good coordinates, (3) bounds the integrated extra kinetic cost by $CaN$. The summed good-coordinate density is unchanged.

## Replacing bad particles without a far-field logarithm

Use a periodic grid along the two period directions with equal mesh $\ell$ between $a/200$ and $a/100$ (choose an integer subdivision). Independently round each bad position to a corner of its containing grid parallelogram by linear interpolation probabilities in each coordinate. In local lifts the mean rounded position is the original one. The probabilities depend only on the frozen parameters, not on the good coordinates.

At each selected vertex with multiplicity $n$ insert a Slater determinant of $n$ orthonormal Dirichlet sine modes on a centered square of side $\ell/4$, extended by zero. Take the modes from the first $\lceil\sqrt n\rceil$ indices in each direction. The squares are disjoint. Each normalized orbital density is centered, bounded by $C/a^2$, and supported within $a/10$ of the original particle assigned to it. The total kinetic cost at that vertex is at most $Ca n^2/a^2$. Since
$$
 \sum_{\rm vertices} n^2\le |B|+2\#\{i<j:r_{ij}\le a\},
$$
the integrated cost is $O(aN)$ by (2).

Antisymmetrize the combined good function and bad determinant with the norm-preserving shuffle normalization. This does not add energy: for fixed $z$ the good coordinates lie outside the radius-$a$ balls about every bad center $z_i$, and the new orbitals lie inside the radius-$a/10$ balls. Different assignments of the good labels thus have disjoint supports with a margin, and symmetric observables give the unshuffled expectation. All operations give a mixture of total squared norm one after summing over $B$, integrating $z$, rounding and summing auxiliary components. In particular there is no division by a probability of avoiding all collisions.

For an upper bound on the new potential we may use independent orbital densities for the bad coordinates. Indeed within a square the exchange subtraction has nonnegative integral for each pair of different orbitals by the nonnegative Fourier coefficients of $v$ applied to the orbital product; between squares the exchange is zero. The direct term labels may be assigned to the rounded particles in any order. Good-bad terms use the orbital densities exactly.

Condition on the original configuration and marks. For any pair involving a replaced particle with $r_{ij}\le a$, the expected new pair energy is at most $C/a$ by integrating the kernel against at least one bounded orbital density on a disk of radius $O(a)$. The old energy is bounded below by $-C/L$, so (2) gives total increase $O(Na)$. For $r_{ij}>a$ each displacement is at most $a/10$ and has zero mean after rounding and orbital averaging, even though the assigned orbital index can depend on all the rounded positions. The linear Taylor term thus cancels. The remainder is at most $Ca^2/r_{ij}^3$ by the Hessian bound. By (2), summing dyadic shells $2^k a<r_{ij}\le 2^{k+1}a$ gives at most $CN\sum_{k\ge0}a\,2^{-k}=O(Na)$. This uses no bound growing with the diameter of the torus.

Combining all costs gives a polarized variational energy for $K$ at most its unrestricted bottom plus $CaN$. Dividing by $r_s$ proves the claim before any volume limit.
