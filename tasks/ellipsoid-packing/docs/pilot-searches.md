# Pilot searches by the task builders

Summary table: task.md, "What has been tried".


Before release the task builders ran an internal pilot of about 3 CPU-hours
in total. It used routine local optimisation: SLSQP and sequential linear
programming on all cell, position and orientation variables, with
floating-point Perram–Wertheim constraints. Every reported packing was
then certified by the exact checker.

* **alpha-3-2-beta-0.35.** Jin et al.'s printed SQ-TR packing was carried
  from the self-dual shape to (9/4, 4/3, 1) by a 6-step shape homotopy,
  with full relaxation at each step (about 1.5 CPU-hours). The result,
  density 0.75663449703348885754... and 0.0032 above SM2, is shipped as
  `examples/sqtr-continued-3-2`; the scripts and log are in
  `baselines/internal_pilot/`. Five other continuation paths and 48- and
  96-particle supercells all returned to the same local maximum. The
  packing is the binding threshold for this instance, labelled "Internal
  (not a published record)".
* **self-dual-93-64.** Relaxing the printed SQ-TR packing, in its
  24-particle cell and in 48- and 96-particle supercells, gained at most
  1.64e-8, which is below the 1e-6 margin.
* **prolate-sqrt3.** Relaxations of SM2 in 2- and 4-particle cells and in
  18- and 24-particle supercells all returned to SM2, at most 1.4e-8
  below it. Continuing SQ-TR to alpha = sqrt(3) reached only
  0.733–0.734.

Not tried: starting structures other than SM2 and SQ-TR (for example
stretched FCC, or new multi-orientation cells), and global search. The
pilot therefore only shows what routine local relaxation from the known
crystals reaches.
