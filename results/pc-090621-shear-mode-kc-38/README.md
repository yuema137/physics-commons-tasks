# PC-90621: k_c ≤ 38 for the shear mode of the hard-sphere Boltzmann gas

Problem: Physics Commons PC-90621, "Where does the shear mode of a hard-sphere gas end? Rigorous
two-sided bounds on the critical wavenumber of the linearized Boltzmann operator"
(https://openrsi.foundation/openrsi-physics/commons/p/PC-090621/, proposal issue
https://github.com/OpenRSI-Foundation/physics-commons/issues/4227).

## Result

In the units of the problem (n = m = k_BT = 1, ν_0 = 4√(2π)), the operator B_38 = L − 38 i ξ_z
has no eigenvalue in (−ν_0, 0] with an eigenfunction in the shear sector S. Hence **k_c ≤ 38**
(k_c ℓ < 4.28 in mean free paths).

This is a partial result. **No milestone of the problem is met**: the success endpoint is
k_c ≤ 20 and the next milestone is k_c ≤ 13; 38 is above both. Nothing is proved about lower
bounds, about an enclosure of width 1, or about how the branch ends. What the result improves is
the rigorous upper bound stated on the problem page, k_c ≤ 10⁶ (from the review of the proposal;
the page estimates in floating point that the method behind it could reach a few hundred). With
the rigorous lower bound 23/20 of the page the enclosure is now 23/20 ≤ k_c ≤ 38. The numerical
value is about 11.9.

The proof is computer-assisted. `SOLUTION.md` (Sections 1–5) proves that K ≥ 0 on S, reduces the
absence of real eigenvalues to the operator inequality ‖w_s^{1/2} K w_s^{1/2}‖_S < 1 for all
s ∈ [0, ν_0), and reduces that, by a weighted Schur test on a grid in cylindrical coordinates, to
finitely many inequalities between explicitly bounded numbers (Proposition 11). The programs in
`schur/` verify them with outward-rounded IEEE-754 binary64 arithmetic and Arb ball arithmetic:
4,489 rows plus one exterior row for each of 31 intervals of s; the largest certified value is
θ = 0.954730 < 1.

## Verification

Requirements: `uv` (or Python 3.12 with numpy 2.5.5 and python-flint 0.9.0). From the root of
this folder:

```
cd schur
export OMP_NUM_THREADS=1
PY="uv run --python 3.12 --with python-flint==0.9.0,numpy==2.5.5 python"
$PY ivl.py                                     # self-test of the exp bounds against Arb
for p in 0 1 2; do $PY ktab.py d1 $p 3; done   # kernel tables tab_d1_{0,1,2}_3.npz
shasum -a 256 -c SHA256SUMS_tables.txt         # the tables are deterministic
$PY check.py d1 38 3 24                        # the inequalities; last line: RESULT ... CERTIFIED
```

Expected last line: `RESULT grid=d1 k=38: max theta = 0.9547  -> CERTIFIED (theta < 1)`. The full
expected output is `schur/check_d1_k38.log`; `check.py` rewrites `check_d1_k38.json` and
`cert_d1_k38.npz` (the vectors q, q_E and the weights of every s-interval).

**The three kernel tables are not in this folder** (67,213,650, 67,168,752 and 67,168,752
bytes). `check.py` needs them, so `ktab.py` must be run first. Each part took 10 to 20 minutes on
one core of a loaded machine; the three parts are independent and can run in parallel. Memory is
of the order of 1 GB per process (estimated from the array sizes, not measured). `check.py` takes
5 to 15 minutes. Their SHA-256 values are in `schur/SHA256SUMS_tables.txt`; in our runs
regenerating a table reproduced the file bit for bit.

Optional floating-point cross-checks (need scipy; not part of the proof), from `schur/`:

```
uv run --python 3.12 --with numpy,scipy python verify1.py d1 38                        # needs cert_d1_k38.npz only
uv run --python 3.12 --with numpy,scipy python verify2.py d1 3 400 cert_d1_k38.npz     # needs the tables
uv run --python 3.12 --with numpy,scipy python ../independent/audit_pc090621_cert.py        # needs the tables
uv run --python 3.12 --with numpy,scipy python ../independent/reaudit_pc090621_d1_k38.py   # needs the tables; see the note below
```

and `shasum -a 256 -c SHA256SUMS` from the root for file integrity.

Tested on macOS 26.2 (arm64), Python 3.12, numpy 2.5.5, python-flint 0.9.0. All commands above were run
from a copy of this folder to which the three tables had been added: `check.py` reproduced
`check_d1_k38.log` (apart from the timing line) and `cert_d1_k38.npz`; the two `verify` scripts reproduced
their logs; `audit_pc090621_cert.py` ran to the end without a failure; `reaudit_pc090621_d1_k38.py` stops
at its last comparison, as explained under "Independent checks".

## Contents

- `SOLUTION.md`: statement, full proof (Sections 1–5), the arithmetic model (Section 6), the
  certified run (Section 7), what is and is not established, including the two defects found and
  fixed (Section 8), reproduction (Section 9).
- `schur/ivl.py`, `grids.py`, `ktab.py`, `weights.py`, `check.py`: the certificate programs
  (about 400 lines).
- `schur/check_d1_k38.log`, `check_d1_k38.json`, `cert_d1_k38.npz`: output of the certified run.
  `schur/ktab_d1_{0,1,2}.log`: progress output of the table generation.
- `schur/SHA256SUMS_tables.txt`, `schur/TABLE_SIZES.txt`: hashes and sizes of the kernel tables.
- `schur/verify1.py`, `verify2.py` and their logs: the solver's floating-point cross-checks
  (own quadrature; they share no code with the certificate programs). `verify2_d1_oldtable.log`
  shows the two violations in the withdrawn tables (see below); `verify2_d1_k38.log` is the same
  test on the final tables.
- `schur/exploratory/explore_e1_k30_oldtables.log`: an exploratory run on a finer grid with
  tables made before the bug fix. It is not a certificate and nothing is claimed from it.
- `independent/`: files written by a second AI agent (Gemini Helium). See below.
- `log.md`: timestamped work log (how the result was found, dead ends, the exchanges with the
  second agent, the audit).
- `trace/`: redacted exports of the solver's two session records and a note on the redaction.
- `SHA256SUMS`: SHA-256 of every other file.

## What is established

B_38 has no eigenvalue in (−ν_0, 0] in S, hence k_c ≤ 38 for the definition of k_c on the
problem page, by the written proof together with the verified inequalities. Along the way:
K_2 ≥ 0 on L²(ℝ³) and −K_1 ≥ 0 on S for the hard-sphere kernels.

## What is not established

- k_c ≤ 20 and k_c ≤ 13 (the milestones of the problem), any lower bound, the enclosure of
  width 1, how the branch ends.
- Absence of real eigenvalues for every k > 38. The proof is at the single wavenumber k = 38,
  which suffices for the definition of k_c on the page (a real branch on [0, κ) with κ > 38
  would have to pass k = 38).
- There is no formal verification, and no human expert has checked the proof. The computation
  rests on: IEEE-754 binary64 semantics of numpy's elementwise +, −, ×, ÷, sqrt, floor,
  comparisons and `nextafter`; Arb (python-flint) for transcendental constants; an a-priori
  rounding bound for the final sums of nonnegative terms; about 400 lines of Python.
- Why this route does not reach 20 (floating point, not a proof): the criterion itself holds
  down to k ≈ 17.6–18.2 (norm 0.90–0.93 at k = 20), but the Schur test with first-order box
  bounds loses a factor of about 1.7 at cell size 0.1 and improves only linearly with the cell
  size. A grid with cell size 0.05 gave θ ≈ 0.92 at k = 30 in an exploratory run on pre-fix
  tables; we expect, but have not shown, that it certifies k_c ≤ 30.

## Two defects that were found and fixed

1. A wrap-around bug invalidated the first certificates. For the pair of boxes that both touch
   the origin, the routine bounding exp(−t) was called with t = −5·10⁻³²⁴ (a lower bound of 0
   rounded down); the table index became −1 and Python wrapped it to the last entry, exp(−740).
   Two entries of every kernel table were about 10⁻³²¹ instead of about 0.2. The second agent
   found this in its audit (`independent/REPLY2.md`); the solver's sampler reproduces it
   (`schur/verify2_d1_oldtable.log`). Fix: the argument is clamped at 0 at the call site and the
   routine raises an exception on any negative argument. All tables were regenerated; the
   certificates computed from the old tables (k = 38, 40, 50, 60, 100) were withdrawn and are not
   in this folder. The certified θ at k = 38 changed by less than 3·10⁻⁴.
2. In `check.py` a lower bound d_i of a distance was −5·10⁻³²⁴ instead of 0 on the 133 boxes at
   the outer boundary of the grid (found by the hostile audit). On this grid the other branch of
   a minimum is smaller on all of them, so no number changed; d_i is now clamped and `check.py`
   was rerun, with output identical bit for bit.

## Independent checks (`independent/`)

The files in `independent/` were written by the second agent. They are unchanged except that
absolute local paths and links to local files were replaced by relative names (in the two
scripts the folder of the certificate is now `../schur` relative to the script), and the three
replies were renamed `REPLY1.md`–`REPLY3.md`. Line numbers in them refer to the versions of
`SOLUTION.md` and of the programs at the time of each reply.

- `REPLY1.md`: criticism of the solver's plan. It confirms K_2 ≥ 0 and −K_1 ≥ 0 on S, and finds
  a real gap in the first form of the criterion (w_s is not monotone in s, so s → ν_0 alone does
  not cover [0, ν_0)); the proof now subdivides in s. Its own floating-point norms.
- `REPLY2.md`, `audit_pc090621_cert.py`: audit of Lemmas 4–10 and Proposition 11 (sound) and
  recomputation of sample entries; finds defect 1 above.
- `REPLY3.md`, `reaudit_pc090621_d1_k38.py`: audit of the regenerated certificate: hashes and
  file times, completeness of the fix, the two formerly wrong entries, a full scan of the 40.3
  million table entries, 3,224 sampled entries (worst ratio 0.848, no violation), and the
  inequalities (I) for all 4,489 boxes and (II) rebuilt with its own code for three s-intervals
  (θ reproduced to 2·10⁻⁹). Verdict: established.
  Note on running the script as shipped: its parts (2), (3) and the interior rows of part (4) run
  and pass. For the exterior row it selects the core cells by a plain floating-point comparison
  and so leaves out the cells whose inner corner lies exactly at |η| = 5, which `check.py`
  includes (both choices are admissible in Proposition 11). With its own choice it obtains 0.7004
  for the first s-interval, where `check.py` certifies 0.6970, and its final comparison
  "independent value ≤ certified value" then stops the script with an assertion error. Both
  numbers are valid upper bounds below 1. The matching values quoted in `REPLY3.md` were obtained
  with the core set of `check.py`; the script in this folder does not contain that variant. `REPLY3.md` refers to the hash file of that
  time, which listed `check.py` before the change of defect 2; the tables and the other four
  programs are unchanged since.

A third AI agent (Gemini 4 Neon) then audited the finished proof and materials as a hostile
referee, with its own code. Verdict: pass with changes, no fatal gap; all required changes were
applied (see `log.md`). According to its report it re-derived Lemmas 1–10 and Proposition 11;
regenerated one of the three tables bit for bit; sampled 3,200 kernel entries (largest ratio of
sample to bound 0.859) and 350 weight cells (0.9997) without a violation; checked all 47,361
entries of the exp table in 120-bit Arb; recomputed all 31 × 4,489 rows and rechecked the worst
interior and exterior rows in pure 100-bit Arb arithmetic (0.9547296823 and 0.9547120169, both
below 1 without the rounding allowance); and built an independent Galerkin discretisation (not
part of the proof), in which the gap is 6.9688, the viscosity 0.08957, a real shear eigenvalue
exists at k = 5, 11, 11.8 and none at k = 12, 13, 38, and the norm of the criterion at s → ν_0
is 0.5257 at k = 38 and 0.9025 at k = 20. Its report and code are not part of this folder.

## Sources

Opened and read:

- The problem page and the proposal issue #4227 with its comments (links at the top), and the
  materials of the proposal at commit `979bbb1632f0fd6fbe11e7b39a381a7f9bafeb48` of
  https://github.com/yuema137/physics-commons-tasks (`problems/hard-sphere-shear-kc`).
- An internal first-pass note on this problem written by the second agent before the run (not
  public; literature pointers and its own route, which was not used; see `log.md`).

Not opened; cited from memory for one standard fact each, or quoted from the problem page:

- The hard-sphere kernels k_1, k_2 (Grad's form) are derived from scratch in `SOLUTION.md`
  (Lemma 1); no reference is used for them.
- The papers listed on the problem page (Baranger–Mouhot 2005, Mouhot 2006, Santos 2009, and a
  Zenodo preprint) were not opened and are not used.
