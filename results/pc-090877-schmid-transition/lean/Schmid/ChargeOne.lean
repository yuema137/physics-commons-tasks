import Schmid.WardPoly
import Schmid.LimitState

/-!
# Section 7: charge one

`charge_one`: `E_*[e^{iφ(v)}] = C` for every trigonometric density of charge one.
`cor72`: `P_*(φ_k = 0 for all k ≠ 0) ≥ C`.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel MvPolynomial

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

section
variable {d a : ℝ} {μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)} {l : Filter ℕ} {Q : ProbabilityMeasure Om}

/-- Power series in the test. -/
lemma ev_series (h : IsLim d a μ l Q) (v₀ J : ℕ) (c : ℤ → ℂ)
    (H : ∀ m : ℕ, 1 ≤ m → ∫ ω, ω 0 ^ v₀ * (Complex.I * ph J c ω) ^ m ∂(Q : Measure Om) = 0) :
    ∫ ω, ev v₀ J c ω ∂(Q : Measure Om) = ∫ ω, ω 0 ^ v₀ ∂(Q : Measure Om) := by
  have cp := (ph_gr J c).1
  have gb : Gr fun ω => ((‖ω 0 ^ v₀‖ * Real.exp ‖Complex.I * ph J c ω‖ : ℝ) : ℂ) := by
    have g1 := (Gr.coord 0).pow v₀
    obtain ⟨c1, J1, t1, C1, t0, C0, b1⟩ := g1
    have cn0 : 0 ≤ cn J c := Finset.sum_nonneg fun _ _ => norm_nonneg _
    refine ⟨by fun_prop, max J1 J, t1 + cn J c, C1, by linarith, C0, fun ω => ?_⟩
    beta_reduce
    rw [Complex.norm_real, Real.norm_of_nonneg (by positivity), add_mul, Real.exp_add, ← mul_assoc]
    refine mul_le_mul ((b1 ω).trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 (mul_le_mul_of_nonneg_left (Gs_mono (le_max_left _ _) ω) t0)) C0))
      (Real.exp_le_exp.2 ?_) (Real.exp_pos _).le (by positivity)
    rw [norm_mul, Complex.norm_I, one_mul]
    exact (ph_le J c ω).trans (mul_le_mul_of_nonneg_left (Gs_mono (le_max_right _ _) ω) cn0)
  have ib := (lim_int h gb).re
  have s := hasSum_integral_of_dominated_convergence (μ := (Q : Measure Om))
    (F := fun (m : ℕ) (ω : Om) => ω 0 ^ v₀ * ((Complex.I * ph J c ω) ^ m / (m.factorial : ℂ))) (f := ev v₀ J c)
    (fun (m : ℕ) (ω : Om) => ‖ω 0 ^ v₀‖ * (‖Complex.I * ph J c ω‖ ^ m / (m.factorial : ℝ)))
    (fun m => (by fun_prop : Continuous fun ω : Om => ω 0 ^ v₀ * ((Complex.I * ph J c ω) ^ m / (m.factorial : ℂ))).aestronglyMeasurable)
    (fun m => Eventually.of_forall fun ω => by
      rw [norm_mul, norm_div, norm_pow (Complex.I * ph J c ω), Complex.norm_natCast])
    (Eventually.of_forall fun ω => (Real.summable_pow_div_factorial _).mul_left _)
    (by
      refine ib.congr (Eventually.of_forall fun ω => ?_)
      beta_reduce
      rw [tsum_mul_left, Real.exp_eq_exp_ℝ, NormedSpace.exp_eq_tsum_div]; exact Complex.ofReal_re _)
    (Eventually.of_forall fun ω => by
      unfold ev
      rw [Complex.exp_eq_exp_ℂ]
      exact (NormedSpace.expSeries_div_hasSum_exp (Complex.I * ph J c ω)).mul_left _)
  rw [← s.tsum_eq, tsum_eq_single 0]
  · refine integral_congr_ae (Eventually.of_forall fun ω => ?_); simp
  · intro m hm
    have := H m (by omega)
    simp only [div_eq_mul_inv, ← mul_assoc]
    rw [integral_mul_const, this, zero_mul]

/-- **Proposition 7.1** for trigonometric densities. The constant depends on `d` only. -/
theorem charge_one {d : ℝ} (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ C : ℝ, 0 < a₀ ∧ 0 < C ∧ ∀ a, a₀ ≤ a →
    ∀ (μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)) (l : Filter ℕ) (Q : ProbabilityMeasure Om), IsLim d a μ l Q →
    (∀ p : Modes ℂ, ∫ ω, ω 0 * th ω p ∂(Q : Measure Om) = C * constantCoeff p) ∧
    ∀ (J : ℕ) (c : ℤ → ℂ), ∫ ω, ev 1 J c ω ∂(Q : Measure Om) = C := by
  obtain ⟨a₁, ha₁, W⟩ := ward_poly hd hd1
  obtain ⟨a₂, C₂, ha₂, hC₂, S⟩ := limit_state d hd hd1
  obtain ⟨⟨C, hC1, -, hC3⟩, -⟩ := S (fun _ _ => 0) _ smooth_zero.1 smooth_zero.2 _ _ _ (isTest_trigF 1 0 fun _ => 0)
  have C0 := hC3 ⟨1, by norm_num⟩
  refine ⟨max a₁ a₂, C, lt_max_of_lt_left ha₁, C0, fun a ha μ l Q h => ?_⟩
  have int : ∀ q : Modes ℂ, Integrable (fun ω => ω 0 * th ω q) (Q : Measure Om) := fun q => lim_int h ((Gr.coord 0).mul (th_gr q))
  have m1 : ∫ ω, ω 0 ∂(Q : Measure Om) = C := by
    have t := lim_avg h 1 0 (c := fun _ => 0) (fun k => by simp)
    have t' := ((hC1 a ((le_max_right _ _).trans ha)).comp ((tendsto_add_atTop_nat 3).mono_left h.2.1)).ofReal
    have nb := h.1
    have e := tendsto_nhds_unique t (by push_cast; exact t')
    rw [← e]
    exact integral_congr_ae (Eventually.of_forall fun ω => by simp [ev, ph, md])
  obtain ⟨M, hM⟩ : ∃ M : Modes ℂ →ₗ[ℂ] ℂ, ∀ p, M p = ∫ ω, ω 0 * th ω p ∂(Q : Measure Om) :=
    ⟨{ toFun := fun p => ∫ ω, ω 0 * th ω p ∂(Q : Measure Om)
       map_add' := fun p q => by simp only [map_add, mul_add]; exact integral_add (int p) (int q)
       map_smul' := fun z p => by
        simp only [map_smul, smul_eq_mul, RingHom.id_apply, mul_left_comm _ z]; exact integral_const_mul _ _ }, fun _ => rfl⟩
  have key : ∀ p, ∫ ω, ω 0 * th ω p ∂(Q : Measure Om) = C * constantCoeff p := by
    intro p
    rw [← hM]
    have := ward_solution (K := ℂ) (v₀ := 1) (d := d) (by exact_mod_cast hd.ne') (fun j e => by
        have e' : d = (j:ℝ) ^ 2 := by
          rw [one_pow, mul_one] at e; exact_mod_cast e
        rcases Nat.eq_zero_or_pos j with h | h
        · subst h; simp at e'; linarith
        · have : (1:ℝ) ≤ j := by exact_mod_cast h
          nlinarith) M
      (fun n hn p => by
        have := (W a ((le_max_left _ _).trans ha) μ l Q h 1 n hn p).1
        rw [hM]; simpa only [pow_one, Nat.cast_one] using this)
      (fun n hn p => by
        have := (W a ((le_max_left _ _).trans ha) μ l Q h 1 n hn p).2
        rw [hM]; simpa only [pow_one, Nat.cast_one] using this) p
    rw [this, hM]; simp only [map_one, mul_one, m1]
  refine ⟨key, fun J c => ?_⟩
  rw [ev_series h 1 J c fun m hm => ?_]
  · simpa only [pow_one] using m1
  · simp only [pow_one, ← th_lf, ← map_pow]; rw [key, map_pow]
    have : constantCoeff (lf J c) = 0 := by
      unfold lf; rw [map_sum]
      refine Finset.sum_eq_zero fun k _ => ?_
      rw [map_mul]
      have : constantCoeff (mode (-k) : Modes ℂ) = 0 := by unfold mode; split_ifs <;> simp
      rw [this, mul_zero]
    rw [this, zero_pow (by omega), mul_zero]

/-- Averages of a character along `j / √n`, `j < n`. -/
noncomputable def Av (n : ℕ) (x : ℝ) : ℂ := (n:ℂ)⁻¹ * ∑ j ∈ range n, Complex.exp (Complex.I * (((j / √n : ℝ) : ℂ) * x))

lemma Av_norm (n : ℕ) (x : ℝ) : ‖Av n x‖ ≤ 1 := by
  unfold Av
  rw [norm_mul, norm_inv, Complex.norm_natCast]
  have : ‖∑ j ∈ range n, Complex.exp (Complex.I * (((j / √n : ℝ) : ℂ) * x))‖ ≤ n := by
    refine (norm_sum_le _ _).trans ?_
    rw [Finset.sum_congr rfl fun (j : ℕ) _ => show ‖Complex.exp (Complex.I * ((((j:ℝ) / √n : ℝ) : ℂ) * x))‖ = 1 by
      rw [mul_comm, ← Complex.ofReal_mul]; exact Complex.norm_exp_ofReal_mul_I _]
    simp
  rcases Nat.eq_zero_or_pos n with h | h
  · subst h; simp
  · have hn : (0:ℝ) < n := by exact_mod_cast h
    rw [inv_mul_le_iff₀ hn, mul_one]; exact this

lemma Av_tendsto (x : ℝ) : Tendsto (fun n => Av n x) atTop (𝓝 (if x = 0 then 1 else 0)) := by
  split_ifs with hx
  · subst hx
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with n hn
    have : (n:ℂ) ≠ 0 := by exact_mod_cast (by omega : n ≠ 0)
    unfold Av; simp [this]
  · have hs : Tendsto (fun n : ℕ => √(n:ℝ)) atTop atTop := Real.tendsto_sqrt_atTop.comp tendsto_natCast_atTop_atTop
    have ax := abs_pos.2 hx
    refine squeeze_zero_norm' (a := fun n : ℕ => (Real.pi / |x|) / √n) ?_ (tendsto_const_nhds.div_atTop hs)
    filter_upwards [eventually_ge_atTop 1, hs.eventually_ge_atTop (|x| / (Real.pi / 2))] with n hn hb
    have hpi := Real.pi_pos
    have n0 : (0:ℝ) < n := by exact_mod_cast hn
    have s0 : 0 < √(n:ℝ) := Real.sqrt_pos.2 n0
    have ss : √(n:ℝ) * √n = n := Real.mul_self_sqrt n0.le
    obtain ⟨y, hy⟩ : ∃ y : ℝ, y = x / √n := ⟨_, rfl⟩
    have ay : |y| = |x| / √n := by rw [hy, abs_div, abs_of_pos s0]
    have y1 : |y| ≤ Real.pi / 2 := by
      rw [ay, div_le_iff₀ s0]; rw [div_le_iff₀ (by positivity)] at hb; linarith
    have sy : 2 / Real.pi * |y| ≤ |Real.sin y| := by
      have := Real.mul_le_sin (abs_nonneg y) y1
      refine this.trans ((le_abs_self _).trans (le_of_eq ?_))
      rcases abs_cases y with ⟨e, -⟩ | ⟨e, -⟩ <;> rw [e]
      rw [Real.sin_neg, abs_neg]
    obtain ⟨z, hz⟩ : ∃ z, z = Complex.exp (Complex.I * y) := ⟨_, rfl⟩
    have im : |Real.sin y| ≤ ‖z - 1‖ := by
      refine le_trans (le_of_eq ?_) (Complex.abs_im_le_norm _)
      rw [hz, mul_comm, Complex.sub_im, Complex.exp_ofReal_mul_I_im]; simp
    have py : 0 < 2 / Real.pi * |y| := by rw [ay]; positivity
    have z1 : 0 < ‖z - 1‖ := py.trans_le (sy.trans im)
    have zz : z ≠ 1 := fun h => by rw [h, sub_self, norm_zero] at z1; exact lt_irrefl _ z1
    have nz : ‖z‖ = 1 := by rw [hz, mul_comm]; exact Complex.norm_exp_ofReal_mul_I _
    have e : Av n x = (n:ℂ)⁻¹ * ((z ^ n - 1) / (z - 1)) := by
      unfold Av; rw [← geom_sum_eq zz]; congr 1
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [hz, ← Complex.exp_nat_mul, hy]; congr 1; push_cast; ring
    rw [e, norm_mul, norm_inv, Complex.norm_natCast, norm_div]
    have num : ‖z ^ n - 1‖ ≤ 2 := (norm_sub_le _ _).trans (by rw [norm_pow, nz]; norm_num)
    calc _ ≤ (n:ℝ)⁻¹ * (2 / (2 / Real.pi * |y|)) := by
          refine mul_le_mul_of_nonneg_left ?_ (by positivity)
          exact div_le_div₀ (by norm_num) num py (sy.trans im)
      _ = _ := by
          rw [ay]
          have h2 : (n:ℝ)⁻¹ = (√n)⁻¹ * (√n)⁻¹ := by rw [← mul_inv, ss]
          rw [h2]; field_simp

/-- Averaging over the direction `c'`. -/
lemma avg_step (h : IsLim d a μ l Q) {J : ℕ} {C : ℂ} {A : Set Om} (hA : MeasurableSet A)
    (H : ∀ c : ℤ → ℂ, Rl c → ∫ ω in A, ev 1 J c ω ∂(Q : Measure Om) = C) {c' : ℤ → ℂ} (hc' : Rl c') :
    ∀ c : ℤ → ℂ, Rl c → ∫ ω in A ∩ {ω | ph J c' ω = 0}, ev 1 J c ω ∂(Q : Measure Om) = C := by
  intro c hc
  have hB : MeasurableSet {ω : Om | ph J c' ω = 0} := (isClosed_eq (ph_gr J c').1 continuous_const).measurableSet
  have sup := ae_restrict_of_ae (s := A) (support h)
  have ec := (ev_gr 1 J c).1
  have cp := (ph_gr J c').1
  have t := tendsto_integral_of_dominated_convergence (μ := (Q : Measure Om).restrict A) (F := fun n ω => ev 1 J c ω * Av n (ph J c' ω).re)
    (f := fun ω => ev 1 J c ω * if (ph J c' ω).re = 0 then 1 else 0) (fun _ => 1)
    (fun n => by
      unfold Av
      exact (by fun_prop : Continuous fun ω => ev 1 J c ω * ((n:ℂ)⁻¹ * ∑ j ∈ range n, Complex.exp (Complex.I * (((j / √n : ℝ) : ℂ) * (ph J c' ω).re)))).aestronglyMeasurable)
    (integrable_const _)
    (fun n => by
      filter_upwards [sup] with ω hω
      rw [norm_mul, ev_norm hc hω.1 hω.2, one_mul]; exact Av_norm _ _)
    (Eventually.of_forall fun ω => (Av_tendsto _).const_mul _)
  have e : ∀ n : ℕ, 1 ≤ n → ∫ ω in A, ev 1 J c ω * Av n (ph J c' ω).re ∂(Q : Measure Om) = C := by
    intro n hn
    have q : (fun ω => ev 1 J c ω * Av n (ph J c' ω).re) =ᵐ[(Q : Measure Om).restrict A]
        fun ω => (n:ℂ)⁻¹ * ∑ j ∈ range n, ev 1 J (fun k => c k + ((j / √n : ℝ) : ℂ) * c' k) ω := by
      filter_upwards [sup] with ω hω
      unfold Av
      rw [ph_real hc' hω.2, mul_left_comm, Finset.mul_sum]; congr 1
      refine Finset.sum_congr rfl fun j _ => ?_
      unfold ev
      rw [ph_add_smul, mul_add, Complex.exp_add, mul_assoc]
    rw [integral_congr_ae q, integral_const_mul, integral_finsetSum _ fun j _ => (lim_int h (ev_gr _ _ _)).integrableOn]
    rw [Finset.sum_congr rfl fun j _ => H _ (hc.add_smul hc' _), Finset.sum_const, Finset.card_range, nsmul_eq_mul, ← mul_assoc,
      inv_mul_cancel₀ (by exact_mod_cast (by omega : n ≠ 0)), one_mul]
  have t2 := tendsto_nhds_unique t (tendsto_const_nhds.congr' (by
    filter_upwards [eventually_ge_atTop 1] with n hn; exact (e n hn).symm))
  rw [← t2, Set.inter_comm, ← Measure.restrict_restrict hB, ← integral_indicator hB]
  refine integral_congr_ae ?_
  filter_upwards [sup] with ω hω
  by_cases hz : ph J c' ω = 0
  · rw [Set.indicator_of_mem (by exact hz), hz]; simp
  · rw [Set.indicator_of_notMem (by exact hz), ite_eq_right fun hh => hz (by rw [← ph_real hc' hω.2, hh]; simp), mul_zero]

/-- **Corollary 7.2.** -/
theorem cor72 (h : IsLim d a μ l Q) {C : ℝ} (H : ∀ (J : ℕ) (c : ℤ → ℂ), ∫ ω, ev 1 J c ω ∂(Q : Measure Om) = C) :
    C ≤ (Q : Measure Om).real {ω | ∀ k ≠ 0, ω k = 0} := by
  have fin : ∀ J : ℕ, C ≤ (Q : Measure Om).real {ω | ∀ k ∈ md J, ω k = 0} := by
    intro J
    have L : ∀ L : List (ℤ → ℂ), (∀ c ∈ L, Rl c) → MeasurableSet {ω : Om | ∀ c ∈ L, ph J c ω = 0} ∧
        ∀ c, Rl c → ∫ ω in {ω : Om | ∀ c ∈ L, ph J c ω = 0}, ev 1 J c ω ∂(Q : Measure Om) = C := by
      intro L
      induction L with
      | nil => intro _; simp [H]
      | cons c' L ih =>
        intro hL
        obtain ⟨m, i⟩ := ih fun c hc => hL c (List.mem_cons_of_mem _ hc)
        have e : {ω : Om | ∀ c ∈ c' :: L, ph J c ω = 0} = {ω : Om | ∀ c ∈ L, ph J c ω = 0} ∩ {ω | ph J c' ω = 0} := by
          ext ω; simp only [List.forall_mem_cons, Set.mem_ofPred_eq, Set.mem_inter_iff]; tauto
        rw [e]
        exact ⟨m.inter (isClosed_eq (ph_gr J c').1 continuous_const).measurableSet, avg_step h m i (hL c' List.mem_cons_self)⟩
    obtain ⟨u, hu⟩ : ∃ u : ℤ → ℂ → ℤ → ℂ, u = fun g z k => (if k = g then z else 0) + if k = -g then (starRingEnd ℂ) z else 0 := ⟨_, rfl⟩
    have ru : ∀ g z, Rl (u g z) := fun g z k => by
      have e1 : (-k = g) ↔ (k = -g) := by omega
      have e2 : (-k = -g) ↔ (k = g) := by omega
      rw [hu]; simp only [e1, e2]
      split_ifs <;> simp [add_comm]
    have pu : ∀ g ∈ md J, ∀ z ω, ph J (u g z) ω = z * ω g + (starRingEnd ℂ) z * ω (-g) := by
      intro g hg z ω
      have hg' : -g ∈ md J := by rw [mem_md] at *; omega
      unfold ph; rw [hu]; simp only [add_mul, Finset.sum_add_distrib, ite_mul, zero_mul]
      rw [Finset.sum_ite_eq' (md J) g, Finset.sum_ite_eq' (md J) (-g), ite_eq_left hg, ite_eq_left hg']
    obtain ⟨m, i⟩ := L ((md J).toList.flatMap fun g => [u g 1, u g Complex.I]) (by
      intro c hc
      simp only [List.mem_flatMap, List.mem_cons, List.not_mem_nil, or_false] at hc
      obtain ⟨g, -, h | h⟩ := hc <;> rw [h] <;> exact ru _ _)
    have i0 := i (fun _ => 0) fun k => by simp
    have sub : {ω : Om | ∀ c ∈ (md J).toList.flatMap fun g => [u g 1, u g Complex.I], ph J c ω = 0} ⊆ {ω | ∀ k ∈ md J, ω k = 0} := by
      intro ω hω k hk
      have h1 := hω (u k 1) (List.mem_flatMap.2 ⟨k, Finset.mem_toList.2 hk, by simp⟩)
      have h2 := hω (u k Complex.I) (List.mem_flatMap.2 ⟨k, Finset.mem_toList.2 hk, by simp⟩)
      rw [pu k hk] at h1 h2
      rw [map_one] at h1; rw [Complex.conj_I] at h2
      linear_combination (1/2 : ℂ) * h1 - (Complex.I / 2) * h2 + (ω k - ω (-k)) / 2 * Complex.I_sq
    refine le_trans ?_ (measureReal_mono sub)
    have sup := ae_restrict_of_ae (s := {ω : Om | ∀ c ∈ (md J).toList.flatMap fun g => [u g 1, u g Complex.I], ph J c ω = 0}) (support h)
    have b := norm_integral_le_of_norm_le_const (C := 1) (f := ev 1 J fun _ => 0) (by
      filter_upwards [sup] with ω hω
      exact (ev_norm (fun k => by simp) hω.1 hω.2).le)
    rw [i0, Complex.norm_real, one_mul, measureReal_restrict_apply_univ] at b
    exact (le_abs_self _).trans b
  have e : {ω : Om | ∀ k ≠ 0, ω k = 0} = ⋂ J : ℕ, {ω | ∀ k ∈ md J, ω k = 0} := by
    ext ω; simp only [Set.mem_ofPred_eq, Set.mem_iInter]
    exact ⟨fun h J k hk => h k (mem_md.1 hk).1, fun h k hk => h k.natAbs k (mem_md.2 ⟨hk, by omega, by omega⟩)⟩
  have ms : ∀ J : ℕ, MeasurableSet {ω : Om | ∀ k ∈ md J, ω k = 0} := fun J => by
    have : {ω : Om | ∀ k ∈ md J, ω k = 0} = ⋂ k ∈ md J, {ω | ω k = 0} := by ext ω; simp
    rw [this]
    exact Finset.measurableSet_biInter _ fun k _ => (isClosed_eq (continuous_apply k) continuous_const).measurableSet
  have t := tendsto_measure_iInter_atTop (μ := (Q : Measure Om)) (s := fun J : ℕ => {ω : Om | ∀ k ∈ md J, ω k = 0})
    (fun J => (ms J).nullMeasurableSet)
    (fun J J' hJ ω hω k hk => hω k (by rw [mem_md] at *; omega)) ⟨0, measure_ne_top _ _⟩
  rw [e]
  refine ge_of_tendsto ((ENNReal.tendsto_toReal (measure_ne_top _ _)).comp t) (Eventually.of_forall fun J => fin J)
end

end Schmid.Scale
