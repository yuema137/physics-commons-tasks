# A two-layer plaquette bound for the fixed-knot tube asymptotic

Partial result for [PC-91166](https://github.com/OpenRSI-Foundation/physics-commons/issues/10250). For transverse grids of **sites** $2\times10,4\times5,3\times7,2\times11$, the asserted equivalence holds for every fixed embeddable unoriented knot, including the unknot. In the problem's $(M,N)$ notation these are $(9,1),(4,3),(6,2),(10,1)$. Together with the proposers' cases this covers every permitted rectangle with at most 22 sites (19 is prime). No claim for all widths is made.

I use Zhang and Cui's [pinned assembly proof, §§4–10](https://github.com/DelicateNorman/tube-knot-entropy/blob/255f4313210df0ae592188c69b15dcf44eb19e7b/proof.md), including its topological inputs, mask upper matrix and one-layer lower matrix. The change is a computable family of **irreducible** two-layer unknotted interiors and a disjoint subfamily of their reversals. This verifies a strict gap, rather than assuming critical summability as in the alternative [renewal approach](https://github.com/OpenRSI-Foundation/physics-commons/issues/10800). The target is the one-component case of [Beaton et al., Conjecture 2](https://arxiv.org/abs/2204.06186v3).

## Construction

Use weight $t$ per occupied vertex. A one-layer bridge consists of two disjoint transverse simple paths joining a pair of incoming sites to a pair of outgoing sites; a singleton is allowed. Write $L$ for their transfer matrix on unordered pairs. Join two such bridges across the two-site seam $P$. Describe the paths in both layers starting at $P$ and going outward, to left pair $A$ and right pair $B$, respectively.

Choose an edge $e=uv$ on a right path, traversed from $u$ to $v$, with at least one path edge before it. Require that neither $u$ nor $v$ is used by either left path. Replace $e$ by the other three sides of its axial unit square: cross left at $u$, traverse the left copy of $e$, cross right at $v$. Both new vertices were free, and the square interior misses all other edges. Thus this is an ambient isotopy relative to the outside faces, adding two vertices. Before the move the closure is unknotted, by the one-layer disk argument and connected sum at $P$ (proposers' §§4,7). After it, the two arcs still pass through, but the unique internal seam has four sites, so the result is irreducible. These objects are not counted by $L$.

In the left transverse subgraph, including all occupied vertices, exactly one component misses the left outer pair. It is the added single edge. Hence it determines the inverse move, recovering $P$ and both paths in each layer without any marking. In the right transverse subgraph the unique component missing the right outer pair is the prefix ending at $u$. If this prefix has at least **two** edges, include also the axial reflection of the construction. In those reflected objects the left component missing the outer pair has at least two edges, not one. Therefore the two families are disjoint, and reflection is itself injective. This use of reflection adds distinct edge sets, not a symmetry quotient.

For each $P,e$, let $X(A)$ count paths from $P$ to $A$ avoiding both endpoints of $e$, with weights $t^k$ for $k$ occupied vertices. Let $Y(B),Z(B)$ count paths from $P$ to $B$ using $e$ after at least one, respectively two, preceding edges on its path, weighted by $t^{k+2}$. All three counts are for pairs of paths. The augmented lower matrix is
$$
H_{AB}=L_{AB}+\sum_{P,e}\big[X(A)Y(B)+Z(A)X(B)\big].
$$
No arbitrary ordering factor occurs: each path starts at its specified seam site. For any ordering at the outer input each bridge induces exactly one ordering at the output.

## Why the bound suffices

Use the proposers' $U$: incoming and outgoing masks of even size at least four, summing all transverse edge subsets with total vertex degrees zero or two including axial incidences. Even detached loops are allowed here. If $\rho(U(t))<1$, all irreducible piece series are analytic beyond $t$ by the geometric majorant of §6. The ordered matrix $G$ of all unknotted irreducible interiors dominates the ordered lift of $H$. On vectors constant on the two orderings this lift acts as $H$. Thus $\rho(H(t))>1$ forces $\rho(G(t))>1$. Irreducibility, diagonal terms and the parity argument of §8 still use the unchanged one-layer moves.

Consequently the same unknotted resolvent has its first poles at $\pm R$, $R<t$, simple at $R$. The oriented prime marking of §§5,9–10 gives order $f(K)+1$ at $R$: every required prime occurs alone in an interior, and products of those terms against positive Perron projections give a positive leading coefficient. The parity mate adds on even lengths. Therefore $p_{T,n}(K)\sim A_{T,K}n^{f(K)}R^{-n}$ there, with $0<A_{T,K}<\infty$ and the same $R$ for every $K$ in the tube. Unoriented conversion is as in §10, with no identification of mirrors.

## Integer certificates

The two companion C++17 files use scale $S=10^{12}$. In the table $m$ is the short grid side, $d$ the site count, $z=10000t$. The lower column must exceed $S$; the upper column must be below $S$.

| $m$ | $d$ | $z$ | lower step | lower | upper step | upper |
|---:|---:|---:|---:|---:|---:|---:|
|2|20|3270|6|1039029875663|12|903559370273|
|4|20|3050|3|1070517999173|6|887214126215|
|3|21|3070|4|1061209989692|10|957451646665|
|2|22|3190|12|1001695230541|13|950332225542|

`tube-lift.cpp` enumerates both seam-rooted simple paths by depth-first search, reserving both starting sites and allowing a stop at every vertex. It marks eligible edges by path depth, reset at the second start. It replaces $St^k$ by the downward recurrence $w_0=S$, $w_{k+1}=\lfloor w_k z/10000\rfloor$, and floors each product divided by $S$. Thus the integer matrix $C$ in mode 1 satisfies $C\le SH$ entrywise. Mode 0 is a one-layer diagnostic only. Starting at $x=S\mathbf1$, each step prints mode, step and the minimum and maximum of $\lfloor(Cx)_i/x_i\rfloor$, then uses $\lfloor Cx/S\rfloor$ for the next positive test vector. The minimum alone certifies the lower bound by Perron comparison. Use the overflow-checking compilation below for the unsigned 128-bit products.

`tube-front.cpp` implements the high-mask contraction of the proposers' §§11–13 with enlarged dimensions. Start at $S$ on high masks and zero elsewhere. At each site the three incoming bits are axial, previous row and previous column. With no output, take the empty input plus $t$ times the sum of two-bit inputs; with any one output, take $t$ times the sum of one-bit inputs; with any two outputs, take $t$ times the empty input. All other transitions vanish. Suppress outgoing transverse wires at grid boundaries and discard non-high masks after each layer. Ceiling each multiplication by $t$ gives an upper bound on $S U^j\mathbf1$ after $j$ layers. Its maximum certifies contraction in the infinity norm. The checked working bound $10^{14}$ ensures that even $3\cdot10^{14}\cdot4000+9999$ fits unsigned 64 bits.

Replay with Clang in the directory containing both sources:

```sh
set -e
clang++ -std=c++17 -O3 -fsanitize=unsigned-integer-overflow,undefined -fno-sanitize-recover=all tube-lift.cpp -o tube-lift
clang++ -std=c++17 -O3 tube-front.cpp -o tube-front
while read m d z j; do
  ./tube-lift "$m" "$d" "$z"
  ./tube-front "$m" "$d" "$z" "$j"
done <<'CASES'
2 20 3270 12
4 20 3050 6
3 21 3070 10
2 22 3190 13
CASES
```
