# Literature and overlap check

Search date: 2026-12-13. Sources below were opened during preparation;
where only an abstract or publisher summary was accessible, that is stated.
No claim is made that the search is exhaustive.

## Inspiration

IYPT 2027, problem 1, "Invent yourself: Pinhole sunglasses":
https://iypt.org/iypt-2027-problems/

This package isolates a mathematical aperture-design question from that
experimental prompt. It does not claim authorship of the original IYPT idea
or imply IYPT endorsement.

## Closest sources

1. M. Abolhassani and A. Akbari (2015), "Optical transfer function analysis
   of single pinhole glasses," European Journal of Physics 36, 065015.
   DOI: https://doi.org/10.1088/0143-0807/36/6/065015
   Publisher abstract inspected. Studies single circular pinholes and their
   image-quality/diameter tradeoff, not the proposed arbitrary multi-circle
   fixed-area global optimization.

2. S. Bonaque-González, S. Ríos-Rodríguez and N. López-Gil (2016),
   "Improving vision by pupil masking," Biomedical Optics Express 7,
   2538–2550. DOI: https://doi.org/10.1364/BOE.7.002538
   Full text inspected, especially §2.1:
   https://portalciencia.ull.es/documentos/5e3c3bc329995246bbf60331/f/6967d14a08868e7e6bd65f4b.pdf
   Optimizes a binary pupil using a visual MTF-derived metric and ocular
   aberrations. The allowed outputs are single apertures, without interior
   opaque islands, subject to minimum area; the procedure can adjust focus.
   These constraints and objective differ from fixed pure defocus, exact
   total area, disconnected circular holes and encircled energy. Its
   region-growing numerical algorithm is not a proof of our global optimum.

3. W. S. Kim, I. K. Park, Y. K. Park and Y. S. Chun (2017),
   "Comparison of Objective and Subjective Changes Induced by
   Multiple-Pinhole Glasses and Single-Pinhole Glasses," Journal of Korean
   Medical Science 32, 850–857.
   DOI: https://doi.org/10.3346/jkms.2017.32.5.850
   Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC5383620/
   Compares physical glasses with the same individual hole sizes. This is
   not an exact equal-total-transmission global design result.

4. M. Masoudifar and H. R. Pourreza (2017), "Analysis and design of coded
   apertures for defocus deblurring based on imaging system properties and
   optical features," IET Image Processing 11, 1123–1134.
   DOI/full text: https://doi.org/10.1049/iet-ipr.2015.0831
   https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/iet-ipr.2015.0831
   Full text inspected. This paper already compares coded masks against
   circular apertures of **equal throughput**. Thus that comparison alone
   is not new. Its main goal involves digital deblurring and scene/noise/
   sensor-dependent quality, rather than direct-image encircled energy.
   Its numerical patterns do not establish our unrestricted-circle optimum.

5. P. S. Idell (1987), "Design of optimal imaging concentrators for
   partially coherent sources: ratio of encircled energy criterion,"
   Journal of the Optical Society of America A 4, 1911–1918.
   DOI: https://doi.org/10.1364/JOSAA.4.001911
   Publisher abstract inspected:
   https://opg.optica.org/josaa/abstract.cfm?uri=josaa-4-10-1911
   Gives a generalized Fredholm integral equation for an optimal pupil
   weighting. This is important classical prior art on the objective itself.
   Arbitrary spatial amplitude weighting is not the same admissible class
   as an indicator of disjoint circles with fixed total area. Whether
   its methods provide a sharp bound for our class needs review; we do not
   claim it is irrelevant or that binary constraints automatically prove novelty.

6. A. Carlotti, R. Vanderbei and N. J. Kasdin (2011), "Optimal pupil
   apodizations for arbitrary apertures."
   Abstract inspected: https://arxiv.org/abs/1108.4050
   Studies two-dimensional pupil apodizations and prescribed high-contrast
   regions, with designs tending toward binary transmission. These are
   related optimization methods, but the abstract does not give the stated
   fixed-area defocused encircled-energy optimum.

## Search conclusion and limits

We did not locate a numerical optimum or global optimality theorem for the
**exact proposed instance**, beta=8, collection radius s=2, area pi/4,
arbitrary finite disjoint circular holes in a unit pupil. These numbers are
new proposal-defined parameters; there is no established same-instance
published record to claim a solver has beaten.

This is proposed as a newly formulated optical-design question whose
novelty and significance should be assessed during intake, not as a named
historical conjecture explicitly stated open in a recent paper. The issue
form requests such a recent open-status source; we explicitly disclose
that no such source for this exact formulation was found, rather than
mislabeling a related paper as one.

Checking only for a matching parameter triple cannot establish research
novelty: a general theorem or a readily applicable known algorithm could
already cover the instance. This remains a review question.

Red-team scope correction: `design-class.md` shows that, without a minimum
hole radius or a count cap, the finite-circle supremum equals the supremum
for all measurable fixed-area binary pupil masks. General binary-mask
optimality results therefore cannot be dismissed on the basis of circle
geometry. This does not make arbitrary continuous-amplitude or complex-
transmission optima automatically feasible in the stated binary class.

## Commons overlap search

The downloaded Founding Collection and own-problem catalogs were keyword
searched for pinhole, coded aperture, pupil mask/apodization and encircled
energy. No direct title/statement match was found. On 2026-12-13 GitHub issue
search returned zero matches for:

    repo:OpenRSI-Foundation/physics-commons is:issue
    (pinhole OR "encircled energy" OR "pupil mask")

Public search link:
https://github.com/OpenRSI-Foundation/physics-commons/issues?q=is%3Aissue+pinhole

Keyword searches are preliminary overlap checks; they do not exclude
semantically related problems phrased differently.
