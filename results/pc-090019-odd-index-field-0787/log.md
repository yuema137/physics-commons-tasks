# Work log (2026-12-22)

1. Read the statement, #767 and #1659.
2. `slp.py`, seed 1: 9 starts in 600 s, best defect 0.818235. Seed 2: best 0.810645. Most random starts end near 1.7-2.0 or between 0.81 and 0.83.
3. First certificate attempt failed: an interval power returned nan, replaced by products. The first field also had gap 0.01499999, just below 0.015, so the floor was raised to 0.0151.
4. `polish.py`: seed 1 field 0.8060944 (127 negative eigenvalues), seed 2 field 0.7872925 (129 negative). Two eigenvalues sit at the gap floor.
5. Certified the second field. Independent floating-point rebuild agrees. Two negative controls fail as they should.
6. The existence side (25/512) was not improved.
