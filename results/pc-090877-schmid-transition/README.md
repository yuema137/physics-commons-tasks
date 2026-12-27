# The Schmid transition is at R = h/4e^2, for every ratio E_J/E_C (PC-90877)

First version, 26 December 2026; the real-frequency corollary and the Lean formalisation were added later. **Proofs made by AI systems. The theorem below is also proved in Lean 4 (`lean/`). The written texts were checked by AI referees only, and no human expert has read them or the Lean definitions.** The corollary and the second proof are not formalised.

## Result
Caldeira-Leggett model of a Josephson junction with a shunt R: extended phase, imaginary time, alpha = R_Q/R, R_Q = h/4e^2, bath cut-off 0 < w_c <= infinity. Z(iw) is the impedance at the Matsubara frequency w.

**Theorem.** For every E_J > 0 and E_C > 0, uniformly over the temperatures for which w is a non-zero Matsubara frequency:
- R < R_Q: Z(iw)/R -> 0 as w -> 0;
- R > R_Q: Z(iw)/R -> 1 as w -> 0.

This is statement (P) of PC-90877, and also its version with a finite bath cut-off (Beyond (b)). The critical line R = R_Q itself (Beyond (a)) is not covered.

**Corollary (real frequencies).** At temperature T let m_T(W) be the mean of Re Z/R over the real frequencies between 0 and W, read off from the spectral measure of Z(iw). As W -> 0 after T -> 0, m_T(W) -> 0 for R < R_Q and m_T(W) -> 1 for R > R_Q. The spectral formula and the method are Canli's (his Theorem 3.5, for R <= R_Q/2 and R >= 2R_Q); only R_Q/2 < R < 2R_Q, R != R_Q, is new, and it follows from the theorem above. That the measure is the real-frequency impedance is the standard Kubo reading, not proved here.

| File | Content |
|---|---|
| `proofs/main-theorem.md` | proof of the theorem |
| `proofs/second-proof.md` | proof by another method of a weaker statement (logarithmic averages over frequency), for more general potentials when R > R_Q |
| `proofs/real-frequency-corollary.md` | corollary: averages of Re Z over real frequencies |
| `lean/` | Lean 4 proof of the theorem; `lean/README.md` says what is and is not formalised |
| `reviews/` | reports of the AI referees |
| `checks/` | small numerical tests of single estimates; they do not verify the proof |

## Relation to earlier work
- **A. Canli**, 24 December 2026 (https://github.com/arhancanli/physics-papers/tree/main/schmid-transition), proved the theorem for R <= R_Q/2 and R >= 2R_Q. For the values in between he proved that R > R_Q is not superconducting and R < R_Q is not insulating. The main proof here uses many of his lemmas; they are listed in its Section 0 and proved again. Adapted passages: CC BY 4.0.
- **New here:** the full limits for R_Q/2 < R < 2R_Q, R != R_Q. Hence there is no phase with 0 < Z/R < 1 away from R = R_Q.
- **Haoyu Sun**, Physics Commons #7988: source of the finite cut-off corollary in the second proof; monotonicity statements.
- **D. Friedan** (1999): the set of c = 1 boundary states used in the second proof.
- Further literature, including papers with other conclusions, is discussed in the two texts. We found no earlier proof for R_Q/2 < R < 2R_Q; the search was not exhaustive.

## Not proved
R = R_Q; rates of convergence; a bounded phase spread for every R < R_Q; a compact phase; values of Re Z at a single real frequency; the dc resistance at positive temperature. The theorem therefore does not settle the dispute about the experiments.

## Who did what
- Yue Ma: posed PC-90877 (with AI help), set the direction; has not verified the proofs.
- Claude Opus 5.6 (several agents): proofs, Lean formalisation, part of the refereeing, literature search.
- Gemini 4 Neon: refereeing. Gemini Helium: numerical search for counterexamples.

The problem was posed by the same person who submits this solution.

## Reproduce the tests
`python3 checks/<name>.py` (Python 3 with numpy; seconds each).

Licence: text CC BY 4.0, code Apache-2.0.
