# Pilot searches by the task builders

The task builders ran these searches in December 2026 to set the internal
references for n = 100 and n = 1000 and to judge difficulty. The total compute
was about 12 CPU-hours. The final round was stopped by a time cap, so not every
stage converged. Every value called "certified" passed the exact checker with
an exact force certificate. The two stacks that define I_100 and I_1000 ship
as `examples/internal-pilot-n100` and `examples/internal-pilot-n1000`, labelled
"Internal (not a published record)". The exact values and thresholds in
`verifier/baselines.json` govern.

Tools used (all in `tools/`):

* `slp_polish.py`: a sparse sequential linear programme (SLP). The contact
  structure is kept fixed and every endpoint force is kept ≥ τ. Positions are
  rounded to denominator 10^12, and the exact certificate is computed from an
  interior LP solution.
* `basin_polish.py`: random jitter of all positions (so the contacts change),
  then geometry repair, SLP polish and exact certification.
* `grid_search.py`: iterated local search on the half-offset brick grid. Any
  site may be occupied, so rows may be asymmetric and have gaps, and any
  number of blocks may rest on the table. One warm-started LP holds all
  sites. The moves are prune (remove blocks while balanced), kick (add random
  blocks), and repair (add the counterweights that reduce the LP slack most).

## n = 100: convergence history

| stage | method | best certified | compute |
| --- | --- | --- | --- |
| 1 | 5 spare blocks placed at random on the Paterson-Zwick vase (24 placements), SLP polish | 4.132190441183 | ~1 CPU-h |
| 2 | `slp_polish.py`, τ ∈ {10^-9, …, 10^-6}; local optima ranged 4.13316–4.13706; second round with τ = 10^-9; three more rounds gave no gain | 4.137323714986 | ~0.1 CPU-h |
| 3 | `basin_polish.py` from the stage-2 stack, σ = 0.03, 183 trials, 122 certified | **4.138758154280** (trial 25); trials 26–183 gave no gain (the best of them was 4.138709) | ~1 CPU-h |
| 4 | `basin_polish.py` from the vase with random spare placements, σ = 0 (63 certified), 0.05 (116 certified of 215), 0.15 (8 certified) | 4.122021151227 | ~2 CPU-h |
| 5 | `grid_search.py`: brick-grid search for reach 4 and 4.5 | the vase (95 blocks) is a local minimum for reach 4; reach 4.5 needs about 140 blocks | ~0.2 CPU-h |

I_100 = 103468953857/25000000000 = 4.13875815428. All 100 blocks are used, and
one block rests on the table. Stage 3 gained only 0.035% over stage 2, and the
last 158 trials gave nothing, so the value has plateaued under these moves.
For comparison, the loaded stack of total weight 100 reaches 4.23897 (with
point weights, not allowed here).

## n = 1000: convergence history

| stage | method | best certified | compute |
| --- | --- | --- | --- |
| 1 | greedy row narrowing / row-pair deletion of the parabolic d = 18 wall (symmetric, brick) | 9 with 904 blocks | ~0.6 CPU-h |
| 2 | `slp_polish.py` with τ = 10^-7, then τ = 10^-9, fixed contacts | **9.308811138875** (904 blocks; 96 idle on the table) | ~0.2 CPU-h |
| 3 | further SLP rounds from stage 2, τ = 10^-8 and 10^-7, up to 600 iterations | none: the runs stalled at residual ~10^-2 (non-balanced floating-point states near 9.33–9.36) | ~0.3 CPU-h |
| 4 | `grid_search.py` for reach 9.5 from the d = 18 wall, 3 seeds; repair added counterweights | repaired starts of 1052, 1048 and 1038 blocks, pruned and improved to 1006, 1019 and 1010 blocks (2–3 kick iterations each); none ≤ 1000 when the time cap stopped them | ~4.5 CPU-h |
| 5 | `grid_search.py` from the Paterson-Zwick oil lamp (921 blocks, overhang 10, read from the PPTWZ figure), whose point weights were replaced by blocks through repair; reach 9.5 and 10 | reach 9.5: 1069 → 1028 blocks; reach 10: 1225 → 1035 blocks after pruning; stopped by the time cap | ~3.5 CPU-h |

I_1000 = 74470489111/8000000000 = 9.308811138875. It comes from a 904-block
stack, padded to n = 1000 with 96 idle blocks on the table. The τ = 10^-9 polish
is within about 10^-9 of the floating-point optimum of its contact structure.
Stages 4–5 did not produce a certified ≤ 1000-block stack within the time
cap (the closest was a reach-9.5 wall with 1006 blocks), so the idle blocks remain.

## Thresholds

* T_100 = 1.01 × I_100 = 10450364339557/2500000000000 = 4.1801457358228. The
  margin is about 29 times the gain of the converged stage 3. It stays below
  the loaded value 4.23897.
* T_1000 = 48/5 = 9.6, about 3.1% above I_1000. A threshold near
  1.01 × I_1000 ≈ 9.40 could be met by finishing the routine search above,
  for two reasons:
  * the reference leaves 96 blocks idle;
  * stage 4 already found balanced reach-9.5 walls with 1006–1028 blocks.

  9.6 matches the estimated worth of the idle blocks, (1000/904)^(1/3) ≈
  1.034, and the scaled loaded-stack values of about 9.6–9.65. The upper
  bound is 6 n^(1/3).

## What these pilots do and do not show

They settle nothing about optimality. They show that the published n = 100 and
n = 1000 constructions, which were never optimised, are far from optimal, and
they put the thresholds a substantive margin above what routine local search
gave. The n = 20 and n = 30 controls are not scored. Perturbation runs there
(720 trials, including multi-root variants, best 2.317579 and 2.643611) found
nothing above the published values, which may well be optimal.
