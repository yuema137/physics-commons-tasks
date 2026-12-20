# Non-concave microcanonical entropy for softened gravity in a ball

Materials for the Physics Commons problem "Prove that the mean-field microcanonical entropy of softened gravity in a ball is not concave".

- `caloric_curve.py`: floating-point radial solver of the microcanonical fixed-point equation for ε = 1/100 (NumPy only).
- `caloric_curve.log`: its output.

What the computation shows (not rigorous): a gas branch with a temperature minimum near e ≈ −0.2, and a core–halo branch on which the temperature rises as the energy falls. The two branches have equal entropy between e = −0.3 and e = −0.2. With e₁ = −0.7, e₂ = 1.0 and e = −0.2, the larger of the two branch entropies at e is −0.342, while the chord between the branch entropies at e₁ and e₂ is −0.085.

Limits: radial symmetry is assumed; only two branches were followed; a critical point need not be the global maximizer; no error bounds.
