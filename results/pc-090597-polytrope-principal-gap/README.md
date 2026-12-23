# PC-90597: no principal-gap eigenvalue for the isotropic polytrope with k = 2

Problem: Physics Commons PC-90597, "No slow undamped radial mode: absence of principal-gap
eigenvalues for the isotropic polytrope with k = 2"
(https://openrsi.foundation/openrsi-physics/commons/p/PC-090597/, proposal issue
https://github.com/OpenRSI-Foundation/physics-commons/issues/4224; the scope was confirmed in the
upheld challenge https://github.com/OpenRSI-Foundation/physics-commons/issues/5148).

## Result

Model and operator as in the accepted statement: G = 1, f0 = (E0 − E)_+^k with k = 2, the radial
linearized Vlasov–Poisson operator L = −𝒯² − ℛ of Hadžić–Rein–Straub on spherically symmetric
functions odd in v, in H = L²({f0 > 0}, dx dv/|φ′(E)|).

**Theorem (k = 2, every E0 < 0).**
1. The supremum of the radial period T(E, L) over D0 is the period T(E0, 0) of the centre-crossing
   orbit with E = E0, L = 0. It is not attained in D0. Hence λ0 := 4π²/(sup T)² = 4π²/T(E0, 0)².
2. For every f in the domain of L: ⟨ℛf, f⟩ ≤ 0.7876 (‖𝒯f‖² − λ0‖f‖²), hence ⟨Lf, f⟩ ≥ λ0‖f‖².
3. σ(L) ⊂ [λ0, ∞), and every eigenvalue of L is strictly larger than λ0. So **L has no eigenvalue
   in the principal gap (0, λ0)**, λ0 itself is not an eigenvalue, and inf σ(L) = λ0.

In the normalisation y(0) = 1 (y = E0 − U0): T(E0, 0) ∈ 8.3672446232839333 ± 3.0e-17,
λ0 ∈ 0.56389053437495803 ± 6.5e-18, R ∈ 1.6346495996464502873 ± 7.2e-20,
M ∈ 0.32408362842375937016 ± 4.6e-21.

This is the task of the problem (milestone 1). The proof is computer-assisted. `SOLUTION.md`
(§1–§5, §7) reduces the theorem to three inequalities for functions of one variable on (0, R):
A(r)/r > 0, B(r)/r ≥ 0 and C̄(r) < 1. `cert/cert.py` proves them in Arb ball arithmetic
(python-flint 0.9.0, 256 bits): A/r ≥ 8.0414, B/r ≥ 0.38208, C̄ ≤ 0.78760 on all of (0, R),
including both ends. No floating-point number enters a bound; floats are used to choose step
sizes and to print.

## Verification (one command)

From the root of this folder:

```
cd cert
uv run --no-project --python 3.12 --with python-flint==0.9.0 python -I cert.py --alpha 25 --beta 1
```

Requirements: `uv` (it fetches Python 3.12 and the python-flint 0.9.0 wheel from PyPI); nothing
else. CPU time 10 to 20 seconds on one core; the wall time was between 35 seconds and 3 minutes on
the shared, heavily loaded machine used here. The program exits with code 0 and its last six
lines are (the time varies)

```
RESULT: for all 0 < r < R:
  A(r)/r   >= [8.04148562325 +/- 3.34e-12]   ( zone II r~1.200230 )
  Bb(r)/r  >= [0.382082147589 +/- 8.29e-14]   ( zone II r~0.907695 )
  Cbar(r)  <= [0.787594985227 +/- 2.97e-13]   ( zone II r~0.000023 )
Proposition 8 constants asserted: A/r > 8.0414, Bb/r > 0.38208, Cbar < 0.78760
CERTIFIED: A > 0, Bb > 0, sup Cbar < 1.   total time 34.5s
```

If an inequality cannot be certified the program stops with an `AssertionError`. The full
expected output is `cert/logs/cert_a25_b1.log` (identical except for the three "time" fields).
`Bb` and `Cbar` are the program's names for B and C̄.

Tested on macOS 26.2 (arm64) with uv 0.12.5, Python 3.12 and python-flint 0.9.0. No other platform
and no other version of python-flint was tried.

Further commands, all from the root of this folder:

```
cd cert
U="uv run --no-project --python 3.12 --with python-flint==0.9.0"
$U python -I cert.py --alpha 20 --beta 1                  # other trial parameters; last line "CERTIFIED: ..."
$U python -I cert.py --alpha 30 --beta 3/4                # the same
$U python -I cert.py --order 20 --r0exp 16 --zone 0.35 --subrel 0.01
                                                          # other numerical parameters; "CERTIFIED: ..."
                                                          # (wider enclosures: Cbar <= 0.78780, so the
                                                          # constants of Proposition 8 are not asserted)
$U --with mpmath python -I refcheck.py                    # enclosures against a 45-digit reference;
                                                          # last line "samples checked: 166 x 3 quantities,
                                                          # mismatches: 0, ..."; about 1.5 minutes
cd ..
bash cert/negtests.sh                                     # (25, 1) certified, three parameter pairs must
                                                          # fail; last line "NEGATIVE TESTS OK"; 2 to 5 minutes
$U python -I independent/recompute_indep.py               # partner's independent Arb program; last line
                                                          # "[ ...s] DONE."; about 1 minute
shasum -a 256 -c SHA256SUMS                               # file integrity
```

Expected outputs: `cert/logs/` and `independent/recompute_indep_output.txt`. `refcheck.py` and
`negtests.sh` are not part of the proof.

## Contents

- `SOLUTION.md`: statement, cited facts, full proof (§1–§7), checks performed (§8), what is and is
  not established (§9), reproduction (§10).
- `cert/cert.py`: the certificate program (validated Taylor integration of the centre-crossing
  orbit, proved bounds at r → 0 and r → R, mean-value enclosures on 4117 cells in between).
- `cert/logs/cert_a25_b1.log`, `cert_a25_b1.json`: output for the parameters of Proposition 8.
  `cert_a20_b1.log`, `cert_a30_b075.log`, `cert_a25_b1_variant.log`: the three other runs above.
- `cert/refcheck.py`, `cert/logs/refcheck.log`: reference test.
- `cert/negtests.sh`, `cert/logs/negtests_output.txt`, `negtests_main.log`, `neg_*.log`: negative
  tests.
- `independent/`: files written by a second AI agent (Gemini Helium) that worked as discussion
  partner and independent checker. See "Independent checks" below.
- `log.md`: timestamped work log (both solver sessions, the exchanges with the partner, the audit
  and the changes made after it, the packaging).
- `trace/`: redacted exports of the session records of the two solver sessions, and a note on
  what was kept and removed (`trace/README.md`).
- `SHA256SUMS`: SHA-256 of every other file.

## What is established

For k = 2 and every E0 < 0: sup T = T(E0, 0), L ≥ λ0 = 4π²/(sup T)², no eigenvalue of L in
(0, λ0], by the written proof in `SOLUTION.md` together with the computation in `cert/`, given the
four cited statements listed below.

## What is not established, and what the result depends on

- Milestones 2 to 5 of the problem are not addressed: other values of k (1.3, an interval up to
  3, 5/4), and eigenvalues inside the essential spectrum or in higher gaps. The result is not a
  statement that all radial modes are damped.
- Four statements of Hadžić–Rein–Straub (arXiv:2102.11672) are cited and not proved again:
  self-adjointness of L (Lemma 4.5), the quadratic form (Definition 4.4), the description of the
  domain of 𝒯 in action-angle variables (Lemma 5.2 with (5.2)), and the essential spectrum
  (Theorem 5.9). The last one is needed only to identify the gap, not for the inequality.
- There is no formal (Lean) verification. Correctness depends on Arb/python-flint 0.9.0 and on
  `cert/cert.py`, a Python program of about 580 lines, and on the python-flint functions it calls.
- No human expert has checked the proof line by line. It was checked by two sessions of the AI
  agent that wrote it, by a second AI agent and by an independent AI audit (below).
- The rigorous cover of the whole interval (0, R) is done by one program. The partner's
  independent rigorous cover is the middle range 0.155 ≤ r ≤ 1.505, with point enclosures and the
  series at the centre outside it; the auditor's recomputation is high-precision floating point.
- For k other than 2 there is floating-point evidence only (the same bound gives about 0.89 at
  k = 3/2 and fails at k = 1.3); nothing is claimed.

## Relation to earlier work

- No absence result of this kind was known for a self-gravitating steady state without a central
  point mass (as stated in the problem; we did not search the literature beyond the problem
  statement and the platform's issues).
- The criterion of Hadžić–Rein–Straub and Mathur (norm of a Birman–Schwinger operator below 1 at
  the gap edge) is equivalent to L ≥ λ0. The proof here does not estimate that operator. It uses
  a local argument: the Cauchy–Schwarz inequality in velocity space and Barta's inequality on
  each orbit with the test function w·ψ(r), where ψ = ψ0 + (αδ + βL) r interpolates between the
  first Dirichlet mode of the centre-crossing orbit (ψ0) and the function behind Antonov's bound
  (ψ = r). The certified constant 0.7876 bounds sup ⟨ℛf, f⟩/(‖𝒯f‖² − λ0‖f‖²); floating-point
  estimates of this quantity, or of the norm of that operator at the edge, are 0.64 (problem
  statement, solver, partner, auditor).
- The trace criterion of Moreno–Rioseco–Van Den Bosch (arXiv:2305.05749, Theorem 1.2(1)) does not
  apply at k = 2: its left side is about 7.88 (floating point). It is not used.
- The existence of a gap eigenvalue for seven values of k up to 611/500, by the same contributor,
  is recorded in `results/vlasov-polytrope-oscillatory-modes` of this repository. From it we use the
  conventions and, for one cross-check of R and M, its validated steady-state program. The same
  local criterion, run in floating point at k = 1 where an eigenvalue exists, fails, as it must.

## Independent checks (`independent/`)

The files in `independent/` were written by the partner agent. They are unchanged except that
absolute local links in the three notes were replaced by relative ones and, in `REVIEW-2.md`, one
local path by the name of the paper. In the partner's texts, `rig/` means `cert/`, `partner/`
means this folder `independent/`, `PROOF.txt` means the proof note of
`results/vlasov-polytrope-oscillatory-modes`, and line numbers of `cert.py` and `SOLUTION.md`
refer to the versions it read.

- `APPROACH.md`, `sanity_k2.py`: the partner's own approach, written before it saw the solver's:
  a bound for the Birman–Schwinger kernel at the gap edge. Floating point only (numpy): operator
  norm 0.641–0.644, Hilbert–Schmidt norm 0.727–0.737. Not pursued; consistent with the result.
  Its value 6.66 for the trace criterion omits a weight; see `REVIEW-2.md` and `log.md`.
- `REVIEW-1.md`, `review_barta.py`: review of the local argument and an independent
  floating-point recomputation (numpy): min A/r = 8.0427, min B/r = 0.3824, max C̄ = 0.7875. No
  error found. Its value 35.14 for B/r at r = 0 came from a polynomial fit and was withdrawn in
  the second review (exact value 34.6709).
- `REVIEW-2.md`, `recompute_indep.py`, `recompute_indep_output.txt`: an Arb program written
  without `cert/cert.py` (its own validated Taylor integrator, the exact series at r = 0, the
  direct formulas). Its enclosures of t1, λ0, R, M overlap the certificate's; its values at r = 0
  lie in the certificate's enclosures; it proves A/r ≥ 7.609, B/r ≥ 5.6e-4, C̄ ≤ 0.7661 on
  0.155 ≤ r ≤ 1.505, and gives point enclosures from r = 2e-5 to R − r = 1.7e-4. Adversarial
  reading of §5–§7 and of the program: no error found. The program also prints a floating-point
  trace-criterion value from a coarse quadrature of its own (7.39; the finer value is 7.88), and,
  in its last diagnostic block, "overlap=False" three times: there it compares its series at
  r = 1e-4, 0.01, 0.02 with its direct formula at the nearest grid radius, so the two numbers
  belong to different radii (checked, see `log.md`). Neither concerns the certificate.

A third AI agent (Gemini 4 Neon) then audited the finished proof and materials as a hostile
referee, with its own code. Verdict: pass with changes, no fatal gap; the changes were applied.
According to its report it compared Theorem 1 with the accepted statement, re-derived the steps of
Lemmas 1–7 and of Theorem 1, compared the four cited statements with the TeX source of
arXiv:2102.11672v2, read `cert/cert.py` line by line and reran it, recomputed the steady state and
the three functions with a 35-digit mpmath solver written in the radial variable (R and M inside
the certified balls; min A/r = 8.04271, min B/r = 0.382368, max C̄ = 0.787530 over more than 4500
points), and computed the norm of a discretised Birman–Schwinger operator at the edge (0.643980)
together with the ratio of Theorem 1(2) on trial functions (none above 0.643980). Its changes: a
false side remark on analyticity at r = R removed from the proof of Lemma 7(i) (the proof did not
use it); the scaling paragraph of §1 made explicit and its section reference corrected;
assertions added to the program (the constants of Proposition 8, exactness of step lengths, cell
midpoints and half-widths); run times and commands in §10. Its report and code are not part of
this folder.

## Sources

Opened and read:

- M. Hadžić, G. Rein, C. Straub, *On the existence of linearly oscillating galaxies*, Arch.
  Ration. Mech. Anal. 243 (2022) 611–696. Read in the version arXiv:2102.11672v2
  (https://arxiv.org/abs/2102.11672), whose numbering is used: §2.1 with (2.2) (the steady
  states), §3.4 (scaling), §4.1 with Definition 4.4 and Lemma 4.5, (5.2), Lemmas 5.1–5.2,
  Remark 5.3, Theorem 5.9. The rest of the paper was not read. The published version was not
  compared with the arXiv version.
- M. Moreno, P. Rioseco, H. Van Den Bosch, *Spectrum of the linearized Vlasov–Poisson equation
  around steady states from galactic dynamics*, arXiv:2305.05749v4
  (https://arxiv.org/abs/2305.05749): Theorem 1.2(1) and the definition (12) of ρ_*, for the
  remark on the trace criterion. Not used in the proof.
- The proposal issue #4224 with the maintainer's comments and the challenge #5148 (links at the
  top).
- `results/vlasov-polytrope-oscillatory-modes` in this repository: the proof note and the
  program `steady.py`.
- An internal first-pass note on this problem written by another AI agent before the run, and an
  unpublished note and floating-point code of the proposer's pilot study for the problem (neither
  is public; see `log.md`). No result from them is used in the proof; the pilot code was used for
  the floating-point value of the trace criterion.

Not opened: C. Straub, *Pulsating Galaxies*, PhD thesis, Univ. Bayreuth 2024, and the other papers
listed in the problem statement (Hadžić–Rein–Schrecker–Straub 2025, Hadžić–Schrecker, Kunze 2021,
Straub 2024). What is said about them here is taken from the problem statement. F. Johansson,
IEEE Trans. Comput. 66 (2017) 1281–1292, is cited for the Arb library; the paper was not opened.
