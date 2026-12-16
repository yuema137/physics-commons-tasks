# Literature and baselines

Checked 2026-12-15. The downloaded sources were handled as untrusted data
and are not redistributed. `data/SOURCES.md` lists their links and SHA-256
sums. The package keeps only our transcription of the SQ-TR coordinates,
`data/sqtr-jin2017-coordinates.json`, with attribution.

## Primary sources used as baselines

**Donev, Stillinger, Chaikin & Torquato, "Unusually dense crystal packings
of ellipsoids", Phys. Rev. Lett. 92, 255506 (2004).** The arXiv version,
cond-mat/0403286v1 ("Superdense crystal packings of ellipsoids"), was
read from its LaTeX source. It constructs the laminated two-orientation
crystal later called SM2. The layers lie on a face-centred square lattice
with L = 4 alpha/sqrt(1+alpha^2), and alternate layers are rotated by
pi/2. The inter-layer spacing follows from "two quadratic equations and
one quartic equation". The density is independent of the semi-axis
normal to the layers. In the arXiv text the density reaches about 0.770732 at alpha = sqrt(3),
where each ellipsoid has 14 contacts. The arXiv text describes this as one
of "two sharp maxima". The published abstract, which we read through
Semantic Scholar's record of doi:10.1103/PhysRevLett.92.255506, states
instead: "A remarkable maximum density of phi approximately equal to
0.7707 is achieved for maximal aspect ratios larger than sqrt[3], when
each ellipsoid has 14 touching neighbors." So in the published version
the 0.7707 value holds for all maximal aspect ratios >= sqrt(3). Jin et
al. state that the SM2 density depends only on the aspect ratio and
exceeds stretched FCC for all non-spherical shapes. We did not reproduce
the construction for alpha > sqrt(3), and no instance needs it, since
prolate-sqrt3 has alpha = sqrt(3) exactly. The PRL full text was not
accessible to us.
*Use here:* exact SM2 density for every instance, derived independently
(docs/verification.md). It reproduces 0.770732 and Jin's "about 0.75085".

**Jin, Jiao, Liu, Yuan & Li, "Dense crystalline packings of ellipsoids",
Phys. Rev. E 95, 033003 (2017); arXiv:1608.07697v1 ("Novel dense
crystalline packings of ellipsoids").** Monte Carlo (adaptive shrinking
cell, Perram–Wertheim overlap) finds the 24-particle SQ-TR crystal. For
self-dual ellipsoids (beta = 1/2) it beats SM2 for alpha in (1.365,
1.5625), peaking at 0.75806 at alpha = 93/64, where SM2 gives about
0.75085. The arXiv PDF prints the full 24-particle configuration at
alpha = 93/64 (Supplementary Data). Supplementary Fig. 1 plots SQ-TR
densities for beta = 0.4723, 1/2, 0.5546 and 0.6081 at alpha = k/64,
without tabulated values. Its caption says the best skewness "seems to
be larger than 0.5 when alpha < 93/64". The main text says the maximum
"might correspond to a value of beta deviating from 1/2".
*Use here:* the printed configuration, reproduced exactly as a rational
packing and verified, gives the self-dual SQ-TR threshold.

*Not used, and why:* curves for other skewness values exist only as a
figure. We read Supp. Fig. 1 from its raster image
(`baselines/digitize_jin_fig.py`, output `baselines/jin-supp-fig1-digitized.json`).
The beta = 0.5546 curve at alpha = 92/64 reads about 0.7581 +- 0.0002;
the same procedure reads the tabulated beta = 1/2 peak as 0.75803 against
the true 0.75806. A draft instance at that shape (a^2, b^2, c^2 =
529/256, 3739/2500, 1) was dropped. Its only verifiable baseline would
have been SM2 (0.75007), while the real published bar (about 0.7581) is
only a figure reading that cannot be verified or used as an exact
threshold. For the same reason, an earlier draft at alpha = 1.4,
beta about 0.60 was dropped: the figure shows about 0.754 there against
SM2's 0.748.

## Context for `alpha-3-2-beta-0.35`

For this exact shape the only published packing is SM2. Jin et al.'s
Supplementary Fig. 1 plots SQ-TR densities near 0.757 at alpha = 1.5 for
beta = 0.4723, 0.5546 and 0.6081, against SM2's 0.7534 there. It has no
tabulated values or coordinates and no curve near beta = 0.35, so it is
context, not a threshold. Consistent with it, the task builders' internal
pilot (continued SQ-TR, 0.7566344970; see docs/pilot-searches.md) is the
binding threshold for this instance. It is labelled "Internal (not
a published record)".

## Context (not used as thresholds)

* Lattice packings: an ellipsoid lattice packing is an affine image of a
  sphere lattice packing. By Gauss's theorem the lattice optimum is
  pi/sqrt(18) for every shape. This is not an upper bound for
  non-lattice packings.
* Elongated ellipsoids. As summarised by MathWorld ("Ellipsoid Packing",
  accessed December 2026; we did not open the primary papers):
  - Bezdek & Kuperberg (1991, doi:10.1090/dimacs/004/05) reached
    0.7459...;
  - G. Kuperberg refined this to approach 0.7533...;
  - Wills (1991, doi:10.1112/S0025579300006653), combining his refinement
    with Kuperberg's, reached 0.7585....

  The arXiv text of Donev et al. cites both papers jointly for packings
  "approach[ing] 0.7585" for infinitely thin prolate spheroids. These
  constructions do not apply to the near-spherical instances here.
* Phase behaviour. Radu, Pfleiderer & Schilling, J. Chem. Phys. 131,
  164513 (2009), doi:10.1063/1.3251054: per Jin et al., SM2 is more stable
  than stretched FCC for alpha >= 2.026, which revised the Frenkel–Mulder
  phase diagram. Camp & Allen, J. Chem. Phys. 106, 6681 (1997),
  doi:10.1063/1.473665: hard biaxial ellipsoids, a standard
  biaxial-nematic model.
* Donev et al., Science 303, 990 (2004): random jammed packings of
  ellipsoids and M&M candies reach about 0.735. This motivates the
  question but is not a crystal baseline.
* Perram & Wertheim, J. Comput. Phys. 58, 409 (1985): the contact
  function used by the checker.
* Wang, Wang & Kim, Comput. Aided Geom. Design 18, 531 (2001): the
  algebraic separation criterion used as an independent test oracle.
* Radu, Pfleiderer & Schilling, J. Chem. Phys. 131, 164513 (2009), and
  Bautista-Carbajal et al., J. Chem. Phys. 138, 064501 (2013): phase
  behaviour of hard ellipsoids near SM2. These discuss thermodynamics,
  not denser packings.

## Openness

No published packing beats SM2 for alpha >= sqrt(3), or SQ-TR at the
self-dual peak. No optimality proof exists for any non-spherical
ellipsoid. Donev et al. write that there is "nothing to suggest" that
SM2 is densest. For skewness away from 1/2, the only published data are
Jin's unlabelled curves (beta in [0.47, 0.61]). Web searches on
2026-12-15 found no later report of a denser ellipsoid crystal and no
work on beta about 0.35 at alpha = 3/2. These searches were not
exhaustive; we did not do a systematic citation crawl of Jin et al.
The Wikipedia summary also lists only SM2 and SQ-TR.
