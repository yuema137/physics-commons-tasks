# Trial provenance and interpretation

All `numerical-*.json`, `isolated-*.json`, and `phase-fitted-*.json` results are
ordinary numerical scans at six k points. They are not gap certificates.
Each has a paired `*-structure.json` defining its actual material geometry.

The historical scans were made while developing two trial spaces and the
candidate generator. Equivalent current generator settings are:

| Record | n | Basis | Allow hard-phase boundary contact |
|---|---:|---|---|
| numerical-n4 |4|periodic-affine|yes|
| isolated-n4 |4|periodic-affine|no|
| isolated-n6 |6|periodic-affine|no|
| isolated-n8 |8|periodic-affine|no|
| phase-fitted-n4 |4|phase-fitted|no|
| phase-fitted-n6 |6|phase-fitted|no|

The initial centroid classifier can connect hard inclusions through coarse
tetrahedra. The default now preserves a soft boundary layer. The boundary
contact flag retains the earlier geometry for reproducibility.

Changing n changes the actual material partition and volume fraction. These
records are **different polyhedral designs**, not a mesh-convergence study
for one fixed geometry. In particular, the phase-fitted n=6 candidate has
tungsten-carbide fraction 8/27 and sampled edges about 3.9773 and 8.5581.
Its sampled relative interval is about 0.73085. Neither those edges nor that
relative width have a continuous-model or full-wave-vector guarantee.

The fixed/free-boundary scan `neumann-dirichlet-n6.json` uses the same n=6
geometry with ordinary conforming P1 eigenproblems. Its sixth Dirichlet
frequency is about 5.0555 and seventh Neumann frequency about 6.5715. These
could bracket a complete gap if both continuum bounds were established;
the Neumann value is an approximation from above and is NOT a certified
lower bound. The scan therefore cannot establish this bracket by itself.

`complementary-homogeneous/` is a separate known-spectrum, single-k control.
Its final n=16, gamma=10 trial passes. Earlier n=8 trials failed because
the certificate inequality had insufficient margin, and one initial
gamma=1 result is retained. Those failures were not evidence against the
known continuum eigenfrequency. `red-team-results.json` replays the final
positive case and two false certificates.

`cli/results.json` records actual point/cover main-checker commands on nine
controls; `docker-results.json` records the early bounded offline replays.

The later cell-bracket route has now certified a full nonempty composite
gap: `cell-bracket-backward-nd/replay.json` records the actual accepting
main command, and `docker-full-gap-results.json` records the final offline
positive and scale-invariance replays. The canonical complete input is
`examples/classic-cube`. Its guaranteed relative width is1/50, not the
unverified73% sampled estimate.

`free-cr-core4/8/12.json` concern the SAME exact cube inclusion on different
fitted partitions, unlike the earlier centroid-based sphere scans. The
kernel and the interpolation theorem, rather than numerical convergence,
establish the final bound. The earlier interval ambiguity and low-work-budget
failures are retained; they did not refute the physical gap. The accepted
proof uses geometric separator ordering and a checked one-sided error bound.
