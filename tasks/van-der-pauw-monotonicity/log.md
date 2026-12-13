# Preparation log

2026-12-13. Implemented the explicitly approved annular monotonicity question.
The scope is fixed outer contacts and a growing concentric circular insulated
hole. No numerical search for a new counterexample or proof of the conjecture
was performed.

Read the candidate record and the two principal formula sources: the 2022
monotonicity question, and the 2013 infinite product for the annular response.
Derived the sign-consistent product ratio directly from the outer-boundary
Neumann Fourier kernel; recorded the derivation in docs/verification.md.

Implemented a standard-library numerical verifier using dyadic directed
integer interval arithmetic, rational Machin pi, Taylor bounds, and a uniform
geometric-series product-tail bound. The verifier distinguishes a certified
positive difference, a certified nonpositive difference, and an unresolved
comparison. Added hand-chosen symmetric/asymmetric monotone fixtures.

Implemented the full universal real-variable statement in Lean using the same
infinite product. Mathlib is pinned at
de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11 and Lean at 4.34.0-rc1.
The proof checker compiles an owned exact-type wrapper, audits its axioms, and
replays Challenge/Solution/Audit via leanchecker. The infrastructure control
proves only response reflexivity. Negative controls use sorry, a new axiom,
and a proof of True to exercise the three failure paths.

Commands executed from this task directory:

```sh
python3 -m unittest discover -s tests -v
python3 verifier/check.py examples/symmetric
python3 verifier/check.py examples/asymmetric
VDP_MATHLIB_ROOT=/absolute/path/to/mathlib python3 verifier/check_proof.py --self-test
VDP_MATHLIB_ROOT=/absolute/path/to/mathlib python3 tests/run_proof_controls.py
docker build -t iypt-vdp-numeric .
docker run --rm --network none --read-only iypt-vdp-numeric examples/symmetric
docker run --rm --network none --read-only --entrypoint python3 iypt-vdp-numeric -m unittest discover -s tests -v
```

The host Python was 3.9.6. The numerical container pins Python 3.12.8 and
its upstream image digest. Both host and final container passed all 13 numerical
tests, including an independent exact-rational Taylor-series enclosure test.
The final container replay is recorded in docker-tests.txt.
Both monotone fixtures were correctly rejected as counterexamples.
The proof infrastructure control and all three false-proof controls passed;
the control receipt includes actual kernel replay and axiom diagnostics.

Host kernel replay is executed. The proof container uses the batch's shared
Lean image. Its offline, read-only Linux infrastructure self-test passed with
actual Challenge/Audit kernel replay and only the three allowed foundational
axioms (docker-proof-self-test.json). Additional pinned Mathlib import loading
was exercised successfully at build time (docker-proof-extra-import-build.txt).
The three invalid-proof controls passed: sorry and the additional axiom were
rejected by the dependency audit, and the proof of True was rejected by the
exact target wrapper. These are recorded separately in docker-proof-*.json.
The extra-import test fetched 386 previously absent cache files for
Mathlib.Analysis.SpecialFunctions.Gamma.Basic. A submitted file importing that
module compiled offline and then failed only because it proved True instead of
the conjecture (docker-proof-extra-import.json). Ordinary helper lemmas and
additional pinned imports are therefore not excluded by the minimal base cache.

The mathematical statement still includes all real ordered contact positions
and all inner radii in (0,1). Numeric token/precision/term limits bound computation
only. A regression with contact turns (1,2,3)/10^50 showed that the final product
denominator could round to include zero even when its individual factors were
resolved. It now returns inconclusive rather than misclassifying the input as
invalid. No physical contact-separation cutoff was introduced.

No completed conjecture proof or positive physical counterexample is packaged.

## Undergraduate-readable statement and public trial submissions

The English statement and Chinese review now introduce the thin sheet, contacts,
two current/voltage measurements, sheet resistance, and fixed versus varied
quantities before the monotonicity inequality. This explanatory rewrite does
not change Challenge.lean or the research answer checks.

`trials/run_trials.py --with-proofs` exercises the public CLI with actual data
and writes per-case JSON receipts, exact commands, and measured wall times.
The equally spaced and asymmetric examples are candidate counterexamples that
are correctly rejected. The very-close-contact example reports a valid but
unresolved computation. The separate no-hole model control proves
G(0,t)=sin(pi*t) and F(0;1/4,1/2,3/4)=1, audits its axioms, and replays its kernel
terms. This is a known a=0 result, outside the growing-hole conjecture domain.
It is a mathematical model control, distinct from the earlier reflexivity-only
infrastructure control. Invalid proofs are also submitted through the public
proof CLI. Actual results are in trials/results.json and trials/README.md.

Neither successful increasing-pair acceptance nor successful full-conjecture
proof acceptance has been exercised: no research solution is available.

The fresh seven-case public CLI run matched all seven expected behaviors,
with zero research answers accepted. Numerical evaluations took 0.110 s and
0.294 s; the unresolved close-contact case took 0.222 s. The substantive
known-disk proof and kernel replay took 131.104 s. The three false-proof checks
rejected sorryAx, inventedMonotonicity, and a proof of the wrong proposition.
No unchanged Docker validation was repeated for this documentation/trial update.
