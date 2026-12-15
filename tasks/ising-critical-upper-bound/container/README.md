# Trusted proof runtime

The local reviewed runtime is the existing Lean base image
`sha256:9e34ce468d47dff32b8d54e434f8c35dba2f07cbb804117f29fae06c86ba58d1`.
It contains Lean 4.34.0-rc1 and Mathlib commit
`de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11`.

`Dockerfile.lean` is the existing build recipe, included for source-based
reconstruction. Rebuilding a container can produce a different image ID; a
production evaluator must review, pin and record its own runtime image before
accepting submissions. The image is selected in evaluator-owned checker code,
never in a submission file. The local receipts identify the image actually
used here. Publishing or provisioning a runtime for the platform is a deployment
step; no public registry availability is asserted for a local content ID.

The worker creates separate containers for trusted statement compilation,
untrusted submission compilation, and sealed kernel inspection/replay. It does
not mount the Docker socket or a writable host submission directory inside
those containers. All host bindings are read-only and temporary compilation
storage is a bounded tmpfs. The final phase reads a sealed artifact snapshot
and immutable trusted definitions. Its trusted inspector imports serialized
constants without user extensions, kernel-checks the exact target and follows
axiom dependencies directly; it does not parse a submission's printed claim
of correctness.

The fixed image's library permissions require UID 0 in the container. All Linux
capabilities are dropped, privilege escalation is disabled, the root filesystem
and bindings are read-only, and networking is disabled. This is not a privileged
container. Source and artifact budgets are reported in `task.json` and the
worker's runtime receipt.

Reproduce the packaged controls from the candidate root:

```sh
python3 -m unittest discover -s trials -p test_candidate.py
python3 -m unittest discover -s verifier -p test_proof_boundaries.py
python3 verifier/run_proof_controls.py
```

The last command requires the evaluator-approved Docker image and Docker access. Its degree-six positive is a vacuous infrastructure control outside the public claim range; it is never a solution of the minimum-degree question.
