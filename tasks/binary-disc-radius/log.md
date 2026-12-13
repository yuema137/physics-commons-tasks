# Preparation log

2026-12-13. Prepared from the human-approved binary-disc radius candidate.

1. Read Fernique's 2024 paper, its public ancillary `lower_bound.sage`, and
   the 2025 survey. Read the abstract of Zhang's 2026 compact-packing result
   to distinguish its multi-radius domain from the binary problem.
2. Reconstructed the published r1-to-1 four-disc family from its tangent
   constructions. No optimization, random search or new packing discovery
   was performed. Direct scalar crossing evaluation indicated r_F near
   0.6457072159165643, rather than the rounded paper endpoint 0.6456.
3. Implemented exact rational periodic geometry checking, lattice reduction,
   a complete finite translate bound, the exact density threshold, and
   outward density display. All geometry decisions use integer comparisons.
4. Reconstructed two published-family fixtures, then added simple positive,
   exact-equality and dilute controls. Positive clearance and rational
   rounding are independently checked; the generation procedure is not
   trusted as a certificate.
5. Wrote an exact interval-and-derivative certificate isolating the published
   endpoint to an interval of width 10^-50. Tests cover skew lattice bases,
   distant periodic copies, self-images, tangency and supercells.
6. Ran `python3 tests/record_validation.py`: all 21 tests and all five
   documented fixture controls passed. Full stdout/stderr is retained in
   `validation.txt`.
7. Built the SHA-pinned Python 3.11 image. Its build ran all 21 tests
   successfully; actual build output is `docker-build.txt`. Ran the
   near-endpoint example with networking disabled and read-only root:
   `docker-check-output.json` agrees with the local checker on validity,
   exact margin, ratio and density interval.

The independent scientific red-team pass is the next stage. No package,
issue or repository has been published by this worker.

## Research-width expansion requested by the human

Removed the fixed 256-disc cap. Increased the file budget to 16 MiB and
replaced all-pairs checking with complete exact periodic spatial bins.
Rational input precision is now governed by an 8192-bit numerator/denominator
arithmetic budget, with deterministic visit, distance and bit-work budgets.
Resource exhaustion now means `valid:null`, status `inconclusive`.

Executed a 20,000-disc supercell of the same published fixture. It contains
no new arrangement or improved ratio. The 3,495,119-byte input passed in
58.2907 seconds on host Python 3.9.6, with 308,102 candidate visits,
60,000 integer distances and 540,008 arithmetic work units. Its density
enclosure is exactly unchanged; the full record is `large-motif-validation.json`.

Independent re-audit identified that the precision-budget exception could
be caught by the malformed-rational handler. Fixed the exception ordering
and added a regression control. The scientific geometry and reference
comparison were unchanged by this repair.

Final expanded interface: 26 tests pass locally and during the pinned
Docker build. The near-endpoint fixture also passes the read-only,
network-disabled final container. The focused independent re-audit agrees
with an unreduced exact all-pairs oracle on 160 cases, checks additional
oblique/wrapping controls, and confirms the repaired resource-exhaustion
CLI. No remaining scientific defect was found in the reviewed scope.
Reports are under `research/iypt-batch/red-team/binary-disc-radius/`.

## Readable statements and actual submission trials

Applied the `plain-chinese` and `clear-tech-explainer` writing skills.
Rewrote the English statement and Chinese review around the physical
question, a side-2 square example, the meaning of periodic coordinates,
the exact density test and the resource-only limits. The verifier and
mathematical interface were unchanged.

Ran `python3 trials/run_trials.py`. This separately constructs five complete
answer files and invokes the public checker as subprocesses. The known
square packing and the published family near its endpoint passed the
density target. A real collision across a periodic boundary was rejected.
A dilute legal packing and the published family adjusted to r=0.645708
were legal but failed the density target. All five actual outcomes matched
their stated expectations. Commands, durations, return codes and complete
outputs are in `trials/results.json` and its submission directories.

No new packing improvement was found or claimed. In particular, failure
of this adjusted published family does not exclude other arrangements
at the same radius ratio. These are real interface trials, not a rerun
of internal unit-test functions. The unchanged verifier did not require
another Docker build.

## Publication preparation

Prepared `publication/issue.md` against the current Physics Commons
`submit-problem.yml` form. The human authorized publication and credit,
CC BY 4.0 and archiving terms; the parent agent performs external writes.
The issue uses a COMMIT placeholder for an immutable materials link.

Reopened Fernique's arXiv v3 and survey v2, and Zhang's 2026 abstract.
Corrected only the exclusion result's citation number to Corollary 2 in
arXiv v3. No mathematical statement, checker or source-family threshold
changed. A refreshed literature search found no direct binary-threshold
resolution. The proposal identifies the broader survey open questions
and distinguishes the recent multiradius compact result.

Original-text/code licenses, provenance and public-path hygiene were
checked. Existing selected logs and real CLI outputs are honestly
described as partial records, not an exported full session trajectory.
The unchanged checker tests were not rerun. No external writes occurred
during publication preparation.
