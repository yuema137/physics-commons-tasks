import Schmid.DiscRing
import Mathlib.Analysis.SpecialFunctions.Complex.LogBounds

/-!
# The coordinate of Section 9 and Moebius invariance (item B2)

On the time circle of length `L` take `x ∈ (0,1)`, `t = tm L B x`, `tan(πt/L) = tan(π(x-1/2))/B`; this is the paper's
`x = f_R(t/l)`, `B = L/(πl)`, shifted by `1/2` so that the far point is `x = 0`.  In the variable `e^{2πit/L}` it is the
Moebius map with the real parameter `a = (B-1)/(B+1)`.

* `near_om` : the point `e^{2πit/L}`, moved inside the disc by the factor `r = 1 - (1-a²)/M`, has an image which
  satisfies the hypotheses of `disc_ring`, uniformly in `a`, on the cells with `sin²(πx) ≥ c₁`.
* `log_form_inv` : Moebius invariance of `-log|1 - z z̄'|` on neutral charges.
* `damped_form` : `∑_k r^{2k} |û_k|²/k ≤ ū·C_M ū + K ∑_i |u_i|_*²`.
-/

namespace Schmid.Disc

open Finset Real Kernel

/-- `e^{2πix}`. -/
noncomputable def ex (x : ℝ) : ℂ := Complex.exp (((2 * π * x : ℝ) : ℂ) * Complex.I)

lemma ex_norm (x : ℝ) : ‖ex x‖ = 1 := Complex.norm_exp_ofReal_mul_I _
lemma ex_add (x y : ℝ) : ex (x + y) = ex x * ex y := by
  unfold ex; rw [← Complex.exp_add]; congr 1; push_cast; ring
lemma ex_re (x : ℝ) : (ex x).re = cos (2 * π * x) := Complex.exp_ofReal_mul_I_re _
lemma ex_sub_le (x y : ℝ) : ‖ex x - ex y‖ ≤ 2 * π * |x - y| := by
  have e : ex x - ex y = ex y * (Complex.exp (Complex.I * ((2 * π * (x - y) : ℝ) : ℂ)) - 1) := by
    have : ex x = ex y * ex (x - y) := by rw [← ex_add]; congr 1; ring
    rw [this, mul_sub, mul_one]; congr 2; unfold ex; congr 1; ring
  rw [e, norm_mul, ex_norm, one_mul]
  refine (Real.norm_exp_I_mul_ofReal_sub_one_le).trans (le_of_eq ?_)
  rw [Real.norm_eq_abs, abs_mul, abs_of_pos two_pi_pos]

/-! ### The factor `Ω` -/

noncomputable def nu (a η : ℝ) (e : ℂ) : ℂ := 1 - η * (1 + a * (starRingEnd ℂ) e)
noncomputable def de (a η : ℝ) (e : ℂ) : ℂ := 1 + η * a * (a + e)
noncomputable def Om (a η : ℝ) (e : ℂ) : ℂ := nu a η e / de a η e

variable {a η : ℝ} {e : ℂ}

lemma unit_sq (he : ‖e‖ = 1) : e.re ^ 2 + e.im ^ 2 = 1 := by
  have := Complex.normSq_eq_norm_sq e
  rw [he, Complex.normSq_apply] at this; linarith

lemma de_ge (ha : 0 ≤ a) (ha1 : a ≤ 1) (hη : 0 ≤ η) (hη1 : η ≤ 1) (he : ‖e‖ = 1) : 3 / 4 ≤ ‖de a η e‖ := by
  refine le_trans ?_ (Complex.re_le_norm _)
  have h : (de a η e).re = 1 + η * (a * (a + e.re)) := by simp [de]; ring
  have r : -1 ≤ e.re := by have := unit_sq he; nlinarith [sq_nonneg e.im]
  have b : -(1/4) ≤ a * (a + e.re) := by nlinarith [sq_nonneg (a - 1/2)]
  rw [h]; nlinarith

lemma de_le (ha : 0 ≤ a) (ha1 : a ≤ 1) (hη : 0 ≤ η) (hη1 : η ≤ 1) (he : ‖e‖ = 1) : ‖de a η e‖ ≤ 3 := by
  unfold de
  refine (norm_add_le _ _).trans ?_
  have h2 : ‖(a:ℂ) + e‖ ≤ 2 := (norm_add_le _ _).trans (by rw [he, Complex.norm_real, Real.norm_of_nonneg ha]; linarith)
  rw [norm_one, norm_mul, norm_mul, Complex.norm_real, Complex.norm_real, Real.norm_of_nonneg ha, Real.norm_of_nonneg hη]
  have : η * a ≤ 1 := mul_le_one₀ hη1 ha ha1
  have := mul_le_mul this h2 (norm_nonneg _) zero_le_one
  linarith

lemma Om_sq (ha : 0 ≤ a) (ha1 : a ≤ 1) (hη : 0 ≤ η) (hη1 : η ≤ 1) (he : ‖e‖ = 1) :
    ‖Om a η e‖ ^ 2 ≤ 1 - η * ((1 + e.re) / 2) / 9 := by
  have d0 := de_ge ha ha1 hη hη1 he
  have d1 := de_le ha ha1 hη hη1 he
  have u := unit_sq he
  have r : -1 ≤ e.re := by nlinarith [sq_nonneg e.im]
  have r1 : e.re ≤ 1 := by nlinarith [sq_nonneg e.im]
  have n1 : ‖nu a η e‖ ^ 2 = (1 - η * (1 + a * e.re)) ^ 2 + (η * a * e.im) ^ 2 := by
    rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply]; simp [nu]; ring
  have n2 : ‖de a η e‖ ^ 2 = (1 + η * a * (a + e.re)) ^ 2 + (η * a * e.im) ^ 2 := by
    rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply]; simp [de]; ring
  set P := 1 + a ^ 2 + 2 * a * e.re with hP
  have P1 : (1 + e.re) / 2 ≤ P := by
    rw [hP]; nlinarith [mul_nonneg (by linarith : 0 ≤ 1 - e.re) (sq_nonneg (1 - a)), mul_nonneg (by linarith : 0 ≤ 1 + e.re) (mul_nonneg ha (by linarith : 0 ≤ 2 + a))]
  have df : ‖de a η e‖ ^ 2 - ‖nu a η e‖ ^ 2 = η * (2 - η * (1 - a ^ 2)) * P := by rw [n1, n2, hP]; ring
  have k : η * ((1 + e.re) / 2) ≤ ‖de a η e‖ ^ 2 - ‖nu a η e‖ ^ 2 := by
    rw [df]
    have : 1 ≤ 2 - η * (1 - a ^ 2) := by nlinarith [mul_nonneg hη (sq_nonneg a)]
    have p0 : 0 ≤ (1 + e.re) / 2 := by linarith
    calc η * ((1 + e.re) / 2) ≤ η * P := mul_le_mul_of_nonneg_left P1 hη
      _ ≤ η * (2 - η * (1 - a ^ 2)) * P := by
        rw [mul_assoc]; exact mul_le_mul_of_nonneg_left (le_mul_of_one_le_left (p0.trans P1) this) hη
  have D0 : 0 < ‖de a η e‖ ^ 2 := by positivity
  have D9 : ‖de a η e‖ ^ 2 ≤ 9 := by nlinarith
  rw [Om, norm_div, div_pow, div_le_iff₀ D0]
  have p0 : 0 ≤ η * ((1 + e.re) / 2) := mul_nonneg hη (by linarith)
  nlinarith

lemma Om_sub_one (ha : 0 ≤ a) (ha1 : a ≤ 1) (hη : 0 ≤ η) (hη1 : η ≤ 1) (he : ‖e‖ = 1) : ‖Om a η e - 1‖ ≤ η * (16 / 3) := by
  have d0 := de_ge ha ha1 hη hη1 he
  have dn : de a η e ≠ 0 := norm_pos_iff.1 (by linarith)
  have h : Om a η e - 1 = -(η * ((1 + a * (starRingEnd ℂ) e) + a * (a + e))) / de a η e := by
    rw [Om, eq_div_iff dn, sub_mul, div_mul_cancel₀ _ dn]; unfold nu de; ring
  have b : ‖(1 + a * (starRingEnd ℂ) e) + a * (a + e)‖ ≤ 4 := by
    have a' : ‖(a:ℂ)‖ ≤ 1 := by rwa [Complex.norm_real, Real.norm_of_nonneg ha]
    have t1 : ‖(1:ℂ) + a * (starRingEnd ℂ) e‖ ≤ 2 := by
      refine (norm_add_le _ _).trans ?_
      rw [norm_one, norm_mul, RCLike.norm_conj, he]; linarith
    have t2 : ‖(a:ℂ) * (a + e)‖ ≤ 2 := by
      rw [norm_mul]
      have : ‖(a:ℂ) + e‖ ≤ 2 := (norm_add_le _ _).trans (by rw [he]; linarith)
      nlinarith [norm_nonneg (a:ℂ), norm_nonneg ((a:ℂ) + e)]
    exact (norm_add_le _ _).trans (by linarith)
  rw [h, norm_div, norm_neg, norm_mul, Complex.norm_real, Real.norm_of_nonneg hη, div_le_iff₀ (by linarith)]
  nlinarith [mul_le_mul_of_nonneg_left b hη]

lemma Om_lip (ha : 0 ≤ a) (ha1 : a ≤ 1) (hη : 0 ≤ η) (hη1 : η ≤ 1) {e' : ℂ} (he : ‖e‖ = 1) (he' : ‖e'‖ = 1)
    (hO : ‖Om a η e'‖ ≤ 1) : ‖Om a η e - Om a η e'‖ ≤ η * (8 / 3) * ‖e - e'‖ := by
  have d0 := de_ge ha ha1 hη hη1 he
  have d0' := de_ge ha ha1 hη hη1 he'
  have dn : de a η e ≠ 0 := norm_pos_iff.1 (by linarith)
  have dn' : de a η e' ≠ 0 := norm_pos_iff.1 (by linarith)
  have h : Om a η e - Om a η e' = (-(η * a * (starRingEnd ℂ) (e - e')) - Om a η e' * (η * a * (e - e'))) / de a η e := by
    rw [eq_div_iff dn, sub_mul, Om, div_mul_cancel₀ _ dn]
    have : de a η e = de a η e' + η * a * (e - e') := by unfold de; ring
    rw [this, mul_add, Om, div_mul_cancel₀ _ dn']
    unfold nu; rw [map_sub]; ring
  have k : ‖(η:ℂ) * a‖ ≤ η := by
    rw [norm_mul, Complex.norm_real, Complex.norm_real, Real.norm_of_nonneg ha, Real.norm_of_nonneg hη]; nlinarith
  have z := norm_nonneg (e - e')
  rw [h, norm_div, div_le_iff₀ (by linarith)]
  have t : ‖-(η * a * (starRingEnd ℂ) (e - e')) - Om a η e' * (η * a * (e - e'))‖ ≤ 2 * (η * ‖e - e'‖) := by
    refine (norm_sub_le _ _).trans ?_
    rw [norm_neg, norm_mul, RCLike.norm_conj, norm_mul (Om a η e'), norm_mul ((η:ℂ) * a)]
    have k1 := mul_le_mul_of_nonneg_right k z
    have k2 := mul_le_mul hO k1 (by positivity) zero_le_one
    linarith
  have := mul_nonneg hη z
  nlinarith

/-- **The hypotheses of `disc_ring`.** -/
theorem near_om {M : ℕ} (hM : 0 < M) (ha : 0 ≤ a) (ha1 : a ≤ 1) {c₁ x₀ : ℝ}
    (hx : ∀ s, 0 ≤ s → s ≤ 1 → c₁ ≤ sin (π * ((x₀ + s) / M)) ^ 2) :
    Near M 24 (exp (-(c₁ / 18))) fun s => ex (s / M) * Om a (1 / M) (-ex ((x₀ + s) / M)) := by
  have M0 : (0:ℝ) < M := by exact_mod_cast hM
  have M1 : (1:ℝ) ≤ M := by exact_mod_cast hM
  have hη : (0:ℝ) ≤ 1 / M := by positivity
  have hη1 : (1:ℝ) / M ≤ 1 := by rw [div_le_one M0]; exact M1
  have ne : ∀ y, ‖-ex y‖ = 1 := fun y => by rw [norm_neg, ex_norm]
  have pi4 : π < 3.15 := Real.pi_lt_d2
  have re : ∀ y, (1 + (-ex y).re) / 2 = sin (π * y) ^ 2 := fun y => by
    rw [Complex.neg_re, ex_re, show 2 * π * y = 2 * (π * y) by ring, cos_two_mul, ← cos_sq_add_sin_sq (π * y)]
    have := cos_sq_add_sin_sq (π * y)
    linarith
  have O1 : ∀ y, ‖Om a (1 / M) (-ex y)‖ ≤ 1 := fun y => by
    have := Om_sq ha ha1 hη hη1 (ne y)
    rw [re] at this
    have p : 0 ≤ 1 / (M:ℝ) * sin (π * y) ^ 2 / 9 := by positivity
    nlinarith [norm_nonneg (Om a (1 / M) (-ex y))]
  refine ⟨fun s h0 h1 => ?_, fun s s' h0 h1 h0' h1' => ?_, fun s h0 h1 => ?_⟩
  · set O := Om a (1 / M) (-ex ((x₀ + s) / M)) with hO
    have t : ex (s / M) * O - 1 = ex (s / M) * (O - 1) + (ex (s / M) - ex 0) := by simp [ex]; ring
    have b1 := Om_sub_one ha ha1 hη hη1 (ne ((x₀ + s) / M))
    have b2 := ex_sub_le (s / M) 0
    rw [sub_zero, abs_of_nonneg (by positivity)] at b2
    have : ‖ex (s / M) * O - 1‖ ≤ 1 / M * (16 / 3) + 2 * π * (s / M) := by
      rw [t]; refine (norm_add_le _ _).trans ?_
      rw [norm_mul, ex_norm, one_mul]; exact add_le_add b1 b2
    calc _ ≤ M * (1 / M * (16 / 3) + 2 * π * (s / M)) := mul_le_mul_of_nonneg_left this M0.le
      _ = 16 / 3 + 2 * π * s := by field_simp
      _ ≤ 24 := by nlinarith [pi_pos]
  · set O := Om a (1 / M) (-ex ((x₀ + s) / M)) with hO
    set O' := Om a (1 / M) (-ex ((x₀ + s') / M)) with hO'
    have t : ex (s / M) * O - ex (s' / M) * O' = ex (s / M) * (O - O') + (ex (s / M) - ex (s' / M)) * O' := by ring
    have b1 := Om_lip ha ha1 hη hη1 (ne ((x₀ + s) / M)) (ne ((x₀ + s') / M)) (O1 _)
    have b2 := ex_sub_le (s / M) (s' / M)
    have b3 := ex_sub_le ((x₀ + s) / M) ((x₀ + s') / M)
    have z := abs_nonneg (s - s')
    have e1 : |s / M - s' / M| = |s - s'| / M := by rw [← sub_div, abs_div, abs_of_pos M0]
    have e2 : |(x₀ + s) / M - (x₀ + s') / M| = |s - s'| / M := by
      rw [← sub_div, abs_div, abs_of_pos M0]; congr 2; ring
    rw [e1] at b2; rw [e2] at b3
    have e3 : ‖-ex ((x₀ + s) / M) - -ex ((x₀ + s') / M)‖ = ‖ex ((x₀ + s) / M) - ex ((x₀ + s') / M)‖ := by
      rw [← norm_neg]; congr 1; ring
    rw [e3] at b1
    have : ‖ex (s / M) * O - ex (s' / M) * O'‖ ≤ 1 / M * (8 / 3) * (2 * π * (|s - s'| / M)) + 2 * π * (|s - s'| / M) := by
      rw [t]; refine (norm_add_le _ _).trans ?_
      rw [norm_mul, ex_norm, one_mul, norm_mul]
      refine add_le_add (b1.trans (mul_le_mul_of_nonneg_left b3 (by positivity))) ?_
      exact (mul_le_mul b2 (O1 _) (norm_nonneg _) (by positivity)).trans (le_of_eq (mul_one _))
    calc _ ≤ M * (1 / M * (8 / 3) * (2 * π * (|s - s'| / M)) + 2 * π * (|s - s'| / M)) := mul_le_mul_of_nonneg_left this M0.le
      _ = 2 * π * (1 / M * (8 / 3) + 1) * |s - s'| := by field_simp
      _ ≤ 24 * |s - s'| := by
        refine mul_le_mul_of_nonneg_right ?_ z
        have : 1 / (M:ℝ) * (8 / 3) + 1 ≤ 11 / 3 := by linarith
        nlinarith [pi_pos]
  · have b := Om_sq ha ha1 hη hη1 (ne ((x₀ + s) / M))
    rw [re] at b
    have h := hx s h0 h1
    beta_reduce
    rw [norm_mul, ex_norm, one_mul]
    set O := ‖Om a (1 / M) (-ex ((x₀ + s) / M))‖ with hO
    have O0 : 0 ≤ O := norm_nonneg _
    have b' : O ^ 2 ≤ exp (-(c₁ / (9 * M))) := by
      refine le_trans b (le_trans ?_ (Real.add_one_le_exp _))
      have : 1 / (M:ℝ) * c₁ ≤ 1 / M * sin (π * ((x₀ + s) / M)) ^ 2 := mul_le_mul_of_nonneg_left h hη
      have e : c₁ / (9 * M) = 1 / (M:ℝ) * c₁ / 9 := by field_simp
      rw [e]; linarith
    refine le_of_sq_le_sq ?_ (exp_pos _).le |>.trans le_rfl
    calc (O ^ M) ^ 2 = (O ^ 2) ^ M := by rw [← pow_mul, ← pow_mul, mul_comm]
      _ ≤ exp (-(c₁ / (9 * M))) ^ M := pow_le_pow_left₀ (sq_nonneg _) b' M
      _ = exp (-(c₁ / 18)) ^ 2 := by
        rw [← Real.exp_nat_mul, ← Real.exp_nat_mul]; congr 1; push_cast; field_simp; ring

/-! ### Moebius invariance -/

variable {ι : Type*} [Fintype ι]

/-- The form of `-log|1 - z z̄'|` as a series. -/
lemma log_form (u : ι → ℝ) (z : ι → ℂ) (hz : ∀ j, ‖z j‖ < 1) :
    HasSum (fun k : ℕ => 1 / ((k + 1 : ℕ) : ℝ) * ‖∑ j, (u j : ℂ) * z j ^ (k + 1)‖ ^ 2)
      (∑ j, ∑ l, u j * u l * -Real.log ‖1 - z j * (starRingEnd ℂ) (z l)‖) := by
  have h1 : ∀ j l, HasSum (fun k : ℕ => u j * u l * (((z j * (starRingEnd ℂ) (z l)) ^ (k + 1)).re / ((k + 1 : ℕ) : ℝ)))
      (u j * u l * -Real.log ‖1 - z j * (starRingEnd ℂ) (z l)‖) := by
    intro j l
    have n : ‖z j * (starRingEnd ℂ) (z l)‖ < 1 := by
      rw [norm_mul, RCLike.norm_conj]
      exact mul_lt_one_of_nonneg_of_lt_one_left (norm_nonneg _) (hz j) (hz l).le
    have a := (hasSum_nat_add_iff' 1).2 (Complex.hasSum_taylorSeries_neg_log n)
    simp only [sum_range_one, Nat.cast_zero, div_zero, sub_zero] at a
    have b := Complex.hasSum_re a
    rw [Complex.neg_re, Complex.log_re] at b
    refine (b.mul_left _).congr_fun fun k => ?_
    rw [← Complex.ofReal_natCast, Complex.div_ofReal_re]
  refine (hasSum_sum fun j _ => hasSum_sum fun l _ => h1 j l).congr_fun fun k => ?_
  have e : ((‖∑ j, (u j : ℂ) * z j ^ (k + 1)‖ ^ 2 : ℝ) : ℂ) =
      ∑ j, ∑ l, ((u j * u l : ℝ) : ℂ) * (z j * (starRingEnd ℂ) (z l)) ^ (k + 1) := by
    rw [← Complex.normSq_eq_norm_sq, ← Complex.mul_conj, map_sum, sum_mul_sum]
    refine sum_congr rfl fun j _ => sum_congr rfl fun l _ => ?_
    rw [map_mul, map_pow, Complex.conj_ofReal, mul_pow]; push_cast; ring
  have e2 := congrArg Complex.re e
  rw [Complex.ofReal_re, Complex.re_sum] at e2
  rw [e2, mul_sum]
  refine sum_congr rfl fun j _ => ?_
  rw [Complex.re_sum, mul_sum]
  refine sum_congr rfl fun l _ => ?_
  rw [Complex.re_ofReal_mul]; ring

/-- **Moebius invariance** on neutral charges. -/
lemma log_form_inv {a : ℝ} (ha : 0 ≤ a) (ha1 : a < 1) (u : ι → ℝ) (hu : ∑ j, u j = 0) (z w : ι → ℂ) (hz : ∀ j, ‖z j‖ < 1)
    (hw : ∀ j, w j * (1 - a * z j) = a - z j) :
    ∑ j, ∑ l, u j * u l * -Real.log ‖1 - w j * (starRingEnd ℂ) (w l)‖ =
      ∑ j, ∑ l, u j * u l * -Real.log ‖1 - z j * (starRingEnd ℂ) (z l)‖ := by
  have d : ∀ j, 1 - a * z j ≠ 0 := fun j h => by
    have : ‖(a:ℂ) * z j‖ = 1 := by rw [← sub_eq_zero.1 h, norm_one]
    rw [norm_mul, Complex.norm_real, Real.norm_of_nonneg ha] at this
    nlinarith [hz j, norm_nonneg (z j)]
  have k : ∀ j l, 1 - z j * (starRingEnd ℂ) (z l) ≠ 0 := fun j l h => by
    have : ‖z j * (starRingEnd ℂ) (z l)‖ = 1 := by rw [← sub_eq_zero.1 h, norm_one]
    rw [norm_mul, RCLike.norm_conj] at this
    nlinarith [hz j, hz l, norm_nonneg (z j), norm_nonneg (z l)]
  have a2 : (0:ℝ) < 1 - a ^ 2 := by nlinarith
  have key : ∀ j l, -Real.log ‖1 - w j * (starRingEnd ℂ) (w l)‖ = -Real.log ‖1 - z j * (starRingEnd ℂ) (z l)‖ +
      ((Real.log ‖1 - a * z j‖ - Real.log (1 - a ^ 2)) + Real.log ‖1 - a * z l‖) := by
    intro j l
    have e : (1 - w j * (starRingEnd ℂ) (w l)) * ((1 - a * z j) * (starRingEnd ℂ) (1 - a * z l)) =
        ((1 - a ^ 2 : ℝ) : ℂ) * (1 - z j * (starRingEnd ℂ) (z l)) := by
      have h2 := congrArg (starRingEnd ℂ) (hw l)
      rw [map_mul] at h2
      calc _ = (1 - a * z j) * (starRingEnd ℂ) (1 - a * z l) - (w j * (1 - a * z j)) * ((starRingEnd ℂ) (w l) * (starRingEnd ℂ) (1 - a * z l)) := by ring
        _ = _ := by rw [hw j, h2]; simp only [map_sub, map_mul, map_one, Complex.conj_ofReal]; push_cast; ring
    have n := congrArg norm e
    rw [norm_mul, norm_mul, norm_mul, RCLike.norm_conj, Complex.norm_real, Real.norm_of_nonneg a2.le] at n
    have p1 := norm_pos_iff.2 (d j)
    have p2 := norm_pos_iff.2 (d l)
    have p3 := norm_pos_iff.2 (k j l)
    have p4 : ‖1 - w j * (starRingEnd ℂ) (w l)‖ ≠ 0 := fun h => by
      rw [h, zero_mul] at n; exact (mul_pos a2 p3).ne n
    have n' := congrArg Real.log n
    rw [Real.log_mul p4 (mul_pos p1 p2).ne', Real.log_mul p1.ne' p2.ne', Real.log_mul a2.ne' p3.ne'] at n'
    linarith
  have s1 : ∀ f : ι → ℝ, ∑ j, ∑ l, u j * u l * f j = 0 := fun f => by
    have : ∀ j, ∑ l, u j * u l * f j = u j * f j * ∑ l, u l := fun j => by
      rw [mul_sum]; exact sum_congr rfl fun l _ => by ring
    simp [this, hu]
  have s2 : ∀ f : ι → ℝ, ∑ j, ∑ l, u j * u l * f l = 0 := fun f => by
    rw [sum_comm, ← s1 f]; exact sum_congr rfl fun j _ => sum_congr rfl fun l _ => by ring
  have : ∀ j l, u j * u l * -Real.log ‖1 - w j * (starRingEnd ℂ) (w l)‖ = u j * u l * -Real.log ‖1 - z j * (starRingEnd ℂ) (z l)‖ +
      (u j * u l * (Real.log ‖1 - a * z j‖ - Real.log (1 - a ^ 2)) + u j * u l * Real.log ‖1 - a * z l‖) := fun j l => by
    rw [key]; ring
  simp only [this, sum_add_distrib]
  rw [s1 fun j => Real.log ‖1 - a * z j‖ - Real.log (1 - a ^ 2), s2 fun l => Real.log ‖1 - a * z l‖]; ring

/-- **The damped logarithm against the ring**, in the Moebius coordinate. -/
theorem damped_form {c₁ : ℝ} (hc : 0 < c₁) : ∃ K : ℝ, 0 ≤ K ∧ ∀ (M : ℕ) [NeZero M] {ι : Type} [Fintype ι]
    (a : ℝ), 0 ≤ a → a < 1 → ∀ (c : ι → ZMod M) (s : ι → ℝ), (∀ j, 0 ≤ s j ∧ s j ≤ 1) →
    (∀ j s, 0 ≤ s → s ≤ 1 → c₁ ≤ sin (π * (((c j).val + s) / M)) ^ 2) →
    ∀ ξ : ι → ℂ, (∀ j, ξ j * (1 - a * ex (((c j).val + s j) / M)) = a - ex (((c j).val + s j) / M)) →
    ∀ u : ι → ℝ, ∑ j, u j = 0 → ∀ J : ℕ,
    ∑ k ∈ range J, (1 - (1 - a ^ 2) / M) ^ (2 * (k + 1)) / ((k + 1 : ℕ) : ℝ) * ‖∑ j, (u j : ℂ) * ξ j ^ (k + 1)‖ ^ 2 ≤
      ∑ i, ∑ i', (∑ j ∈ cell c i, u j) * (∑ j ∈ cell c i', u j) * ringK M i i' + K * star c s u := by
  classical
  obtain ⟨K, K0, H⟩ := disc_ring (C := 24) (θ := exp (-(c₁ / 18))) (by norm_num) (exp_pos _).le
    (by rw [Real.exp_lt_one_iff]; linarith)
  refine ⟨K, K0, ?_⟩
  intro M _ ι _ a ha ha1 c s hs hx ξ hξ u hu J
  have hM := NeZero.pos M
  have M0 : (0:ℝ) < M := by exact_mod_cast hM
  have M1 : (1:ℝ) ≤ M := by exact_mod_cast hM
  have hη : (0:ℝ) ≤ 1 / M := by positivity
  have hη1 : (1:ℝ) / M ≤ 1 := by rw [div_le_one M0]; exact M1
  set ω : ZMod M → ℝ → ℂ := fun i s => ex (s / M) * Om a (1 / M) (-ex ((i.val + s) / M)) with hω
  set w : ι → ℂ := fun j => ee M (c j).val * ω (c j) (s j) with hw
  have hF : Fam M 24 (exp (-(c₁ / 18))) c s ω w := ⟨hs, fun j => near_om hM ha ha1.le (hx j), fun _ => rfl⟩
  set r : ℝ := 1 - (1 - a ^ 2) / M with hr
  have a2 : (0:ℝ) < 1 - a ^ 2 := by nlinarith
  have r1 : r < 1 := by have : 0 < (1 - a ^ 2) / M := by positivity
                        linarith
  have r0 : 0 ≤ r := by
    have : (1 - a ^ 2) / M ≤ 1 := by rw [div_le_one M0]; nlinarith [sq_nonneg a]
    linarith
  set E : ι → ℂ := fun j => ex (((c j).val + s j) / M) with hE
  have nE : ∀ j, ‖E j‖ = 1 := fun j => ex_norm _
  have dE : ∀ j, 1 - a * E j ≠ 0 := fun j h => by
    have : ‖(a:ℂ) * E j‖ = 1 := by rw [← sub_eq_zero.1 h, norm_one]
    rw [norm_mul, Complex.norm_real, Real.norm_of_nonneg ha, nE, mul_one] at this
    linarith
  have cE : ∀ j, E j * (starRingEnd ℂ) (E j) = 1 := fun j => by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, nE]; simp
  have nξ : ∀ j, ‖ξ j‖ = 1 := fun j => by
    have h := congrArg norm (hξ j)
    have e : (a:ℂ) - E j = -E j * (starRingEnd ℂ) (1 - a * E j) := by
      rw [map_sub, map_mul, map_one, Complex.conj_ofReal]
      linear_combination (-(a:ℂ)) * cE j
    change ‖ξ j * (1 - a * E j)‖ = ‖(a:ℂ) - E j‖ at h
    rw [e, norm_mul, norm_mul, norm_neg, nE, RCLike.norm_conj, one_mul] at h
    exact mul_right_cancel₀ (norm_pos_iff.2 (dE j)).ne' (h.trans (one_mul _).symm)
  set z : ι → ℂ := fun j => r * ξ j with hz
  have nz : ∀ j, ‖z j‖ < 1 := fun j => by
    rw [hz]; simp only [norm_mul, nξ, mul_one, Complex.norm_real, Real.norm_of_nonneg r0]; exact r1
  have we : ∀ j, w j = E j * Om a (1 / M) (-E j) := fun j => by
    have : ee M (c j).val * ex (s j / M) = E j := by
      rw [hE]; simp only
      rw [add_div, ex_add]; congr 1; unfold ee ex; congr 1; push_cast; ring
    rw [hw]; simp only [hω]; rw [← mul_assoc, this]
  have wz : ∀ j, w j * (1 - a * z j) = a - z j := fun j => by
    have dn : de a (1 / M) (-E j) ≠ 0 := norm_pos_iff.1 (by
      have := de_ge (a := a) (η := 1 / M) ha ha1.le hη hη1 (e := -E j) (by rw [norm_neg, nE]); linarith)
    have M0' : (M:ℂ) ≠ 0 := by exact_mod_cast hM.ne'
    have hx := hξ j
    change ξ j * (1 - a * E j) = a - E j at hx
    have n : E j * nu a (1 / M) (-E j) = E j - 1 / M * (E j - a) := by
      unfold nu; rw [map_neg]; push_cast; linear_combination (1 / (M:ℂ) * a) * cE j
    rw [we, Om, mul_div_assoc', n, div_mul_eq_mul_div, div_eq_iff dn, hz]
    simp only [hr, de]
    refine mul_right_cancel₀ (dE j) ?_
    push_cast
    linear_combination (1 - (1 - (a:ℂ) ^ 2) / M) * ((1 + 1 / (M:ℂ) * a * (a + -E j)) - a * (E j - 1 / M * (E j - a))) * hx
  have nw : ∀ j, ‖w j‖ < 1 := fun j => by
    have h := (hF.near j).dec (s j) (hs j).1 (hs j).2
    have : ‖w j‖ = ‖ω (c j) (s j)‖ := by rw [hw]; simp only [norm_mul, ee_norm, one_mul]
    rw [this]
    by_contra hh
    have h1 := one_le_pow₀ (n := M) (not_lt.1 hh)
    have : exp (-(c₁ / 18)) < 1 := by rw [Real.exp_lt_one_iff]; linarith
    linarith
  have A := log_form u z nz
  have B := log_form u w nw
  rw [← log_form_inv ha ha1 u hu z w nz wz] at A
  have b := H M c s ω w hF u hu
  have b' := B.tsum_eq ▸ Real.tsum_le_of_sum_range_le (fun k => by positivity) b
  refine le_trans (le_of_eq (sum_congr rfl fun k _ => ?_)) ((sum_le_hasSum (range J) (fun k _ => by positivity) A).trans b')
  have : ∑ j, (u j : ℂ) * z j ^ (k + 1) = ((r ^ (k + 1) : ℝ) : ℂ) * ∑ j, (u j : ℂ) * ξ j ^ (k + 1) := by
    rw [mul_sum]; exact sum_congr rfl fun j _ => by rw [hz]; push_cast; ring
  rw [this, norm_mul, Complex.norm_real, Real.norm_of_nonneg (pow_nonneg r0 _), mul_pow, ← pow_mul, mul_comm (k + 1) 2]
  ring

end Schmid.Disc
