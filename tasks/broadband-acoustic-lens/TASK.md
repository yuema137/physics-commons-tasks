# How can a fixed ultrasound receiver hear an entire scan region?

A small scattering target can probe an ultrasound field one position at a time, while a larger receiver measures the scattered sound. In their [2015 experiment](https://arxiv.org/pdf/1410.6451), Clement and colleagues placed a binary aperture between the target and receiver so that waves passing through the openings added constructively. They moved the target, aperture and receiver together during a scan.

Consider a practical variation: keep the aperture and receiver fixed and move only the small target. This reduces the components that must move with the scan. It also changes the design problem. An aperture that gives a strong signal from the central position may give a weak signal from the side. Changing frequency also changes how the waves add and cancel. We want the receiver to retain a strong signal throughout a scan region and a frequency band.

## What has previous research achieved?

[Binary acoustic holograms in 2016](https://doi.org/10.1121/1.4944758) produced lines, squares and multiple foci. A [2026 aperture-plate study](https://doi.org/10.1016/j.ultras.2026.108041) demonstrated dual-frequency designs. Wide-angle focusing has also advanced through [wide-field-of-hearing lenses](https://doi.org/10.1038/s41467-024-47050-9) and [ultrasonic metalenses](https://doi.org/10.1016/j.ultras.2026.108201). Acoustic reciprocity makes these transmission and focusing methods useful starting points for reception design.

Maintaining sensitivity along a scan has a practical role. [Chen and colleagues' 2022 photoacoustic microscope](https://pmc.ncbi.nlm.nih.gov/articles/PMC9589025/) used an acoustic focal line about 9 mm long with fast optical scanning. This illustrates why reception coverage and sensitivity need to be considered together. The present task uses a specified airborne-ultrasound model to make designs directly comparable and verifiable.

The target here is precise: with one fixed binary aperture and one fixed finite receiver, improve the weakest received signal over every position in a continuous scan strip and every frequency in a continuous band. Optimized ring, stripe and multipoint-holographic baselines have already been tested; a strong reference design is frozen for comparison. See [the literature](LITERATURE.md) and [actual benchmark results](BENCHMARKS.zh.md).

## What should you design?

Choose the shapes, positions and number of openings in one passive aperture to maximize the minimum receive power. Test one equal-strength point source at a time; vary its position and frequency throughout the prescribed domain.

## Fixed setup

The aperture plane is 133 mm after the source plane and 133 mm before the receiver plane. The receiver is a uniformly sensitive coherent disk of radius 2.5 mm, centered on the aperture axis.

| Parameter | Value |
|---|---|
| Available aperture support | disk of radius 30 mm |
| Open area | 900 mm² |
| Source scan strip | centered rectangle 9 mm by 1 mm, long side along x |
| Frequency band | every f from 360 to 440 kHz |
| Sound speed | 345 m/s |
| Open/opaque transmission | 1/0 in the specified scalar thin-screen model |

The apparatus dimensions and air sound speed follow the idealized airborne experiment. The scan strip and frequency band are common benchmark conditions.

Choose the shapes, locations and number of openings. Multiple connected components and opaque islands are allowed. The mathematical class consists of open regions in the support disk, submitted using finite rational polygonal contours and normalized to the prescribed open area. Neither a fixed pixel grid, concentric rings nor reflection symmetry is required.

## Objective and completion criterion

Let P_A(f,s) be the coherent receiver output for aperture A, frequency f and source position s. Let P_ref(f) be the no-aperture output with the source on the axis at that frequency. This common reference is nonzero over the band and is used at **every** source position.

    G_A(f,s) = |P_A(f,s)/P_ref(f)|²,
    J(A) = min_(f in band, s in scan strip) G_A(f,s).

Maximize J(A). The task asks for a certified improvement over the strong, frozen comparison aperture shipped with the final task: the submitted design's certified lower bound must exceed that reference's certified upper bound. Admissible geometry alone is not an improvement. The comparison uses the exact threshold 5484789/1000000, rounded upward from the reference upper bound. The candidate continuous-domain lower bound must strictly exceed this threshold. Reference hashes and the rule are in `comparison.json`; optimization attempts are recorded in `BENCHMARKS.zh.md`. The evaluator pins that comparison independently of the submission.

A global-optimality proof is a separate contribution, not required for a construction.

## Submission and verification

Submit the aperture geometry. The evaluator checks its dimensions and area and independently encloses its receive-power score over the full continuous position-frequency domain. It includes spatial integration, rounding and parameter-cover errors. A verified lower bound strictly above 5.484789 completes the construction task. Resource exhaustion leaves the attempt incomplete.

The receiver coherently averages pressure over its finite face before power is calculated, so phase cancellation within that face affects the score. The propagation equations are in the [mathematical model](MATHEMATICAL-MODEL.md); see the [submission format](SUBMISSION-FORMAT.md) and [verification details](VERIFICATION.md) for the runnable interface and controls.
