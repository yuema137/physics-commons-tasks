# PC-2675 · r1 · partial result

**English translation.** Read [proof.md](proof.md) alongside the [redacted Chinese source](original-zh.txt). The Chinese mathematical text controls. [Sources and prior results](SOURCES.md) and the [retrospective log](log.md) are separate from the proof.

For finite-range translation-invariant multiband hopping in dimension at least two, the first result gives a deterministic shape-independent weak law at fixed nonzero onsite amplitude, followed by a shape-independent weak limit as that amplitude tends to zero. It applies separately to independent cell scalars and independent orbital coordinates. It does not equate their laws. The second result identifies the Bloch law and clean Amoeba support only for independent orbital coordinates and transpose reciprocity in that same basis, including the intracell block.

The domains are prescribed, not chosen from the noise. They have volume at least a fixed positive multiple of the scale to the power d, bounding cubes of side O(L) and negligible relative boundary at each fixed thickness. Restrict one infinite field to the open whole-cell compressions. The almost-sure assertion is per sequence and per fixed amplitude. Neither a simultaneous limit nor general pure-critical support identification is claimed.

## Reading and version map

Line 1 of the Chinese file is a neutral replacement for the attribution header. Lines 2–45 retain the source bytes and numbering. Sections 2 and 3 specify which logarithms the moment bounds apply to. The two theorem statements are unchanged.

| Chinese lines | English location | Check |
|---|---|---|
| 2–8 | §1 | Fix the noise scheme; order of limits; same-basis condition in II. |
| 10–16 | §2 | Conditional group deletion and packing the complement without cutting the domain. |
| 18 | §3 | Resample whole groups; summability uses d at least two. |
| 20–24 | §4, first paragraph | Complex amplitude and circular means, not monotonicity on the real axis. |
| 26–30 | §4, remainder | Uniform phase modulus; local integrability and distributional Laplacian. |
| 32 | §5, first paragraph | The square identity is only for distinct j and k; use the direct diagonal tail otherwise. |
| 34–36 | §5, remainder | Periodic comparison after the volume limit; no normality assumption. |
| 38 | §6 | Simultaneous inversion and the full determinant, not bandwise components. |
| 40–45 | Sources and §1 | The original bibliography is historical. The annotated references add the disposition of 2164, Goel v5 §8 and an accessible order-map statement. |

## Reproduction

From this directory run `shasum -a 256 -c SHA256SUMS`. The main argument is analytic; it requires no numerical dataset. Follow §§2–4 before applying the extra hypotheses of §§5–6. See [independent checks](review/README.md) for optional Lean instructions. Those checks do not establish a platform verdict.
