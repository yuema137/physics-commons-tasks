> Submitted for Physics Commons review: [construction and method #915](https://github.com/OpenRSI-Foundation/physics-commons/issues/915) and [uniform guarantee #916](https://github.com/OpenRSI-Foundation/physics-commons/issues/916). Construction #915 has been accepted as PC-90051. The companion #916 is preparing a benchmark revision after review.

# Review and submission status

The original task and uniform-proof implementation passed the
[second independent review](red-team/round-2/CONSENSUS.zh.md). The current
#916 revision replaces the narrow control domain with a broader research
benchmark M; it does not claim to have solved M. Historical audit records and
new revision tests are distinguished in [VALIDATION.md](VALIDATION.md).

# General two-material elastic complete-gap design

The proposed design problem is in [task.md](task.md). The method now accepts
arbitrary stable isotropic material pairs as external inputs; a complete
method submission and per-input evaluation are described in
[docs/general-method.md](docs/general-method.md). A single certified construction
can be submitted independently. A reusable-method contribution adds its
program and cross-material evidence. Universal theorems belong to a separate
proof problem. General lattice,
geometry, material fraction, and band index remain free. The continuous 3-D
elastic model is not replaced with the certificate mesh eigenproblem.

The Python checker uses the standard library. An optional standard-library
Rust accelerator makes the full reference control practical:

    python3 tools/build_native.py
    python3 verifier/check.py examples/classic-cube --instance instances/epoxy-wc.json

The input contract and continuum reduction are in
[docs/format.md](docs/format.md), [docs/verification.md](docs/verification.md)
and [docs/cell-bracket.md](docs/cell-bracket.md). The point/cover and cell
bracket methods have the same physical target. An exact-rational matrix
backend remains available without a compiler and can be much slower.

The complete classic cube-inclusion control certifies a 2% relative gap for
all real Bloch vectors and all three-dimensional polarizations. It also
passes the pinned offline, read-only container and a uniform-scaling control.
See [VALIDATION.md](VALIDATION.md) for commands, resource measurements,
countercontrols and independent review records. This is an unoptimized
classical verifier control, not a new design discovery.

    docker build --network=none -t iypt-phononic-gap:review .
    docker run --rm --network=none --read-only --memory=2g --cpus=2 \
      iypt-phononic-gap:review examples/classic-cube

Development tests additionally require NumPy and SciPy. Ordinary numerical
solvers generate proposals and supply independent quadrature comparisons.
No numerical eigenvalue count or solver status is trusted as a certificate.

    python3 -m unittest discover -s tests -v
    python3 tools/check_point.py trials/complementary-homogeneous
    python3 tools/run_cli_trials.py
    python3 tools/run_bracket_controls.py

The diagnostic point command verifies one wave vector only. The known uniform
material example is not a complete-gap solution. Its exact first-positive
frequency is pi in the stated cell, and the checker certifies a lower bound
of 5/2 using four nontrivial stress/displacement pairs.

Numerical search records and historical failed certificates are retained
under `trials/` with provenance. They are distinguished from the accepted
full certificate and scale replay. The general-material extension passed the second independent review
and was submitted as #915 and #916. Historical fixed-pair records and current final
replays are distinguished in VALIDATION.md. The short Chinese statement is
[REVIEW.zh.md](REVIEW.zh.md); detailed status is in [STATUS.zh.md](STATUS.zh.md).

## Three distinct evaluation paths

- Construction: `python3 verifier/check.py OUTPUT --instance INSTANCE_JSON`.
- Method replay: `python3 tools/evaluate_method.py MANIFEST --method METHOD_DIRECTORY --image IMAGE --verifier-image TRUSTED_IMAGE --output NEW_RUN_DIRECTORY --repeats 2`.
- Uniform research benchmark M: `python3 verifier/check_uniform.py FAMILY_DIRECTORY --domain instances/uniform-benchmark-M.json`.
- Uniform proof smoke test only: `python3 verifier/check_uniform.py examples/uniform-cube --domain instances/uniform-cube-domain.json`.

The method protocol is in [docs/method-evaluation.md](docs/method-evaluation.md).
The separately stated proof problem is in [proof-task/task.md](proof-task/task.md),
with its exact reduction in [docs/uniform-verification.md](docs/uniform-verification.md).
The uniform smoke test guarantees 1.6% only on its very narrow box. It is not
the research benchmark. No positive guarantee on M is currently claimed.
See [the benchmark revision](docs/benchmark-M-revision.md). None of these
checks establishes global optimality over all geometries.
