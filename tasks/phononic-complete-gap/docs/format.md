# Input and certificate format

All real inputs are integers or rational strings, e.g. `"3/7"` or `"0.125"`.
JSON floating-point numbers are rejected. A complex value is either a real
rational or `[real, imaginary]`. Repeated JSON keys are rejected.

## Evaluator-owned instance.json

    {
      "id": "example-pair",
      "materials": [
        {"name":"A", "density_kg_m3":1000, "young_GPa":"2", "poisson":"1/4"},
        {"name":"B", "density_kg_m3":2500, "young_GPa":"7", "poisson":"-1/4"}
      ]
    }

The two entries are material indices 0 and 1. Density and Young's modulus
must be positive, and -1<poisson<1/2. Names and the optional id are labels.
All material quantities use exact integers or rational strings. The checker
normalizes A's density and shear modulus to one and includes the exact input
parameters and their SHA-256 fingerprint in every accepted receipt.

Use `python3 verifier/check.py OUTPUT_DIRECTORY --instance INSTANCE_JSON`.
The evaluator selects this external file; material definitions embedded in
`structure.json` or `certificate.json` are rejected. Omitting `--instance`
selects the retained epoxy/WC reference pair for backward compatibility.

## structure.json

    {
      "lattice": [[1,0,0], ["1/3",1,0], [0,0,1]],
      "vertices": [[0,0,0], ...],
      "tetrahedra": [[0,1,2,3,0], ...]
    }

Lattice vectors are listed as **rows** in the file; their column matrix L
is used in the mathematical formulas. `det L` must be positive. Vertex
coordinates are fractional, so physical position is `L*y`. A tetrahedron
lists four distinct zero-based vertex indices and a material index:
`0=material A`, `1=material B` from the external instance. The checker normalizes its orientation.

The entire fractional unit cube must be partitioned once, internal triangles
must match, and opposite boundary triangles must agree by translation.
Duplicate vertices at identical fractional coordinates are not allowed.
Vertices on opposite sides are separate entries whose field values must
agree under periodic identification.

## certificate.json: choose a proof method

### Cell bracket

    {
      "method": "cell-bracket",
      "band_count": 6,
      "omega_lower": "99/20",
      "omega_upper": "101/20",
      "dirichlet_fields": [DISPLACEMENT, ...],
      "free_cr": {
        "shear": 1,
        "backend": "backward",
        "shift": "1/100000",
        "order": [MATRIX_INDEX, ...]
      }
    }

Exactly j displacement fields are required, with a value at every geometry
vertex. Every boundary vertex value must be exactly zero. The verifier
checks the Dirichlet Rayleigh inequality, constructs the modified free-CR
matrix on the same material partition, and checks a guaranteed lower bound
for its (j+1)st continuum eigenvalue. This certifies every real Bloch vector
without a wave-vector cover.

`shear` is a single positive rational no larger than either material's shear
modulus. It selects a mathematically equivalent form on Bloch spaces; it is
not an extra material. `order` is an optional permutation of all real CR
matrix indices, with three components per face; the checker validates the
permutation and recomputes the matrix. Faces are numbered by first occurrence
in the normalized tetrahedron list, opposite vertices 0,1,2,3. It is a
computational ordering, not evidence about eigenvalue counts.

Backends: `exact` uses rational sparse elimination; `native` uses outward
interval LDL; `backward` uses a deterministic factorization and a certified
one-sided backward-error bound. `auto` chooses backward-error verification
when the optional accelerator is built and exact arithmetic otherwise.
The backward-error `shift` is a positive rational matrix-proof parameter.
An insufficient shift or ambiguous interval leaves the certificate unresolved.
No submitted numerical factorization is trusted.

The `examples/classic-cube` input is a complete passing instance of this
format. Its j=6 and its particular mesh are properties of that control, not
limits on the problem. See [cell-bracket.md](cell-bracket.md) for the proof.

### Point and cover

The default method, also selected by `"method":"point-cover"`, uses:

    {
      "band_count": 6,
      "omega_lower": "9/2",
      "omega_upper": 7,
      "points": [POINT, ...],
      "cover": COVER
    }

These numbers illustrate syntax, not a verified result. `band_count` is j
in the statement. The score is `2*(omega_upper-omega_lower)/
(omega_upper+omega_lower)`.

#### Point certificates

    {
      "k": ["1/10",0,0],
      "basis": "phase-fitted",
      "phase_digits": 24,
      "upper": {"omega": 4, "fields": [DISPLACEMENT, ...]},
      "lower": {"omega": 8, "nodes": [LOWER_NODE, ...]}
    }

A displacement contains one 3-component complex value per geometry vertex.
A stress contains one 6-component value per vertex, ordered
`[xx,yy,zz,xy,xz,yz]`; the shear entries are physical tensor components.
The upper certificate must contain exactly j displacement fields.

The default basis is `periodic-affine`: entries are nodal values of a
periodic P1 amplitude. The alternative `phase-fitted` basis first multiplies
each value by `exp(i*k*x_vertex)`, interpolates these physical values within
each tetrahedron, and then multiplies by `exp(-i*k*x)` to obtain the
periodic amplitude. Periodicity follows from equality of the submitted
amplitudes on opposite vertices. The same basis is used for stresses.

The phase-fitted basis often represents stiff inclusion motion better. Its
trigonometric coefficients are rigorously enclosed with rational Taylor
remainders. `phase_digits` increases their precision. The checker shifts
Hermitian matrix midpoints by a proven norm bound for the interval radius
before testing definiteness. It never silently replaces a transcendental
phase with a floating-point value.

#### Lower-bound nodes

Each node proves that at most `count` eigenvalues are strictly below
`cutoff`, measured in **squared angular frequency**, at material stage t.

    {
      "t": 1,
      "cutoff": 64,
      "count": 6,
      "gamma": 10,
      "anchor": {"kind":"comparison", "threshold":100},
      "fields": [{"u":DISPLACEMENT, "stress":STRESS}, ...]
    }

For a comparison anchor the checker computes an upper count m from the
constant-material Fourier comparison. The node requires exactly `m-count`
trial pairs. It verifies the complementary-energy matrix inequality in
[verification.md](verification.md). If `m=count`, no fields are needed and
`cutoff<=threshold`; otherwise `cutoff<threshold` and `gamma>0`.

An anchor can instead use a previous checked node:

    {"kind":"previous", "index":0, "threshold":"70/3"}

Only earlier nodes in the same point certificate may be referenced. The
threshold must not exceed the rigorously transported bound at the new
material stage. At t=0 the material is uniformly material A. At t=1 the two
phases have their actual specified constants. Intermediate values linearly
interpolate all three Lamé/density constants. Intermediate structures are
proof devices, not additional permissible physical materials.

The last node must have `t=1`, `count=j`, and
`cutoff >= lower.omega^2`. The cutoff and anchor numbers above illustrate
format only; the checker does not trust supplied eigenvalue counts.

#### Cover

The checker computes a rational box enclosing a full reciprocal fundamental
region. Cover it by recursively splitting:

    {"axis":0, "split":0, "left":COVER, "right":COVER}

Axes are 0,1,2 and each split must be strictly inside the current box. A leaf
is exactly `{"point": i}`, referencing a point certificate. The point may
be anywhere; its maximum distance to the box corners determines the
required frequency margin. Every leaf must fit strictly inside the certified
gap after accounting for this variation. The tree cannot omit an interior
direction. Reusing a point in multiple leaves is allowed.

### Identical-material zero-gap theorem

For an instance whose two parameter triples are exactly equal, use
`{"method":"homogeneous-no-gap"}` as the certificate. Supply a valid
`structure.json` as usual. The checker verifies equality and returns
`relative_gap:"0"` with the claim
`no-positive-complete-gap-for-any-arrangement`. The justification is that
homogeneous transverse plane waves exist at every positive frequency; their
wave vectors can be folded into any reciprocal cell. This method is rejected
for any unequal pair. A failed positive-gap search is not a zero-gap proof.

## Results

- `valid:true`: the requested positive-gap certificate or the explicitly
  named homogeneous zero-gap theorem was checked, with a rational score.
- `valid:false, status:invalid-certificate`: the supplied certificate does
  not establish the claim. This does not prove the geometry has no gap.
- `valid:null, status:inconclusive`: a verification resource limit was hit.

The CLI accepts `--seconds`, `--work`, and `--file-bytes`. These are
verification budgets, not physical restrictions on the design space.
