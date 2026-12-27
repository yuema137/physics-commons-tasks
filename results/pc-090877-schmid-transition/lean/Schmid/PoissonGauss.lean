import Schmid.ChargeSeries
import Mathlib.Analysis.SpecialFunctions.Gaussian.PoissonSummation
import Mathlib.Analysis.SpecialFunctions.Gaussian.FourierTransform
import Mathlib.Analysis.Matrix.PosDef

/-!
# Poisson summation for Gaussians in several dimensions

`poisson_gauss` : for a positive definite real matrix `H` there is `C > 0` such that for all real `c`
`∑_{p ∈ ℤ^J} e^{-(p+c)·H⁻¹(p+c)/2} = C ∑_{k ∈ ℤ^J} e^{-(2πk)·H(2πk)/2} e^{2πi k·c}`,
both sides absolutely convergent.  Proof: `H⁻¹ = AᵀA + τ`; the first part is a Gaussian average of
characters, the second factorises over `J` and Mathlib's one-dimensional formula applies; the remaining
Gaussian integral is done by completing the square and translation invariance.
-/

namespace Schmid

open MeasureTheory Finset Real Matrix

/-! ### One dimension -/

lemma summable_gauss_int {t : ℝ} (ht : 0 < t) (c : ℝ) : Summable fun p : ℤ => exp (-(t * (p + c) ^ 2)) := by
  have s : Summable fun p : ℤ => exp (-|(p:ℝ)|) := by
    rw [summable_int_iff_summable_nat_and_neg]
    constructor
    · exact Real.summable_exp_neg_nat.congr fun n => by simp
    · exact Real.summable_exp_neg_nat.congr fun n => by simp
  refine Summable.of_nonneg_of_le (fun _ => (exp_pos _).le) (fun p => ?_) (s.mul_left (exp (|c| + 1 / t)))
  rw [← exp_add, exp_le_exp]
  have h1 : |(p:ℝ)| ≤ |p + c| + |c| := by
    have := abs_sub (p + c : ℝ) c; simpa using this
  have h2 : |(p + c : ℝ)| ≤ t * (p + c) ^ 2 + 1 / t := by
    have e : 0 ≤ (t * |(p + c : ℝ)| - 1) ^ 2 / t := by positivity
    have e2 : (t * |(p + c : ℝ)| - 1) ^ 2 / t = t * (p + c) ^ 2 - 2 * |(p + c : ℝ)| + 1 / t := by
      rw [← sq_abs (p + c : ℝ)]; field_simp; ring
    have := abs_nonneg (p + c : ℝ); linarith
  linarith

/-- One-dimensional formula, with shift `c` and phase `x`. -/
lemma poisson_one {τ : ℝ} (hτ : 0 < τ) : ∃ r : ℝ, 0 < r ∧ ∀ c x : ℝ,
    ∑' p : ℤ, Complex.exp (((-(τ / 2 * (p + c) ^ 2) : ℝ) : ℂ) + ((p + c) * x : ℝ) * Complex.I) =
      r * ∑' k : ℤ, Complex.exp (((-((x - 2 * π * k) ^ 2 / (2 * τ)) : ℝ) : ℂ) + (2 * π * k * c : ℝ) * Complex.I) := by
  have pi0 := pi_pos
  have pc : (π : ℂ) ≠ 0 := by exact_mod_cast pi0.ne'
  have tc : (τ : ℂ) ≠ 0 := by exact_mod_cast hτ.ne'
  refine ⟨1 / (τ / (2 * π)) ^ (1 / 2 : ℝ), by positivity, fun c x => ?_⟩
  have h := Complex.tsum_exp_neg_quadratic (a := ((τ / (2 * π) : ℝ) : ℂ)) (by rw [Complex.ofReal_re]; positivity)
    ((-(τ * c) + x * Complex.I) / (2 * π))
  have e0 : ((1 / (τ / (2 * π)) ^ (1 / 2 : ℝ) : ℝ) : ℂ) = 1 / ((τ / (2 * π) : ℝ) : ℂ) ^ (1 / 2 : ℂ) := by
    rw [Complex.ofReal_div, Complex.ofReal_cpow (by positivity)]; push_cast; rfl
  have l1 : ∀ p : ℤ, Complex.exp (((-(τ / 2 * (p + c) ^ 2) : ℝ) : ℂ) + ((p + c) * x : ℝ) * Complex.I) =
      Complex.exp (-(τ / 2 * c ^ 2) + c * x * Complex.I) * Complex.exp (-π * ((τ / (2 * π) : ℝ) : ℂ) * p ^ 2 +
        2 * π * ((-(τ * c) + x * Complex.I) / (2 * π)) * p) := fun p => by
    rw [← Complex.exp_add]; congr 1; push_cast; field_simp; ring
  have l2 : ∀ k : ℤ, Complex.exp (((-((x - 2 * π * k) ^ 2 / (2 * τ)) : ℝ) : ℂ) + (2 * π * k * c : ℝ) * Complex.I) =
      Complex.exp (-(τ / 2 * c ^ 2) + c * x * Complex.I) * Complex.exp (-π / ((τ / (2 * π) : ℝ) : ℂ) *
        (k + Complex.I * ((-(τ * c) + x * Complex.I) / (2 * π))) ^ 2) := fun k => by
    rw [← Complex.exp_add]; congr 1; push_cast; field_simp
    have I2 := Complex.I_sq
    ring_nf
    simp only [I2, Complex.I_pow_three, Complex.I_pow_four]
    ring
  simp only [l1, l2]
  rw [tsum_mul_left, tsum_mul_left, h, e0]; ring

/-- Sums over shifted lattices are bounded uniformly in the shift. -/
lemma gauss_int_le {τ : ℝ} (hτ : 0 < τ) : ∃ B : ℝ, ∀ c : ℝ, ∑' p : ℤ, exp (-(τ / 2 * (p + c) ^ 2)) ≤ B := by
  obtain ⟨r, r0, h⟩ := poisson_one hτ
  have pi0 := pi_pos
  refine ⟨r * ∑' k : ℤ, exp (-((0 - 2 * π * k) ^ 2 / (2 * τ))), fun c => ?_⟩
  have s1 : Summable fun k : ℤ => exp (-((0 - 2 * π * k) ^ 2 / (2 * τ))) := by
    refine (summable_gauss_int (t := 2 * π ^ 2 / τ) (by positivity) 0).congr fun k => ?_
    congr 1; field_simp; ring
  have h0 := h c 0
  have e : ∑' p : ℤ, Complex.exp (((-(τ / 2 * (p + c) ^ 2) : ℝ) : ℂ) + ((p + c) * 0 : ℝ) * Complex.I) =
      ((∑' p : ℤ, exp (-(τ / 2 * (p + c) ^ 2)) : ℝ) : ℂ) := by
    rw [Complex.ofReal_tsum]; exact tsum_congr fun p => by simp
  rw [e] at h0
  have h1 := congrArg norm h0
  rw [Complex.norm_real, Real.norm_of_nonneg (tsum_nonneg fun _ => (exp_pos _).le), norm_mul, Complex.norm_real,
    Real.norm_of_nonneg r0.le] at h1
  rw [h1]
  refine mul_le_mul_of_nonneg_left (tsum_of_norm_bounded s1.hasSum fun k => ?_) r0.le
  rw [Complex.exp_add, norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, ← Complex.ofReal_exp, Complex.norm_real,
    Real.norm_of_nonneg (exp_pos _).le]

/-! ### Several dimensions -/

variable {J : Type} [Fintype J]

/-- The shifted lattice point. -/
def shv (p : J → ℤ) (c : J → ℝ) : J → ℝ := fun i => p i + c i

/-- A positive definite matrix is `AᵀA + τ` with `τ > 0`. -/
lemma posDef_split [DecidableEq J] {M : Matrix J J ℝ} (hM : M.PosDef) :
    ∃ (τ : ℝ) (A : Matrix J J ℝ), 0 < τ ∧ M = Aᵀ * A + τ • (1 : Matrix J J ℝ) := by
  have hl := hM.eigenvalues_pos
  obtain ⟨τ, t0, ht⟩ : ∃ τ > 0, ∀ i, τ ≤ hM.1.eigenvalues i := by
    rcases isEmpty_or_nonempty J with hJ | hJ
    · exact ⟨1, one_pos, fun i => (hJ.false i).elim⟩
    · obtain ⟨i, hi⟩ := Finite.exists_min hM.1.eigenvalues
      exact ⟨_, hl i, hi⟩
  have sp := hM.1.spectral_theorem
  set U : Matrix J J ℝ := (hM.1.eigenvectorUnitary : Matrix J J ℝ) with hU
  have uu : U * Uᵀ = 1 := by
    have := Unitary.mul_star_self_of_mem hM.1.eigenvectorUnitary.2
    rwa [star_eq_conjTranspose, conjTranspose_eq_transpose_of_trivial] at this
  refine ⟨τ, diagonal (fun i => √(hM.1.eigenvalues i - τ)) * Uᵀ, t0, ?_⟩
  have e1 : (diagonal (fun i => √(hM.1.eigenvalues i - τ)) * Uᵀ)ᵀ * (diagonal (fun i => √(hM.1.eigenvalues i - τ)) * Uᵀ) =
      U * diagonal (fun i => hM.1.eigenvalues i - τ) * Uᵀ := by
    rw [transpose_mul, transpose_transpose, diagonal_transpose, Matrix.mul_assoc, ← Matrix.mul_assoc (diagonal _),
      diagonal_mul_diagonal, Matrix.mul_assoc]
    congr 3
    funext i; exact mul_self_sqrt (by linarith [ht i])
  have e2 : diagonal (fun i => hM.1.eigenvalues i - τ) = diagonal hM.1.eigenvalues - τ • (1 : Matrix J J ℝ) := by
    ext i j
    by_cases h : i = j
    · subst h; simp
    · simp [h]
  rw [e1, e2, Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_one, uu, sub_add_cancel]
  conv_lhs => rw [sp]
  simp only [Unitary.conjStarAlgAut_apply]
  rfl

lemma quad_split [DecidableEq J] {M A : Matrix J J ℝ} {τ : ℝ} (h : M = Aᵀ * A + τ • (1 : Matrix J J ℝ)) (x : J → ℝ) :
    x ⬝ᵥ M *ᵥ x = (A *ᵥ x) ⬝ᵥ (A *ᵥ x) + τ * (x ⬝ᵥ x) := by
  rw [h, add_mulVec, dotProduct_add, ← mulVec_mulVec, dotProduct_mulVec, vecMul_transpose, smul_mulVec, one_mulVec,
    dotProduct_smul, smul_eq_mul]

/-- Gaussian sums over shifted lattices: summable, with a bound uniform in the shift. -/
lemma summable_quad [DecidableEq J] {M : Matrix J J ℝ} (hM : M.PosDef) : ∃ B : ℝ, ∀ c : J → ℝ,
    (Summable fun p : J → ℤ => exp (-(shv p c ⬝ᵥ M *ᵥ shv p c) / 2)) ∧
      ∑' p : J → ℤ, exp (-(shv p c ⬝ᵥ M *ᵥ shv p c) / 2) ≤ B := by
  obtain ⟨τ, A, t0, hA⟩ := posDef_split hM
  obtain ⟨B, hB⟩ := gauss_int_le t0
  have f : ∀ c : J → ℝ, (Summable fun p : J → ℤ => ∏ i, exp (-(τ / 2 * (p i + c i) ^ 2))) ∧
      ∑' p : J → ℤ, ∏ i, exp (-(τ / 2 * (p i + c i) ^ 2)) ≤ ∏ _i : J, B := fun c => by
    have := pi_series (fun (i : J) (p : ℤ) => exp (-(τ / 2 * (p + c i) ^ 2)))
      fun i => (summable_gauss_int (by positivity) (c i)).norm
    refine ⟨this.1.of_norm, ?_⟩
    rw [this.2]
    exact Finset.prod_le_prod (fun i _ => tsum_nonneg fun _ => (exp_pos _).le) fun i _ => hB (c i)
  have le : ∀ (c : J → ℝ) (p : J → ℤ), exp (-(shv p c ⬝ᵥ M *ᵥ shv p c) / 2) ≤ ∏ i, exp (-(τ / 2 * (p i + c i) ^ 2)) := by
    intro c p
    rw [← exp_sum, exp_le_exp, quad_split hA, sum_neg_distrib, ← mul_sum]
    have h1 : 0 ≤ (A *ᵥ shv p c) ⬝ᵥ (A *ᵥ shv p c) := by
      rw [dotProduct]; exact sum_nonneg fun i _ => mul_self_nonneg _
    have h2 : shv p c ⬝ᵥ shv p c = ∑ i, (p i + c i : ℝ) ^ 2 := by
      rw [dotProduct]; exact sum_congr rfl fun i _ => by unfold shv; ring
    rw [h2]; linarith
  refine ⟨∏ _i : J, B, fun c => ?_⟩
  have s := Summable.of_nonneg_of_le (fun _ => (exp_pos _).le) (le c) (f c).1
  exact ⟨s, (s.tsum_le_tsum (le c) (f c).1).trans (f c).2⟩

lemma prod_cexp (a b : J → ℝ) : ∏ i, Complex.exp (((a i : ℝ) : ℂ) + (b i : ℝ) * Complex.I) =
    ((exp (∑ i, a i) : ℝ) : ℂ) * Complex.exp ((∑ i, b i : ℝ) * Complex.I) := by
  rw [← Complex.exp_sum, Complex.ofReal_exp, ← Complex.exp_add, sum_add_distrib, ← sum_mul]
  push_cast; rfl

lemma gauss_char (a : J → ℝ) : ∫ g : J → ℝ, Complex.exp (((-(g ⬝ᵥ g) / 2 : ℝ) : ℂ) + (g ⬝ᵥ a : ℝ) * Complex.I) =
    (((2 * π) ^ (1 / 2 : ℝ)) ^ Fintype.card J : ℝ) * ((exp (-(a ⬝ᵥ a) / 2) : ℝ) : ℂ) := by
  have pi0 := pi_pos
  have e : ∀ g : J → ℝ, Complex.exp (((-(g ⬝ᵥ g) / 2 : ℝ) : ℂ) + (g ⬝ᵥ a : ℝ) * Complex.I) =
      ∏ i, (Complex.exp (Complex.I * a i * g i) * Complex.exp (-(1 / 2 : ℂ) * (g i : ℂ) ^ 2)) := fun g => by
    simp only [← Complex.exp_add]
    rw [← Complex.exp_sum]; congr 1
    simp only [dotProduct]; push_cast
    rw [sum_add_distrib, neg_div, sum_div, sum_mul, add_comm, ← sum_neg_distrib]
    congr 1 <;> exact sum_congr rfl fun i _ => by ring
  simp only [e]
  rw [integral_fintype_prod_volume_eq_prod fun (i : J) (x : ℝ) =>
    Complex.exp (Complex.I * a i * x) * Complex.exp (-(1 / 2 : ℂ) * (x : ℂ) ^ 2)]
  have one : ∀ i, ∫ x : ℝ, Complex.exp (Complex.I * a i * x) * Complex.exp (-(1 / 2 : ℂ) * (x : ℂ) ^ 2) =
      (((2 * π) ^ (1 / 2 : ℝ) : ℝ) : ℂ) * ((exp (-(a i * a i) / 2) : ℝ) : ℂ) := fun i => by
    rw [fourierIntegral_gaussian (by norm_num)]
    congr 1
    · rw [Complex.ofReal_cpow (by positivity)]; push_cast; congr 1; field_simp
    · push_cast; congr 1; ring
  simp only [one]
  rw [prod_mul_distrib, prod_const, card_univ, ← Complex.ofReal_prod, ← exp_sum, Complex.ofReal_pow]
  congr 3
  simp only [dotProduct]; rw [neg_div, sum_div, ← sum_neg_distrib]
  exact sum_congr rfl fun i _ => by ring

/-- Completing the square. -/
lemma complete_sq [DecidableEq J] {H A : Matrix J J ℝ} {τ : ℝ} (t0 : 0 < τ)
    (hA : (Aᵀ * A + τ • (1 : Matrix J J ℝ)) * H = 1) (y h : J → ℝ) :
    (h + A *ᵥ (H *ᵥ y)) ⬝ᵥ (h + A *ᵥ (H *ᵥ y)) +
      (Aᵀ *ᵥ (h + A *ᵥ (H *ᵥ y)) - y) ⬝ᵥ (Aᵀ *ᵥ (h + A *ᵥ (H *ᵥ y)) - y) / τ =
      y ⬝ᵥ H *ᵥ y + (h ⬝ᵥ h + (Aᵀ *ᵥ h) ⬝ᵥ (Aᵀ *ᵥ h) / τ) := by
  obtain ⟨z, hz⟩ : ∃ z, z = H *ᵥ y := ⟨_, rfl⟩
  have e1 : Aᵀ *ᵥ (A *ᵥ z) = y - τ • z := by
    have : (Aᵀ * A + τ • (1 : Matrix J J ℝ)) *ᵥ z = y := by rw [hz, mulVec_mulVec, hA, one_mulVec]
    rw [add_mulVec, smul_mulVec, one_mulVec, ← mulVec_mulVec] at this
    rw [← this]; abel
  rw [← hz]
  have e2 : Aᵀ *ᵥ (h + A *ᵥ z) - y = Aᵀ *ᵥ h - τ • z := by rw [mulVec_add, e1]; abel
  have e3 : ∀ u w : J → ℝ, u ⬝ᵥ (A *ᵥ w) = (Aᵀ *ᵥ u) ⬝ᵥ w := fun u w => by
    rw [dotProduct_mulVec, mulVec_transpose]
  have e4 : (A *ᵥ z) ⬝ᵥ (A *ᵥ z) = y ⬝ᵥ z - τ * (z ⬝ᵥ z) := by
    rw [e3, e1, sub_dotProduct, smul_dotProduct, smul_eq_mul]
  rw [e2]
  simp only [add_dotProduct, dotProduct_add, sub_dotProduct, dotProduct_sub, smul_dotProduct, dotProduct_smul,
    smul_eq_mul]
  rw [e4, dotProduct_comm (A *ᵥ z) h, e3 h z, dotProduct_comm z (Aᵀ *ᵥ h)]
  field_simp; ring

/-- **Poisson summation for Gaussians.** -/
theorem poisson_gauss [DecidableEq J] {H : Matrix J J ℝ} (hH : H.PosDef) : ∃ C : ℝ, 0 < C ∧ ∀ c : J → ℝ,
    ((∑' p : J → ℤ, exp (-(shv p c ⬝ᵥ H⁻¹ *ᵥ shv p c) / 2) : ℝ) : ℂ) = C * ∑' k : J → ℤ,
      ((exp (-((fun i => 2 * π * (k i : ℝ)) ⬝ᵥ H *ᵥ (fun i => 2 * π * (k i : ℝ))) / 2) : ℝ) : ℂ) *
        Complex.exp (((fun i => 2 * π * (k i : ℝ)) ⬝ᵥ c : ℝ) * Complex.I) := by
  have pi0 := pi_pos
  obtain ⟨τ, A, t0, hA⟩ := posDef_split hH.inv
  have hAH : (Aᵀ * A + τ • (1 : Matrix J J ℝ)) * H = 1 := by
    rw [← hA]; exact Matrix.nonsing_inv_mul _ ((Matrix.isUnit_iff_isUnit_det _).1 hH.isUnit)
  obtain ⟨r, r0, P1⟩ := poisson_one t0
  let n := Fintype.card J
  let w : ℝ := ((2 * π) ^ (1 / 2 : ℝ)) ^ n
  have w0 : 0 < w := by positivity
  let T : (J → ℝ) → ℝ := fun h => h ⬝ᵥ h + (Aᵀ *ᵥ h) ⬝ᵥ (Aᵀ *ᵥ h) / τ
  let y : (J → ℤ) → J → ℝ := fun k i => 2 * π * (k i : ℝ)
  let F : (J → ℝ) → (J → ℝ) → ℝ := fun y g => g ⬝ᵥ g + (Aᵀ *ᵥ g - y) ⬝ᵥ (Aᵀ *ᵥ g - y) / τ
  have nn : ∀ x : J → ℝ, 0 ≤ x ⬝ᵥ x := fun x => by rw [dotProduct]; exact sum_nonneg fun i _ => mul_self_nonneg _
  have cdot : ∀ {X : Type} [TopologicalSpace X] {f h : X → J → ℝ}, Continuous f → Continuous h →
      Continuous fun x => f x ⬝ᵥ h x := fun hf hh => hf.dotProduct hh
  have cA : Continuous fun g : J → ℝ => Aᵀ *ᵥ g := Continuous.matrix_mulVec continuous_const continuous_id
  -- the plain Gaussian is integrable
  have G0 : Integrable fun g : J → ℝ => exp (-(g ⬝ᵥ g) / 2) := by
    have := Integrable.fintype_prod (μ := fun _ : J => (volume : Measure ℝ)) (f := fun (_ : J) (x : ℝ) => exp (-(1 / 2) * x ^ 2))
      fun _ => integrable_exp_neg_mul_sq (by norm_num)
    refine this.congr (Filter.Eventually.of_forall fun g => ?_)
    beta_reduce
    rw [← exp_sum]; congr 1
    simp only [dotProduct]; rw [neg_div, sum_div, ← sum_neg_distrib]; exact sum_congr rfl fun i _ => by ring
  have TI : Integrable fun h : J → ℝ => exp (-T h / 2) := by
    refine G0.mono' (by fun_prop) (Filter.Eventually.of_forall fun g => ?_)
    rw [Real.norm_of_nonneg (exp_pos _).le, exp_le_exp]
    have : 0 ≤ (Aᵀ *ᵥ g) ⬝ᵥ (Aᵀ *ᵥ g) / τ := div_nonneg (nn _) t0.le
    simp only [T]; linarith
  let c1 : ℝ := ∫ h : J → ℝ, exp (-T h / 2)
  have c10 : 0 < c1 := integral_exp_pos TI
  have sq : ∀ z g : J → ℝ, F z (g + A *ᵥ (H *ᵥ z)) = z ⬝ᵥ H *ᵥ z + T g := fun z g => complete_sq t0 hAH z g
  have FI : ∀ z, Integrable (fun g => exp (-F z g / 2)) ∧ ∫ g, exp (-F z g / 2) = exp (-(z ⬝ᵥ H *ᵥ z) / 2) * c1 := by
    intro z
    have e : ∀ g, exp (-F z (g + A *ᵥ (H *ᵥ z)) / 2) = exp (-(z ⬝ᵥ H *ᵥ z) / 2) * exp (-T g / 2) := fun g => by
      rw [sq, ← exp_add]; congr 1; ring
    constructor
    · have := (TI.const_mul (exp (-(z ⬝ᵥ H *ᵥ z) / 2))).congr (Filter.Eventually.of_forall fun g => (e g).symm)
      have := this.comp_sub_right (A *ᵥ (H *ᵥ z))
      simpa only [sub_add_cancel] using this
    · rw [← integral_add_right_eq_self (fun g => exp (-F z g / 2)) (A *ᵥ (H *ᵥ z))]
      simp only [e]; rw [integral_const_mul]
  obtain ⟨B, hB⟩ := summable_quad hH
  have sH : Summable fun k : J → ℤ => exp (-(y k ⬝ᵥ H *ᵥ y k) / 2) := by
    have h4 : ((2 * π) ^ 2 • H).PosDef := hH.smul (by positivity)
    obtain ⟨_, h5⟩ := summable_quad h4
    refine (h5 0).1.congr fun k => ?_
    have : y k = (2 * π) • shv k 0 := by funext i; simp [y, shv]
    rw [this, mulVec_smul, smul_dotProduct, dotProduct_smul, smul_mulVec, dotProduct_smul]
    simp only [smul_eq_mul]; congr 1; ring
  refine ⟨w⁻¹ * (r ^ n * c1), by positivity, fun c => ?_⟩
  -- term of the charge sum as a Gaussian average
  let E : (J → ℤ) → (J → ℝ) → ℂ := fun p g => ((exp (-(τ * (shv p c ⬝ᵥ shv p c)) / 2) : ℝ) : ℂ) *
    Complex.exp (((-(g ⬝ᵥ g) / 2 : ℝ) : ℂ) + (g ⬝ᵥ (A *ᵥ shv p c) : ℝ) * Complex.I)
  have E1 : ∀ p, ∫ g, E p g = w * ((exp (-(shv p c ⬝ᵥ H⁻¹ *ᵥ shv p c) / 2) : ℝ) : ℂ) := fun p => by
    simp only [E]
    rw [integral_const_mul, gauss_char, quad_split hA, show (((2 * π) ^ (1 / 2 : ℝ)) ^ Fintype.card J : ℝ) = w from rfl]
    rw [show -((A *ᵥ shv p c) ⬝ᵥ (A *ᵥ shv p c) + τ * (shv p c ⬝ᵥ shv p c)) / 2 =
      -(τ * (shv p c ⬝ᵥ shv p c)) / 2 + -((A *ᵥ shv p c) ⬝ᵥ (A *ᵥ shv p c)) / 2 by ring, exp_add]
    push_cast; ring
  have En : ∀ p g, ‖E p g‖ = exp (-(τ * (shv p c ⬝ᵥ shv p c)) / 2) * exp (-(g ⬝ᵥ g) / 2) := fun p g => by
    simp only [E]
    rw [norm_mul, Complex.exp_add, norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, ← Complex.ofReal_exp,
      Complex.norm_real, Complex.norm_real, Real.norm_of_nonneg (exp_pos _).le, Real.norm_of_nonneg (exp_pos _).le]
  have cE : ∀ p, Continuous (E p) := fun p => by
    simp only [E]
    have := cdot (X := J → ℝ) continuous_id continuous_id
    have := cdot (X := J → ℝ) continuous_id (continuous_const (y := A *ᵥ shv p c))
    fun_prop
  have EI : ∀ p, Integrable (E p) := fun p => by
    refine (G0.const_mul (exp (-(τ * (shv p c ⬝ᵥ shv p c)) / 2))).mono' (cE p).aestronglyMeasurable
      (Filter.Eventually.of_forall fun g => (En p g).le)
  have prodform : ∀ p : J → ℤ, exp (-(τ * (shv p c ⬝ᵥ shv p c)) / 2) = ∏ i, exp (-(τ / 2 * (p i + c i) ^ 2)) := fun p => by
    rw [← exp_sum]; congr 1
    simp only [dotProduct, shv]; rw [neg_div, mul_sum, sum_div, ← sum_neg_distrib]
    exact sum_congr rfl fun i _ => by ring
  have sτ : Summable fun p : J → ℤ => exp (-(τ * (shv p c ⬝ᵥ shv p c)) / 2) := by
    simp only [prodform]
    exact (pi_series (fun (i : J) (p : ℤ) => exp (-(τ / 2 * (p + c i) ^ 2)))
      fun i => (summable_gauss_int (by positivity) (c i)).norm).1.of_norm
  have S1 := hasSum_integral_of_summable_integral_norm EI (by
    simp only [En, integral_const_mul]; exact sτ.mul_right _)
  -- pointwise Poisson summation
  let D : (J → ℤ) → (J → ℝ) → ℂ := fun k g => ((exp (-F (y k) g / 2) : ℝ) : ℂ) * Complex.exp ((y k ⬝ᵥ c : ℝ) * Complex.I)
  have pt : ∀ g, ∑' p, E p g = (r ^ n : ℝ) * ∑' k, D k g := by
    intro g
    let x : J → ℝ := Aᵀ *ᵥ g
    have gx : ∀ u : J → ℝ, g ⬝ᵥ (A *ᵥ u) = x ⬝ᵥ u := fun u => by simp only [x]; rw [dotProduct_mulVec, mulVec_transpose]
    have a1 := (pi_series (fun (i : J) (p : ℤ) => Complex.exp (((-(τ / 2 * (p + c i) ^ 2) : ℝ) : ℂ) + ((p + c i) * x i : ℝ) * Complex.I))
      fun i => (summable_gauss_int (half_pos t0) (c i)).congr fun p => by
        rw [Complex.exp_add, norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, ← Complex.ofReal_exp, Complex.norm_real,
          Real.norm_of_nonneg (exp_pos _).le]).2
    have a2 := (pi_series (fun (i : J) (k : ℤ) => Complex.exp (((-((x i - 2 * π * k) ^ 2 / (2 * τ)) : ℝ) : ℂ) + (2 * π * k * c i : ℝ) * Complex.I))
      fun i => (summable_gauss_int (t := 2 * π ^ 2 / τ) (by positivity) (-(x i) / (2 * π))).congr fun k => by
        rw [Complex.exp_add, norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, ← Complex.ofReal_exp, Complex.norm_real,
          Real.norm_of_nonneg (exp_pos _).le]
        congr 1; field_simp; ring).2
    have b1 : ∀ p : J → ℤ, E p g = ((exp (-(g ⬝ᵥ g) / 2) : ℝ) : ℂ) *
        ∏ i, Complex.exp (((-(τ / 2 * (p i + c i) ^ 2) : ℝ) : ℂ) + ((p i + c i) * x i : ℝ) * Complex.I) := fun p => by
      simp only [E]
      have h1 : x ⬝ᵥ shv p c = ∑ i, (p i + c i : ℝ) * x i := by
        simp only [dotProduct, shv]; exact sum_congr rfl fun i _ => mul_comm _ _
      rw [prod_cexp (fun i => -(τ / 2 * (p i + c i) ^ 2)) fun i => (p i + c i) * x i, gx, prodform, ← exp_sum, h1,
        Complex.exp_add, Complex.ofReal_exp (-(g ⬝ᵥ g) / 2)]
      ring
    have b2 : ∀ k : J → ℤ, D k g = ((exp (-(g ⬝ᵥ g) / 2) : ℝ) : ℂ) *
        ∏ i, Complex.exp (((-((x i - 2 * π * k i) ^ 2 / (2 * τ)) : ℝ) : ℂ) + (2 * π * k i * c i : ℝ) * Complex.I) := fun k => by
      simp only [D]
      have h1 : (Aᵀ *ᵥ g - y k) ⬝ᵥ (Aᵀ *ᵥ g - y k) = ∑ i, (x i - 2 * π * k i) ^ 2 := by
        simp only [dotProduct, Pi.sub_apply, x, y]; exact sum_congr rfl fun i _ => by ring
      have h2 : -F (y k) g / 2 = -(g ⬝ᵥ g) / 2 + ∑ i, -((x i - 2 * π * k i) ^ 2 / (2 * τ)) := by
        simp only [F]; rw [h1, sum_neg_distrib, ← sum_div]; field_simp; ring
      rw [prod_cexp (fun i => -((x i - 2 * π * k i) ^ 2 / (2 * τ))) fun i => 2 * π * k i * c i, h2, exp_add,
        Complex.ofReal_mul, mul_assoc]
      rfl
    simp only [b1, b2]
    rw [tsum_mul_left, tsum_mul_left, a1, a2, prod_congr rfl fun i _ => P1 (c i) (x i), prod_mul_distrib, prod_const, card_univ]
    push_cast; ring
  have Dn : ∀ k g, ‖D k g‖ = exp (-F (y k) g / 2) := fun k g => by
    simp only [D]; rw [norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, Complex.norm_real, Real.norm_of_nonneg (exp_pos _).le]
  have S2 := hasSum_integral_of_summable_integral_norm (F := D) (μ := volume)
    (fun k => by
      have : Integrable fun g => ((exp (-F (y k) g / 2) : ℝ) : ℂ) := (FI (y k)).1.ofReal
      exact this.mul_const _) (by
    simp only [Dn, (FI _).2]; exact sH.mul_right _)
  have D1 : ∀ k, ∫ g, D k g = ((exp (-(y k ⬝ᵥ H *ᵥ y k) / 2) : ℝ) : ℂ) * Complex.exp ((y k ⬝ᵥ c : ℝ) * Complex.I) * c1 := fun k => by
    simp only [D]
    rw [integral_mul_const, integral_complex_ofReal, (FI (y k)).2]; push_cast; ring
  have fin := S1.tsum_eq
  simp only [pt, E1] at fin
  rw [integral_const_mul, ← S2.tsum_eq, tsum_mul_left] at fin
  simp only [D1] at fin
  rw [tsum_mul_right] at fin
  have wc : (w : ℂ) ≠ 0 := by exact_mod_cast w0.ne'
  rw [Complex.ofReal_tsum]
  apply mul_left_cancel₀ wc
  rw [fin]
  change _ = (w : ℂ) * (((w⁻¹ * (r ^ n * c1) : ℝ) : ℂ) * ∑' k : J → ℤ, ((exp (-(y k ⬝ᵥ H *ᵥ y k) / 2) : ℝ) : ℂ) *
    Complex.exp ((y k ⬝ᵥ c : ℝ) * Complex.I))
  generalize ∑' k : J → ℤ, ((exp (-(y k ⬝ᵥ H *ᵥ y k) / 2) : ℝ) : ℂ) * Complex.exp ((y k ⬝ᵥ c : ℝ) * Complex.I) = Z
  push_cast; field_simp

end Schmid
