# Pilot searches by the task builders

Before release, the task builders searched for better joint-limited
designs with routine methods. The aim was that no one-step modification of
a known design reaches a scoring threshold. Two designs found this way set
the k = 9 and k = 10 thresholds. They are labelled "Internal (not a
published record)" and shipped as `examples/internal-pilot-k9` and
`examples/internal-pilot-k10`. All volumes below are exact checker
volumes in Qd/σ.

## What was searched (scope)

**Topology class.** Every design considered was statically determinate:

* bars = 2·(nodes − 2);
* no bar joins the two pins;
* every free node has at least two bars.

Bars may cross. Crossings are counted as joints exactly as the checker
counts them. Statically indeterminate trusses, which have more bars, were
not explored. Node
positions are continuous: they were not restricted to a grid.

**Geometry optimisation is local.** For a fixed topology, the free node
positions were optimised by L-BFGS-B. This used the analytic volume
gradient, was box-constrained to the domain, and used random restarts.
It finds local minima only. The optimised coordinates were rounded to
multiples of 10⁻⁶ and then re-solved exactly (equilibrium, joint count
including crossings, and volume). Only these exact values are reported.

### Search A: local topology edits, run to convergence (k = 4–11)

**Seeds.** The published Fairclough–Gilbert layouts from Online Resource 1
(the support labels of the 6- and 11-joint files corrected), each
geometry-optimised. The two shipped pilot designs were also used as seeds.

**One round.** Every single edit was applied to the current best design of
every k:

* **bar flip:** remove one bar and add one other node pair;
* **node deletion:** remove a free node and re-add bars among its
  neighbours, restoring determinacy, in all possible ways;
* **node insertion:** add a node near the midpoint of a bar, joined to
  that bar's two ends and to one other node, for every bar and every
  third node, with several random placements.

Each candidate was geometry-optimised and evaluated exactly. A candidate
with J joints competes for every k ≥ J.

**Stopping rule.** Rounds were repeated until a full round, which includes
edits of the current pilot designs, gave no improvement for any k
(relative 10⁻⁹).

**Compute.** Two independent passes on 10 laptop cores (December 2026):

| pass | insertion placements per (bar, third node) | GO restarts | rounds | candidates | wall time |
| --- | --- | --- | --- | --- | --- |
| 1 | 3 | 4 | 2 (converged) | 7162 | 141 s |
| 2 | 10 | 10 | 2 (converged) | 15114 | 494 s |

Search A used about 1.75 CPU-hours in total. An earlier, shorter run of
the same method, three rounds from the published layouts on one core
(7–11 minutes), first found the two pilot designs. Its first improvements
appeared within 1–2 minutes.

### Search B: enumeration of small topologies (k = 4–6)

Every statically determinate topology with n = 4, 5 and 6 nodes was
enumerated: 5, 76 and 2427 topologies. Each was locally geometry-optimised
from 10 random starts, taking about 5 minutes on one core. This enumerates
the topologies completely but not the geometry. A better local minimum of
some topology could have been missed.

## Results

Best exact volumes compared with the published threshold, the lower end of
the rounding band (see `task.md`):

| k | best found | origin | published threshold | beats it? |
| --- | --- | --- | --- | --- |
| 4 | 46.041411 (+16.768%) | published layout, re-optimised | 46.0286875 | no |
| 5 | 43.579106 (+10.523%) | published layout, re-optimised | 43.5449125 | no |
| 6 | 41.117644 (+4.280%) | published layout, re-optimised | 41.1005625 | no |
| 7 | 40.961551 (+3.884%) | node inserted into the 6-joint design | 40.9428625 | no |
| 8 | 40.577677 (+2.911%) | published layout, re-optimised | 40.5486125 | no |
| 9 | **40.488254573617…** (+2.684%) | node inserted into the published 8-joint layout | 40.5091875 | **yes** |
| 10 | **40.375728904714…** (+2.399%) | fan node deleted from the published 11-joint layout, two bars re-added | 40.4303375 | **yes** |
| 11 | 40.050885 (+1.575%) | published layout, re-optimised | 40.0360875 | no |

* **Search B, k = 4–6:** for each limit, the best design with at most k
  joints is the published layout's re-optimised volume above. Designs with crossings
  (for example a 5-node, 6-joint design at 43.36) were all worse than the
  best design with the same joint limit.
* **k = 7:** 40.961551 improves on the rebuilt published 7-joint layout
  (40.963386), but it does not get below the published rounding band
  (40.9428625). It therefore does not count, and it does not set a
  threshold.
* **k = 9 and 10:** both passes of Search A converged without improving
  the shipped pilot designs. Their volumes are the internal thresholds.

## How the internal thresholds are used

For k = 9 and 10, success requires V ≤ V_pilot·(1 − 10⁻⁶) in addition to
beating the published threshold. Without a margin, a mere re-rounding of a
pilot design's coordinates could count as a success. For example, a
different rationalisation of the k = 10 design has volume about 2·10⁻¹²
lower; it ships as `tests/fixtures/pilot-k10-rerounded`. The relative margin
10⁻⁶ corresponds to about 4·10⁻⁵ in volume and rules this out. Published
thresholds need no extra margin, because the rounding-band lower end is
already conservative.

## What these searches do not show

They show that no single topology edit of the known designs, followed by
local geometry optimisation, improves on the thresholds. They do not show
that any design is globally optimal. That would require larger topology
moves, indeterminate topologies, or global geometry optimisation.
