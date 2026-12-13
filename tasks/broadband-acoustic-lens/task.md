# Keep ultrasound reception strong across a frequency band

A small scatterer sends out ultrasound. A flat plate with openings lies between
the scatterer and a circular receiver. The plate changes which parts of the
wave reach the receiver, and therefore how those contributions interfere.

Design the openings so that the receiver keeps a strong signal throughout
**360–440 kHz**. The design must stay fixed as the frequency changes. The
quantity to maximize is the **lowest receive power gain anywhere in the band**.
A design with a strong peak at one frequency and a deep dip at another will
have a low value of this quantity.

## What you may change

Choose the shapes, positions and number of openings. Describe their boundaries
by simple closed polygons, with each inner contour strictly inside the
preceding contour. Each polygon has at least three vertices. The
inside of the outermost contour is open; crossing each further contour changes
open material to opaque material, or opaque material to open material. Outside
the outermost contour, the plate is opaque.

For example, two contours describe an open region surrounding an opaque
island. The island can be off-center and need not have the same shape as the
outer boundary. Contours may be noncircular or nonconvex, and must not touch
or cross themselves or each other. Any finite number of contours and vertices
is allowed within the checking resources below.

## What stays fixed

The source, plate center and receiver center are on the same axis:

    point-like source -- 133 mm -- aperture plate -- 133 mm -- receiver

| Quantity | Fixed value |
| --- | --- |
| Region where openings may be placed | disk of radius 30 mm |
| Total open area | 900 mm² |
| Receiver | circular disk of radius 2.5 mm |
| Sound speed | 345 m/s |
| Frequency band | every frequency from 360 to 440 kHz |

The surrounding plane is opaque, including outside the radius-30 mm disk.
Open parts of the plate transmit the incident amplitude unchanged; opaque
parts transmit zero. The receiver is uniformly sensitive over its face. Its
output is proportional to the average **complex pressure**, which retains
both amplitude and phase. To calculate the output, add contributions across
the receiver with their phases before taking the squared magnitude.

Use the thin-aperture, scalar Fresnel model specified below. This is the
paraxial approximation: each propagation leg contributes a quadratic phase
in the transverse coordinates. The apparatus dimensions follow Clement,
Nomura and Kamakura's scattered-wave measurement experiment (2015), which
used a narrowband 400 kHz signal. The frequency band and open area in the
table are chosen for this task.

## Receive gain and the exact model

Let P_A(f) be the receiver's complex pressure average with aperture A and
P_0(f) the average with the plate removed. The receive power gain is

    G_A(f) = |P_A(f)/P_0(f)|².

For example, gain 4 means four times the receiver output power obtained
without the plate, under the same incident source and receiver model. The
design objective is

    J(A) = min_{360000 <= f <= 440000} G_A(f).

The following integral specifies G_A exactly for this task. Use metres and
hertz: R = 0.030 m, a = 0.0025 m, d = 0.133 m and c = 345 m/s. An aperture
point has dimensionless position u = x/R; a receiver point has dimensionless
position v = y/a. Thus |u| <= 1 and |v| <= 1. Let A denote the dimensionless
open region, with area |A| = 1, and put eps = a/R = 1/12. Define the
dimensionless phase parameter z(f) and phase function q by

    z(f) = 2 pi f R²/(c d),
    q(u,v) = |u|² + eps² |v|²/2 - eps u dot v,
    S_A(z) = integral_A [ (1/pi) integral_|v|<=1 exp(i z q(u,v)) dv ] du,
    D(z) = integral_0^1 exp(i z eps² s/4) ds.

The average over the receiver is the inner disk integral in S_A. The
corresponding average with no plate contributes D. Their normalized ratio is

    G_A(f) = z(f)² |S_A(z(f))|² / (pi² |D(z(f))|²).

Here i² = -1, so exp(i phase) retains the wave's phase. In D, s is the squared
normalized receiver radius, |v|².

The gain includes interference across the finite receiver, at each frequency
throughout the continuous band. The derivation of the phase and normalization
is in `docs/verification.md`.

## What to submit

Submit the contour vertices in order, outermost contour first. The program
sets the common physical size automatically: if the alternating open area
of your submitted coordinates is B (outer area minus the next area, plus the
next, and so on), it divides every coordinate by sqrt(B).
The resulting dimensionless area is |A| = 1, corresponding to 900 mm². The
scaled design must fit inside the radius-30 mm plate. Multiplying all input
coordinates by the same positive number therefore leaves the design unchanged.

Write `aperture.json` in your submission directory:

```json
{
  "version": 1,
  "contours": [
    [["-1/2", "-1/2"], ["1/2", "-1/2"],
     ["1/2", "1/2"], ["-1/2", "1/2"]]
  ]
}
```

Each coordinate is an integer or a string containing a decimal or fraction.
The checker treats it as an exact rational number. Do not repeat the closing
vertex. Both clockwise and counterclockwise ordering are accepted.
There is no coordinate magnitude or per-coordinate bit limit; a common
rescaling of all coordinates does not change the normalized physical design.

## What the program checks

Run

```sh
python verifier/check.py SUBMISSION_DIRECTORY
```

The program first checks that the polygons are simple, strictly nested and
fit the available plate after the area normalization. It then computes a
lower and upper bound for J(A), including integration error, arithmetic
rounding and possible dips between evaluated frequencies. Its final JSON includes:

- `valid`: whether the aperture satisfies the design rules;
- `worst_band_receive_power_gain`: lower and upper bounds for J(A);
- `concentric_reference_gain`: the same bounds for the fixed circular-ring
  comparison design;
- `comparison`: `better`, `worse` or `unresolved`, according to whether the two
  certified intervals are separated.

The circular-ring comparison design is a central opening plus seven annular
openings centered at phase multiples of 2 pi at 400 kHz, with their common
radial-area width adjusted to the same opening area. Its precise formula is
in `docs/verification.md`. This fixed, unoptimized reference uses the same
apparatus and opening area. Higher J is better. Submit a design with as high a
certified gain as you can; a proof that no better design exists is not required.

The comparison result `better` means the submitted design's lower gain bound
exceeds the circular design's upper bound. `worse` means the reverse intervals
are separated; `unresolved` means the available bounds do not decide the order.

## Checking resources

Each check has a 1 MiB input budget, 500,000 exact segment-pair tests after
skipping pairs whose bounding rectangles are disjoint, 600 CPU seconds and
900 wall-clock seconds. The pinned
Linux worker has a 2 GiB address-space budget. If those resources are
exhausted, the result is `status: "resource_limit"`, `valid: null`, with exit
code 2. This means the check did not finish; it is distinct from an invalid
aperture. The resource budget applies to arithmetic complexity as well as
the number of vertices.

## Sources

- G. T. Clement, H. Nomura and T. Kamakura, “Ultrasound field measurement using
  a binary lens,” IEEE TUFFC 62(2), 350–359 (2015).
  https://doi.org/10.1109/TUFFC.2014.006800 ; https://arxiv.org/pdf/1410.6451
- M. D. Brown et al., “Control of broadband optically generated ultrasound
  pulses using binary amplitude holograms,” JASA 139, 1637 (2016).
  https://doi.org/10.1121/1.4944758

Further related work and parameter provenance are in `docs/literature.md`.
