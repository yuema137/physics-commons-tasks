import Schmid.GaussianRP
import Schmid.CosCompare
import Schmid.SecondMoment
import Mathlib.Probability.Distributions.Gaussian.Real

/-!
# Charge representation of finite phase models (items J4, D4)

* `pi_series` : product of absolutely convergent series over a finite index set (item D4).
* `charge_rep` : for phases `X_i = θ + ∑_p c_{ip} ξ_p`, `θ` uniform, `ξ` independent standard
  Gaussians, site potentials `F_i(x) = ∑_m f_i(m) e^{imx}` and a test `v₀ θ + ∑_p d_p ξ_p`, this is
  formula (1.1) of the paper, as an exact identity.  No limit `ρ → ∞` is needed: `θ` is uniform.
* `bes` : the Fourier coefficients of `e^{λ cos x}`, with `bes_series`, positivity and symmetry.
-/

namespace Schmid

open MeasureTheory ProbabilityTheory Finset Real

/-! ### Products of series (D4) -/

section pi
variable {R : Type*} [NormedField R] [CompleteSpace R]

lemma pi_series_fin : ∀ (n : ℕ) (f : Fin n → ℤ → R), (∀ i, Summable fun m => ‖f i m‖) →
    (Summable fun q : Fin n → ℤ => ‖∏ i, f i (q i)‖) ∧
      ∑' q : Fin n → ℤ, ∏ i, f i (q i) = ∏ i, ∑' m, f i m
  | 0, f, _ => by
      constructor
      · exact Summable.of_finite
      · simp
  | n + 1, f, h => by
      obtain ⟨a, b⟩ := pi_series_fin n (fun i => f i.succ) fun i => h i.succ
      let e : ℤ × (Fin n → ℤ) ≃ (Fin (n + 1) → ℤ) := Fin.consEquiv fun _ => ℤ
      have he : ∀ x : ℤ × (Fin n → ℤ), ∏ i, f i (e x i) = f 0 x.1 * ∏ i, f i.succ (x.2 i) := fun x => by
        rw [Fin.prod_univ_succ]; rfl
      constructor
      · rw [← e.summable_iff]
        refine ((h 0).mul_of_nonneg a (fun _ => norm_nonneg _) fun _ => norm_nonneg _).congr fun x => ?_
        simp only [Function.comp, he, norm_mul]
      · rw [← e.tsum_eq]
        simp only [he]
        rw [Fin.prod_univ_succ, ← b, tsum_mul_tsum_of_summable_norm (h 0) a]

/-- **D4.** -/
theorem pi_series {S : Type*} [Fintype S] (f : S → ℤ → R) (h : ∀ i, Summable fun m => ‖f i m‖) :
    (Summable fun q : S → ℤ => ‖∏ i, f i (q i)‖) ∧
      ∑' q : S → ℤ, ∏ i, f i (q i) = ∏ i, ∑' m, f i m := by
  let e := Fintype.equivFin S
  obtain ⟨a, b⟩ := pi_series_fin (Fintype.card S) (fun i => f (e.symm i)) fun i => h _
  let E : (S → ℤ) ≃ (Fin (Fintype.card S) → ℤ) := e.arrowCongr (Equiv.refl ℤ)
  have hE : ∀ q : S → ℤ, ∏ i, f (e.symm i) (E q i) = ∏ x, f x (q x) := fun q => by
    rw [← e.symm.prod_comp]; rfl
  constructor
  · rw [← E.summable_iff] at a
    exact a.congr fun q => by simp only [Function.comp, hE]
  · rw [← E.tsum_eq] at b
    simp only [hE] at b
    rw [b, ← e.symm.prod_comp fun x => ∑' m, f x m]

lemma summable_pi_real {S : Type*} [Fintype S] {f : S → ℤ → ℝ} (h : ∀ i, Summable (f i)) :
    Summable fun q : S → ℤ => ∏ i, f i (q i) :=
  (pi_series f fun i => (h i).norm).1.of_norm

end pi

/-! ### Elementary averages -/

section avg
variable {Ω κ : Type*} [MeasurableSpace Ω] {ξ : κ → Ω → ℝ} {P : Measure Ω}

lemma lin_meas (hξ : IIDStd ξ P) (S : Finset κ) (a : κ → ℝ) : Measurable fun ω => ∑ p ∈ S, a p * ξ p ω :=
  Finset.measurable_sum _ fun p _ => (hξ.meas p).const_mul _

/-- Characteristic function of a linear combination. -/
lemma char_lin (hξ : IIDStd ξ P) (S : Finset κ) (a : κ → ℝ) :
    ∫ ω, Complex.exp ((∑ p ∈ S, a p * ξ p ω : ℝ) * Complex.I) ∂P =
      ((exp (-(∑ p ∈ S, a p ^ 2) / 2) : ℝ) : ℂ) := by
  have ind : iIndepFun (fun (p : S) ω => ξ p ω) P := hξ.indep.precomp Subtype.val_injective
  have e1 : ∀ ω, Complex.exp ((∑ p ∈ S, a p * ξ p ω : ℝ) * Complex.I) =
      ∏ p : S, Complex.exp ((a p * ξ p ω : ℝ) * Complex.I) := fun ω => by
    rw [← Complex.exp_sum, ← Finset.sum_mul, ← Finset.sum_coe_sort S fun p => a p * ξ p ω]
    push_cast; rfl
  have m : ∀ p : S, Measurable fun x : ℝ => Complex.exp ((a p * x : ℝ) * Complex.I) := fun p => by
    fun_prop
  have := ind.integral_fun_prod_comp (f := fun (p : S) (x : ℝ) => Complex.exp ((a p * x : ℝ) * Complex.I))
    (fun p => (hξ.meas p).aemeasurable) fun p => (m p).aestronglyMeasurable
  simp only [e1]
  rw [this, ← Finset.sum_coe_sort S fun p => a p ^ 2, ← Finset.sum_neg_distrib, Finset.sum_div,
    exp_sum, Complex.ofReal_prod]
  refine prod_congr rfl fun p _ => ?_
  rw [← integral_map (φ := ξ p) (f := fun x : ℝ => Complex.exp ((a p * x : ℝ) * Complex.I))
    (hξ.meas p).aemeasurable (m p).aestronglyMeasurable, hξ.law p]
  have := charFun_gaussianReal (μ := 0) (v := 1) (a p)
  rw [charFun_apply_real] at this
  push_cast at this ⊢
  rw [this]
  congr 1; simp; ring

/-- Average of a character over one period. -/
lemma char_mean (n : ℤ) : (2 * π : ℂ)⁻¹ * ∫ θ in Set.Icc 0 (2 * π), Complex.exp ((n * θ : ℝ) * Complex.I) =
    if n = 0 then 1 else 0 := by
  have pi0 := pi_pos
  rw [integral_Icc_eq_integral_Ioc, ← intervalIntegral.integral_of_le (by positivity)]
  split_ifs with h
  · subst h
    have : (π : ℂ) ≠ 0 := by exact_mod_cast pi0.ne'
    simp; field_simp
  · have hn : (n * Complex.I : ℂ) ≠ 0 := mul_ne_zero (by exact_mod_cast h) Complex.I_ne_zero
    have e : ∀ θ : ℝ, Complex.exp ((n * θ : ℝ) * Complex.I) = Complex.exp (n * Complex.I * θ) := fun θ => by
      congr 1; push_cast; ring
    simp only [e]
    rw [integral_exp_mul_complex hn]
    have : Complex.exp (n * Complex.I * (2 * π : ℝ)) = 1 := by
      rw [← Complex.exp_int_mul_two_pi_mul_I n]; congr 1; push_cast; ring
    rw [this]; simp

end avg

/-! ### The charge representation -/

section rep
variable {Ω κ S : Type*} [MeasurableSpace Ω] {ξ : κ → Ω → ℝ} {P : Measure Ω} [Fintype S]

/-- Weight of the charge configuration `q`: neutral, with the variance of `q·X + Y`. -/
noncomputable def cw (T : Finset κ) (c : S → κ → ℝ) (d : κ → ℝ) (v₀ : ℤ) (q : S → ℤ) : ℝ :=
  if ∑ i, q i + v₀ = 0 then exp (-(∑ p ∈ T, (∑ i, q i * c i p + d p) ^ 2) / 2) else 0

theorem charge_rep (hξ : IIDStd ξ P) (T : Finset κ) (c : S → κ → ℝ) (d : κ → ℝ) (v₀ : ℤ)
    {f : S → ℤ → ℝ} (sf : ∀ i, Summable (f i)) {F : S → ℝ → ℝ}
    (hF : ∀ i x, ((F i x : ℝ) : ℂ) = ∑' m : ℤ, (f i m : ℂ) * Complex.exp ((m * x : ℝ) * Complex.I)) :
    mean (fun θ => ∫ ω, (∏ i, F i (θ + ∑ p ∈ T, c i p * ξ p ω)) *
      cos (v₀ * θ + ∑ p ∈ T, d p * ξ p ω) ∂P) =
      ∑' q : S → ℤ, (∏ i, f i (q i)) * cw T c d v₀ q := by
  have hP := hξ.prob
  have pi0 := pi_pos
  let G : (S → ℤ) → ℝ := fun q => ∏ i, f i (q i)
  have sG : Summable fun q => ‖G q‖ := (summable_pi_real sf).norm
  let V : (S → ℤ) → ℝ := fun q => exp (-(∑ p ∈ T, (∑ i, q i * c i p + d p) ^ 2) / 2)
  have V1 : ∀ q, |V q| ≤ 1 := fun q => by
    rw [abs_of_pos (exp_pos _), exp_le_one_iff]
    have : 0 ≤ ∑ p ∈ T, (∑ i, q i * c i p + d p) ^ 2 := sum_nonneg fun _ _ => sq_nonneg _
    linarith
  -- pointwise expansion
  have ex : ∀ (θ : ℝ) ω, (((∏ i, F i (θ + ∑ p ∈ T, c i p * ξ p ω) : ℝ) : ℂ) *
      Complex.exp ((v₀ * θ + ∑ p ∈ T, d p * ξ p ω : ℝ) * Complex.I)) =
      ∑' q : S → ℤ, (G q : ℂ) * (Complex.exp ((((∑ i, q i + v₀ : ℤ) : ℝ) * θ : ℝ) * Complex.I) *
        Complex.exp ((∑ p ∈ T, (∑ i, q i * c i p + d p) * ξ p ω : ℝ) * Complex.I)) := by
    intro θ ω
    have h1 := (pi_series (fun i (m : ℤ) => (f i m : ℂ) *
      Complex.exp ((m * (θ + ∑ p ∈ T, c i p * ξ p ω) : ℝ) * Complex.I)) fun i => by
        simpa only [norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, Complex.norm_real] using
          (sf i).norm).2
    rw [Complex.ofReal_prod]
    simp only [hF]
    rw [← h1, ← tsum_mul_right]
    refine tsum_congr fun q => ?_
    rw [prod_mul_distrib, ← Complex.exp_sum, mul_assoc, ← Complex.exp_add, ← Complex.exp_add]
    congr 1
    · simp [G]
    · congr 1
      rw [← Finset.sum_mul, ← add_mul, ← add_mul]
      congr 1
      have : ∑ p ∈ T, (∑ i, (q i : ℝ) * c i p + d p) * ξ p ω =
          ∑ i, (q i : ℝ) * ∑ p ∈ T, c i p * ξ p ω + ∑ p ∈ T, d p * ξ p ω := by
        simp only [add_mul, sum_add_distrib, mul_sum, sum_mul]
        rw [sum_comm]; simp only [mul_assoc]
      rw [← Complex.ofReal_sum, ← Complex.ofReal_add, ← Complex.ofReal_add, this]
      congr 1
      push_cast
      simp only [mul_add, sum_add_distrib, sum_mul, add_mul]
      ring
  have mE : ∀ q : S → ℤ, Measurable fun ω =>
      Complex.exp ((∑ p ∈ T, (∑ i, q i * c i p + d p) * ξ p ω : ℝ) * Complex.I) := fun q =>
    ((Complex.measurable_ofReal.comp (lin_meas hξ T _)).mul_const _).cexp
  -- average over the Gaussians
  have st1 : ∀ θ : ℝ, ∫ ω, (((∏ i, F i (θ + ∑ p ∈ T, c i p * ξ p ω) : ℝ) : ℂ) *
      Complex.exp ((v₀ * θ + ∑ p ∈ T, d p * ξ p ω : ℝ) * Complex.I)) ∂P =
      ∑' q : S → ℤ, ((G q * V q : ℝ) : ℂ) *
        Complex.exp ((((∑ i, q i + v₀ : ℤ) : ℝ) * θ : ℝ) * Complex.I) := by
    intro θ
    simp only [ex]
    have n1 : ∀ (q : S → ℤ) ω, ‖(G q : ℂ) * (Complex.exp ((((∑ i, q i + v₀ : ℤ) : ℝ) * θ : ℝ) * Complex.I) *
        Complex.exp ((∑ p ∈ T, (∑ i, q i * c i p + d p) * ξ p ω : ℝ) * Complex.I))‖ = ‖G q‖ := fun q ω => by
      rw [norm_mul, norm_mul, Complex.norm_exp_ofReal_mul_I, Complex.norm_exp_ofReal_mul_I, mul_one,
        mul_one, Complex.norm_real]
    rw [← integral_tsum_of_summable_integral_norm]
    · refine tsum_congr fun q => ?_
      rw [integral_const_mul, integral_const_mul, char_lin hξ, Complex.ofReal_mul (G q) (V q)]
      change _ = (G q : ℂ) * ((exp (-(∑ p ∈ T, (∑ i, q i * c i p + d p) ^ 2) / 2) : ℝ) : ℂ) * _
      ring
    · intro q
      refine Integrable.of_bound ((((mE q).const_mul _).const_mul _).aestronglyMeasurable) ‖G q‖
        (Filter.Eventually.of_forall fun ω => (n1 q ω).le)
    · simpa only [n1, integral_const, probReal_univ, one_smul] using sG
  -- average over the mean
  have n2 : ∀ (q : S → ℤ) (θ : ℝ), ‖((G q * V q : ℝ) : ℂ) *
      Complex.exp ((((∑ i, q i + v₀ : ℤ) : ℝ) * θ : ℝ) * Complex.I)‖ ≤ ‖G q‖ := fun q θ => by
    rw [norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, Complex.norm_real, norm_mul]
    exact mul_le_of_le_one_right (norm_nonneg _) (V1 q)
  have mΘ : ∀ q : S → ℤ, Measurable fun θ : ℝ => ((G q * V q : ℝ) : ℂ) *
      Complex.exp ((((∑ i, q i + v₀ : ℤ) : ℝ) * θ : ℝ) * Complex.I) := fun q => by fun_prop
  have fin : IsFiniteMeasure ((volume : Measure ℝ).restrict (Set.Icc 0 (2 * π))) := ⟨by
    rw [Measure.restrict_apply_univ, Real.volume_Icc]; exact ENNReal.ofReal_lt_top⟩
  have it : ∀ q : S → ℤ, Integrable (fun θ : ℝ => ((G q * V q : ℝ) : ℂ) *
      Complex.exp ((((∑ i, q i + v₀ : ℤ) : ℝ) * θ : ℝ) * Complex.I))
      (volume.restrict (Set.Icc 0 (2 * π))) := fun q =>
    Integrable.of_bound (mΘ q).aestronglyMeasurable ‖G q‖ (Filter.Eventually.of_forall (n2 q))
  have sit : Summable fun q : S → ℤ => ∫ θ in Set.Icc 0 (2 * π), ‖((G q * V q : ℝ) : ℂ) *
      Complex.exp ((((∑ i, q i + v₀ : ℤ) : ℝ) * θ : ℝ) * Complex.I)‖ := by
    refine Summable.of_nonneg_of_le (fun q => integral_nonneg fun _ => norm_nonneg _) (fun q => ?_)
      (sG.mul_left (2 * π))
    have := integral_mono (it q).norm (integrable_const ‖G q‖) (n2 q)
    simpa [pi0.le] using this
  have st2 : (2 * π : ℂ)⁻¹ * ∫ θ in Set.Icc 0 (2 * π), ∑' q : S → ℤ, ((G q * V q : ℝ) : ℂ) *
      Complex.exp ((((∑ i, q i + v₀ : ℤ) : ℝ) * θ : ℝ) * Complex.I) =
      ((∑' q : S → ℤ, G q * cw T c d v₀ q : ℝ) : ℂ) := by
    rw [← integral_tsum_of_summable_integral_norm it sit, ← tsum_mul_left, Complex.ofReal_tsum]
    refine tsum_congr fun q => ?_
    rw [integral_const_mul, mul_left_comm, char_mean]
    unfold cw
    split_ifs <;> simp [V]
  have itsum : Integrable (fun θ : ℝ => ∑' q : S → ℤ, ((G q * V q : ℝ) : ℂ) *
      Complex.exp ((((∑ i, q i + v₀ : ℤ) : ℝ) * θ : ℝ) * Complex.I))
      (volume.restrict (Set.Icc 0 (2 * π))) := by
    refine Integrable.of_bound ?_ (∑' q, ‖G q‖) (Filter.Eventually.of_forall fun θ =>
      tsum_of_norm_bounded sG.hasSum fun q => n2 q θ)
    exact (Continuous.aestronglyMeasurable (continuous_tsum (fun q => by fun_prop) sG n2))
  -- real parts
  have re1 : ∀ θ : ℝ, ∫ ω, (∏ i, F i (θ + ∑ p ∈ T, c i p * ξ p ω)) *
      cos (v₀ * θ + ∑ p ∈ T, d p * ξ p ω) ∂P = (∑' q : S → ℤ, ((G q * V q : ℝ) : ℂ) *
        Complex.exp ((((∑ i, q i + v₀ : ℤ) : ℝ) * θ : ℝ) * Complex.I)).re := by
    intro θ
    rw [← st1 θ]
    have hi : Integrable (fun ω => (((∏ i, F i (θ + ∑ p ∈ T, c i p * ξ p ω) : ℝ) : ℂ) *
      Complex.exp ((v₀ * θ + ∑ p ∈ T, d p * ξ p ω : ℝ) * Complex.I))) P := by
      simp only [ex]
      have n1 : ∀ (ω : Ω) (q : S → ℤ), ‖(G q : ℂ) * (Complex.exp ((((∑ i, q i + v₀ : ℤ) : ℝ) * θ : ℝ) * Complex.I) *
        Complex.exp ((∑ p ∈ T, (∑ i, q i * c i p + d p) * ξ p ω : ℝ) * Complex.I))‖ ≤ ‖G q‖ := fun ω q => by
        rw [norm_mul, norm_mul, Complex.norm_exp_ofReal_mul_I, Complex.norm_exp_ofReal_mul_I, mul_one,
          mul_one, Complex.norm_real]
      refine Integrable.of_bound (Measurable.aestronglyMeasurable ?_) (∑' q, ‖G q‖)
        (Filter.Eventually.of_forall fun ω => tsum_of_norm_bounded sG.hasSum (n1 ω))
      exact Measurable.tsum fun q => ((mE q).const_mul _).const_mul _
    have := integral_re (𝕜 := ℂ) hi
    simp only [RCLike.re_to_complex] at this
    rw [← this]
    refine integral_congr_ae (Filter.Eventually.of_forall fun ω => ?_)
    beta_reduce
    rw [Complex.re_ofReal_mul, Complex.exp_ofReal_mul_I_re]
  have := integral_re (𝕜 := ℂ) itsum
  simp only [RCLike.re_to_complex] at this
  simp only [mean, re1]
  rw [this]
  have h3 := congrArg Complex.re st2
  rw [Complex.ofReal_re, show (2 * π : ℂ)⁻¹ = (((2 * π)⁻¹ : ℝ) : ℂ) by push_cast; rfl,
    Complex.re_ofReal_mul] at h3
  exact h3

end rep

/-! ### Fourier coefficients of `e^{λ cos x}` -/

/-- Charge of a pair (number of positive, number of negative unit charges). -/
def chg2 (p : ℕ × ℕ) : ℤ := (p.1 : ℤ) - p.2

/-- Its weight. -/
noncomputable def wt (l : ℝ) (p : ℕ × ℕ) : ℝ :=
  (l / 2) ^ p.1 / (p.1).factorial * ((l / 2) ^ p.2 / (p.2).factorial)

/-- The coefficient of `e^{imx}` in `e^{l cos x}` (a modified Bessel function). -/
noncomputable def bes (l : ℝ) (m : ℤ) : ℝ := ∑' p : {p : ℕ × ℕ // chg2 p = m}, wt l p

lemma wt_nonneg {l : ℝ} (hl : 0 ≤ l) (p : ℕ × ℕ) : 0 ≤ wt l p := by unfold wt; positivity

lemma wt_summable (l : ℝ) : Summable fun p => ‖wt l p‖ := by
  have h := (Real.summable_pow_div_factorial (l / 2)).norm
  exact (h.mul_of_nonneg h (fun _ => norm_nonneg _) fun _ => norm_nonneg _).congr fun p => by
    rw [wt, norm_mul]

lemma bes_nonneg {l : ℝ} (hl : 0 ≤ l) (m : ℤ) : 0 ≤ bes l m := tsum_nonneg fun p => wt_nonneg hl p

lemma bes_neg (l : ℝ) (m : ℤ) : bes l (-m) = bes l m := by
  let e : {p : ℕ × ℕ // chg2 p = m} ≃ {p : ℕ × ℕ // chg2 p = -m} :=
    (Equiv.prodComm ℕ ℕ).subtypeEquiv fun p => by
      change (p.1 : ℤ) - p.2 = m ↔ (p.2 : ℤ) - p.1 = -m
      constructor <;> intro h <;> linarith
  rw [bes, ← e.tsum_eq]
  exact tsum_congr fun p => by change wt l (Prod.swap _) = _; unfold wt; exact mul_comm _ _

lemma bes_pos {l : ℝ} (hl : 0 < l) (m : ℤ) : 0 < bes l m := by
  have s : Summable fun p : {p : ℕ × ℕ // chg2 p = m} => wt l p :=
    (wt_summable l).of_norm.subtype _
  refine s.tsum_pos (fun p => wt_nonneg hl.le p) ⟨(m.toNat, (-m).toNat), by unfold chg2; simp⟩ ?_
  unfold wt; positivity

lemma bes_summable (l : ℝ) : Summable (bes l) := by
  have h := (Equiv.sigmaFiberEquiv chg2).summable_iff.2 (wt_summable l).of_norm
  exact h.sigma

/-- `e^{l cos x} = ∑_m bes l m e^{imx}`. -/
theorem bes_series (l x : ℝ) : ((exp (l * cos x) : ℝ) : ℂ) =
    ∑' m : ℤ, (bes l m : ℂ) * Complex.exp ((m * x : ℝ) * Complex.I) := by
  let z : ℕ × ℕ → ℂ := fun p => (wt l p : ℂ) * Complex.exp ((chg2 p * x : ℝ) * Complex.I)
  have nz : ∀ p, ‖z p‖ = ‖wt l p‖ := fun p => by
    simp only [z]; rw [norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, Complex.norm_real]
  have sz : Summable fun p => ‖z p‖ := (wt_summable l).congr fun p => (nz p).symm
  have h1 : ∑' p, z p = ((exp (l * cos x) : ℝ) : ℂ) := by
    have E : ∀ w : ℂ, ∑' n : ℕ, w ^ n / n.factorial = Complex.exp w := fun w => by
      rw [Complex.exp_eq_exp_ℂ]; exact (NormedSpace.expSeries_div_hasSum_exp w).tsum_eq
    have S1 : ∀ w : ℂ, Summable fun n : ℕ => ‖w ^ n / n.factorial‖ := fun w =>
      NormedSpace.norm_expSeries_div_summable w
    have e2 : ((exp (l * cos x) : ℝ) : ℂ) = Complex.exp (l / 2 * Complex.exp (x * Complex.I)) *
        Complex.exp (l / 2 * Complex.exp (-(x * Complex.I))) := by
      rw [← Complex.exp_add]; push_cast; rw [Complex.cos]; congr 1
      rw [neg_mul]; ring
    rw [e2, ← E (l / 2 * Complex.exp (x * Complex.I)), ← E (l / 2 * Complex.exp (-(x * Complex.I))),
      tsum_mul_tsum_of_summable_norm (S1 _) (S1 _)]
    refine tsum_congr fun p => ?_
    simp only [z, wt, chg2]
    rw [mul_pow, mul_pow, ← Complex.exp_nat_mul, ← Complex.exp_nat_mul]
    have : Complex.exp ((((p.1 : ℤ) - p.2 : ℤ) * x : ℝ) * Complex.I) =
        Complex.exp (p.1 * (x * Complex.I)) * Complex.exp (p.2 * -(x * Complex.I)) := by
      rw [← Complex.exp_add]; congr 1; push_cast; ring
    rw [this]; push_cast; ring
  rw [← h1, ← (Equiv.sigmaFiberEquiv chg2).tsum_eq z]
  have s2 : Summable fun c => z (Equiv.sigmaFiberEquiv chg2 c) :=
    (Equiv.sigmaFiberEquiv chg2).summable_iff.2 sz.of_norm
  rw [Summable.tsum_sigma s2]
  refine tsum_congr fun m => ?_
  rw [bes, Complex.ofReal_tsum, ← tsum_mul_right]
  refine tsum_congr fun p => ?_
  change (wt l p : ℂ) * Complex.exp ((chg2 p * x : ℝ) * Complex.I) = _
  rw [p.2]

end Schmid
