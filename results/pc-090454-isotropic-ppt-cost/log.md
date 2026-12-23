# Work log (2026-12-22)

In order; reconstructed from the working notes, so no individual timestamps are given.

1. Read the problem and accepted #4142 and #4222 with their proofs. Both leave the isotropic cost open.
2. Broadcast LP for the isotropic line at F=3/4: 0.585, 0.5, 0.430, 0.386, 0.362 at m = 1, 2, 5, 10, 20. Double precision fails from m = 40, so no limit could be read off.
3. Generating polynomial on the isotropic line: the two partial-transpose eigenvalues have equal modulus on the circle |z-1/2| = 1/2. Discretised obstacle problem in the disk: about 0.2877 at F=3/4.
4. Check of the method on the dephased line: it reproduces the exact first-branch values of #4222 (0.82515 against 0.82511 at q=0.05).
5. Half-plane coordinates turn the circle into a line and the kernel into a convolution, which gives the dual certificate of proof.md.
6. First certificates (piecewise constant density). Several attempts failed because the LP solution overshoots between collocation points; finer panels passed.
7. Second pass: proof re-derived step by step. Certificates replaced by smaller piecewise linear ones with a new verifier that does not run an optimiser. A separate quadrature-based computation agrees.
8. Comparison corrected: Section 3 of #4142 already implies an isotropic lower bound, which beats 1-h2(F) at F=9/10. The SDP bound of arXiv:2311.10649 is at most the regularised PPT relative entropy, which is 1-h2(F) here.
