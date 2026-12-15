# Benchmark M revision validation

The initial public uniform research benchmark is now
[`instances/uniform-benchmark-M.json`](instances/uniform-benchmark-M.json).
No positive certified guarantee on M is currently claimed. The old narrow
`uniform-cube-domain.json` is smoke-test-only, including every historical
1.6% receipt below. Changing the benchmark does not invalidate those receipts
on their original small domain. Original source manifests and raw receipts
are retained unchanged and identify historical source versions.

New revision evidence is in [`validation/benchmark-M/`](validation/benchmark-M/).
It records 59 passing tests and four actual CLI controls with expected outcomes.
It includes exact material/transport diagnostics, the current unit-test log,
a real CLI positive smoke replay, rejection of that family on M, resource
exhaustion and a two-reference smoke replay under the new 20-billion default.
The two-reference test duplicates the retained anchor to measure shared cost;
it does not establish an additional physical result or M performance.
See [the revision explanation](docs/benchmark-M-revision.md).

---

# Historical final round-2 release validation

Both independent reviewers recommend ready. See
[round-2 consensus](red-team/round-2/CONSENSUS.zh.md),
[review A](red-team/round-2/ACCEPTED-A.md) and
[review B](red-team/round-2/ACCEPTED-B.md). This round used two fresh Codex
GPT-6.2-Astra contexts; Claude's quota prevented its launch. Reviewers read
sources and receipts only. The parent executed every test and replay.

Historical evidence under `red-team/round-2/`:

- `tests-final.txt`: 56 tests passed.
- `adversarial-controls.json`: 11/11 actual finite Docker controls passed.
- `final-reviewed-mixed/report.json`: repeated positive 1/50, repeated proven
  zero and repeated unresolved auxetic case, with current evaluator hashes.
- `final-reviewed-fresh-inputs/` and `final-reviewed-fresh/report.json`:
  post-freeze entropy draw, two cases repeated twice, unresolved outcomes retained.
- `uniform-final-docker-result.json`: uniform guarantee 2/125 in the supplied
  real parameter box; current verifier sources and native digest recorded.
- `final-uniform-controls.json`: four expected negative/resource outcomes.
- `selector-binding-controls.json`: unchanged input matches, changed reference rejected.
- `accepted-source-hashes.json`: exact independently accepted Python sources.

Earlier records below are historical and may identify earlier source or image
versions. No earlier static review is substituted for the new extension audit.
Rebuilding an image with added reports can change its image ID; use the new
ID for a new experiment and compare the verifier source/native hashes.

---

# Three-layer completion checks

The construction checker is unchanged in this round. The added method runner
and continuous material-domain proof have their own validation records:

- 44 tests passed: `trials/unit-tests-three-layers.txt`.
- Repeated isolated execution and independent result verification:
  `trials/method-evaluation-smoke/report.json`. The known positive and zero
  controls repeat exactly; the fixture's unsolved case stays in the report.
- `trials/method-current-replay/report.json`: final evaluator-source hashes
  and a full repeated zero-control check, with identical bytes and score.
- Frozen-artifact/frozen-image fresh cases:
  `trials/fresh-material-inputs/suite.json` and
  `trials/method-fresh-evaluation/report.json`. Both unresolved fixture results
  are retained; these are protocol controls, not design successes.
- All-real-parameter theorem, uniform width 2/125:
  `trials/uniform-cube-result.json` and the final offline container replay in
  `trials/uniform-cube-docker-result.json`.
- Four negative/resource uniform-proof CLI controls:
  `trials/uniform-negative-controls.json`, all behaved as intended.

The precise third-layer task is `proof-task/task.md`. The local mathematical
and workflow audit is `red-team/THREE-LAYER-AUDIT.md`. This historical stage preceded the independent round-2 review recorded above.

---

# General-material extension validation

The original fixed-pair validation record is retained below. New sources
thread evaluator-owned material parameters through both verification paths.

- `trials/unit-tests-material-generalization.txt`: 36 tests passed, including
  the original 26, parameter-domain rejection, negative-Poisson elasticity
  and compliance, bulk/shear transport, independent CR assembly, scaling,
  homogeneous zero gap, external-input binding and missing-case reporting.
- `trials/material-generalization-replay.json`: the full classic-cube control
  accepted with explicit `instances/epoxy-wc.json`, score 1/50; the same
  certificate with identical constituents rejected. The source hashes are
  recorded with the replay. Host wall time was about 49.7 seconds for the
  positive control while other checks were running.
- `trials/material-generalization-docker-positive.json` and
  `trials/material-generalization-docker-meta.json`: fresh offline/read-only
  2GB container acceptance of the full positive control and homogeneous
  zero-gap case, with hashes matching the current verifier sources.
- `trials/identical-materials-py39.json`: standard-library Python 3.9 CLI
  acceptance of the exact homogeneous no-gap theorem.
- `trials/material-extension-cli.log` and
  `trials/material-extension-bracket.log`: new CLI regression replays.

The generalized method is the research challenge, not a solved reference
algorithm. Positive gaps are not asserted for all synthetic material cases.
The historical external reviews below covered the fixed-pair core; the new
material extension has a local mathematical audit in
`red-team/GENERAL-MATERIALS.md`.

---

# Validation of the periodic elastic complete-gap task

The main checker now accepts a nonempty complete gap of an actual
three-dimensional two-material composite. This report distinguishes that
acceptance from earlier numerical scans and single-wave-vector controls.

## Full positive control

`examples/classic-cube` defines an unoptimized tungsten-carbide cube
`[1/6,5/6]^3` in epoxy, with hard-phase fraction 8/27. The material geometry
is unchanged across the fitted refinements used during development.

The main checker certifies

    omega in (99/20,101/20),     relative width = 1/50,
    j=6,                       all real Bloch vectors and all polarizations.

The proof uses six zero-trace conforming fields for the Dirichlet upper
bound and a guaranteed CR lower enclosure for the modified free-cell form.
The real CR matrix has102,312 degrees of freedom. The checker assembles it
rationally, then certifies an upper bound of six negative directions using
its own deterministic factorization and a proved one-sided error bound.

For this control:

| Quantity | Checked value |
|---|---:|
| Interpolation constant squared, upper enclosure |253/21240|
| Shifted CR threshold |216669240/5915147|
| Positive verification shift |1/100000|
| Guaranteed matrix error bound |5.626832953303366e-6|
| Permitted matrix error |strictly less than1e-5|
| Negative-direction upper bound |6|
| Completed pivots |102,312|

The unoptimized shape is a verifier control, not a new design discovery.
The2% width is a conservative certified interval, not an estimate of the
largest physical gap of this geometry and not a global optimum.

Host replay, including source and binary hashes:
`trials/cell-bracket-backward-nd/replay.json`. It took31.41 seconds,
28.88 user CPU seconds, and reported child-process high-water RSS of
445,939,712 bytes on the host. That RSS is not a promise of total memory use
on all platforms or inputs.

## Offline container and scaling

Pinned build inputs are in Dockerfile: Python3.12 and Rust1.97.1, each by
image digest. No downloaded numerical library is required for verification.

    docker build --network=none -t iypt-phononic-gap:review .
    docker run --rm --network=none --read-only --memory=2g --cpus=2 \
      iypt-phononic-gap:review examples/classic-cube

This full control passed with the default120-second /10-billion-update
budget. The same offline, read-only container also accepted
`trials/classic-cube-scale2`: lattice vectors multiplied by two, frequency
endpoints divided by two and the matrix-proof shift multiplied by two.
Its certified score is again1/50. The interpolation constant scales by four,
the CR matrix by two, and the error bound and verification shift by two,
as expected. Receipts: `trials/docker-full-gap-results.json`.

The final container also rejects the false single-direction complete-gap
control and returns inconclusive for an exhausted work budget. The tested
container source hashes are retained with the replay receipts.

## Positive and negative trials

| Group | Outcome | Receipt |
|---|---|---|
| Arithmetic, geometry, complex fields, exact/native inertia and CR controls |26 test methods passed|trials/unit-tests-cell-bracket.txt|
| Point-and-cover CLI countercontrols / resource control |9/9 behaved as expected|trials/cli/results.json|
| Full cell-bracket CLI countercontrols / resource control |6/6 behaved as expected|trials/bracket-controls.json|
| Nontrivial known-spectrum complementary bound, overclaim beyond pi, zero-stress failure |3/3 behaved as expected|trials/complementary-homogeneous/red-team-results.json|
| Full composite gap in the main checker |accepted, score1/50|trials/cell-bracket-backward-nd/replay.json|
| Offline full gap and uniformly scaled full gap |both accepted, score1/50|trials/docker-full-gap-results.json|

The new full-input countercontrols target nonzero Dirichlet trace, a wrong
band index, an inadmissible comparison shear, a homogeneous-material fake
gap, a nonbijective matrix ordering and resource exhaustion. Invalid
certificates are distinguished from a proof that a physical geometry has
no gap. Interval uncertainty and insufficient computation remain inconclusive.

The matrix tests include rational congruence examples with known inertia,
cross-checks against exact elimination, checked rational-to-binary
enclosures, a missing-zero-diagonal shift regression, an error allowance
that is too small, and independently assembled complex two-material forms.

## Independent scientific review

Two approved read-only committee members independently checked the
mathematical reduction and critical source paths. Both then reviewed the
implemented backward-error proof and its coefficient bound. They reported
no concrete false-acceptance defect in their inspected scope. They did not
claim to rerun the parent agent's tests or to formalize the entire PDE in Lean.
Their reports and resolution of the initial direct-inertia / rank-penalty
disagreement are under `red-team/`.

The sufficient cell bracket does not replace the physical definition of a
gap. The original point-and-cover method is retained. General rational
lattices, free fractions, arbitrary finite material-fitted polyhedral
partitions and arbitrary submitted band index remain in scope.

## Reproduction

The native accelerator is optional; without it an exact-rational backend
is available and may be much slower. For the full control build it first:

    python3 tools/build_native.py
    python3 verifier/check.py examples/classic-cube

Development tests and numerical proposal generation additionally use NumPy
and SciPy; neither library supplies trusted eigenvalue counts.

    python3 -m unittest discover -s tests -v
    python3 tools/run_cli_trials.py
    python3 tools/run_bracket_controls.py
    python3 tools/red_team_controls.py

Historical unsuccessful interval and low-budget attempts are retained. The
interval failure does not refute the physical gap, and the work-budget stop
does not establish that the backward-error inequality failed. They motivated
the verified faster recurrence and a geometric separator ordering.

The task is ready for the user's statement review. No proposal has been
published or submitted.
