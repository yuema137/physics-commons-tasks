# Work log (2026-12-22)

1. Read the problem, Tucker (2002) and Luzzatto, Melbourne and Paccaut (2005). Plan: replace covers of N by the order argument for the one-dimensional map, which needs only the itinerary of the unstable manifold of the origin.
2. Validated integrator, first version: stopped after return 32 because no a priori box was found at step 1/200. Added step halving.
3. Read Tucker's ResultFile. The first parser missed lines with a blank after the sign (1,291 cells); fixed: 7,259 cells, and N has two components of 7,259 cells.
4. Validated runs: order 30, 300 bits, step 1/200 (60 returns); order 45, 500 bits, step 1/128 (40 returns). Same word.
5. Second implementation: step 1/200 failed at orders 60 and 250 (no a priori box); 4000 bits, order 250, step 1/400 worked and confirmed 29 returns.
6. Floating-point check of the branch/side rule over 2,000,000 returns: no exception. Longest run seen: 23.
7. Second pass over the proof. The branch/side rule is now taken from Tucker, Section 5.4.1, instead of a connectivity argument. Independent 70-digit integration agrees. Run wu28.py again for 29 returns (output_wu28.txt).
