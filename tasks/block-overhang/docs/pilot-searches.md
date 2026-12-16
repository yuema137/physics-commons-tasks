# Pilot searches by the task builders

The task builders ran these local searches in December 2026 to set the internal
thresholds and to judge difficulty. Every value called "certified" passed the
exact checker with an exact force certificate. The two stacks that set the
internal thresholds ship as `examples/internal-pilot-n100` and
`examples/internal-pilot-n1000`. They are labelled "Internal (not a
published record)". Exact values in `verifier/baselines.json` govern.

## n = 20 and 30: perturbations including multi-root variants

Each trial started from the exact reconstruction of the Paterson-Zwick stack
and went through four steps:

1. Jitter all positions with Gaussian noise.
2. Move 0, 1 or 2 balancing blocks to level 0 on the table, which gives a
   multi-root variant.
3. Repair overlaps and missing supports.
4. Run a sequential linear programme (SLP) with the contact structure
   frozen, then finalise exactly.

There were six configurations (n = 20 or 30, times 0, 1 or 2 moved blocks),
each with 120 trials. Of these 720 trials, 330 ended in an exactly certified
stack. The best certified overhangs were 2.317579 (n = 20) and 2.643611
(n = 30), both below the published 2.32014 and 2.70909. CPU time was not
recorded. This explores one structural
neighbourhood only and does not show that multi-root stacks cannot win.

## n = 100

The search had three stages:

1. Place the 5 spare blocks on top of the Paterson-Zwick 95-block vase in 24
   random ways. Polish each variant by SLP with fixed contacts. This took
   about 1 CPU-hour, and the best certified result was 4.132190441183.
2. Polish that stack again with `tools/slp_polish.py`. This is a sparse SLP
   with fixed contacts and every endpoint force ≥ τ. Positions are rounded
   to denominator 10^12, with a small pull-back of the principal block if
   needed, and the exact certificate is computed from an interior LP
   solution. Different τ in {10^-9, …, 10^-6} led to different local optima
   between 4.13316 and 4.13706.
3. A second round from the best stack, with τ = 10^-9, gave the certified
   2068661857493/500000000000 = 4.137323714986. Three further rounds did not
   improve on it.

Stages 2 and 3 took a few CPU-minutes in total. The internal threshold is
I_100 = 2068661857493/500000000000 exactly, so success needs overhang
≥ 4.137324714986. The published vase gives 4. Loaded stacks (with point
weights, not allowed here) reach 4.23897 at total weight 100.

## n = 1000

The search had four stages:

1. Start from the Paterson-Zwick parabolic brick wall with d = 18. Greedily
   narrow rows and delete row pairs, keeping the brick-wall parity and one
   row of width 18, with a floating-point LP balance screen. This gave 904
   blocks with overhang exactly 9 in about 35 CPU-minutes. Padding with 96
   blocks on the table makes n = 1000. The same method at d = 17 gave 17/2
   with 812 blocks.
2. A floating-point SLP polish of the d = 18 wall reached about 9.257. Its
   exact finalisation failed: rounding produced same-level overlaps, and the
   pull-back did not restore balance.
3. `tools/slp_polish.py` was run from that state with a fixed contact
   structure and every endpoint force ≥ τ. Each run took about 5
   CPU-minutes.
   * Positions were rounded to denominator 10^12, and same-level
     near-touching pairs were snapped to exact touching.
   * The exact certificate was computed from an LP solution with every force
     ≥ τ/2, re-solved exactly with fractions. If that failed, the principal
     block was pulled back in small steps, pushing its left neighbours along.
   * With τ = 10^-7 the polish converged to 9.3087875 in floating point and was
     certified at 465439375949/50000000000 = 9.30878751898.
   * With τ = 10^-9 it converged to 9.3088111399 in floating point (residual
     2·10^-12). The first finalisation attempt failed: the exact re-solve on
     the HiGHS vertex support was inconsistent, and the pull-back produced
     overlaps. After both steps were fixed (interior LP solution, neighbour
     push), it certified at 74470489111/8000000000 = 9.308811138875, about
     10^-9 below the floating-point optimum of this contact structure.
   * The τ = 10^-9 stack is certified for both 904 and 1000 blocks.
4. With τ = 10^-8 the run did not converge (residual 2·10^-3). Second rounds
   from the τ = 10^-7 stack (τ = 10^-8 and 10^-7, up to 600 iterations,
   about 15 CPU-minutes) stalled with residuals near 10^-2. They reached
   9.33-9.36 in floating point, but those states are not balanced and were
   not certifiable.

The internal threshold is I_1000 = 74470489111/8000000000 exactly, so
success needs overhang ≥ 9.308812138875. The published parabolic 11-stack
gives 11/2. The total pilot compute for n = 1000 was under 2 CPU-hours.

## What these pilots do and do not show

They settle nothing about optimality. They show that the published n = 100
and n = 1000 constructions, which were never optimised, are far from
optimal. The internal thresholds therefore come from short local searches
near published families and are weak evidence of difficulty. Loaded stacks
reach about 10 at total weight 1113–1152, and the proven upper bound is
6 n^(1/3), about 60 at n = 1000. A margin of at least 10^-6 over an internal
threshold is required, so that a trivial modification of a shipped pilot
stack does not count.
