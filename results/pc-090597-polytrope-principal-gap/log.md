# Work log: PC-90597, no principal-gap eigenvalue for the isotropic polytrope with k = 2

All times are UTC on 2026-12-23 (local date of the run: 2026-12-22, UTC−8). Times of the solver's
steps are taken from the session records of the two solver sessions (Claude Fable 5.2 in Claude
Code; redacted exports in `trace/`); times of the partner's and the auditor's files are file
modification times. Machine: macOS (arm64), shared with other jobs and heavily loaded during the
whole run, so wall times are not representative. Python 3.12 via `uv run`, python-flint 0.9.0.
Floating-point runs are marked "float" and are not part of the proof. The exploration scripts are
not included in this folder; their results are recorded here.

Roles. Solver: Claude Fable 5.2, two sessions. The first session was stopped by a usage limit of
the account at 05:37, after it had written the proof and the certificate program but before it
had written its log; the second session took over at 05:46, re-derived the proof, audited the
program and wrote the log of the first session from the files it found. Partner: a Gemini Helium
agent, used for an independent approach, two reviews and an independent recomputation. Auditor:
a Gemini 4 Neon agent, hostile referee of the finished result. Lead: the coordinating session that
assigned the problem, applied the auditor's changes and re-ran the programs.

## First solver session

### 04:35–04:45  Reading and plan

- 04:35  Read the proposal issue #4224 with the maintainer's comments, and the challenge #5148
  (upheld: the catalogue title is being brought in line with the accepted statement). The
  accepted task: for k = 2, no eigenvalue of L in the principal gap (0, 4π²/(sup T)²). Searched
  the platform issues for "PC-90597" and "PC-090597": only #4224 and #5148, no submission.
- 04:35  Read the section on this problem in an internal first-pass note written earlier by
  another AI agent. Disclosure: the note is mostly a summary of the problem page, and it names a
  route (a rigorous enclosure of the norm of the Birman–Schwinger kernel at the gap edge, pilot
  value 0.64, with an asymptotic expansion of the period near the corner). The solver had seen
  this before making its plan. The plan below does not follow that route.
- 04:36  Read the proof note of the earlier result of the same proposer on the neighbouring
  question (existence of a gap eigenvalue for small k), which is public:
  `results/vlasov-polytrope-oscillatory-modes` in github.com/yuema137/physics-commons-tasks
  (conventions, scaling, a validated steady-state program). Also read an unpublished note of the
  proposer's pilot on the damping side (the attempt at k = 1.3 that the problem statement
  describes as not closed).
- 04:45  Plan written, before contacting the partner. Idea: avoid the kernel. (1) Cauchy–Schwarz
  in velocity space at fixed radius with a weight Q; (2) on each orbit, Barta's inequality with a
  positive function U = w ψ(r), which gives Q = (−Ü − λU)/U; (3) the expression is affine in
  (E, L) for fixed ψ, so the criterion is local in r: C(r) = 4π ∫ |φ′| w² ψ/G dv ≤ 1; (4) at the
  gap edge the corner orbit forces ψ = ψ0 = sin(ω0 t)/w on the centre-crossing orbit; (5) ansatz
  ψ = ψ0 + (αδ + βL) r, an interpolation between the corner mode and Antonov's function. For
  k = 2 the density is a polynomial in the speed along that orbit, so everything is a polynomial
  system in orbit time. Fallbacks: a richer ψ; the Schur test on the kernel with rigorous period
  bounds; a rigorous partial result.
- 04:45  Message 1 to the partner: the issue links, and a request for its own approach before
  seeing the solver's.

### 04:45–05:03  Float exploration

- 04:45  Float: steady state, centre-crossing orbit and ψ0 for k = 2: R = 1.6346495996,
  M = 0.3240836284, T(E0, 0) = 8.3672446233, λ* = 0.5638905344.
- 04:46  Float: the unreduced criterion C(r) for two simple choices. With ψ = ψ0 alone the
  criterion fails at the centre (max C = 1.32); with a correction αδ·r it closes (α = 2: 0.898;
  α = 5: 0.827). A correction in L alone does not help the centre and, when large, makes G
  negative.
- 04:47  Float: closed-form one-dimensional bound C̄. First version with a slip in the plan (the
  term (L/r²)ψ0″ counted twice); corrected at 04:49 to G = δ·A(r) + L·B(r), the form of Lemma 5.
  Scan: α = 25 gives max C̄ = 0.7875 (at r → 0) and min A/r = 8.0427; A/r becomes negative for
  α ≥ 50. β = 1 gives min B/r = 0.3824; β = 0.3 and β = 2.5 give negative B/r. Chosen: α = 25,
  β = 1.
- 04:47  Float sanity test at k = 1, where an eigenvalue in the gap is known to exist: the
  criterion fails for every trial (C(0) > 1.29), as it must.
- 04:50–04:53  Float falsification test with a Ritz space built by the trial-function program of
  the earlier result: sup ⟨ℛf, f⟩/(‖𝒯f‖² − λ0‖f‖²) = 0.642, 0.643, 0.642 for three trial spaces.
  Below 0.7875, as required. (One of the Ritz runs was started with wrong arguments first and
  failed with a parsing error; rerun.)
- 04:52  Float: the identity −Ü − λ*U = w(δA + LB) tested on numerically integrated orbits,
  relative error at most about 1e-6.
- 05:00  The partner's `independent/APPROACH.md` read: a kernel route (Hilbert–Schmidt bulk,
  Parseval bound for high modes, a corner piece), float values ‖K‖_op = 0.641–0.644,
  ‖K‖_HS = 0.727–0.737, Schur bound 0.848–0.853. Agreement on R, M, T(E0, 0), λ0 to about 1e-7.
  Decision: follow the local route, which needs neither two-dimensional quadrature of the kernel
  nor derivative bounds of the period; keep the partner's numbers as a consistency check
  (0.64 < 0.74 < 0.7875 < 0.85 < 1, the required order).
- 05:00  Message 2 to the partner: the solver's plan and formulas, with the request to attack
  them.
- 05:02  Float prototype of the formulation in q = r² with the quadratures J, J2, J3 (§5 of
  `SOLUTION.md`). Reason: the direct formulas lose digits at the centre (at r = 0.001 the direct
  formula gave B/r = 38.2 instead of 34.67) and divide by w² at the outer end.

### 05:06–05:37  Certificate and write-up

- 05:06  Read in a local text copy of arXiv:2102.11672v2: Lemmas 5.1–5.2, Theorem 5.9 and the
  remark on the odd subspace; at 05:17–05:19 §4.1 (Definition 4.4, Lemma 4.5), the action-angle
  variables and the assumptions on the steady states.
- 05:07  First version of `cert/cert.py` (Arb, 256 bits): centre bounds, validated Taylor
  integration in orbit time, second pass for the quadratures, three zones.
- 05:08–05:12  Repairs until the first complete run: the positivity check of w tested the wrong
  component; a step of the second pass was rejected on the grid of the first pass (acceptance
  rule simplified, starting radius moved from 2^−14 to 2^−20); cell boundaries made exact doubles
  and the cells refined. 05:13: first complete run, CERTIFIED with A/r ≥ 8.04148,
  B/r ≥ 0.382082, C̄ ≤ 0.787595.
- 05:13  R and M overlap the enclosures of the validated program `steady.py` of the earlier
  result.
- 05:13  The partner's `independent/REVIEW-1.md` read: no error in constants, algebra, the Barta
  and domain argument or the spectral conclusion; independent float extrema min A/r = 8.0427,
  min B/r = 0.3824, max C̄ = 0.7875. Its requests and what was done: Barta's inequality through
  C_c^∞ and Fatou, null sets, Tonelli (Lemmas 1 and 2); the limit of T at the corner (§7 Step 1
  proves liminf T ≥ 2t1 directly); no division by w² near r = R and no 1/r⁴ cancellation near
  r = 0 (the quadratures and the mean-value formulas of Lemma 7); a larger β (not needed).
- 05:14–05:16  `cert/refcheck.py`: the enclosures against a 45-digit mpmath reference that uses
  the direct formulas. The first run showed mismatches because the reference used the midpoint of
  the time offset t(r0) instead of its series value; with the series value: 166 × 3 samples,
  0 mismatches.
- 05:17  Float: the same closed-form bound for other k (best over a grid of α, β): 1.48 at
  k = 1.3, 0.89 at k = 3/2, 0.80 at k = 7/4, 0.76 at k = 5/2; no admissible β found at k = 3.
  Nothing is claimed for these.
- 05:19–05:31  Command-line options; α, β as exact rationals; the second pass computes its own
  apocentre enclosure, which must overlap that of the first. Runs with (α, β) = (20, 1),
  (30, 3/4) and with other numerical parameters (order 20, r0 = 2^−16, zone 0.35): all certified.
- 05:35  `SOLUTION.md` written.
- 05:37  The session was stopped by a usage limit. An attempt of the lead to resume it at 05:41
  stopped at once for the same reason. No job was left running or half-finished.

## Second solver session (takeover)

### 05:46–05:57  Re-derivation and audit of the program

- 05:46  Read everything the first session had left, the issue #4224 with comments and the
  challenge #5148 again. Issue search for "PC-90597" and "PC-090597": only #4224 and #5148.
- 05:46–05:58  Line-by-line re-derivation of §2–§7 by hand, without relying on the first session:
  the constants of Lemma 1 against Definition 4.4 and (5.2) of the paper; Lemma 2; Lemma 3; the
  three integrals 8√2/15, 16√2/105, 32√2/105 and C2 = 64√2π/105, c_m = 32π²/105 in Lemma 5;
  (5.2)–(5.6) in Lemma 6; boundary terms and signs of the weights in Lemma 7. No error found. The
  four cited statements (Definition 4.4, Lemma 4.5, Lemma 5.2, Theorem 5.9) were read in the
  local copy of the paper; one wrong pointer was corrected ((1.18) → §2.1 and (2.2)).
- 05:48–05:50  Trace criterion of Moreno–Rioseco–Van Den Bosch: the partner's first note had 6.66
  where the problem statement quotes "about 7.9". Read Theorem 1.2(1) and (12) of arXiv:2305.05749:
  ρ_* carries the weight ω_r²/(ω_r² − ω_*²). Float, with the quadrature of the proposal's pilot:
  7.880 with the weight, 6.660 without. So 7.9 is the quantity of the theorem and 6.66 is the same
  integral without the weight; the difference is not a normalisation. Both exceed 1, so the
  criterion does not apply at k = 2. It is not used in the proof.
- 05:48–05:51  Line-by-line audit of the program: centre bounds, the a priori box of the Picard
  step, the Lagrange remainders (including that of J2, which uses the ranges of J and J3), the
  order of the derivative list in zone II, the hulls of zone III, and the coverage (zone I
  (0, r0], the cells of zone II tile [0, τ_e] exactly, zone III [τ_e, τ1)). One weak spot: the
  mean-value form of zone II took a missing derivative coefficient of a series as zero without
  asserting that the series is known to two terms. For python-flint 0.9.0 this is harmless
  (checked on examples: the operations used keep two terms, and a missing coefficient is an exact
  zero), but the program now asserts it. The output is unchanged, digit for digit.
- 05:50  Message 3 to the partner: notice of the takeover; requests to recompute the key
  enclosures with its own program, to read §5–§7 and the program adversarially, and to check the
  explanation of the trace-criterion numbers.
- 05:51–05:54  Negative tests: (α, β) = (1, 1) stops with C̄ ≥ 1.2777 in zone I; (25, 0) with
  B/r = −10.1389 in zone I; (200, 1/100) with B/r < 0. ((3, 1) passes, consistently with
  C̄(0) ≈ 0.971.) Reference test rerun: 166 × 3 samples, 0 mismatches. Identity test rerun
  (float): worst relative error 1.1e-6.
- Centre values by hand: χ(0) = ω0/2 = 0.375463225; χ_q(0) = 1.40204; χ_qq(0) = −2.535;
  A/r(0) = 1137.07. They agree with the enclosures of zone I.

### 05:57–06:10  The partner's second review

- 05:57  The partner's `independent/REVIEW-2.md` and `independent/recompute_indep.py` (file
  times 05:51 and 05:56): an Arb program written without the certificate program (own validated
  Taylor integrator of order 22, exact series of degree 16 at r = 0, the direct formulas instead
  of the quadratures). Its enclosures of t1, λ*, R, M overlap the certificate's; its values at
  r = 0 (A/r = 1137.069541797, B/r = 34.670915242, C̄ = 0.78753026924) lie in the enclosures of
  zone I; it proves A/r ≥ 7.609, B/r ≥ 5.6e-4, C̄ ≤ 0.7661 on 0.155 ≤ r ≤ 1.505; point enclosures
  from r = 2e-5 to R − r = 1.7e-4 agree. It withdrew the value B/r → 35.14 at r = 0 of its first
  review (a polynomial fit; exact 34.6709). No error found in §5–§7 or in the program; two
  suggestions (assert x < 1 before the sinc bound; assert that step lengths and nodes are exact
  doubles), both added, output unchanged. It agrees with the trace-criterion finding.
- 05:57  The solver reran the partner's program: the numbers are as reported. Limits of this
  check: the partner's rigorous cover is the middle range only; outside it there are point
  enclosures and the series at the centre. The last diagnostic block of the partner's program
  prints "overlap=False" three times; these lines compare the partner's series with the partner's
  direct formula and do not involve the certificate (see "Packaging" below for what they are).
- 05:59–06:09  Final run of the certificate with the final program: CERTIFIED, same enclosures;
  the three negative tests fail as expected.
- 06:10  Result reported to the lead: solved at the accepted scope; open doubts as listed in
  `SOLUTION.md` §9.

## 06:10–06:49  Independent audit (Gemini 4 Neon) and its changes

- Between 06:10 and 06:43 a third agent audited the proof and the materials as a hostile referee,
  with its own code (file times of its two programs: 06:32 and 06:39; report 06:43). Verdict:
  pass with changes, no fatal gap. From its report: the statement of Theorem 1 matches the
  accepted statement of #4224 after #5148; every load-bearing step of Lemmas 1–7 and of Theorem 1
  was re-derived; (F1)–(F4), §2.1 and (2.2) were compared with the TeX source of
  arXiv:2102.11672v2; the program was read line by line and rerun (same enclosures, 148 s wall
  time); a 35-digit mpmath solver in the radial variable with the direct formulas gives R and M
  inside the certified balls, T(E0, 0) and λ0 to 16 digits, the limits at r = 0 and r = R, and
  min A/r = 8.04271, min B/r = 0.382368, max C̄ = 0.787530 over more than 4500 points; an
  independent discretisation of the Birman–Schwinger operator gives ‖K_{λ0}‖ = 0.643980, and
  none of its trial functions violates the inequality.
- Its required changes, applied by the lead by 06:44:
  1. A side remark in the proof of Lemma 7(i), added by the second solver session, claimed that χ
     is real-analytic in q up to q = R². This is false at q = R² (m is not even in t1 − t; there
     is a term of order (t1 − t)⁹). The proof did not use the remark. Removed.
  2. The scaling paragraph of §1 cited §3.3 of the paper instead of §3.4 and referred to an
     external file. Now §3.4, with the explicit unitary map.
  3. The program asserted A/r > 0, B/r > 0, C̄ < 1 but not the constants of Proposition 8. Added:
     an assertion of the three constants for (α, β) = (25, 1); exactness of the last step length
     in the apocentre routine; exactness of the cell midpoints in zone II.
  4. `--python 3.12` in all commands; the run-time note; the materials link.
- 06:44  The lead reran the certificate with the changed program: CERTIFIED, same enclosures.

## 06:33 onwards  Packaging (a further Claude Fable 5.2 session)

- Checked that each required change is in the files. Re-derived the scaling statement of §1 by
  hand: y_κ(r) = κ y(κ^{5/4} r); f0,κ(x, v) = κ² f0,1(κ^{5/4}x, κ^{−1/2}v); Jacobian κ^{−9/4} and
  |φ′| ∝ κ give the factor κ^{13/8}; the characteristic equations give the time factor κ^{−7/4};
  the current of Vf is κ^{29/8} j_f(κ^{5/4}x), so ⟨ℛ_κVf, Vf⟩ = κ^{7/2}⟨ℛ_1f, f⟩. All exponents are
  as stated. Added to §1: R_κ = κ^{−5/4}R_1, M_κ = κ^{−1/4}M_1, E0 = κ·(−M_1/R_1), so every
  E0 < 0 occurs for exactly one κ (the auditor had asked for this sentence).
- Smaller changes from the auditor's list of minor points: the assertion that the half-width of a
  cell is exact (program; output unchanged); a sentence on real and complex Hilbert space in §7;
  the reference to Remark 5.3 in Lemma 1; the names `Bb`, `Cbar` used by the program (§6). Not
  done: the auditor's remarks on the wording of the centre bounds in §6 and of the regularity of
  ψ0 in §4 (the text there is correct as it stands).
- Sources: Straub's thesis is named in the problem statement but was not opened in either solver
  session; `SOLUTION.md` listed it as a source and now says that it was not opened.
- 06:47–06:51  Reruns in the working directory: reference test 166 × 3 samples, 0 mismatches;
  certificate CERTIFIED with the constants of Proposition 8 asserted; the three negative tests
  stop with an assertion error; the partner's program runs to the end with the numbers of
  REVIEW-2.
- 06:53  Found while regenerating the logs: with the new assertion of the constants of
  Proposition 8, the run with other numerical parameters (order 20, r0 = 2^−16, zone 0.35, cells
  twice as wide) stopped with an assertion error. Its enclosure of C̄ is 0.787793, below 1 but
  above the constant 0.78760, which is proved by the run with the default parameters. The
  assertion of the constants is now made only for the default numerical parameters; for other
  parameters the program prints that the constants are not asserted, and asserts A/r > 0,
  B/r > 0, C̄ < 1 as before. Not a defect of the proof; a documented command would have failed.
  All runs were repeated after this change (the runs listed above and those below).
- The three "overlap=False" lines of the partner's program: the series is evaluated at r = 1e-4,
  0.01, 0.02 and the direct formula at the nearest node of the integration grid (r = 0.00009971,
  0.00977041, 0.01982266, the radii of its spot checks). With χ ≈ χ(0) + χ_q(0) r² + χ_qq(0) r⁴/2
  the printed differences are what the difference of the radii gives. So the lines compare two
  different radii, as the partner said; they are a defect of that diagnostic and not a
  disagreement.
- All logs in `cert/logs/` and `independent/recompute_indep_output.txt` were produced by running
  the commands of `README.md` inside this folder, with the final program. In particular the logs
  for (α, β) = (20, 1), (30, 3/4) and for the other numerical parameters were regenerated; the
  earlier ones predated the added assertions.
- 06:51  Checked again: no solution issue for this problem on the platform.
- Relative to the working directory, this folder differs as follows: `rig/` is `cert/` and
  `partner/` is `independent/`; `cert/negtests.sh` takes an output directory, prints a summary
  line and returns an exit code; absolute local links in the partner's three notes are replaced
  by relative ones and one local path by the name of the paper; the float exploration scripts are
  left out; §10 and §11 of `SOLUTION.md` follow this layout.
- The session records of the two solver sessions were exported in redacted form to `trace/`.

## Summary of dead ends and limits

- ψ = ψ0 alone: the criterion fails at the centre (float, max C = 1.32).
- A correction in L alone: no gain at the centre.
- The partner's kernel route (Hilbert–Schmidt bulk, high-mode tail, corner piece): not pursued;
  its float numbers are consistent with the result.
- The trace criterion of Moreno–Rioseco–Van Den Bosch: 7.88 > 1 at k = 2, not applicable.
- Other k: float values only (0.89 at k = 3/2, failure at k = 1.3); nothing certified.
- Eigenvalues inside the essential spectrum or in higher gaps: not addressed.
