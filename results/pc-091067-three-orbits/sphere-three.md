# Three orbits cannot hide an incommensurate sphere motion

**Partial result for [PC-91067](https://github.com/OpenRSI-Foundation/physics-commons/issues/9456):**
$4\le N\le10$. Saturation is unnecessary for the lower bound.
We use the exclusion of $N<3$ and upper construction of Zhang and Cui
([9456, §§4–13](https://github.com/DelicateNorman/hidden-sphere-wave/blob/430e4f787d2e1947d93aa5f9c3b129baf73e146b/proof.md)),
and Feng-Yuan Kuang's exclusion of two independent unit translations
([10380, §§1–3](https://github.com/fykuang02/open-problem/blob/34fc8ed90f12afde5feca90421367adfb9ac7a6c/problems/PC-91067/README.md)).
The new step is the exclusion of three orbits.

Assume three orbits satisfy both tests. Let $k\le1$ count antipodal
unit pairs of the full lattice $L$, and $m_{ij}$ count unit vectors
in the difference coset for each of the three unordered pairs.
By the primitive count of 10380,
$$ k+\sum m_{ij}\ge12. $$
Indeed there are six relative velocity and six strain variables.
Including the trace inequality, at most twelve homogeneous inequalities
cannot cut out zero (use the kernel or prescribe strict signs).
The same reasoning works after discarding duplicate inequalities.
By the [Kepler density bound](https://doi.org/10.4007/annals.2005.162.1065)
the covolume is at least $3/\sqrt2$, since the packing fraction is
$3(\pi/6)/\det L$. A nontrivial finite character with a wave violates
the first test by taking a nonzero real or imaginary part on the
kernel supercell with zero strain.

Any coplanar group of at least four unit vectors in a difference coset
is exactly a rectangle. Indeed every triple is an empty triangle in
the translated plane lattice: the interior of any chord lies inside
the unit ball. Its edges generate the plane lattice by the elementary
empty-triangle argument of 9456 §11. Four points thus give equal
areas for all four triangles, hence a parallelogram, necessarily a
rectangle. A fifth point is impossible. In particular its perpendicular
sides generate the full plane lattice and have squared lengths summing
to at most four.

## 1. Four affinely independent contacts

Suppose some pair $L,p+L$ has affinely independent unit differences
$a_1,\ldots,a_4\in p+L$. Write a third center as $x=\sum t_i a_i$
with $\sum t_i=0$. Set $b=\sum\lfloor t_i\rfloor a_i$ and let $j$
be the sum of fractional parts. For $j=0$ we have $x\in L$. For
$j=1$, $x$ lies in the tetrahedron with vertices $b+a_i\in L$,
so $x=b\in -p+L$: the weighted mean of squared distances to the
vertices is $1-|x-b|^2$ and all distances are at least one.

For $j=2,3$ set $g_i=1-\{t_i\}>0$, $u=\sum g_i a_i$.
The points $b+\sum a_i-a_l$ belong to $(3-j)p+L$, so
$|u-a_l|\ge1$ for every $l$. But
$$
 \sum_l g_l(|u-a_l|^2-1)=(2-j)|u|^2\le0 .
$$
Thus all four distances are one, and affine independence gives $u=0$.
Consequently $x\equiv(4-j)p\bmod L$, excluding $j=3$. After changing the origin the
three orbits are $-p,0,p$ modulo $L$. In particular $3p\notin L$,
else $p$ is a period. The argument also shows that **every**
independent tetrahedron of unit vectors of $p+L$ contains zero:
apply the argument now to $x=-p$, for which only $j=1$ is possible.
Its barycentric weights $\lambda_i$ are at most $1/3$, since
$|a_i+a_l|\ge1$ for distinct indices by the outer-pair distance, so
$0=\sum_l\lambda_l a_i\cdot a_l\ge(3\lambda_i-1)/2$.
No weight vanishes, since the other three would be $1/3$, giving
$3p\in L$. There are exactly four unit vectors: for a fifth, express
it in affine coordinates $c_i$ of the first four. If two or more
are positive, replace a vertex minimizing $c_i/\lambda_i$ among
positive entries. The new tetrahedron is independent but a remaining
positive-index weight $\lambda_l-\lambda_i c_l/c_i$ is nonpositive.
If only one $c_i$ is positive, that original
vertex is a convex combination of the fifth and the other vertices,
impossible on the strictly convex sphere.

The differences $a_i-a_4$ generate $L$. Indeed apply the argument to
every $x\in-p+L$; only $j=1$ is possible, and $x=b$ is an
integer combination with coefficient sum minus one. Subtract two such
representations.

The $2p$ group cannot have an independent tetrahedron: using the same
argument on the outer pair would put the third site at $\pm3p$
modulo $L$ instead of zero. Thus it has at most four contacts. For
the two consecutive $p$ groups the eight rows have rank at most seven:
their pairwise differences involve only the three components of the
second velocity difference. If $k+m_{2p}<5$, the total contact rank
is below twelve, leaving a kernel with trace sign chosen freely.
Thus $k=1$ and the $2p$ group is a rectangle.

Each unit $b'\in2p+L$ is $\sum n_i a_i$ with integer coefficients of
sum two. Write $n_i=2\lambda_i+w_i\cdot b'$, where $w_i$ is the gradient
of the affine barycentric coordinate. Its norm is the area of the
opposite face parallelogram divided by the tetrahedral determinant,
hence at most $(3\sqrt3/2)/(3/\sqrt2)<4/3$: a triangle in a unit
disk has area at most $3\sqrt3/4$ (maximize on the circle, then use
concavity of log sine on the triangle angles). Thus $n_i\le1$.
The only alternative to a pair sum is $\sum_{l\ne i}a_l-a_i$.
But $\sum_{l\ne i}a_l=\sum_{l\ne i}(1-3\lambda_l)a_l-3\lambda_i a_i$
has strictly negative dot product with $a_i$, since the nonnegative
coefficients in the sum total $3\lambda_i>0$. This alternative is
longer than one.

By equality of the sums on opposite corners and affine independence,
the four distinct pair sums form a four-cycle: each opposite pair
partitions the four indices. Relabel so the sums are all choices from
$\{1,2\}\times\{3,4\}$. All four cross dot products equal $-1/2$.
The two differences are perpendicular to each other and to both
midpoints, so in orthonormal coordinates
$$
 a_{1,2}=(\pm x,0,h),\qquad a_{3,4}=(0,\pm y,-l),\quad
 hl=1/2,\quad x^2+h^2=y^2+l^2=1
$$
with positive parameters. The lattice is generated by the two axial
differences and $a_3-a_1$ of vertical magnitude $h+l>1$.
Therefore a unit translation must be one of the two axial differences
up to sign; interchange pairs so $2x=1$.

### Phase test

Represent the sites by $0,a_1,2a_1$. If the first axial character is
nontrivial, self rows annihilate the first component at all sites.
The $a_1,a_2$ rows between consecutive sites then annihilate the
vertical components separately, since their phases differ. The same
argument on each doubled outer pair sum annihilates the second
components at both outer sites, and the remaining middle component
vanishes by the $a_3$ row.

Otherwise the $a_1,a_2$ rows give common first and vertical components
at all three sites. Write $Z$ for the vertical component and $Y_i$
for the second components, $i=0,1,2$. For each sign $\epsilon=\pm1$
put $r=\chi((0,\epsilon y,-l)-a_1)$. The equations give
$$
 Y_i-\epsilon lZ/y=r(Y_{i+1}-\epsilon lZ/y),\quad i=0,1,
 \qquad Y_0+\epsilon(h-l)Z/y=r(Y_2+\epsilon(h-l)Z/y).
$$
The outer doubled rows also force the first component zero if any
$r\ne1$, as must occur for a nontrivial character. For $r\ne1$
elimination gives $Y_1=\epsilon(h+l)Z/y$. If both phases are
nontrivial this forces $Z=0$ and all $Y_i=0$. If one is trivial the
$Y_i$ are equal, and the other sign forces their common value to be
both $\epsilon lZ/y$ and $-\epsilon(h-l)Z/y$, again zero with $Z=0$.

## 2. All groups coplanar

The count forces two rectangles and at least three contacts in the
third group. Put the common site at zero. For the first rectangle
take perpendicular sides of lengths $a,B$, each at least one.
The separation $H$ of lattice planes parallel to it satisfies
$H=\det L/(aB)\ge3/(2\sqrt2)>1$.

**Parallel rectangles.** In the same plane lattice each perpendicular
generating pair gives the same half-diagonal class: the four nearest
points are a four-way tie in a rectangular grid, possible only at a
cell center. Thus the two offsets have representatives
$p=(a/2,B/2,h)$ and $-p$, with $h^2=1-(a^2+B^2)/4$; equal heights
would give the same site. Their separation gives $2h\ge1$.
Now $aB\le2(1-h^2)\le3/2$, so $H\ge\sqrt2$ and
$2h\le\sqrt2$. For third-group contacts consider the layers of
$2p+L$ at heights $2h+jH$. Only $j=0,-1$ can meet the unit ball,
since $2H-2h\ge\sqrt2$. The first contributes at most one, only
when $2h=1$. In the shifted layer the nearest grid points can
number one, two or four. Four would require a half-diagonal
projection and $H-2h=h$, hence $2p\equiv-p$ modulo $L$ and
$3p\in L$. Translation by $p$ would then be a period, contrary
to using the full period lattice.

Thus the only remaining contact count is $4,4,3$ with $k=1$.
Here $h=1/2$, and since $H>1$ the unit translation is planar:
up to interchange $a=1,B=\sqrt2$. Writing the third generator as
$(u,v,H)$ reduced to the centered grid cell, the shifted layer must
tie on exactly one edge: $|u|=a/2$ or $|v|=B/2$, not both, and
$u^2+v^2+(H-1)^2=1$. All these candidates fail the primitive test.
Orient the two rectangles consecutively from $-p$ to zero to $p$.
They have identical contact vectors. Subtract corresponding rows:
the strain terms cancel, leaving only the three components of the
second velocity difference. The eight rows therefore have rank at
most seven; the other three and the self row bring this to at most
eleven in twelve variables. A nonzero kernel vector with trace
nonpositive follows by choice of sign.

Thus the second rectangle occupies two levels with two vertices each:
there are at most two levels in the unit ball and the rectangle is
centrally symmetric. The two vertices in a level are nearest planar
lattice translates, so their difference is a side generator of the
first rectangle (a diagonal tie would give four in that level).
Call its length $a$. Perpendicularity now splits
$L=a\mathbb Z\oplus\Lambda$, where $\Lambda$ has basis
$b=(B,0),c=(l,H)$ in the perpendicular plane. Indeed the other
side of the second rectangle spans one level increment and is
perpendicular to the common generator. Choose signs so $l\ge0$.
Write $C=|c|$. The projections of the second rectangle's two levels
onto the $b$ direction both lie strictly inside $(-B/2,B/2)$
(else additional ties), so $l<B$. Likewise $b\cdot c<C^2$ by
interchanging the rectangles.

The two other sites have representatives $(a/2,p),(a/2,q)$, where
$p,p-b$ and $q,q-c$ are nearest vectors of length
$r=\sqrt{1-a^2/4}$ in their planar cosets. For the third pair only
axial displacement zero works: a nonzero axial displacement requires
$a=1$ and zero planar displacement, impossible for distinct sites.
Thus $q-p$ is at distance one from $\Lambda$ with at least three ties.

The triangle $0,b,c$ is nonobtuse. Its circumcenter
$U=(B/2,Y)$ has $Y=(C^2-Bl)/(2H)>0$, $Y\le H/2$.
The lattice is tiled by this triangle and its half-turn copies.
Its circumcircle is empty: for $i b+j c$ the squared distance to
$U$ minus the squared radius is
$B^2 i(i-1)+C^2 j(j-1)+2ij b\cdot c$.
For opposite signs this is nonnegative by replacing both squared
lengths by $b\cdot c$ and using $(i+j)(i+j-1)\ge0$.
Thus the Voronoi vertices are $\pm U$ modulo the lattice.
Indeed the lifted paraboloid samples $(x,|x|^2)$ have a lower
supporting plane on each such empty triangle; these triangles cover
the plane, so any empty circle through three noncollinear sites
defines one of these supporting planes (its projected face overlaps
a triangle interior). Consequently $|U|=1$ and $q-p\equiv\pm U$.
There are four ties precisely for $l=0$, by the same distance formula.

Both $B,C\le2r\le\sqrt3$. If $b\cdot c>B^2/2$ then $|b-c|<C$,
so all sides of this nonobtuse unit-circumradius triangle are at
most $\sqrt3$, one strictly smaller. All angles would be at most
$60^\circ$, one strictly smaller, impossible. Likewise
$b\cdot c\le C^2/2$.

Write $p=(B/2,\pm t)$ with $t=\sqrt{r^2-B^2/4}<Y$.
The vertical coordinate of $q$ lies strictly between zero and $H$:
$q\cdot c=C^2/2$, $|q_x|\le B/2$ and $lB\le C^2/2$ give positivity,
and similarly for $c-q$. Since $q\equiv p\pm U$ and $2Y\le H$,
the required $c$ increment is zero or one. Thus $q_x$ is zero or
$l$ modulo $B$, hence exactly zero or $l$ by the strict nearest
bound and $l\le B/2$. In either case $q$ or $c-q$ is $(0,r)$,
so $r=C^2/(2H)$. Interchanging the rectangles gives
$r=B^2/(2H')$ with $H'=BH/C$, whence $B=C$.

Let $\theta$ be the angle between $b,c$. The unit circumradius gives
$B=2\cos(\theta/2)$, $Y=\sin(\theta/2)$,
$r=1/(2Y)$ and $t=r\cos\theta=r-Y$.
If $l=0$, then $a=B=C=\sqrt2$, $p=b/2$, $q=c/2$.
There is a forbidden sign wave: take axial phase one and both planar
phases minus one. Give zero amplitude to the origin, and amplitudes
$c,-b$ to $p,q$ respectively (no axial components). Their own
contacts to zero are annihilated; on the four outer diagonals
$(\pm b\pm c)/2$ the signs change once per flipped component,
giving zero dot products.

If $l>0$, there are only three outer contacts, so $k=1$. Neither
planar basis length is one ($B=C\ge\sqrt2$ and $|b-c|\ge B$);
thus $a=1$. Now $r=\sqrt3/2$, $\cos\theta=1/3$.
By simultaneous inversion and choice of representative take
$q=(0,r)$. Necessarily $p=(B/2,t)$: the other sign gives vertical
difference $r+t$, which is not $\pm Y$ modulo $H$ since
$(r+t-Y)/H=3/8$ and $(r+t+Y)/H=9/8$, neither an integer.

### Last phase check

If the axial phase is nontrivial, the unit axial self contacts kill
the axial components. Each double contact to zero then kills both
endpoint projections separately. The two planar directions at each
outer site span the plane since $t>0$, and all amplitudes vanish.

For trivial axial phase put $z=\chi(b)$, $w=\chi(c)$. The doubled
contacts equate axial components between sites up to their phases,
so all vanish unless $z=w=1$. Use planar amplitude coordinates
$(x,y)$ scaled so a displacement $(B/2,t)$ acts by $x+y$
(multiply the two velocity components by $B/2,t$, respectively).
The rows to $p$ are $(1,1),(-1,1)$ with phases $1,z^{-1}$;
to $q$ they are $(0,3),(-2/3,-7/3)$ with phases $1,w^{-1}$.
The outer rows from $p$ to $q$ for shifts $0,b,b-c$ are
$(-1,2),(1,2),(1/3,-10/3)$.
Thus if the origin has coordinates $(x,y)$ the two others are
$(x+u,y-u),(x+3u,y)$ using the unshifted rows. The remaining equations
are
$$
 2u=(1-z)(y-x),\quad 6u=(w-1)(2x+7y),\quad
 z(x+3u+2y)=x+2y-u,\quad
 z(x+3u-10y)=w(x+11u-10y).
$$
If $z=1$ and $w\ne1$, these give $u=0$ and
$2x+7y=x-10y=0$. If $z\ne1$, the first and third give
$(z+1)x=(z-1)y$ and $u=-x$. Hence $\operatorname{Re}(x\bar y)=0$.
The second gives $|7y-4x|=|7y+2x|$, forcing $x=0$ and then
$y=u=0$. This excludes every infinite-image wave and completes
the three-orbit exclusion. Populations four through nine remain open.

