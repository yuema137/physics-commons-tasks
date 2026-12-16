# Literature, baselines and what is open

Literature checked 2026-12-15/16. The primary sources were read from their arXiv
LaTeX sources, retrieved 2026-12-15:

* https://arxiv.org/e-print/0710.2357, sha256
  e9231e3930104fab6c58cf8487817dfb9e3d7bde5038b133514fb0df006135b9;
* https://arxiv.org/e-print/0707.0093, sha256
  2138140f77d644f2b813e0b3c545cb1e8a6ed51cb9f8831fe6d5e18c581bbe96.

Their vector figure PDFs are the data for the reconstructions.

## Primary model and baselines (peer reviewed)

**M. Paterson and U. Zwick, *Overhang*, Amer. Math. Monthly 116 (2009) 19-44.**
arXiv:0710.2357 (author version used here; the figure PDFs in its source are
the data for the reconstructions). Section, theorem and figure numbers below
follow the arXiv version; the journal numbering was not checked.

* Sec. 2 defines the model used by this task: blocks [x, x+1] × [y, y+h] with
  y an integer multiple of h, so h does not matter. The table is the quadrant
  x, y <= 0. "Rests on" means |x1 - x2| < 1 with adjacent levels, and a level-0
  block rests on the table iff x < 0. Forces are frictionless, vertical and
  pushing only. They can be replaced by two resultants at the endpoints of the
  contact interval. A stack is balanced iff a balancing set of forces exists
  (Definition 2.1). Theorem 2.2 shows that this is LP feasibility with at most
  4n variables. Only blocks resting on each other exchange forces; side
  contacts carry none. The overhang is 1 + max x_i. Loaded stacks with point
  weights are a separate notion, D*(w) >= D(w).
* Figs. 3-5 give stacks they describe as optimal for n = 2..19, 20 and 30. The
  figure labels print the overhangs to 5 decimals: n=20 2.32014, n=30 2.70909.
  The text says: "For all n <= 30, we have searched exhaustively through all
  combinatorially distinct arrangements of n blocks and found optimal
  displacements numerically ... we have no formal optimality proofs, as
  numerical techniques were used." The combinatorial structure includes which
  blocks rest on the table (Sec. 5). Stacks are spinal for n <= 19 and not
  spinal from n = 20. All 20 figure stacks have a single block on the table.
* Sec. 4, Theorem 4.3: the parabolic d-stack, with d(d-1)(2d-1)/3 + 1 blocks
  and overhang d/2, is balanced. This gives D(n) >= (3n/16)^(1/3) - 1/4
  (Theorem 4.4).
* Sec. 5, Fig. 20: a balanced 95-block symmetric brick-wall stack ("vase")
  with overhang 4. Loaded symmetric brick-wall stacks with overhang 10 and 50
  have weights about 1151.76 and 115,467. An asymmetric loaded stack ("oil
  lamp") with overhang 10 has weight about 1128.84. Fig. 6 has loaded stacks
  of weight 40-100; weight 100 gives overhang 4.23897 (text of Sec. 3). The
  limiting vase and oil-lamp curves are open.
* Sec. 6 (open problems): the best constant c with overhang (c - o(1)) n^(1/3),
  the limiting shapes, Conjecture 2.7 D(n) = D*(n) - o(1), and stability
  variants.

**M. Paterson, Y. Peres, M. Thorup, P. Winkler and U. Zwick, *Maximum overhang*,
Amer. Math. Monthly 116 (2009) 763-787.** arXiv:0707.0093.

* Upper bound: overhang at most 6 n^(1/3) for n blocks, also for loaded stacks
  of total weight n. The bound can be tightened to about 4.5 n^(1/3).
* "Determining a constant c such that the maximum overhang achievable using n
  blocks is asymptotically c n^(1/3) is a challenging open problem." The
  oil-lamp figure is again a loaded stack (921 blocks, weight 1112.84,
  overhang 10, read from the figure source). Numerical evidence suggests
  about 1.02 n^(1/3) may be achievable for large n.
* The concluding section notes that the bounds stay valid for different block
  heights. In the frictionless 2D case horizontal forces cannot arise even
  with tilted blocks. This supports ignoring side contacts.

Older closed forms cited by Paterson-Zwick: D(2) = 3/4, D(3) = 1, and
D(4) = (15 - 4√2)/8 ≈ 1.16789 (Ainley, Math. Gazette 63 (1979) 272).

## Recent, not peer reviewed (context only, not a baseline)

**A. Zha, Q. Zhuang, Q. Chang, *Exact Spinal Optima and Numerical Bounds for the
Single-Root Maximum Overhang Problem*, arXiv:2611.37113 (27 Nov 2026).**
Code and data: https://github.com/CyouRyuu/Max_Overhang (main branch, v1.0.6).
Zenodo version DOI 10.5281/zenodo.24576588, concept DOI 10.5281/zenodo.24518950.
The repository is CC BY 4.0 for data.

* The paper covers single-root stacks only. It proves that spinal stacks attain
  the loaded-spine bound for N in {4, 6, 8, ..., 19}. It gives closed forms for
  N = 5 and 7. Solver closures give numerical certificates for N = 5..16, with
  relative gap < 7.8e-6. The authors say these do not amount to a proof.
* Open questions they list include whether multi-root stacks can beat
  single-root ones at finite N, certification for N >= 17, and 3D or friction.
* We parsed the repository file `data/rational_stacks.json` (N = 4..16; main
  branch archive, sha256 of the zip
  13c9e07926702c0ed7f43084f6e6f5bbd3bf14834baf21f3ef920f146c2c1299) as data
  only, without running any of its code. Converted copies are in
  `reconstruction/zha/`. All 13 stacks pass our verifier with exactly their stated
  overhangs. Their exact spinal optima agree with the P-Z printed values under
  5-decimal rounding. Example: N=10 is 1.787125862, printed as 1.78713. This
  confirms that P-Z labels are rounded, with trailing zeros dropped
  (1.4367 = 1.43670).

**S. Gmeiner, A. S. Schulz, *Block Stacking, Airplane Refueling, and Robust
Appointment Scheduling*, arXiv:2602.11366 (Feb 2026).** This work uses blocks
of different widths and masses. It proves NP-hardness and gives approximation
schemes. The model is different, so it is context only.

A quick web search (2026-12-15) found no peer-reviewed improvement on the
Paterson-Zwick constructions for identical unloaded blocks. It also found no
optimality proof for any n >= 5 in the general multi-root model. This is a
search note, not a complete survey.

## Proven versus open, for this task

| Statement | Status |
| --- | --- |
| D(n) = Θ(n^(1/3)); (3n/16)^(1/3) - 1/4 <= D(n) <= 6 n^(1/3) | proven (P-Z 2009; PPTWZ 2009) |
| D(2)=3/4, D(3)=1, D(4)=(15-4√2)/8 | stated by P-Z; small cases |
| P-Z stacks for 5 <= n <= 30 optimal | numerical, no proof |
| Single-root spinal optima, n = 4..19 | proven (Zha et al., unrefereed; closed forms at the exceptions N = 5, 7); single-root global optimality N = 5..16 by solver closure only |
| Multi-root better than single-root at some finite n? | open (Zha et al.) |
| Best constant c, limiting vase/oil-lamp shapes | open (P-Z; PPTWZ) |
| D(n) - D*(n) -> 0 | conjecture (P-Z Conj. 2.7) |

## Baselines used by the checker

Baselines come only from existing work. Each is a published unloaded stack,
reconstructed as an exact rational stack and verified (see `verification.md`):

* P-Z n = 2..20 and 30 (figures). n = 2 and 3 are exact. The others are
  re-optimised from the figure coordinates, rounded to denominator 10^12, and
  lie inside the printed rounding intervals.
* P-Z 95-block vase, with exactly half-integer positions.
* P-Z parabolic d-stacks for d = 2..11 (n <= 771).

Internal pilot entries (type `internal_pilot`, labelled "Internal (not a
published record)", policy of 2026-12-16):

* n = 100: 2068661857493/500000000000 = 4.137323714986, from random
  spare-block placement on the vase, followed by sequential-LP polishing with
  a force margin.
* d18 wall, entered with n = 904: 74470489111/8000000000 = 9.308811138875,
  from greedy row narrowing of the P-Z parabolic wall at d = 18, followed by
  sequential-LP polishing with every contact force >= 10^-9.

Details are in `pilot-searches.md`.

The binding threshold at each scored n is the stronger of published and
internal:

| n | binding threshold |
| --- | --- |
| 20 | pz2009-n20 (> 2.320145) |
| 30 | pz2009-n30 (> 2.709095) |
| 100 | internal-pilot-n100 (overhang ≥ I + 10^-6 = 4.137324714986) |
| 1000 | internal-pilot-d18 (overhang ≥ I + 10^-6 = 9.308812138875) |

The published vase (4) and parabolic-11 (11/2) are reported alongside. Pilot
details are in `pilot-searches.md`.

Context from existing work for n = 100 and 1000:

* Paterson-Zwick (Sec. 5) state that parabolic stacks are "far from being
  optimal brick-wall stacks".
* Loaded stacks use point weights, which are not allowed here. They reach
  4.23897 at total weight 100, and about 10 at total weight about 1130 to 1150
  (P-Z: 1128.84 asymmetric, 1151.76 symmetric; PPTWZ oil lamp: 1112.84).
* The upper bound is 6 n^(1/3), about 60 at n = 1000.

These baselines are therefore far from what is believed achievable.

At n = 20 and 30 a win must strictly exceed the upper end of the printed
rounding interval: 2.320145 and 2.709095. Reproducing the printed value gives
`null`.
