# Literature and the numerical reference

Literature checked 2026-12-13.

## Two sizes, density, and uniformity

Thomas Fernique, *Density of Binary Disc Packings: Lower and Upper Bounds*,
Experimental Mathematics 33 (2024), 235–246; online 19 May 2022.

* DOI: https://doi.org/10.1080/10586458.2022.2061651
* Author version, v3: https://arxiv.org/abs/2107.14079v3
* Author PDF: https://lipn.univ-paris13.fr/~fernique/info/bounds.pdf
* Ancillary formula used for reconstruction:
  https://arxiv.org/src/2107.14079v3/anc/lower_bound.sage

Corollary 2 (arXiv v3) proves that binary packing cannot improve on the equal-disc
hexagonal density for any radius ratio in [0.6468,1). It also gives a
strictly better construction throughout [0.6276,0.6456]. The latter endpoint
is an inward-rounded decimal, not the exact crossing of the construction.
Section 2 and the ancillary worksheet describe the periodic flip-and-flow
families. Section 4, Figure 9 conjectures that the depicted lower bound is
tight near the largest triangulated binary ratio.

The package reconstructs the rightmost binary branch and isolates its HCP
crossing at r_F approximately 0.6457072159165642747732084396956873. The
derivation and exact interval certificate are in `verification.md` and
`tests/reference_endpoint.py`. This is evaluation of a published family,
not a new packing search. In particular, an r between 0.6456 and r_F
must not be reported as beating that family.

Thomas Fernique, *Packing Unequal Disks in the Euclidean Plane*,
Computational Geometry 124–125 (2025), 102134.

* DOI: https://doi.org/10.1016/j.comgeo.2024.102134
* Author version, v2: https://arxiv.org/abs/2305.12919v2

Sections 3–4 discuss material-science interpretations of disc density,
the ratio of smallest to largest radii, and the still-open questions about
the densest and most uniform arrangements. Figure 6 illustrates the binary
family used here; Section 4 lists its historical uniformity near 0.6457.
The survey's general uniformity problem permits more than two sizes.
This task deliberately asks the binary subproblem.

## A recent result with a different domain

Zhen Zhang, *Optimal Radius Ratio of Compact Nonuniform Packings*,
arXiv:2611.26189v2 (28 November 2026).

* https://arxiv.org/abs/2611.26189v2

The abstract reports a proof of optimal uniformity approximately 0.651050
for nonuniform packings with triangulated tangency graph, with no bound on
the number of radii. It identifies a particular ternary packing. The result
does not supply a two-size, nontriangulated packing denser than HCP above
the binary comparison r_F. Its number is not the reference for this task.

## Relation to other tasks

OpenPhysics previously included a three-dimensional binary-sphere task
at fixed radius ratios. The current task changes the size ratio itself,
in two dimensions, under a fixed and meaningful density threshold.
Lowest-density jammed packings and densest regular-tetrahedron packings
also ask different geometric questions.

The creator search found no direct later resolution of this particular
binary threshold. The machine comparison is specifically to the cited
flip-and-flow endpoint; a claim about the newest published record should
also receive a literature check at submission time.
