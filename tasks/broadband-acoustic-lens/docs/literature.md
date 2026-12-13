# Related work and parameter provenance

The direct application source is Clement, Nomura and Kamakura, “Ultrasound
field measurement using a binary lens,” IEEE Transactions on Ultrasonics,
Ferroelectrics, and Frequency Control 62(2), 350–359 (2015),
https://doi.org/10.1109/TUFFC.2014.006800 ;
https://arxiv.org/pdf/1410.6451 .

Sections III–IV describe 400 kHz measurements in air, a 60 mm diameter lens,
a 5 mm receiver and 133 mm focal distances. The method uses a small scattering
target and a coherent finite receiver; the finite target and mounting thread
are treated separately in the experimental analysis. Section V identifies
the effective bandwidth of one lens as future work. That historical statement
does not establish that no later broadband device exists.

The current task idealizes the scatterer as a paraxial point source and the
mask as a zero-thickness binary amplitude aperture. It retains the coherent
finite receiver. The 345 m/s sound speed follows the paper's simulation
parameters. The 360–440 kHz band, exact 900 mm² open-area budget, nested
polygon design class and circular-ring comparator were chosen for this task;
they are not reported experimental limits or record values.

Related work includes:

- Brown, Jaros, Cox and Treeby, “Control of broadband optically generated
  ultrasound pulses using binary amplitude holograms,” JASA 139, 1637 (2016),
  https://doi.org/10.1121/1.4944758 . Binary amplitude patterns and optimization
  are established methods; this paper concerns optically generated pulses.
- “Analysis of Fresnel Zone Plates Focusing Dependence on Operating Frequency,”
  Sensors 17 (2017), 2809, https://doi.org/10.3390/s17122809 . Frequency changes
  shift the focus of a fixed zone plate; broadband reception is not equivalent
  to a single-frequency focal-pressure objective.
- “Achromatic acoustic generalized phase-reversal zone plates” (2022),
  https://doi.org/10.1088/1367-2630/ac8442 . Existing broadband phase structures
  are relevant context, but this task permits open/blocked planar amplitude
  contours rather than frequency-dependent phase-delay cells.

The search motivating this draft did not locate a published optimum for this
specific finite coherent receiver and continuous-band, fixed-area aperture
objective. Related acoustic lens and holographic methods do exist. A solver
should report its result for the stated model and compare published designs
only after evaluating them under the same assumptions.
