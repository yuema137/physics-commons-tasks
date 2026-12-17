# Pilot searches by the task builders

The task builders ran these searches before setting the thresholds, using
this package's exact checker. None found a mono-monostatic body with
fewer than 112 faces, so the threshold stays at the verified public
baseline of 112.

## 1. Face deletion (shipped: `tools/deletion_search.py`)

* **Method.** The search starts from a valid (1,0,1) half-space body and
  deletes half-spaces, re-running the exact checker after each change. At
  each level it tries every single deletion. If any result is still a
  valid (1,0,1) body, it continues from those results. Otherwise it
  stops, and with `--pairs` it then tries every pair of deletions.
* **Runs.**

  | start body | single deletions | pair deletions | valid (1,0,1) | wall time (one core, shared machine) |
  | --- | --- | --- | --- | --- |
  | `examples/public-granaria112` | 112 | 6,216 | 0 | 440 s |
  | `examples/public-mikkola112` | 112 | 6,216 | 0 | 430 s |
  | `examples/public-granaria113` | 113 | — | 0 | 7 s |
  | `examples/public-granaria114` | 114 | — | 0 | 7 s |

* **Typical outcomes.** On the 112-face bodies, single deletions most
  often gave (S,H,U) = (2,1,1) (40 cases), (2,2,2) (17 cases) or
  (1,1,2) (8 cases), and no deletion produced an invalid body. The
  per-outcome tallies are in `trials/deletion/*/summary.json`.
* **Contrast.** On the 56,946-face body the same move does work:
  deleting 1, 10 or 100 random half-spaces keeps it (1,0,1). That is why
  that body is not a meaningful threshold.

Reproduce one run (about 7 minutes):

```sh
python3 tools/deletion_search.py examples/public-granaria112/polyhedron.json --pairs --out /path/to/out
```

## 2. Round 1: local optimisation (not shipped)

* **Compute.** About 5 CPU-hours, starting from the two 112-face bodies.
  The scripts are not part of this package. They used floating-point
  geometry, and only their final states were certified with the exact
  checker.
* **Floating-point screens.** 2 × 5,940 edits, each either merging two
  adjacent faces or deleting a face and tilting its neighbours, followed
  by 23,760 finer merges. None screened as (1,0,1).
* **Re-optimisation.** Hill climbing and finite-difference descent on the
  face planes of the best 111-face states. The margin of the surplus
  unstable vertex was driven down to about 10⁻⁸ but never crossed zero.
* **Exact certification of 14 saved 111-face states.** All are valid
  with S = 1: ten are (1,1,2), two are (1,2,3) and two are (1,3,4). None
  is (1,0,1).

## 3. Round 2: sequential linear programming (shipped: `tools/pilot_slp.py`)

This round, run on 2026-12-16, used a method different from round 1's hill
climbing. All 4F plane parameters are re-optimised jointly, and every
equilibrium condition is a linearised constraint.

* **Constraints.** For a designated stable face and apex vertex, the
  conditions are:
  - every edge test of the stable face is positive;
  - each other face has at least one negative edge test;
  - every neighbour test of the apex is positive;
  - each other vertex has a non-positive neighbour test;
  - no edge is a saddle.

  For each "at least one" condition, the currently most violated term is
  used as the witness. The quantities are normalised by the diameter.
* **Iteration.** An LP (HiGHS) minimises the sum of the violations
  below a target of 10⁻⁶, inside an ∞-norm trust region, using a
  central-difference Jacobian of all smooth terms. A step is accepted if
  the true total violation decreases. The face lattice is rebuilt after
  every step, and the apex is tracked by its three planes.
* **Starts** (19 runs):
  - the 111-face bodies obtained by deleting a promising face from each
    112-face body (faces 38, 61, 90 and 104 of Granaria 112; face 61 of
    mikkolaaks0 112);
  - the 113-face body minus two faces, and the 114-face body minus three
    faces;
  - six 111-face near misses from round 1;
  - four continuations of the best runs.
* **Compute.** About 3.2 process-hours of wall time on a shared, heavily
  loaded 10-core machine, roughly 1.3 CPU-hours. The search was
  time-capped.
* **Outcome.** No run reached (1,0,1).
  - From deletion starts, the total violation fell slowly, at best from
    0.0168 to 0.0120, always in class (2,1,1): a surplus stable face
    with a saddle.
  - From the round-1 near misses, the LP stalled at once. In those bodies
    the surplus unstable vertex has margin of about 10⁻⁸, but the
    surplus *saddle* edge has a normalised margin of about 0.02. The
    tiny vertex margin therefore does not mean that the surplus pair is
    close to cancelling: removing the vertex alone would violate
    S − H + U = 2.
  - A final state certified with the exact checker is valid with
    (S,H,U) = (2,1,1) and F = 111.

  Per-run results are in `trials/pilot-slp/summary.json`.

## Why this does not settle the question

All searches were local around the public 112–114-face designs. A
margin tending to zero is consistent with a 111-face solution just out of
reach. It is equally consistent with an obstruction that always leaves
one surplus saddle–maximum pair. Neither was proved, and a different
construction could do better. MathWorld ("Gömböc", updated 2026-12-15)
likewise states that "the unsuccessful search for a 111-face example does
not exclude one", citing an unrefereed Hexagon preprint by J. Weigl
(2612.01635v1) that the task builders did not open.
