import Schmid.RingMoments

/-!
# Theorem 8.2 at fixed `N`

`tilt_compare` : let `μ` be a path measure with covariance `B`, `b_p` neutral and pairwise `B`-orthogonal, `t_p ≥ 0`,
`t_p B(b_p,b_p) ≤ θ`.  If `(1 + θ) B''(u,u) ≤ B(u,u)` on neutral vectors, then for the path measure `μ''` of `B''`
`⟨(v·X)²⟩'' E_μ[F] ≤ E_μ[(v·X)² F]`, `F = exp(-½ ∑ t_p (b_p·X)²)`.
The tilted measure is a charge gas with the covariance lowered by rank-one terms (Gaussian linearisation of `F`), so
Lemma 2.1 applies.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory ProbabilityTheory

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

/-- `E e^{-sg - rg²/2} = κ e^{s²/(2(1+r))}`, `κ > 0` independent of `s`. -/
lemma gauss_tilt {r : ℝ} (hr : 0 ≤ r) : ∃ κ : ℝ, 0 < κ ∧ ∀ s : ℝ,
    ∫ g : ℝ, Real.exp (-(s * g) - r * g ^ 2 / 2) ∂(gaussianReal 0 1) = κ * Real.exp (s ^ 2 / (2 * (1 + r))) := by
  have r1 : 0 < 1 + r := by linarith
  have I : ∫ g : ℝ, Real.exp (-((1 + r) / 2) * g ^ 2) = Real.sqrt (Real.pi / ((1 + r) / 2)) := integral_gaussian _
  refine ⟨(Real.sqrt (2 * Real.pi))⁻¹ * Real.sqrt (Real.pi / ((1 + r) / 2)), by have := Real.pi_pos; positivity, fun s => ?_⟩
  rw [integral_gaussianReal_eq_integral_smul one_ne_zero]
  have e : ∀ g : ℝ, gaussianPDFReal 0 1 g • Real.exp (-(s * g) - r * g ^ 2 / 2) =
      (Real.sqrt (2 * Real.pi))⁻¹ * Real.exp (s ^ 2 / (2 * (1 + r))) * Real.exp (-((1 + r) / 2) * (g + s / (1 + r)) ^ 2) := fun g => by
    rw [gaussianPDFReal, smul_eq_mul]
    simp only [NNReal.coe_one, mul_one, sub_zero]
    rw [mul_assoc, mul_assoc, ← Real.exp_add, ← Real.exp_add]
    congr 2
    field_simp; ring
  simp only [e]
  rw [integral_const_mul, integral_add_right_eq_self (fun g : ℝ => Real.exp (-((1 + r) / 2) * g ^ 2)), I]
  ring

section
variable {S : Type*} [Fintype S] [DecidableEq S] [Nonempty S] {B : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ}

/-- `F μ` has the characteristic function of a charge gas with covariance `B`, up to the factor `c`. -/
def Tilt (B : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ) (a : ℝ) (μ : Measure (S → ℝ)) (c : ℝ) (F : (S → ℝ) → ℝ) : Prop :=
  Continuous F ∧ (∀ x, 0 ≤ F x ∧ F x ≤ 1) ∧ ∀ (v : S → ℝ) (n : ℤ), ∑ i, v i = n →
    ∫ x, expo 0 v x * (F x : ℂ) ∂μ = ((c * gas (neut S) B (push id) (fun _ => villain a) v : ℝ) : ℂ)

/-- The covariance lowered by a rank-one term. -/
noncomputable def low (B : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ) (t : ℝ) (b : S → ℝ) : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ :=
  B - (t / (1 + t * B b b)) • (B b).smulRight (B b)

lemma low_apply (t : ℝ) (b u w : S → ℝ) : low B t b u w = B u w - t / (1 + t * B b b) * (B b u * B b w) := by
  simp [low]

lemma tilt_step (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ neut S, 0 ≤ B u u) {a : ℝ} (ha : 0 < a) {μ : Measure (S → ℝ)}
    [IsProbabilityMeasure μ] {c : ℝ} (c0 : 0 < c) {F : (S → ℝ) → ℝ} (h : Tilt B a μ c F) {b : S → ℝ} (hb : ∑ i, b i = 0)
    {t : ℝ} (ht : 0 ≤ t) : ∃ c' : ℝ, 0 < c' ∧
      Tilt (low B t b) a μ c' fun x => F x * Real.exp (-(t * (∑ i, b i * x i) ^ 2) / 2) := by
  obtain ⟨cF, bF, hF⟩ := h
  have hbN : b ∈ neut S := hb
  have hbb := hB b hbN
  obtain ⟨κ, κ0, hκ⟩ := gauss_tilt (mul_nonneg ht hbb)
  have sP := summable_prod_sites (S := S) (f := fun _ => villain a) (fun _ m => (villain_pos a m).le)
    fun _ => villain_summable ha
  have P0 : ∀ q : S → ℤ, 0 ≤ ∏ i, villain a (q i) := fun q => Finset.prod_nonneg fun x _ => (villain_pos _ _).le
  have lb := lin_cont b
  refine ⟨c * κ, mul_pos c0 κ0, by fun_prop, fun x => ⟨mul_nonneg (bF x).1 (Real.exp_pos _).le, ?_⟩, fun v n hv => ?_⟩
  · refine mul_le_one₀ (bF x).2 (Real.exp_pos _).le (Real.exp_le_one_iff.2 ?_)
    have := mul_nonneg ht (sq_nonneg (∑ i, b i * x i)); linarith
  -- linearisation
  have st := Real.sq_sqrt ht
  obtain ⟨τ, hτ⟩ : ∃ τ, τ = Real.sqrt t := ⟨_, rfl⟩
  rw [← hτ] at st
  have lin : ∀ x : S → ℝ, expo 0 v x * ((F x * Real.exp (-(t * (∑ i, b i * x i) ^ 2) / 2) : ℝ) : ℂ) =
      ∫ g : ℝ, expo 0 (v + (τ * g) • b) x * (F x : ℂ) ∂(gaussianReal 0 1) := fun x => by
    have e : ∀ g : ℝ, expo 0 (v + (τ * g) • b) x * (F x : ℂ) =
        expo 0 v x * (F x : ℂ) * Complex.exp ((Complex.I * ((τ * ∑ i, b i * x i : ℝ) : ℂ)) * g) := fun g => by
      rw [expo_add, expo_smul, mul_right_comm]; congr 2; push_cast; ring
    simp only [e]
    rw [integral_const_mul, gauss_cexp, Complex.ofReal_mul, ← mul_assoc]; congr 1
    rw [Complex.ofReal_exp]; congr 1
    rw [mul_pow, Complex.I_sq, ← st]; push_cast; ring
  simp only [lin]
  have fub : Integrable (Function.uncurry fun (x : S → ℝ) (g : ℝ) => expo 0 (v + (τ * g) • b) x * (F x : ℂ)) (μ.prod (gaussianReal 0 1)) := by
    refine Integrable.of_bound (C := 1) (Continuous.aestronglyMeasurable ?_) (Filter.Eventually.of_forall fun p => ?_)
    · unfold Function.uncurry expo
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply]
      fun_prop
    · rw [Function.uncurry, norm_mul, expo_norm, one_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (bF _).1]; exact (bF _).2
  rw [integral_integral_swap fub]
  have hs : ∀ s : ℝ, ∑ i, (v + s • b) i = n := fun s => by
    simp [Finset.sum_add_distrib, ← Finset.mul_sum, hb, hv]
  simp only [fun g : ℝ => hF _ n (hs (τ * g))]
  rw [integral_complex_ofReal, integral_const_mul]
  congr 1
  rw [mul_assoc]; congr 1
  -- the charge sum
  unfold gas
  have m0 : ∀ q : S → ℤ, Continuous fun g : ℝ => boltz (neut S) B (push id q + (v + (τ * g) • b)) := fun q => by
    by_cases hq : push id q + v ∈ neut S
    · have : (fun g : ℝ => boltz (neut S) B (push id q + (v + (τ * g) • b))) =
          fun g : ℝ => Real.exp (-(B (push id q + (v + (τ * g) • b)) (push id q + (v + (τ * g) • b))) / 2) := by
        funext g
        rw [boltz, ite_eq_left (by rw [← add_assoc]; exact (neut S).add_mem hq ((neut S).smul_mem _ hbN))]
      rw [this]
      simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul]
      fun_prop
    · have : (fun g : ℝ => boltz (neut S) B (push id q + (v + (τ * g) • b))) = fun _ => 0 := by
        funext g
        rw [boltz, ite_eq_right fun h => hq (by
          have := (neut S).sub_mem h ((neut S).smul_mem (τ * g) hbN)
          rwa [← add_assoc, add_sub_cancel_right] at this)]
      rw [this]; exact continuous_const
  have b1 : ∀ u, boltz (neut S) B u ≤ 1 := fun u => by
    unfold boltz; split_ifs with hu
    · exact Real.exp_le_one_iff.2 (by have := hB u hu; linarith)
    · exact zero_le_one
  have nb : ∀ (q : S → ℤ) (g : ℝ), ‖(∏ i, villain a (q i)) * boltz (neut S) B (push id q + (v + (τ * g) • b))‖ ≤ ∏ i, villain a (q i) := fun q g => by
    rw [Real.norm_eq_abs, abs_of_nonneg (mul_nonneg (P0 q) (boltz_nonneg _))]
    exact mul_le_of_le_one_right (P0 q) (b1 _)
  have ii : ∀ q : S → ℤ, Integrable (fun g : ℝ => (∏ i, villain a (q i)) * boltz (neut S) B (push id q + (v + (τ * g) • b))) (gaussianReal 0 1) :=
    fun q => Integrable.of_bound ((continuous_const.mul (m0 q)).aestronglyMeasurable) _ (Filter.Eventually.of_forall (nb q))
  rw [← integral_tsum_of_summable_integral_norm ii (Summable.of_nonneg_of_le (fun q => integral_nonneg fun g => norm_nonneg _)
    (fun q => (integral_mono (ii q).norm (integrable_const _) (nb q)).trans (le_of_eq (by simp))) sP), ← tsum_mul_left]
  refine tsum_congr fun q => ?_
  rw [integral_const_mul, mul_left_comm]; congr 1
  by_cases hq : push id q + v ∈ neut S
  · have r1 : 0 < 1 + t * B b b := by have := mul_nonneg ht hbb; linarith
    have e : ∀ g : ℝ, boltz (neut S) B (push id q + (v + (τ * g) • b)) =
        Real.exp (-(B (push id q + v) (push id q + v)) / 2) * Real.exp (-((τ * B b (push id q + v)) * g) - t * B b b * g ^ 2 / 2) := fun g => by
      rw [← add_assoc, boltz, ite_eq_left ((neut S).add_mem hq ((neut S).smul_mem _ hbN)), ← Real.exp_add]; congr 1
      generalize push id q + v = u
      simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul]
      rw [sB u b]; linear_combination (-(g ^ 2 * B b b) / 2) * st
    simp only [e]
    rw [integral_const_mul, hκ, boltz, ite_eq_left hq, low_apply, mul_left_comm, ← Real.exp_add]
    congr 2
    rw [mul_pow, st]; field_simp; ring
  · have e : ∀ g : ℝ, boltz (neut S) B (push id q + (v + (τ * g) • b)) = 0 := fun g => by
      rw [boltz, ite_eq_right fun h => hq (by
          have := (neut S).sub_mem h ((neut S).smul_mem (τ * g) hbN)
          rwa [← add_assoc, add_sub_cancel_right] at this)]
    simp only [e]
    rw [boltz, ite_eq_right hq]; simp

variable {ι : Type*} [DecidableEq ι]

/-- A weighted Bessel inequality. -/
lemma bessel (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ neut S, 0 ≤ B u u) {b : ι → S → ℝ} (s : Finset ι)
    (hb : ∀ p ∈ s, ∑ i, b p i = 0) (ho : ∀ p ∈ s, ∀ q ∈ s, p ≠ q → B (b p) (b q) = 0) {σ : ι → ℝ} (h0 : ∀ p ∈ s, 0 ≤ σ p)
    (h1 : ∀ p ∈ s, σ p * B (b p) (b p) ≤ 1) {u : S → ℝ} (hu : u ∈ neut S) :
    ∑ p ∈ s, σ p * (B (b p) u) ^ 2 ≤ B u u := by
  obtain ⟨z, hz⟩ : ∃ z, z = ∑ p ∈ s, (σ p * B (b p) u) • b p := ⟨_, rfl⟩
  have zN : z ∈ neut S := hz ▸ (neut S).sum_mem fun p hp => (neut S).smul_mem _ (hb p hp)
  have p1 := hB (u - z) ((neut S).sub_mem hu zN)
  have e0 : ∀ w, B z w = ∑ p ∈ s, (σ p * B (b p) u) * B (b p) w := fun w => by
    rw [hz, map_sum, LinearMap.sum_apply]
    exact Finset.sum_congr rfl fun p _ => by rw [map_smul, LinearMap.smul_apply, smul_eq_mul]
  have e1 : B z u = ∑ p ∈ s, σ p * (B (b p) u) ^ 2 := by
    rw [e0]; exact Finset.sum_congr rfl fun p _ => by ring
  have e2 : B z z ≤ ∑ p ∈ s, σ p * (B (b p) u) ^ 2 := by
    have : B z z = ∑ p ∈ s, (σ p * B (b p) u) * ((σ p * B (b p) u) * B (b p) (b p)) := by
      rw [e0]
      refine Finset.sum_congr rfl fun p hp => ?_
      rw [hz, map_sum, Finset.sum_eq_single p]
      · rw [map_smul, smul_eq_mul]
      · intro q hq hqp; rw [map_smul, ho p hp q hq hqp.symm, smul_zero]
      · exact fun h => absurd hp h
    rw [this]
    refine Finset.sum_le_sum fun p hp => ?_
    have := mul_le_mul_of_nonneg_left (h1 p hp) (mul_nonneg (h0 p hp) (sq_nonneg (B (b p) u)))
    nlinarith
  simp only [map_sub, LinearMap.sub_apply] at p1
  rw [sB u z, e1] at p1
  linarith

/-- The tilted path measure is a charge gas. -/
lemma tilt_all (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ neut S, 0 ≤ B u u) {a : ℝ} (ha : 0 < a) {μ : Measure (S → ℝ)}
    (h : IsPath B a μ) {b : ι → S → ℝ} (s : Finset ι) (hb : ∀ p ∈ s, ∑ i, b p i = 0)
    (ho : ∀ p ∈ s, ∀ q ∈ s, p ≠ q → B (b p) (b q) = 0) {t : ι → ℝ} (ht : ∀ p ∈ s, 0 ≤ t p) {θ : ℝ} (hθ : 0 < θ)
    (h1 : ∀ p ∈ s, t p * B (b p) (b p) ≤ θ) :
    ∃ (B' : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ) (c : ℝ), 0 < c ∧ (∀ u w, B' u w = B w u -
      ∑ p ∈ s, t p / (1 + t p * B (b p) (b p)) * (B (b p) u * B (b p) w)) ∧ (∀ u ∈ neut S, B u u ≤ (1 + θ) * B' u u) ∧
      Tilt B' a μ c fun x => Real.exp (-(∑ p ∈ s, t p * (∑ i, b p i * x i) ^ 2) / 2) := by
  have pr := h.1
  have lower : ∀ (B' : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ) (r : Finset ι), r ⊆ s → (∀ u w, B' u w = B w u -
      ∑ p ∈ r, t p / (1 + t p * B (b p) (b p)) * (B (b p) u * B (b p) w)) → ∀ u ∈ neut S, B u u ≤ (1 + θ) * B' u u := by
    intro B' r hr hB' u hu
    have p0 : ∀ p ∈ r, 0 ≤ t p * B (b p) (b p) := fun p hp => mul_nonneg (ht p (hr hp)) (hB _ (hb p (hr hp)))
    have := bessel sB hB r (fun p hp => hb p (hr hp)) (fun p hp q hq => ho p (hr hp) q (hr hq))
      (σ := fun p => (1 + θ) / θ * (t p / (1 + t p * B (b p) (b p))))
      (fun p hp => by have := p0 p hp; have := ht p (hr hp); positivity) (fun p hp => by
        have h2 := p0 p hp; have h3 := h1 p (hr hp)
        have h4 : 0 < 1 + t p * B (b p) (b p) := by linarith
        rw [show (1 + θ) / θ * (t p / (1 + t p * B (b p) (b p))) * B (b p) (b p) =
          ((1 + θ) * (t p * B (b p) (b p))) / (θ * (1 + t p * B (b p) (b p))) by field_simp, div_le_one (by positivity)]
        nlinarith) hu
    simp only [mul_assoc] at this
    rw [← Finset.mul_sum, div_mul_eq_mul_div, div_le_iff₀ hθ] at this
    rw [hB' u u]
    simp only [← pow_two]
    nlinarith
  suffices H : ∀ r : Finset ι, r ⊆ s → ∃ (B' : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ) (c : ℝ), 0 < c ∧ (∀ u w, B' u w = B w u -
      ∑ p ∈ r, t p / (1 + t p * B (b p) (b p)) * (B (b p) u * B (b p) w)) ∧
      Tilt B' a μ c fun x => Real.exp (-(∑ p ∈ r, t p * (∑ i, b p i * x i) ^ 2) / 2) by
    obtain ⟨B', c, c0, h2, h3⟩ := H s subset_rfl
    exact ⟨B', c, c0, h2, lower B' s subset_rfl h2, h3⟩
  intro r
  induction r using Finset.induction_on with
  | empty =>
    intro _
    have gp := gas_pos hB (push id) (fun (_ : S) m => (villain_pos a m).le) (fun _ => villain_pos a 0)
      (summable_prod_sites (S := S) (f := fun _ => villain a) (fun _ m => (villain_pos a m).le) fun _ => villain_summable ha)
    refine ⟨B, _, inv_pos.2 gp, fun u w => by simp [sB u w], by fun_prop, fun x => by simp, fun v n hv => ?_⟩
    simp only [Finset.sum_empty, neg_zero, zero_div, Real.exp_zero, Complex.ofReal_one, mul_one]
    rw [h.2.1 v n hv]; unfold avg; congr 1; rw [div_eq_inv_mul]
  | insert p r hp ih =>
    intro hr
    have hr' : r ⊆ s := fun q hq => hr (Finset.mem_insert_of_mem hq)
    have ps : p ∈ s := hr (Finset.mem_insert_self _ _)
    obtain ⟨B', c, c0, h2, h3⟩ := ih hr'
    have sB' : ∀ u w, B' u w = B' w u := fun u w => by
      rw [h2, h2, sB w u]; congr 1; exact Finset.sum_congr rfl fun q _ => by ring
    have hB'' : ∀ u ∈ neut S, 0 ≤ B' u u := fun u hu => by
      have := lower B' r hr' h2 u hu; have := hB u hu
      by_contra hc; push Not at hc; nlinarith
    have e : ∀ u, B' (b p) u = B (b p) u := fun u => by
      rw [h2, sB u, Finset.sum_eq_zero, sub_zero]
      intro q hq
      rw [ho q (hr' hq) p ps (fun h => hp (h ▸ hq))]; ring
    obtain ⟨c', c0', h4⟩ := tilt_step sB' hB'' ha c0 h3 (hb p ps) (ht p ps)
    refine ⟨low B' (t p) (b p), c', c0', fun u w => ?_, ?_⟩
    · rw [low_apply, h2, Finset.sum_insert hp, e, e, e]; ring
    · convert h4 using 2 with x
      rw [Finset.sum_insert hp, ← Real.exp_add]; congr 1; ring

/-- The variance of the charge gas is the second moment of the path measure. -/
lemma path_var (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ neut S, 0 ≤ B u u) {a : ℝ} (ha : 0 < a) {ν : Measure (S → ℝ)}
    (h : IsPath B a ν) {v : S → ℝ} (hv : ∑ i, v i = 0) :
    ∫ x, (∑ i, v i * x i) ^ 2 ∂ν = var (neut S) B (push id) (fun _ => villain a) v := by
  have sP := summable_prod_sites (S := S) (f := fun _ => villain a) (fun _ m => (villain_pos a m).le)
    fun _ => villain_summable ha
  obtain ⟨s1, this⟩ := second_diag sB hB ha h 0 (n := 0) (by simp) hv
  have e : ∀ x : S → ℝ, expo 0 0 x = 1 := fun x => by simp [expo]
  simp only [e, one_mul] at this
  rw [integral_complex_ofReal] at this
  rw [Complex.ofReal_injective this]
  have gp1 := gas_pos hB (push id) (fun (_ : S) m => (villain_pos a m).le) (fun _ => villain_pos a 0) sP
  have s0 := (summable_gas hB (push id) sP 0).of_norm
  unfold var avg
  rw [div_self gp1.ne', mul_one, eq_div_iff gp1.ne', sub_mul, div_mul_cancel₀ _ gp1.ne']
  unfold gas gas2
  rw [← tsum_mul_left]
  unfold wgt at s1 ⊢
  rw [← (s0.mul_left _).tsum_sub s1]
  exact tsum_congr fun q => by rw [add_zero]; ring

/-- **Theorem 8.2 at fixed `N`.** -/
theorem tilt_compare (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ neut S, 0 ≤ B u u) {a : ℝ} (ha : 0 < a) {μ : Measure (S → ℝ)}
    (h : IsPath B a μ) {b : ι → S → ℝ} (s : Finset ι) (hb : ∀ p ∈ s, ∑ i, b p i = 0)
    (ho : ∀ p ∈ s, ∀ q ∈ s, p ≠ q → B (b p) (b q) = 0) {t : ι → ℝ} (ht : ∀ p ∈ s, 0 ≤ t p) {θ : ℝ} (hθ : 0 < θ)
    (h1 : ∀ p ∈ s, t p * B (b p) (b p) ≤ θ) {B₁ : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ} (sB₁ : ∀ u w, B₁ u w = B₁ w u)
    (hB₁ : ∀ u ∈ neut S, 0 ≤ B₁ u u) (hD : ∀ u ∈ neut S, (1 + θ) * B₁ u u ≤ B u u) {v : S → ℝ} (hv : ∑ i, v i = 0) :
    var (neut S) B₁ (push id) (fun _ => villain a) v * ∫ x, Real.exp (-(∑ p ∈ s, t p * (∑ i, b p i * x i) ^ 2) / 2) ∂μ ≤
      ∫ x, (∑ i, v i * x i) ^ 2 * Real.exp (-(∑ p ∈ s, t p * (∑ i, b p i * x i) ^ 2) / 2) ∂μ := by
  obtain ⟨B', c, c0, h2, h3, cF, bF, hF⟩ := tilt_all sB hB ha h s hb ho ht hθ h1
  obtain ⟨F, eF⟩ : ∃ F : (S → ℝ) → ℝ, F = fun x => Real.exp (-(∑ p ∈ s, t p * (∑ i, b p i * x i) ^ 2) / 2) := ⟨_, rfl⟩
  rw [← eF] at cF bF hF ⊢
  have eF' : ∀ x, Real.exp (-(∑ p ∈ s, t p * (∑ i, b p i * x i) ^ 2) / 2) = F x := fun x => by rw [eF]
  simp only [eF']
  have pr := h.1
  have hvN : v ∈ neut S := hv
  have sB' : ∀ u w, B' u w = B' w u := fun u w => by
    rw [h2, h2, sB w u]; congr 1; exact Finset.sum_congr rfl fun q _ => by ring
  have hD' : ∀ u ∈ neut S, B₁ u u ≤ B' u u := fun u hu => by
    have h4 := h3 u hu; have h5 := hD u hu
    exact le_of_mul_le_mul_left (h5.trans h4) (by linarith)
  have hB' : ∀ u ∈ neut S, 0 ≤ B' u u := fun u hu => (hB₁ u hu).trans (hD' u hu)
  have sP := summable_prod_sites (S := S) (f := fun _ => villain a) (fun _ m => (villain_pos a m).le)
    fun _ => villain_summable ha
  have gp := gas_pos hB' (push id) (fun (_ : S) m => (villain_pos a m).le) (fun _ => villain_pos a 0) sP
  obtain ⟨Z, hZ⟩ : ∃ Z, Z = gas (neut S) B' (push id) (fun _ : S => villain a) 0 := ⟨_, rfl⟩
  rw [← hZ] at gp
  obtain ⟨ν, hν⟩ := ring_measure sB₁ hB₁ ha
  have pν : IsPath B₁ a ν := hν
  have prν := pν.1
  have lv := lin_cont v
  have F0 : ∫ x, F x ∂μ = c * Z := by
    have := hF 0 0 (by simp)
    have e : ∀ x : S → ℝ, expo 0 0 x = 1 := fun x => by simp [expo]
    simp only [e, one_mul] at this
    rw [integral_complex_ofReal] at this
    rw [hZ]; exact_mod_cast this
  have iF : Integrable F μ := Integrable.of_bound cF.aestronglyMeasurable 1 (Filter.Eventually.of_forall fun x => by
    rw [Real.norm_eq_abs, abs_of_nonneg (bF x).1]; exact (bF x).2)
  have hs : ∀ ε : ℝ, ∑ i, (ε • v) i = ((0:ℤ):ℝ) := fun ε => by simp [← Finset.mul_sum, hv]
  have re : ∀ (ε : ℝ) x, (expo 0 (ε • v) x).re = Real.cos (ε * ∑ i, v i * x i) := fun ε x => by
    rw [expo_smul, Complex.exp_ofReal_mul_I_re]
  have cm : ∀ ε : ℝ, ∫ x, Real.cos (ε * ∑ i, v i * x i) * F x ∂μ = c * gas (neut S) B' (push id) (fun _ => villain a) (ε • v) := fun ε => by
    have i0 : Integrable (fun x => expo 0 (ε • v) x * (F x : ℂ)) μ :=
      Integrable.of_bound ((expo_cont 0 _).mul (Complex.continuous_ofReal.comp cF)).aestronglyMeasurable 1 (Filter.Eventually.of_forall fun x => by
        rw [norm_mul, expo_norm, one_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (bF x).1]; exact (bF x).2)
    have := congrArg Complex.re (hF _ 0 (hs ε))
    rw [Complex.ofReal_re] at this
    rw [← this]
    refine Eq.trans ?_ (Complex.reCLM.integral_comp_comm i0)
    exact integral_congr_ae (Filter.Eventually.of_forall fun x => by
      simp only [Complex.reCLM_apply, Complex.re_mul_ofReal, re])
  have cn : ∀ ε : ℝ, ∫ x, Real.cos (ε * ∑ i, v i * x i) ∂ν = avg (neut S) B₁ (push id) (fun _ => villain a) (ε • v) := fun ε => by
    have i0 : Integrable (fun x => expo 0 (ε • v) x) ν :=
      Integrable.of_bound (expo_cont 0 _).aestronglyMeasurable 1 (Filter.Eventually.of_forall fun x => (expo_norm _ x).le)
    have := congrArg Complex.re (pν.2.1 _ 0 (hs ε))
    rw [Complex.ofReal_re] at this
    rw [← this]
    refine Eq.trans ?_ (Complex.reCLM.integral_comp_comm i0)
    exact integral_congr_ae (Filter.Eventually.of_forall fun x => by simp only [Complex.reCLM_apply, re])
  have vf := path_var sB₁ hB₁ ha pν hv
  have qF : Integrable (fun x => (∑ i, v i * x i) ^ 2 * F x) μ := (path_sq h hv).mono' (by fun_prop) (Filter.Eventually.of_forall fun x => by
    rw [Real.norm_eq_abs, abs_of_nonneg (mul_nonneg (sq_nonneg _) (bF x).1)]; exact mul_le_of_le_one_right (sq_nonneg _) (bF x).2)
  -- the comparison for small tests
  have key : ∀ ε : ℝ, ε ≠ 0 → (∫ x, (1 - Real.cos (ε * ∑ i, v i * x i)) / ε ^ 2 ∂ν) * ∫ x, F x ∂μ ≤
      (∫ x, (∑ i, v i * x i) ^ 2 * F x ∂μ) / 2 := fun ε hε => by
    have cc := (avg_compare (neut S) sB₁ sB' hB₁ hD' (push id) (f := fun _ : S => villain a) (h := fun _ => villain a)
      (fun _ m => (villain_pos a m).le) (fun _ => villain_pos a 0) (fun _ m => (villain_pos a m).le) (fun _ => villain_pos a 0)
      (fun _ => villain_even a) (fun _ => villain_even a) (fun _ => villain_summable ha) (fun _ => villain_summable ha)
      (fun _ => villain_dominates le_rfl) (ε • v)).1
    have ic : Integrable (fun x : S → ℝ => Real.cos (ε * ∑ i, v i * x i)) ν :=
      Integrable.of_bound (Continuous.aestronglyMeasurable (by fun_prop)) 1 (Filter.Eventually.of_forall fun x => by rw [Real.norm_eq_abs]; exact Real.abs_cos_le_one _)
    have icF : Integrable (fun x : S → ℝ => Real.cos (ε * ∑ i, v i * x i) * F x) μ :=
      iF.mono' (by fun_prop) (Filter.Eventually.of_forall fun x => by
        rw [norm_mul, Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg (bF x).1]
        exact mul_le_of_le_one_left (bF x).1 (Real.abs_cos_le_one _))
    have e2 : 0 < ε ^ 2 := by positivity
    have l2 : ∫ x, (1 - Real.cos (ε * ∑ i, v i * x i)) * F x ∂μ ≤ ∫ x, ε ^ 2 / 2 * ((∑ i, v i * x i) ^ 2 * F x) ∂μ := by
      refine integral_mono ((iF.sub icF).congr (Filter.Eventually.of_forall fun x => by simp only [Pi.sub_apply]; ring)) (qF.const_mul _) fun x => ?_
      have := mul_le_mul_of_nonneg_right (abs_le.1 ((cos_quot (∑ i, v i * x i)).2 ε hε)).2 (bF x).1
      rw [div_mul_eq_mul_div, div_le_iff₀ e2] at this
      beta_reduce; linarith
    rw [integral_const_mul] at l2
    have l3 : ∫ x, (1 - Real.cos (ε * ∑ i, v i * x i)) * F x ∂μ =
        c * Z - c * gas (neut S) B' (push id) (fun _ => villain a) (ε • v) := by
      rw [← F0, ← cm ε, ← integral_sub iF icF]
      exact integral_congr_ae (Filter.Eventually.of_forall fun x => by ring)
    rw [integral_div, integral_sub (integrable_const _) ic, cn, F0]
    simp only [integral_const, probReal_univ, one_smul]
    unfold avg at cc ⊢
    rw [← hZ, div_le_iff₀ gp] at cc
    rw [l3] at l2
    rw [div_mul_eq_mul_div, div_le_iff₀ e2]
    nlinarith
  have M : Tendsto (fun ε : ℝ => ∫ x, (1 - Real.cos (ε * ∑ i, v i * x i)) / ε ^ 2 ∂ν) (𝓝[≠] 0) (𝓝 (∫ x, (∑ i, v i * x i) ^ 2 / 2 ∂ν)) := by
    refine tendsto_integral_filter_of_dominated_convergence (fun x => (∑ i, v i * x i) ^ 2 / 2) ?_ ?_ ((path_sq pν hv).div_const 2) ?_
    · exact Filter.Eventually.of_forall fun ε => Continuous.aestronglyMeasurable (by fun_prop)
    · filter_upwards [self_mem_nhdsWithin] with ε hε
      exact Filter.Eventually.of_forall fun x => (cos_quot _).2 ε hε
    · exact Filter.Eventually.of_forall fun x => (cos_quot _).1
  have := le_of_tendsto (M.mul_const (∫ x, F x ∂μ)) (by filter_upwards [self_mem_nhdsWithin] with ε hε; exact key ε hε)
  rw [integral_div, vf] at this
  linarith
end

end Schmid.Scale
