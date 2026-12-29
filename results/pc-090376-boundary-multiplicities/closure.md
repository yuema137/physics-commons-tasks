# Boundary multiplicities in the five-station closure-trace problem

PC-90376, partial result, v1. I obtain
$$
M_5\le 403456-2\cdot2\cdot 2^3\cdot16\cdot 8=399360.
$$
The lower bound 1504 is unchanged. This is a bound on persistent ambiguity, not the exact integer or a claim that many complex solutions are physical.

## Inputs from earlier work

I use the problem and reductions of X. Zhang and Z. Cui ([proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/3376), [note](https://github.com/DelicateNorman/five-station-closures/blob/113230e9648b4289ebd344586d607fa594fda785/proof.md), sections 2, 3, 8) and the two-row gauge, product of ratio closures and ambient degree bound of H.-M. Yu and Q. Qian ([accepted result](https://github.com/OpenRSI-Foundation/physics-commons/issues/3527), [proof](https://github.com/hmyuuu/OP/blob/8a10e35680c6fb020b1fc997ea770c8b130f1841/problems/PC-090376-five-station-closure-traces/proof.md), sections 2-4). The new step is to reserve part of that degree at the boundary, using an intermediate family of sections. No claim is made that the original trace sections have isolated boundary zeros.

Here is the precise reduction used. Complexify to independent directed edges with row and column changes $X_{ij}\mapsto A_iX_{ij}B_j^{-1}$. Nonzero loop traces and inverse traces determine loop determinants. The edge determinant ratios between matching arrays thus factor as $a_i/b_j$ (compare two rows on common columns and use a spare column for each triple). Align determinants, then divide corresponding edges by the same square roots. This reduces to determinant-one labels and determinant-one changes, since all determinants of relating changes now agree. Of the 30 normalized squares, three fix rows 0 and 1 up to gauge: after tree normalization they give the traces of $A,B,A^{-1}B$, determining a generic pair up to simultaneous conjugation by diagonalizing $A$ with a fixed eigenvalue order and normalizing one off-diagonal entry of $B$. The pair has scalar centralizer. By dominance and generic regularity as in the cited work, each generic orbit yields one simple affine solution of the remaining 27 equations.

Scalar stabilizers prevent real splitting: reversing and taking daggers in a complex equivalence gives $B_i^{-\dagger}=z A_i$, $A_i^{-\dagger}=z B_i$ for a common real nonzero $z$, giving precisely gains and a common sign. The exceptional algebraic sets pull back under the dominant normalized map and descend through the finite edge square-root cover. The physical locus is Zariski dense by complexifying real and imaginary parts, so every nonempty physical open set meets the good locus.

For each remaining row $r=2,3,4$ keep all six ratios $Y^r_{ij}=X_{ri}^{-1}X_{rj}$ on its four available columns, in separate $\mathbb P^4$ coordinates $[Y:w]$, initially $w=1$. Reversal means adjugation. Let $Z_r$ be the closure, of dimension nine. Work on $Z=\prod Z_r$. There are six hyperplanes per row on individual ratios from the two fixed rows, and nine bilinear sections between rows, one per shared column pair. The general section count in these same degrees is at most $2^9(32+432+216+108)=403456$ by Yu and Qian's balanced assignment and tree computation. We use their bound for **general** sections, not an assertion of equality for trace data.

## Intermediate family

Allow the 18 hyperplanes to be arbitrary and independent. For each of the nine cross sections allow an independent coefficient of $w_rw_s$ and the following matrix-entry products. For a column pair $\{j,a\}$ with $a\in\{0,1\}$ and $j\notin\{0,1\}$ use $Y_{ja}$ in both rows. Allow every product of entries with **different column indices** in the two matrices. For $\{0,1\}$ use $Y_{10}$ and require both different column indices and different row indices. This last rule is invariant under simultaneous adjugation, which interchanges the two restrictions. These are all cross sections since two free rows share columns $0,1,j$. The family contains the trace system: $\operatorname{tr}(\operatorname{adj}(Y_r)Y_s)$ pairs entries differing in both indices. Thus any finite collection of simple affine trace zeros persists under arbitrarily small generic perturbation into this family.

## Four disjoint boundary strata

Choose $a=0$ or $1$, let $b$ be the other, and choose one coordinate covector $q=e_1^T$ or $e_2^T$, the same in all rows. In row $r$ call the other two columns $j,k$ in increasing order. Set $X_{rb}=I$, $X_{rj}=U$, $X_{rk}=V=UW$ with $U,W\in SL_2$. Let $X_{ra}$ go to $[M:h]$ on $\det M=h^2$ in $\mathbb P^4$. This gives a smooth open chart of the ratio closure while the ratios among $b,j,k$ stay affine: the other ratios are $[M:h],[U^{-1}M:h],[V^{-1}M:h]$. Indeed this graph over $SL_2^2$ times the smooth quadric is closed over that open set, contains the dense affine graph and is recovered by projection.

In each row impose $h=0$, $M=pq$ for a projective column $p$. These are two smooth conditions per row (zero height and fixed row line). The product stratum has dimension 21. The six cross sections for pairs involving $a$ vanish identically by the different-column rule. The four choices give disjoint strata: the other column stays finite relative to $j,k$, or the row line differs.

### Counting on a stratum

In each row the anchor hyperplanes have multiplicities one on $ja,ka,jb,kb$, two on $jk$, none on $ab$. On the stratum the first two require $U^{-1}p$ and $V^{-1}p$ to lie on independently prescribed general lines $L_j,L_k$ in $\mathbb C^2$. Thus $W L_k=L_j$ and $p=U L_j$ projectively. This is one linear condition on $W$ together with the two general hyperplanes on $W$ from $jk$. They give two distinct affine points on the quadric $\det W=w^2$: the line-mapping condition can be changed by left and right bases to one entry zero, leaving an irreducible quadric surface in $\mathbb P^3$ whose boundary has dimension one. Two general hyperplanes avoid the boundary and singular locus and cut twice.

For either $W$, the remaining cuts on $U,UW$ are two independent general hyperplanes on $[U:w]$ since right multiplication by $W$ is invertible. They leave a smooth plane conic. Its two points at infinity are general rank-one directions in the following sense: they avoid any prescribed proper closed subset of the rank-one quadric surface of dimension at most one, by the two general cuts. In particular neither $U$ nor $UW$ there has a zero column, and $U L_j\ne0$. These generic statements apply simultaneously to both choices of $W$. On the affine conic $p=U L_j$ avoids either coordinate line except at finitely many points: the condition of mapping $L_j$ to a fixed line is a proper hyperplane and a general conic section is not contained in it.

For each of $2^3$ choices of the three $W$'s, the remaining three cross equations are one per pair of conics on the ratios $Y_{jb}$ (where $j$ is the shared non-anchor column). They use adjugates of $U$ or $UW$, **not** necessarily the matrices themselves. Accordingly also exclude zero rows of $U,UW$ at infinity by the same dimension-one argument. Every matrix used then has both columns nonzero even at infinity. On the product of the conics the three linear systems are base-point free: some allowed different-column product is nonzero for each pair. Their coefficients are independent. General sections have finite transverse intersection avoiding the conic boundaries and the finite exceptional $p$-values above. Indeed incidence imposes three independent parameter conditions everywhere, so excludes any fixed subset of dimension below three; generic smoothness gives transversality. On three copies of $\mathbb P^1$ the intersection number is
$$
[xyz](2x+2y)(2y+2z)(2z+2x)=16
$$
because each conic has hyperplane degree two. Thus there are 128 distinct points per stratum, with all $p$'s having both entries nonzero. The 21 surviving equations are transverse on the stratum by the successive smooth cuts just described.

## Isolation and multiplicity in the full product

It matters that these are isolated even off the stratum for general intermediate coefficients. Work in the chart above near the counted points, requiring the first column of $M$ if $q=e_1^T$ (second otherwise) to have both entries nonzero. In $U^{-1}M,V^{-1}M$ require this designated column to be nonzero as well. The three cross systems not involving $a$ have no base points here by the height product. For each of the other six, a pair is a base point exactly when **both** rows satisfy the two stratum conditions. Indeed the undesignated column must vanish in each matrix by pairing against the nonzero designated column of the other. For $ab$ the extra different-row restriction still permits this since both designated entries are nonzero. Vanishing of the other column forces height zero by the determinant. Conversely these conditions suffice.

Stratify this open chart by which $k$ of the three rows satisfy the two conditions. Dimension is $27-2k$ and exactly $2\binom{k}{2}$ equations are automatic (two per such row pair). Every other equation cuts parameter space independently at a fixed point. Hence for general intermediate coefficients the solution dimension there is at most
$$
2\binom{k}{2}-2k,
$$
negative for $k=1,2$ and zero for $k=0,3$. This incidence bound on finitely many locally closed pieces ensures isolation. All generic conditions used for the four strata hold together in the same irreducible parameter space.

At a counted point the 21 transverse equations can be eliminated analytically, leaving six local variables: three heights and three row-line deviations. More explicitly, permute columns so the designated column is first and normalize its top entry to one. Locally
$$
M=\begin{pmatrix}1&u\\v&vu\pm h^2\end{pmatrix},
$$
with sign from the permutation. The stratum is $h=u=0$ in each row. In the six remaining equations every allowed matrix product uses an undesignated column, linear to first order only in $u$ even after left multiplication by a varying invertible matrix. Height products are quadratic. Hence the six differentials span at most three dimensions. By invertible constant row operations at least three equations have order at least two. The isolated local intersection multiplicity is therefore at least $1^3 2^3=8$ by the local Bézout inequality in smooth coordinates. Equivalently perturb the three order-at-least-one and three order-at-least-two initial jets to general linear and quadratic forms respectively. These have no common projective zero, so the perturbed origin has multiplicity eight by the homogeneous complete-intersection formula; conservation of local number gives the inequality.

Finally perturb to unrestricted general sections in the original degrees. Each isolated boundary point contributes at least eight nearby zeros counted with multiplicity, in disjoint neighborhoods also disjoint from the persisting simple affine trace zeros. This is local conservation of number on smooth charts; other components elsewhere need not be controlled. The general count is bounded above as recalled earlier. Reserving $4\cdot128\cdot8=4096$ gives the claimed bound. No subtraction is made directly from a specialized fiber without perturbation.
