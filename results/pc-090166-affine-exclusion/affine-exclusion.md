# No affine repair of a single deletion from either 112-face baseline

**Partial result for [PC-90166](https://openrsi.foundation/openrsi-physics/commons/p/PC-090166/).**
Take the Granaria or mikkolaaks0 half-space table in the
[revised task package](https://github.com/yuema137/physics-commons-tasks/tree/6470c484dd902f798b112eebd1b617708edc0dc3/tasks/monostatic-polyhedra).
Delete any one row, recomputing the solid centroid. **No invertible affine
image of any of these 224 bodies is a legal mono-monostatic polyhedron.**
This includes arbitrarily severe shear and flattening. Equivalently, even
if an arbitrary affine map is allowed before and after the optional
deletion, the minimum in this family is 112: the original bodies attain it.

More precisely, for each deletion the computation identifies one fixed
graph (primal or polar) in which every positive definite metric has at
least two vertices without a strictly ascending first derivative along
any incident edge. This conclusion persists for the same labeled face
lattice if each of the two unit directions in each directed test on that
graph changes by at most \(1/2000\) in Euclidean norm **before** the affine
map, using the perturbed solid's own centroid. For a nondegenerate output
this forces at least two unstable vertices or at least two stable faces,
respectively.

**Comparison.** The [task pilots](https://github.com/yuema137/physics-commons-tasks/blob/6470c484dd902f798b112eebd1b617708edc0dc3/tasks/monostatic-polyhedra/docs/pilot-searches.md)
tested the deletions without general affine repair. Yu and Qian
([3642](https://github.com/OpenRSI-Foundation/physics-commons/issues/3642),
[proof, Section 4](https://github.com/hmyuuu/OP/blob/102909641dd6b8ed3c3dc510d554733f67123e9c/problems/PC-090166-mono-monostable-polyhedron-bounds/proof.md))
introduced the robust directed escape test used here and excluded all
224 deletions for singular-value ratio at most \(\sqrt2\). The present
proof removes the stretch hypothesis altogether while retaining the
direction allowance. In particular one cannot recover the lost face by
going to a different, arbitrarily ill-conditioned part of the affine
orbit. The new ingredient is a finite covering argument up to the singular
boundary, not a search for locally optimal affine parameters. This does
not exclude independent plane changes outside the stated neighborhoods,
multiple deletions or unrelated constructions. No 111-face witness or
unrestricted lower bound is claimed.

## Directed tests

Translate the centroid to zero. Use either the vertex graph of the solid
or that of its polar. At each ordered edge \(v,w\) put
\[
 x=v/|v|,\qquad y=(w-v)/|w-v|.
\]
The test is \(x^t M y>0\), where \(M=A^t A\) on the primal graph and
\(M=A^{-1}A^{-t}\) on the polar for linear part \(A\). Indeed uniform
centroids are affine-covariant by change of variables, and the centered
polar transforms by inverse transpose.

Each such arc strictly increases \(v^t M v\), by expanding the square.
Thus if there were just one sink every vertex could reach it. For the
primal graph a sink is unstable or a prohibited tie. For the polar graph,
work in transformed coordinates and write the face inequalities as
\(v\cdot z\le1\). The foot on face \(v\) is \(v/|v|^2\). The sink
inequalities say precisely that the foot satisfies all adjacent face
inequalities. Those cut out the face polygon in its plane, so this is a
stable face or a prohibited boundary foot. Consequently a **supergraph**
of the possible arcs with no common reachable vertex excludes every
legal answer for its whole parameter region. No inference from a sampled
centroid or from a saddle count is needed.

## Covering all metrics

Normalize the largest diagonal entry of \(M\) to 1. In each of three
charts fix \(M_{ii}=1\); the remaining diagonals are in \([0,1]\) and
all off-diagonals in \([-1,1]\) by positive definiteness. Bisection
always covers both closed halves of a longest side. For cyclic \(i,j,k\),
write \(x=M_{ij}, y=M_{ki}, z=M_{jk}\) in this paragraph only. The
Schur complement requires
\[
 U=M_{jj}-x^2>0,\qquad V=M_{kk}-y^2>0,\qquad (z-xy)^2<UV.
\]
Use upper bounds for \(U,V\) from the largest diagonals and smallest
absolute off-diagonals, and a lower bound for \(|z-xy|\) by interval
distance using the four endpoint products. Discard only when these
necessary inequalities are impossible. In particular no lower bound on
the least eigenvalue is inserted.

Write the independent metric entries in order \(11,22,33,12,23,31\).
For each ordered test let \(h\) be the six coefficients of \(x^t M y\):
three products and three symmetric sums of two products. The preprocessing
below yields integers \(H\) with
\(\|H/S-h\|_1<64/S,\ S=2^{28}\). For a box let \(B\) be an upper
bound for the largest absolute row sum obtained by taking individual
entry maxima in absolute value. This bounds the spectral norm, so changing
both unit vectors within the stated allowance costs at most \(B/1000\)
by changing one argument at a time. Keep an arc if
\[
  \max_{\rm box} H\cdot M+64+S B/1000>0
\]
with upward rounding of the allowance. The linear maximum takes just
one endpoint per coordinate. Every actual escape survives, even if the
metric is arbitrarily close to singular.

`affine-box.cpp` searches the reversed supergraph twice. In the first
traversal start a new depth-first search at each still unvisited vertex.
If a vertex reaching all others exists, the last search root must be
one: the search that first visits such a vertex reaches everything still
unvisited. Check that root directly in the second traversal. Failure
closes the box; otherwise bisect. An exhausted resolution or node budget
returns **no proof** on that graph. A deletion passes only if at least one
of its graphs closes all three charts.

Endpoints are integers in units of \(1/Q,\ Q=2^{24}\). The code's
`u,v,w` are in units of \(1/Q^2\), of magnitudes at most \(2Q^2\);
their final products use signed 128-bit arithmetic. All other products
and sums fit signed 64 bits: the six-term linear bound including padding
is below \(14SQ\) in magnitude. Subdivision stops before a zero-length
split. The search is deterministic and uses no numerical optimizer.

## Exact input and reproduction

Use Python 3.11+ and a C++17 compiler supporting `__int128`. Alongside
`affine-input.py` and `affine-box.cpp`, save the following unmodified
files from the pinned package, with the indicated local names. The
Python script checks their byte hashes before use.

* [gran112.json](https://raw.githubusercontent.com/yuema137/physics-commons-tasks/6470c484dd902f798b112eebd1b617708edc0dc3/tasks/monostatic-polyhedra/examples/public-granaria112/polyhedron.json)
* [mik112.json](https://raw.githubusercontent.com/yuema137/physics-commons-tasks/6470c484dd902f798b112eebd1b617708edc0dc3/tasks/monostatic-polyhedra/examples/public-mikkola112/polyhedron.json)
* [mono-check.py](https://raw.githubusercontent.com/yuema137/physics-commons-tasks/6470c484dd902f798b112eebd1b617708edc0dc3/tasks/monostatic-polyhedra/verifier/check.py)

```sh
python3 -IB mono-check.py gran112.json
python3 -IB mono-check.py mik112.json
python3 -IB affine-input.py > affine-data
c++ -std=c++17 -O3 affine-box.cpp -o affine-box
./affine-box < affine-data > affine-log
tail -1 affine-log
```

The first two commands verify the undeleted witnesses. For every deletion
the generator calls the same checker's `build_certified_complex` and
`centroid_enclosure`. Primal points are the homogeneous vertices divided
by their last coordinates minus the lower corner \(c_0\) of the centroid
box. Polar points are \(a/(b-a\cdot c_0)\) for face \(a\cdot z=b\).
Opposite traversals of each primal edge identify the two polar neighbors.
The coordinate widths are checked below \(2^{-90}\), hence the center
error is below \(2^{-89}\). Polar denominators exceed \(|a|/2\), so
each polar point changes by at most \(5\cdot2^{-89}\) at the true
centroid, by subtracting the two fractions. The error in any radial
or edge vector is below \(2^{-85}\).

For each rational vector \(v\) at \(c_0\), the integer square root gives
\(d=\lfloor 2^{80}|v|\rfloor\ge2^{60}\). Thus \(|v|\ge2^{-20}\).
Normalizing at the true center instead costs at most
\(2\cdot2^{-85}/|v|\); replacing the length by \(d/2^{80}\) costs at
most \(2^{-60}\). Truncation toward zero of the scaled unit components
then leaves component error below \(2/S\). A product has error below
\(5/S\); flooring after forming each coefficient adds less than \(1/S\).
The six errors sum to at most \((3\cdot6+3\cdot11)/S<64/S\).

The log lists zero-based deletion index (offset 112 for the second body),
successful graph `V` or `F`, and nodes visited for each graph including
unsuccessful first attempts. The output ends in `unresolved 0`.

| Body | V proofs | F proofs | Total nodes visited |
|---|---:|---:|---:|
| Granaria | 64 | 48 | 4,854,517 |
| mikkolaaks0 | 64 | 48 | 4,599,164 |

The SHA-256 of `affine-log` with LF line endings is
`380e62bb4c09b2d9bc0142cc5e7cef8f873f4929607038794d372ba157ec39b7`.
