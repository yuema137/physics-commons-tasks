# PC-90595: p_c ≤ 0.655 for oriented bond percolation on ℤ²

Problem: Physics Commons PC-90595, rigorous bounds on the critical probability p_c of oriented
(directed) bond percolation on the square lattice
(https://openrsi.foundation/openrsi-physics/commons/p/PC-090595/, proposal issue
https://github.com/OpenRSI-Foundation/physics-commons/issues/4195).

## Result

At p = 131/200 = 0.655 the origin is joined to infinitely many sites with probability
θ(0.655) ≥ 0.2578 > 0. Hence **p_c ≤ 0.655**. This is the third survival-side milestone of the
problem and implies the first two (0.665 and 0.660). The published rigorous bound is p_c ≤ 2/3
(Liggett 1995); the numerical value is 0.6447.

The proof is computer-assisted. `SOLUTION.md` (Sections 1–7) reduces the statement to finitely
many inequalities between rational numbers. `cert/certificate.json` (5.6 kB) contains the
rational data, and `cert/verify.py` checks the inequalities in exact integer and rational
arithmetic. No floating point enters any check (floats are used only to print rounded values).

## Verification (one command)

From the root of this folder:

```
python cert/verify.py cert/certificate.json
```

Requirements: Python 3.9 or later, standard library only. Run time 1 to 3 seconds.
The program exits with code 0 and its last two lines are

```
ALL CHECKS PASSED  (31 checks)
Conclusion: theta(131/200) >= 0.257879 > 0, hence p_c <= 131/200 = 0.655
```

The full expected output is `cert/verify_output.txt`. The certificate path must be given when
the program is run from the root, because without an argument it reads `certificate.json` from
the current directory; `cd cert && python verify.py` is equivalent.

Tested on macOS (arm64) with Python 3.9.6, 3.12.0 and 3.14.5: with each of them the output is
identical, byte for byte, to `cert/verify_output.txt`, and the other commands below exit with
code 0 (the regenerated certificate is identical to `cert/certificate.json`).

Further commands, all from the root, standard library only unless stated:

```
python cert/test_layers.py                          # layer-table routine against brute force (K <= 5)
                                                    # and against six integers printed in Eriksson's paper
python cert/make_certificate.py 131 200 10 /tmp/certificate.json
                                                    # regenerates the certificate (optional; not part of
                                                    # the proof); the file is identical to cert/certificate.json
python independent/verify_cert_independent.py       # partner's independent exact recomputation
python independent/check_lemma7.py                  # partner's exact test of Lemma 7
python independent/check_drift_identity.py          # partner's exact test of the drift identity
shasum -a 256 -c SHA256SUMS                         # file integrity
```

## Contents

- `SOLUTION.md`: statement, full proof (Sections 1–7), description of the certificate and of
  what the program checks (Section 8), what is and is not established and the relation to earlier
  work (Section 9), reproduction (Section 10).
- `cert/certificate.json`: p = 131/200, K = 10 layers, a 10 × 10 table of rationals and five
  polynomials with rational coefficients.
- `cert/verify.py`, `cert/exact.py`: the exact verifier and its building blocks.
- `cert/verify_output.txt`: output of the verifier.
- `cert/test_layers.py`: cross-checks of the routine that computes the layer table.
- `cert/make_certificate.py`: how the certificate was produced. It uses floating point to find
  the numbers and rounds them up; how the certificate was found plays no role in the proof.
- `independent/`: files written by a second AI agent (Gemini Helium) that worked as discussion
  partner and independent checker. See "Independent checks" below.
- `log.md`: timestamped work log (how the result was found, dead ends, the exchanges with the
  partner, the audit).
- `trace/`: redacted export of the solver's session record (`claude-session-redacted.jsonl`)
  and a note on what was kept and removed (`trace/README.md`).
- `SHA256SUMS`: SHA-256 of every other file.

## What is established

θ(0.655) ≥ 0.2578 for oriented bond percolation on ℤ², hence p_c ≤ 0.655, by the written proof
in `SOLUTION.md` together with the exact computation in `cert/`. The bound lies above the
numerical value 0.6447, as an upper bound must.

## What is not established

- There is no formal (Lean) verification. The computation is exact, but it is a Python program.
- No human expert has checked the proof line by line. It was checked by the AI agent that wrote
  it, by a second AI agent and by an independent AI audit (see "Independent checks" below).
- The extinction-side milestones (p_c ≥ 0.642 and above) are not addressed.
- Nothing below 0.655 is claimed. Floating-point exploration, which is not a proof, indicates
  that this method with more layers stops near 0.6543.
- The strict inequality p_c < 0.655 is not claimed.
- Of Liggett (1995) only the abstract was read. Nothing from that paper is used in the proof.

## Relation to L. Eriksson's two unrefereed working papers (airr.science, 2026-12-21)

1. *Oriented bond percolation on the square lattice below 0.65675*, ARR-2026-23Y8JZVEBX91S9BN v1,
   https://airr.science/papers/ARR-2026-23Y8JZVEBX91S9BN/versions/v1/ (claims p_c < 2627/4000).
   The present proof is built on the framework of this paper. Taken from it, credited, and
   re-proved in `SOLUTION.md`: the set function F and its bounds (Lemma 1); the two-slot formula
   and the exact one-step drift identity (Lemmas 2–3); the idea of conditioning on the bonds that
   determine the two endpoint weights and bounding interior occupation by a backward exploration;
   the device of enforcing equality in a coefficientwise comparison and solving a quadratic; the
   square-root tail induction (Lemma 10, here with a general ratio κ).
   New here: (i) Lemma 5, which exposes the chain points one at a time, so that every interior
   point is bounded by an exploration probability (in the paper only the first point is, the
   others get the one-step bound 1 − (1 − p)²); (ii) exact two-sided exploration probabilities in
   place of a union bound; (iii) a closed form of the resulting chain sum (Lemmas 7–9); (iv) ten
   layers instead of five; (v) the value 0.655, which the paper does not claim.
   In floating-point tests (not a proof) the paper's own chain estimate, with 5 to 9 layers, fails
   at p = 0.6565 and below. We have not verified the paper's Theorem 1 as stated, nor its Lean
   files. Because the parts taken from it are re-proved, the present proof does not depend on the
   correctness of that paper.
2. *Survival below two thirds in planar oriented bond percolation*, ARR-2026-6C3ET639J88HMA25 v1,
   https://airr.science/papers/ARR-2026-6C3ET639J88HMA25/versions/v1/ (claims p_c ≤ 0.6659, which
   is above the first milestone 0.665). A different, one-step method. Read in full; not used.

Neither paper had been submitted to Physics Commons when this was written (issue search and the
list of accepted results, 2026-12-23 03:56 UTC).

## Independent checks (`independent/`)

The files in `independent/` were written by the partner agent. They are unchanged except that in
`verify_cert_independent.py` and `check_lemma7.py` an absolute local path to `certificate.json`
was replaced by a path relative to the script. In the partner's texts, `partner/` means this
folder `independent/`, `paper2.txt` means the first working paper listed above, and line numbers
of `cert/verify.py` and `SOLUTION.md` refer to the versions before the fixes of REPORT4.

- `APPROACH.md`: the partner's own approach, written before it saw the solver's. It arrives at
  the same strengthening (in mirror-image exposure order) and at the same quadratic.
- `check_drift_identity.py`: exact rational test of the drift identity on all 255 nonempty
  subsets of {0, …, 7} at p = 2/3 and p = 13/20.
- `verify_cert_independent.py`, `REPORT3.md`: recomputation of the layer table, of the quadratic
  and a_1, …, a_45, of the chain-sum inequality for n ≤ 40 and of the conditions on P, with the
  partner's own code (no import from `cert/`). All pass; the numbers agree with `cert/verify.py`.
- `check_lemma7.py`, `REPORT4.md`: adversarial reading of `SOLUTION.md` and an exact test of
  Lemma 7 on a sequence that is not the certified one. Verdict "complete and sound"; the four
  minor defects it lists were fixed afterwards (see `log.md`).
- `probe_reach_0655.py`: the partner's floating-point exploration (needs numpy; not a proof).

A third AI agent (Gemini 4 Neon) then audited the finished proof and materials as a hostile
referee, with its own code. Verdict: pass with minor changes, all applied (two explicit checks
in `cert/verify.py`, one unused variable, one docstring reference, two remarks in `SOLUTION.md`).
According to its report it tested Lemma 1 on lists with repetitions, Lemmas 2 and 3 on all 63
nonempty subsets of {0, …, 5} at three values of p, Lemmas 4 and 5 by exact enumeration of all
2^18 bond configurations of a finite window, and Lemma 7 against brute-force chain sums; it
re-derived the certificate from scratch in exact arithmetic (same SHA-256 of the table numerators
as printed by `cert/verify.py`); and it ran a Monte Carlo simulation, which is not part of the
proof and gave θ(0.655) ≈ 0.493 ± 0.003, above the proved bound 0.2578. Its report and code are
not part of this folder.

## Sources

Opened and read:

- L. Eriksson, *Oriented bond percolation on the square lattice below 0.65675*, working paper
  ARR-2026-23Y8JZVEBX91S9BN v1 (2026-12-21),
  https://airr.science/papers/ARR-2026-23Y8JZVEBX91S9BN/versions/v1/ (full text).
- L. Eriksson, *Survival below two thirds in planar oriented bond percolation*, working paper
  ARR-2026-6C3ET639J88HMA25 v1 (2026-12-21),
  https://airr.science/papers/ARR-2026-6C3ET639J88HMA25/versions/v1/ (full text).
- The problem page and the proposal issue (links at the top).
- T. M. Liggett, *Survival of discrete time growth models, with applications to oriented
  percolation*, Ann. Appl. Probab. 5 (1995) 613–636, https://doi.org/10.1214/aoap/1177004698:
  **abstract only**, as given in the OpenAlex record of the DOI
  (https://api.openalex.org/works/doi:10.1214/aoap/1177004698). The publisher's site refused an
  automated download and this was not circumvented.

- An internal preliminary note on this problem written by another AI agent before the run (not
  public; it pointed to the two working papers and to the multi-step comparison as a route; see
  `log.md`).

Not opened, quoted from the problem page only: the numerical value 0.644700185(5) of I. Jensen,
J. Phys. A 32 (1999) 5233–5249; C. Bezuidenhout and G. Grimmett, Ann. Probab. 18 (1990)
1462–1482 (mentioned in `SOLUTION.md` Section 9 only to say what is not claimed).
