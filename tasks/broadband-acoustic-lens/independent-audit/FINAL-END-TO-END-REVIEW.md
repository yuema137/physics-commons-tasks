# Final independent end-to-end review — #890 reformulation

2026-12-15. **Recommendation: ready to present the completed local revision for human re-review/resubmission. No remaining verifier blocker was found within the stated thin-screen Fresnel model and frozen comparison task.** This is not a claim of global optimality, intrinsic computational hardness or experimental device performance.

This review covers the complete new intake/geometry/integral/comparison/worker path, rather than relying only on the older square-control arithmetic audit. No full-wave FE, optimization or repeat of the historical 33-second control was run.

## Frozen implementation and actual checks

The final worker is image `sha256:78315cfea7e7ae2732a97a83958e45a772e0c92c77e07c70b4ec22ddbfc4b35f`.

I checked every entry in `general-controls/final-worker-source-hashes.json`: all 13 entries match the current files. The complete generic reference Docker receipt reports the same five runtime source hashes, comparison hash and JSON input hash. My post-fix independent unit/pipeline replay uses the same final four verifier sources, unchanged before/after the run.

Independent work performed:

- Ran all **20 geometry/pipeline tests** after the final completion-exit change: all passed. Full log and source binding are saved in `end-to-end-tests.json`.
- Added a separate adversarial example: an asymmetric aperture with an off-centre hole but an exactly reflection-symmetric integration cover, plus forged score/completion/threshold fields. The checker recomputed omitted area `83/99`, returned lower bound zero, and did not award completion. Overlapping rectangle and hidden-hole cover variants were rejected.
- Executed the **final pinned Docker entrypoint** independently on its forged-score control, with no network, read-only root/input, unprivileged image user, one CPU, 2 GiB memory, pids limit and dropped capabilities. It returned exit **1**, `task_completed:false`, `improvement_verified:false`, its independently computed lower bound zero and the evaluator's exact threshold. Candidate claims did not cross the authority boundary. Runtime source/comparison/input hashes matched the final record.
- Independently read back the creator reference from NPZ centres/mask, exported rational polygons and generic rectangle JSON. All encode the same **9,216 cells of exact side 1/96, total area 1**.
- Inspected the owner's final full generic reference replay and seven final Docker controls. The full run covered all 65 frequency slabs and 81×13 source cells, returned `[4.006937988017922, 5.514158320117792]` in 21.124 seconds and exit 1: reproducing the reference is not a research improvement. All seven controls have the final image ID and expected nonzero exits for incomplete answers.

## Mathematical and geometric path

Contours are checked with exact rational arithmetic for self-intersections, adjacent backtracking and inter-contour contact. Disjoint boundary components form a nesting forest, with parity distinguishing openings, holes and islands. Rectangle unions reject overlapping interiors. Area normalization is by the actual alternating opening area B; support tests check the scaled aperture against the unit disk.

An integration cover is not trusted merely because its corners look admissible. For contours, every contour segment is excluded from each cover cell's open interior, including a complete hidden hole, followed by an interior parity check. For rectangle unions, exact intersection area verifies inclusion. Disjoint cover area gives an exact missing normalized area eta. Its value and derivative errors are charged, so a deliberately poor cover can only weaken a certificate.

Reflection acceleration is justified for the cover; the full aperture itself need not be symmetric. Uniform eta errors cover the omitted asymmetric part at either signed source position. The additional asymmetric-hole control tests that distinction. Coordinates and weights consistently use division by sqrt(B) and B.

The general source kernel retains both complex source phase factors. Source and frequency derivatives include the corresponding terms; the spatial Gauss and receiver-series bounds are carried with the missing-area error. The fixed domain lies within the kernel's global frequency, position and gauged-phase bounds. The lower amplitude is squared inside Arb only after a positivity check; binary64 export is directed outward and non-finite endpoints cannot award a result. Pointwise upper bounds are used only as upper bounds for the continuous minimum. The fixed on-axis denominator and finite coherent receiving face remain those of the published task definition.

The arbitrary-contour input is therefore not silently reduced to the creator's pixel controls. Automatic dyadic cover depth and quadrature counts control proof sharpness/resources, not the admissible opening shapes.

## Completion and worker authority

The only completion test is the computed continuous-domain lower bound strictly exceeding `5484789/1000000`. The comparison artifact pins the strongest available creator reference and its geometric/receipt identities. Submitted scores and thresholds are ignored. Equal, overlapping, invalid, exhausted or failed checks never complete the task.

**A concrete integration defect was found and repaired during this review.** Initially the CLI returned exit 0 whenever an integral enclosure completed, including reference reproduction. Both worker and outer entrypoint now return exit 0 only when `task_completed` is true. Completed but unimproved enclosures return exit 1; resource/checker failures return exit 2. The final tests and my independent final-image control verify that repair. The retained `status=continuous_minimum_enclosed` is an enclosure diagnostic, not a completion flag.

Submitted data is read under a 1 MiB cap; duplicate JSON fields and non-finite JSON constants are rejected. Linux worker limits are 2 GiB address space and 600 CPU seconds, with outer wall timeout at most 900 seconds. The image installs only the frozen runtime dependency python-flint; NumPy/SciPy remain proposer/test dependencies. Runtime uses the extracted pure Arb kernel. The container's immutable evaluator files and input-only read-only mount preserve the separation between candidate geometry and comparison authority. This local audit does not stand in for a future hosting service's deployment configuration.

## Scope and publication language

The revised bilingual task naturally follows the documented moving-target apparatus and explicitly acknowledges line/multipoint, multifrequency and wide-field prior art plus acoustic reciprocity. The new object is the specified continuous source-strip/frequency maximin under a single fixed finite receiver and binary area budget. It does not claim receive-versus-transmit alone is new.

Fast LP convergence and the loose two-scenario dual probe do not establish difficulty, uniqueness, optimality or absence of another short solution. Whether this quantitative improvement target has the desired research difficulty remains an appropriate human review question. It is not a missing correctness proof that should be replaced with an unrelated PDE or global-optimality gate.

The strongest 192 reference is now reconciled and bound; its explicit-point certificate upper bounds that design's minimum, not the unrestricted optimum. A newly discovered improved design is not required to validate and submit the question. No such discovery was claimed in this review.

The general worker and completion interface are now implemented and exercised, closing the prior “human discussion only because intake was unfinished” boundary. My recommendation is to submit the local reformulation and these evidence records for human re-review. No online edit, comment or publication was performed by this reviewer.
