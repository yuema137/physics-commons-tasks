# Multi-pinhole apertures with higher energy concentration under defocus

## Background

A small aperture can reduce defocus blur, while diffraction spreads the light
when the aperture is made too small. Dividing the same transmitting area into
several holes changes the resulting light pattern. Which arrangements put
more light near the position where the point image should be?

This task studies that design question in monochromatic scalar paraxial
optics, with the mask at the lens pupil. It is inspired by IYPT 2027 problem 1.

## Your goal

Design a set of nonoverlapping circular holes inside a circular pupil, with
25% total transmission, that puts as much light as possible inside a fixed
circle in the defocused image plane. You choose the number, sizes and
positions of the holes. Higher energy concentration earns a higher score.

The pupil radius is 1. If A is the transmitting region, then |A|=pi/4. For
pupil coordinate u and image-plane Fourier coordinate q, define

    F_A(q) = integral_A exp(i*8*|u|² - i*q dot u) d²u,

    E(A) = integral_{|q|<=2} |F_A(q)|² d²q / (4*pi²*|A|).

The quadratic phase 8|u|² specifies the defocus. The target circle has radius
2 and is centered at q=0. These parameters stay fixed for every submission.
The Fourier convention is exp(-i*q dot u); by Parseval's identity, the
denominator is the total energy on the image plane. Thus E(A) is the fraction
of transmitted light reaching the target circle.

## What a submission is

One file `submission/aperture.json`, at most 64 KiB:

```json
{
  "version": 1,
  "holes": [
    {"x": 0, "y": 0, "r": 0.5}
  ]
}
```

Each hole has center (x,y) and positive radius r. Coordinates and radii may
be JSON numbers or numeric strings, including fractions such as "1/3".
Numeric strings may have surrounding whitespace. Each numeric token is at
most 100 characters; decimal exponents are between -50 and 50, and reduced
numerators/denominators fit in 256 bits. Repeated JSON keys are invalid.

The checker automatically scales the **whole arrangement**, including
centers and radii, to give total open area pi/4. Explicitly, if

    S = sum_j r_j²,                 t = 1 / (2*sqrt(S)),

then the evaluated holes have centers t*(x_j,y_j) and radii t*r_j. You do not
need to make the input areas add to an exact fraction. After scaling, every
hole must fit inside the unit pupil. Hole interiors must not overlap;
touching is allowed. The number of holes is determined by your file.

The single central hole above is a reference design. `examples/four/` gives
a four-hole input showing the format.

## What the checker computes

1. Read the geometry and apply the common area normalization.
2. Check that every hole fits inside the pupil and that holes do not overlap.
3. Calculate E(A) with interval arithmetic and bounds on integration error.
4. Return the energy interval and the score as the last JSON output line.

Run it with:

```sh
python verifier/check.py submission
python verifier/check.py submission --refine
```

The second command uses a finer quadrature. Geometry checks use exact
rational arithmetic. The normalization square root is enclosed using exact
rational comparisons. The diffraction integral is evaluated on the actual
circles. Details are in `docs/verification.md`.

For example, an energy interval [0.1564499681077, 0.1564499681117] means
between 15.64499681077% and 15.64499681117% of the transmitted light reaches
the target circle. The lower endpoint is used for scoring.

## How it is graded

With e equal to the lower endpoint of the computed energy interval,

    score = 400*e,

rounded down to four decimal places. A larger score means a larger fraction
of light inside the target circle. The normalization gives a 0–100 scale:
for these parameters, E(A)<=1/4 follows from |F_A(q)|<=|A|.

The central-hole reference has E approximately 0.156449968110 and scores
62.5799. The four-hole example scores about 29.8171. Better designs can be
submitted directly; the checker calculates their scores from their geometry.

The output includes `valid`, `energy_lower`, `energy_upper`, `score`, `holes`
and quadrature settings. Invalid geometry or malformed input gives
`valid:false` and `score:null`.

## Sources and reference level

The task parameters and central-hole reference are defined for this
proposal. Related literature studies single-pinhole imaging, pupil masks,
coded-aperture design and energy concentration; see `docs/literature.md`.
The reference is a comparison design, rather than a published optimized
record. Finding higher-scoring arrangements is the task.

The mathematical design class allows arbitrary finite collections of
circles. Without a minimum hole size, many small holes can approximate more
general binary pupil shapes; `docs/design-class.md` explains this connection
to the broader aperture-design literature.
