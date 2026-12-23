# Work log (2026-12-22)

1. Read the statement, #1721, #964 and #1727, the checker and its native code.
2. Screened core width, side, outer layers and corner cut with non-rigorous cell bounds. Chosen: core 8, side 0.79, 2 layers, cut 1.
3. Upper reference (14,109,.39,.37): valid, omega_6 < 4.032.
4. Lower reference (10,72,.34,.32): threshold 6.78 inconclusive, backward error 5.055e-5 just above the shift 5e-5. Threshold 6.77 with shift 6e-5 inconclusive, error 2.0e-4, too close to the seventh eigenvalue. Threshold 6.75 with shift 5e-5 valid, error 2.96e-5.
5. Comparison inequalities rechecked in exact fractions; G = 171801/500000.
6. Both certificates rerun from the final files with the checker at commit 9e95140.
