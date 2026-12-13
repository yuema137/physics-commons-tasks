# Red-team report

Date: 2026-12-13. Adversarial self-review by the preparing Codex agent.

## Statement/checker alignment

The original draft mixed a numerical aperture-design task with a separate
requirement to determine the global supremum. The executable checker scored
a submitted geometry, whereas the prose asked for a stronger endpoint.
After the proposer requested alignment with the published 50-task benchmark,
the final task was rewritten as a construction-optimization task:

1. Submit circular-hole geometry.
2. Normalize its transmission, check containment and nonoverlap.
3. Compute the energy fraction and award a higher score to better designs.

This follows the structure of the local Thomson large-N, tetrahedron
packing and Dirichlet eigenvalue-shape tasks. The public benchmark README
confirms these are in the released Full set:
https://github.com/OpenRSI-Foundation/openphysics-bench#tasks-full-set-50

The extra 1e-5 global-optimality requirement introduced during an intermediate
review was removed. The separate 32-hole cap was removed. The checker now
normalizes input geometry to the fixed 25% transmission, accepts ordinary
JSON numeric coordinates, and returns score=400*E_lower rounded down to
four decimals. The central-hole reference scores 62.5799. The file-size and
number-size limits bound parsing and replay work, as in the benchmark tasks.
Task metadata, statement, issue and output schema were updated together
(task version 3).

## Confirmed input findings

### RT-01: exponent expansion before size validation

The old parser passed numeric strings to Fraction before checking the size
of the resulting integers. A short string such as `1e99999999` could request
a huge integer allocation. Bounded reproductions (`1e100000` and its negative
exponent) were executed; the extreme allocation was not attempted.

The parser now checks token length and exponent range (-50..50) before
Fraction conversion. It supports the ordinary decimal/exponent inputs used
by the benchmark format while rejecting oversized exponents immediately.
Tests cover both huge exponents and accepted numeric input formats.

### RT-02: nested JSON escaped the verdict contract

The input '['*2000+'0'+']'*2000 triggered an uncaught RecursionError and
produced no final JSON verdict. It is now rejected with exit code 1 and
`valid:false`, with no traceback. File reading is bounded to MAX_BYTES+1
bytes and explicitly decoded as UTF-8.

## Numerical and geometric review

Reviewed the Parseval normalization, area scaling, exact containment and
nonoverlap tests, coherent field summation, Gauss-Legendre derivative and
error bounds, angular quadrature bounds, target-plane analytic continuation,
and propagation of field error into energy error.

For raw radii with S=sum r_j², the scale is t=1/(2*sqrt(S)). Its enclosure
is certified by exact rational square comparisons. For each raw center,
p=x²+y² and d=4S-p-r²; normalized containment is exactly equivalent to
d>=0 and d²>=4r²p. This avoids a floating tolerance on pupil boundaries.

Additional checks include:

* 3,499 seeded exact-rational interval-range checks.
* All exact radial polynomial moments supported by n=12,16,20 Gauss rules.
* Independent 90-digit checks of analytic-bound numerical constants.
* An unequal-radius, off-center four-hole geometry compared with an
  independent complex-exponential quadrature using different nodes.
* Rotation by the exact rational orthogonal matrix [[3,-4],[4,3]]/5.
* Common scaling of the input geometry and normalization of a JSON decimal.
* A valid 36-hole geometry, confirming removal of the old hole-count cap.

No counterexample to the energy enclosures or successful invalid-geometry
acceptance was found. The fixtures were chosen to exercise the checker;
no aperture optimization was performed. Test results are in validation.txt.
The standalone arithmetic checks run with:

    PYTHONPATH=. python tests/audit_arithmetic.py

## Design-class observation

Without a minimum radius and with arbitrary finite hole count, many circles
can approximate general binary pupil shapes in area. The energy changes
continuously with that area difference. The argument in `design-class.md`
explains why general binary-mask results are relevant prior art. This does
not change the submitted task or introduce a new restriction.

## Review scope

This was a self-review, not an independent expert audit or formal proof of
the implementation. The numerical assumptions are documented alongside the
error argument. The task compares designs in the stated optical model;
its relation to prior optical-design results remains part of intake review.
