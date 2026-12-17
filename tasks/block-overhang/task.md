# Maximum overhang of a stack of identical blocks

Field: classical mechanics / statics of rigid bodies (discrete geometry,
linear programming). Form: newly posed problem built on an open question.
Literature search: 2026-12-15/16.

## The question

How far beyond the edge of a table can a stack of n identical blocks reach
without falling over, if blocks may sit side by side as counterweights? The
task asks for constructive lower bounds on this maximum overhang at large n:
build balanced stacks of 100 and of 1000 blocks that reach clearly farther
than the best known ones.

## Setting

The model is the two-dimensional one of Paterson and Zwick (2009, Section 2),
used without change.

**Blocks and free variables.** Each block is a rigid, homogeneous rectangle
of length 1 and weight 1, which acts at its midpoint. For block i you choose
an integer level L_i ≥ 0 and the rational x-coordinate x_i of its left end.
The block occupies [x_i, x_i + 1] on that level. Its height is irrelevant,
because all forces are vertical. The table occupies x ≤ 0 below level 0.

**Constraints.**

* *No overlap.* Two blocks on the same level satisfy |x_i − x_j| ≥ 1. Blocks
  may touch side by side, but a side contact transmits no force.
* *Contacts.* Block i *rests on* block j if L_i = L_j + 1 and
  |x_i − x_j| < 1. Their contact interval is
  [max(x_i, x_j), min(x_i, x_j) + 1]. Touching at a single corner
  (|x_i − x_j| = 1) is not a contact. A level-0 block rests on the table if
  x_i < 0, with contact interval [x_i, min(x_i + 1, 0)].
* *Forces.* There is no friction and contacts only push, so every contact
  force is vertical and non-negative. Any such distribution along a contact
  interval is equivalent to two forces f_left, f_right ≥ 0 at its endpoints.
* *Balance.* The stack is balanced if some non-negative endpoint forces put
  every block in equilibrium. For each block, upward minus downward forces
  equal its weight of 1, and their moments equal that of the weight at
  x_i + 1/2. The table need not balance. Balance is a linear-programming
  feasibility question (Paterson-Zwick, Theorem 2.2). Every block must rest on
  something, and any number of blocks may rest on the table.

**Objective.** Maximise the *overhang* 1 + max_i x_i for fixed n. Point
weights (the literature's "loaded stacks") are not allowed. Optimal stacks may
have irrational coordinates; for example, the 4-block optimum is
(15 − 4√2)/8. Rational stacks approach such optima arbitrarily closely, and
the thresholds allow for this.

**Worked example (n = 3, harmonic stack).** Put one block per level at
x = −5/6, −7/12, −1/12 (levels 0, 1, 2). Above each contact, the blocks' centre
of mass lies exactly over the contact's right end (5/12, 1/6, and 0 at the
table edge). So forces 3 (table), 2 and 1 at right endpoints balance it, with
overhang 11/12. With blocks side by side, the inverted 2-triangle (−1/2 on
level 0; −1 and 0 on level 1) reaches 1.

## Why it matters

Reaching over a table edge with books or bricks is a classical statics
problem. It appears in mechanics textbooks from 1850 onwards (Phear 1850;
Walton 1855; Minchin 1907, as cited by Paterson and Zwick). It was posed in
the American Mathematical Monthly in 1923 (Coffin) and popularised by
Gardner (1964). Such stacks are
statically indeterminate, so centres of mass alone do not decide balance. For
example, a symmetric 5-row "diamond" collapses although its centre of mass is
over the table edge. Optimal stacks sit on the verge of collapse, so
certifying them needs exact arithmetic. The task was inspired by the IYPT
problems "Falling Tower" (2020) and "Ruler Trick" (2024).

## What is known

* **Harmonic stacks.** With one block per level, the i-th block from the top
  overhangs the one below by 1/(2i). The total overhang is H_n/2 ≈ (1/2) ln n,
  for example 2.59 for n = 100. Under the one-block-per-level restriction this
  is optimal.
* **Paterson and Zwick (2009).** Counterweights raise the growth to n^(1/3).
  * For n ≤ 30 they searched all combinatorially distinct arrangements and
    optimised positions numerically: "We are confident of their optimality,
    though we have no formal optimality proofs, as numerical techniques were
    used." Their notion of arrangement includes which blocks rest on the
    table, so the claim covers multi-root stacks. Because the search is not
    certified, Zha et al. (below) still list multi-root stacks as open.
  * Their stacks are *spinal* (one supporting block per level) up to n = 19
    and non-spinal from n = 20. Every one has a single block on the table.
  * Their *parabolic d-stacks* have d(d−1)(2d−1)/3 + 1 blocks and are proven
    balanced with overhang d/2. This gives D(n) ≥ (3n/16)^(1/3) − 1/4, where
    D(n) is the maximum overhang with n blocks. They call them "far from
    being optimal brick-wall stacks".
  * A 95-block symmetric brick-wall stack (rows of contiguous blocks, each
    row offset by half a block) reaches 4. Its outline is what they call a
    "vase"; the asymmetric analogue is an "oil lamp".
  * Loaded stacks (with point weights, invalid here) reach 4.23897 at total
    weight 100. They reach overhang 10 at total weight 1128.84 (asymmetric)
    and 1151.76 (symmetric).
* **Paterson, Peres, Thorup, Winkler and Zwick (2009).** Every balanced
  n-block stack has overhang at most 6 n^(1/3), about 60 at n = 1000. So
  D(n) = Θ(n^(1/3)). In their words: "Determining a constant c such that the
  maximum overhang achievable using n blocks is asymptotically c n^(1/3) is a
  challenging open problem."
* **Zha, Zhuang and Chang (2026, preprint, not refereed).** They treat only
  single-root stacks. They prove the spinal optima for n = 4–19 and give
  solver-based single-root optimality for n = 5–16. Their public exact stacks
  match Paterson-Zwick. No public data beats a published value at n = 100 or 1000.

Best published unloaded results:

| n | overhang | stack | proven optimal? |
| --- | --- | --- | --- |
| 20 (control, not scored) | 2.32014 (printed, 5 decimals) | Paterson-Zwick, Fig. 5 | no (numerical) |
| 30 (control, not scored) | 2.70909 (printed, 5 decimals) | Paterson-Zwick, Fig. 5 | no (numerical) |
| 100 | 4 | Paterson-Zwick 95-block vase (Fig. 20) + 5 spare blocks | no |
| 1000 | 11/2 | Paterson-Zwick parabolic 11-stack (771 blocks) + 229 spare blocks | no |

Spare blocks can lie on the table far to the left, so smaller stacks bound
larger n. For n = 1000 we checked these published unloaded constructions with
at most 1000 blocks:

* harmonic and spinal stacks;
* m-diamonds topped by a column, which give m/2 with 2^m − 1 blocks;
* parabolic d-stacks and their modified versions;
* the 95-block vase.

None beats 11/2. The other vase and oil-lamp stacks in both papers are loaded. Open: optimality for small n, the constant c, the limiting "vase"
and "oil-lamp" shapes, and whether D(n) − D*(n) → 0 (D* = loaded maximum).

## What has been tried

The task builders ran pilot searches in December 2026, about 12 CPU-hours in
total. The search was stopped by a time cap, not by convergence at every stage.
Details are in `docs/pilot-searches.md`. Every value below marked
"certified" passed the exact checker.

| n | stage | method | best result | compute |
| --- | --- | --- | --- | --- |
| 100 | 1 | 5 spare blocks at random on the vase, then sequential-LP (SLP) polish with fixed contacts | 4.132190441183 | 1 CPU-h |
| 100 | 2 | re-polish with every contact force ≥ τ, τ scanned over 10^-9 to 10^-6, 5 rounds | 4.137323714986 | 0.1 CPU-h |
| 100 | 3 | basin hopping from stage 2: Gaussian jitter (σ = 0.03) of all positions, so contacts change, then re-polish | **4.138758154280**, found in trial 25; trials 26–183 gave no gain | 1 CPU-h |
| 100 | 4 | basin hopping from the vase with random spare placements (σ = 0, 0.05, 0.15) | 4.122021151227 | 2 CPU-h |
| 100 | 5 | brick-grid local search (asymmetric walls with gaps, any number of table contacts) | the vase is minimal for reach 4 (95 blocks); reach 4.5 needs about 140 blocks | 0.2 CPU-h |
| 1000 | 1 | greedy row narrowing of the parabolic d = 18 wall | 9 (904 blocks) | 0.6 CPU-h |
| 1000 | 2 | SLP polish with fixed contacts, τ = 10^-9 | **9.308811138875** (904 blocks + 96 idle on the table) | 0.2 CPU-h |
| 1000 | 3 | further SLP rounds (τ = 10^-8, 10^-7) | no balanced improvement (non-balanced states near 9.33–9.36) | 0.3 CPU-h |
| 1000 | 4 | brick-grid local search for reach 9.5, started from the d = 18 wall (3 seeds) and from the Paterson-Zwick oil lamp with its point weights replaced by blocks | balanced reach-9.5 walls with 1006, 1010, 1019 and 1028 blocks; none ≤ 1000 before the time cap | ~6 CPU-h |

What this shows and does not show:

* At n = 100 the best certified value stopped improving under repeated
  basin hopping. It is still 2.4% below the loaded-stack value 4.23897 at
  total weight 100.
* At n = 1000 the best certified stack leaves 96 blocks idle on the table,
  because no ≤ 1000-block stack with a better certified overhang was found
  within the time cap. Scaling suggests that using those blocks, and better
  contact structures, can help. The loaded stacks (overhang 10 at weight
  about 1113–1152) suggest that roughly 9.6 may be reachable.
* None of this settles optimality. It shows that the published n = 100 and
  n = 1000 constructions, which were never optimised, are far from optimal.
  That is why the thresholds below sit a substantive margin above the
  task builders' best certified stacks.

## Your task and what counts as success

For each scored n (100 and 1000), submit a balanced stack of exactly n
blocks. Success at n means **overhang ≥ T_n**, compared exactly (equality
counts). T_n sits a substantive margin above I_n, the task builders' best
certified overhang, labelled "Internal (not a published record)":

* **n = 100:** T_100 = 1.01 × I_100, a 1% margin. It is about 29 times the
  gain of the last, converged search stage.
* **n = 1000:** T_1000 = 48/5 = 9.6, about 3.1% above I_1000. A threshold
  near 1.01 × I_1000 ≈ 9.40 could be met just by finishing routine search,
  for two reasons:
  * the reference leaves 96 blocks idle;
  * the task builders' search already found balanced reach-9.5 walls with
    1006–1028 blocks.

  9.6 matches the estimated worth of the idle blocks, (1000/904)^(1/3) ≈
  1.034, and the scaled loaded-stack values of about 9.6–9.65.

Re-polishing or slightly editing a shipped stack therefore does not count.
The published values (4 and 11/2) are far below the thresholds and are
reported as context.

| n | published (context) | I_n, Internal (exact) | success requires |
| --- | --- | --- | --- |
| 100 | vase + 5 blocks, 4 | 103468953857/25000000000 = 4.13875815428 (all 100 blocks used) | overhang ≥ 10450364339557/2500000000000 = 4.1801457358228 |
| 1000 | parabolic 11-stack + 229 blocks, 11/2 | 74470489111/8000000000 = 9.308811138875 (904 blocks used, 96 idle on the table) | overhang ≥ 48/5 = 9.6 |

The displayed thresholds are exact. The exact values in
`verifier/baselines.json` govern. Each n is reported separately; there is no
aggregate score.

**Why these targets are plausible but not trivial.** Loaded stacks with point
weights, which are not allowed here, reach 4.23897 at total weight 100. At
n = 1000, cube-root scaling of the loaded results (overhang 10 at weight
about 1113–1152) gives roughly 9.6–9.65. The proven upper bound is
6 n^(1/3). Both targets, 4.180 and 9.402, lie between the task builders' local
optima and these loaded-stack values.

A success shows that the internal reference is not optimal and gives a
better certified lower bound on the maximum overhang D(n). It does not prove
optimality.

**n = 20 and 30 are controls, not scored.** Paterson and Zwick's exhaustive
numerical search may well have found the optima. Without a certified
global-optimality method, a scored target there might have no valid answer.
The checker still reports the comparison with the published values for any n.

## Submission format

A directory containing `stack.json`. Here is the n = 3 harmonic stack from
above:

```json
{
  "schema": 1,
  "n": 3,
  "blocks": [["-5/6", 0], ["-7/12", 1], ["-1/12", 2]],
  "forces": [[0, "table", "0", "3"], [1, 0, "0", "2"], [2, 1, "0", "1"]]
}
```

* `blocks[i] = [x_i, L_i]`. x_i is an exact rational string: an integer, a
  terminating decimal, or `p/q`. L_i is a JSON integer. JSON floats are
  rejected.
* `forces` is the balance certificate. Entry `[i, j, f_left, f_right]` means
  block i rests on j (a block index, 0-based, or `"table"`). f_left and f_right
  are exact rational strings ≥ 0, the upward forces on i at the left and right
  endpoints of their contact interval. Equal and opposite forces act downward
  on j at the same points. Omitted contacts carry zero force. Each contact may
  appear at most once, and an entry naming a pair that is not in contact makes
  the submission invalid.
* `comment` is optional and ignored.

**Stacks with more than 300 blocks must include `forces`.** Without them the
checker reports `inconclusive`, so n = 1000 always needs a certificate. For
n ≤ 300 the certificate is optional, and the checker's exact simplex searches
for forces, which takes about a minute near 100 blocks. We recommend always
sending forces. All shipped examples include them and check in well under a
second. Forces must be exact;
rounded floats fail. The optional helper
`python -I tools/exact_forces.py IN.json OUT.json` produces them. It is
outside the checker, needs numpy and scipy (tested with scipy 1.17.1), and may
fail on degenerate stacks. The checker re-verifies any submitted forces.

## What the checker verifies

```sh
python3 verifier/check.py SUBMISSION_DIR --expect-n 20
```

1. It parses the file and checks n against `--expect-n`.
2. It checks for same-level overlaps, finds all contacts, and rejects any
   block that rests on nothing.
3. It checks balance. With `forces`, each equation and sign is checked
   exactly. Without them (n ≤ 300) an exact phase-I simplex decides. Its
   answer is re-checked either as a certificate or through an exact Farkas
   vector, a virtual collapse motion in which contacts only separate while
   gravity does positive work.
4. It reports:
   * the exact overhang with a 12-digit decimal enclosure;
   * the number of table contacts;
   * `best_verified_baseline`, the binding threshold stack;
   * `best_published_baseline` and `best_internal_baseline`, each with its
     source, rule and exact `margin_over_value`; the internal one also gives
     its exact `success_threshold` T;
   * `beats_best_verified_baseline`, the success flag, which is
     * `true` if overhang ≥ T for every applicable internal entry and the
       overhang exceeds the upper end U of every applicable published
       rounding band [L, U];
     * `false` if overhang < T for an applicable internal entry, or
       overhang ≤ L for a published band;
     * `null` only for unscored n: inside a printed rounding band (for
       example, between 2.320135 and 2.320145 at the n = 20 control) or for
       n > 1000.

All arithmetic is exact rational (Python fractions); there is no tolerance.
The final output line is JSON with `status`:

* `valid` (exit 0): a legal, balanced stack.
* `invalid` (exit 1): malformed input, wrong n, an overlap, an unsupported
  block, a failed certificate, or proven imbalance.
* `inconclusive` (exit 2): a resource limit was reached. This says nothing
  about validity.

There is no separate error status. An internal inconsistency is reported as
`inconclusive`.

Limits: file ≤ 16 MiB; 1 ≤ n ≤ 100000; numeric strings ≤ 2000 characters;
reduced numerators and denominators ≤ 4096 bits; simplex only for n ≤ 300,
with ≤ 200000 pivots and ≤ 1.5·10^8 deterministic work units.

Unscored n are also checked and reported. For any n ≤ 1000 the checker
compares against every entry in `verifier/baselines.json` (31 published
stacks and 2 internal ones) that has at most n blocks, because spare blocks
can lie on the table. Details are in `docs/verification.md`.

## Files you receive

* `task.md`: this statement.
* `verifier/check.py`: the checker (Python ≥ 3.9 standard library).
* `verifier/baselines.json`: the verified published and internal baselines
  (n ≤ 1000).
* `examples/`: exact stacks with force certificates. These are the
  reconstructions of the four published baselines and the two internal pilot
  stacks (n = 100 and 1000).
* `reconstruction/`: the stacks behind `baselines.json`, including the
  904-block pilot wall, and the Zha-Zhuang-Chang stacks in this format.
* `tools/exact_forces.py`: the optional certificate helper.
* `docs/verification.md`: the checker's method and the reconstruction
  details.
* `docs/pilot-searches.md`: the task builders' pilot searches.
* `docs/literature.md`: the literature notes, including what is proven and
  what is open.
* `requirements.txt`.

## References

1. M. Paterson and U. Zwick, "Overhang," *Amer. Math. Monthly* 116(1) (2009)
   19–44. doi:10.1080/00029890.2009.11920907; arXiv:0710.2357. Extended
   abstract in Proc. SODA 2006, 231–240, doi:10.1145/1109557.1109584.
2. M. Paterson, Y. Peres, M. Thorup, P. Winkler and U. Zwick, "Maximum
   overhang," *Amer. Math. Monthly* 116(9) (2009) 763–787.
   doi:10.4169/000298909X474855; arXiv:0707.0093.
3. A. Zha, Q. Zhuang and Q. Chang, "Exact Spinal Optima and Numerical Bounds
   for the Single-Root Maximum Overhang Problem," arXiv:2611.37113 (2026),
   not refereed. Data: https://github.com/CyouRyuu/Max_Overhang,
   doi:10.5281/zenodo.24576588.
4. S. Ainley, "Finely balanced," *Math. Gazette* 63 (1979) 272,
   doi:10.2307/3618049. This is the 4-block optimum (15 − 4√2)/8.
5. J. G. Coffin, Problem 3009, *Amer. Math. Monthly* 30 (1923) 76,
   doi:10.2307/2298490.
6. M. Gardner, "Mathematical Games," *Scientific American* 211(5) (November
   1964) 126–133, doi:10.1038/scientificamerican1164-126.
7. J. F. Hall, "Fun with stacking blocks," *Amer. J. Phys.* 73 (2005)
   1107–1116, doi:10.1119/1.2074007.
8. J. B. Phear, *Elementary Mechanics* (Macmillan, 1850); W. Walton, *A
   Collection of Problems in Illustration of the Principles of Theoretical
   Mechanics*, 2nd ed. (1855); G. M. Minchin, *A Treatise on Statics*, 6th ed.
   (Clarendon, 1907). These are books with no DOI, cited via reference 1.

Contributors are listed in `task.json`.
