import Schmid.LimitMeasure

/-!
# The interface between Lemma 8.1 (E1) and Theorem 8.2, Corollary 8.3 (E2, E3)

Definition only.  `ω k = φ(e_k)`, `|ω k| = |φ_k|`; `∑ k |ω k|²` is the Dirichlet energy `E(φ)`.
-/

namespace Schmid.Scale

open MeasureTheory

/-- **Lemma 8.1** as a statement: for `Q = e^{-a}`, `a ≥ a₀(d)`, almost every path of every limit state is constant or
has infinite energy. -/
def EnergyDichotomy (d : ℝ) : Prop :=
  ∃ a₀ : ℝ, 0 < a₀ ∧ ∀ a, a₀ ≤ a →
    ∀ (μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)) (l : Filter ℕ) (Q : ProbabilityMeasure Om), IsLim d a μ l Q →
      ∀ᵐ ω ∂(Q : Measure Om), (∀ k : ℤ, k ≠ 0 → ω k = 0) ∨ ¬ Summable fun k : ℕ => (k:ℝ) * ‖ω (k:ℤ)‖ ^ 2

end Schmid.Scale
