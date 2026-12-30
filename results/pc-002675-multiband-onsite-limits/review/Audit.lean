import Mathlib.Analysis.SpecialFunctions.Integrals.PosLog
import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

open MeasureTheory Real Filter
namespace LocalAudit2675

-- Q = enclosing volume, n = occupied volume, u = packed volume.
theorem complement (Q n u D c a loss err : ℝ) (ha : 0 ≤ a)
    (hpack : Q - n - loss ≤ u) (hpressure : D + u*a ≤ c*Q + err) :
    D - n*c ≤ (Q-n)*(c-a) + loss*a + err := by
  linarith only [hpressure, mul_le_mul_of_nonneg_right hpack ha]

theorem rootMean (u : ℂ) {s : ℝ} (hs : 0 < s) :
    circleAverage (fun w : ℂ => log ‖w-u‖) 0 s = log (max s ‖u‖) := by
  rw [circleAverage_log_norm_sub_const_eq_log_radius_add_posLog hs.ne',
    zero_sub, norm_neg, posLog_eq_log_max_one (by positivity),
    ← log_mul hs.ne' (by positivity), mul_max_of_nonneg _ _ hs.le, mul_one,
    ← mul_assoc, mul_inv_cancel₀ hs.ne', one_mul]

-- A zero of the factor itself is treated as -infinity in the paper, not Real.log 0.
theorem rootUpper (u w : ℂ) {s : ℝ} (hs : 0 < s) (hne : w ≠ u) :
    log ‖w-u‖ ≤ circleAverage (fun t : ℂ => log ‖t-u‖) 0 s + log (1 + ‖w‖ / s) := by
  have hm : 0 < max s ‖u‖ := lt_of_lt_of_le hs (le_max_left _ _)
  rw [rootMean u hs, ← log_mul hm.ne' (by positivity)]
  apply log_le_log (norm_pos_iff.mpr (sub_ne_zero.mpr hne))
  have h := mul_le_mul_of_nonneg_right (le_max_left s ‖u‖) (div_nonneg (norm_nonneg w) hs.le)
  rw [mul_div_cancel₀ _ hs.ne'] at h
  linarith only [norm_sub_le w u, h, le_max_right s ‖u‖]

-- Uniform phase changes rotate the integration segment instead of the root.
theorem rotatedDistance (u x e : ℂ) (he : ‖e‖ = 1) (hx : ‖x‖ ≤ 1) :
    |‖x-e*u‖ - ‖x-u‖| ≤ ‖1-e‖ := by
  have heq : ‖x-u‖ = ‖e*(x-u)‖ := by rw [norm_mul, he, one_mul]
  rw [heq]
  refine (abs_norm_sub_norm_le _ _).trans ?_
  rw [show x-e*u-e*(x-u) = (1-e)*x by ring, norm_mul]
  exact mul_le_of_le_one_right (norm_nonneg _) hx

theorem clippedLog {a b ε : ℝ} (hε : 0 < ε) :
    log (max ε a) - log (max ε b) ≤ |a-b| / ε := by
  have hb := lt_of_lt_of_le hε (le_max_left ε b)
  have ha := lt_of_lt_of_le hε (le_max_left ε a)
  rw [← log_div ha.ne' hb.ne']
  refine (log_le_sub_one_of_pos (div_pos ha hb)).trans ?_
  rw [sub_le_iff_le_add, div_le_iff₀ hb]
  have h := mul_le_mul_of_nonneg_left (le_max_left ε b) (div_nonneg (abs_nonneg (a-b)) hε.le)
  rw [div_mul_cancel₀ _ hε.ne'] at h
  apply max_le <;> linarith [le_abs_self (a-b), le_max_left ε b, le_max_right ε b, abs_nonneg (a-b)]

-- The arc may move with both the radius and the location of the putative dip.
theorem phaseLower {Ω : Type} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {I : Type} {l : Filter I} (f : I → Ω → ℝ) (M : ℝ)
    (hint : ∀ i, Integrable (f i) μ)
    (hmean : ∀ i, M ≤ ∫ x, f i x ∂μ)
    (hupper : ∀ a : ℝ, 0 < a → ∀ᶠ i in l, ∀ x, f i x ≤ M+a)
    (harc : ∀ a : ℝ, 0 < a → ∃ ρ : ℝ, 0 < ρ ∧ ∀ i x, ∃ A : Set Ω,
      MeasurableSet A ∧ ρ ≤ μ.real A ∧ ∀ y ∈ A, f i y ≤ f i x + a) :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ i in l, ∀ x, M-ε < f i x := by
  intro ε hε
  obtain ⟨ρ, hρ, harr⟩ := harc (ε/2) (by linarith)
  filter_upwards [hupper (ρ*ε/4) (by positivity)] with i hi
  intro x
  by_contra! hbad
  obtain ⟨A, hA, hmass, hlocal⟩ := harr i x
  let C := M+ρ*ε/4
  have hc : Integrable (fun _ : Ω => C) μ := integrable_const C
  have hg : Integrable (A.indicator (fun _ => ε/2)) μ := (integrable_const _).indicator hA
  have hbound : f i ≤ fun y => C - A.indicator (fun _ => ε/2) y := by
    intro y
    change f i y ≤ C - A.indicator (fun _ => ε/2) y
    by_cases hy : y ∈ A
    · rw [Set.indicator_of_mem hy]
      unfold C
      linarith [hlocal y hy, mul_pos hρ hε]
    · rw [Set.indicator_of_notMem hy, sub_zero]
      exact hi y
  have h := (hmean i).trans (integral_mono (hint i) (hc.sub hg) hbound)
  change M ≤ ∫ y, C - A.indicator (fun _ => ε/2) y ∂μ at h
  rw [integral_sub hc hg, integral_const, probReal_univ, one_smul,
      integral_indicator_const _ hA, smul_eq_mul] at h
  unfold C at h
  linarith only [h, mul_pos hρ hε, mul_le_mul_of_nonneg_right hmass hε.le]

theorem inverseEntry (a b c x : ℂ) {T : ℝ} (ha : ‖a‖ ≤ T) (hb : ‖b‖ ≤ T)
    (hc : ‖c‖ ≤ T) (hid : x^2 = a*(b-c)) : ‖x‖^2 ≤ 2*T^2 := by
  rw [← norm_pow, hid, norm_mul]
  have h := mul_le_mul ha ((norm_sub_le b c).trans (add_le_add hb hc))
    (norm_nonneg _) ((norm_nonneg _).trans ha)
  linarith only [h]

#print axioms complement
#print axioms rootMean
#print axioms rootUpper
#print axioms rotatedDistance
#print axioms clippedLog
#print axioms phaseLower
#print axioms inverseEntry
end LocalAudit2675
