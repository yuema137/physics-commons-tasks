import Schmid.RingMeasure

/-!
# Second moments of the path measure as charge sums

`second_moment` : `E[(b·X)(b'·X) e^{iv·X}] = ⟨cos v·X⟩ B(b,b') - N(0)^{-1} ∑_q ω(q+v) B(b,q+v) B(b',q+v)`
for neutral `b, b'`; this is the second derivative in the test (proof of Theorem 6.3, right side).
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

section
variable {S : Type*} [Fintype S] [DecidableEq S] [Nonempty S] {B : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ}

/-- The defining properties of the path measure, as produced by `ring_measure`. -/
def IsPath (B : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ) (a : ℝ) (μ : Measure (S → ℝ)) : Prop :=
  IsProbabilityMeasure μ ∧
      (∀ (v : S → ℝ) (n : ℤ), ∑ i, v i = n → ∫ x, expo 0 v x ∂μ =
        ((avg (neut S) B (push id) (fun _ => villain a) v : ℝ) : ℂ)) ∧
      ∀ b : S → ℝ, ∑ i, b i = 0 → Integrable (fun x => Real.exp (∑ i, b i * x i)) μ ∧
        ∫ x, Real.exp (∑ i, b i * x i) ∂μ ≤ Real.exp (B b b / 2)

/-- The weight `P(q) ω(q+v)`. -/
noncomputable def wgt (B : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ) (a : ℝ) (v : S → ℝ) (q : S → ℤ) : ℝ :=
  (∏ i, villain a (q i)) * boltz (neut S) B (push id q + v)

lemma wgt_nonneg (a : ℝ) (v : S → ℝ) (q : S → ℤ) : 0 ≤ wgt B a v q :=
  mul_nonneg (Finset.prod_nonneg fun x _ => (villain_pos _ _).le) (boltz_nonneg _)

lemma lin_cont (b : S → ℝ) : Continuous fun x : S → ℝ => ∑ i, b i * x i := by fun_prop

lemma expo_norm (v x : S → ℝ) : ‖expo 0 v x‖ = 1 := by
  unfold expo; simp only [Pi.zero_apply, zero_mul, Finset.sum_const_zero, Complex.ofReal_zero, zero_add]
  exact Complex.norm_exp_ofReal_mul_I _

lemma expo_cont (b v : S → ℝ) : Continuous (expo b v) := by unfold expo; fun_prop

lemma expo_add (v w x : S → ℝ) : expo 0 (v + w) x = expo 0 v x * expo 0 w x := by
  unfold expo
  rw [← Complex.exp_add]; congr 1
  simp only [Pi.zero_apply, zero_mul, Finset.sum_const_zero, Complex.ofReal_zero, zero_add, Pi.add_apply, add_mul,
    Finset.sum_add_distrib, Complex.ofReal_add]

lemma expo_smul (ε : ℝ) (b x : S → ℝ) : expo 0 (ε • b) x = Complex.exp (((ε * ∑ i, b i * x i : ℝ) : ℂ) * Complex.I) := by
  unfold expo; congr 1
  simp only [Pi.zero_apply, zero_mul, Finset.sum_const_zero, Complex.ofReal_zero, zero_add, Pi.smul_apply, smul_eq_mul,
    mul_assoc, ← Finset.mul_sum]

/-- All exponential and polynomial moments of neutral functionals. -/
lemma path_abs {a : ℝ} {μ : Measure (S → ℝ)} (h : IsPath B a μ) {b : S → ℝ} (hb : ∑ i, b i = 0) :
    Integrable (fun x => Real.exp |∑ i, b i * x i|) μ ∧
      ∫ x, Real.exp |∑ i, b i * x i| ∂μ ≤ 2 * Real.exp (B b b / 2) := by
  obtain ⟨p, _, h2⟩ := h
  obtain ⟨i1, l1⟩ := h2 b hb
  obtain ⟨i2, l2⟩ := h2 (-b) (by simp [hb])
  have e : B (-b) (-b) = B b b := by simp
  rw [e] at l2
  have le : ∀ x : S → ℝ, Real.exp |∑ i, b i * x i| ≤ Real.exp (∑ i, b i * x i) + Real.exp (∑ i, (-b) i * x i) := fun x => by
    have : ∑ i, (-b) i * x i = -∑ i, b i * x i := by simp [Finset.sum_neg_distrib]
    rw [this]
    rcases abs_cases (∑ i, b i * x i) with ⟨h, _⟩ | ⟨h, _⟩ <;> rw [h] <;>
      linarith [Real.exp_pos (∑ i, b i * x i), Real.exp_pos (-∑ i, b i * x i)]
  have I : Integrable (fun x => Real.exp |∑ i, b i * x i|) μ :=
    (i1.add i2).mono' (Real.continuous_exp.comp (continuous_abs.comp (lin_cont b))).aestronglyMeasurable (Filter.Eventually.of_forall fun x => by
      rw [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)]; exact le x)
  refine ⟨I, ?_⟩
  have := integral_mono I (i1.add i2) le
  refine this.trans ?_
  simp only [Pi.add_apply]
  rw [integral_add i1 i2]; linarith

lemma sq_le_exp (y : ℝ) : y ^ 2 ≤ 2 * Real.exp |y| := by
  have := Real.quadratic_le_exp_of_nonneg (abs_nonneg y)
  rw [sq_abs] at this; linarith [abs_nonneg y]

lemma path_sq {a : ℝ} {μ : Measure (S → ℝ)} (h : IsPath B a μ) {b : S → ℝ} (hb : ∑ i, b i = 0) :
    Integrable (fun x => (∑ i, b i * x i) ^ 2) μ :=
  ((path_abs h hb).1.const_mul 2).mono' ((lin_cont b).pow 2).aestronglyMeasurable (Filter.Eventually.of_forall fun x => by
    rw [Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _)]; exact sq_le_exp _)

lemma path_sq_expo {a : ℝ} {μ : Measure (S → ℝ)} (h : IsPath B a μ) (v : S → ℝ) {b : S → ℝ} (hb : ∑ i, b i = 0) :
    Integrable (fun x => expo 0 v x * (((∑ i, b i * x i) ^ 2 : ℝ) : ℂ)) μ :=
  (path_sq h hb).mono' (by
    have := lin_cont b; have := expo_cont (0 : S → ℝ) v
    exact (this.mul (Complex.continuous_ofReal.comp (by fun_prop))).aestronglyMeasurable)
    (Filter.Eventually.of_forall fun x => by
      rw [norm_mul, expo_norm, one_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _)])

lemma cos_quot (y : ℝ) : Tendsto (fun ε : ℝ => (1 - Real.cos (ε * y)) / ε ^ 2) (𝓝[≠] 0) (𝓝 (y ^ 2 / 2)) ∧
    ∀ ε : ℝ, ε ≠ 0 → |(1 - Real.cos (ε * y)) / ε ^ 2| ≤ y ^ 2 / 2 := by
  constructor
  · have hd : HasDerivAt (fun ε : ℝ => Real.sin (ε * y / 2)) (y / 2) 0 := by
      have h1 : HasDerivAt (fun ε : ℝ => ε * y / 2) (y / 2) 0 := by
        simpa using ((hasDerivAt_id (0:ℝ)).mul_const y).div_const 2
      simpa using h1.sin
    have := (hd.tendsto_slope_zero.pow 2).const_mul 2
    rw [show 2 * (y / 2) ^ 2 = y ^ 2 / 2 by ring] at this
    refine this.congr fun ε => ?_
    have h : Real.cos (ε * y) = 1 - 2 * Real.sin (ε * y / 2) ^ 2 := by
      have := Real.cos_two_mul (ε * y / 2); have := Real.sin_sq_add_cos_sq (ε * y / 2)
      rw [show 2 * (ε * y / 2) = ε * y by ring] at *; linarith
    rw [h]; simp; ring
  · intro ε hε
    have e2 : 0 < ε ^ 2 := by positivity
    have h := Real.one_sub_sq_div_two_le_cos (x := ε * y)
    have h1 := Real.cos_le_one (ε * y)
    rw [abs_of_nonneg (div_nonneg (by linarith) e2.le), div_le_iff₀ e2]
    nlinarith

/-- Diagonal case. -/
lemma second_diag (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ neut S, 0 ≤ B u u) {a : ℝ} (ha : 0 < a)
    {μ : Measure (S → ℝ)} (h : IsPath B a μ) (v : S → ℝ) {n : ℤ} (hv : ∑ i, v i = n) {b : S → ℝ}
    (hb : ∑ i, b i = 0) :
    (Summable fun q => wgt B a v q * (B b (push id q + v)) ^ 2) ∧
    ∫ x, expo 0 v x * (((∑ i, b i * x i) ^ 2 : ℝ) : ℂ) ∂μ =
      ((B b b * avg (neut S) B (push id) (fun _ => villain a) v -
        (∑' q, wgt B a v q * (B b (push id q + v)) ^ 2) / gas (neut S) B (push id) (fun _ => villain a) 0 : ℝ) : ℂ) := by
  have h' := h
  obtain ⟨p, h1, h2⟩ := h
  have sP := summable_prod_sites (S := S) (f := fun _ => villain a) (fun _ m => (villain_pos a m).le)
    fun _ => villain_summable ha
  have gp := gas_pos hB (push id) (fun (_ : S) m => (villain_pos a m).le) (fun _ => villain_pos a 0) sP
  have P0 : ∀ q : S → ℤ, 0 ≤ ∏ i, villain a (q i) := fun q => Finset.prod_nonneg fun x _ => (villain_pos _ _).le
  have hbN : b ∈ neut S := hb
  have hbb := hB b hbN
  have sw : ∀ w : S → ℝ, Summable (wgt B a w) := fun w => (summable_gas hB (push id) sP w).of_norm
  obtain ⟨Z, hZ⟩ : ∃ Z, Z = gas (neut S) B (push id) (fun _ : S => villain a) 0 := ⟨_, rfl⟩
  -- measure side
  have M : Tendsto (fun ε : ℝ => ∫ x, expo 0 v x * (((1 - Real.cos (ε * ∑ i, b i * x i)) / ε ^ 2 : ℝ) : ℂ) ∂μ) (𝓝[≠] 0)
      (𝓝 (∫ x, expo 0 v x * (((∑ i, b i * x i) ^ 2 / 2 : ℝ) : ℂ) ∂μ)) := by
    refine tendsto_integral_filter_of_dominated_convergence (fun x => (∑ i, b i * x i) ^ 2 / 2) ?_ ?_
      ((path_sq h' hb).div_const 2) ?_
    · refine Filter.Eventually.of_forall fun ε => ?_
      have := lin_cont b; have := expo_cont (0 : S → ℝ) v
      exact (this.mul (Complex.continuous_ofReal.comp (by fun_prop))).aestronglyMeasurable
    · filter_upwards [self_mem_nhdsWithin] with ε hε
      refine Filter.Eventually.of_forall fun x => ?_
      rw [norm_mul, expo_norm, one_mul, Complex.norm_real]
      exact (cos_quot _).2 ε hε
    · refine Filter.Eventually.of_forall fun x => ?_
      exact ((Complex.continuous_ofReal.tendsto _).comp (cos_quot _).1).const_mul _
  -- charge side
  obtain ⟨T, hT⟩ : ∃ T : ℝ → (S → ℤ) → ℝ, T = fun ε q => wgt B a v q * psi (B b b) (B b (push id q + v)) ε := ⟨_, rfl⟩
  have pb : ∀ ε : ℝ, ε ≠ 0 → |ε| ≤ 1 → ∀ q, ‖T ε q‖ ≤ (∏ i, villain a (q i)) * (B b b / 2 + 2 * B b b * Real.exp (B b b)) := by
    intro ε e0 e1 q
    rw [hT]; beta_reduce
    rw [wgt, mul_assoc, norm_mul, Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg (P0 q)]
    refine mul_le_mul_of_nonneg_left ?_ (P0 q)
    by_cases hq : push id q + v ∈ neut S
    · rw [boltz, ite_eq_left hq]
      exact psi_bound hbb (hB _ hq) (cauchy_form sB hB hq hbN) e0 e1
    · rw [boltz, ite_eq_right hq, zero_mul, abs_zero]; positivity
  have C : Tendsto (fun ε => ∑' q, T ε q) (𝓝[≠] 0)
      (𝓝 (∑' q, wgt B a v q * ((B b b - (B b (push id q + v)) ^ 2) / 2))) := by
    refine tendsto_tsum_of_dominated_convergence
      (bound := fun q => (∏ i, villain a (q i)) * (B b b / 2 + 2 * B b b * Real.exp (B b b))) (sP.mul_right _) (fun q => ?_) ?_
    · rw [hT]; exact (psi_tendsto _ _).const_mul _
    · have ev : ∀ᶠ ε : ℝ in 𝓝[≠] 0, ε ≠ 0 ∧ |ε| ≤ 1 := by
        refine (eventually_nhdsWithin_of_forall fun ε h => h).and ?_
        refine nhdsWithin_le_nhds ?_
        filter_upwards [Metric.ball_mem_nhds (0:ℝ) one_pos] with ε h
        rw [Metric.mem_ball, dist_zero_right, Real.norm_eq_abs] at h
        exact h.le
      filter_upwards [ev] with ε hε q
      exact pb ε hε.1 hε.2 q
  have sQ : Summable fun q => wgt B a v q * (B b (push id q + v)) ^ 2 := by
    have c1 : ∀ q, ‖wgt B a v q * ((B b b - (B b (push id q + v)) ^ 2) / 2)‖ ≤
        (∏ i, villain a (q i)) * (B b b / 2 + 2 * B b b * Real.exp (B b b)) := fun q => by
      have t : Tendsto (fun ε => ‖T ε q‖) (𝓝[≠] 0) (𝓝 ‖wgt B a v q * ((B b b - (B b (push id q + v)) ^ 2) / 2)‖) := by
        rw [hT]; exact ((psi_tendsto _ _).const_mul _).norm
      refine le_of_tendsto t ?_
      have ev : ∀ᶠ ε : ℝ in 𝓝[≠] 0, |ε| ≤ 1 := nhdsWithin_le_nhds (by
        filter_upwards [Metric.ball_mem_nhds (0:ℝ) one_pos] with ε h
        rw [Metric.mem_ball, dist_zero_right, Real.norm_eq_abs] at h
        exact h.le)
      filter_upwards [ev, self_mem_nhdsWithin] with ε h1 h2
      exact pb ε h2 h1 q
    have c2 := (Summable.of_norm_bounded (sP.mul_right _) c1).mul_left 2
    exact (((sw v).mul_right (B b b)).sub c2).congr fun q => by ring
  -- both sides agree
  have E : ∀ ε : ℝ, ε ≠ 0 → ∫ x, expo 0 v x * (((1 - Real.cos (ε * ∑ i, b i * x i)) / ε ^ 2 : ℝ) : ℂ) ∂μ =
      (((∑' q, T ε q) / Z : ℝ) : ℂ) := by
    intro ε hε
    have hs : ∀ t : ℝ, ∑ i, (v + t • b) i = n := fun t => by
      simp [Finset.sum_add_distrib, ← Finset.mul_sum, hb, hv]
    have i1 := h1 _ n (hs ε)
    have i2 := h1 _ n (hs (-ε))
    have i0 := h1 v n hv
    have hI : ∀ w : S → ℝ, Integrable (expo 0 w) μ := fun w =>
      Integrable.of_bound (expo_cont _ _).aestronglyMeasurable 1 (Filter.Eventually.of_forall fun x => (expo_norm w x).le)
    have e1 : ∀ x, expo 0 v x * (((1 - Real.cos (ε * ∑ i, b i * x i)) / ε ^ 2 : ℝ) : ℂ) =
        ((ε:ℂ) ^ 2)⁻¹ * (expo 0 v x - (expo 0 (v + ε • b) x + expo 0 (v + (-ε) • b) x) / 2) := fun x => by
      rw [expo_add, expo_add, expo_smul, expo_smul]
      push_cast
      rw [Complex.cos, neg_mul (ε:ℂ)]; ring
    simp only [e1]
    have i4 : Integrable (fun x => (expo 0 (v + ε • b) x + expo 0 (v + (-ε) • b) x) / 2) μ :=
      ((hI _).add (hI _)).div_const 2
    rw [integral_const_mul, integral_sub (hI v) i4, integral_div, integral_add (hI _) (hI _), i0, i1, i2]
    have key : ∑' q, T ε q = (gas (neut S) B (push id) (fun _ : S => villain a) v -
        (gas (neut S) B (push id) (fun _ : S => villain a) (v + ε • b) +
          gas (neut S) B (push id) (fun _ : S => villain a) (v + (-ε) • b)) / 2) / ε ^ 2 := by
      change _ = (∑' q, wgt B a v q - (∑' q, wgt B a (v + ε • b) q + ∑' q, wgt B a (v + (-ε) • b) q) / 2) / ε ^ 2
      rw [← (sw _).tsum_add (sw _), ← tsum_div_const, ← (sw _).tsum_sub (((sw _).add (sw _)).div_const 2), ← tsum_div_const]
      refine tsum_congr fun q => ?_
      rw [hT]; beta_reduce
      unfold wgt
      have ass : ∀ t : ℝ, push id q + (v + t • b) = (push id q + v) + t • b := fun t => by abel
      rw [ass, ass]
      generalize push id q + v = u
      by_cases hq : u ∈ neut S
      · have mm : ∀ t : ℝ, boltz (neut S) B (u + t • b) = Real.exp (-(B u u) / 2) *
            (Real.exp (-(t ^ 2 * B b b) / 2) * Real.exp (-(t * B b u))) := fun t => by
          rw [boltz, ite_eq_left ((neut S).add_mem hq ((neut S).smul_mem _ hbN)), ← Real.exp_add, ← Real.exp_add]; congr 1
          simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul]
          rw [sB u b]; ring
        rw [mm, mm, boltz, ite_eq_left hq, psi, Real.cosh_eq, neg_mul (ε), neg_neg, neg_sq]
        ring
      · have m1 : ∀ t : ℝ, u + t • b ∉ neut S := fun t h => hq (by
          have := (neut S).sub_mem h ((neut S).smul_mem t hbN); rwa [add_sub_cancel_right] at this)
        rw [boltz, boltz, boltz, ite_eq_right hq, ite_eq_right (m1 _), ite_eq_right (m1 _)]; simp
    rw [key, hZ]
    unfold avg
    push_cast; ring
  have U := tendsto_nhds_unique (M.congr' (by filter_upwards [self_mem_nhdsWithin] with ε hε; exact E ε hε))
    ((Complex.continuous_ofReal.tendsto _).comp (C.div_const Z))
  refine ⟨sQ, ?_⟩
  have e3 : ∀ x : S → ℝ, expo 0 v x * (((∑ i, b i * x i) ^ 2 / 2 : ℝ) : ℂ) = expo 0 v x * (((∑ i, b i * x i) ^ 2 : ℝ) : ℂ) / 2 :=
    fun x => by push_cast; ring
  simp only [e3] at U
  rw [integral_div] at U
  have e4 : ∑' q, wgt B a v q * ((B b b - (B b (push id q + v)) ^ 2) / 2) =
      (B b b * gas (neut S) B (push id) (fun _ => villain a) v - ∑' q, wgt B a v q * (B b (push id q + v)) ^ 2) / 2 := by
    change _ = (B b b * ∑' q, wgt B a v q - _) / 2
    rw [← tsum_mul_left, ← ((sw v).mul_left _).tsum_sub sQ, ← tsum_div_const]
    exact tsum_congr fun q => by ring
  rw [e4] at U
  rw [div_eq_iff two_ne_zero] at U
  rw [U, hZ]; unfold avg; push_cast; ring

/-- **Second moments as charge sums.** -/
theorem second_moment (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ neut S, 0 ≤ B u u) {a : ℝ} (ha : 0 < a)
    {μ : Measure (S → ℝ)} (h : IsPath B a μ) (v : S → ℝ) {n : ℤ} (hv : ∑ i, v i = n) {b b' : S → ℝ}
    (hb : ∑ i, b i = 0) (hb' : ∑ i, b' i = 0) :
    Integrable (fun x => expo 0 v x * (((∑ i, b i * x i) * (∑ i, b' i * x i) : ℝ) : ℂ)) μ ∧
    (Summable fun q => wgt B a v q * (B b (push id q + v) * B b' (push id q + v))) ∧
    ∫ x, expo 0 v x * (((∑ i, b i * x i) * (∑ i, b' i * x i) : ℝ) : ℂ) ∂μ =
      ((B b b' * avg (neut S) B (push id) (fun _ => villain a) v -
        (∑' q, wgt B a v q * (B b (push id q + v) * B b' (push id q + v))) /
          gas (neut S) B (push id) (fun _ => villain a) 0 : ℝ) : ℂ) := by
  have hs : ∑ i, (b + b') i = 0 := by simp [Finset.sum_add_distrib, hb, hb']
  obtain ⟨s1, d1⟩ := second_diag sB hB ha h v hv hb
  obtain ⟨s2, d2⟩ := second_diag sB hB ha h v hv hb'
  obtain ⟨s3, d3⟩ := second_diag sB hB ha h v hv hs
  have i1 := path_sq_expo h v hb
  have i2 := path_sq_expo h v hb'
  have i3 := path_sq_expo h v hs
  have e : ∀ x : S → ℝ, expo 0 v x * (((∑ i, b i * x i) * (∑ i, b' i * x i) : ℝ) : ℂ) =
      (expo 0 v x * (((∑ i, (b + b') i * x i) ^ 2 : ℝ) : ℂ) - expo 0 v x * (((∑ i, b i * x i) ^ 2 : ℝ) : ℂ)
        - expo 0 v x * (((∑ i, b' i * x i) ^ 2 : ℝ) : ℂ)) / 2 := fun x => by
    simp only [Pi.add_apply, add_mul, Finset.sum_add_distrib]; push_cast; ring
  have e' : ∀ q, wgt B a v q * (B b (push id q + v) * B b' (push id q + v)) =
      (wgt B a v q * (B (b + b') (push id q + v)) ^ 2 - wgt B a v q * (B b (push id q + v)) ^ 2
        - wgt B a v q * (B b' (push id q + v)) ^ 2) / 2 := fun q => by
    have : B (b + b') (push id q + v) = B b (push id q + v) + B b' (push id q + v) := by
      rw [map_add B b b', LinearMap.add_apply]
    rw [this]; ring
  simp only [e, e']
  refine ⟨((i3.sub i1).sub i2).div_const 2, ((s3.sub s1).sub s2).div_const 2, ?_⟩
  have i4 : Integrable (fun x => expo 0 v x * (((∑ i, (b + b') i * x i) ^ 2 : ℝ) : ℂ) -
      expo 0 v x * (((∑ i, b i * x i) ^ 2 : ℝ) : ℂ)) μ := i3.sub i1
  rw [integral_div, integral_sub i4 i2, integral_sub i3 i1, d1, d2, d3, tsum_div_const,
    (s3.sub s1).tsum_sub s2, s3.tsum_sub s1]
  simp only [map_add, LinearMap.add_apply]
  rw [sB b' b]
  push_cast; ring

end

end Schmid.Scale
