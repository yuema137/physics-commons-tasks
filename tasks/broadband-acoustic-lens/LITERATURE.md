# Application and literature check

Checked 15 December 2026. Entries below distinguish established capabilities from this proposed optimization. This is a targeted search, not a claim of exhaustive bibliographic coverage.

## Direct apparatus and scanning motivation

**Clement, Nomura and Kamakura, Ultrasound field measurement using a binary lens**, IEEE TUFFC 62(2), 350–359 (2015), DOI [10.1109/TUFFC.2014.006800](https://doi.org/10.1109/TUFFC.2014.006800), [author preprint](https://arxiv.org/pdf/1410.6451).

The experiment is directly relevant: a small scatterer, a binary lens and a 5 mm receiver in air at 400 kHz. The lens diameter is 60 mm and focal distances are approximately 133 mm. Section IV describes target, lens and receiver mounted on the same positioning stage and scanned over a 14 mm radial line. This supports an application question of fixing the receiving components while moving only a small target. The paper does not report the exact 9 mm × 1 mm, continuously broadband, fixed-area optimization in this draft. Its measured apparatus contains a finite wire scatterer, supports, attenuation and a finite-thickness plate; the draft fixes a simpler point-source scalar thin-screen model.

**Chen et al., High-speed wide-field photoacoustic microscopy using a cylindrically focused transparent high-frequency ultrasound transducer**, Photoacoustics 28 (2022) 100417, [10.1016/j.pacs.2022.100417](https://doi.org/10.1016/j.pacs.2022.100417), [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9589025/).

This is a second application example: optical excitation is rapidly scanned along a 9 mm acoustic focal line with maintained sensitivity, rather than mechanically moving all receiving optics/acoustics. Its high-frequency transparent transducer and optical arrangement differ from the present airborne benchmark. The 9 mm figure motivates a finite scan span; it is not a claim that the draft reproduces that device or its imaging performance.

## Broad angular acceptance already exists

**Li, Ku and Wang, Negative lens concept for photoacoustic tomography**, Physical Review E 78 (2008) 021901, [10.1103/PhysRevE.78.021901](https://doi.org/10.1103/PhysRevE.78.021901), [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC2602847/).

The sensitivity/acceptance-angle compromise is established, and a passive acoustic lens can enlarge the detection region. The present question cannot be introduced as the first proposal to improve off-axis ultrasound reception.

**Lee et al., Wide field-of-hearing metalens for aberration-free sound capture**, Nature Communications 15 (2024) 3044, [10.1038/s41467-024-47050-9](https://doi.org/10.1038/s41467-024-47050-9).

A wide angular field was experimentally demonstrated using a phase-engineered acoustic metasurface at 3.43 kHz. Its focal position changes with incidence angle. It is not a fixed single-channel receiver collecting all specified sources through a pure binary amplitude mask, and it does not supply the stated continuous-band maximin optimum.

**Yao et al., Flat ultrasonic metalens with ultra-wide field-of-view**, Ultrasonics 167 (2026) 108201, [10.1016/j.ultras.2026.108201](https://doi.org/10.1016/j.ultras.2026.108201), [primary abstract](https://pubmed.ncbi.nlm.nih.gov/42330660/).

This recent underwater work demonstrates an approximately 120-degree field using a slitted metal plate and a resin phase grating. Again, incidence-angle changes become transverse shifts of the focal point. It must be acknowledged as prior wide-field ultrasonic metalens work. The pure amplitude-only, one fixed receiver and fixed-area maximin target is different.

## Binary amplitude line/multifrequency patterns already exist

**Brown, Jaros, Cox and Treeby, Control of broadband optically generated ultrasound pulses using binary amplitude holograms**, JASA 139 (2016) 1637, [10.1121/1.4944758](https://doi.org/10.1121/1.4944758), [author manuscript](https://discovery.ucl.ac.uk/id/eprint/1489762/1/JOURN_26_2016_Brown_JASA_BinaryAmplitudeHolograms.pdf).

This is a particularly close method baseline. The study already generated single/multiple foci and line/square patterns, with ray construction and direct binary search. Its multipoint cost combines average pressure magnitude and variation. Its broadband pulses are excited by temporal pulse trains at a design frequency. Therefore, neither line focusing nor binary multipoint beam shaping is new here. A relevant baseline should adapt its binary-search and multipoint constructions to the current *worst* frequency/position criterion, not compare only an unoptimized zone plate.

**Hu et al., Dual-frequency ultrasonic holography by binary aperture plates**, Ultrasonics 164 (2026) 108041, [10.1016/j.ultras.2026.108041](https://doi.org/10.1016/j.ultras.2026.108041), [primary abstract](https://pubmed.ncbi.nlm.nih.gov/41812466/).

A recent drilled-steel binary plate realizes dual-frequency patterns using a multifrequency accumulation method. This prevents a claim that binary apertures have not been used for multiple frequencies. The draft instead asks for a guarantee throughout an entire frequency interval and a continuous source region, evaluated with a finite coherent receive face.

**Yao et al., Multifrequency achromatic metalens realizing acoustic multi-point focusing**, JASA 159 (2026), 4459–4465, [10.1121/10.0043924](https://doi.org/10.1121/10.0043924), [primary abstract](https://pubmed.ncbi.nlm.nih.gov/42153805/).

This work demonstrated three achromatic foci at discrete audible frequencies using complex-amplitude coding. Its stated discrete-frequency and meta-atom setting differs from the proposed continuous interval and passive open/opaque design, but it is another necessary boundary on novelty language.

## What can presently be said

The application is real; the broad ideas of wide reception, line focusing and binary acoustic holography are established. The potentially open target is the fully specified optimal tradeoff for one fixed amplitude-only aperture and one fixed coherent receiver under a continuous position-frequency minimum.

The initial optimization attempts and two-scenario phase-dual probe have not produced a near-exact global solution. This supports further study; it does not prove that no short global solution exists. Exact remaining openness still needs a final literature/baseline review of the frozen benchmark and its comparator before resubmission.

Acoustic reciprocity makes transmit-side line and multipoint holographic methods relevant to receive-side design. The proposed distinction is the fully specified source/finite coherent receiver, area constraint and continuous maximin objective, not reception versus transmission by itself.
