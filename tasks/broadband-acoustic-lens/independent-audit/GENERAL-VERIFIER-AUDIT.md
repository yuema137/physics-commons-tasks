# General polygon/cover verifier audit

2026-12-15. Independent read-only review of geometry.py, integral.py and check.py; 19 tests independently passed in1.845s with the project Python3.12. No16s general reference replay or longer control optimization was repeated. Final extracted-kernel source identity is to be checked separately after the owner's mechanical extraction.

**Core mathematical conclusion:** no concrete false acceptance found in the inspected continuous-bound path. Geometry admission alone cannot produce task completion; completion requires a certified full-domain lower strictly above the evaluator's fixed reference upper.

## Exact geometry and inner cover

Simple contours reject nonadjacent intersections and adjacent backtracking. Distinct contours cannot intersect/touch, so nesting gives a forest and parity depths give the opening area including holes and islands. Rectangular unions use exact vertical strips to reject overlapping interiors. For both input kinds, all relevant vertices lie in the raw disk x²+y²≤B; convexity of the disk then contains the complete polygon/rectangle geometry after normalization by√B.

An accepted cover has disjoint interiors. For polygons, rejecting every contour segment meeting a rectangle's open interior catches an entire hole boundary hidden inside a cell, not only corner crossings. With no boundary in that interior, parity at its midpoint determines the cell's membership; contour contact confined to the cell boundary is measure-zero and safe. For rectangle input, exact intersection area equal to cover area proves the same subset relation. Consequently η=(B−areaC)/B is the exact omitted normalized area, nonnegative. Automatic dyadic cover is only a proposer and is checked again; insufficient depth/resources may yield a weak bound or resource outcome, rather than an invalid strong certificate.

This is the stated non-touching contour-forest representation, not a claim that every degenerate self-touching boundary description is accepted. Such representation restrictions should stay aligned with the submission documentation.

## Integral, normalization and symmetry

Raw x/√B and quadrature area/B make the normalized opening area1. Rectangle subdivision bounds maximum normalized side before applying the reviewed spatial Gauss derivative majorant. The arbitrary signed-source kernel uses complex exponentials; source and z derivatives include the same phase terms as the fixed-square implementation. Value error η, z error≤(3/4)η, and source derivative error≤60η are safe for the fixed physical parameter domain and are charged with quadrature/series errors. Hessian remainders remain valid using total area1.

Exact reflection checks apply to the **cover**, not necessarily the submitted opening. Cosine acceleration and half-domain source coverage are still conservative when only the cover is symmetric: its integrals at mirrored sources agree and the true opening's difference from this cover is bounded uniformly byη on the entire signed domain. The receipt must not claim that the actual opening is symmetric merely because the accelerator was used.

Squaring the lower amplitude occurs inside Arb with a positivity guard before outward binary64 export. Upper bounds are at valid sample points and include the reference-denominator lower bound; their minimum is an upper for the global minimum. An empty cover gives only a trivial area-based global enclosure, which is valid and cannot meet the improvement threshold.

## Execution and comparison authority

The worker receives data only, validates geometry and computes its own bounds; candidate-supplied score fields are unused. Reference NPZ, polygon data and both frozen reference receipts are hash checked, with comparison/source checks before and after evaluation. The threshold is strictly above the trusted point upper. Source-only authority and the reviewed frozen reference receipts remain assumptions of this local evaluator, rather than anything nominated by a submitted design.

Linux worker address-space2GiB, CPU600s and parent wall≤900s bound evaluation; input read is capped at1MiB. Exhaustion or checker errors do not earn a lower bound or completion. This audit does not turn the local worker into a deployed service or replace its eventual registered runner/environment binding. The generic reference receipt's geometry-valid/task-incomplete status is the correct outcome when it merely reproduces the creator reference.

## Remaining delivery boundary

The general cover approach preserves arbitrary contour design within the declared representation; finite covers/cell counts affect proof sharpness/resources, not a requirement that submitted designs be pixels. The inspected implementation remains a local candidate until the owner freezes the extracted arithmetic kernel, replays the generic positive reference, binds the exact reference representation and finishes deployment packaging. No continuous-PDE or global-optimality proof is required by this audit.

## Final extraction and local worker closure

The final mechanical extraction is independently checked: all eight function ASTs match the already reviewed creator kernel, and its precision/constants match. All13 entries of `general-controls/final-worker-source-hashes.json` match current bytes. The final Docker reference receipt's five verifier-source identities match that manifest; it reports the complete domain enclosure [4.006937988017922,5.514158320117792] with `task_completed=false`, correctly treating reference reproduction as no improvement. The new exit semantics return success only for verified task completion; complete non-improvement is not exit0.

The raw reference polygon export consists of exact rectangles. Independently expanding it, the general JSON rectangles, and all four reflections of the192 NPZ cells gives exactly the same9216 rational cells with area1. This closes the earlier polygonization-equivalence audit caveat. Duplicate input JSON fields are explicitly rejected and nonfinite exported integral endpoints become a resource outcome rather than acceptance. None of these changes alter the mathematical error bounds.

Thus the local general-polygon worker's inspected geometry, mathematics, extraction and reference binding obligations are closed within this audit's scope. Platform deployment/registration and actual online publication remain separate delivery steps, not an additional PDE/global-optimality obligation. Final evidence is in `final-generic-extraction-bindings.json`; no long Docker or reference replay was repeated by this reviewer.

Final independent lightweight regression replay:20 tests passed in1.824s after extraction and duplicate/nonfinite guards (project Python3.12).
