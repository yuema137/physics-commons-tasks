import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.MeasureTheory.Constructions.Pi
import Mathlib.MeasureTheory.Measure.Haar.OfBasis
import Mathlib.Tactic

/-!
# The resistively shunted junction: definitions

Units `ħ = 1`; `L = β` is the inverse temperature.  Parameters

* `α = R_Q/R > 0`, `g = E_J > 0`, `M = 1/(8 E_C) > 0` with `E_C = e²/2C`, i.e. `M = C/4e²`
  (with the convention `E_C = (2e)²/2C` the same `M` is `1/(2 E_C)`);
* `κ = 1/w_c ≥ 0`, the inverse cut-off of the bath.  `κ = 0` is `w_c = ∞`; every
  `0 < w_c ≤ ∞` of the paper corresponds to exactly one `κ ∈ [0, ∞)`.

**Modelling choice (ultraviolet limit).**  The paper's model is a measure on continuous paths of
the circle of length `L`, written as the formal density
`exp(-(1/2L) ∑_w A(w)|φ_w|² + g ∫ cos φ)`.  This density has a literal meaning once only the
modes `0 < |w| ≤ 2πK/L` are kept: it is then a function on `[0,2π] × (ℝ²)^K`, integrated against
Lebesgue measure.  `P_K` below is that literal quantity, and the model is its limit `K → ∞`
(the main theorem asserts that the limit exists).  That this limit is the expectation in the model
with all modes, a Gaussian random Fourier series weighted by `exp(g ∫ cos φ)`, is not part of the
definition; it is proved in `PathModel.lean` (`rK_tendsto_rInf`).  No Gaussian measure on path space, no charge
representation and no abstract "junction" structure enters the statement.
-/

namespace Schmid.Junction

open MeasureTheory Real Finset

/-- The kernel of the quadratic action, `A(w) = (α/2π)|w|/(1+κ|w|) + M w²`. -/
noncomputable def A (α M κ w : ℝ) : ℝ := α / (2 * π) * |w| / (1 + κ * |w|) + M * w ^ 2

/-- Matsubara frequency `w_k = 2πk/L`. -/
noncomputable def freq (L : ℝ) (k : ℕ) : ℝ := 2 * π * k / L

/-- Configurations with `K` modes: the mean `θ` and real amplitudes `(a_k, b_k)`, `k = 1..K`
(the index `i : Fin K` stands for the mode `i+1`). -/
abbrev Config (K : ℕ) := ℝ × (Fin K → ℝ × ℝ)

/-- The path `φ_t = θ + ∑_k (a_k cos w_k t + b_k sin w_k t)`, a real continuous `L`-periodic
function; every real trigonometric polynomial of degree `≤ K` is of this form, uniquely. -/
noncomputable def path (L : ℝ) {K : ℕ} (c : Config K) (t : ℝ) : ℝ :=
  c.1 + ∑ i : Fin K, ((c.2 i).1 * cos (freq L (i + 1) * t) + (c.2 i).2 * sin (freq L (i + 1) * t))

/-- Fourier coefficient `φ_w = ∫_0^L φ_t e^{-iwt} dt`, as in the paper. -/
noncomputable def fourier (L : ℝ) (φ : ℝ → ℝ) (w : ℝ) : ℂ :=
  ∫ t in (0:ℝ)..L, (φ t : ℂ) * Complex.exp (-(Complex.I * w * t))

/-- The exponent `-(1/2L) ∑_w A(w)|φ_w|² + g ∫_0^L cos φ_t dt`.  The sum over
`w ∈ (2π/L)ℤ`, `0 < |w| ≤ w_K`, is twice the sum over `w > 0`, as `φ` is real; `A(0) = 0`. -/
noncomputable def exponent (α g M κ L : ℝ) {K : ℕ} (c : Config K) : ℝ :=
  -(1 / (2 * L)) * (2 * ∑ i : Fin K,
      A α M κ (freq L (i + 1)) * ‖fourier L (path L c) (freq L (i + 1))‖ ^ 2)
    + g * ∫ t in (0:ℝ)..L, cos (path L c t)

/-- Reference measure: the mean is uniform over one period, the amplitudes carry Lebesgue
measure. -/
noncomputable def refMeasure (K : ℕ) : Measure (Config K) :=
  (volume.restrict (Set.Icc 0 (2 * π))).prod volume

/-- The partition function with `K` modes. -/
noncomputable def Z (α g M κ L : ℝ) (K : ℕ) : ℝ :=
  ∫ c, exp (exponent α g M κ L c) ∂(refMeasure K)

/-- `P_K(w_k) = ⟨|φ_{w_k}|²⟩ / L` with `K` modes. -/
noncomputable def PK (α g M κ L : ℝ) (K k : ℕ) : ℝ :=
  (∫ c, ‖fourier L (path L c) (freq L k)‖ ^ 2 / L * exp (exponent α g M κ L c) ∂(refMeasure K))
    / Z α g M κ L K

/-- `r = Z(iw)/R = (α/2π) |w| P(w)` at `w = w_k`, with `K` modes. -/
noncomputable def rK (α g M κ L : ℝ) (K k : ℕ) : ℝ :=
  α / (2 * π) * |freq L k| * PK α g M κ L K k

end Schmid.Junction
