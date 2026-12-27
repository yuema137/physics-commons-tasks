import Schmid.TrigTests
import Mathlib.MeasureTheory.Measure.Prokhorov

/-!
# The limit state as a measure on the modes (the measure `P_*` of Section 5)

Uniform exponential moments give tightness; a limit point of the laws of the modes along an
ultrafilter is `P_*`.  `state_conv`: integrals of continuous functions of exponential growth in
finitely many modes converge.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

/-- `|ω 0| + ∑_{0<|k|≤J} |ω k|`. -/
noncomputable def Gs (J : ℕ) (ω : Om) : ℝ := ‖ω 0‖ + ∑ k ∈ md J, ‖ω k‖

lemma Gs_nonneg (J : ℕ) (ω : Om) : 0 ≤ Gs J ω := add_nonneg (norm_nonneg _) (Finset.sum_nonneg fun _ _ => norm_nonneg _)

lemma Gs_cont (J : ℕ) : Continuous (Gs J) := by unfold Gs; fun_prop

lemma exp_sum_le {ι : Type*} (L : Finset ι) (y : ι → ℝ) (hy : ∀ l ∈ L, 0 ≤ y l) :
    Real.exp (∑ l ∈ L, y l) ≤ 1 + ∑ l ∈ L, Real.exp (L.card * y l) := by
  rcases L.eq_empty_or_nonempty with h | h
  · subst h; simp
  · obtain ⟨m, hm, hmax⟩ := L.exists_max_image y h
    have h1 : ∑ l ∈ L, y l ≤ L.card * y m := by
      have := Finset.sum_le_card_nsmul L y (y m) hmax; simpa using this
    have h2 := Finset.single_le_sum (f := fun l => Real.exp (L.card * y l)) (fun l _ => (Real.exp_pos _).le) hm
    have h3 := Real.exp_le_exp.2 h1
    beta_reduce at h2; linarith

section
variable {N : ℕ} [NeZero N]

lemma modeF (hN : 4 ≤ N) {d : ℝ} (hd : 0 ≤ d) {k : ℤ} (hk : k ≠ 0) :
    (∑ i, (wv N k i).re = 0 ∧ rB N d (fun i => (wv N k i).re) (fun i => (wv N k i).re) ≤ 20 * d) ∧
    (∑ i, (wv N k i).im = 0 ∧ rB N d (fun i => (wv N k i).im) (fun i => (wv N k i).im) ≤ 20 * d) := by
  have lip : ∀ x y : ℝ, ‖e1 k x / (2 * Real.pi * Complex.I * k) - e1 k y / (2 * Real.pi * Complex.I * k)‖ ≤ 1 * |x - y| := by
    intro x y
    have k0 : (k:ℝ) ≠ 0 := by exact_mod_cast hk
    have n : ‖(2 * Real.pi * Complex.I * k : ℂ)‖ = 2 * Real.pi * |(k:ℝ)| := by
      have h1 : ‖(k:ℂ)‖ = |(k:ℝ)| := by rw [← Complex.ofReal_intCast, Complex.norm_real, Real.norm_eq_abs]
      rw [norm_mul, norm_mul, norm_mul, h1, Complex.norm_I, Complex.norm_real, Real.norm_eq_abs, abs_of_pos Real.pi_pos]; simp
    rw [← sub_div, norm_div, n, div_le_iff₀ (by have := Real.pi_pos; have := abs_pos.2 k0; positivity)]
    refine (e1_sub k x y).trans (le_of_eq (by ring))
  have per : ∀ x, e1 k (x + 1) = e1 k x := fun x => by have := e1_int k 1 x; push_cast at this; exact this
  have T1 : IsTest (fun x => (e1 k x / (2 * Real.pi * Complex.I * k)).re) 1 0 :=
    ⟨fun x y => by beta_reduce; rw [← Complex.sub_re]; exact (Complex.abs_re_le_norm _).trans (lip x y), fun x => by simp [per]⟩
  have T2 : IsTest (fun x => (e1 k x / (2 * Real.pi * Complex.I * k)).im) 1 0 :=
    ⟨fun x y => by beta_reduce; rw [← Complex.sub_im]; exact (Complex.abs_im_le_norm _).trans (lip x y), fun x => by simp [per]⟩
  have m1 : (fun i => (wv N k i).re) = mass N (fun x => (e1 k x / (2 * Real.pi * Complex.I * k)).re) := by
    funext i; rw [kap_eq, Complex.sub_re]; rfl
  have m2 : (fun i => (wv N k i).im) = mass N (fun x => (e1 k x / (2 * Real.pi * Complex.I * k)).im) := by
    funext i; rw [kap_eq, Complex.sub_im]; rfl
  have s : ∀ F : ℝ → ℝ, IsTest F 1 0 → ∑ i, mass N F i = 0 := fun F h => by
    rw [mass_sum]; have := h.2 0; rw [zero_add] at this; linarith
  refine ⟨⟨by rw [m1]; exact s _ T1, ?_⟩, ⟨by rw [m2]; exact s _ T2, ?_⟩⟩
  · rw [m1]; exact (free_var_le N hN hd smooth_zero.1 smooth_zero.2 T1).trans (le_of_eq (by ring))
  · rw [m2]; exact (free_var_le N hN hd smooth_zero.1 smooth_zero.2 T2).trans (le_of_eq (by ring))

lemma enc_cont : Continuous (enc N) := by
  refine continuous_pi fun k => ?_
  unfold enc
  split_ifs
  · fun_prop
  · unfold modeX; fun_prop
end

/-- Uniform exponential moments of finitely many modes. -/
lemma unif_exp {d : ℝ} (hd : 0 ≤ d) (J : ℕ) {t : ℝ} (ht : 0 ≤ t) : ∃ C : ℝ, 0 ≤ C ∧ ∀ (N : ℕ) [NeZero N], 4 ≤ N →
    ∀ (a : ℝ) (μ : Measure (ZMod N → ℝ)), IsPath (rB N d) a μ →
      Integrable (fun x => Real.exp (t * Gs J (enc N x))) μ ∧ ∫ x, Real.exp (t * Gs J (enc N x)) ∂μ ≤ C := by
  obtain ⟨m, hm⟩ : ∃ m : ℝ, m = (md J ×ˢ (univ : Finset Bool)).card := ⟨_, rfl⟩
  have m0 : 0 ≤ m := by rw [hm]; positivity
  obtain ⟨E, hE⟩ : ∃ E, E = 2 * Real.exp ((m * t) ^ 2 * (20 * d) / 2) := ⟨_, rfl⟩
  refine ⟨Real.exp t * (1 + ∑ _l ∈ md J ×ˢ (univ : Finset Bool), E), by rw [hE]; positivity, fun N _ hN a μ h => ?_⟩
  have pr := h.1
  obtain ⟨b, hb⟩ : ∃ b : ℤ × Bool → ZMod N → ℝ, b = fun l i => if l.2 then (wv N l.1 i).re else (wv N l.1 i).im := ⟨_, rfl⟩
  have b1 : ∀ l ∈ md J ×ˢ (univ : Finset Bool), ∑ i, b l i = 0 ∧ rB N d (b l) (b l) ≤ 20 * d := by
    rintro ⟨k, l⟩ hl
    have hk : k ≠ 0 := (mem_md.1 (Finset.mem_product.1 hl).1).1
    obtain ⟨h1, h2⟩ := modeF hN hd hk
    rw [hb]; cases l
    · simpa using h2
    · simpa using h1
  have I : ∀ l ∈ md J ×ˢ (univ : Finset Bool), Integrable (fun x => Real.exp (m * (t * |∑ i, b l i * x i|))) μ ∧
      ∫ x, Real.exp (m * (t * |∑ i, b l i * x i|)) ∂μ ≤ E := by
    intro l hl
    obtain ⟨h1, h2⟩ := b1 l hl
    have p := path_abs h (b := (m * t) • b l) (by simp [← Finset.mul_sum, h1])
    have e : ∀ x : ZMod N → ℝ, Real.exp |∑ i, ((m * t) • b l) i * x i| = Real.exp (m * (t * |∑ i, b l i * x i|)) := fun x => by
      have : ∑ i, ((m * t) • b l) i * x i = (m * t) * ∑ i, b l i * x i := by
        rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by simp; ring
      rw [this, abs_mul, abs_of_nonneg (mul_nonneg m0 ht), mul_assoc]
    simp only [e] at p
    refine ⟨p.1, p.2.trans ?_⟩
    rw [hE]
    refine mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 ?_) (by norm_num)
    simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
    nlinarith [mul_le_mul_of_nonneg_left h2 (sq_nonneg (m * t))]
  have dom : ∀ x, Real.exp (t * Gs J (enc N x)) ≤
      Real.exp t * (1 + ∑ l ∈ md J ×ˢ (univ : Finset Bool), Real.exp (m * (t * |∑ i, b l i * x i|))) := fun x => by
    have g : Gs J (enc N x) ≤ 1 + ∑ l ∈ md J ×ˢ (univ : Finset Bool), |∑ i, b l i * x i| := by
      unfold Gs
      rw [enc_zero, Finset.sum_product]
      refine add_le_add le_rfl (Finset.sum_le_sum fun k hk => ?_)
      rw [enc_mode x (mem_md.1 hk).1, modeX_split, Fintype.sum_bool, hb]
      refine (norm_add_le _ _).trans (le_of_eq ?_)
      rw [norm_mul, Complex.norm_I, mul_one, Complex.norm_real, Complex.norm_real]; simp
    have g2 := exp_sum_le (md J ×ˢ (univ : Finset Bool)) (fun l => t * |∑ i, b l i * x i|) fun l _ => mul_nonneg ht (abs_nonneg _)
    rw [← hm, ← Finset.mul_sum] at g2
    refine le_trans (Real.exp_le_exp.2 (mul_le_mul_of_nonneg_left g ht)) ?_
    rw [mul_add, mul_one, Real.exp_add]
    exact mul_le_mul_of_nonneg_left g2 (Real.exp_pos _).le
  have I2 : Integrable (fun x => Real.exp t * (1 + ∑ l ∈ md J ×ˢ (univ : Finset Bool), Real.exp (m * (t * |∑ i, b l i * x i|)))) μ :=
    ((integrable_const 1).add (integrable_finsetSum _ fun l hl => (I l hl).1)).const_mul _
  have I1 : Integrable (fun x => Real.exp (t * Gs J (enc N x))) μ := I2.mono'
    ((Real.continuous_exp.comp (continuous_const.mul ((Gs_cont J).comp enc_cont))).aestronglyMeasurable)
    (Filter.Eventually.of_forall fun x => by rw [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)]; exact dom x)
  refine ⟨I1, (integral_mono I1 I2 dom).trans ?_⟩
  rw [integral_const_mul]
  refine mul_le_mul_of_nonneg_left ?_ (Real.exp_pos _).le
  rw [integral_add (integrable_const 1) (integrable_finsetSum _ fun l hl => (I l hl).1), integral_finsetSum _ fun l hl => (I l hl).1]
  simp only [integral_const, probReal_univ, one_smul]
  exact add_le_add le_rfl (Finset.sum_le_sum fun l hl => (I l hl).2)

/-! ### Convergence -/

/-- Fatou, on an arbitrary space (Mathlib states this for the real line only). -/
lemma integrable_of_fatou {X : Type*} [MeasurableSpace X] {G : ℕ → X → ℝ} {f : X → ℝ} {μ : Measure X}
    (hGf : ∀ᵐ x ∂μ, Tendsto (fun n : ℕ => G n x) atTop (𝓝 (f x))) (hG : ∀ n, AEStronglyMeasurable (G n) μ)
    (hG' : liminf (fun n => ∫⁻ x, ‖G n x‖ₑ ∂μ) atTop ≠ ⊤) : Integrable f μ := by
  refine ⟨aestronglyMeasurable_of_tendsto_ae _ hG hGf, lt_of_le_of_lt ?_ hG'.lt_top⟩
  have e : ∫⁻ x, ‖f x‖ₑ ∂μ = ∫⁻ x, liminf (fun n => ‖G n x‖ₑ) atTop ∂μ :=
    lintegral_congr_ae (by filter_upwards [hGf] with x hx using hx.enorm.liminf_eq.symm)
  rw [e]; exact lintegral_liminf_le' fun n => (hG n).aemeasurable.enorm

section conv
variable {l : Filter ℕ} {P : ℕ → ProbabilityMeasure Om} {Q : ProbabilityMeasure Om}

/-- The hypothesis: uniform exponential moments. -/
def UE (P : ℕ → ProbabilityMeasure Om) : Prop := ∀ (J : ℕ) (t : ℝ), 0 ≤ t → ∃ C : ℝ, 0 ≤ C ∧ ∀ n,
  Integrable (fun ω => Real.exp (t * Gs J ω)) (P n : Measure Om) ∧ ∫ ω, Real.exp (t * Gs J ω) ∂(P n : Measure Om) ≤ C

lemma limit_exp [l.NeBot] (hP : UE P) (hl : Tendsto P l (𝓝 Q)) (J : ℕ) {t : ℝ} (ht : 0 ≤ t) :
    Integrable (fun ω => Real.exp (t * Gs J ω)) (Q : Measure Om) := by
  obtain ⟨C, C0, hC⟩ := hP J t ht
  have cG : Continuous fun ω => Real.exp (t * Gs J ω) := Real.continuous_exp.comp (continuous_const.mul (Gs_cont J))
  -- truncations
  have b : ∀ M : ℕ, ∫ ω, min (Real.exp (t * Gs J ω)) M ∂(Q : Measure Om) ≤ C := fun M => by
    obtain ⟨f, hf⟩ : ∃ f : BoundedContinuousFunction Om ℝ, ∀ ω, f ω = min (Real.exp (t * Gs J ω)) M :=
      ⟨BoundedContinuousFunction.ofNormedAddCommGroup (fun ω => min (Real.exp (t * Gs J ω)) M) (cG.min continuous_const) M
        fun ω => by
          rw [Real.norm_eq_abs, abs_of_nonneg (le_min (Real.exp_pos _).le (Nat.cast_nonneg _))]; exact min_le_right _ _, fun _ => rfl⟩
    have h := (ProbabilityMeasure.tendsto_iff_forall_integral_tendsto.1 hl) f
    simp only [hf] at h
    refine le_of_tendsto' h fun n => (integral_mono_of_nonneg (Filter.Eventually.of_forall fun ω =>
      le_min (Real.exp_pos _).le (Nat.cast_nonneg _)) (hC n).1 (Filter.Eventually.of_forall fun ω => min_le_left _ _)).trans (hC n).2
  have iM : ∀ M : ℕ, Integrable (fun ω => min (Real.exp (t * Gs J ω)) M) (Q : Measure Om) := fun M =>
    Integrable.of_bound (cG.min continuous_const).aestronglyMeasurable M (Filter.Eventually.of_forall fun ω => by
      rw [Real.norm_eq_abs, abs_of_nonneg (le_min (Real.exp_pos _).le (Nat.cast_nonneg _))]; exact min_le_right _ _)
  refine integrable_of_fatou (G := fun (M : ℕ) ω => min (Real.exp (t * Gs J ω)) M) (Filter.Eventually.of_forall fun ω => ?_)
    (fun M => (iM M).aestronglyMeasurable) (ne_top_of_le_ne_top (ENNReal.ofReal_ne_top (r := C)) ?_)
  · refine tendsto_const_nhds.congr' ?_
    obtain ⟨M, hM⟩ := exists_nat_ge (Real.exp (t * Gs J ω))
    filter_upwards [eventually_ge_atTop M] with n hn
    exact (min_eq_left (hM.trans (by exact_mod_cast hn))).symm
  · refine liminf_le_of_le (by isBoundedDefault) fun x hx => ?_
    obtain ⟨M, hM⟩ := hx.exists
    refine hM.trans ?_
    rw [← ofReal_integral_norm_eq_lintegral_enorm (iM M)]
    refine ENNReal.ofReal_le_ofReal (le_trans (le_of_eq ?_) (b M))
    exact integral_congr_ae (Filter.Eventually.of_forall fun ω => by
      beta_reduce; rw [Real.norm_eq_abs, abs_of_nonneg (le_min (Real.exp_pos _).le (Nat.cast_nonneg _))])

/-- **Convergence of integrals of exponential growth.** -/
theorem state_conv [l.NeBot] (hP : UE P) (hl : Tendsto P l (𝓝 Q)) (J : ℕ) {t C : ℝ} (ht : 0 ≤ t) {h : Om → ℂ} (hc : Continuous h)
    (hb : ∀ ω, ‖h ω‖ ≤ C * Real.exp (t * Gs J ω)) :
    Integrable h (Q : Measure Om) ∧ Tendsto (fun n => ∫ ω, h ω ∂(P n : Measure Om)) l (𝓝 (∫ ω, h ω ∂(Q : Measure Om))) := by
  have cG : Continuous fun ω => Real.exp (t * Gs J ω) := Real.continuous_exp.comp (continuous_const.mul (Gs_cont J))
  have C0 : 0 ≤ C := by
    have := (norm_nonneg _).trans (hb 0)
    exact nonneg_of_mul_nonneg_left this (Real.exp_pos _)
  have iQ : Integrable h (Q : Measure Om) := ((limit_exp hP hl J ht).const_mul C).mono' hc.aestronglyMeasurable
    (Filter.Eventually.of_forall hb)
  refine ⟨iQ, ?_⟩
  obtain ⟨C1, _, hC1⟩ := hP J t ht
  obtain ⟨C2, C20, hC2⟩ := hP J (2 * t) (by linarith)
  have iP : ∀ n, Integrable h (P n : Measure Om) := fun n => ((hC1 n).1.const_mul C).mono' hc.aestronglyMeasurable
    (Filter.Eventually.of_forall hb)
  have jQ := limit_exp hP hl J (t := 2 * t) (by linarith)
  obtain ⟨C3, hC3⟩ : ∃ C3, C3 = max C2 (∫ ω, Real.exp (2 * t * Gs J ω) ∂(Q : Measure Om)) := ⟨_, rfl⟩
  have C30 : 0 ≤ C3 := hC3 ▸ C20.trans (le_max_left _ _)
  have pos : ∀ (ε : ℝ) (ω : Om), 0 < ε → 0 < 1 + ε * Real.exp (t * Gs J ω) := fun ε ω h => by positivity
  -- the regularised integrands
  have reg : ∀ ε : ℝ, 0 < ε → ∃ f : BoundedContinuousFunction Om ℂ, ∀ ω, f ω = h ω / ((1 + ε * Real.exp (t * Gs J ω) : ℝ) : ℂ) := by
    intro ε hε
    refine ⟨BoundedContinuousFunction.ofNormedAddCommGroup (fun ω => h ω / ((1 + ε * Real.exp (t * Gs J ω) : ℝ) : ℂ))
      (hc.div (Complex.continuous_ofReal.comp (by fun_prop)) fun ω => by exact_mod_cast (pos ε ω hε).ne') (C / ε) fun ω => ?_, fun _ => rfl⟩
    rw [norm_div, Complex.norm_real, Real.norm_eq_abs, abs_of_pos (pos ε ω hε), div_le_div_iff₀ (pos ε ω hε) hε]
    have := mul_le_mul_of_nonneg_right (hb ω) hε.le
    nlinarith
  have near : ∀ (ε : ℝ) (hε : 0 < ε) (f : BoundedContinuousFunction Om ℂ), (∀ ω, f ω = h ω / ((1 + ε * Real.exp (t * Gs J ω) : ℝ) : ℂ)) →
      ∀ μ : ProbabilityMeasure Om, Integrable h (μ : Measure Om) → Integrable (fun ω => Real.exp (2 * t * Gs J ω)) (μ : Measure Om) →
      ∫ ω, Real.exp (2 * t * Gs J ω) ∂(μ : Measure Om) ≤ C3 →
      ‖∫ ω, h ω ∂(μ : Measure Om) - ∫ ω, f ω ∂(μ : Measure Om)‖ ≤ C * ε * C3 := by
    intro ε hε f hf μ i1 i2 i3
    rw [← integral_sub i1 (f.integrable _)]
    refine (norm_integral_le_of_norm_le (i2.const_mul (C * ε)) (Filter.Eventually.of_forall fun ω => ?_)).trans ?_
    · have p := pos ε ω hε
      have pc : ((1 + ε * Real.exp (t * Gs J ω) : ℝ) : ℂ) ≠ 0 := by exact_mod_cast p.ne'
      have e : h ω - f ω = h ω * ((ε * Real.exp (t * Gs J ω) : ℝ) : ℂ) / ((1 + ε * Real.exp (t * Gs J ω) : ℝ) : ℂ) := by
        rw [hf, eq_div_iff pc, sub_mul, div_mul_cancel₀ _ pc]; push_cast; ring
      have q0 : 0 ≤ ε * Real.exp (t * Gs J ω) := by positivity
      rw [e, norm_div, norm_mul, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos p, abs_of_nonneg q0]
      refine (div_le_self (by positivity) (by linarith)).trans ?_
      refine (mul_le_mul_of_nonneg_right (hb ω) q0).trans (le_of_eq ?_)
      rw [show 2 * t * Gs J ω = t * Gs J ω + t * Gs J ω by ring, Real.exp_add]; ring
    · rw [integral_const_mul]; exact mul_le_mul_of_nonneg_left i3 (by positivity)
  rw [Metric.tendsto_nhds]
  intro δ hδ
  obtain ⟨ε, hε, he⟩ : ∃ ε : ℝ, 0 < ε ∧ C * ε * C3 < δ / 3 := by
    refine ⟨δ / (3 * (C * C3 + 1)), by positivity, ?_⟩
    rw [show C * (δ / (3 * (C * C3 + 1))) * C3 = δ / 3 * (C * C3 / (C * C3 + 1)) by field_simp]
    have : C * C3 / (C * C3 + 1) < 1 := by rw [div_lt_one (by positivity)]; linarith
    nlinarith
  obtain ⟨f, hf⟩ := reg ε hε
  have hw := (ProbabilityMeasure.tendsto_iff_forall_integral_rclike_tendsto ℂ).1 hl f
  filter_upwards [Metric.tendsto_nhds.1 hw (δ / 3) (by positivity)] with n hn
  have n1 := near ε hε f hf (P n) (iP n) (hC2 n).1 ((hC2 n).2.trans (hC3 ▸ le_max_left _ _))
  have n2 := near ε hε f hf Q iQ jQ (hC3 ▸ le_max_right _ _)
  rw [dist_eq_norm] at hn ⊢
  have e : ∫ ω, h ω ∂(P n : Measure Om) - ∫ ω, h ω ∂(Q : Measure Om) =
      (∫ ω, h ω ∂(P n : Measure Om) - ∫ ω, f ω ∂(P n : Measure Om)) + (∫ ω, f ω ∂(P n : Measure Om) - ∫ ω, f ω ∂(Q : Measure Om))
        - (∫ ω, h ω ∂(Q : Measure Om) - ∫ ω, f ω ∂(Q : Measure Om)) := by ring
  rw [e]
  calc _ ≤ _ := norm_sub_le _ _
    _ ≤ _ := add_le_add (norm_add_le _ _) le_rfl
    _ < δ := by linarith

end conv

/-! ### Existence -/

/-- `Q` is a limit, along `l`, of the laws of the modes on the rings of `n + 4` sites. -/
def IsLim (d a : ℝ) (μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)) (l : Filter ℕ) (Q : ProbabilityMeasure Om) : Prop :=
  l.NeBot ∧ l ≤ atTop ∧ (∀ n, IsPath (rB (n + 4) d) a (μ n)) ∧ ∃ P : ℕ → ProbabilityMeasure Om,
    (∀ n, (P n : Measure Om) = (μ n).map (enc (n + 4))) ∧ UE P ∧ Tendsto P l (𝓝 Q)

theorem exists_limit {d : ℝ} (hd : 0 ≤ d) {a : ℝ} (ha : 0 < a) : ∃ μ l Q, IsLim d a μ l Q := by
  have hB : ∀ n : ℕ, ∃ μ : Measure (ZMod (n + 4) → ℝ), IsPath (rB (n + 4) d) a μ := fun n =>
    ring_measure (rB_symm d) (rB_nonneg hd) ha
  choose μ hμ using hB
  have pr := fun n => (hμ n).1
  obtain ⟨P, hP⟩ : ∃ P : ℕ → ProbabilityMeasure Om, ∀ n, (P n : Measure Om) = (μ n).map (enc (n + 4)) :=
    ⟨fun n => ⟨(μ n).map (enc (n + 4)), Measure.isProbabilityMeasure_map enc_cont.measurable.aemeasurable⟩, fun _ => rfl⟩
  have ue : UE P := fun J t ht => by
    obtain ⟨C, C0, hC⟩ := unif_exp hd J ht
    refine ⟨C, C0, fun n => ?_⟩
    have cG : Continuous fun ω => Real.exp (t * Gs J ω) := Real.continuous_exp.comp (continuous_const.mul (Gs_cont J))
    obtain ⟨h1, h2⟩ := hC (n + 4) (by omega) a (μ n) (hμ n)
    rw [hP n, integrable_map_measure cG.aestronglyMeasurable enc_cont.measurable.aemeasurable,
      integral_map enc_cont.measurable.aemeasurable cG.aestronglyMeasurable]
    exact ⟨h1, h2⟩
  have tight : IsTightMeasureSet {((ν : ProbabilityMeasure Om) : Measure Om) | ν ∈ Set.range P} := by
    rw [isTightMeasureSet_iff_exists_isCompact_measure_compl_le]
    intro ε hε
    obtain ⟨ε', h0, hsum⟩ := ENNReal.exists_pos_sum_of_countable' hε.ne' ℤ
    -- for each mode a radius
    have rad : ∀ k : ℤ, ∃ R : ℝ, ∀ n, (P n : Measure Om) {ω | R < ‖ω k‖} ≤ ε' k := by
      intro k
      obtain ⟨C, C0, hC⟩ := ue k.natAbs 1 zero_le_one
      obtain ⟨R, hR⟩ : ∃ R : ℝ, ENNReal.ofReal (C * Real.exp (-R)) ≤ ε' k := by
        have t1 : Tendsto (fun R : ℝ => ENNReal.ofReal (C * Real.exp (-R))) atTop (𝓝 0) := by
          have := (ENNReal.continuous_ofReal.tendsto _).comp ((Real.tendsto_exp_neg_atTop_nhds_zero).const_mul C)
          rw [mul_zero, ENNReal.ofReal_zero] at this; exact this
        exact ((ENNReal.tendsto_nhds_zero.1 t1) _ (h0 k)).exists
      refine ⟨R, fun n => le_trans ?_ hR⟩
      obtain ⟨i1, i2⟩ := hC n
      have g : ∀ ω : Om, ‖ω k‖ ≤ Gs k.natAbs ω := fun ω => by
        unfold Gs
        rcases eq_or_ne k 0 with h | h
        · subst h; exact le_add_of_nonneg_right (Finset.sum_nonneg fun _ _ => norm_nonneg _)
        · have := Finset.single_le_sum (f := fun k => ‖ω k‖) (fun _ _ => norm_nonneg _) (mem_md.2 ⟨h, by omega, by omega⟩ : k ∈ md k.natAbs)
          beta_reduce at this
          exact this.trans (le_add_of_nonneg_left (norm_nonneg _))
      have ms : MeasurableSet {ω : Om | R < ‖ω k‖} := (isOpen_lt continuous_const (by fun_prop)).measurableSet
      have := mul_meas_ge_le_integral_of_nonneg (μ := (P n : Measure Om)) (f := fun ω => Real.exp (1 * Gs k.natAbs ω))
        (Filter.Eventually.of_forall fun ω => (Real.exp_pos _).le) i1 (Real.exp R)
      have m2 : (P n : Measure Om).real {ω | Real.exp R ≤ Real.exp (1 * Gs k.natAbs ω)} ≤ C * Real.exp (-R) := by
        rw [Real.exp_neg, ← div_eq_mul_inv, le_div_iff₀ (Real.exp_pos _), mul_comm]; exact this.trans i2
      refine (measure_mono (t := {ω | Real.exp R ≤ Real.exp (1 * Gs k.natAbs ω)}) fun ω hω => ?_).trans ?_
      · change R < ‖ω k‖ at hω
        change Real.exp R ≤ _
        rw [Real.exp_le_exp, one_mul]; exact hω.le.trans (g ω)
      · rw [← ENNReal.ofReal_toReal (measure_ne_top (P n : Measure Om) _)]
        exact ENNReal.ofReal_le_ofReal m2
    choose R hR using rad
    refine ⟨Set.pi Set.univ fun k => Metric.closedBall (0:ℂ) (R k), isCompact_univ_pi fun k => isCompact_closedBall _ _, ?_⟩
    rintro _ ⟨ν, ⟨n, rfl⟩, rfl⟩
    have sub : (Set.pi Set.univ fun k => Metric.closedBall (0:ℂ) (R k))ᶜ ⊆ ⋃ k : ℤ, {ω : Om | R k < ‖ω k‖} := fun ω hω => by
      by_contra hcon
      apply hω
      intro k _
      rw [mem_closedBall_zero_iff]
      by_contra h2; push Not at h2
      exact hcon (Set.mem_iUnion.2 ⟨k, h2⟩)
    calc _ ≤ _ := measure_mono sub
      _ ≤ ∑' k, (P n : Measure Om) {ω | R k < ‖ω k‖} := measure_iUnion_le _
      _ ≤ ∑' k, ε' k := ENNReal.tsum_le_tsum fun k => hR k n
      _ ≤ ε := hsum.le
  have cpt := isCompact_closure_of_isTightMeasureSet tight
  obtain ⟨Q, _, hQ⟩ := cpt.ultrafilter_le_nhds (Ultrafilter.map P (Ultrafilter.of atTop)) (by
    rw [Ultrafilter.coe_map, le_principal_iff, Filter.mem_map]
    exact Filter.univ_mem' fun n => subset_closure ⟨n, rfl⟩)
  obtain ⟨U, hU⟩ : ∃ U : Ultrafilter ℕ, U = Ultrafilter.of atTop := ⟨_, rfl⟩
  rw [← hU] at hQ
  have hle : (U : Filter ℕ) ≤ atTop := hU ▸ Ultrafilter.of_le _
  exact ⟨μ, (U : Filter ℕ), Q, U.neBot, hle, hμ, P, hP, ue, hQ⟩

end Schmid.Scale
