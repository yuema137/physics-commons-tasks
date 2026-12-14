# Passive fluidic-diode shape design

Proposal submitted for review: [#894](https://github.com/OpenRSI-Foundation/physics-commons/issues/894).


Design a periodic two-dimensional channel that requires more pressure for backward flow than for the same forward flow. Compare designs at the same positive Reynolds parameter and keep the forward pressure drop at most 80. The geometry is any finite union of rational polygons; there is no fixed grid. Read [task.md](task.md) and the undergraduate Chinese explanation [REVIEW.zh.md](REVIEW.zh.md).

## Verified baseline

The public checker has accepted `examples/primary-poiseuille`: the known empty straight channel at Re=1/100, with exact pressure drops 6/6 and ratio 1. The proof covers the continuum equations, weak momentum, the full continuous primary branch, and its local uniqueness. All 20 modules passed independent kernel replay; see `docs/primary-poiseuille-check.json`. This is a known baseline for checking the task, not an optimized new channel.

The input frontend and frozen proof target are implemented. Other positive Reynolds parameters and polygonal geometries remain admissible. The research goal is to improve the certified ratio at a chosen Re. The task is ready for human review.

## Run

Build the batch's shared pinned Lean base, then run:

```sh
docker build -t iypt-tesla-valve .
python3 trials/run_trials.py --docker-image iypt-tesla-valve
docker run --rm --network none --read-only --memory 4g --tmpfs /tmp:rw,size=1g iypt-tesla-valve
```

`LEAN_BASE` can select an existing image with the same pinned Lean/Mathlib environment and cached imports; local validation also used `iypt-tesla-primary-support`. Additional pinned Mathlib modules can be prepared at build time with `CACHE_MODULES`. Runtime checks require no network.

For local Python checking, set `TESLA_MATHLIB_ROOT` to Mathlib commit `de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11` and `IYPT_LEAN_PREFIX` to Lean 4.34.0-rc1, then run `python3 verifier/check.py SUBMISSION`. Python uses the standard library. A submission contains `design.json` and `Solution.lean`; the accepted baseline shows the format.

`python3 verifier/geometry.py SUBMISSION` checks input geometry only. The actual trial record and worked baseline calculation are in [trials/README.zh.md](trials/README.zh.md). `examples/poiseuille/Solution.lean` deliberately uses an endpoint-only theorem and is a rejected control. The old finite numerical engine lives only under `diagnostics/finite/` and does not score on this continuum task.
