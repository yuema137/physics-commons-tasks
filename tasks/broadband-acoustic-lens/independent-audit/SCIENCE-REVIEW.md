# Independent scientific-scope review — #890 local reformulation

Date: 2026-12-15. Reviewer: independent granular_redteam agent. Read-only review of TASK.zh.md, LITERATURE.md, BENCHMARKS.zh.md and REVIEW-REPLY.md. No optimization, propagation replay or FE run was performed. The interval-control arithmetic has a separate reviewer; this report does not replace that audit.

**Recommendation: ready for human review of the proposed direction; not yet ready for release of the scored task.** The physical motivation is coherent, the new objective is mathematically explicit, and the manuscript does not conceal established holography work. The remaining release work is already identified by the authors: the arbitrary-polygon checker and a frozen strong comparison artifact with a full public replay. No new PDE solver or global-optimality theorem is needed.

## 1. Application and model

The fixed-receiving-hardware scan proposal follows naturally from the cited apparatus. Clement et al. explicitly mounted target, lens and receiver on one positioning system and moved them together. Fixing lens and receiver while scanning the small scatterer is a distinct apparatus constraint with an ordinary engineering purpose. It is not a fabricated uncertainty distribution or a medical-device specification. TASK correctly identifies 9×1 mm and 360–440 kHz as chosen design conditions, and treats source strength as the same in each independent single-source test. [Clement author manuscript, Section IV](https://arxiv.org/pdf/1410.6451).

The transfer-function question should remain distinct from reconstructing an entire unknown acoustic field: actual scattering strength/directivity and calibration are outside the ideal point-source model. The current draft largely respects that boundary. The fixed on-axis no-aperture denominator avoids rewarding a nearly zero off-axis denominator. It also means an off-axis score must not be described as the same-position insertion gain.

The added source phase is consistent with two Fresnel legs after removing a source-only global phase. A noncircular source rectangle removes the former full rotational invariance, so radial aperture density alone cannot determine all responses. This does not prove a hard optimization problem or exclude another short reduction.

**Minimal addition:** mention acoustic reciprocity explicitly. Known transmitting line/multipoint holograms can guide receiving designs; reversing propagation is not itself a novelty. The finite coherent receiver corresponds to a specified coherent disk illumination in the reciprocal problem. The present distinction is the complete combination of source/receiver geometry, binary area budget, continuous band and continuous worst-position criterion.

## 2. Prior work and the narrow target

The 2016 Brown et al. work already includes binary-amplitude line, square and multiple-focus fields, with ray-based construction and direct binary search. Its broadband source is driven with pulse trains at the design frequency. Thus neither creating a line nor applying binary search is a new capability here. The draft acknowledges this and actually tests adapted methods. [Author abstract/manuscript](https://pubmed.ncbi.nlm.nih.gov/27106311/), [UCL manuscript](https://discovery.ucl.ac.uk/id/eprint/1489762/1/JOURN_26_2016_Brown_JASA_BinaryAmplitudeHolograms.pdf).

Hu et al. demonstrate dual-frequency underwater binary aperture holography using an accumulation algorithm and drilled plates. The publisher description concerns two prescribed frequencies and image patterns; it does not establish the exact continuous position–frequency minimum for this instance. [Publisher article and section summaries](https://www.sciencedirect.com/science/article/abs/pii/S0041624X26000934).

The 2026 Yao et al. author abstract describes a quadratic-phase slitted/phase-grating metalens that maps incidence-angle changes to transverse focal shifts. That is established broad-FOV focusing, not evidence that a single fixed finite receiver receives the whole specified scan strip through a pure amplitude mask at the optimum stated here. [Author preprint abstract](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6596912).

These sources do not show that the **particular** proposed benchmark has already been narrowly solved. This is a bounded conclusion from the inspected primary descriptions, not an exhaustive novelty certificate. The most defensible claim is a clearly specified quantitative improvement target, rather than a first-ever wide-field/line-focus idea or a proven difficult open problem.

## 3. What the inexpensive optimization does and does not establish

Two LP initializations reaching similar values quickly suggests a reproducible local design family or basin. It does not distinguish a near-global optimum from an optimizer that repeatedly finds the same local solution. Grid refinement, the binary area projection, training scenes and dense test scenes must remain identified as numerical stages.

The two-scenario phase-dual probe is loose. A probe value near 17.18 versus constructions near 5.48 means that particular bound did not close the gap; it does not show that a multi-scenario or higher-rank certificate cannot close it cheaply. Likewise, the numerical ring value near 2.465 is not an upper bound for every ring mask. Current documentation makes these distinctions correctly.

The remaining research contribution may be a modest improvement obtainable by standard optimization. That is not a correctness defect, but it is a legitimate difficulty/fit question for the human reviewers. No hardness theorem is necessary. Avoid wording that converts the failure of one probe into evidence of substantial intrinsic difficulty.

## 4. Completion and the frozen reference

TASK's proposed rule is sound: a candidate completes the construction objective only if its continuous-domain lower bound exceeds the frozen reference's continuous-domain upper bound. Geometry validity, a high sampled minimum, reproducing the reference, or exhausting resources must not count as completion. A reference's upper endpoint is an upper bound for **that design's minimum**, not a global optimum bound. No positive newly discovered design is required just to publish a sound comparison task.

Two concrete release details remain:

1. Freeze actual geometry bytes, source/instance identity and the reference verifier receipt together. The reference must be evaluator-owned; submission fields cannot replace its threshold. Equal or overlapping certified intervals are not strict improvement. Keep verifier correctness controls distinct from research discoveries.
2. Before choosing the final artifact, reconcile the existing 192-resolution LP candidate with the certified 128 control. The 192 sampled value (~5.4848) exceeds the 128 design's certified upper endpoint (~5.4624). Sampling alone does not establish a stronger continuous design, but this is a concrete existing candidate that should not silently be omitted. Apply the same continuous verifier to the strongest available candidate(s), or state the reason for retaining another artifact. This is not a demand to prove the strongest design globally optimal.

The current 128 interval is about [4.8911, 5.4624]. It is a useful full-domain feasibility control. A tighter reference enclosure can improve sensitivity to small true improvements, but the current upper endpoint is already a conservative threshold; width alone does not create false acceptance.

## Conclusion and exact boundary

The proposed application and mathematical scope are suitable for human discussion now. I found no requirement to add full-wave PDE verification, manufacturing mechanics or a global-optimality proof to make this stated ideal-model task honest. Release should follow completion and independent replay of the general geometry/comparison path, the reference reconciliation above, and the small reciprocity clarification. This report does not certify the unpublished checker or claim the optimum is unknown in all literature.

## Bounded closure note — 2026-12-15

The two scientific-scope recommendations have been addressed in the current drafts. TASK in both languages, LITERATURE and REVIEW-REPLY now explicitly state acoustic reciprocity and avoid making receive-versus-transmit the novelty claim.

The local comparison now uses the existing 192-resolution geometry. I checked `comparison.json` against its NPZ, exported polygon data, continuous receipt and point-witness receipt: all four recorded hashes match the current files. The continuous receipt supplies a whole-domain lower bound about 4.00694; the separate explicit point at f=360 kHz, source (81/40 mm, 1/2 mm) supplies a minimum **upper** bound about 5.48478883496. The point lower bound is explicitly not promoted to a continuous minimum lower bound. The exact threshold `5484789/1000000` lies above that upper endpoint, so a candidate continuous lower bound strictly above this threshold suffices for strict improvement over the local reference.

This closes the specific concern that the weaker 128 reference was being retained while a stronger existing candidate was ignored. It does not certify optimality of the 192 reference or the new point arithmetic; the latter remains assigned to the mathematical reviewer. The comparison file itself correctly remains local-for-human-review. The status remains **ready for human review; release pending the general submission worker/comparator and its final independent replay**. No propagation or optimization was rerun for this closure note.
