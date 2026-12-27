import Schmid.Model
import Mathlib.MeasureTheory.Integral.Pi

/-!
# The definitions are not vacuous

* `fourier_path` : `φ_{w_k} = (L/2)(a_k - i b_k)`, so the action is the expected quadratic form;
* `Z_pos`, `integrable_num` : the partition function is a finite positive number and the numerator
  of `P_K` is a convergent integral.  Hence `rK` is a genuine expectation, not a junk value of
  Lean's `∫` or `/`.
-/

namespace Schmid.Junction

open MeasureTheory Real Finset intervalIntegral

/-- Characters of the circle. -/
noncomputable def ch (L : ℝ) (n : ℤ) (t : ℝ) : ℂ := Complex.exp (2 * π * n / L * Complex.I * t)

lemma ch_cont (L : ℝ) (n : ℤ) : Continuous (ch L n) := by unfold ch; fun_prop

lemma ch_mul (L : ℝ) (m n : ℤ) (t : ℝ) : ch L m t * ch L n t = ch L (m + n) t := by
  unfold ch; rw [← Complex.exp_add]; congr 1; push_cast; ring

lemma integral_ch {L : ℝ} (hL : 0 < L) (n : ℤ) :
    ∫ t in (0:ℝ)..L, ch L n t = if n = 0 then (L:ℂ) else 0 := by
  split_ifs with h
  · subst h; simp [ch]
  · have hc : (2 * π * n / L * Complex.I : ℂ) ≠ 0 := by
      have : (L:ℂ) ≠ 0 := by exact_mod_cast hL.ne'
      have : (π:ℂ) ≠ 0 := by exact_mod_cast pi_ne_zero
      have : (n:ℂ) ≠ 0 := by exact_mod_cast h
      simp [*, Complex.I_ne_zero]
    unfold ch
    rw [integral_exp_mul_complex hc]
    have e : (2 * π * n / L * Complex.I * (L:ℝ) : ℂ) = n * (2 * π * Complex.I) := by
      have : (L:ℂ) ≠ 0 := by exact_mod_cast hL.ne'
      field_simp
    rw [e, Complex.exp_int_mul_two_pi_mul_I]; simp

lemma path_ch (L : ℝ) {K : ℕ} (c : Config K) (t : ℝ) :
    (path L c t : ℂ) = c.1 * ch L 0 t + ∑ i : Fin K,
      ((((c.2 i).1 : ℂ) - (c.2 i).2 * Complex.I) / 2 * ch L ((i : ℕ) + 1 : ℤ) t
        + (((c.2 i).1 : ℂ) + (c.2 i).2 * Complex.I) / 2 * ch L (-((i : ℕ) + 1 : ℤ)) t) := by
  unfold path
  push_cast
  congr 1
  · simp [ch]
  · refine Finset.sum_congr rfl fun i _ => ?_
    have e1 : ch L ((i : ℕ) + 1 : ℤ) t = Complex.exp ((freq L (i + 1) * t : ℂ) * Complex.I) := by
      unfold ch freq; congr 1; push_cast; ring
    have e2 : ch L (-((i : ℕ) + 1 : ℤ)) t =
        Complex.exp (-(freq L (i + 1) * t : ℂ) * Complex.I) := by
      unfold ch freq; congr 1; push_cast; ring
    rw [e1, e2, Complex.exp_mul_I, Complex.exp_mul_I, Complex.cos_neg, Complex.sin_neg]
    linear_combination (((c.2 i).2 : ℂ) * Complex.sin (freq L (i + 1) * t)) * Complex.I_sq

/-- `φ_{w_k} = (L/2)(a_k - i b_k)` for `1 ≤ k ≤ K` (here `k = i + 1`). -/
theorem fourier_path {L : ℝ} (hL : 0 < L) {K : ℕ} (c : Config K) (i : Fin K) :
    fourier L (path L c) (freq L (i + 1)) = L / 2 * ((c.2 i).1 - (c.2 i).2 * Complex.I) := by
  have e : ∀ t : ℝ, (path L c t : ℂ) * Complex.exp (-(Complex.I * freq L (i + 1) * t)) =
      c.1 * ch L (-((i : ℕ) + 1 : ℤ)) t + ∑ j : Fin K,
      ((((c.2 j).1 : ℂ) - (c.2 j).2 * Complex.I) / 2 * ch L ((j : ℤ) - i) t
        + (((c.2 j).1 : ℂ) + (c.2 j).2 * Complex.I) / 2 * ch L (-((j : ℤ) + i + 2)) t) := by
    intro t
    have e0 : Complex.exp (-(Complex.I * freq L (i + 1) * t)) = ch L (-((i : ℕ) + 1 : ℤ)) t := by
      unfold ch freq; congr 1; push_cast; ring
    rw [e0, path_ch, add_mul, mul_assoc, ch_mul, zero_add, Finset.sum_mul]
    congr 1
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [add_mul, mul_assoc, ch_mul, mul_assoc, ch_mul]
    rw [show ((j : ℕ) + 1 : ℤ) + -((i : ℕ) + 1 : ℤ) = (j : ℤ) - i by ring,
      show -((j : ℕ) + 1 : ℤ) + -((i : ℕ) + 1 : ℤ) = -((j : ℤ) + i + 2) by ring]
  unfold fourier
  simp only [e]
  have ii : ∀ (z : ℂ) (n : ℤ), IntervalIntegrable (fun t => z * ch L n t) volume 0 L := fun z n =>
    (continuous_const.mul (ch_cont L n)).intervalIntegrable _ _
  rw [integral_add (ii _ _) (by
      refine Continuous.intervalIntegrable ?_ _ _
      exact continuous_finsetSum _ fun j _ =>
        (continuous_const.mul (ch_cont L _)).add (continuous_const.mul (ch_cont L _))),
    intervalIntegral.integral_finsetSum fun j _ => (ii _ _).add (ii _ _), intervalIntegral.integral_const_mul, integral_ch hL,
    Finset.sum_eq_single i]
  · rw [integral_add (ii _ _) (ii _ _), intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul,
      integral_ch hL, integral_ch hL]
    have h1 : ¬ (-((i : ℕ) + 1 : ℤ) = 0) := by omega
    have h2 : ¬ (-(((i : ℕ) : ℤ) + i + 2) = 0) := by omega
    simp only [h1, h2, sub_self, ite_true, ite_false]; ring
  · intro j _ hj
    rw [integral_add (ii _ _) (ii _ _), intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul,
      integral_ch hL, integral_ch hL]
    have hne : (j : ℕ) ≠ i := fun h => hj (Fin.ext h)
    have h1 : ¬ (((j : ℕ) : ℤ) - i = 0) := by omega
    have h2 : ¬ (-(((j : ℕ) : ℤ) + i + 2) = 0) := by omega
    simp only [h1, h2, ite_false]; ring
  · simp

lemma norm_fourier_path {L : ℝ} (hL : 0 < L) {K : ℕ} (c : Config K) (i : Fin K) :
    ‖fourier L (path L c) (freq L (i + 1))‖ ^ 2 = L ^ 2 / 4 * ((c.2 i).1 ^ 2 + (c.2 i).2 ^ 2) := by
  rw [fourier_path hL, ← Complex.normSq_eq_norm_sq]
  have : (L / 2 * ((c.2 i).1 - (c.2 i).2 * Complex.I) : ℂ) =
      ⟨L / 2 * (c.2 i).1, -(L / 2 * (c.2 i).2)⟩ := by
    apply Complex.ext <;> simp
  rw [this, Complex.normSq_mk]; ring

lemma A_pos {α M κ w : ℝ} (hα : 0 < α) (hM : 0 < M) (hκ : 0 ≤ κ) (hw : w ≠ 0) :
    0 < A α M κ w := by
  have := abs_pos.2 hw
  unfold A; positivity

lemma freq_pos {L : ℝ} (hL : 0 < L) {k : ℕ} (hk : 1 ≤ k) : 0 < freq L k := by
  have : (0:ℝ) < k := by exact_mod_cast hk
  unfold freq; positivity

/-- The Gaussian part of the weight. -/
noncomputable def gaussWeight (α M κ L : ℝ) {K : ℕ} (v : Fin K → ℝ × ℝ) : ℝ :=
  ∏ i : Fin K, exp (-(L / 4 * A α M κ (freq L (i + 1))) * ((v i).1 ^ 2 + (v i).2 ^ 2))

lemma exp_exponent (α g M κ : ℝ) {L : ℝ} (hL : 0 < L) {K : ℕ} (c : Config K) :
    exp (exponent α g M κ L c) =
      gaussWeight α M κ L c.2 * exp (g * ∫ t in (0:ℝ)..L, cos (path L c t)) := by
  unfold exponent gaussWeight
  rw [exp_add, ← Real.exp_sum]
  congr 2
  rw [Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [norm_fourier_path hL]; field_simp

lemma path_cont (L : ℝ) (K : ℕ) : Continuous fun x : Config K × ℝ => path L x.1 x.2 := by
  unfold path; fun_prop

lemma pot_cont (g L : ℝ) (K : ℕ) :
    Continuous fun c : Config K => exp (g * ∫ t in (0:ℝ)..L, cos (path L c t)) := by
  have : Continuous fun c : Config K => ∫ t in (0:ℝ)..L, cos (path L c t) :=
    intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
      (f := fun (c : Config K) (t : ℝ) => cos (path L c t)) (continuous_cos.comp (path_cont L K)) 0 L
  fun_prop

lemma pot_bound {g L : ℝ} (hg : 0 ≤ g) (hL : 0 < L) {K : ℕ} (c : Config K) :
    exp (g * ∫ t in (0:ℝ)..L, cos (path L c t)) ≤ exp (g * L) := by
  rw [exp_le_exp]
  refine mul_le_mul_of_nonneg_left ?_ hg
  have h1 : IntervalIntegrable (fun t => cos (path L c t)) volume 0 L :=
    ((continuous_cos.comp (path_cont L K)).comp (Continuous.prodMk_right c)).intervalIntegrable _ _
  have := intervalIntegral.integral_mono_on hL.le h1 (intervalIntegrable_const (c := (1:ℝ)))
    fun t _ => cos_le_one (path L c t)
  simpa using this

lemma gaussWeight_cont (α M κ L : ℝ) (K : ℕ) :
    Continuous fun c : Config K => gaussWeight α M κ L c.2 := by
  unfold gaussWeight; fun_prop

/-- Gaussian weights, also with a polynomial factor `|v i|²`, are integrable. -/
lemma integrable_gauss {α M κ L : ℝ} (hα : 0 < α) (hM : 0 < M) (hκ : 0 ≤ κ) (hL : 0 < L)
    {K : ℕ} (i₀ : Fin K) (a b : ℝ) :
    Integrable (fun v : Fin K → ℝ × ℝ =>
      (a + b * ((v i₀).1 ^ 2 + (v i₀).2 ^ 2)) * gaussWeight α M κ L v) := by
  have hc : ∀ i : Fin K, 0 < L / 4 * A α M κ (freq L (i + 1)) := fun i => by
    have := A_pos hα hM hκ (freq_pos hL (k := i + 1) (by omega)).ne'
    positivity
  have g0 : ∀ {c : ℝ}, 0 < c → Integrable fun x : ℝ => exp (-c * x ^ 2) := fun h =>
    integrable_exp_neg_mul_sq h
  have g2 : ∀ {c : ℝ}, 0 < c → Integrable fun x : ℝ => x ^ 2 * exp (-c * x ^ 2) := fun h => by
    simpa using integrable_rpow_mul_exp_neg_mul_sq h (s := 2) (by norm_num)
  let F : Fin K → ℝ × ℝ → ℝ := fun i p =>
    (if i = i₀ then (a + b * (p.1 ^ 2 + p.2 ^ 2)) else 1) *
      exp (-(L / 4 * A α M κ (freq L (i + 1))) * (p.1 ^ 2 + p.2 ^ 2))
  have hF : ∀ i, Integrable (F i) := fun i => by
    have h00 := (g0 (hc i)).mul_prod (g0 (hc i))
    have h20 := (g2 (hc i)).mul_prod (g0 (hc i))
    have h02 := (g0 (hc i)).mul_prod (g2 (hc i))
    by_cases h : i = i₀
    · refine ((h00.const_mul a).add ((h20.add h02).const_mul b)).congr
        (Filter.Eventually.of_forall fun p => ?_)
      simp only [F, h, ite_true, Pi.add_apply]
      rw [mul_add (-(L / 4 * A α M κ (freq L (i₀ + 1)))), exp_add]; ring
    · refine h00.congr (Filter.Eventually.of_forall fun p => ?_)
      simp only [F, h, ite_false, one_mul]
      rw [mul_add, exp_add]
  refine (Integrable.fintype_prod (f := F) hF).congr (Filter.Eventually.of_forall fun v => ?_)
  simp only [F, Finset.prod_mul_distrib, gaussWeight]
  congr 1
  rw [Finset.prod_ite_eq' Finset.univ i₀]; simp

instance (K : ℕ) : SFinite (refMeasure K) := by unfold refMeasure; infer_instance

/-- The numerator of `P_K` converges, for every mode `1 ≤ k ≤ K`. -/
theorem integrable_num {α g M κ L : ℝ} (hα : 0 < α) (hg : 0 ≤ g) (hM : 0 < M) (hκ : 0 ≤ κ)
    (hL : 0 < L) {K : ℕ} (i₀ : Fin K) (a b : ℝ) :
    Integrable (fun c : Config K =>
      (a + b * ‖fourier L (path L c) (freq L (i₀ + 1))‖ ^ 2) * exp (exponent α g M κ L c))
      (refMeasure K) := by
  have h1 : Integrable (fun _ : ℝ => (1:ℝ)) (volume.restrict (Set.Icc 0 (2 * π))) :=
    integrable_const _
  have h2 := h1.mul_prod (integrable_gauss hα hM hκ hL i₀ a (b * (L ^ 2 / 4)))
  have h3 := h2.bdd_mul (c := exp (g * L)) (pot_cont g L K).aestronglyMeasurable
    (Filter.Eventually.of_forall fun c => by
      rw [Real.norm_of_nonneg (exp_pos _).le]; exact pot_bound hg hL c)
  refine h3.congr (Filter.Eventually.of_forall fun c => ?_)
  simp only [exp_exponent α g M κ hL, norm_fourier_path hL]; ring

/-- The partition function is integrable and strictly positive. -/
theorem Z_pos {α g M κ L : ℝ} (hα : 0 < α) (hg : 0 ≤ g) (hM : 0 < M) (hκ : 0 ≤ κ)
    (hL : 0 < L) {K : ℕ} (hK : 1 ≤ K) : 0 < Z α g M κ L K := by
  have hi := integrable_num hα hg hM hκ hL (K := K) ⟨0, hK⟩ 1 0
  simp only [zero_mul, add_zero, one_mul] at hi
  unfold Z
  rw [integral_pos_iff_support_of_nonneg (fun _ => (exp_pos _).le) hi]
  have : (Function.support fun c : Config K => exp (exponent α g M κ L c)) = Set.univ :=
    Set.eq_univ_of_forall fun c => (exp_pos _).ne'
  rw [this, refMeasure, ← Set.univ_prod_univ, Measure.prod_prod]
  simp only [Measure.restrict_apply MeasurableSet.univ, Set.univ_inter, Real.volume_Icc, sub_zero]
  have : (0:ENNReal) < ENNReal.ofReal (2 * π) := by simp [pi_pos]
  exact ENNReal.mul_pos this.ne' (isOpen_univ.measure_pos volume Set.univ_nonempty).ne'

end Schmid.Junction

