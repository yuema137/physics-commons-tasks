# A method that adapts to the material input

## Scientific question and checked deliverables

The main checked deliverable is a construction for an externally supplied
material pair: geometry, interval and certificate. A construction entry may
be submitted independently, without a reusable program or a universal proof.
Compare its certified width only against the same material input.

A reusable-method entry adds the program, complete cross-material case record
and a physical explanation. Replay and scientific review assess this broader
contribution; the checker still certifies each output separately.

The separate [uniform guarantee task](../proof-task/task.md) now specifies
one such theorem: every real material parameter in the evaluator's box
receives a design with relative gap at least G. Its exact checker verifies
reference designs, parameter coverage and energy/mass transfer bounds.
It has no bearing on acceptance of an individual construction entry.
A global-optimality theorem is stronger and remains a separate direction.

The research question is how to choose a periodic structure from the two
materials' parameters, rather than how to optimize one fixed pair. The
method can change its topology, lattice, phase fractions, band index and
numerical proof strategy as the input changes. It need not return one fixed
geometry. The admissible geometry and material domains are those in task.md.

Supply `method/design.py`, `method/README.md`, and a scientific explanation
of the design rule or optimization procedure. The running interface is

    python3 method/design.py --instance INSTANCE_JSON --output OUTPUT_DIRECTORY

Record required software, launch command, hardware, random seeds and search
budgets. Keep the same program and configuration across a stated evaluation
suite; the program can choose its own internal settings based on the input.
An improved method can be a new version, evaluated again on the whole suite.

The checker does not execute submitted design code. Generation happens in a
separately managed research environment; the checker reads only the material
instance and the resulting geometry and certificate. The independent command
for each output is

    python3 verifier/check.py OUTPUT_DIRECTORY --instance INSTANCE_JSON

A valid positive result guarantees the continuous all-direction, all-mode
gap for that input. It does not establish that the procedure would return a
valid answer for untested inputs, or that any output is globally optimal.
A universal correctness or optimality theorem is a separate theoretical
extension. Neither is an additional requirement on construction entries.

## Coverage and comparisons

Retain a record for every material input attempted. Report material values,
geometry, certified width, design cost, verification cost and outcome. Do
not drop failures, resource exhaustion or cases with no certified positive
gap. Such a case is unresolved unless a separate absence theorem applies.
For identical material triples, the built-in homogeneous plane-wave argument
certifies zero optimal width; see format.md.

Compare certified widths for the same material input. Do not pool different
pairs into a claim about universal superiority. A chosen suite may be
extended with new pairs, preserving previous results and identifying the
suite version. The five bundled cases are starting controls, not a finite
replacement for the general material domain. They do not all have known
positive-gap geometries, and this task package does not claim to supply a
solution to the universal design problem.

The supplied replay helper takes an evaluator-owned suite manifest and a
root directory with one output directory per case id:

    python3 tools/check_material_suite.py instances/review-suite.json OUTPUTS_ROOT

It reports every listed case, including missing outputs. It never substitutes
an output's material choices for the evaluator's instance. There is no
aggregate cross-material score. It returns exit code 0 only when every
listed certificate is accepted; acceptance is limited to the listed cases.

The manifest format is

    {"cases":[{"id":"epoxy-wc","instance":"epoxy-wc.json"}, ...]}

Instance paths are relative to the manifest. To include a new material pair,
add its input JSON and a new unique case id. No geometry grid, fraction,
Poisson-ratio sign or band-index restriction is introduced by the suite.

## Reference cases and provenance

`epoxy-wc.json` retains the exact values from Lu et al. (2017); the classic
cube control supplies a complete accepted positive-gap certificate for it.
The other inputs are synthetic stable elastic parameter sets: identical,
auxetic, near-incompressible and high-contrast. They exercise different parts
of the mathematical domain. They are not newly measured materials.

The homogeneous zero-gap example is in `examples/identical-materials`.
Its certificate proves that no arrangement of this identical pair can create
a positive complete gap. An unsuccessful search on an unequal pair cannot
use that certificate.

## Complete replay protocol

Use [method-evaluation.md](method-evaluation.md) for the implemented Docker
runner, repeated trials, frozen method/image hashes, fresh rational material
inputs, resource outcomes and complete per-case reports. This complements
check_material_suite.py, which checks already-generated outputs only.
