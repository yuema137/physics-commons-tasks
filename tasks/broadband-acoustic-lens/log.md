# Preparation log

2026-12-13: Implemented the user-approved candidate without publishing or
searching for a research optimum. The finite coherent receiver and the
source–aperture–receiver geometry are retained from the application source.
The explicit task model is paraxial scalar Fresnel propagation.

The polygon open area is normalized exactly through a common scale. Initial
implementation used a direct cubic receiver-moment expansion. An equivalent
cached rational-coefficient recurrence reduced checker runtime while retaining
the same square and circular-reference enclosures.

The spatial integral is certified using exact rational radial polygon moments.
Uniform receiver averaging is analytic in the moment expansion. A 128th-order
Taylor expansion, 120-digit outward interval arithmetic and 1024 frequency
cells produce a bound for the continuous frequency minimum. No output relies
on a solver residual or a frequency grid alone.

Controls include an open square, a nested square annulus, and a self-crossing
polygon. The square and annulus are format/verification fixtures, not optimized
designs. Tests additionally compare a circular opening against independent
polar Gauss–Legendre/Bessel integration and check the first two receiver-phase
moments from an explicit expansion.

During test authoring, the diagnostic conversion of a point interval into a
high-precision scalar was corrected, and the independent pi check precision
was raised to resolve the much narrower rational Machin enclosure. Both were
test-code issues; the current suite passes in local Python and the pinned
Python 3.11 container.

Executed commands and outputs are in validation.txt and docker-check-*.json.
No claim of optimality, record improvement or experimental validation has
been made for the example apertures.

User steering broadened the accepted contour representation. Removed the
initial contour-count, vertex-count, rational-bit and coordinate-magnitude
caps. Input is now at most 1 MiB; exact bounding-box pruning precedes the
500,000 nontrivial segment-pair budget. A worker has 600 CPU seconds, a
900-second outer wall timeout, and 2 GiB address space on Linux. Exhaustion
returns undecided validity rather than rejecting the geometry. Added controls
with 80 and 320 vertices, 18 contours, and a large common coordinate scale,
plus forced byte- and operation-budget exhaustion. The physical model and
moment/frequency certificate are unchanged.

2026-12-13: Rewrote the English statement and Chinese review for readers with
undergraduate physics: apparatus, free contour choices, coherent pressure
averaging, same-frequency gain and continuous-band minimum appear before
the exact integral. The surrounding opaque plane is explicit. The model,
checker and broad contour interface are unchanged.

Added a standalone trial builder/runner that uses the public submission CLI
without importing verifier internals. Its unoptimized 128-vertex design has
an off-center oval blocker. All three expected checker outcomes matched:
valid design, self-crossing rejection, and byte-budget exhaustion reported
as inconclusive. The valid design's certified gain is
[0.18350868603251036, 0.18836505750093335], below the fixed reference.
Actual commands, durations and complete outputs are in trials/.
