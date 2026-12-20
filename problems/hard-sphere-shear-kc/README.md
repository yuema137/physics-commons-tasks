# Shear-sector critical wavenumber of the linearized hard-sphere Boltzmann operator: proof note and pilot

Materials for the Physics Commons problem on rigorous two-sided bounds for the wavenumber k_c at which the shear mode of the linearized hard-sphere Boltzmann operator merges into the continuous spectrum.

| File | Content |
|---|---|
| `PROOF.txt` | Theorem 1 (pen and paper): if −L has gap g on the shear sector with the transverse-momentum invariant removed, then for every 0 < k < g/2 the operator L − ikξ_z has a real eigenvalue in [−g/2, 0), so k_c ≥ g/2. Corollary: with the explicit gap constant of Baranger and Mouhot, k_c ≥ 0.0099 in thermal units. Also: the ceiling of this route (about 5.3) and what a proof for larger k needs |
| `check_arb.py`, `check_arb.log` | ball-arithmetic check of the corollary |
| `numgap.py`, `shear.py` | non-rigorous Nyström numerics for the shear-sector gap and the viscosity (g_S ≈ 6.97, μ ≈ 0.0896) |

Units: n = m = k_B T = 1; collision kernel |(ξ − ξ*)·ω| over the full sphere; ν(0) = 4√(2π).

The numerics are not rigorous. The corollary is rigorous given the Baranger–Mouhot theorem and the unit conversion in Section 4 of the note.

Prepared with Claude Code (Claude Opus 5.5 and Claude Fable 5.2).
