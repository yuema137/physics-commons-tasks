# Rigidity at the ferromagnetic boundary: noncollinear triangles and critical chains

**Partial result for [the spin-liquid question](https://github.com/OpenRSI-Foundation/physics-commons/issues/6413).** On either lattice suppose that, after subtracting the fully polarized energy, the exchange is a sum of all translates of finitely many positive semidefinite two- or three-site Heisenberg terms vanishing on polarized spins. Allow arbitrary noncollinear triangles, and collinear critical triangles with the antiferromagnetic edge joining the two outer sites (positive bonds in the singlet-projector convention are ferromagnetic). Allow arbitrary overlap and cancellation of bond coefficients. We do **not** require the individual kernels to be just the symmetric spaces.

If the resulting exchange has generating support, every translation-invariant minimizing state has
$$
\omega(\mathbf S_x\cdot\mathbf S_y)=1/4\qquad(x\ne y).
$$
The same holds in each periodic state whose translation average minimizes. Thus this whole class admits neither the liquid nor even the periodic quantum paramagnet. The result does not decide exchanges outside this class.

The [earlier symmetric-kernel criterion, Theorem 2](https://github.com/OpenRSI-Foundation/physics-commons/issues/8438) uses local swap rigidity. It cannot be applied directly to the rank-deficient triangles here; even a different finite symmetric-kernel decomposition is impossible in the quartic example below. [The product obstruction](https://github.com/OpenRSI-Foundation/physics-commons/issues/9107) does not require a triangle decomposition but excludes particular factorizations, not general entangled states. The question reports small-segment numerical evidence at the collinear critical point. Exact degenerate finite-chain states, including singlets, are known there; see [the alternating-chain solution](https://arxiv.org/abs/0806.1604). The issue is what survives in infinite volume.

## Reduction to one relation

Write $P_{ij}=1/4-\mathbf S_i\cdot\mathbf S_j$ for the singlet projector. A shifted triple is $\sum_{i<j}c_{ij}P_{ij}$. On the one-down basis its real matrix is
$$
M=\tfrac12\sum_{i<j}c_{ij}(e_i-e_j)(e_i-e_j)^T .
$$
The two-down block is identical under spin flip and the other blocks vanish. Conversely any real symmetric three-by-three matrix with zero row sums gives such a term by $c_{ij}=-2M_{ij}$ off the diagonal. Thus a positive term splits spectrally into positive rank-one blocks $rr^T$ with $\sum r_i=0$ (absorbing eigenvalues into $r$). A zero component gives a positive bond projector. Otherwise the local kernel kills the contraction with $r$ on the one-down and the flipped two-down bases.

The polarized state attains the lower bound. In a translation-invariant minimizer every positive summand has expectation zero, so every local density matrix is supported on the corresponding kernels. This applies also to the inverted shapes $x\mapsto -x$: inversion does not change the translated exchange energy since two-point expectations are even by translation and disjoint-site commutativity. Thus both decompositions are minimized, without assuming inversion symmetry of the state.

After changing the overall sign, put the unique negative component at $x_1$ and the other two at $x_0,x_2$. Put $v=x_1-x_0$, $w=x_2-x_1$. The relabeled vector can be written
$$
r=(b,-a-b,a),\qquad a,b>0.
$$
This ordering is increasing for some linear functional: prescribe value one on both independent steps, or use that the collinear steps point the same way by hypothesis. For a collinear critical term the matrix is rank one with the indicated sign pattern; equivalently the three projector coefficients are proportional to $1/a,1/b,-1/(a+b)$ on $01,12,02$. Consider the bi-infinite line of sites
$$
z_{2j}=x_0+j(v+w),\qquad z_{2j+1}=z_{2j}+v.
$$
They are distinct by strict increase. Triples starting at even indices are translates of the original triple, and those starting at odd indices are inverted translates in reverse order. The restricted state is invariant under a shift by two.

Use letters $X=|0\rangle,Y=|1\rangle$ as **kets**, concatenation for tensor product, and $C=YX-XY$. A ket will be called null when its rank-one projector has expectation zero. Such kets remain null with any other tensor factors appended on either side, by positivity. At starting index $j$ the triple constraint gives
$$
d_{j+1} C Z-d_j Z C\ \text{ null},\qquad
Z=X,Y,\qquad d_{2i}=a,\quad d_{2i+1}=b . \tag{1}
$$
For $Z=X$ the one-down coefficients are $(d_{j+1},-d_j-d_{j+1},d_j)$; bit flip gives the other relation up to sign. In particular $C/d_j$ slides through a letter to become $C/d_{j+1}$. The sign of the ratio matters.

## Infinite-line lemma

Every two-step stationary state satisfying (1) has zero singlet probability on every bond. We prove this first for an extreme two-step stationary state. This suffices: states satisfying the zero-expectation constraints form a closed face of the compact convex set of two-step stationary states. Its extreme points are therefore extreme in that larger set, and the result extends by closed convex hull.

For such a state write $p(F)=\omega(|F\rangle\langle F|)$ for a ket starting at site zero. For a fixed prefix $F$ of length $m$, sliding through any number of intervening letters and summing over a complete word basis shows
$$
p(FC)=p(F)\,\omega(|C\rangle\langle C|_{m,m+1}). \tag{2}
$$
Indeed the joint expectation on the right before factorization, with the pair displaced by $2k$ to the right, is identical to $p(FC)$ for every $k$: (1) identifies the two kets modulo the null space and $d_{m+2k}=d_m$. Its Cesàro average factorizes by shift ergodicity. For a direct justification, averages of translates of the pair projection divided by its norm are positive contractions asymptotically commuting with each local observable. Any weak operator limit point in the state representation is central and shift invariant. Insertion of that contraction and its complement decomposes the state into positive invariant functionals, hence both are proportional to the state by extremality. This gives (2).

Write $p_j$ for the expectation of the unnormalized pair projector starting at $j$. Sliding once and summing over the third letter shows $p_j/d_j^2=p_{j+1}/d_{j+1}^2$. If either parity has positive weight then both do. For $n\ge1$, telescope
$$
YX^n-X^nY=\sum_{j=0}^{n-1}X^j C X^{n-1-j}
\ \equiv\ \frac{\sum_{j=0}^{n-1}d_j}{d_{n-1}}X^{n-1}C
$$
modulo null kets. The two endpoint words each contain $n-1$ consecutive $X$'s in common, but these start at position one. To compare at the correct parity, let $u_j(n)$ be the probability of $n$ consecutive $X$'s starting at $j$. Taking squared seminorms, using (2) and discarding the $Y$ requirement on each end gives
$$
\left|\frac{\sum_{j=0}^{n-1}d_j}{d_{n-1}}\right|^2
 u_0(n-1)p_{n-1}\le 2[u_1(n)+u_0(n)]. \tag{3}
$$
Here $u_j(0)=1$. The shifted version of (3) holds as well. For even $n$ the numerator is $n(a+b)/2$. Since $u_1(n)\le u_0(n-1)$ by dropping the first letter and using period two, and $u_0(n)\le u_0(n-1)$, positivity of $p_{n-1}$ forces $u_0(n-1)=0$ for all sufficiently large even $n$. The other parity gives the same conclusion.

Now take the largest $m$ with positive run probability at either parity, allowing $m=0$. Apply (3) at that parity with $n=m+1$. Both terms on the right vanish while the left is positive since every $d_j>0$. This contradiction proves the lemma.

## Consequences on the lattice

The lemma kills both consecutive singlet projectors in each triple in expectation. Thus the corresponding swaps fix the state vector in its GNS representation, and so does the outer swap, a product of the two. Every nonzero exchange edge occurs in at least one of the rank-one terms or positive bonds. Since the support generates the lattice, paths give every transposition. This proves the correlation assertion. Vanishing of each positive singlet probability passes from an orbit average to every periodic component. In a pure periodic spin-invariant state, however, a spin at the origin and its translates by unbounded periods have correlation tending to zero by clustering and zero one-point means. This proves the exclusion.

In particular choose one representative $v$ of each unoriented nearest-neighbor direction on either lattice, and take exchange $-1$ on those bonds and $1/4$ at $2v$, zero otherwise. In the shifted Hamiltonian each direction is the sum of translates of
$$
\tfrac12(P_{01}+P_{12})-\tfrac14P_{02}
$$
on $0,v,2v$. The one-down matrix is $(1,-2,1)^T(1,-2,1)/8$; the full local kernel has dimension six, not four. The preceding proof settles the infinite-volume boundary case indicated numerically in the question. It also works with any finite positive superposition of these rays and the admitted triangles, subject to the exchange conditions.

This example cannot be covered by replacing the triples by finitely many translated positive clusters with precisely symmetric kernels. Indeed each such cluster dominates a positive multiple of every pair singlet projector in it, by its positive first nonzero eigenvalue. For a generating decomposition this would give at least quadratic small-momentum cost on a one-down plane wave: each pair contributes a positive constant times $1-\cos(k\cdot u)$ for its displacement $u$, and the displacements span the plane. Equivalently evaluate on arbitrarily large periodic tori with grid momentum tending to zero. The actual one-down cost per direction is
$$
1-\cos(k\cdot v)-\tfrac14(1-\cos(2k\cdot v))
=\tfrac12(1-\cos(k\cdot v))^2,
$$
only quartic. Thus the conclusion crosses a genuine degeneracy of the earlier local criterion. No assertion is made for general frustrated exchanges lacking the specified decomposition.
