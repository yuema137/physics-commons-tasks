# Exact verification

`verifier/check.py` uses only the Python standard library. Every decision uses
`fractions.Fraction`.

## 1. Parsing

JSON with duplicate-key rejection. Floats and exponents are rejected. Numbers
are rational strings (`-3/4`, `0.25`, `7`). n, levels, indices and schema are
JSON integers. Limits: 16 MiB file, 1 <= n <= 100000, numeric strings <= 2000
characters, reduced numerator/denominator <= 4096 bits. An oversized number
gives `inconclusive`. Malformed input gives `invalid`.

## 2. Geometry and contacts

Blocks are grouped by level and sorted by x. Consecutive blocks on a level
must satisfy x_j - x_i >= 1 (no overlap; touching allowed). For each block on
level L >= 1, binary search finds the blocks on level L-1 with
x_i - 1 < x_j < x_i + 1. A unit block can rest on at most two. Each one gives
a contact with interval [max(x_i, x_j), min(x_i, x_j) + 1]. A level-0 block
with x < 0 rests on the table with interval [x, min(x + 1, 0)]. A block with no
contact is rejected ("rests on nothing"). This covers level-0 blocks at
x >= 0 and blocks hanging over a gap. Cost is O(n log n).

## 3. Balance equations

Each contact k has two unknowns: f_{2k} and f_{2k+1} >= 0, the upward forces on
the upper block at the left and right endpoints a, b. For block i with centre
c_i = x_i + 1/2:

    sum_{contacts below i} (f_a + f_b) - sum_{contacts above i} (f_a + f_b) = 1
    sum_{below} ((a - c_i) f_a + (b - c_i) f_b) - sum_{above} (same) = 0

This is P-Z Theorem 2.2, with moments taken about each block's own centre
(an equivalent linear combination). Replacing a non-negative force
distribution on an interval by its two endpoint resultants loses no
generality: for each block the distribution enters only through its total
and its first moment.

**Certificate path.** If `forces` is given, each entry must name an existing
contact, appear at most once, and have both components >= 0. Then all 2n
equations are checked exactly. Cost is O(n + contacts).

**Simplex path (n <= 300; above 300 blocks a submitted certificate is required
and a missing one gives `inconclusive`).** This is an exact sparse phase-I simplex on
A f = b, f >= 0, with one artificial variable per row. Entering columns use
Dantzig's rule. Whenever the Dantzig pivot would be degenerate, Bland's rule
(smallest index) is used instead. Every degenerate pivot actually performed is
then a Bland pivot, so the method cannot cycle. The routine is not trusted:

* feasible: the basic solution is turned into a force list and passed through
  the certificate path above;
* infeasible: the dual vector y = 1 - (reduced costs of the artificial columns)
  is mapped back to the original row signs. The checker then verifies
  A^T y <= 0 and b^T y > 0 exactly. This is a Farkas certificate: if f >= 0
  solved A f = b, then b^T y = f^T A^T y <= 0. Physically, y assigns each block
  a virtual vertical velocity and angular velocity. Every contact can then
  only separate, while the weights do positive work. In other words, the
  stack has a collapse motion (P-Z Sec. 6).

If either re-check failed, the checker would report `inconclusive` (internal
error), never a verdict. Budgets: 200000 pivots and 1.5e8 work units. Each
Fraction produced costs 1 + bits/64 units. Exhaustion gives `inconclusive`.
Measured cost (CLI rerun, 2026-12-15): the 30-block P-Z reconstruction without
forces takes 159 pivots, 1,313,381 work units and about 1 s. The 95-block vase
takes 1158 pivots, 26,080,792 units and about 60 s on a laptop. (Earlier figures
of 144 pivots for n = 30 came from the first, Bland-only simplex. The 77-80 s for
the vase came from an earlier timing run. Both are superseded.)
Larger stacks must carry forces. The optional helper `tools/exact_forces.py`
needs numpy and scipy and is not part of the checker. It can produce exact forces
(HiGHS vertex, then an exact re-solve on its support), and the checker re-verifies them.

## 4. Overhang and comparison

Baselines are published stacks (reconstructed) and internal pilot stacks
(type `internal_pilot`, "Internal (not a published record)"), all verified
exactly. The output shows three baseline objects:

* `best_verified_baseline`, the binding threshold, which is the stronger of
  the other two;
* `best_published_baseline`;
* `best_internal_baseline`.

The verdict `beats_best_verified_baseline` is decided per applicable entry:

* For published entries the result is true if the overhang is above the upper
  end of the rounding interval, false if it is at most the lower end, and
  null otherwise.
* For `internal_pilot` entries the result is true iff overhang ≥ the entry's
  exact `success_threshold` (1.01 × value at n = 100; 48/5 at n = 1000), and false
  otherwise.

The overall verdict is false if any entry gives false, null if any gives
null, and true otherwise. Each baseline object reports `margin_over_value`
(exact), `rule` and, for internal entries, `success_threshold`. The d18 pilot wall is entered with n = 904, its actual block count,
so comparisons stay monotone in n.

overhang = 1 + max x_i, exact. The principal block (lowest among the
rightmost) is reported. Comparison uses `verifier/baselines.json`. Each entry
there has been reconstructed and re-verified by `tools/make_baselines.py` and
`tests/test_checker.py`. Every entry with at most n blocks applies, because
spare blocks can lie at x <= -100 on the table. Let lo and hi be the largest
lower and upper ends of the applicable printed intervals. Printed 5-decimal
values get ±5e-6, and exact values get a zero-width interval. The verdict is:

    true  if overhang > hi
    false if overhang <= lo
    null  otherwise, or if n > 1000 (end of the verified table)

## 5. Reconstruction of published stacks

1. `tools/extract_pz_figures.py` reads the filled rectangles in the vector
   figure PDFs of arXiv:0710.2357. Rectangles are parsed as data and nothing
   is executed. It converts them to block units relative to the table edge.
   The figure-based overhangs agree with the printed labels within 3e-5.
2. `tools/optimize_stack.py` keeps the figure's combinatorial structure:
   contacts, left/right order of each contact, same-level order and table
   contacts. It runs an l1 sequential LP followed by SLSQP (scipy) and
   maximises the principal block's x. Every endpoint force is kept >= 1e-9,
   so the stack is strictly "stable" in the P-Z sense. Positions are rounded
   to denominator 10^12.
3. The exact verifier decides balance with the simplex, and its forces are
   stored with the example. Results:
   n=20: 1160067800219/500000000000 = 2.320135600438 (printed 2.32014);
   n=30: 2709088411927/1000000000000 = 2.709088411927 (printed 2.70909).
   All n = 2..20 lie inside their printed rounding intervals. They agree with
   the exact spinal values of Zha et al. to about 1e-9, e.g. n=19:
   2.277130166997 vs 2.2771301676.
4. Several balancing blocks in the re-optimised n=20 and n=30 stacks end up
   resting on a corner region of length 1e-6. That is the lower limit imposed
   by the optimiser. Lowering it to 1e-9 does not change the overhang to
   1e-15, so these positions are flat directions. The P-Z figures place these
   blocks differently, consistent with their remark that balancing blocks have
   much freedom.
5. The vase and parabolic stacks are exact half-integer brick walls
   (`tools/build_brickwall.py`). Their forces come from `tools/exact_forces.py`:
   a HiGHS vertex, then an exact re-solve on its support, then the exact check.

The reconstructed n=20 and n=30 values are lower bounds on the P-Z stacks'
values. They lie inside the printed intervals, so a submission that only
reproduces them gets `beats_best_verified_baseline: null`, not `true`.
