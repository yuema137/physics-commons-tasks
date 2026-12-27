import Schmid.KernelDefs
import Schmid.Abel
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Sinc
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Real.Pi.Bounds

/-!
# Uniform estimates for `log sin`

`Λ_P' = -(π/P) cot(πt/P)` is Lipschitz with constant `π²/(4d²)` at distance `≥ d` from `Pℤ`, and
`log sinc` has a Lipschitz derivative near `0`.  Third derivatives are not needed.
-/

namespace Schmid.Kernel

open Finset Set

/-- Mean value inequality on a segment of `[-L, L]` or any interval. -/
lemma mvt {f f' : ℝ → ℝ} {α β C : ℝ} (hf : ∀ x ∈ Icc α β, HasDerivAt f (f' x) x)
    (hb : ∀ x ∈ Icc α β, |f' x| ≤ C) {x y : ℝ} (hx : x ∈ Icc α β) (hy : y ∈ Icc α β) :
    |f x - f y| ≤ C * |x - y| := by
  have := (convex_Icc α β).norm_image_sub_le_of_norm_hasDerivWithin_le
    (fun z hz => (hf z hz).hasDerivWithinAt) hb hy hx
  simpa [Real.norm_eq_abs] using this

/-- **Difference kernels.** If `H(0) = 0` and `H'` is bounded by `A` and Lipschitz with constant `A`
on `[-L,L]`, then the kernel `H(s-s')` costs at most `A` times the noises. -/
theorem diff_kernel {ι ι' : Type*} [DecidableEq ι] [DecidableEq ι'] (S : Finset ι) (S' : Finset ι')
    (s q : ι → ℝ) (s' q' : ι' → ℝ) (H H' : ℝ → ℝ) {A a L : ℝ} (hA : 0 ≤ A) (ha : 0 ≤ a)
    (hL0 : 0 ≤ L) (hL : L ≤ 1) (hs : ∀ k ∈ S, a ≤ s k ∧ s k ≤ a + L)
    (hs' : ∀ k ∈ S', a ≤ s' k ∧ s' k ≤ a + L) (H0 : H 0 = 0)
    (Hd : ∀ h ∈ Icc (-L) L, HasDerivAt H (H' h) h) (Hb : ∀ h ∈ Icc (-L) L, |H' h| ≤ A)
    (Hl : ∀ x ∈ Icc (-L) L, ∀ y ∈ Icc (-L) L, |H' x - H' y| ≤ A * |x - y|) :
    |∑ k ∈ S, ∑ l ∈ S', q k * q' l * H (s k - s' l)| ≤ A * (noise S s q + noise S' s' q') := by
  refine abel_two S S' s q s' q' (fun x z => H (x - z)) hA ha (a' := a + L) (by linarith)
    (by linarith) hs hs' (by simp [H0, hA]) ?_ ?_ ?_
  · intro x y hx hx' hy hy'
    have := mvt Hd Hb (x := x - a) (y := y - a) ⟨by linarith, by linarith⟩ ⟨by linarith, by linarith⟩
    simpa using this
  · intro x y hx hx' hy hy'
    have := mvt Hd Hb (x := a - x) (y := a - y) ⟨by linarith, by linarith⟩ ⟨by linarith, by linarith⟩
    rw [show a - x - (a - y) = -(x - y) by ring, abs_neg] at this
    exact this
  · intro x y z w hx hx' hy hy' hz hz' hw hw'
    have h1 : ∀ t ∈ Icc a (a + L), HasDerivAt (fun t => H (x - t) - H (y - t))
        (-(H' (x - t)) + H' (y - t)) t := by
      intro t ht
      have e1 := (Hd (x - t) ⟨by linarith [ht.2], by linarith [ht.1]⟩).comp t
        ((hasDerivAt_id t).const_sub x)
      have e2 := (Hd (y - t) ⟨by linarith [ht.2], by linarith [ht.1]⟩).comp t
        ((hasDerivAt_id t).const_sub y)
      exact (e1.sub e2).congr_deriv (by ring)
    have h2 : ∀ t ∈ Icc a (a + L), |-(H' (x - t)) + H' (y - t)| ≤ A * |x - y| := by
      intro t ht
      have := Hl (x - t) ⟨by linarith [ht.2], by linarith [ht.1]⟩ (y - t)
        ⟨by linarith [ht.2], by linarith [ht.1]⟩
      rw [show x - t - (y - t) = x - y by ring] at this
      rw [show -(H' (x - t)) + H' (y - t) = -(H' (x - t) - H' (y - t)) by ring, abs_neg]
      exact this
    exact mvt h1 h2 ⟨hz, hz'⟩ ⟨hw, hw'⟩

/-! ### The kernel `Λ_P` -/

lemma LamP_neg (P t : ℝ) : LamP P (-t) = LamP P t := by
  simp [LamP, neg_div]

lemma LamP_add_int {P : ℝ} (hP : P ≠ 0) (t : ℝ) (z : ℤ) : LamP P (t + z * P) = LamP P t := by
  rw [LamP, LamP, show Real.pi * (t + z * P) / P = Real.pi * t / P + z * Real.pi by field_simp,
    Real.sin_add_int_mul_pi, ← Real.log_abs, ← Real.log_abs (P / Real.pi * _)]
  congr 2
  rw [abs_mul, abs_mul, abs_mul, abs_zpow, abs_neg, abs_one, one_zpow, one_mul]

/-- `Λ_P'`. -/
noncomputable def dLam (P t : ℝ) : ℝ := -(Real.pi / P * Real.cot (Real.pi * t / P))

lemma sin_lower {P d t : ℝ} (hd : 0 < d) (h1 : d ≤ t) (h2 : t ≤ P - d) :
    2 * d / P ≤ Real.sin (Real.pi * t / P) := by
  have hP : 0 < P := by linarith
  have ht : 0 < t := by linarith
  have hpi := Real.pi_pos
  rcases le_total t (P / 2) with h | h
  · have := Real.mul_le_sin (x := Real.pi * t / P) (by positivity)
      (by rw [div_le_iff₀ hP]; nlinarith)
    refine le_trans ?_ this
    rw [show 2 / Real.pi * (Real.pi * t / P) = 2 * t / P by field_simp]
    gcongr
  · have e : Real.sin (Real.pi * t / P) = Real.sin (Real.pi * (P - t) / P) := by
      rw [show Real.pi * (P - t) / P = Real.pi - Real.pi * t / P by field_simp, Real.sin_pi_sub]
    have := Real.mul_le_sin (x := Real.pi * (P - t) / P)
      (div_nonneg (mul_nonneg hpi.le (by linarith)) hP.le)
      (by rw [div_le_iff₀ hP]; nlinarith)
    rw [e]
    refine le_trans ?_ this
    rw [show 2 / Real.pi * (Real.pi * (P - t) / P) = 2 * (P - t) / P by field_simp]
    gcongr; linarith

lemma hasDerivAt_LamP {P t : ℝ} (h0 : 0 < t) (h1 : t < P) : HasDerivAt (LamP P) (dLam P t) t := by
  have hP : 0 < P := h0.trans h1
  have hs : 0 < Real.sin (Real.pi * t / P) := by
    have := sin_lower (P := P) (d := min t (P - t)) (t := t) (lt_min h0 (by linarith))
      (min_le_left _ _) (by linarith [min_le_right t (P - t)])
    refine lt_of_lt_of_le ?_ this
    have : 0 < min t (P - t) := lt_min h0 (by linarith)
    exact div_pos (by linarith) hP
  have e1 : HasDerivAt (fun t => Real.pi * t / P) (Real.pi / P) t := by
    have := ((hasDerivAt_id t).const_mul Real.pi).div_const P
    simpa using this
  have e2 := ((e1.sin.const_mul (P / Real.pi)).log
    (mul_pos (div_pos hP Real.pi_pos) hs).ne').neg
  refine e2.congr_deriv ?_
  rw [dLam, Real.cot_eq_cos_div_sin]
  have := Real.pi_pos.ne'
  field_simp

lemma hasDerivAt_dLam {P t : ℝ} (h0 : 0 < t) (h1 : t < P) :
    HasDerivAt (dLam P) ((Real.pi / P) ^ 2 / Real.sin (Real.pi * t / P) ^ 2) t := by
  have hP : 0 < P := h0.trans h1
  have hs : Real.sin (Real.pi * t / P) ≠ 0 := by
    have hd : 0 < min t (P - t) := lt_min h0 (by linarith)
    have := sin_lower (P := P) (d := min t (P - t)) (t := t) hd
      (min_le_left _ _) (by linarith [min_le_right t (P - t)])
    exact (lt_of_lt_of_le (div_pos (by linarith) hP) this).ne'
  have e1 : HasDerivAt (fun t => Real.pi * t / P) (Real.pi / P) t := by
    have := ((hasDerivAt_id t).const_mul Real.pi).div_const P
    simpa using this
  have e2 := ((e1.cos.div e1.sin hs).const_mul (Real.pi / P)).neg
  have e3 : dLam P = fun t => -(Real.pi / P * (Real.cos (Real.pi * t / P) / Real.sin (Real.pi * t / P))) := by
    funext t; rw [dLam, Real.cot_eq_cos_div_sin]
  rw [e3]
  refine e2.congr_deriv ?_
  have h := Real.sin_sq_add_cos_sq (Real.pi * t / P)
  field_simp
  linarith

lemma dLam_abs {P d t : ℝ} (hd : 0 < d) (h1 : d ≤ t) (h2 : t ≤ P - d) :
    |dLam P t| ≤ Real.pi / (2 * d) := by
  have hP : 0 < P := by linarith
  have hs := sin_lower hd h1 h2
  have hs0 : 0 < 2 * d / P := by positivity
  have hpi := Real.pi_pos
  rw [dLam, abs_neg, abs_mul, abs_of_pos (div_pos hpi hP), Real.cot_eq_cos_div_sin, abs_div,
    abs_of_pos (hs0.trans_le hs)]
  calc _ ≤ Real.pi / P * (1 / (2 * d / P)) := by
        gcongr; exact Real.abs_cos_le_one _
    _ = _ := by field_simp

lemma dLam_lip {P d x y : ℝ} (hd : 0 < d) (hx : x ∈ Icc d (P - d)) (hy : y ∈ Icc d (P - d)) :
    |dLam P x - dLam P y| ≤ Real.pi ^ 2 / (4 * d ^ 2) * |x - y| := by
  have hP : 0 < P := by linarith [hx.1, hx.2]
  refine mvt (fun z hz => hasDerivAt_dLam (by linarith [hz.1]) (by linarith [hz.2])) ?_ hx hy
  intro z hz
  have hs := sin_lower hd hz.1 hz.2
  have hs0 : 0 < 2 * d / P := by positivity
  rw [abs_of_nonneg (by positivity)]
  calc _ ≤ (Real.pi / P) ^ 2 / (2 * d / P) ^ 2 := by gcongr
    _ = _ := by field_simp; ring

/-! ### `log sinc` near `0` -/

/-- The derivative of `-log sinc`: `1/x - cot x`, and `0` at `0`. -/
noncomputable def dSinc (x : ℝ) : ℝ := 1 / x - Real.cot x

lemma dSinc_zero : dSinc 0 = 0 := by simp [dSinc, Real.cot_eq_cos_div_sin]

lemma dSinc_neg (x : ℝ) : dSinc (-x) = -dSinc x := by
  simp [dSinc, Real.cot_eq_cos_div_sin, div_neg]; ring

lemma half_le_sin {x : ℝ} (h0 : 0 < x) (h1 : x ≤ 1) : 3 / 4 * x ≤ Real.sin x := by
  have := Real.sin_gt_sub_cube h0
  nlinarith [mul_pos h0 h0, mul_nonneg h0.le (mul_nonneg h0.le (sub_nonneg.2 h1))]

lemma dSinc_bound {x : ℝ} (h0 : 0 < x) (h1 : x ≤ 1) : |dSinc x| ≤ x := by
  have hs := half_le_sin h0 h1
  have hs0 : 0 < Real.sin x := by linarith
  have h2 := Real.sin_lt h0
  have h3 := Real.sin_gt_sub_cube h0
  have h4 := Real.one_sub_sq_div_two_le_cos (x := x)
  have h5 := Real.cos_le_one x
  rw [dSinc, Real.cot_eq_cos_div_sin, show 1 / x - Real.cos x / Real.sin x =
    (Real.sin x - x * Real.cos x) / (x * Real.sin x) by field_simp, abs_div,
    abs_of_pos (mul_pos h0 hs0), div_le_iff₀ (mul_pos h0 hs0), abs_le]
  have h6 : x * (1 - x ^ 2 / 2) ≤ x * Real.cos x := mul_le_mul_of_nonneg_left h4 h0.le
  have h7 : x * Real.cos x ≤ x := by nlinarith
  have h8 : x ^ 2 * (3 / 4 * x) ≤ x ^ 2 * Real.sin x := mul_le_mul_of_nonneg_left hs (sq_nonneg x)
  have h9 : 0 < x ^ 3 := by positivity
  constructor <;> nlinarith

lemma dSinc_lip_pos {x y : ℝ} (hx : 0 < x) (hx1 : x ≤ 1) (hy : 0 < y) (hy1 : y ≤ 1) :
    |dSinc x - dSinc y| ≤ 2 * |x - y| := by
  have hd : ∀ z ∈ Icc (min x y) 1, HasDerivAt dSinc (1 / Real.sin z ^ 2 - 1 / z ^ 2) z := by
    intro z hz
    have hz0 : 0 < z := lt_of_lt_of_le (lt_min hx hy) hz.1
    have hs0 : 0 < Real.sin z := by linarith [half_le_sin hz0 hz.2]
    have e := (hasDerivAt_inv hz0.ne').sub ((Real.hasDerivAt_cos z).div (Real.hasDerivAt_sin z) hs0.ne')
    have e3 : dSinc = fun z => z⁻¹ - Real.cos z / Real.sin z := by
      funext t; rw [dSinc, Real.cot_eq_cos_div_sin, one_div]
    rw [e3]
    refine e.congr_deriv ?_
    have h := Real.sin_sq_add_cos_sq z
    field_simp; nlinarith
  refine mvt hd ?_ ⟨min_le_left _ _, hx1⟩ ⟨min_le_right _ _, hy1⟩
  intro z hz
  have hz0 : 0 < z := lt_of_lt_of_le (lt_min hx hy) hz.1
  have hs := half_le_sin hz0 hz.2
  have hs0 : 0 < Real.sin z := by linarith
  have h2 := Real.sin_lt hz0
  have h3 := Real.sin_gt_sub_cube hz0
  have hpos : 0 < Real.sin z ^ 2 * z ^ 2 := by positivity
  rw [show 1 / Real.sin z ^ 2 - 1 / z ^ 2 = (z ^ 2 - Real.sin z ^ 2) / (Real.sin z ^ 2 * z ^ 2) by
    field_simp, abs_div, abs_of_pos hpos, div_le_iff₀ hpos, abs_of_nonneg (by nlinarith)]
  have h4 : z ^ 2 - Real.sin z ^ 2 ≤ z ^ 3 / 4 * (2 * z) := by
    have : z ^ 2 - Real.sin z ^ 2 = (z - Real.sin z) * (z + Real.sin z) := by ring
    rw [this]; apply mul_le_mul <;> nlinarith [pow_pos hz0 3]
  have h5 : (3 / 4 * z) ^ 2 ≤ Real.sin z ^ 2 := by gcongr
  have h6 : (3 / 4 * z) ^ 2 * z ^ 2 ≤ Real.sin z ^ 2 * z ^ 2 := by gcongr
  nlinarith [pow_pos hz0 4]

lemma dSinc_lip {x y : ℝ} (hx : x ∈ Icc (-1:ℝ) 1) (hy : y ∈ Icc (-1:ℝ) 1) :
    |dSinc x - dSinc y| ≤ 2 * |x - y| := by
  have key : ∀ x y : ℝ, 0 < x → x ≤ 1 → -1 ≤ y → y ≤ 1 → |dSinc x - dSinc y| ≤ 2 * |x - y| := by
    intro x y hx hx1 hy hy1
    have bx := dSinc_bound hx hx1
    rcases lt_trichotomy y 0 with h | h | h
    · have by' := dSinc_bound (x := -y) (by linarith) (by linarith)
      rw [dSinc_neg, abs_neg] at by'
      rw [abs_of_pos (by linarith : 0 < x - y)]
      refine (abs_sub _ _).trans ?_
      linarith
    · rw [h, dSinc_zero, sub_zero, sub_zero, abs_of_pos hx]; linarith
    · exact dSinc_lip_pos hx hx1 h hy1
  rcases lt_trichotomy x 0 with h | h | h
  · have := key (-x) (-y) (by linarith) (by linarith [hx.1]) (by linarith [hy.2]) (by linarith [hy.1])
    rw [dSinc_neg, dSinc_neg, show -dSinc x - -dSinc y = -(dSinc x - dSinc y) by ring, abs_neg,
      show -x - -y = -(x - y) by ring, abs_neg] at this
    exact this
  · rcases lt_trichotomy y 0 with h' | h' | h'
    · have := dSinc_bound (x := -y) (by linarith) (by linarith [hy.1])
      rw [dSinc_neg, abs_neg] at this
      rw [h, dSinc_zero, zero_sub, abs_neg, zero_sub, abs_neg, abs_of_neg h']; linarith
    · simp [h, h']
    · have := dSinc_bound h' hy.2
      rw [h, dSinc_zero, zero_sub, abs_neg, zero_sub, abs_neg, abs_of_pos h']; linarith
  · exact key x y h hx.2 hy.1 hy.2

lemma sinc_pos {x : ℝ} (hx : x ∈ Icc (-1:ℝ) 1) : 0 < Real.sinc x := by
  rcases lt_trichotomy x 0 with h | h | h
  · rw [← Real.sinc_neg, Real.sinc_of_ne_zero (by linarith)]
    have := half_le_sin (x := -x) (by linarith) (by linarith [hx.1])
    exact div_pos (by linarith) (by linarith)
  · rw [h, Real.sinc_zero]; norm_num
  · rw [Real.sinc_of_ne_zero h.ne']
    have := half_le_sin h hx.2
    exact div_pos (by linarith) h

lemma hasDerivAt_sinc_zero : HasDerivAt Real.sinc 0 0 := by
  have key : ∀ x : ℝ, 0 < x → x ≤ 1 → |Real.sinc x - 1| ≤ x ^ 2 := by
    intro x h0 h1
    have h2 := Real.sin_lt h0
    have h3 := Real.sin_gt_sub_cube h0
    rw [Real.sinc_of_ne_zero h0.ne', show Real.sin x / x - 1 = (Real.sin x - x) / x by field_simp,
      abs_div, abs_of_pos h0, div_le_iff₀ h0, abs_le]
    constructor <;> nlinarith [pow_pos h0 3]
  rw [hasDerivAt_iff_isLittleO_nhds_zero]
  simp only [zero_add, Real.sinc_zero, smul_zero, sub_zero]
  have : (fun h : ℝ => Real.sinc h - 1) =O[nhds 0] fun h => h ^ 2 := by
    apply Asymptotics.IsBigO.of_bound 1
    filter_upwards [Icc_mem_nhds (by norm_num : (-1:ℝ) < 0) (by norm_num : (0:ℝ) < 1)] with x hx
    rw [Real.norm_eq_abs, Real.norm_eq_abs, one_mul, abs_of_nonneg (sq_nonneg x)]
    rcases lt_trichotomy x 0 with h | h | h
    · have := key (-x) (by linarith) (by linarith [hx.1])
      rwa [Real.sinc_neg, neg_sq] at this
    · simp [h]
    · exact key x h hx.2
  refine this.trans_isLittleO ?_
  simpa using Asymptotics.isLittleO_pow_pow (𝕜 := ℝ) (m := 1) (n := 2) (by norm_num)

lemma hasDerivAt_logSinc {x : ℝ} (hx : x ∈ Icc (-1:ℝ) 1) :
    HasDerivAt (fun x => -Real.log (Real.sinc x)) (dSinc x) x := by
  have hp := sinc_pos hx
  by_cases h : x = 0
  · subst h
    have := (hasDerivAt_sinc_zero.log hp.ne').neg
    exact this.congr_deriv (by simp [dSinc_zero])
  · have h1 : HasDerivAt (fun y => Real.sin y / y) ((Real.cos x * x - Real.sin x * 1) / x ^ 2) x :=
      (Real.hasDerivAt_sin x).div (hasDerivAt_id x) h
    have h2 : HasDerivAt Real.sinc ((Real.cos x * x - Real.sin x * 1) / x ^ 2) x := by
      refine h1.congr_of_eventuallyEq ?_
      filter_upwards [isOpen_ne.mem_nhds h] with y hy
      exact Real.sinc_of_ne_zero hy
    refine (h2.log hp.ne').neg.congr_deriv ?_
    rw [Real.sinc_of_ne_zero h] at hp ⊢
    have hs : Real.sin x ≠ 0 := fun h0 => by rw [h0, zero_div] at hp; exact lt_irrefl _ hp
    rw [dSinc, Real.cot_eq_cos_div_sin]
    field_simp; ring

end Schmid.Kernel
