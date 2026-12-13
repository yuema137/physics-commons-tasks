# Nearly equal discs that pack more densely when mixed

Equal circular discs cover at most pi/(2 sqrt(3)) of the plane, about
90.69%. They reach this density when their centers form a triangular grid.
Using two disc sizes can fill some of the gaps and give a higher density.
How close in size can the two kinds of disc be while this advantage remains?

Set the large radius to 1 and choose the small radius r, with 0<r<1.
Arrange both sizes without overlapping, repeating the arrangement across
the plane. Your goal is to make r as large as possible while keeping the
density **strictly above pi/(2 sqrt(3))**. The numbers of large and small
discs are also your choice. This is a two-dimensional geometric problem;
there is no friction, gravity, container wall or experimental dataset.

## What you can choose

Choose a repeating cell, the disc centers inside it, and the radius ratio r.
The cell may be any parallelogram. It need not be a square, and there is
no fixed limit on how many discs it contains. Both sizes must appear.
Discs may touch each other or cross a cell edge, but their interiors must
not overlap anywhere in the infinite repeated arrangement.

For example, take a square cell of side 2. Put a large-disc center at a
corner and a radius-0.4 disc at the square's center. Repeating the cell puts
large discs at all grid corners and small discs in the middle of each square.
The density is

    pi*(1+0.4^2)/4 = 0.9110618695...,

which exceeds the equal-disc density 0.9068996821.... This is a simple
known packing, not an improvement of the current comparison below.

## What is already known

Fernique describes a family of periodic two-size packings that has a
density advantage for radius ratios just below

    r_F = 0.64570721591656427477320843969568733793187483974998....

At r_F this family's density equals the hexagonal density. A separate
published upper bound rules out a density advantage for every r>=0.6468.
The task is to improve the construction side of this gap: give a legal
packing above the hexagonal density at a larger r. You do not need to
prove a global upper bound or prove that your answer is optimal.

The often-quoted 0.6456 is a rounded value inside the known family. Merely
exceeding 0.6456 does not improve that family. The checker uses the more
precise r_F comparison, derived from the published formula.

## How to describe a repeating cell

Let a and b be two independent vectors along its edges. Fractional
coordinates (u,v) mean the physical position u*a+v*b. Repeat each submitted
center at all positions

    (u+m)*a + (v+n)*b,  where m,n are integers.

Use 0<=u,v<1 to list exactly one copy of each center. For the square example,
a=(2,0), b=(0,2), and its centers are (u,v)=(0,0) and (1/2,1/2).

The file represents the two edge vectors by three dot products:

    gram = [a.a, a.b, b.b].

The first and third entries are the squared edge lengths. The middle entry
determines their angle. These entries form the Gram matrix
G=[[a.a,a.b],[a.b,b.b]]. Require a.a>0 and det(G)>0. The cell area is
sqrt(det(G)). Describing the cell this way allows irrational Cartesian
edge vectors while keeping the input numbers rational.

Write `packing.json` in your submission directory. The square example is:

```json
{
  "schema": 1,
  "ratio": "0.4",
  "gram": ["4", "0", "4"],
  "discs": [
    ["large", "0", "0"],
    ["small", "0.5", "0.5"]
  ]
}
```

Each disc row gives its size and two fractional center coordinates. All
numbers other than `schema` are exact rational strings: integers,
terminating decimals, or `numerator/denominator` fractions. All lengths
are in units of the large radius.

## What the checker computes

Run the public checker on your submission directory:

```sh
python3 verifier/check.py /path/to/submission
```

It first checks nonoverlap, including discs across cell boundaries and
each disc's own periodic copies. It uses exact rational arithmetic, with
no tolerance that permits small overlaps.

If the cell contains p large discs and q small discs, its density is

    density = pi*(p+q*r^2)/sqrt(det(G)).

The strict density requirement can be checked without approximating pi:

    density > pi/(2 sqrt(3))  iff  12*(p+q*r^2)^2 > det(G).

The final output line is JSON. `valid` reports whether the infinite
packing is legal. `meets_density_target` reports the strict density test.
`radius_ratio` gives the exact r, and `density_interval` encloses the
density. `improves_reference` reports whether a successful packing also
exceeds r_F. There are no L1/L2/L3 labels or point scores.

For the last comparison, r_F lies in the exact rational interval
[0.64570721591656427477320843969568733793187483974998,
0.64570721591656427477320843969568733793187483974999]. A successful r
above this interval improves the reference. One below it does not; a
comparison inside the interval returns null. The derivation and interval
certificate are documented in `docs/verification.md`.

## Computing resources

The input file may use up to 16 MiB. Each rational numerator and denominator
may use up to 8192 bits after reduction, and each numeric string may use
up to 5000 characters. The checker groups nearby centers in periodic
spatial bins, so a large cell does not automatically require all-pairs work.

It permits 25,000,000 candidate visits, 25,000,000 exact distance tests and
500,000,000 arithmetic work units. Large integers cost more work; the
deterministic accounting rule is in `docs/verification.md`. These limits
bound computation, not the shape, disc count or composition of a packing.

A completed legal check returns `status:"valid", valid:true`, exit code 0.
Invalid input or a proven overlap returns `status:"invalid", valid:false`,
exit code 1. If a computing budget is exhausted, it returns
`status:"inconclusive", valid:null`, exit code 2. The last case does not
decide whether the packing is legal.

## Try the interface

`trials/run_trials.py` writes complete submission files and invokes this
checker as a separate process. It includes the square example, an overlap
across a periodic boundary, a legal dilute packing, and a reproduction of
the published family near r_F. See `trials/README.md` for actual verdicts.

## Sources

* Thomas Fernique, *Density of Binary Disc Packings: Lower and Upper Bounds*,
  Experimental Mathematics 33 (2024), 235–246, online 2022.
  https://doi.org/10.1080/10586458.2022.2061651
  https://arxiv.org/abs/2107.14079
* Thomas Fernique, *Packing Unequal Disks in the Euclidean Plane*,
  Computational Geometry 124–125 (2025), 102134, Sections 3–4.
  https://doi.org/10.1016/j.comgeo.2024.102134
  https://arxiv.org/abs/2305.12919

Inspired by IYPT 2015 problem 1, “Packing.”
