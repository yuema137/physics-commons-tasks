# Development review: complete elastic band-gap task

Historical prototype review before the complete cell-bracket control passed.
The current final review is REPORT.md; the statuses below are preserved history.

This is an **author review of the current prototype**, following the repository's
scientific-review workflow. It is not an independent scientific audit or a
release endorsement. The full task has no accepted nonempty composite-gap
control yet.

## What the task and checker currently cover

The statement permits general three-dimensional rational lattice cells,
arbitrary finite tetrahedral material partitions, free phase fractions and any
band index. The physical target is the continuous elastic Bloch spectrum.
The certificate spaces are auxiliary, refinable function spaces. No reduction
to a fixed design grid or selected polarizations is made.

The continuum reduction has been written out in docs/verification.md. It
combines variational upper bounds, complementary-energy spectral counts,
proved comparison/homotopy anchors and full wave-vector coverage. The
spectral reduction itself has not been formalized in Lean or independently
audited. Exact arithmetic does not replace that mathematical review.

## Attack direction 1: can finite mode counting produce a false gap?

The likely mechanism is an omitted rigid mode, complex rank counted as real
rank, an unproved anchor or a lower bound based only on a computed matrix.
The stopping condition for this development pass was replay of a known
nontrivial bound and targeted false certificates through actual checking code.

Executed controls:

- Three Gamma translations retained; attempting to lower their count is
  rejected by the complementary inequality.
- Complex dependent trial fields u and i*u do not create two independent
  complex modes; the Hermitian definiteness test rejects the submission.
- A circular lower-bound anchor and an overlarge transported cutoff are
  rejected.
- A homogeneous 2-by-1-by-1 periodic cell has exact first positive angular
  frequency pi. Four displacement/stress pairs certify a lower bound of 5/2.
- The same trial fields cannot certify 7/2, which exceeds pi.
- Replacing their stress fields with zero causes the required matrix
  inequality to fail. The divergence residual term is retained in the code.
- Exact stiffness, mass and complementary Grams for complex, heterogeneous,
  sheared-cell trial fields agree with independently assembled quadrature
  calculations for both certificate spaces. This is a coding cross-check,
  not a substitute for the continuum proof.

All targeted controls behaved as expected. The successful known-spectrum
case was also replayed with Python3.9 and in a read-only, offline Docker
container with 512 MiB and two CPUs. It certifies one wave vector, not an
elastic band gap.

## Attack direction 2: does the input describe the claimed geometry and all k?

The likely mechanism is matching total volume while hiding overlap, breaking
a periodic seam, or treating one dispersion point as complete coverage.
The stopping condition was exact geometric countercontrols and a full-command
attempt to promote a real pointwise gap into a global homogeneous-material gap.

Executed controls reject a missing tetrahedron; equal-volume overlap plus
hole; a valid cube triangulation whose opposite faces do not match; and
inconsistent seam field values. A sheared lattice and nonfixed phase fraction
are accepted as geometry controls. A Gamma gap and a nonzero-k phase-fitted
point gap both fail the full-wave-vector margin test. Invalid partition axes
are rejected. Budget exhaustion returns valid=null rather than deciding that
the physical structure has no gap.

The oriented-chain coverage argument and the frequency Lipschitz derivation
are recorded in the verification document for independent scrutiny. The
executed geometric tests do not by themselves prove these general arguments.

## Repaired candidate-generation mismatch

The initial centroid classifier could connect nominally separate hard
inclusions through coarse tetrahedra. The generator now preserves a soft
boundary layer by default, and the old geometry remains reproducible with an
explicit flag. This affected untrusted candidate generation, not the geometry
accepted by a passing certificate. Different n values define different
material geometries and are not reported as mesh convergence of one object.

## Evidence and remaining release work

- `trials/unit-tests.txt`: 18 successful test methods.
- `trials/cli/results.json`: 9/9 main-command controls behaved as expected.
- `trials/complementary-homogeneous/red-team-results.json`: 3/3 nontrivial
  point-bound positive/negative controls behaved as expected.
- `trials/docker-results.json`: known-spectrum point pass, false global gap
  rejection and resource-inconclusive result in the bounded offline container.
- `trials/PROVENANCE.md`: numerical search interpretation and reproduction.

Reproduction commands from the task directory:

    python3 -m unittest discover -s tests -v
    python3 tools/run_cli_trials.py
    python3 tools/check_point.py trials/complementary-homogeneous
    python3 tools/red_team_controls.py

NumPy and SciPy are development-only dependencies for test quadrature and
untrusted search. The checker and diagnostic point replay use the standard
library only.

No false acceptance was observed in this executed scope. **Release is still
not ready**: a nonempty 3-D composite gap has not passed the main checker, a
practical strong lower-bound/certificate-generation path remains to be
demonstrated, and the continuum mathematical reduction still needs independent
review. No claim of eventual acceptance of every true gap by the current
certificate algorithm is made. No proposal or audit issue was published.
