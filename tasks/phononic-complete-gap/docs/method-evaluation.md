# Reproducible, bounded evaluation of a design method

## Program and independent verifier

An entry supplies design.py, instructions and assets, plus a local generation
image containing its dependencies. The evaluator independently chooses a
TRUSTED verifier image built from the task Dockerfile. These images have
different roles: generation produces candidate data; only the trusted image
can verify that data. A candidate-supplied image digest does not establish
trust in its checker. The experiment identifies the method-plus-generation-
image bundle, not a claim that one particular source file did all the work.

    python3 tools/evaluate_method.py instances/method-smoke-suite.json --method methods/reference-replay --image GENERATION_IMAGE --verifier-image TRUSTED_VERIFIER_IMAGE --output NEW_RUN_DIRECTORY --repeats 2

The evaluator rejects images with declared anonymous Docker VOLUMEs. Both
images must be available locally before the offline run. Method and input
mounts are read-only. Only the current material instance is exposed to a run.

The reference-replay fixture copies the classical positive certificate,
recognizes identical materials and abstains on other pairs. It is a protocol
control, not a general optimizer. The mixed suite should retain unresolved
auxetic cases and return exit code 1 even when its positive controls work.

## What is frozen before new inputs are drawn

The evaluator ingests a canonical method snapshot. Its identity includes
relative paths, regular-file contents, executable-file flags and empty
directories. Symbolic links and special files are rejected. File permissions
and modification/access times are normalized; the snapshot shares no writable
file backing with the original entry. Python cache contents are excluded from the snapshot; every enumerated cache
name still consumes intake scan budget. Assets are streamed through checked
file descriptors, with configurable --artifact-bytes and --artifact-entries
budgets.
Execution uses the retained snapshot, not a newly read source tree.

For a fresh draw, freeze both image IDs, method seed, repeat count, limits,
wrapper and sampling specification along with that snapshot:

    python3 tools/sample_material_suite.py --domain instances/fresh-test-domain.json --method METHOD_DIRECTORY --image-id sha256:GENERATION_IMAGE_ID --verifier-image-id sha256:TRUSTED_VERIFIER_IMAGE_ID --output NEW_INPUT_DIRECTORY --count 8

Use `docker image inspect --format '{{.Id}}' IMAGE` to read each exact ID.
Omit --seed to draw entropy after the snapshot and configuration are retained;
supply --seed to replay a sampling experiment. --method-seed controls the
method's PHONONIC_SEED and is distinct from the sampling seed. Other run
limits and repeat count are sampler options too. The subsequent evaluator
invocation must match the frozen configuration; changed code, executable
flags, directory layout, image IDs, wrapper or configuration are rejected.
The manifest records the retained snapshot and all sampled inputs. Keep this
evaluator-owned directory separate from method development.

Sampling is uniform in the four stated rational coordinates. The grid precision
and parameter box describe the evaluation, not a distribution of real
substances and not a restriction on the scientific material domain. A finite
fresh-case experiment remains evidence on those cases, not a universal theorem.

## Bounded generation and data transfer

Generation runs without a network, as an unprivileged user, with read-only
root/code/input, memory/CPU/process/wall limits and bounded temporary storage.
There is NO writable host bind mount. /output is tmpfs with configurable byte
and inode limits (--output-bytes, --output-files). /tmp is independently bounded.
Container logging is disabled so output cannot create unlimited daemon logs.

The worker exports only structure.json, certificate.json and optional
outcome.json, using a strict UTF-8 base64 JSON envelope. Each file must be regular and
within --file-bytes. The host caps the entire stream while reading it,
validates names, keys and decoded lengths, and writes data under its own
chosen filenames. The cap includes base64 expansion and envelope overhead.
Candidate stdout, exit claims and outcome assertions earn no scientific credit.

Container creation is separate from execution. After execution or timeout,
the evaluator removes the container and requires a successful daemon query
confirming absence. If a create request or termination is uncertain, it
consumes no result and stops further runs with explicit unrun records.

## Independent checking and complete records

Only after confirmed termination are exported certificate bytes eligible for
checking in the separately trusted, resource-limited verifier container.
The external material instance is mounted separately, and submission data
never occupies a verifier-code or module-search location. A positive verdict
must have a successful verifier exit, the expected material receipt, and its
checker-environment receipt. Memory/work/time failures stay unresolved.

report.json starts with EVERY case and repetition scheduled. Atomic updates
record pending, running, failed, unresolved, accepted and unrun cases. It
contains the bundle and image IDs, effective settings including file limits,
output hashes, cleanup status, wall times, material receipts and accepted
verifier provenance, including Python sources and the native executable digest.
Allocated CPU/memory are limits; they are not measured usage profiles.

For two or more runs, certificate_bytes_identical compares only the two
certificate files; certified_score_identical compares accepted scores; and
outcome_bytes_identical compares optional outcome files. Unavailable
comparisons are null, including all comparisons for a single run. A repeatable
abstention is not a zero-gap proof. Compare widths and costs for the same
material input; no automatic cross-material aggregate score is defined.

Physical explanation and methodology remain matters for scientific assessment.
A theorem about every real point of a parameter domain belongs to the
[uniform guarantee task](../proof-task/task.md).
