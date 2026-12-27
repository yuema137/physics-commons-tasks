import Schmid.Statement

/-!
# The question (P) of PROBLEM.md

Written by the fidelity referee (`referee-fidelity/Check.lean`).  `task_P` : in the ordered limits, first `β → ∞`, then `ω → 0+`,
with `n = ⌈βω/2π⌉`, the ratio tends to `0` for `α > 1` and to `1` for `α < 1`.  Here `r` is the limit `K → ∞` of the literal `rK`;
`PathModel.lean` identifies it with the expectation in the model with all modes.
-/

namespace Schmid

open MeasureTheory ProbabilityTheory Real Junction Filter Topology

/-- The Task (P) of PROBLEM.md in the ordered limits, `n = ⌈βω/2π⌉`: `mu_β(ω)` for a given `r`. -/
noncomputable def mu (r : ℝ → ℕ → ℝ) (β ω : ℝ) : ℝ := r β ⌈β * ω / (2 * π)⌉₊

lemma freq_ceil {β ω : ℝ} (hβ : 0 < β) (hω : 0 < ω) :
    1 ≤ ⌈β * ω / (2 * π)⌉₊ ∧ freq β ⌈β * ω / (2 * π)⌉₊ ≤ ω + 2 * π / β := by
  have pi0 := pi_pos
  refine ⟨Nat.one_le_ceil_iff.2 (by positivity), ?_⟩
  have h := (Nat.ceil_lt_add_one (a := β * ω / (2 * π)) (by positivity)).le
  unfold freq
  calc 2 * π * (⌈β * ω / (2 * π)⌉₊ : ℝ) / β ≤ 2 * π * (β * ω / (2 * π) + 1) / β := by gcongr
    _ = _ := by field_simp

theorem task_P {α g M κ : ℝ} (hα : 0 < α) (hg : 0 < g) (hM : 0 < M) (hκ : 0 ≤ κ) :
    ∃ r : ℝ → ℕ → ℝ, (∀ L > 0, ∀ k ≥ 1, Tendsto (fun K => rK α g M κ L K k) atTop (𝓝 (r L k))) ∧
      (1 < α → ∀ ε > 0, ∀ᶠ ω in 𝓝[>] (0:ℝ), ∀ᶠ β in atTop, |mu r β ω| ≤ ε) ∧
      (α < 1 → ∀ ε > 0, ∀ᶠ ω in 𝓝[>] (0:ℝ), ∀ᶠ β in atTop, |mu r β ω - 1| ≤ ε) := by
  obtain ⟨r, h1, h2, h3, h4⟩ := main_theorem α g M κ hα hg hM hκ
  have pi0 := pi_pos
  have key : ∀ w₀ > 0, ∀ᶠ ω in 𝓝[>] (0:ℝ), ∀ᶠ β in atTop, 0 < β ∧ 1 ≤ ⌈β * ω / (2 * π)⌉₊ ∧
      freq β ⌈β * ω / (2 * π)⌉₊ ≤ w₀ := by
    intro w₀ w0
    filter_upwards [Ioo_mem_nhdsGT (half_pos w0)] with ω hω
    filter_upwards [eventually_gt_atTop 0, eventually_ge_atTop (2 * π / (w₀ / 2))] with β b0 b1
    obtain ⟨c1, c2⟩ := freq_ceil b0 hω.1
    refine ⟨b0, c1, c2.trans ?_⟩
    have : 2 * π / β ≤ w₀ / 2 := by
      rw [div_le_iff₀ (by positivity)] at b1; rw [div_le_iff₀ b0]; linarith
    linarith [hω.2]
  refine ⟨r, h1, fun ha ε e0 => ?_, fun ha ε e0 => ?_⟩
  · obtain ⟨w₀, w0, H⟩ := h3 ha ε e0
    filter_upwards [key w₀ w0] with ω hω
    filter_upwards [hω] with β ⟨b0, k1, f⟩
    rw [mu, abs_of_nonneg (h2 β b0 _ k1).1]; exact H β b0 _ k1 f
  · obtain ⟨w₀, w0, H⟩ := h4 ha ε e0
    have q : 0 < min w₀ (ε / (κ + 1)) := lt_min w0 (by positivity)
    filter_upwards [key _ q] with ω hω
    filter_upwards [hω] with β ⟨b0, k1, f⟩
    have u := (h2 β b0 _ k1).2
    have l := H β b0 _ k1 (f.trans (min_le_left _ _))
    have m : κ * freq β ⌈β * ω / (2 * π)⌉₊ ≤ ε := by
      have f' := f.trans (min_le_right _ _)
      calc _ ≤ κ * (ε / (κ + 1)) := mul_le_mul_of_nonneg_left f' hκ
        _ ≤ (κ + 1) * (ε / (κ + 1)) := by gcongr; linarith
        _ = ε := by field_simp
    rw [mu, abs_le]; constructor <;> linarith

end Schmid
