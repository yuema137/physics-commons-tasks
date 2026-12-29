# A weak-chirality compatibility obstruction for the 300-bead annulus

This is a partial result for [PC-90020](https://github.com/OpenRSI-Foundation/physics-commons/issues/66).
I use the two revised sectors exactly as stated there. Write \(k=k_c\),
\(b\) for the total boundary vertex count, \(P=L_0+L_1\), and
\(m=900-b\) for the number of bonds. Let
\[
 J=-1-\sqrt{9+4k^2},\qquad
 D=\sum_{ij\ {\rm bonds}}(E_{ij}-J),\qquad
 R=E-6P-mJ=D+E_{\rm bend}+E_{\rm tilt}.
\]
The subtraction uses the actual mesh's boundary data, not an
optimized perimeter. In particular all bounds on \(R\) below are
inequalities for the **original energy** with the line term retained.

The [Zhang–Cui result, PCR-1515, Sections 3–4](https://github.com/DelicateNorman/pc-90020/blob/24869d78c219a0a77b8b636607387c830f92a070/proof.md)
gives the sharp isolated-face bond relaxation \(M(k)\) and hence
\(R\ge\frac32(600-b)(M-J)\), a fourth-order correction at zero.
Their comparison of a particular catenoid with planar unit-bond
disks fixes the interior directors normal. Here **all** directors
and meshes in the indicated classes are varied.

**Theorem.** As \(k\downarrow0\),
\[
 \inf_{\rm disk}D=\Theta(k^4),\qquad
 \inf_{\rm cat}D=\Theta(k^2).
 \tag{1}
\]
In fact a sequence of legal states with \(D=o(k^2)\) necessarily
limits, up to subsequences and rigid motions, to a planar annulus
tiled by equilateral triangles of one common side length.
Conversely every such legal annulus admits \(D=O(k^4)\).

Restoring the two nonnegative penalties gives the following
stronger obstruction. For absolute \(c,k_0>0\), \(0<k<k_0\),
\[
 E\ \ge\ 6P+(900-b)J+c k^2
 \quad\text{if the mesh is a catenoid or if } b<100.               \tag{2}
\]
The order of this residual for disks with \(b<100\) is sharp.
The restriction on \(b\) does not exclude any sufficiently close
disk minimizing sequences: in particular
\[
 E_{\rm disk}(k)\ \ge\
 \inf_{\rm disk}\{6P+(900-b)J\}+c k^2,
 \qquad
 E_{\rm cat}(k)\ \ge\
 \inf_{\rm cat}\{6P+(900-b)J\}+c k^2 .                            \tag{3}
\]
Thus the leading independent-bond gain is already unattainable
at quadratic order for both sector comparisons, for different
reasons. The planar disk can achieve that gain in the bonds alone;
the catenoid cannot even do that. The bounds do not order the two
sector energies.

## 1. The residual and its zero-scale geometry

For directed edges use \(e_{ij}=(r_j-r_i)/|r_j-r_i|\),
\(d_{ij}=u_i\cdot u_j\). Put \(f=\sqrt{9+4k^2}-3\) and
\(\beta=2k/(6+f)\). The exact identity is
\[
 E_{ij}-J=(6+f)|h_{ij}|^2,\qquad
 h_{ij}=u_i\times u_j-\beta d_{ij}e_{ij}.                          \tag{4}
\]
Indeed \(f(6+f)=4k^2\), and
\(E_{ij}=2-6d_{ij}^2-4k d_{ij}(u_i\times u_j)\cdot e_{ij}\).
Director signs do not affect (4)'s squared norm.
The bending and tilt penalties are
\[
 15\sum_{\rm int}\frac{|g_i|^2}{\sigma_i},\qquad
 2\sum_i(1-(u_i\cdot n_i)^2),
 \quad g_i=\sum_j w_{ij}(r_i-r_j),
\]
with half-cotangent sums \(w_{ij}\), dual areas and angle-weighted
unit normals as in PCR-1515 Section 1 and the
[discretization](https://arxiv.org/abs/1912.08172). Dual areas
are positive by the length-box calculation there and bounded above
since \(1.73<2\) excludes degenerate triangles uniformly.

Suppose \(D=o(k^2)\) along a sequence. Fix a face list by passing
to a subsequence, fix one vertex at zero, and take limits of all
positions and directors. This is possible by connectedness and the
bond cap. No distinct vertices coalesce. By (4) all director lines
agree in the limit, and after signing the directors to converge to
the same unit \(n\), adjacent differences are \(O(k)\). Hence
\[
                 (u_j-u_i)/\beta\longrightarrow e_{ij}^0\times n,
 \qquad e_{ij}^0\perp n,                                          \tag{5}
\]
where superscript zero denotes a limit. This follows by taking
the dot and cross products of (4)'s residual with \(u_i\).
Summing (5) around a triangle gives zero sum of its three oriented
unit edge vectors. Thus the triangle is equilateral, and across
shared edges the side length is the same. All points lie in one
plane normal to \(n\). The two possible third vertices along an
edge must be different for the two incident faces by hard exclusion.
Propagation from one face therefore develops the mesh in one
triangular lattice. Since its vertices are distinct and its faces
are elementary lattice tiles, it is embedded even in the limit.
In particular the two boundary polygons are nested by the planar
annulus topology. Their hulls have distance zero. Convex hull
distance is continuous under vertex convergence, contradicting
the catenoid condition \(d_{\rm hull}\ge1/2\). This gives the
uniform quadratic lower bound for catenoid \(D\) by contradiction,
without needing closedness of the neck test.

Conversely on a planar equilateral mesh of side \(l\), normalize
\(n+\beta(r_i\times n)/l\) to obtain \(u_i\) (choose the plane
through zero). The residuals are \(O(k^2)\). A disk with \(b=60\)
of this kind and a legal catenoid are certified in PCR-1515
Section 1. For the catenoid, constant directors already give
\(D=mf=O(k^2)\).

To rule out \(D=o(k^4)\) even for disks, apply the above limit
and take one oriented triangle \(i,j,l\) with current unit face
normal \(N_f\). Then
\[
 N_f\cdot(h_{ij}+h_{jl}+h_{li})
       =N_f\cdot[(u_j-u_i)\times(u_l-u_i)] .
\]
The absolute right side divided by \(\beta^2\) tends to
\(\sqrt3/2\) by (5). This contradicts \(h_{ij}=o(k^2)\) on every
bond and proves (1). For comparison, writing \(x=\cos t\) in
PCR-1515's face formula, its chiral factor satisfies
\(C(x)^2=x^2\sin^2t-x^2(1-x)^2/3\).
Taking the single-bond optimum \(\tan t=\beta\) gives
\(0\le M-J=O(k^4)\); the same triangle argument gives the reverse
order for an isolated equilateral face, using its sharpness.

## 2. A local compatibility test at nineteen vertices

It remains to exclude \(R=o(k^2)\) on meshes with \(b<100\).
Suppose otherwise. The limit is the planar tiling of Section 1.
Interior vertices have degree six. Boundary degrees sum to \(4b\)
by the edge count, so at most \(2b\) edges go from boundary to
interior. Since \(300-b>2b\), there is an interior vertex with
six interior neighbors. The central star and the stars of these
six neighbors contain the full radius-two triangular array of
19 distinct sites in the limit and hence on the fixed abstract
mesh. Only this patch will be used.

Rotate the configurations so the central director is exactly the
vertical unit vector \(n\), translate the central vertex to zero
and use a convergent subsequence. Choose the orientation of the
normals upwards in the limit. Write \(z_p\) for actual vertical
heights, with \(z_0=0\), and \(l\) for the common limiting side.
Let \(d\) range over the six horizontal unit vectors of the limiting
lattice. Use \(p+d\) for the adjacent label in unit lattice
coordinates. At the seven star centres the penalties imply
\[
                    g_p=o(k),\qquad n_p-u_p=o(k).                   \tag{6}
\]
Indeed the signs have been chosen consistently near the common
limit and each term is nonnegative.

The vertical components of \(g_p\) and horizontal components of
the normals satisfy
\[
 \begin{split}
 (g_p)_z&=\frac1{\sqrt3}\sum_d(z_p-z_{p+d})+o(\|z\|),\\
 (n_p)_\parallel&=-\frac1{3l}\sum_d d\,z_{p+d}+o(\|z\|).           \tag{7}
 \end{split}
\]
Here \(\|z\|\) is the maximum absolute height on the patch.
The first formula uses continuity of cotangents. For the second,
write each face as a graph on its projected triangle. At first
order its normal has horizontal part minus the height gradient.
The normalized vertex average weights these gradients equally
in the limit, since the angles tend to \(\pi/3\). For consecutive
unit directions \(d,d'\), the gradient coefficient of \(z_{p+d}\)
is \(4(d-d'/2)/(3l)\). Adding its two occurrences and dividing
by six gives \(d/(3l)\). The centre coefficient vanishes.
This argument needs no rate on convergence of the planar coordinates:
the horizontal normals vanish identically at zero heights for
all nearby planar coordinates.

The joint linear operator on the right sides of (7), without
remainders, has trivial kernel on \(z_0=0\). Here is a small
exact certificate. Use axial coordinates, so the two moment
rows at each site undergo an invertible change of basis. The
following is standalone Python using only rational arithmetic.

```python
from fractions import Fraction as Q
d = [(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
c = [(0,0)] + d
sites = c + [(2*x,2*y) for x,y in d] + [
    (x+u,y+v) for (x,y),(u,v) in zip(d,d[1:]+d[:1])]
A = []
for a,b in c:
    for j in range(3):
        row = [0]*19
        row[sites.index((a,b))] = -6*(j == 0)
        for x,y in d:
            row[sites.index((a+x,b+y))] = (1,x,y)[j]
        A.append(list(map(Q,row[1:])))
for j in range(18):
    i = next(i for i in range(j,21) if A[i][j])
    A[i],A[j] = A[j],A[i]
    pivot = A[j][j]
    A[j] = [x/pivot for x in A[j]]
    for i in range(j+1,21):
        r = A[i][j]
        A[i] = [x-r*y for x,y in zip(A[i],A[j])]
assert all(A[j][j] == 1 for j in range(18))
```

The pivots before division are
\(1,-1,-1,8,3/4,-1,-19/2,9/19,1,1,1,1,-6,-25/3,1,16/25,1,-8\).
Since (5) and the central rotation give \(u_p=n+O(k)\),
(6)–(7) and injectivity in finite dimension imply
\(\|z\|\le C O(k)+o(\|z\|)\), hence \(\|z\|=O(k)\).
This step is essential: otherwise the nonlinear geometry errors
could exceed the first-order twist.

Finally, the discrete gradient in (7) has identically zero
central discrete curl:
\[
             \sum_{d,d'} d\times d'\ z_{d+d'}=0
\]
by swapping the two indices. Consequently
\(\sum_d d\times(n_d)_\parallel=o(k)\). But (5) and (6) say
that the same sum divided by \(\beta\) tends to
\(\sum_d d\times(d\times n)=-6n\), a contradiction. This
proves (2). For sharpness of the residual order, use the planar
disk above with all directors normal: \(R=mf\).

## 3. Implications and limits

For \(b\ge100\), \(6P+mJ\ge600+800J\) since \(P\ge b\).
This tends to \(-2600\), whereas the unit planar disk with
normal directors gives \(-3000\) for every \(k\). Thus such
large-boundary disks stay uniformly away from the disk infimum
near zero, and their energies also exceed the disk baseline
infimum plus \(ck^2\) for small \(k\). Together with (2) this
gives (3), regardless of attainment.

In particular, at the scale where \(J=-4-(2/3)k^2+O(k^4)\)
first rewards chirality, the isolated-face correction alone
misses a strictly positive fraction of that scale. This is not
a claim about a Taylor coefficient of either sector infimum:
the achiral cost of realizing the geometry may itself be positive
above the subtracted baseline. The proof does not determine that
cost or exclude earlier crossings, and makes no assertion about
intermediate states or the value of the first crossing.
