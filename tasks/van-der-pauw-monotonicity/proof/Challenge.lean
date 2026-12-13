import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Topology.Algebra.InfiniteSum.Real

/- The explicit annular Neumann-response formula. Angles are in turns.
   This definition uses the same positive infinite product as the numerical
   verifier. Its physical derivation is given in docs/verification.md.
   No conjectured monotonicity or fitted numerical relation is an axiom. -/
namespace VanDerPauw

noncomputable def G (a t : ℝ) : ℝ :=
  Real.sin (Real.pi * t) *
    ∏' n : ℕ,
      (1 - 2 * a ^ (2 * (n + 1)) * Real.cos (2 * Real.pi * t) /
        (1 + a ^ (4 * (n + 1))))

noncomputable def response (a u₁ u₂ u₃ : ℝ) : ℝ :=
  (G a u₃ * G a (u₂ - u₁) + G a u₁ * G a (u₃ - u₂)) /
    (G a u₂ * G a (u₃ - u₁))

def Monotonicity : Prop :=
  ∀ (u₁ u₂ u₃ a₁ a₂ : ℝ),
    0 < u₁ → u₁ < u₂ → u₂ < u₃ → u₃ < 1 →
    0 < a₁ → a₁ < a₂ → a₂ < 1 →
    response a₂ u₁ u₂ u₃ ≤ response a₁ u₁ u₂ u₃

end VanDerPauw
