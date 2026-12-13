import Poiseuille
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace TeslaContinuum

theorem poiseuille_separation_integrable (s t : ℝ) :
    MeasureTheory.IntegrableOn
      (SeparationIntegrand (poiseuille s) (poiseuille t)) (FluidCell []) := by
  have hi : MeasureTheory.IntegrableOn
      (SeparationIntegrand (poiseuille s) (poiseuille t))
      (Set.Icc ((0 : ℝ), (0 : ℝ)) (4, 2)) := by
    apply Continuous.integrableOn_Icc
    change Continuous (fun z : Point => SeparationIntegrand (poiseuille s) (poiseuille t) z)
    dsimp [SeparationIntegrand, poiseuille]
    fun_prop
  apply hi.mono_set
  intro z hz
  rcases hz with ⟨⟨hy0, hy2, _⟩, hx⟩
  exact ⟨⟨hx.1, le_of_lt hy0⟩, ⟨hx.2, le_of_lt hy2⟩⟩

/-- A fixed, finite squared H¹-and-pressure-gradient separation.  No bound on
this integral is assumed; the continuity proof only uses its nonnegativity. -/
noncomputable def poiseuilleSeparationConstant : ℝ :=
  Separation [] (poiseuille 1) (poiseuille 0)

theorem poiseuilleSeparationConstant_nonneg : 0 ≤ poiseuilleSeparationConstant := by
  unfold poiseuilleSeparationConstant Separation
  apply add_nonneg
  · apply MeasureTheory.integral_nonneg
    intro z
    unfold SeparationIntegrand
    positivity
  · exact sq_nonneg _

theorem poiseuille_separation_factor (s t : ℝ) :
    Separation [] (poiseuille s) (poiseuille t) =
      (s-t)^2 * poiseuilleSeparationConstant := by
  have hf : SeparationIntegrand (poiseuille s) (poiseuille t) =
      fun z => (s-t)^2 * SeparationIntegrand (poiseuille 1) (poiseuille 0) z := by
    funext z
    dsimp [SeparationIntegrand, poiseuille]
    ring
  unfold poiseuilleSeparationConstant Separation
  rw [hf, MeasureTheory.integral_const_mul]
  dsimp [poiseuille]
  ring

/-- Poiseuille flow varies continuously with signed flux in the exact H¹
velocity-plus-pressure-gradient distance used by `PrimaryBranch`. -/
theorem poiseuille_family_continuous :
    ∀ t ∈ Set.Icc (-1 : ℝ) 1, ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
      ∀ s ∈ Set.Icc (-1 : ℝ) 1, |s-t| < δ →
        Close [] (poiseuille s) (poiseuille t) ε := by
  intro t _ ε hε
  have hK := poiseuilleSeparationConstant_nonneg
  have hK1 : 0 < poiseuilleSeparationConstant + 1 := by linarith
  refine ⟨ε / (poiseuilleSeparationConstant + 1), div_pos hε hK1, ?_⟩
  intro s _ hs
  refine ⟨poiseuille_separation_integrable s t, ?_⟩
  rw [poiseuille_separation_factor]
  have hd : |s-t| * (poiseuilleSeparationConstant + 1) < ε :=
    (lt_div_iff₀ hK1).mp hs
  have hsq : (|s-t| * (poiseuilleSeparationConstant + 1))^2 < ε^2 :=
    (sq_lt_sq₀ (mul_nonneg (abs_nonneg _) (le_of_lt hK1)) (le_of_lt hε)).2 hd
  have hbound : poiseuilleSeparationConstant ≤
      (poiseuilleSeparationConstant + 1)^2 := by
    nlinarith [sq_nonneg poiseuilleSeparationConstant]
  have hm := mul_le_mul_of_nonneg_right hbound (sq_nonneg (s-t))
  have heq : (|s-t| * (poiseuilleSeparationConstant + 1))^2 =
      (poiseuilleSeparationConstant + 1)^2 * (s-t)^2 := by
    rw [mul_pow, sq_abs]
    ring
  rw [heq] at hsq
  nlinarith

end TeslaContinuum
