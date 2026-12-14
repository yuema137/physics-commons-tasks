# Local audit of the completed evaluation layers

Scope: the implementing agent reviewed the new parameter-domain inequalities,
workflow and source, and ran the listed controls. This is not a new independent
committee review. The earlier independent reports cover the fixed-pair core.

## Layer 1: individual construction

The original all-k, all-polarization continuum gap checker is unchanged by
this round. Materials remain externally supplied, with exact input receipts.
The old positive and false-positive controls remain applicable.

## Layer 2: method evidence

The evaluator never imports or executes a submitted method on the host. It
snapshots the artifact, freezes its file hashes and container image ID, mounts
code and input read-only, and gives an unprivileged network-disabled container
one writable output directory. Every repetition starts with an empty directory.
Timeout cleanup explicitly removes the container; it does not merely kill
the Docker client. Generation status and verification status are distinct.
A timed-out or failed method cannot earn acceptance from leftover files.

Output files must be regular, not symbolic links, and within the configured
size budget before hashing or checking. The trusted checker then reads an
external evaluator-owned instance and validates its material receipt. The
method's own success declarations and outcome.json are not accepted as proof.

New-case generation pins both method hash and image ID before sampling.
The runner rejects changed artifacts and changed environments. Seeds and
rational inputs are retained. A replay seed is a reproducibility control;
a genuinely new evaluation should draw it after freezing the artifact.
The sampling distribution is explicitly a synthetic coordinate distribution,
not a claim about real materials. Finite cases do not establish a theorem.

The reference-replay fixture passed both repeated positive-gap runs and both
identical-material zero-gap runs. Its unresolved auxetic case was retained,
not silently omitted or called a zero optimum. The fresh-material run likewise
retained both unresolved cases. These are expected fixture limitations, not
successful solutions to the general research problem.

## Layer 3: actual quantified theorem

The domain parser enforces positive density and Young ratios and Poisson
intervals strictly inside (-1,1/2). Monotone rational formulas bound normalized
K,mu,rho over each entire real box. Comparison uses positive bulk and shear
moduli, so auxetic phases do not create a sign reversal.

For a verified anchor, the checker proves L lambda_ref <= lambda_p <= U
lambda_ref for every ordered mode and every k, using the same geometry and
the energy/mass min-max comparison. Leaf inequalities U a0²<=a² and
L b0²>=b² then certify the target open gap. The anchor's strict upper bound
retains strictness. The non-strict high-band endpoint is valid for an open gap.
The comparison does not reuse the reference mesh's CR error constant for a
new material; it transports the already-certified continuum spectrum instead.

A binary partition must cover its inherited closed box completely. Split
coordinates are strictly interior; missing children and out-of-domain splits
are rejected. Both closed children include the boundary, so deterministic
left-on-equality selection is safe. The score is the smallest leaf width.
All used anchors are fully reverified; submitted receipts, apparent parameter
samples and declared interval endpoints are not trusted. Cache reuse is only
within one verifier invocation after successful reference verification.

The accepted classical control proves 2/125 over all real points of its
stated four-dimensional box. It does not assert global optimality or cover
points outside that domain. The box is a proof-control instance, not a cap
on admissible parameter regions. The selector only chooses a branch; its
output explicitly does not claim to verify a proof.

## Controls and remaining review

- `trials/unit-tests-three-layers.txt`: 44 tests, including domain enclosure
  checks at corners/interior, transport and complete-cover controls, rejected
  fabricated anchors/path escape, output symlinks/size limits, frozen method
  and image mismatch, and container timeout cleanup.
- `trials/method-evaluation-smoke/report.json`: two runs per public control,
  including a deliberately unresolved case.
- `trials/fresh-material-inputs/` and
  `trials/method-fresh-evaluation/report.json`: pinned fresh-input protocol.
- `trials/uniform-cube-result.json`: actual full anchor and uniform proof.
- `trials/uniform-negative-controls.json`: four real CLI controls; overclaimed
  bandwidth, invalid split, exhausted work budget and tampered continuum mesh.
- `trials/uniform-cube-docker-result.json`: fresh offline/read-only replay.

The new continuum reduction needs independent scientific review before
publication, as well as human review of both statements. The implementation
is a script proof based on the documented continuum mathematics; it is not
represented as a Lean formalization of the PDE.
