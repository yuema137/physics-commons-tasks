# Broadband acoustic lens: independent scientific review

Date: 2026-12-13. Outcome: **no confirmed scientific defect found in this pass**.
The verifier and statement describe the same coherent finite-receiver Fresnel
objective. This review does not certify a manufactured plate or establish a
new published optimum.

Initial mathematical-review checker SHA-256:
`8b53f12d261f6ddcb84181fed0c05c346c779e7b237e66fb43d2cc0b9ee7edaf`.
Initial mathematical-review `task.md` SHA-256:
`f835bcf9b9f7893f974fcb35f3e46c5283ff953bd66676fbe39761445a80eb21`.

## Direction 1: reconstruct the physical objective and free geometry

The suspected failure was a pressure-squared area integral being substituted
for a coherent receiver response, or an aperture scaling error changing the
physical problem. The stopping condition was an independent derivation and
agreement on centered, off-center, nested and nonconvex aperture controls.

The two equal propagation legs contribute
`k|x|²/(2d) + k|x-y|²/(2d)`. Substituting `x=Ru`, `y=av` gives exactly
`z(|u|²+eps²|v|²/2-eps*u.v)` in the statement. The aperture propagation
amplitude is `z/(2pi)` times the aperture integral. Without a plate, propagation
over `2d` gives half the aperture-plane source amplitude and receiver phase
`k|y|²/(4d)`. Its area average is `D(z)/2`. Their squared ratio is the stated
`z²|S|²/(pi²|D|²)`.

This treatment is consistent with a linear uniformly sensitive receiver whose
voltage is proportional to mean complex pressure. Clement et al. explicitly
use area and mean pressure in their receiver sensitivity model (Section III.B).
Their experiment is the source of the apparatus scales, not a source of the
task's broadband comparator or chosen band. Their original field calculation
is not identical to this task's paraxial approximation.

The geometry checker uses exact rational intersection and containment tests.
Checking only the outer vertices against the unit disk suffices because the
disk is convex, and each simple polygon lies in the convex hull of its vertices.
Alternating exact contour areas and moments implement the stated open/opaque
nesting. The independent controls rejected a bow-tie contour, an adjacent-edge
fold, touching nested boundaries and a noncontained inner contour. Reversing
winding and applying a common scale preserved all normalized moments through
order 12 exactly. Off-center and nonconvex shapes remain admitted.

## Direction 2: integration and the continuous-band minimum

The suspected failure was a wrong receiver moment expansion or a frequency
grid being presented as an enclosure of the continuous minimum. The stopping
condition was rederivation of the bounds and independent integration agreeing
with the evaluated examples, including minima between the three reference
frequencies.

Angular integration of the receiver yields the independent expression

`E_v exp(i*z*Q) = exp(i*z*r²) * integral_0^1 exp(i*z*eps²*s/2) J0(z*eps*r*sqrt(s)) ds`.

The reproduction script integrates the aperture using signed-triangle Duffy
quadrature and this Bessel integral. It does not call the checker's moment
formula to obtain its numerical response. Increasing the aperture quadrature
from order 32 to 44 and receiver quadrature from 24 to 40 changed the complex
response by at most `2.68e-14` in the 12 selected frequency controls. The largest
disagreement with the checker's moment response was `1.21e-15`.

The moment coefficient in the implementation independently follows by
expanding the even powers of `u.v`. With `r+s=m`, its multiplier is

`(eps²/2)^s / (r! s! (s+1)) * sum_j binom(r,j)binom(s,j)/2^j`.

The centered phase lies in `[-Qmax/2,Qmax/2]`. Taylor's integral remainder
therefore gives the stated order-128 complex amplitude error; differentiating
uses the order-127 expansion of `i*(Q-C)*exp(i*z*(Q-C))`, giving the stated
derivative error. No exponential growth factor is required because the
expansion argument is real.

For `H=z²|T|²/pi²`, differentiation gives

`|H''| <= (2+8*zmax*Rq+4*zmax²*Rq²)/pi²`,

which is algebraically the implemented bound. Each closed frequency cell is
lower-bounded by its midpoint value, midpoint derivative enclosure and the
second-derivative remainder. Taking the least cell lower bound covers the
whole band. The minimum of midpoint upper bounds is a legitimate upper bound
on the continuous minimum. The small-argument receiver-denominator Taylor
remainder and Machin pi enclosure were also checked algebraically.

Independent fixed-design controls produced:

| Aperture | Certified band-minimum interval | Independent refined numerical minimum | Frequency of that minimum |
| --- | --- | --- | --- |
| Square | [0.6610236490, 0.6653834772] | 0.6653834695 | 381282.0 Hz |
| Nested square annulus | [0.0397123272, 0.0440718312] | 0.0440718291 | 404717.4 Hz |
| Off-center square | [0.6576824327, 0.6620421034] | 0.6620420793 | 367163.1 Hz |
| Nonconvex polygon | [0.6702478471, 0.6746076746] | 0.6746075813 | 364390.8 Hz |

These numerical searches evaluate fixed controls; they do not optimize the
aperture or solve the task. Their agreement is evidence against a formula or
implementation error, not a proof of the reported enclosure by quadrature.
The enclosure justification is the analytic bound and outward interval
arithmetic inspected above.

The concentric reference was independently reconstructed as eight radial
open bands. Its area is 1 and largest squared radius is approximately
0.913429, within the allowed aperture. A 1025-frequency independent sweep
gives minimum about 4.720431, consistent with the verifier's interval
[4.716053681, 4.735303375]. The exact circular reference is not itself the
finite polygon submission representation; it is appropriately described as
an unoptimized comparison design, not a published incumbent.

## Reproduction and limits

From the repository root:

```sh
OPENBLAS_NUM_THREADS=1 python research/iypt-batch/red-team/broadband-acoustic-lens/independent_checks.py
```

The script needs NumPy 2.2.6, SciPy 1.15.3 and mpmath 1.3.0. It writes
[`independent-results.json`](independent-results.json); the executed stdout is
[`independent-checks.log`](independent-checks.log).

The reviewer also executed the package's 11 tests with Python 3.12.14 and the
same mpmath version; all passed in 14.415 seconds. This supplements the
independently derived controls above rather than replacing them.

The review is bounded to the declared Fresnel model, inspected certification
logic and tested contour family. It does not bound paraxial-to-Helmholtz model
error, prove exhaustive literature novelty, or re-audit mpmath's arithmetic
implementation. The statement already distinguishes the paraxial task model,
task-selected parameters and task-defined comparator from experiment and
published records. No repair request or issue draft is warranted by the
evidence obtained in this pass.

Primary application source: Clement, Nomura and Kamakura (2015),
[full paper](https://arxiv.org/pdf/1410.6451), especially Sections III.B and V.

## Follow-up: free finite polygons and explicit compute budgets

The user subsequently requested removal of fixed vertex, contour, coordinate
magnitude and coordinate-bit caps. The revised checker now admits any finite
strictly nested rational polygon description within input and actual checking
resources. The physical model, exact moments, series and continuous-band bounds
are unchanged; their mathematical review above remains applicable.

Current reviewed checker SHA-256:
`d174687d3eddb88535aab09bbf3db778704e392ccfd6a52d23faedbc71e08506`.
Current reviewed `task.md` SHA-256:
`836c9cd14b315cd417083cc40c69b34ec72dd70a7365613ca9f825fc04a491cb`.

The bounded interface recheck independently admitted rational ellipses with
96 and 384 vertices and 20 nested contours, all beyond the original limits.
Scaling the same square by `10^200` and `10^-240` preserved normalized moments
through order 4. A separate actual JSON input containing 5006-digit integer
coordinates (40106 bytes) also passed exact geometry and normalized-area
checks, so Python's default integer-string digit limit is not a hidden cap.
The latter result is saved in [`large-integer-result.json`](large-integer-result.json).

Counted geometry-work exhaustion raises the distinct `ResourceLimit` outcome.
An actual input larger than 1 MiB went through the official CLI and returned
exit 2, `status: resource_limit`, `valid: null`. Forcing the importing parent's
wall-time budget to 10 microseconds while retaining the official worker command
also produced that inconclusive outcome. The original checker file was not
modified for this forced-timeout test. The revised bounding-box pruning only
omits segment pairs with disjoint closed boxes, so it does not remove any
possible intersection from the exact geometry test.

The Linux address-space limit is explicitly scoped to Linux in task.md. The
review inspected its setup and the handling of worker termination; it did not
intentionally allocate 2 GiB or consume the full 600 CPU-second allowance.

Reproduce the bounded interface controls with:

```sh
python research/iypt-batch/red-team/broadband-acoustic-lens/interface_recheck.py
```

This writes `interface-recheck-results.json`. No new scientific defect has
been found in the broadened interface. The executed interface transcript is
[`interface-recheck.log`](interface-recheck.log), with results in
[`interface-recheck-results.json`](interface-recheck-results.json).

An end-to-end official CLI run of the new 80-vertex example also completed
successfully. It returned `valid: true`, a certified continuous-band gain
interval `[1.205098863744889, 1.2106801123738617]`, and the unchanged circular
reference interval. The scoped follow-up is complete; the expensive unchanged
four-aperture quadrature study was not repeated.
