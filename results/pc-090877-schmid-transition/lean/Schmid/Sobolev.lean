import Schmid.DiscRing
import Schmid.Sanity

/-!
# The kernel of `1/(1+w²)` on cells (item B2, the term `E_L`)

`h1_form` : for charges at times `T_j` in disjoint cells of lengths between `a₁` and `a₂`,
`(2/L) ∑_k |û_k|²/(1+w_k²) ≤ (4/a₁ + 6a₂) ∑_i |u_i|_*²`.  This is the energy argument of the paper: with
`φ = E_L * u` (finitely many modes) the left side is both `u(φ)` and `∫ (φ² + φ'²)`.
-/

namespace Schmid.Disc

open Finset Real Kernel MeasureTheory Junction

/-! ### One cell -/

section cell
variable {φ ψ : ℝ → ℝ} {p l : ℝ} {ι : Type*} [DecidableEq ι]

omit [DecidableEq ι] in
lemma cell_cs (hψ : Continuous ψ) (hd : ∀ t, HasDerivAt φ (ψ t) t) (S : Finset ι) (T u : ι → ℝ)
    (hT : ∀ j ∈ S, p ≤ T j ∧ T j ≤ p + l) :
    (∑ j ∈ S, u j * (φ (T j) - φ p)) ^ 2 ≤ form S T u p * ∫ t in Set.Ioc p (p + l), ψ t ^ 2 := by
  set μ := volume.restrict (Set.Ioc p (p + l)) with hμ
  set χ : ι → ℝ → ℝ := fun j => (Set.Ioc p (T j)).indicator 1 with hχ
  have iψ : Integrable ψ μ := (hψ.integrableOn_Icc).mono_set Set.Ioc_subset_Icc_self
  have iψ2 : Integrable (fun t => ψ t ^ 2) μ := ((hψ.pow 2).integrableOn_Icc).mono_set Set.Ioc_subset_Icc_self
  have iχψ : ∀ j, Integrable (fun t => χ j t * ψ t) μ := fun j => by
    have : (fun t => χ j t * ψ t) = (Set.Ioc p (T j)).indicator ψ := by
      funext t; simp only [hχ, Set.indicator]; split_ifs <;> simp
    rw [this]; exact iψ.indicator measurableSet_Ioc
  have mm : ∀ j k, (fun t => χ j t * χ k t) = (Set.Ioc p (min (T j) (T k))).indicator (fun _ => (1:ℝ)) := fun j k => by
    funext t
    simp only [hχ, Set.indicator, Set.mem_Ioc, le_min_iff, Pi.one_apply]
    by_cases h1 : p < t <;> by_cases h2 : t ≤ T j <;> by_cases h3 : t ≤ T k <;> simp [h1, h2, h3]
  have iχχ : ∀ j k, Integrable (fun t => χ j t * χ k t) μ := fun j k => by
    rw [mm]; exact (integrable_const _).indicator measurableSet_Ioc
  have vχχ : ∀ j ∈ S, ∀ k ∈ S, ∫ t, χ j t * χ k t ∂μ = min (T j) (T k) - p := fun j hj k hk => by
    have h1 := hT j hj; have h2 := hT k hk
    rw [mm, integral_indicator measurableSet_Ioc, hμ, Measure.restrict_restrict measurableSet_Ioc,
      Set.inter_eq_left.2 (Set.Ioc_subset_Ioc_right ((min_le_left _ _).trans h1.2)), setIntegral_const, smul_eq_mul, mul_one,
      Real.volume_real_Ioc_of_le (le_min h1.1 h2.1)]
  have vχψ : ∀ j ∈ S, ∫ t, χ j t * ψ t ∂μ = φ (T j) - φ p := fun j hj => by
    have h1 := hT j hj
    have : (fun t => χ j t * ψ t) = (Set.Ioc p (T j)).indicator ψ := by
      funext t; simp only [hχ, Set.indicator]; split_ifs <;> simp
    rw [this, integral_indicator measurableSet_Ioc, hμ, Measure.restrict_restrict measurableSet_Ioc,
      Set.inter_eq_left.2 (Set.Ioc_subset_Ioc_right h1.2), ← intervalIntegral.integral_of_le h1.1]
    exact intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => hd t) (hψ.intervalIntegrable _ _)
  set X := ∑ j ∈ S, u j * (φ (T j) - φ p) with hX
  set E := ∫ t, ψ t ^ 2 ∂μ with hE
  have q : ∀ x : ℝ, 0 ≤ E * (x * x) + (-2 * X) * x + form S T u p := by
    intro x
    have h0 : 0 ≤ ∫ t, (∑ j ∈ S, u j * χ j t - x * ψ t) ^ 2 ∂μ := integral_nonneg fun t => sq_nonneg _
    have e : ∀ t, (∑ j ∈ S, u j * χ j t - x * ψ t) ^ 2 = ∑ j ∈ S, ∑ k ∈ S, u j * u k * (χ j t * χ k t) -
        ∑ j ∈ S, 2 * x * u j * (χ j t * ψ t) + x ^ 2 * ψ t ^ 2 := by
      intro t
      have e1 : (∑ j ∈ S, u j * χ j t) ^ 2 = ∑ j ∈ S, ∑ k ∈ S, u j * u k * (χ j t * χ k t) := by
        rw [sq, sum_mul_sum]; exact sum_congr rfl fun j _ => sum_congr rfl fun k _ => by ring
      have e2 : ∑ j ∈ S, 2 * x * u j * (χ j t * ψ t) = 2 * x * ψ t * ∑ j ∈ S, u j * χ j t := by
        rw [mul_sum]; exact sum_congr rfl fun j _ => by ring
      rw [← e1, e2]; ring
    have i1 : Integrable (fun t => ∑ j ∈ S, ∑ k ∈ S, u j * u k * (χ j t * χ k t)) μ :=
      integrable_finsetSum _ fun j _ => integrable_finsetSum _ fun k _ => (iχχ j k).const_mul _
    have i2 : Integrable (fun t => ∑ j ∈ S, 2 * x * u j * (χ j t * ψ t)) μ :=
      integrable_finsetSum _ fun j _ => (iχψ j).const_mul _
    have i3 : Integrable (fun t => ∑ j ∈ S, ∑ k ∈ S, u j * u k * (χ j t * χ k t) - ∑ j ∈ S, 2 * x * u j * (χ j t * ψ t)) μ :=
      i1.sub i2
    simp only [e] at h0
    rw [integral_add i3 (iψ2.const_mul _), integral_sub i1 i2, integral_const_mul,
      integral_finsetSum _ fun j _ => integrable_finsetSum _ fun k _ => (iχχ j k).const_mul _,
      integral_finsetSum _ fun j _ => (iχψ j).const_mul _] at h0
    have s1 : ∑ j ∈ S, ∫ t, ∑ k ∈ S, u j * u k * (χ j t * χ k t) ∂μ = form S T u p := by
      unfold form
      refine sum_congr rfl fun j hj => ?_
      rw [integral_finsetSum _ fun k _ => (iχχ j k).const_mul _]
      refine sum_congr rfl fun k hk => ?_
      rw [integral_const_mul, vχχ j hj k hk]; ring
    have s2 : ∑ j ∈ S, ∫ t, 2 * x * u j * (χ j t * ψ t) ∂μ = 2 * x * X := by
      rw [hX, mul_sum]
      refine sum_congr rfl fun j hj => ?_
      rw [integral_const_mul, vχψ j hj]; ring
    rw [s1, s2] at h0
    linarith
  have := discrim_le_zero q
  unfold discrim at this
  nlinarith

lemma cell_ineq (hφ : Continuous φ) (hψ : Continuous ψ) (hd : ∀ t, HasDerivAt φ (ψ t) t) {a₁ a₂ : ℝ} (h1 : 0 < a₁) (h2 : a₁ ≤ l)
    (h3 : l ≤ a₂) (S : Finset ι) (T s u : ι → ℝ) (hs : ∀ j ∈ S, 0 ≤ s j) (hT : ∀ j ∈ S, p ≤ T j ∧ T j ≤ p + l)
    (hb : ∀ j ∈ S, T j - p ≤ a₂ * s j) (hm : ∀ j ∈ S, ∀ k ∈ S, s k ≤ s j → 0 ≤ T j - T k ∧ T j - T k ≤ a₂ * (s j - s k)) :
    (∑ j ∈ S, u j * φ (T j)) ^ 2 ≤ (4 / a₁ + 6 * a₂) * noise S s u * ∫ t in Set.Ioc p (p + l), (φ t ^ 2 + ψ t ^ 2) := by
  have l0 : 0 < l := h1.trans_le h2
  have a20 : 0 < a₂ := l0.trans_le h3
  have iφ : IntegrableOn (fun t => φ t ^ 2) (Set.Ioc p (p + l)) := ((hφ.pow 2).integrableOn_Icc).mono_set Set.Ioc_subset_Icc_self
  have iψ : IntegrableOn (fun t => ψ t ^ 2) (Set.Ioc p (p + l)) := ((hψ.pow 2).integrableOn_Icc).mono_set Set.Ioc_subset_Icc_self
  rw [integral_add iφ iψ]
  set P := ∫ t in Set.Ioc p (p + l), φ t ^ 2 with hP
  set E := ∫ t in Set.Ioc p (p + l), ψ t ^ 2 with hE
  have P0 : 0 ≤ P := integral_nonneg fun _ => sq_nonneg _
  have E0 : 0 ≤ E := integral_nonneg fun _ => sq_nonneg _
  have F1 : form S T u p ≤ a₂ * form S s u 0 := by
    have h := form_nonneg S (fun j => a₂ * s j - T j) u (a := -p) fun j hj => by have := hb j hj; linarith
    have e : form S (fun j => a₂ * s j - T j) u (-p) = a₂ * form S s u 0 - form S T u p := by
      unfold form
      rw [mul_sum, ← sum_sub_distrib]
      refine sum_congr rfl fun j hj => ?_
      rw [mul_sum, ← sum_sub_distrib]
      refine sum_congr rfl fun k hk => ?_
      rcases le_total (s k) (s j) with h | h
      · have := hm j hj k hk h
        rw [min_eq_right h, min_eq_right (by linarith : T k ≤ T j), min_eq_right (by linarith)]; ring
      · have := hm k hk j hj h
        rw [min_eq_left h, min_eq_left (by linarith : T j ≤ T k), min_eq_left (by linarith)]; ring
    linarith
  have A := (cell_cs hψ hd S T u hT).trans (mul_le_mul_of_nonneg_right F1 E0)
  have pt : ∀ t ∈ Set.Ioc p (p + l), φ p ^ 2 - 2 * l * E ≤ 2 * φ t ^ 2 := fun t ht => by
    have := cell_cs hψ hd ({()} : Finset Unit) (fun _ => t) (fun _ => 1) (l := l) (p := p) fun _ _ => ⟨ht.1.le, ht.2⟩
    simp only [form, sum_singleton, min_self, one_mul, mul_one] at this
    have h4 : (t - p) * E ≤ l * E := mul_le_mul_of_nonneg_right (by linarith [ht.2]) E0
    nlinarith [sq_nonneg (φ t + (φ t - φ p))]
  have B : l * (φ p ^ 2 - 2 * l * E) ≤ 2 * P := by
    have := setIntegral_mono_on (μ := volume) (s := Set.Ioc p (p + l)) (integrableOn_const (by simp)) (iφ.const_mul 2) measurableSet_Ioc pt
    rw [setIntegral_const, integral_const_mul, Real.volume_real_Ioc_of_le (by linarith), smul_eq_mul, add_sub_cancel_left] at this
    exact this
  have B' : φ p ^ 2 ≤ 2 / a₁ * P + 2 * a₂ * E := by
    have h5 : φ p ^ 2 ≤ 2 * P / l + 2 * l * E := by
      rw [← sub_le_iff_le_add, le_div_iff₀ l0]; linarith
    have h6 : 2 * P / l ≤ 2 * P / a₁ := div_le_div_of_nonneg_left (by positivity) h1 h2
    have h7 : 2 * l * E ≤ 2 * a₂ * E := by gcongr
    have h8 : 2 * P / a₁ = 2 / a₁ * P := by ring
    linarith
  have F0 := form_nonneg S s u hs
  have N0 := sq_add_form_le S s u (a := 0) le_rfl
  set V := ∑ j ∈ S, u j with hV
  have sp : ∑ j ∈ S, u j * φ (T j) = V * φ p + ∑ j ∈ S, u j * (φ (T j) - φ p) := by
    rw [hV, sum_mul, ← sum_add_distrib]; exact sum_congr rfl fun j _ => by ring
  set X := ∑ j ∈ S, u j * (φ (T j) - φ p)
  set F := form S s u 0
  have N1 : 0 ≤ noise S s u := by nlinarith [sq_nonneg V]
  have V1 : V ^ 2 * φ p ^ 2 ≤ noise S s u * (2 / a₁ * P + 2 * a₂ * E) := mul_le_mul (by linarith) B' (sq_nonneg _) N1
  have V2 : a₂ * F * E ≤ noise S s u * (a₂ * E) := by
    have : F ≤ noise S s u := by nlinarith [sq_nonneg V]
    calc _ = F * (a₂ * E) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right this (by positivity)
  rw [sp]
  have q0 : 0 ≤ 1 / a₁ := by positivity
  have r1 : 0 ≤ noise S s u * (a₂ * P) := by positivity
  have r2 : 0 ≤ noise S s u * (1 / a₁ * E) := by positivity
  have fin : (4 / a₁ + 6 * a₂) * noise S s u * (P + E) = 2 * (noise S s u * (2 / a₁ * P + 2 * a₂ * E)) + 2 * (noise S s u * (a₂ * E)) +
      6 * (noise S s u * (a₂ * P)) + 4 * (noise S s u * (1 / a₁ * E)) := by ring
  rw [fin]
  nlinarith [sq_nonneg (V * φ p - X)]

end cell

/-! ### Finitely many modes -/

/-- A trigonometric polynomial without mean. -/
noncomputable def tp (L : ℝ) (K : ℕ) (a b : ℕ → ℝ) (t : ℝ) : ℝ :=
  ∑ k ∈ range K, (a k * cos (freq L (k + 1 : ℕ) * t) + b k * sin (freq L (k + 1 : ℕ) * t))

lemma tp_cont (L : ℝ) (K : ℕ) (a b : ℕ → ℝ) : Continuous (tp L K a b) := by unfold tp; fun_prop

lemma tp_deriv (L : ℝ) (K : ℕ) (a b : ℕ → ℝ) (t : ℝ) : HasDerivAt (tp L K a b)
    (tp L K (fun k => freq L (k + 1 : ℕ) * b k) (fun k => -(freq L (k + 1 : ℕ) * a k)) t) t := by
  unfold tp
  refine HasDerivAt.fun_sum fun k _ => ?_
  have h : HasDerivAt (fun t => freq L (k + 1 : ℕ) * t) (freq L (k + 1 : ℕ)) t := by
    simpa using (hasDerivAt_id t).const_mul (freq L (k + 1 : ℕ))
  refine ((h.cos.const_mul (a k)).add (h.sin.const_mul (b k))).congr_deriv ?_
  ring

lemma tp_path (L : ℝ) (K : ℕ) (a b : ℕ → ℝ) (t : ℝ) :
    tp L K a b t = path L ((0, fun i : Fin K => (a i, b i)) : Config K) t := by
  unfold tp path
  rw [zero_add, ← Fin.sum_univ_eq_sum_range fun k => a k * cos (freq L (k + 1 : ℕ) * t) + b k * sin (freq L (k + 1 : ℕ) * t)]

lemma tp_per {L : ℝ} (hL : 0 < L) (K : ℕ) (a b : ℕ → ℝ) : Function.Periodic (tp L K a b) L := fun t => by
  unfold tp
  refine sum_congr rfl fun k _ => ?_
  have : freq L (k + 1 : ℕ) * (t + L) = freq L (k + 1 : ℕ) * t + ((k + 1 : ℕ) : ℤ) * (2 * π) := by
    unfold freq; push_cast; field_simp
  rw [this, cos_add_int_mul_two_pi, sin_add_int_mul_two_pi]

lemma tp_coef {L : ℝ} (hL : 0 < L) (K : ℕ) (a b : ℕ → ℝ) {k : ℕ} (hk : k < K) :
    ∫ t in (0:ℝ)..L, tp L K a b t * cos (freq L (k + 1 : ℕ) * t) = L / 2 * a k ∧
      ∫ t in (0:ℝ)..L, tp L K a b t * sin (freq L (k + 1 : ℕ) * t) = L / 2 * b k := by
  have c := tp_cont L K a b
  have h := fourier_path hL ((0, fun i : Fin K => (a i, b i)) : Config K) ⟨k, hk⟩
  have e : Junction.fourier L (path L ((0, fun i : Fin K => (a i, b i)) : Config K)) (freq L (((⟨k, hk⟩ : Fin K) : ℕ) + 1)) =
      ((∫ t in (0:ℝ)..L, tp L K a b t * cos (freq L (k + 1 : ℕ) * t) : ℝ) : ℂ) -
        Complex.I * ((∫ t in (0:ℝ)..L, tp L K a b t * sin (freq L (k + 1 : ℕ) * t) : ℝ) : ℂ) := by
    unfold Junction.fourier
    rw [← intervalIntegral.integral_ofReal, ← intervalIntegral.integral_ofReal, ← intervalIntegral.integral_const_mul,
      ← intervalIntegral.integral_sub (Continuous.intervalIntegrable (by fun_prop) _ _) (Continuous.intervalIntegrable (by fun_prop) _ _)]
    refine intervalIntegral.integral_congr fun t _ => ?_
    beta_reduce
    rw [← tp_path, show -(Complex.I * (freq L (k + 1) : ℝ) * t) = ((-(freq L (k + 1 : ℕ) * t) : ℝ) : ℂ) * Complex.I by push_cast; ring,
      Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin, cos_neg, sin_neg]
    push_cast; ring
  rw [e] at h
  have hr := congrArg Complex.re h
  have hi := congrArg Complex.im h
  simp at hr hi
  exact ⟨by linarith, by linarith⟩

lemma tp_norm {L : ℝ} (hL : 0 < L) (K : ℕ) (a b : ℕ → ℝ) :
    ∫ t in (0:ℝ)..L, tp L K a b t ^ 2 = L / 2 * ∑ k ∈ range K, (a k ^ 2 + b k ^ 2) := by
  have c := tp_cont L K a b
  have e : ∀ t, tp L K a b t ^ 2 = ∑ k ∈ range K, (a k * (tp L K a b t * cos (freq L (k + 1 : ℕ) * t)) +
      b k * (tp L K a b t * sin (freq L (k + 1 : ℕ) * t))) := fun t => by
    rw [sq]
    conv_lhs => rw [show tp L K a b t * tp L K a b t = tp L K a b t * ∑ k ∈ range K, (a k * cos (freq L (k + 1 : ℕ) * t) +
      b k * sin (freq L (k + 1 : ℕ) * t)) from rfl]
    rw [mul_sum]; exact sum_congr rfl fun k _ => by ring
  simp only [e]
  rw [intervalIntegral.integral_finsetSum fun k _ => Continuous.intervalIntegrable (by fun_prop) _ _, mul_sum]
  refine sum_congr rfl fun k hk => ?_
  rw [intervalIntegral.integral_add (Continuous.intervalIntegrable (by fun_prop) _ _) (Continuous.intervalIntegrable (by fun_prop) _ _),
    intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul, (tp_coef hL K a b (mem_range.1 hk)).1,
    (tp_coef hL K a b (mem_range.1 hk)).2]
  ring

/-- **The kernel `1/(1+w²)`** on cells `(p i, p i + l i]`; only the occupied cells matter. -/
theorem h1_form {L a₁ a₂ : ℝ} (hL : 0 < L) (h1 : 0 < a₁) (h12 : a₁ ≤ a₂) {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ] [DecidableEq κ]
    (c : ι → κ) (s T u : ι → ℝ) (p l : κ → ℝ) (hl : ∀ j, a₁ ≤ l (c j) ∧ l (c j) ≤ a₂) (hs : ∀ j, 0 ≤ s j)
    (hT : ∀ j, p (c j) ≤ T j ∧ T j ≤ p (c j) + l (c j)) (hb : ∀ j, T j - p (c j) ≤ a₂ * s j)
    (hm : ∀ j k, c j = c k → s k ≤ s j → 0 ≤ T j - T k ∧ T j - T k ≤ a₂ * (s j - s k))
    (hsub : ∀ j, Set.Ioc (p (c j)) (p (c j) + l (c j)) ⊆ Set.Ioc (-(L / 2)) (L / 2))
    (hdis : ∀ j k, c j ≠ c k → Disjoint (Set.Ioc (p (c j)) (p (c j) + l (c j))) (Set.Ioc (p (c k)) (p (c k) + l (c k)))) (K : ℕ) :
    2 / L * ∑ k ∈ range K, 1 / (1 + freq L (k + 1 : ℕ) ^ 2) * ((∑ j, u j * cos (freq L (k + 1 : ℕ) * T j)) ^ 2 +
      (∑ j, u j * sin (freq L (k + 1 : ℕ) * T j)) ^ 2) ≤ (4 / a₁ + 6 * a₂) * star c s u := by
  set w : ℕ → ℝ := fun k => freq L (k + 1 : ℕ) with hw
  set A : ℕ → ℝ := fun k => ∑ j, u j * cos (w k * T j) with hA
  set B : ℕ → ℝ := fun k => ∑ j, u j * sin (w k * T j) with hB
  set a : ℕ → ℝ := fun k => 2 / L * (1 / (1 + w k ^ 2)) * A k with ha
  set b : ℕ → ℝ := fun k => 2 / L * (1 / (1 + w k ^ 2)) * B k with hb'
  set q := 2 / L * ∑ k ∈ range K, 1 / (1 + w k ^ 2) * (A k ^ 2 + B k ^ 2) with hq
  set φ := tp L K a b with hφ
  set ψ := tp L K (fun k => w k * b k) (fun k => -(w k * a k)) with hψ
  have cφ : Continuous φ := tp_cont _ _ _ _
  have cψ : Continuous ψ := tp_cont _ _ _ _
  have dφ : ∀ t, HasDerivAt φ (ψ t) t := tp_deriv L K a b
  have wp : ∀ k, 0 < 1 + w k ^ 2 := fun k => by positivity
  have q0 : 0 ≤ q := by
    refine mul_nonneg (by positivity) (sum_nonneg fun k _ => ?_)
    have := wp k; positivity
  have a20 : 0 < a₂ := h1.trans_le h12
  -- `u(φ) = q`
  have e1 : ∑ j, u j * φ (T j) = q := by
    rw [hq, hφ]; unfold tp
    simp only [mul_sum]
    rw [sum_comm]
    refine sum_congr rfl fun k _ => ?_
    have : 2 / L * (1 / (1 + w k ^ 2) * (A k ^ 2 + B k ^ 2)) = a k * A k + b k * B k := by simp only [ha, hb']; ring
    rw [this]
    simp only [hA, hB]
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    exact sum_congr rfl fun j _ => by ring
  -- `∫ (φ² + φ'²) = q`
  have e2 : ∫ t in Set.Ioc (-(L / 2)) (L / 2), (φ t ^ 2 + ψ t ^ 2) = q := by
    have per : Function.Periodic (fun t => φ t ^ 2 + ψ t ^ 2) L := fun t => by
      simp only [hφ, hψ]; rw [tp_per hL, tp_per hL]
    have := per.intervalIntegral_add_eq (-(L / 2)) 0
    rw [zero_add, show -(L / 2) + L = L / 2 by ring] at this
    rw [← intervalIntegral.integral_of_le (by linarith), this,
      intervalIntegral.integral_add (Continuous.intervalIntegrable (by fun_prop) _ _) (Continuous.intervalIntegrable (by fun_prop) _ _),
      tp_norm hL, tp_norm hL, ← mul_add, ← sum_add_distrib, hq, mul_sum, mul_sum]
    refine sum_congr rfl fun k _ => ?_
    have := wp k
    simp only [ha, hb']
    field_simp; ring
  -- the cells
  have nn : ∀ i, 0 ≤ noise (cell c i) s u := fun i => noise_nonneg _ _ _ fun k _ => hs k
  set O : Finset κ := univ.image c with hO
  set e : κ → ℝ := fun i => ∫ t in Set.Ioc (p i) (p i + l i), (φ t ^ 2 + ψ t ^ 2) with he
  have en : ∀ i, 0 ≤ e i := fun i => integral_nonneg fun t => by positivity
  have ie : ∀ x y : ℝ, IntegrableOn (fun t => φ t ^ 2 + ψ t ^ 2) (Set.Ioc x y) := fun x y =>
    ((by fun_prop : Continuous fun t => φ t ^ 2 + ψ t ^ 2).integrableOn_Icc).mono_set Set.Ioc_subset_Icc_self
  have se : ∑ i ∈ O, e i ≤ q := by
    rw [← e2, he, ← integral_biUnion_finset O (fun i _ => measurableSet_Ioc) ?_ fun i _ => ie _ _]
    · refine setIntegral_mono_set (ie _ _) (Filter.Eventually.of_forall fun t => by positivity) (HasSubset.Subset.eventuallyLE ?_)
      refine Set.iUnion₂_subset fun i hi => ?_
      obtain ⟨j, _, rfl⟩ := mem_image.1 hi
      exact hsub j
    · intro i hi i' hi' hne
      obtain ⟨j, _, rfl⟩ := mem_image.1 (mem_coe.1 hi)
      obtain ⟨k, _, rfl⟩ := mem_image.1 (mem_coe.1 hi')
      exact hdis j k hne
  set C := 4 / a₁ + 6 * a₂ with hC
  have C0 : 0 ≤ C := by positivity
  have x : ∀ i ∈ O, (∑ j ∈ cell c i, u j * φ (T j)) ^ 2 ≤ C * noise (cell c i) s u * e i := by
    intro i hi
    obtain ⟨j, _, rfl⟩ := mem_image.1 hi
    refine cell_ineq cφ cψ dφ h1 (hl j).1 (hl j).2 (cell c (c j)) T s u (fun k _ => hs k) (fun k hk => ?_) (fun k hk => ?_)
      fun k hk k' hk' h => hm k k' (((mem_cell).1 hk).trans ((mem_cell).1 hk').symm) h
    · rw [← (mem_cell).1 hk]; exact hT k
    · rw [← (mem_cell).1 hk]; exact hb k
  have sq : q = ∑ i ∈ O, ∑ j ∈ cell c i, u j * φ (T j) := by
    rw [← e1, sum_cell c]
    refine (sum_subset (subset_univ O) fun i _ hi => ?_).symm
    refine sum_eq_zero fun j hj => absurd ?_ hi
    rw [← (mem_cell).1 hj]; exact mem_image_of_mem _ (mem_univ j)
  have N : ∑ i ∈ O, C * noise (cell c i) s u ≤ C * star c s u := by
    rw [← mul_sum, star_eq]
    exact mul_le_mul_of_nonneg_left (sum_le_sum_of_subset_of_nonneg (subset_univ _) fun i _ _ => nn i) C0
  have cs := sum_sq_le_sum_mul_sum_of_sq_le_mul O (r := fun i => ∑ j ∈ cell c i, u j * φ (T j))
    (f := fun i => C * noise (cell c i) s u) (g := e) (fun i _ => mul_nonneg C0 (nn i)) (fun i _ => en i) x
  rw [← sq] at cs
  have N0 : 0 ≤ C * star c s u := (sum_nonneg fun i _ => mul_nonneg C0 (nn i)).trans N
  have fin : q ^ 2 ≤ C * star c s u * q := cs.trans (mul_le_mul N se (sum_nonneg fun i _ => en i) N0)
  rcases q0.eq_or_lt with h | h
  · rw [← h]; exact N0
  · nlinarith

end Schmid.Disc
