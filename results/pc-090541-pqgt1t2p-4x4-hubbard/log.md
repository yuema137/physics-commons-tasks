# Trajectory — PC-090541 (certified PQGT1T2′ relaxation energy, 4×4 Hubbard)

Times are UTC on 2026-12-23 (local evening of 2026-12-22), taken from file timestamps and tool logs; they are
accurate to a few minutes. "Solver" is the Claude Fable 5.2 agent that did the work; "partner" is a Gemini Helium
agent that had triaged the problem beforehand and was consulted as an independent second mind; "lead" is the agent
that dispatched the task. Paths are relative to this folder. Nothing was posted anywhere during the work.

## 02:33 Reading the task
- Read the accepted proposal (issue #3743), its review comments, the open challenge #5141 and the problem page.
  #5141 concerns only the stale catalogue title (Fe–S clusters); the accepted scope is the 4×4 Hubbard relaxation.
- Searched the problem repository for submissions ("PC-090541", "PC-90541", "PQGT1T2"): none.
- From the partner's triage only the literature and status findings were read at this point, not its route.

## 02:41 Own plan (before reading the partner's route)
- A functional on the quotient is a spin-resolved 2-RDM with contraction identities; to be proved by a dimension
  count (became Lemma 1).
- The three families split into blocks by the change of (N↑, N↓).
- Observation: because N̂↑ and N̂↓ are both fixed, N̂↑·a_k and N̂↓·a_k lie in the span of the cubic operators and act
  as 7a_k, 8a_k in C†C but 8a_k, 8a_k in CC†. So the linear augmentation of T2′ is already generated: T2′ = T2 modulo
  the kernel, with 16 structural null vectors per block.
- The 4×4 torus is the hypercube Q₄ (Gray code). Use its full automorphism group (order 384), spin flip and complex
  conjugation to reduce the variables, but only the bit-flip subgroup (Z/2)⁴ to reduce the matrices, because its
  characters are ±1 and the reduced matrices stay integer. Expected largest block 6016/16 = 376.
- Certificates: rational primal point slightly inside the cone; rational dual multipliers with the exact residual
  absorbed by a diagonally dominant term on the P blocks; exact positivity test through W^T A W.

## 02:42–02:46 First exchange with the partner
- Sent the plan and five questions (T2′ = T2? quotient dimension? symmetry group and particle-hole? what exactly
  the literature certifies? errors in the dual repair?).
- Partner's reply: agreed on all five; re-derived T2′ = T2 with the coefficient matrix [[N↓−1, N↑],[N↓, N↑]]
  (determinant −N↑, so the claim fails only if the other spin species is absent) and confirmed it by ranks on the
  4-site ring, including the failing edge case; gave the GL(16) decomposition for the dimension 93824 and ranks for
  small cases; reported that Daugherty et al. certify lower bounds (not optima) in the same sector and that their
  T2 number has no T1, and that Anderson et al. impose S² = 0. Its own route used translations × D₄ (order 128,
  momentum blocks, 349 variables, largest block 233); it agreed the hypercube group with integer characters is
  better for exact arithmetic.
- The solver later read the cited pages of the Daugherty et al. PDF itself and confirmed the partner's quotations.

## 02:49–02:52 Formula engine and tests
- `v2rdm.py`: automatic Wick normal ordering with symbolic indices; every block entry becomes a short list of
  terms (deltas × 2-RDM or 1-RDM entry); degree-6 terms are asserted to cancel.
- `tests/test_bruteforce.py`: all blocks against explicit Jordan–Wigner operators on the 4-site ring with a random
  sector state: agreement to 1e-16. Orbit labels, linear relations and reduced blocks tested on a thermal state.
- Dead end: the first version of the test compared the spectrum of the G block after dropping one basis vector
  with the spectrum of the full block. That comparison is wrong in principle (restricting to a subspace is not
  the same as taking the quotient by the null vector); the test was changed to compare the undropped block and to
  check positivity of the dropped one separately.
- Variable count at 4×4: 172 orbit values of the 2-RDM and 5 of the 1-RDM, 11 independent relations, 166 free
  variables (114 with particle-hole symmetry). Block sizes: 376 (T2a), 120 (T2b, T1aab), 35, 32, 16, 8, 1.

## 02:52–02:58 Solver
- Decided against general cone solvers (they would form a KKT system with dense 376×376 PSD blocks) and wrote a
  dense primal-dual interior-point method for the inequality form (`sdp.py`).
- Tests: 4-site ring: relaxation −2.102748483 equals the exact ground energy; cube (8 sites): −5.99463373, below the
  exact −5.95423668 (`tests/ed.py`).
- 4×4: 40 iterations, about 4 s each on 3 cores; the iteration stalled at primal −13.771116051376, dual
  −13.771116111403 (`logs/sdp_d4_ph0.log`). The value agrees with the −13.7711 of Anderson et al.

## 03:00–03:09 Certificates
- `exact.py`, `make_certs.py`, `verify.py` written; pipeline first run on the cube: both certificates valid.
- 4×4 primal: iterate moved 1e-8 towards the maximally mixed sector state (costs 3e-7 in energy), rounded to
  multiples of 2⁻⁶⁰. Valid; upper bound −13.771115753664.
- Dead end: the first 4×4 dual certificate (multipliers rounded as they were) FAILED the exact positivity test.
  The stalled iterate has multiplier eigenvalues near 1e-14, too small for the diagonal-dominance test with
  double-precision eigenvectors. Fix: add 1e-10 times the identity to every multiplier block; the change is part
  of the exact residual and costs about 1e-7. Valid; lower bound −13.771116216932.
- Cross-checks with subsets of conditions: P, Q, G: −14.947776291; with T1: −14.512287308; both just above the
  exact lower bounds of Daugherty et al.

## 03:10–03:28 Hardening
- `tests/test_bruteforce_d3.py`: all blocks, including the T2′ block with L and the G block with the constant,
  against explicit operators on 8 sites: agreement to 2e-15.
- `tests/lemma_inclusion.py`: exact determinants for the inclusion matrices used in Lemma 1.
- Second exchange with the partner: asked for an independent recomputation with its own normal-ordering code.
  Result (`tests/independent_check_partner.py`, `logs/independent_check_partner.log`): pass on every item; same
  exact energy fraction; smallest eigenvalue 1.1814e-10 in the unreduced 6016-dimensional T2 block, equal to the
  verifier's estimate; 16 null vectors in the T2′ block; dual identity constant reproduced to 1.1e-10 at three
  functionals, including the group-averaged Néel configuration.
- Own review found a soundness dependency the partner had not flagged: the lower bound is only valid if the
  family of symmetric functionals on which the dual identity is verified is complete. Added check D0 to the dual
  verifier (orbit structure recomputed by connected components of the signed generator graph; exact check that
  the 166-parameter family is the full solution set of the relations). Both verifications rerun with the final
  code: valid, same rationals.
- Further solves: particle-hole symmetry imposed: same optimum. P, Q, G, T2 without T1: same value to 1e-7, so T1
  is not binding at this precision.
- Problem repository searched again: no submission.

## 03:28–04:00 Review and packaging
- The lead re-ran both verifications (valid) and started a separate audit.
- Opened Nakata et al. (JCP 128, 164113), Sec. II.B, to confirm that T2′ is the T2 matrix bordered by the one-body
  term; this matches the block used in check P4.
- Package and issue draft prepared.

## Audit (same evening)
- A separate red-team audit (Gemini 4 Neon) returned "pass with changes": no mathematical error or certificate flaw;
  requested hardening: exact symmetry checks for the two extended blocks in check P4, the model parameters printed
  by the verifier, `--python 3.12` in the commands (a default Python 3.14 fails), refreshed digests. It also found
  ℓ(S²) = 4.47e-8 at the primal certificate; the solver recomputed it exactly (201316215 / 4503599627370496,
  `tests/spin_s2.py`), noted as an observation only.
- All changes applied; in addition run-time assertions excluding 64-bit overflow were added. The certificates were
  not changed. Every verification, test and solver log was rerun with the final code (`run_all.sh`).
