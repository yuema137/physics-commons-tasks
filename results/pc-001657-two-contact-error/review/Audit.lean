import Mathlib.MeasureTheory.Integral.IntervalIntegral.AbsolutelyContinuousFun
import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open MeasureTheory Set Filter
open scoped NNReal
namespace LocalAudit1657

-- L and R are cumulative masses at the left and just before the right endpoint,
-- measured in units of one quantile. No claim about endpoint atoms is needed.
theorem quantile {L R : ℝ} {m : ℕ} (hl : 0 ≤ L) (hr : R ≤ (m : ℝ))
    (hg : ∀ j : ℕ, 0 < j → j < m → ¬ (L < (j : ℝ) ∧ (j : ℝ) < R)) :
    R-L ≤ 1 := by
  by_contra! h
  let j := ⌊L⌋₊ + 1
  have he : (j : ℝ) = (⌊L⌋₊ : ℝ) + 1 := by simp [j]
  have hj : (j : ℝ) < R := by linarith [Nat.floor_le hl]
  exact hg j (Nat.succ_pos _) (Nat.cast_lt.mp (hj.trans_le hr))
    ⟨by linarith [Nat.lt_floor_add_one L], hj⟩

-- Contracted quantities: u=kU, h=kΔG, e=E_i, c=C_i, p=ΔP-ℓ_i ΔG.
theorem cancel (u h e c p b : ℝ) :
    (1+u)*(p+b*(e+c))-(b*u+h)*e = (1+u)*(p+b*c)+(b-h)*e := by ring

theorem signGain {σ A D D' C α L : ℝ} (hs : σ = 1 ∨ σ = -1)
    (ha : 0 ≤ A) (ha' : A ≤ 3/2) (hα : 0 ≤ α) (hc : 0 ≤ C)
    (hd : |D-D'| ≤ C*α) (hl : 2*C+1 ≤ L*D') :
    α ≤ σ*(A*D-(A-L*σ*α)*D') := by
  have h₁ : -(C*α) ≤ σ*(D-D') := by
    rcases hs with rfl | rfl <;> linarith [(abs_le.mp hd).1, (abs_le.mp hd).2]
  have h₂ := mul_le_mul_of_nonneg_left h₁ ha
  have h₃ := mul_le_mul_of_nonneg_right ha' (mul_nonneg hc hα)
  have h₄ := mul_le_mul_of_nonneg_right hl hα
  rcases hs with rfl | rfl <;> linarith [mul_nonneg hc hα]

noncomputable def swept (p q w : ℝ) : ℝ → ℝ :=
  (Ico (min p q) (max p q)).indicator (fun _ => w)

theorem oneLabel (p q d x : ℝ) :
    |(if p ≤ x then d else 0) - (if q ≤ x then d else 0)| = swept p q |d| x := by
  have he : x ∈ Ico (min p q) (max p q) ↔
      (p ≤ x ∨ q ≤ x) ∧ (¬ p ≤ x ∨ ¬ q ≤ x) := by
    rw [mem_Ico, min_le_iff, lt_max_iff, lt_iff_not_ge, lt_iff_not_ge]
  by_cases hp : p ≤ x <;> by_cases hq : q ≤ x <;>
    simp [swept, Set.indicator, he, hp, hq]

-- The list of label positions may be permuted and the swept intervals may overlap.
theorem restart {ι : Type} (s : Finset ι) (p q d : ι → ℝ) {h : ℝ}
    (hh : ∀ i ∈ s, |q i-p i| ≤ h) :
    (∫ x : ℝ, |(∑ i ∈ s, if p i ≤ x then d i else 0) -
                 (∑ i ∈ s, if q i ≤ x then d i else 0)|) ≤ h * ∑ i ∈ s, |d i| := by
  let f (r : ι → ℝ) (x : ℝ) := ∑ i ∈ s, if r i ≤ x then d i else 0
  let g (i : ι) := swept (p i) (q i) |d i|
  have hi : ∀ i ∈ s, Integrable (g i) volume := by
    intro i _
    exact (integrable_indicator_iff measurableSet_Ico).mpr
      (integrableOn_const measure_Ico_lt_top.ne)
  have hm (r : ι → ℝ) : Measurable (f r) := by
    apply Finset.measurable_sum
    intro i _
    exact Measurable.ite measurableSet_Ici measurable_const measurable_const
  have hp : (fun x => |f p x-f q x|) ≤ fun x => ∑ i ∈ s, g i x := by
    intro x
    change |f p x-f q x| ≤ ∑ i ∈ s, g i x
    unfold f
    rw [← Finset.sum_sub_distrib]
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    exact Finset.sum_le_sum (fun i _ => (oneLabel (p i) (q i) (d i) x).le)
  have hg := integrable_finsetSum s hi
  have hm' : Measurable (fun x => |f p x-f q x|) :=
    continuous_abs.measurable.comp ((hm p).sub (hm q))
  have hf : Integrable (fun x => |f p x-f q x|) volume := by
    apply hg.mono' hm'.aestronglyMeasurable
    exact Eventually.of_forall (fun x => by rw [Real.norm_eq_abs, abs_abs]; exact hp x)
  refine (integral_mono hf hg hp).trans ?_
  rw [integral_finsetSum s hi, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i his
  unfold g swept
  rw [integral_indicator_const _ measurableSet_Ico, Real.volume_real_Ico_of_le min_le_max,
    max_sub_min_eq_abs, smul_eq_mul]
  exact mul_le_mul_of_nonneg_right (hh i his) (abs_nonneg _)

theorem pullback {X : Type} [PseudoMetricSpace X] (S : ℝ → X → X) (L : ℝ)
    (law : ∀ t u, 0 ≤ t → 0 ≤ u → ∀ x, S (t+u) x = S t (S u x))
    (lip : ∀ t, 0 ≤ t → ∀ x y, dist (S t x) (S t y) ≤ L * dist x y)
    (b t h : ℝ) (hh : 0 ≤ h) (ht : t+h ≤ b) (x y z : X) :
    dist (S (b-(t+h)) y) z - dist (S (b-t) x) z ≤ L * dist y (S h x) := by
  have h₀ : 0 ≤ b-(t+h) := by linarith
  have he : S (b-t) x = S (b-(t+h)) (S h x) := by
    simpa only [show b-(t+h)+h = b-t by ring] using law (b-(t+h)) h h₀ hh x
  rw [he]
  exact (le_abs_self _).trans ((abs_dist_sub_le _ _ _).trans (lip _ h₀ y (S h x)))

theorem segment {a b : ℝ} {K : ℝ≥0} {f g : ℝ → ℝ} (hab : a ≤ b)
    (hf : LipschitzOnWith K f (uIcc a b)) (hg : IntervalIntegrable g volume a b)
    (hd : deriv f ≤ᵐ[volume.restrict (Icc a b)] g) :
    f b - f a ≤ ∫ x in a..b, g x := by
  have hc := hf.absolutelyContinuousOnInterval
  rw [← hc.integral_deriv_eq_sub]
  exact intervalIntegral.integral_mono_ae_restrict hab hc.intervalIntegrable_deriv hg hd

-- A_i before a segment, B_i after it. The last jump can have zero cost.
theorem stitch (n : ℕ) (A B cost jump : ℕ → ℝ) (L : ℝ)
    (hc : ∀ i < n, B i-A i ≤ L*cost i)
    (hj : ∀ i < n, A (i+1)-B i ≤ L*jump i) :
    A n-A 0 ≤ L * ∑ i ∈ Finset.range n, (cost i+jump i) := by
  rw [← Finset.sum_range_sub A n, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  linarith [hc i (Finset.mem_range.mp hi), hj i (Finset.mem_range.mp hi)]

#print axioms quantile
#print axioms cancel
#print axioms signGain
#print axioms oneLabel
#print axioms restart
#print axioms pullback
#print axioms segment
#print axioms stitch
end LocalAudit1657
