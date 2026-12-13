# Executed validation

Validation date: 2026-12-13. The scripts and raw outputs are retained beside
this report. The local runtime is Python 3.12 with NumPy 2.2.6 and SciPy 1.15.3.

## Element mathematics and certificate controls

`python -m unittest discover -s tests -v` ran nine tests successfully; see
`unit-tests.txt`. They check the exact Poiseuille solution, zero spurious work
by the skew nonlinearity, Jacobian consistency, rational element integrals,
actual root/energy certification, rejection of an indefinite energy matrix,
and geometries without a connected through-channel.

`examples/blocked` was executed through the command-line checker and rejected
because the fluid has no winding through-path; see `blocked-check.json`.

## Geometry, reciprocity and orientation

`tests/run_controls.py` runs the complete task-resolution checker on straight,
asymmetric baffle, mirrored baffle and symmetric obstacle channels. It writes
the full pressure intervals, nonlinear root bounds, and energy-certificate
counts to `control-results.json`. The script requires:

- both symmetric control intervals contain D=1;
- the baffle's certified lower D exceeds one;
- the reflected baffle's certified upper D is below one;
- reflecting the geometry swaps the two pressure-drop intervals.

Completion status and execution times are recorded in `controls-log.txt` and
`control-results.json`; these full-model controls were started after the core
unit tests. Do not interpret a partially populated JSON file as a completed
four-control run.

## Spatial refinement experiment

The numerical refinement experiment `tests/refinement.py` completed;
see `refinement-results.json` and `refinement-log.txt`. For the unoptimized
stepped baffle at the task's inertia parameter 10:

| Subdivision per pixel edge | Unknowns | Forward drop | Reverse drop | D |
|---|---:|---:|---:|---:|
| 1 | 483 | 62.6094901464 | 62.6443613875 | 1.00055696414 |
| 2 (task) | 2013 | 64.4857061367 | 64.5307362555 | 1.00069829613 |
| 3 | 4587 | 65.2887644396 | 65.3386275254 | 1.00076373150 |

At zero inertia all three numerical meshes give equal forward and reverse
drops. At inertia 5 and 10 all three retain the same direction of the baffle's
advantage. Thus the nonzero effect is not created solely by roundoff or a
single orientation of a diagonal mesh.

The effect is small. From the task mesh to subdivision 3, the pressure changes
by about 1.25%, while the small excess D-1 changes by about 9.4%. These data
do not establish a continuum error bound or a continuum improvement record.
The objective is deliberately defined by the fixed task mesh. Whether that
finite-instance scope is appropriate is an outstanding human-review choice.

## Container

The Docker image built successfully using the base-image digest written in
`Dockerfile`; see `docker-build.txt`. The positive example completed successfully
with network disabled, a read-only filesystem, two CPUs and a 2 GiB memory
limit. Its output is retained as `docker-baffle.json`; stderr is empty.
Runtime: 74.141 s.

The container certified:

- forward drop in [64.485706077090, 64.485706196301];
- reverse drop in [64.530736195847, 64.530736315057];
- D in [1.000698294276, 1.000698297975];
- 1758 positive energy pivots in each direction.

The exact rational endpoints and contraction bounds are retained in the JSON.
The separate complete container control suite writes `docker-control-results.json`
and `docker-controls-log.txt`.
