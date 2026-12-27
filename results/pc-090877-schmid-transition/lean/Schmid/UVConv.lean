import Schmid.UVLimit

/-!
# Convergence of the expectations

`expD K ρ` is the average over `θ` of `E[ρ exp(g ∫₀ᴸ cos)]` in the model with `K` modes, `expL m ρ` is
`E[ρ exp(g a ∑ cos)]` in the lattice model with `2(m+1)` points.

* `exists_limit` : `expD K ρ` converges as `K → ∞`;
* `lattice_sub` : `|expL m ρ - expD (m+1) ρ| → 0`, with an explicit bound.
-/

namespace Schmid.Lat

open MeasureTheory ProbabilityTheory Finset Real Junction Filter Topology

variable {α g M κ L : ℝ} {Ω : Type*} [MeasurableSpace Ω] {ξ : ℕ × Bool → Ω → ℝ} {P : Measure Ω}

/-- Weighted expectation at fixed mean `θ`. -/
noncomputable def expT (g L : ℝ) (S : Finset (ℕ × Bool)) (c : ℝ → ℕ × Bool → ℝ) (ξ : ℕ × Bool → Ω → ℝ)
    (P : Measure Ω) (ρ : Ω → ℝ) (θ : ℝ) : ℝ := ∫ ω, ρ ω * exp (g * cosInt L S c ξ θ ω) ∂P

section general
variable {S : Finset (ℕ × Bool)} {c : ℝ → ℕ × Bool → ℝ} {ρ : Ω → ℝ}

lemma expT_meas (hξ : IIDStd ξ P) (hL : 0 < L) (hc : ∀ p, Measurable fun t => c t p)
    (hρ : Measurable ρ) : Measurable (expT g L S c ξ P ρ) := by
  have := hξ.prob
  have h1 := cosInt_meas (S := S) hL hc hξ.meas
  have h2 : Measurable fun x : ℝ × Ω => ρ x.2 * exp (g * cosInt L S c ξ x.1 x.2) :=
    (hρ.comp measurable_snd).mul (h1.const_mul g).exp
  exact (h2.stronglyMeasurable.integral_prod_right' (ν := P)).measurable

lemma expT_abs (hξ : IIDStd ξ P) (hL : 0 < L) (hg : 0 ≤ g) (hc : ∀ p, Measurable fun t => c t p)
    (hρ0 : ∀ ω, 0 ≤ ρ ω) (ρi : Integrable ρ P) (θ : ℝ) :
    |expT g L S c ξ P ρ θ| ≤ exp (g * L) * ∫ ω, ρ ω ∂P := by
  have h0 : 0 ≤ expT g L S c ξ P ρ θ :=
    integral_nonneg fun ω => mul_nonneg (hρ0 ω) (exp_pos _).le
  rw [abs_of_nonneg h0, ← integral_const_mul]
  refine integral_mono (weighted_integrable hξ hL hg hc ρi θ) (ρi.const_mul _) fun ω => ?_
  change ρ ω * _ ≤ _ * ρ ω
  rw [mul_comm]
  refine mul_le_mul_of_nonneg_right (exp_le_exp.2 ?_) (hρ0 ω)
  exact mul_le_mul_of_nonneg_left ((le_abs_self _).trans (cosInt_le hL hc θ ω)) hg

lemma expT_per : Function.Periodic (expT g L S c ξ P ρ) (2 * π) := by
  intro θ
  have : ∀ ω, cosInt L S c ξ (θ + 2 * π) ω = cosInt L S c ξ θ ω := fun ω => by
    unfold cosInt
    refine intervalIntegral.integral_congr fun t _ => ?_
    beta_reduce
    rw [show θ + 2 * π + ∑ p ∈ S, c t p * ξ p ω = θ + ∑ p ∈ S, c t p * ξ p ω + 2 * π by ring,
      cos_add_two_pi]
  simp only [expT, this]

lemma mean_sub_le {f h : ℝ → ℝ} (hf : Measurable f) (hh : Measurable h) {C : ℝ}
    (hfC : ∀ x, |f x| ≤ C) (hhC : ∀ x, |h x| ≤ C) {b : ℝ} (hb : ∀ x, |f x - h x| ≤ b) :
    |mean f - mean h| ≤ b := by
  have i1 : IntegrableOn f (Set.Icc 0 (2 * π)) :=
    Integrable.of_bound hf.aestronglyMeasurable C (Eventually.of_forall hfC)
  have i2 : IntegrableOn h (Set.Icc 0 (2 * π)) :=
    Integrable.of_bound hh.aestronglyMeasurable C (Eventually.of_forall hhC)
  have pi0 := pi_pos
  rw [mean, mean, ← mul_sub, ← integral_sub i1 i2, abs_mul, abs_of_pos (by positivity)]
  have s2 := norm_setIntegral_le_of_norm_le_const (μ := volume) (s := Set.Icc 0 (2 * π))
    (f := fun u => f u - h u) (C := b) (by rw [Real.volume_Icc]; exact ENNReal.ofReal_lt_top)
    fun u _ => hb u
  have : (volume : Measure ℝ).real (Set.Icc 0 (2 * π)) = 2 * π := by simp [pi0.le]
  rw [Real.norm_eq_abs, this] at s2
  calc _ ≤ (2 * π)⁻¹ * (b * (2 * π)) := mul_le_mul_of_nonneg_left s2 (by positivity)
    _ = _ := by field_simp

end general

/-- Expectation in the model with `K` modes. -/
noncomputable def expD (α g M κ L : ℝ) (ξ : ℕ × Bool → Ω → ℝ) (P : Measure Ω) (K : ℕ) (ρ : Ω → ℝ) : ℝ :=
  mean (expT g L (modes K) (cC α M κ L K) ξ P ρ)

/-- The constant of `cos_compare`. -/
noncomputable def kst (g L : ℝ) (P : Measure Ω) (ρ : Ω → ℝ) : ℝ :=
  g * exp (g * L) * (L * (∫ ω, ρ ω ^ 2 ∂P + 1) / 2)

lemma cosInt_extend {K K' : ℕ} (hK : K ≤ K') (θ : ℝ) (ω : Ω) :
    cosInt L (modes K) (cC α M κ L K) ξ θ ω = cosInt L (modes K') (cC α M κ L K) ξ θ ω := by
  unfold cosInt
  refine intervalIntegral.integral_congr fun t _ => ?_
  beta_reduce
  congr 2
  refine sum_subset (fun p hp => ?_) fun p _ hp => ?_
  · simp only [modes, mem_product, mem_range, mem_univ, and_true] at hp ⊢; omega
  · simp only [modes, mem_product, mem_range, mem_univ, and_true] at hp
    rw [cC, ite_eq_right (by omega), zero_mul]

lemma expD_sub (h : JP α g M κ L) (hξ : IIDStd ξ P) {ρ : Ω → ℝ} (hρm : Measurable ρ)
    (hρ0 : ∀ ω, 0 ≤ ρ ω) (hρ2 : MemLp ρ 2 P) {K K' : ℕ} (hK : K ≤ K') :
    |expD α g M κ L ξ P K ρ - expD α g M κ L ξ P K' ρ| ≤ kst g L P ρ * √(dC α M κ L K) := by
  have := hξ.prob
  have ρi : Integrable ρ P := hρ2.integrable (by norm_num)
  have e : expT g L (modes K) (cC α M κ L K) ξ P ρ = expT g L (modes K') (cC α M κ L K) ξ P ρ := by
    funext θ; simp only [expT, cosInt_extend hK]
  rw [expD, expD, e]
  refine mean_sub_le (expT_meas hξ h.hL (cC_meas K) hρm) (expT_meas hξ h.hL (cC_meas K') hρm)
    (expT_abs hξ h.hL h.hg (cC_meas K) hρ0 ρi) (expT_abs hξ h.hL h.hg (cC_meas K') hρ0 ρi) fun θ => ?_
  refine (cos_compare hξ h.hL h.hg (cC_meas K) (cC_meas K') (cC_bdd h K) (cC_bdd h K')
    (dC_pos K) (fun t _ => cC_dist h hK t) hρ0 hρ2 θ).trans_eq ?_
  unfold kst; ring

/-- **The ultraviolet limit of the mode model exists.** -/
theorem exists_limit (h : JP α g M κ L) (hξ : IIDStd ξ P) {ρ : Ω → ℝ} (hρm : Measurable ρ)
    (hρ0 : ∀ ω, 0 ≤ ρ ω) (hρ2 : MemLp ρ 2 P) :
    ∃ l, Tendsto (fun K => expD α g M κ L ξ P K ρ) atTop (𝓝 l) := by
  refine cauchySeq_tendsto_of_complete (cauchySeq_of_le_tendsto_0
    (fun K => 2 * (kst g L P ρ * √(dC α M κ L K))) (fun n m N hn hm => ?_) ?_)
  · have a := expD_sub h hξ hρm hρ0 hρ2 hn
    have b := expD_sub h hξ hρm hρ0 hρ2 hm
    rw [Real.dist_eq]
    rw [abs_sub_comm] at a
    have := abs_sub_le (expD α g M κ L ξ P n ρ) (expD α g M κ L ξ P N ρ) (expD α g M κ L ξ P m ρ)
    linarith
  · have := (((continuous_sqrt.tendsto 0).comp (dC_lim h)).const_mul (kst g L P ρ)).const_mul 2
    simpa using this

/-! ### The lattice model -/

/-- Expectation in the lattice model with `2(m+1)` points. -/
noncomputable def expL (α g M κ L : ℝ) (ξ : ℕ × Bool → Ω → ℝ) (P : Measure Ω) (m : ℕ) (ρ : Ω → ℝ) : ℝ :=
  ∫ ω, ρ ω * pot (g * (L / (2 * ((m + 1 : ℕ) : ℝ)))) (proc (m + 1) α M κ L (eps m) ξ ω) ∂P

/-- Riemann sums are integrals of step functions. -/
lemma step_integral {G : ℕ → ℝ} (hG : ∀ j, |G j| ≤ 1) {a : ℝ} (ha : 0 < a) (N : ℕ) :
    ∫ t in (0:ℝ)..(N * a), G ⌊t / a⌋₊ = a * ∑ j ∈ range N, G j := by
  have hm : Measurable fun t : ℝ => G ⌊t / a⌋₊ :=
    (measurable_from_top (f := G)).comp (Nat.measurable_floor.comp (measurable_id.div_const _))
  have h := intervalIntegral.sum_integral_adjacent_intervals (μ := volume) (n := N)
    (f := fun t : ℝ => G ⌊t / a⌋₊) (a := fun j : ℕ => (j : ℝ) * a) fun j _ =>
      ii_of_bdd hm (fun t => hG _) _ _
  simp only [Nat.cast_zero, zero_mul] at h
  rw [← h, mul_sum]
  refine sum_congr rfl fun j _ => ?_
  have hle : (j : ℝ) * a ≤ ((j + 1 : ℕ) : ℝ) * a := by push_cast; nlinarith
  rw [intervalIntegral.integral_of_le hle, integral_Ioc_eq_integral_Ioo]
  have : ∀ t ∈ Set.Ioo ((j : ℝ) * a) (((j + 1 : ℕ) : ℝ) * a), G ⌊t / a⌋₊ = G j := by
    intro t ht
    congr 1
    rw [Nat.floor_eq_iff (div_nonneg ((by positivity : (0:ℝ) ≤ j * a).trans ht.1.le) ha.le)]
    have h2 := ht.2
    push_cast at h2
    exact ⟨(le_div_iff₀ ha).2 ht.1.le, (div_lt_iff₀ ha).2 h2⟩
  rw [setIntegral_congr_fun measurableSet_Ioo this]
  simp only [integral_const, MeasurableSet.univ, measureReal_restrict_apply, Set.univ_inter,
    Real.volume_real_Ioo_of_le hle, smul_eq_mul]
  push_cast; ring

lemma pot_eq (h : JP α g M κ L) (m : ℕ) (ω : Ω) :
    pot (g * (L / (2 * ((m + 1 : ℕ) : ℝ)))) (proc (m + 1) α M κ L (eps m) ξ ω) =
      exp (g * cosInt L (modes (m + 1)) (cL α M κ L m) ξ
        (tau (m + 1) α M κ L (eps m) 0 * ξ (0, false) ω) ω) := by
  have hm : (0:ℝ) < ((m + 1 : ℕ) : ℝ) := by positivity
  have ha : 0 < L / (2 * ((m + 1 : ℕ) : ℝ)) := by have := h.hL; positivity
  have e : cosInt L (modes (m + 1)) (cL α M κ L m) ξ
      (tau (m + 1) α M κ L (eps m) 0 * ξ (0, false) ω) ω = L / (2 * ((m + 1 : ℕ) : ℝ)) *
      ∑ j ∈ range (2 * (m + 1)), cos (proc (m + 1) α M κ L (eps m) ξ ω (j : ZMod (2 * (m + 1)))) := by
    rw [← step_integral (G := fun j : ℕ => cos (proc (m + 1) α M κ L (eps m) ξ ω
      (j : ZMod (2 * (m + 1))))) (fun j => abs_cos_le_one _) ha]
    have e1 : ((2 * (m + 1) : ℕ) : ℝ) * (L / (2 * ((m + 1 : ℕ) : ℝ))) = L := by
      push_cast; field_simp
    rw [e1, cosInt]
    refine intervalIntegral.integral_congr fun t _ => ?_
    beta_reduce
    congr 1
    set j := ⌊t / (L / (2 * ((m + 1 : ℕ) : ℝ)))⌋₊ with hj
    have tr : ∀ p : ℕ × Bool, coef (m + 1) α M κ L (eps m) (j : ZMod (2 * (m + 1))) p =
        tau (m + 1) α M κ L (eps m) p.1 * trig p.2 (freq L p.1 * stp L (m + 1) t) := by
      intro p
      have ang : (2 * π * p.1 * j / (2 * (m + 1)) : ℝ) = freq L p.1 * stp L (m + 1) t := by
        unfold stp freq; rw [← hj]
        have := h.hL.ne'
        push_cast; field_simp
      have a1 := cs_int (N := 2 * (m + 1)) p.1 j
      have a2 := sn_int (N := 2 * (m + 1)) p.1 j
      push_cast at a1 a2
      rw [ang] at a1 a2
      rw [coef, a1, a2]; rfl
    rw [proc, sum_modes, sum_modes, sum_range_succ', sum_range_succ' (n := m + 1)]
    have z1 : cL α M κ L m t (0, false) = 0 := by simp [cL]
    have z2 : cL α M κ L m t (0, true) = 0 := by simp [cL]
    have z3 : coef (m + 1) α M κ L (eps m) (j : ZMod (2 * (m + 1))) (0, false) =
        tau (m + 1) α M κ L (eps m) 0 := by rw [tr]; simp [trig, freq]
    have z4 : coef (m + 1) α M κ L (eps m) (j : ZMod (2 * (m + 1))) (0, true) = 0 := by
      rw [tr]; simp [trig, freq]
    rw [z1, z2, z3, z4]
    have : ∀ k ∈ range (m + 1), (cL α M κ L m t (k + 1, false) * ξ (k + 1, false) ω +
        cL α M κ L m t (k + 1, true) * ξ (k + 1, true) ω) =
        coef (m + 1) α M κ L (eps m) (j : ZMod (2 * (m + 1))) (k + 1, false) * ξ (k + 1, false) ω +
        coef (m + 1) α M κ L (eps m) (j : ZMod (2 * (m + 1))) (k + 1, true) * ξ (k + 1, true) ω := by
      intro k hk
      have hk' : 1 ≤ k + 1 ∧ k + 1 ≤ m + 1 := by have := mem_range.1 hk; omega
      rw [tr, tr, cL, cL, ite_eq_left hk', ite_eq_left hk']
    rw [sum_congr rfl this]; ring
  rw [e, pot, ← sum_range_zmod]
  congr 1; ring

/-- The modes other than the zero mode. -/
def rest (m : ℕ) : Finset (ℕ × Bool) := (modes (m + 1)).erase (0, false)

/-- The zero mode is integrated separately. -/
lemma expL_eq (h : JP α g M κ L) (hξ : IIDStd ξ P) (m : ℕ) {r : (rest m → ℝ) → ℝ} (hr : Measurable r)
    (ρi : Integrable (fun ω => r fun p => ξ p ω) P) :
    expL α g M κ L ξ P m (fun ω => r fun p => ξ p ω) =
      ∫ x, expT g L (modes (m + 1)) (cL α M κ L m) ξ P (fun ω => r fun p => ξ p ω)
        (tau (m + 1) α M κ L (eps m) 0 * x) ∂(gaussianReal 0 1) := by
  have hP := hξ.prob
  set s := tau (m + 1) α M κ L (eps m) 0 with hs
  let U : Ω → rest m → ℝ := fun ω p => ξ p ω
  have Um : Measurable U := measurable_pi_lambda _ fun p => hξ.meas p
  let Φ : ℝ × (rest m → ℝ) → ℝ := fun z => r z.2 * exp (g * cosInt L (univ : Finset (rest m))
    (fun t p => cL α M κ L m t p) (fun p u => u p) z.1 z.2)
  have Φm : Measurable Φ := by
    have h1 := cosInt_meas (S := (univ : Finset (rest m))) (c := fun t p => cL α M κ L m t p)
      (ξ := fun p (u : rest m → ℝ) => u p) h.hL (fun p => cL_meas m p) (fun p => measurable_pi_apply p)
    exact (hr.comp measurable_snd).mul (h1.const_mul g).exp
  have key : ∀ θ ω, r (fun p => ξ p ω) * exp (g * cosInt L (modes (m + 1)) (cL α M κ L m) ξ θ ω) =
      Φ (θ, U ω) := by
    intro θ ω
    simp only [Φ, U]
    congr 3
    unfold cosInt
    refine intervalIntegral.integral_congr fun t _ => ?_
    simp only []
    congr 2
    rw [sum_coe_sort (rest m) fun p => cL α M κ L m t p * ξ p ω, rest]
    refine (sum_erase _ ?_).symm
    simp [cL]
  have ind : IndepFun (ξ (0, false)) U P := by
    have h1 := hξ.indep.indepFun_finset {(0, false)} (rest m) (by simp [rest]) hξ.meas
    exact h1.comp (φ := fun (v : ({(0, false)} : Finset (ℕ × Bool)) → ℝ) => v ⟨(0, false), by simp⟩)
      (ψ := id) (measurable_pi_apply _) measurable_id
  have lawp := (indepFun_iff_map_prod_eq_prod_map_map (hξ.meas _).aemeasurable Um.aemeasurable).1 ind
  rw [hξ.law] at lawp
  have PU : IsProbabilityMeasure (P.map U) := Measure.isProbabilityMeasure_map Um.aemeasurable
  have Ψm : Measurable fun z : ℝ × (rest m → ℝ) => Φ (s * z.1, z.2) :=
    Φm.comp ((measurable_fst.const_mul s).prodMk measurable_snd)
  have pm : Measurable fun ω => (ξ (0, false) ω, U ω) := (hξ.meas _).prodMk Um
  have e1 : expL α g M κ L ξ P m (fun ω => r fun p => ξ p ω) =
      ∫ ω, Φ (s * ξ (0, false) ω, U ω) ∂P := by
    unfold expL
    refine integral_congr_ae (Eventually.of_forall fun ω => ?_)
    simp only []
    rw [pot_eq h, key]
  -- integrability
  have Ri : Integrable r (P.map U) :=
    (integrable_map_measure hr.aestronglyMeasurable Um.aemeasurable).2 ρi
  have Ψi : Integrable (fun z : ℝ × (rest m → ℝ) => Φ (s * z.1, z.2))
      ((gaussianReal 0 1).prod (P.map U)) := by
    have R2 : Integrable (fun z : ℝ × (rest m → ℝ) => r z.2) ((gaussianReal 0 1).prod (P.map U)) :=
      Ri.comp_snd _
    have h1 := cosInt_meas (S := (univ : Finset (rest m))) (c := fun t p => cL α M κ L m t p)
      (ξ := fun p (u : rest m → ℝ) => u p) h.hL (fun p => cL_meas m p) (fun p => measurable_pi_apply p)
    have h2 : Measurable fun z : ℝ × (rest m → ℝ) => exp (g * cosInt L (univ : Finset (rest m))
      (fun t p => cL α M κ L m t p) (fun p u => u p) (s * z.1) z.2) :=
      ((h1.comp ((measurable_fst.const_mul s).prodMk measurable_snd)).const_mul g).exp
    have hb : ∀ z : ℝ × (rest m → ℝ), ‖exp (g * cosInt L (univ : Finset (rest m))
      (fun t p => cL α M κ L m t p) (fun p u => u p) (s * z.1) z.2)‖ ≤ exp (g * L) := fun z => by
      rw [Real.norm_of_nonneg (exp_pos _).le]
      exact exp_le_exp.2 (mul_le_mul_of_nonneg_left ((le_abs_self _).trans
        (cosInt_le h.hL (fun p : rest m => cL_meas m p) _ _)) h.hg)
    exact R2.mul_bdd h2.aestronglyMeasurable (Eventually.of_forall hb)
  rw [e1, ← integral_map (f := fun z : ℝ × (rest m → ℝ) => Φ (s * z.1, z.2)) pm.aemeasurable
    Ψm.aestronglyMeasurable, lawp, integral_prod _ Ψi]
  refine integral_congr_ae (Eventually.of_forall fun x => ?_)
  simp only [expT, key]
  exact integral_map Um.aemeasurable
    (Φm.comp (measurable_const.prodMk measurable_id)).aestronglyMeasurable

/-- Rate for the zero mode. -/
noncomputable def qz (α M κ L : ℝ) (m : ℕ) : ℝ :=
  √(exp ((2 * π / tau (m + 1) α M κ L (eps m) 0) ^ 2) - 1) + eps m

lemma qz_lim (h : JP α g M κ L) : Tendsto (qz α M κ L) atTop (𝓝 0) := by
  have hL := h.hL
  have e : ∀ m : ℕ, (2 * π / tau (m + 1) α M κ L (eps m) 0) ^ 2 = 4 * π ^ 2 * L * eps m := by
    intro m
    rw [tau_zero h, div_pow, sq_sqrt (by positivity), eps]; field_simp; norm_num
  have h1 : Tendsto (fun m : ℕ => √(exp (4 * π ^ 2 * L * eps m) - 1)) atTop (𝓝 0) := by
    have : Continuous fun x : ℝ => √(exp (4 * π ^ 2 * L * x) - 1) := by fun_prop
    have := (this.tendsto 0).comp eps_lim
    simp only [mul_zero, exp_zero, sub_self, sqrt_zero] at this
    exact this
  have := h1.add eps_lim
  rw [add_zero] at this
  refine this.congr fun m => ?_
  rw [qz, e]

/-- **Lattice and mode model have the same ultraviolet limit.** -/
theorem lattice_sub (h : JP α g M κ L) (hξ : IIDStd ξ P) (m : ℕ) {r : (rest m → ℝ) → ℝ}
    (hr : Measurable r) (hr0 : ∀ u, 0 ≤ r u) {ρ : Ω → ℝ} (hρ : ρ = fun ω => r fun p => ξ p ω)
    (hρ2 : MemLp ρ 2 P) :
    |expL α g M κ L ξ P m ρ - expD α g M κ L ξ P (m + 1) ρ| ≤
      exp (g * L) * (∫ ω, ρ ω ∂P) * qz α M κ L m + kst g L P ρ * √(dL α M κ L m) := by
  have hP := hξ.prob
  have ρi : Integrable ρ P := hρ2.integrable (by norm_num)
  have hρ0 : ∀ ω, 0 ≤ ρ ω := fun ω => by rw [hρ]; exact hr0 _
  have hρm : Measurable ρ := by
    rw [hρ]; exact hr.comp (measurable_pi_lambda _ fun p => hξ.meas p)
  have e := expL_eq h hξ m hr (by rw [← hρ]; exact ρi)
  rw [← hρ] at e
  have hs : 0 < tau (m + 1) α M κ L (eps m) 0 := by
    rw [tau_zero h]; have := h.hL; positivity
  have q0 : 0 < qz α M κ L m := add_pos_of_nonneg_of_pos (sqrt_nonneg _) (eps_pos m)
  have hq : exp ((2 * π / tau (m + 1) α M κ L (eps m) 0) ^ 2) - 1 ≤ qz α M κ L m ^ 2 := by
    have h1 : 0 ≤ exp ((2 * π / tau (m + 1) α M κ L (eps m) 0) ^ 2) - 1 := by
      have := one_le_exp (sq_nonneg (2 * π / tau (m + 1) α M κ L (eps m) 0)); linarith
    rw [← sq_sqrt h1]
    have := eps_pos m
    exact pow_le_pow_left₀ (sqrt_nonneg _) (by unfold qz; linarith) 2
  have w := wrap (expT_meas (g := g) (S := modes (m + 1)) hξ h.hL (cL_meas (α := α) (M := M) (κ := κ) (L := L) m) hρm)
    expT_per (expT_abs hξ h.hL h.hg (cL_meas (α := α) (M := M) (κ := κ) (L := L) m) hρ0 ρi) hs q0 hq
  rw [← e] at w
  have c : |mean (expT g L (modes (m + 1)) (cL α M κ L m) ξ P ρ) - expD α g M κ L ξ P (m + 1) ρ| ≤
      kst g L P ρ * √(dL α M κ L m) := by
    refine mean_sub_le (expT_meas hξ h.hL (cL_meas m) hρm) (expT_meas hξ h.hL (cC_meas (m + 1)) hρm)
      (expT_abs hξ h.hL h.hg (cL_meas m) hρ0 ρi) (expT_abs hξ h.hL h.hg (cC_meas (m + 1)) hρ0 ρi)
      fun θ => ?_
    refine (cos_compare hξ h.hL h.hg (cL_meas m) (cC_meas (m + 1)) (cL_bdd h m) (cC_bdd h (m + 1))
      (dL_pos m) (fun t ht => cL_dist h m ht) hρ0 hρ2 θ).trans_eq ?_
    unfold kst; ring
  exact (abs_sub_le _ _ _).trans (add_le_add w c)

end Schmid.Lat
