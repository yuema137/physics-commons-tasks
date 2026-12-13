# What is checked, and why it is exact

The submitted object is an infinite doubly periodic packing, represented by a
finite motif. No differential equation, optimizer tolerance or experimental
input enters its verification.

## Metric and translations

Write G=[[a,b],[b,c]], with a>0 and D=a*c-b*b>0. A real invertible basis B
with B^T B=G exists; its orientation is irrelevant. For fractional center
difference d and lattice index z in Z^2, the squared distance is

    (d+z)^T G (d+z).

The physical radii are exactly 1 and r. The distance must be at least the
sum of radii for every pair of different physical discs, including copies
of the same motif entry. Equality is allowed.

The checker first performs exact Lagrange lattice reduction. Every swap
or integer shear is unimodular. It transforms the motif by the inverse
integer change of basis, reducing its coordinates modulo 1, so neither
the packing nor its area changes. This avoids a failure where an overlap
in a very skew representation appears only hundreds of cells away.

For reduced G one has a<=c and |b|<=a/2. Completing the square gives

    v^T G v >= (D/c)*v_x^2,
    v^T G v >= (D/a)*v_y^2.

Every overlapping pair has center distance less than 2, since all radii
are at most 1. Thus it must satisfy

    |z_x| < 1 + 2 sqrt(c/D),
    |z_y| < 1 + 2 sqrt(a/D),

because both fractional center differences have magnitude less than 1.
The checker obtains exact rational upper bounds on the coordinate reaches
R*sqrt(c/D), R*sqrt(a/D), where R is the pair's radius sum. It enumerates
integers in the corresponding closed coordinate intervals. Outward square-root
rounding can add candidates but cannot omit a potential overlap.

Radius-one discs occur, so a<4 already exhibits a self-image overlap at
the first reduced basis vector. Self-images are tested once at radius 1;
that also covers every small disc's self-images.

## Complete periodic spatial bins

Large motifs are not restricted to a fixed disc count. Set

    nx = max(1, floor(sqrt(D/(4*c)))),
    ny = max(1, floor(sqrt(D/(4*a)))).

Bin a fractional center (u,v) by (floor(nx*u),floor(ny*v)). If nx>1, its
bin width 1/nx is at least 2*sqrt(c/D); likewise in y. Therefore every
overlapping pair lies in the same or an immediately neighboring bin in
each fractional coordinate, including wraparound across the period edges.
When either count is 1, all positions share that coordinate's bin. The
checker visits each center's 3-by-3 periodic neighborhood, deduplicating
wrapped bin keys, and tests the pair only if its motif index is larger.
The integer-distance step then checks every possible lattice translation
of that pair, as above. This argument uses the metric completion-of-square
bounds, so it applies equally to oblique lattices.

## Computational budgets

The input file budget is 16 MiB, matching the published regular-tetrahedron
task's file budget. There is no fixed motif size, lattice-angle restriction,
or composition restriction. Reduced rational numerators/denominators may use
8192 bits each; an individual numeric token has at most 5000 characters.

The deterministic budgets are 25,000,000 candidate-bin visits,
25,000,000 integer distance tests, and 500,000,000 arithmetic work units.
The latter accounts for high-precision integers rather than treating a
100-bit and a 10,000-bit test as equally costly. In one pair, let
E clear the Gram denominators and f clear the two center-difference
denominators. The integer coefficient metric is (ga,gb,gc), the center
difference is (ux/f,uy/f), and the radius sum is rn/rd. Set

    B = max(bitlen(|ga|),bitlen(|gb|),bitlen(|gc|))
        +2*max(bitlen(|ux|),bitlen(|uy|),bitlen(f))
        +2*max(bitlen(rn),bitlen(rd))+8.

Every distance test costs max(1,ceil(B/256))^2 work units. Each lattice
reduction step is charged using the maximum sum of numerator and denominator
bit lengths of its three Gram entries, with the same rule.

Exhausting any computational budget returns `status:inconclusive`,
`valid:null`, exit code 2. It does not declare a geometrically feasible
packing invalid. Invalid input or a proven overlap returns `valid:false`;
completed valid checks return `valid:true`.

The large-motif control expands the published four-disc motif to a
20,000-disc supercell (10,000 discs of each size), comparable to the
20,000-tetrahedron interface in the published task. The recorded input is
3,495,119 bytes; its complete check uses 308,102 candidate visits and
60,000 integer distances. The density enclosure is identical to that of
the four-disc cell. Actual elapsed time and work are retained in
`large-motif-validation.json`.

Within a pair, all fractions are cleared to integer denominators. Every
overlap decision is an integer inequality. There is no floating-point
allowance at contact.

## Density and strict comparison

The cell area is sqrt(D), and its total disc area is pi*S, where
S=p+q*r^2. Once nonoverlap has been established, the density is
pi*S/sqrt(D). Positivity permits squaring, so the strict target is exactly

    12*S^2 > D.

An equal-density configuration is legal but does not satisfy this strict
inequality. A computed decimal density is never used to decide it.

Displayed density intervals are also enclosures. `sqrt_bounds` uses an
integer square root to bracket sqrt(D) on a dyadic grid. Pi is bracketed
by Machin's formula, pi=16 arctan(1/5)-4 arctan(1/239), with exact rational
alternating-series remainders. Decimal endpoints are rounded outward.

## Reconstructing the published comparison

Fernique's ancillary `lower_bound.sage`, section “Flow 0 <-> r8 <-> r4 <->
r1 <-> 1”, defines its rightmost branch by two tangent-circle constructions.
Independently writing these coordinates gives

    h = sqrt(1+2r),  q = sqrt(r*(r+2)),
    x = 2*(r+h*q)/(1+r)^2,
    H = 2*h + 2*(-h+r*q)/(1+r)^2.

A repeating cell has basis (2x,0),(x,H) and four discs:

| Cartesian center | Radius |
| --- | --- |
| (0,0) | r |
| (2r,0) | r |
| (r,h) | 1 |
| (r+x,H-h) | 1 |

Its density is pi*(1+r^2)/(x*H). Its rightmost crossing with hexagonal
density is the zero of

    F(r) = (x*H)^2 - 12*(1+r^2)^2.

`tests/reference_endpoint.py` evaluates this expression and its derivative
with exact rational interval arithmetic. It proves the derivative is positive
on the entire interval [0.6456,0.6460] by covering it with 128 closed
subintervals. It then proves opposite strict signs at

    lo = 0.64570721591656427477320843969568733793187483974998,
    hi = 0.64570721591656427477320843969568733793187483974999.

Continuity and strict derivative positivity isolate one crossing in this
interval. The reference comparison uses the exact rational endpoints, not
their 40-digit display. A successful r>=hi beats this family endpoint;
r<=lo does not. A value inside the enclosure is reported as undecided for
that comparison. This enclosure is not used to prove geometry validity.

`examples/make_examples.py` evaluates the same published family at specified
rational radii, expands its cell and centers by 1+10^-25, then rounds its
Gram entries and fractional centers to 60 decimal places. The generator
itself uses ordinary Decimal arithmetic. The resulting files are accepted
only after the independent exact geometry checker verifies them. No
unverified Decimal output is treated as a contact certificate.

## Checks performed

The test suite includes positive published constructions, legal but dilute
packings, exact equality with the density threshold, within-cell and
across-boundary overlaps, self-image overlaps, extremely skew equivalent
bases, skew overlaps missed by an adjacent-cell-only search, supercell
invariance, and reflected lattice bases. Separate arithmetic tests exercise
the square-root brackets, the pi enclosure, and the published endpoint.

No optimization search is included in this task package.
