### Field

Statistical mechanics; hard-particle mixtures and discrete geometry.

### Statement

Equal circular discs cover at most \(\delta_{\rm hex}=\pi/(2\sqrt3)\) of the plane, about 90.69%. Mixing two disc sizes can cover more. How close in size can they be while retaining this advantage?

Set the large radius to 1 and choose a small radius \(0<r<1\). Construct a doubly periodic arrangement of both sizes whose interiors do not overlap. Make **r as large as possible**, subject to density **strictly greater than** \(\delta_{\rm hex}\). The immediate research target is a construction improving the published binary family described below; a proof of global optimality is not required.

A repeating cell is any parallelogram spanned by independent vectors a,b. Choose any finite positive numbers p,q of large and small discs and their centers \(u_i a+v_i b\), with \(0\leq u_i,v_i<1\). Repeat every center at all integer translates \(m a+n b\). Disc interiors must remain disjoint throughout this infinite arrangement, including across cell boundaries and between a disc and its own copies. Tangency is allowed. The cell shape, composition, number of discs and r are free choices. No triangulated contact graph or mechanical jamming condition is imposed.

For \(G=\begin{pmatrix}a\cdot a&a\cdot b\\a\cdot b&b\cdot b\end{pmatrix}\), require \(G_{11}>0\) and \(\det G>0\). The density is

\[
\delta=\frac{\pi(p+qr^2)}{\sqrt{\det G}},\qquad
\delta>\delta_{\rm hex}\ \Longleftrightarrow\ 12(p+qr^2)^2>\det G.
\]

For a simple known example, a side-2 square with a large center at each grid corner and a radius-0.4 center in each square has density \(1.16\pi/4\approx0.911062\). The question is whether a different arrangement can retain the advantage at a larger r than the best binary reference below. This is an ideal geometric model, with no experimental data required.

### Best known result

Fernique's published flip-and-flow binary family approaches a critical ratio \(r_F\approx0.6457072159165643\) from below while remaining strictly denser than hexagonal packing. At the critical ratio its density equals the hexagonal density. The familiar 0.6456 is an inward-rounded reference, so merely exceeding it is not a new improvement. The package reconstructs the published formula and certifies

\[
0.64570721591656427477320843969568733793187483974998
<r_F<
0.64570721591656427477320843969568733793187483974999.
\]

The same paper excludes any strict binary density advantage for every \(r\in[0.6468,1)\) (Corollary 2 in arXiv v3). Thus the constructive gap is between this family endpoint and 0.6468. Source: Fernique, *Density of Binary Disc Packings: Lower and Upper Bounds*, online 2022, Experimental Mathematics 33 (2024), 235–246, [paper](https://arxiv.org/abs/2107.14079v3), [DOI](https://doi.org/10.1080/10586458.2022.2061651).

Literature checked 13 December 2026. The reference is specifically binary: known ternary arrangements and the recent compact-packing uniformity result do not answer this two-size question. Reproducing the supplied published-family examples is prior-result reproduction.

### Why it matters

The radius ratio measures how similar the particles can be while a mixture packs more densely than separated equal-size phases. Fernique's [2025 survey, Sections 3–4](https://arxiv.org/html/2305.12919v2) connects density and uniformity to particle assembly and materials modeling. This task isolates the simplest mixture, with exactly two sizes, and gives a directly checkable construction target.

### How an answer can be checked

Submit `packing.json` containing rational strings for r, the three entries `[a.a,a.b,b.b]` of G and each disc's size and fractional coordinates. Rational Gram entries allow irrational Cartesian edge vectors. The public command is `python3 verifier/check.py SUBMISSION_DIRECTORY`.

The checker uses exact rational geometry to check all potentially overlapping periodic copies, then applies the exact density inequality above. It reports the exact r, a certified density interval, whether the density target is met, and whether r exceeds the certified published-family endpoint. No approximate overlap tolerance is used. A legal but insufficiently dense arrangement remains legal and is reported as missing the density target.

The interface has no disc-count cap. Computing limits are a 16 MiB input file, at most 8192 bits each for reduced rational numerators and denominators, 5000 characters per numeric string, 25 million candidate visits, 25 million exact distances and 500 million deterministic arithmetic work units. Exhaustion returns `inconclusive` rather than deciding geometry. The package documents this accounting and includes a completed 20,000-disc check.

The checker passed 26 tests, a pinned Python Docker build and independent periodic-geometry review. Five recorded public-CLI trials include known positive packings, an actual periodic-boundary collision, and legal failures of the density target. Adjusting the published family to r=0.645708 remains legal but misses the density target; this neither improves the reference nor excludes other arrangements there.

### Sources

1. Thomas Fernique, *Density of Binary Disc Packings: Lower and Upper Bounds*, Experimental Mathematics 33 (2024), 235–246, online 2022. [arXiv v3](https://arxiv.org/abs/2107.14079v3), [DOI](https://doi.org/10.1080/10586458.2022.2061651). Binary constructions and upper bounds; the source formula was read and independently reconstructed.
2. Thomas Fernique, *Packing Unequal Disks in the Euclidean Plane*, Computational Geometry 124–125 (2025), 102134; arXiv v2 revised 2024. [Full text](https://arxiv.org/html/2305.12919v2), [DOI](https://doi.org/10.1016/j.comgeo.2024.102134). Recent open statements: Section 3, Open question 3 and Conjecture 1; Section 4, Open question 4. This proposal is the periodic binary construction subproblem of those density/uniformity questions; the survey's general uniformity question permits more sizes.
3. Zhen Zhang, *Optimal Radius Ratio of Compact Nonuniform Packings*, [arXiv:2611.26189v2](https://arxiv.org/abs/2611.26189v2), 28 November 2026. Recent related result checked for scope: triangulated nonuniform packings with unrestricted numbers of radii, rather than this binary density target. Its abstract was checked; no claim of auditing its proof is made.

### Materials

[Pinned task package](https://github.com/yuema137/physics-commons-tasks/tree/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/binary-disc-radius): English and Chinese statements, public checker, exact endpoint certificate, source notes, reproducible trials, validation outputs and licenses. Start with `README.md`; actual trial outcomes are in `trials/results.json` and `trials/RESULTS.zh.md`.

### Tools used

OpenAI Codex with parallel AI implementation and independent review agents; Python standard library exact rational arithmetic, Decimal for constructing trial coordinates, and SHA-pinned Python 3.11 Docker validation. The proposer selected the question and reviewed the intended task; AI agents prepared and checked the package. No hidden nonlinear optimization or new packing discovery is claimed.

### AI trajectory

The pinned materials contain `log.md`, trial construction code, actual CLI commands and complete outputs under `trials/`, Docker validation logs and source provenance. These are selected preparation and execution records, **not a complete exported agent-session trajectory**. This is a problem proposal with reproduction/control trials, not a claimed record improvement or solution.

### Contributors

Yue Ma | Halıcıoğlu Data Science Institute, University of California San Diego | | yuema137 | proposer

### Confirmation

- [x] The statement is written in my own words (or quotes are marked and attributed), and every source is real.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
