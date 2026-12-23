# Work log: PC-90621, k_c ≤ 38

All times are UTC on 2026-12-23 (local date of the run: 2026-12-22, UTC−8). Times of the first
session are taken from file modification times and from its own notes; times of the second
session from its session record. Machine: macOS (arm64), shared with other jobs and heavily
loaded; Python 3.12 via `uv run`. Floating-point runs are marked "float" and are not part of the
proof. Exploration scripts are not included in this folder; their results are recorded here.

Roles. Solver: Claude Fable 5.2 in Claude Code, two sessions (the first was stopped by a usage
limit of the account; the second took over from the files). Second agent: a Gemini Helium agent,
used for criticism of the plan, independent recomputation and two audits of the certificate.
Auditor: a Gemini 4 Neon agent (hostile audit of the finished proof). Lead: the coordinating
session that assigned the problem.

## Session 1 (02:32–05:41)

### 02:32–02:39  Reading and plan
- Read the proposal issue #4227 with its comments and the materials at commit `979bbb1`. Searched
  the platform issues: no submission for this problem.
- Plan. Eigen-equation in the sector S: (ν − s + i k ξ_z) h = K h. Idea: turn the family of
  non-normal problems into self-adjoint operator inequalities. First form (criterion A): multiply
  by a phase e^{−iα(ξ)} and take real parts. Disclosure: while looking for the literature part of
  the second agent's first-pass note, the solver saw the headline of that agent's route
  (Birman–Schwinger operator K(ν − s + ikξ_z)^{-1}, L² norm, low-rank split); the plan above is
  different.

### 02:39–03:13  Float exploration (pseudo-spectral model of S: radial Gauss panels × Legendre l)
- Validation: K ψ_0 = ν ψ_0 up to discretisation error, gap ≈ 6.95, viscosity ≈ 0.090, K ≥ 0 on S
  numerically.
- Criterion A fails at k = 20 (top eigenvalue 1.17). Dead end.
- Criterion B: pair the equation with K h. It needs K ≥ 0 on S, which was then proved (K_2 ≥ 0 on
  L², −K_1 ≥ 0 on S; Lemmas 2 and 3). Statement: no eigenvalue −s if ‖w_s^{1/2} K w_s^{1/2}‖ < 1 on
  S, w_s = a/(a² + k²ξ_z²), a = ν − s. Float value at k = 20, s → ν_0: 0.91; fails below k ≈ 18.
- Criterion B+ (uses the block structure in the parity of ξ_z): 0.75 at k = 20, 0.95 at k = 14; an
  exact version reaches 1.000 at k = 12, consistent with the numerical k_c ≈ 11.9. No certificate
  was obtained for B+ (see below).

### 03:05  First exchange with the second agent (`independent/REPLY1.md`)
- The solver sent its plan and the three claims (K_2 ≥ 0, −K_1 ≥ 0 on S, criterion B) for attack.
- Reply: claims 1 and 2 sound; in claim 3 a real gap: w_s is not monotone in s pointwise, so
  checking s → ν_0 alone does not cover [0, ν_0). Accepted: the proof subdivides [0, ν_0) and uses
  the envelope of w_s on each piece (Lemma 7). Its own numbers: norm 0.9307 at k = 20 (margin 7 %,
  less than the solver had estimated), 0.669 at k = 30, crossing 1 near k = 18.2. It conceded its
  own non-normal route for k = 20.

### 03:32–04:35  Attempts to certify B+ at k = 20 (no certificate)
- Idea: λ_max(D)⁴ ≤ tr(D⁴) for the compact self-adjoint D; then a route with discontinuous P1
  elements in r, a Schur test for the kernel errors and a finite matrix (Woodbury).
- Float simulation of that route with modelled errors: margin 0.09–0.14 at k = 20.
- Rigorous enclosures of the scaled radial kernels over boxes (Arb): point values are cheap, but
  box enclosures of the derivatives came out 4–10 times wider than the true variation, and
  failed for boxes of width ≥ h/2; usable enclosures would have cost many CPU hours per l. Several
  variants tried (direct ball evaluation, jets, a matched two-scale form, a partition
  1 = ρ² + (1 − ρ²)). Abandoned for this run.

### 04:35–05:41  Route change: criterion B by a weighted Schur test (the route of `SOLUTION.md`)
- Float study on a 40 × 48 grid in cylindrical coordinates: the m = 1 kernel is almost
  nonnegative, so a Schur test with the right weight loses nothing in principle (Perron value
  0.914 at k = 20). With weight q = 1: 1.15 at k = 20, 0.82 at k = 30, 0.27 at k = 100.
- Rigorous implementation (`schur/ivl.py`, `ktab.py`, `weights.py`, `check.py`).
- First certified-looking runs: grid c1 (h = 0.2): θ = 1.10 at k = 100, fails. Grid c2 (h = 0.1
  core): 1.19 with one s-envelope; after subdividing in s and a proper power iteration for q:
  0.840 at k = 100. Grid d1: 0.680 at k = 60, 0.793 at k = 50, 0.915 at k = 40, 0.955 at k = 38.
  **All of these used tables with the bug described below and were later withdrawn.**
- `SOLUTION.md` Sections 1–6 written. A finer grid (e1) was started. The session was stopped by
  the usage limit at about 05:41.

## Session 2 (05:46–)

### 05:46–05:58  Takeover and own checks
- Read all files and the code line by line; re-derived the lemmas.
- Own float checks with separate code (`schur/verify1.py`, `verify2.py`): K^(1) f_0 = ν f_0 at ten
  points (ratio 1.000000; 1.00004 at one far point); true value of the Schur functional for the
  stored q at k = 38: 0.002–0.56 at the sample points, below the certified 0.955; weights: 60
  cells, worst ratio 0.9998.
- Sent the certificate to the second agent for an adversarial audit (the first session had
  announced this request but had not sent it).

### 05:58  The bug (`independent/REPLY2.md`)
- The second agent found that two entries of the kernel table were about 10⁻³²¹ instead of about
  0.2: for the pair of boxes that both touch the origin, `exp_neg` was called with −5·10⁻³²⁴ (a
  rounded-down zero), the table index became −1 and wrapped around to exp(−740). The solver's own
  sampler reproduces exactly these two violations among 400 sampled pairs
  (`schur/verify2_d1_oldtable.log`).
- Everything else in its audit passed: Lemmas 4–10 and Proposition 11, normalisation, true Schur
  ratios 0.09–0.63, weights, norm 0.547 at k = 38 (float).
- Fix: clamp at the call site in `ktab.py`; `exp_neg` raises an exception on a negative argument.
  All tables and certificates made before the fix were withdrawn.

### 05:59–06:24  Why the bound cannot be pushed to 20 by this route (float)
- The loss factor of about 1.7 between the certified θ and the true value is not due to the
  azimuth resolution (44 → 704 cells: bound 2.99 → 2.76 against a true supremum 2.04 for one box
  pair) but to the first-order box bound. An integrated-by-parts representation of the kernel is
  worse. Removing the dependency between |ξ − η| and |ξ|² − |η|² in the exponent gains 0–10 %.
  Conclusion: the route improves only linearly in the cell size.
- 06:24  Lead: stop chasing 20, bank the best bound.

### 06:33–07:09  Regeneration and second audit of the certificate
- d1 tables regenerated with the fixed code (finished 06:41, 06:50, 07:01); `check.py d1 38 3 24`:
  max θ = 0.9547 (07:07). Own sampler on the new tables: 400 pairs, worst ratio 0.912, no
  violation (`schur/verify2_d1_k38.log`).
- Exploratory, NOT a certificate: grid e1 (h = 0.05 core) at k = 30 with tables made before the
  fix: max θ = 0.916 (`schur/exploratory/explore_e1_k30_oldtables.log`). Regenerating e1 would
  have taken about two more CPU hours and was stopped.
- Second agent's re-audit (`independent/REPLY3.md`): hashes and file times consistent; fix
  complete; the two formerly wrong entries valid; full scan of 40.3 million entries clean; 3,224
  sampled pairs, worst ratio 0.848; inequalities (I) for all 4,489 boxes and (II) rebuilt with
  its own code for three s-intervals, θ reproduced to 2·10⁻⁹. Verdict: yes.

### 07:10–07:33  Hostile audit (Gemini 4 Neon; its report is not part of this folder)
- Verdict: pass with changes, no fatal gap. Required: (1) Lemma 3: for complex g the
  intermediate identity must read ½(|ĝ(p)|² + |ĝ(−p)|²); (2) `check.py`: the distance d_i was
  −5·10⁻³²⁴ instead of 0 on the 133 boxes at the outer boundary (harmless on this grid, where the
  other branch of the minimum is smaller on all of them), clamp it and add assertions; (3) state
  R ≥ √2 and the exact definition of the core cells in Proposition 11; state the no-underflow
  condition of the rounding bound; (4) remove references to internal files; update the
  float values quoted for comparison.

### 07:33–  Changes after the audit, packaging
- All four applied. Only `check.py` changed among the programs; `ivl.py`, `ktab.py`, `grids.py`,
  `weights.py` are byte-identical to the versions that produced the tables. `check.py` rerun:
  the printed output and every array of `cert_d1_k38.npz` are identical to the previous run.
- Not applied: the auditor's optional hygiene remarks on `ivl.py` and `ktab.py` (directed
  conversion of Arb balls, two extra assertions), because changing these files would have
  required regenerating the tables; the auditor checked that none of them affects this
  certificate.
