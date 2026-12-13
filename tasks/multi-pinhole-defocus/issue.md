## Field

Optics — scalar diffraction and aperture design.

## Statement

Design a finite collection of nonoverlapping circular holes in a unit-radius
pupil, with total open area pi/4, to concentrate as much transmitted light
as possible in a fixed disk of a defocused image.

For the transmitting region A, define

$$F_A(q)=\int_A \exp(i8|u|^2-iq\cdot u)\,d^2u,$$

$$E(A)=\frac{\int_{|q|\le2}|F_A(q)|^2\,d^2q}{4\pi^2|A|}.$$

The Fourier convention is exp(-i q dot u). The mask is at the pupil plane;
the monochromatic scalar paraxial model has quadratic defocus phase 8|u|².
The target circle is centered at the geometric point-image location.

Submit the centers and radii of a circular-hole arrangement with E(A) as
large as possible. The checker applies a common scale factor to all centers
and radii to set the total open area to pi/4, verifies containment and
nonoverlap, then computes E(A). Score is 400 times the lower endpoint of
the energy interval, rounded down to four decimals; higher is better.
The input file is at most 64 KiB, with no separate hole-count cap.

## Best known result

The central circular hole of radius 1/2 has E approximately 0.156449968110
and scores 62.5799. This is the reference design chosen for this proposal.
We did not locate an optimized numerical reference for this parameter
instance in the inspected literature.

Related work includes single-pinhole transfer analysis, binary pupil masking,
equal-throughput coded-aperture design, and optimal energy concentration.
The literature note compares their models and objectives. The task is a
newly formulated design instance inspired by IYPT 2027 problem 1.

## Why it matters

The task isolates the tradeoff between diffraction and defocus at equal
transmission. It provides a reproducible way to compare multi-aperture
designs using their direct optical images, without an experimental dataset.

## How an answer can be checked

The package provides an executable checker. It reads JSON geometry,
normalizes the open area, checks every hole and pair for containment and
nonoverlap, and computes the continuous diffraction integral with interval
arithmetic and analytic quadrature error bounds. It returns an energy
interval and a 0–100 score. The documentation gives the numerical method;
examples, tests, Docker environment and replay outputs are included.

## Sources

* IYPT 2027, problem 1: https://iypt.org/iypt-2027-problems/
* Abolhassani and Akbari (2015), single-pinhole optical transfer analysis:
  https://doi.org/10.1088/0143-0807/36/6/065015
* Bonaque-González et al. (2016), pupil masking:
  https://doi.org/10.1364/BOE.7.002538
* Kim et al. (2017), multiple- versus single-pinhole glasses:
  https://doi.org/10.3346/jkms.2017.32.5.850
* Masoudifar and Pourreza (2017), coded apertures for defocus deblurring:
  https://doi.org/10.1049/iet-ipr.2015.0831
* Idell (1987), optimal imaging concentrators:
  https://doi.org/10.1364/JOSAA.4.001911
* Carlotti et al. (2011), pupil apodizations:
  https://arxiv.org/abs/1108.4050

## Materials

[Complete task package, pinned to commit 4b2f0b7](https://github.com/yuema137/physics-commons-tasks/tree/4b2f0b722c892e419eeb10ebbcc94efcf2106836/tasks/multi-pinhole-defocus)

Includes the task statement, checker, pinned Docker environment, examples,
14-test validation record, literature note, and redacted trajectories.

## Tools used

OpenAI Codex, Python, NumPy, Docker, web literature search and GitHub overlap
checks. The supplied examples are reference and verification geometries.

## AI trajectory

Redacted preparation and red-team snapshots are in `trace/` in the materials.

## Contributors

Yue Ma | Halıcıoğlu Data Science Institute, University of California San Diego | | | proposer

## Confirmation

- [x] The statement is written in my own words (or quotes are marked and attributed), and every source is real.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

## Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
