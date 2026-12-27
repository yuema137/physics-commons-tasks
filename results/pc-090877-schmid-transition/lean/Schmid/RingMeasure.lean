import Schmid.ChargeSeries
import Schmid.LimitState
import Mathlib.Analysis.SpecialFunctions.Gaussian.PoissonSummation
import Mathlib.Analysis.InnerProductSpace.Positive

/-!
# The path measure of a Villain ring

`ring_measure` : for a covariance `B` on neutral vectors there is a probability measure on `S → ℝ`
with `E e^{i v·X} = ⟨cos v·X⟩` (the charge sum) for every test of integer charge, and
`E e^{b·X} ≤ e^{B(b,b)/2}` for neutral `b`.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory ProbabilityTheory

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

/-! ### The Villain function is positive -/

/-- `∑_m e^{-am²} e^{imx}`, written in the dual (Poisson) form. -/
noncomputable def vil (a x : ℝ) : ℝ :=
  (∑' m : ℤ, ((villain a m : ℝ) : ℂ) * Complex.exp ((m * x : ℝ) * Complex.I)).re

lemma vil_series {a : ℝ} (ha : 0 < a) (x : ℝ) : 0 ≤ vil a x ∧
    ((vil a x : ℝ) : ℂ) = ∑' m : ℤ, ((villain a m : ℝ) : ℂ) * Complex.exp ((m * x : ℝ) * Complex.I) := by
  have pi0 := Real.pi_pos
  have h := Complex.tsum_exp_neg_quadratic (a := ((a / Real.pi : ℝ) : ℂ))
    (by rw [Complex.ofReal_re]; positivity) (Complex.I * ((x / (2 * Real.pi) : ℝ) : ℂ))
  have hp : (Real.pi : ℂ) ≠ 0 := by exact_mod_cast pi0.ne'
  have e1 : ∀ m : ℤ, Complex.exp (-Real.pi * ((a / Real.pi : ℝ) : ℂ) * m ^ 2 +
      2 * Real.pi * (Complex.I * ((x / (2 * Real.pi) : ℝ) : ℂ)) * m) =
      ((villain a m : ℝ) : ℂ) * Complex.exp ((m * x : ℝ) * Complex.I) := fun m => by
    unfold villain; rw [Complex.ofReal_exp, ← Complex.exp_add]; congr 1; push_cast; field_simp
  obtain ⟨r, hr⟩ : ∃ r : ℤ → ℝ, r = fun n : ℤ =>
    Real.exp (-Real.pi / (a / Real.pi) * ((n:ℝ) - x / (2 * Real.pi)) ^ 2) := ⟨_, rfl⟩
  have e2 : ∀ n : ℤ, Complex.exp (-Real.pi / ((a / Real.pi : ℝ) : ℂ) *
      (n + Complex.I * (Complex.I * ((x / (2 * Real.pi) : ℝ) : ℂ))) ^ 2) = ((r n : ℝ) : ℂ) := fun n => by
    rw [hr]; beta_reduce; rw [Complex.ofReal_exp]; congr 1
    rw [← mul_assoc, Complex.I_mul_I]; push_cast; ring
  have e3 : (1:ℂ) / ((a / Real.pi : ℝ) : ℂ) ^ (1 / 2 : ℂ) = (((1:ℝ) / (a / Real.pi) ^ (1 / 2 : ℝ) : ℝ) : ℂ) := by
    rw [show (1 / 2 : ℂ) = ((1 / 2 : ℝ) : ℂ) by push_cast; rfl, ← Complex.ofReal_cpow (by positivity)]
    exact (Complex.ofReal_div 1 _).symm
  simp only [e1, e2] at h
  rw [e3, ← Complex.ofReal_tsum, ← Complex.ofReal_mul] at h
  have hv : vil a x = 1 / (a / Real.pi) ^ (1 / 2 : ℝ) * ∑' n, r n := by
    unfold vil; rw [h, Complex.ofReal_re]
  refine ⟨?_, by rw [hv, h]⟩
  rw [hv]
  exact mul_nonneg (by positivity) (tsum_nonneg fun n => by rw [hr]; positivity)

lemma vil_continuous {a : ℝ} (ha : 0 < a) : Continuous (vil a) := by
  unfold vil
  refine Complex.continuous_re.comp (continuous_tsum (fun m => by fun_prop)
    (villain_summable ha).norm fun m x => ?_)
  rw [norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, Complex.norm_real]

/-! ### A square root of the covariance -/

lemma exists_root {S : Type*} [Fintype S] [DecidableEq S] [Nonempty S]
    (B : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ) (sB : ∀ u w, B u w = B w u)
    (hB : ∀ u ∈ neut S, 0 ≤ B u u) :
    ∃ (m : ℕ) (c : S → Fin m → ℝ), ∀ u ∈ neut S, ∀ w ∈ neut S,
      B u w = ∑ p, (∑ i, u i * c i p) * ∑ i, w i * c i p := by
  classical
  have n0 : (Fintype.card S : ℝ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  obtain ⟨ν, hν⟩ : ∃ ν : S → S → ℝ, ν = fun i => Pi.single i 1 - fun _ => (Fintype.card S : ℝ)⁻¹ := ⟨_, rfl⟩
  have νn : ∀ i, ν i ∈ neut S := fun i => by
    change ∑ j, ν i j = 0
    rw [hν]; simp [Finset.sum_sub_distrib, n0]
  have P : PSD fun i j => B (ν i) (ν j) := PSD.of_sum_nonneg (fun i j => sB _ _) fun n φ c => by
    have := hB (∑ i, c i • ν (φ i)) ((neut S).sum_mem fun i _ => (neut S).smul_mem _ (νn _))
    refine this.trans_eq ?_
    simp only [map_sum, map_smul, LinearMap.sum_apply, LinearMap.smul_apply, smul_eq_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  obtain ⟨m, c, hc⟩ := Matrix.posSemidef_iff_eq_sum_vecMulVec.1 (P.sample (κ := S) id)
  have hc' : ∀ i j, B (ν i) (ν j) = ∑ p, c p i * c p j := fun i j => by
    have := congrFun (congrFun hc i) j
    simpa [Matrix.sum_apply, Matrix.vecMulVec_apply] using this
  have rep : ∀ u ∈ neut S, u = ∑ i, u i • ν i := fun u hu => by
    have hu' : ∑ i, u i = 0 := hu
    funext j
    rw [Finset.sum_apply, hν]
    simp only [Pi.smul_apply, Pi.sub_apply, smul_eq_mul, mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, hu']
    simp [Pi.single_apply]
  refine ⟨m, fun i p => c p i, fun u hu w hw => ?_⟩
  have L : B u w = ∑ i, ∑ j, u i * w j * B (ν i) (ν j) := by
    conv_lhs => rw [rep u hu, rep w hw]
    simp only [map_sum, map_smul, LinearMap.sum_apply, LinearMap.smul_apply, smul_eq_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  have R : ∀ p, (∑ i, u i * c p i) * ∑ i, w i * c p i = ∑ i, ∑ j, u i * w j * (c p i * c p j) := fun p => by
    rw [Finset.sum_mul_sum]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  beta_reduce
  rw [L]; simp only [R]
  rw [Finset.sum_comm (s := (univ : Finset (Fin m)))]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun j _ => by rw [hc', Finset.mul_sum]

/-! ### One charge configuration -/

lemma gauss_cexp (z : ℂ) : ∫ x : ℝ, Complex.exp (z * x) ∂(gaussianReal 0 1) = Complex.exp (z ^ 2 / 2) := by
  have := complexMGF_id_gaussianReal (μ := 0) (v := 1) z
  simp only [complexMGF, id] at this
  rw [this]; simp

lemma gauss_cexp_int (z : ℂ) : Integrable (fun x : ℝ => Complex.exp (z * x)) (gaussianReal 0 1) := by
  by_contra h
  have := gauss_cexp z
  rw [integral_undef h] at this
  exact Complex.exp_ne_zero _ this.symm

section
variable {S κ : Type*} [Fintype S] [DecidableEq S] [Fintype κ]

/-- The reference measure: a uniform angle and independent standard Gaussians. -/
noncomputable def ref (κ : Type*) [Fintype κ] : Measure (ℝ × (κ → ℝ)) :=
  ((volume.restrict (Set.Icc 0 (2 * Real.pi))) : Measure ℝ).prod (Measure.pi fun _ : κ => gaussianReal 0 1)

/-- The path. -/
def path (c : S → κ → ℝ) (ω : ℝ × (κ → ℝ)) (i : S) : ℝ := ω.1 + ∑ p, c i p * ω.2 p

lemma ref_exp (n : ℤ) (z : κ → ℂ) :
    Integrable (fun ω : ℝ × (κ → ℝ) => Complex.exp ((n * ω.1 : ℝ) * Complex.I) *
      ∏ p, Complex.exp (z p * ω.2 p)) (ref κ) ∧
    ∫ ω : ℝ × (κ → ℝ), Complex.exp ((n * ω.1 : ℝ) * Complex.I) * ∏ p, Complex.exp (z p * ω.2 p) ∂(ref κ) =
      2 * Real.pi * if n = 0 then Complex.exp ((∑ p, z p ^ 2) / 2) else 0 := by
  have fin : IsFiniteMeasure ((volume : Measure ℝ).restrict (Set.Icc 0 (2 * Real.pi))) := ⟨by
    rw [Measure.restrict_apply_univ, Real.volume_Icc]; exact ENNReal.ofReal_lt_top⟩
  constructor
  · refine Integrable.mul_prod (f := fun θ : ℝ => Complex.exp ((n * θ : ℝ) * Complex.I))
      (g := fun x : κ → ℝ => ∏ p, Complex.exp (z p * x p)) ?_ ?_
    · exact Integrable.of_bound (by fun_prop) 1 (Filter.Eventually.of_forall fun θ =>
        (Complex.norm_exp_ofReal_mul_I _).le)
    · exact Integrable.fintype_prod (f := fun p (x : ℝ) => Complex.exp (z p * x)) fun p => gauss_cexp_int _
  · unfold ref
    rw [integral_prod_mul (fun θ : ℝ => Complex.exp ((n * θ : ℝ) * Complex.I))
      fun x : κ → ℝ => ∏ p, Complex.exp (z p * x p),
      integral_fintype_prod_eq_prod (fun p (x : ℝ) => Complex.exp (z p * x))]
    simp only [gauss_cexp]
    have h := char_mean n
    have hp : (2 * Real.pi : ℂ) ≠ 0 := by
      have := Real.pi_pos.ne'; simp [this]
    rw [inv_mul_eq_iff_eq_mul₀ hp] at h
    rw [h, ← Complex.exp_sum, Finset.sum_div]
    split_ifs <;> simp

/-! ### The measure -/

/-- The exponent `(b + iv)·X`. -/
noncomputable def expo (b v x : S → ℝ) : ℂ := Complex.exp (((∑ i, b i * x i : ℝ) : ℂ) + ((∑ i, v i * x i : ℝ) : ℂ) * Complex.I)

lemma path_expo (c : S → κ → ℝ) {b v : S → ℝ} {n : ℤ} (hb : ∑ i, b i = 0) (hv : ∑ i, v i = n) (q : S → ℤ)
    (ω : ℝ × (κ → ℝ)) :
    (∏ i, Complex.exp ((q i * path c ω i : ℝ) * Complex.I)) * expo b v (path c ω) =
      Complex.exp (((∑ i, q i + n : ℤ) * ω.1 : ℝ) * Complex.I) *
        ∏ p, Complex.exp ((((∑ i, b i * c i p : ℝ) : ℂ) + ((∑ i, (q i + v i) * c i p : ℝ) : ℂ) * Complex.I) * ω.2 p) := by
  have e : ∀ u : S → ℝ, ∑ i, u i * path c ω i = (∑ i, u i) * ω.1 + ∑ p, (∑ i, u i * c i p) * ω.2 p := fun u => by
    unfold path
    simp only [mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, Finset.mul_sum]
    congr 1
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun p _ => ?_
    rw [Finset.sum_mul]; exact Finset.sum_congr rfl fun i _ => by ring
  rw [← Complex.exp_sum, ← Complex.exp_sum, expo, ← Complex.exp_add, ← Complex.exp_add]
  congr 1
  rw [← Finset.sum_mul, ← Complex.ofReal_sum, e, e, e, hb, hv]
  simp only [add_mul, Finset.sum_add_distrib]
  have h3 : ∀ u : S → ℝ, ∑ p, ((∑ i, u i * c i p : ℝ) : ℂ) * Complex.I * (ω.2 p : ℂ) =
      ((∑ p, (∑ i, u i * c i p) * ω.2 p : ℝ) : ℂ) * Complex.I := fun u => by
    rw [Complex.ofReal_sum, Finset.sum_mul]; exact Finset.sum_congr rfl fun p _ => by push_cast; ring
  have h4 : ∑ p, ((∑ i, b i * c i p : ℝ) : ℂ) * (ω.2 p : ℂ) = ((∑ p, (∑ i, b i * c i p) * ω.2 p : ℝ) : ℂ) := by
    rw [Complex.ofReal_sum]; exact Finset.sum_congr rfl fun p _ => by push_cast; ring
  have h5 := h3 (fun i => (q i : ℝ) + v i)
  simp only [add_mul, Finset.sum_add_distrib] at h5
  rw [h4, h5]
  push_cast
  ring

lemma square_split (β U : κ → ℝ) : (∑ p, ((β p : ℂ) + (U p : ℂ) * Complex.I) ^ 2) / 2 =
    (((∑ p, β p * β p) / 2 - (∑ p, U p * U p) / 2 : ℝ) : ℂ) + ((∑ p, β p * U p : ℝ) : ℂ) * Complex.I := by
  push_cast
  simp only [Finset.sum_div, Finset.sum_mul, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun p _ => ?_
  linear_combination (U p:ℂ) ^ 2 / 2 * Complex.I_sq

variable [Nonempty S] {B : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ}

/-- The value of one configuration. -/
noncomputable def cval (B : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ) (b u : S → ℝ) : ℂ :=
  open Classical in if u ∈ neut S then
    Complex.exp (((B b b / 2 - B u u / 2 : ℝ) : ℂ) + ((B b u : ℝ) : ℂ) * Complex.I) else 0

lemma cval_norm (b u : S → ℝ) : ‖cval B b u‖ = Real.exp (B b b / 2) * boltz (neut S) B u := by
  unfold cval boltz
  split_ifs
  · rw [Complex.norm_exp, ← Real.exp_add]; congr 1; simp; ring
  · simp

lemma path_int {a : ℝ} (ha : 0 < a) {c : S → κ → ℝ}
    (hc : ∀ u ∈ neut S, ∀ w ∈ neut S, B u w = ∑ p, (∑ i, u i * c i p) * ∑ i, w i * c i p)
    {b v : S → ℝ} {n : ℤ} (hb : ∑ i, b i = 0) (hv : ∑ i, v i = n) :
    Integrable (fun ω => ((∏ i, vil a (path c ω i) : ℝ) : ℂ) * expo b v (path c ω)) (ref κ) ∧
    ∫ ω, ((∏ i, vil a (path c ω i) : ℝ) : ℂ) * expo b v (path c ω) ∂(ref κ) =
      2 * Real.pi * ∑' q : S → ℤ, ((∏ i, villain a (q i) : ℝ) : ℂ) * cval B b (push id q + v) := by
  have sP := summable_prod_sites (S := S) (f := fun _ => villain a) (fun _ m => (villain_pos a m).le)
    fun _ => villain_summable ha
  obtain ⟨T, hT⟩ : ∃ T : (S → ℤ) → (ℝ × (κ → ℝ)) → ℂ, T = fun q ω => ((∏ i, villain a (q i) : ℝ) : ℂ) *
      (Complex.exp (((∑ i, q i + n : ℤ) * ω.1 : ℝ) * Complex.I) *
        ∏ p, Complex.exp ((((∑ i, b i * c i p : ℝ) : ℂ) + ((∑ i, (q i + v i) * c i p : ℝ) : ℂ) * Complex.I) * ω.2 p)) :=
    ⟨_, rfl⟩
  have exS : ∀ ω, HasSum (fun q => T q ω) (((∏ i, vil a (path c ω i) : ℝ) : ℂ) * expo b v (path c ω)) := fun ω => by
    have h1 := pi_series (fun (i : S) (m : ℤ) => ((villain a m : ℝ) : ℂ) *
      Complex.exp ((m * path c ω i : ℝ) * Complex.I)) fun i => by
        simpa only [norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, Complex.norm_real] using
          (villain_summable ha).norm
    have h2 := (h1.1.of_norm.hasSum).mul_right (expo b v (path c ω))
    rw [h1.2] at h2
    simp only [← (vil_series ha _).2] at h2
    rw [← Complex.ofReal_prod] at h2
    refine h2.congr_fun fun q => ?_
    rw [hT]; beta_reduce
    rw [← path_expo c hb hv, Finset.prod_mul_distrib, Complex.ofReal_prod]; ring
  have R := fun q : S → ℤ => ref_exp (κ := κ) (∑ i, q i + n)
    fun p => ((∑ i, b i * c i p : ℝ) : ℂ) + ((∑ i, (q i + v i) * c i p : ℝ) : ℂ) * Complex.I
  have R0 := ref_exp (κ := κ) 0 fun p => ((∑ i, b i * c i p : ℝ) : ℂ)
  have hn : ∀ q ω, ‖T q ω‖ = (∏ i, villain a (q i)) * ‖∏ p, Complex.exp (((∑ i, b i * c i p : ℝ) : ℂ) * ω.2 p)‖ := by
    intro q ω
    rw [hT]; beta_reduce
    rw [norm_mul, norm_mul, Complex.norm_exp_ofReal_mul_I, one_mul, Complex.norm_real, Real.norm_eq_abs,
      abs_of_nonneg (Finset.prod_nonneg fun x _ => (villain_pos _ _).le), norm_prod, norm_prod]
    congr 1
    refine Finset.prod_congr rfl fun p _ => ?_
    rw [Complex.norm_exp, Complex.norm_exp]; congr 1; simp
  have iT : ∀ q, Integrable (T q) (ref κ) := fun q => by rw [hT]; exact (R q).1.const_mul _
  have i0 : Integrable (fun ω : ℝ × (κ → ℝ) => ‖∏ p, Complex.exp (((∑ i, b i * c i p : ℝ) : ℂ) * ω.2 p)‖) (ref κ) := by
    have := R0.1.norm
    simpa using this
  have sN : Summable fun q => ∫ ω, ‖T q ω‖ ∂(ref κ) := by
    simp only [hn, integral_const_mul]; exact sP.mul_right _
  have h := hasSum_integral_of_summable_integral_norm iT sN
  have e1 : ∀ ω, ∑' q, T q ω = ((∏ i, vil a (path c ω i) : ℝ) : ℂ) * expo b v (path c ω) := fun ω => (exS ω).tsum_eq
  simp only [e1] at h
  constructor
  · refine Integrable.mono' (i0.const_mul (∑' q : S → ℤ, ∏ i, villain a (q i))) ?_ (Filter.Eventually.of_forall fun ω => ?_)
    · have m1 : ∀ i, Continuous fun ω : ℝ × (κ → ℝ) => path c ω i := fun i => by unfold path; fun_prop
      have : Continuous fun ω => ((∏ i, vil a (path c ω i) : ℝ) : ℂ) * expo b v (path c ω) := by
        refine (Complex.continuous_ofReal.comp (continuous_finsetProd _ fun i _ =>
          (vil_continuous ha).comp (m1 i))).mul ?_
        unfold expo; fun_prop
      exact this.aestronglyMeasurable
    · rw [← e1 ω, ← tsum_mul_right]
      refine tsum_of_norm_bounded (sP.mul_right _).hasSum fun q => (hn q ω).le
  · rw [← h.tsum_eq, ← tsum_mul_left]
    refine tsum_congr fun q => ?_
    rw [hT]; beta_reduce
    rw [integral_const_mul, (R q).2]
    have hs : push id q + v ∈ neut S ↔ ∑ i, q i + n = 0 := by
      change ∑ i, (push id q + v) i = 0 ↔ _
      have : ∑ i, (push id q + v) i = ((∑ i, q i + n : ℤ) : ℝ) := by
        simp [push, Finset.sum_add_distrib, hv]
      rw [this]; exact_mod_cast Iff.rfl
    unfold cval
    by_cases h0 : ∑ i, q i + n = 0
    · have hm := hs.2 h0
      rw [ite_eq_left h0, ite_eq_left hm, hc _ hb _ hb, hc _ hm _ hm, hc _ hb _ hm]
      have e2 : ∀ p, ∑ i, (push id q + v) i * c i p = ∑ i, (q i + v i) * c i p := fun p =>
        Finset.sum_congr rfl fun i _ => by simp [push]
      simp only [e2]
      rw [mul_left_comm]; congr 3
      exact square_split _ _
    · rw [ite_eq_right h0, ite_eq_right (hs.not.2 h0)]; simp

/-- **The path measure of a Villain model with covariance `B`.** -/
theorem ring_measure (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ neut S, 0 ≤ B u u) {a : ℝ} (ha : 0 < a) :
    ∃ μ : Measure (S → ℝ), IsProbabilityMeasure μ ∧
      (∀ (v : S → ℝ) (n : ℤ), ∑ i, v i = n → ∫ x, expo 0 v x ∂μ =
        ((avg (neut S) B (push id) (fun _ => villain a) v : ℝ) : ℂ)) ∧
      ∀ b : S → ℝ, ∑ i, b i = 0 → Integrable (fun x => Real.exp (∑ i, b i * x i)) μ ∧
        ∫ x, Real.exp (∑ i, b i * x i) ∂μ ≤ Real.exp (B b b / 2) := by
  obtain ⟨m, c, hc⟩ := exists_root B sB hB
  have pi0 := Real.pi_pos
  have sP := summable_prod_sites (S := S) (f := fun _ => villain a) (fun _ m => (villain_pos a m).le)
    fun _ => villain_summable ha
  obtain ⟨Z, hZ⟩ : ∃ Z, Z = 2 * Real.pi * gas (neut S) B (push id) (fun _ : S => villain a) 0 := ⟨_, rfl⟩
  have gp := gas_pos hB (push id) (fun (_ : S) m => (villain_pos a m).le) (fun _ => villain_pos a 0) sP
  have Zp : 0 < Z := by rw [hZ]; positivity
  obtain ⟨D, hD⟩ : ∃ D : ℝ × (Fin m → ℝ) → ℝ, D = fun ω => (∏ i, vil a (path c ω i)) / Z := ⟨_, rfl⟩
  have m1 : ∀ i, Continuous fun ω : ℝ × (Fin m → ℝ) => path c ω i := fun i => by unfold path; fun_prop
  have mD : Continuous D := by
    rw [hD]; exact (continuous_finsetProd _ fun i _ => (vil_continuous ha).comp (m1 i)).div_const _
  have D0 : ∀ ω, 0 ≤ D ω := fun ω => by
    rw [hD]; exact div_nonneg (Finset.prod_nonneg fun i _ => (vil_series ha _).1) Zp.le
  have mX : Measurable (path c) := (continuous_pi m1).measurable
  have mE : ∀ b v : S → ℝ, Continuous (expo b v) := fun b v => by unfold expo; fun_prop
  obtain ⟨μ, hμ⟩ : ∃ μ, μ = ((ref (Fin m)).withDensity fun ω => ENNReal.ofReal (D ω)).map (path c) := ⟨_, rfl⟩
  have key : ∀ (b v : S → ℝ) (n : ℤ), ∑ i, b i = 0 → ∑ i, v i = n → Integrable (expo b v) μ ∧
      ∫ x, expo b v x ∂μ = (∑' q : S → ℤ, ((∏ i, villain a (q i) : ℝ) : ℂ) * cval B b (push id q + v)) /
        ((gas (neut S) B (push id) (fun _ : S => villain a) 0 : ℝ) : ℂ) := by
    intro b v n hb hv
    obtain ⟨P1, P2⟩ := path_int ha hc hb hv
    have eD : ∀ ω, (ENNReal.ofReal (D ω)).toReal • expo b v (path c ω) =
        ((Z:ℂ)⁻¹) * (((∏ i, vil a (path c ω i) : ℝ) : ℂ) * expo b v (path c ω)) := fun ω => by
      rw [ENNReal.toReal_ofReal (D0 ω), hD, Complex.real_smul]; push_cast; ring
    constructor
    · rw [hμ, integrable_map_measure (mE b v).aestronglyMeasurable mX.aemeasurable,
        integrable_withDensity_iff_integrable_smul' (by fun_prop) (Filter.Eventually.of_forall fun _ => ENNReal.ofReal_lt_top)]
      simp only [Function.comp, eD]
      exact P1.const_mul _
    · rw [hμ, integral_map mX.aemeasurable (mE b v).aestronglyMeasurable,
        integral_withDensity_eq_integral_toReal_smul (by fun_prop) (Filter.Eventually.of_forall fun _ => ENNReal.ofReal_lt_top)]
      simp only [eD, integral_const_mul, P2]
      rw [hZ]
      have : (Real.pi : ℂ) ≠ 0 := by exact_mod_cast pi0.ne'
      have : ((gas (neut S) B (push id) (fun _ : S => villain a) 0 : ℝ) : ℂ) ≠ 0 := by exact_mod_cast gp.ne'
      push_cast; field_simp
  have c0 : ∀ u, cval B 0 u = ((boltz (neut S) B u : ℝ) : ℂ) := fun u => by
    unfold cval boltz
    split_ifs
    · rw [Complex.ofReal_exp]; congr 1; simp; ring
    · simp
  have k0 : ∀ (v : S → ℝ) (n : ℤ), ∑ i, v i = n → ∫ x, expo 0 v x ∂μ =
      ((avg (neut S) B (push id) (fun _ => villain a) v : ℝ) : ℂ) := fun v n hv => by
    rw [(key 0 v n (by simp) hv).2]
    simp only [c0, ← Complex.ofReal_mul]
    rw [← Complex.ofReal_tsum, ← Complex.ofReal_div]; rfl
  have fin : IsFiniteMeasure μ := by
    have h := (key 0 0 0 (by simp) (by simp)).1
    have e : expo (0 : S → ℝ) 0 = fun _ => 1 := by funext x; simp [expo]
    rw [e, integrable_const_iff] at h
    exact h.resolve_left one_ne_zero
  have prob : IsProbabilityMeasure μ := by
    have h := k0 0 0 (by simp)
    have e : expo (0 : S → ℝ) 0 = fun _ => 1 := by funext x; simp [expo]
    rw [e, integral_const, avg_zero hB (push id) (fun _ m => (villain_pos a m).le) (fun _ => villain_pos a 0)
      (fun _ => villain_even a) (fun _ => villain_summable ha)] at h
    have h2 : μ.real Set.univ = 1 := by simpa using h
    exact ⟨by rw [← ENNReal.toReal_eq_one_iff]; exact h2⟩
  refine ⟨μ, prob, k0, fun b hb => ?_⟩
  obtain ⟨k1, k2⟩ := key b 0 0 hb (by simp)
  have eb : ∀ x : S → ℝ, expo b 0 x = ((Real.exp (∑ i, b i * x i) : ℝ) : ℂ) := fun x => by
    unfold expo; rw [Complex.ofReal_exp]; simp
  rw [funext eb] at k1
  simp only [eb] at k2
  have k1' : Integrable (fun x : S → ℝ => Real.exp (∑ i, b i * x i)) μ := by
    have := k1.re
    simpa only [RCLike.re_to_complex, Complex.ofReal_re] using this
  refine ⟨k1', ?_⟩
  rw [integral_complex_ofReal] at k2
  have k3 := congrArg norm k2
  rw [Complex.norm_real, norm_div, Complex.norm_real, Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos gp] at k3
  refine (le_abs_self _).trans ?_
  rw [k3, div_le_iff₀ gp]
  unfold gas
  rw [← tsum_mul_left]
  refine tsum_of_norm_bounded (((summable_gas hB (push id) sP 0).of_norm.mul_left _).hasSum) fun q => ?_
  rw [norm_mul, cval_norm, Complex.norm_real, Real.norm_eq_abs,
    abs_of_nonneg (Finset.prod_nonneg fun x _ => (villain_pos _ _).le)]
  exact le_of_eq (by ring)

end

end Schmid.Scale
