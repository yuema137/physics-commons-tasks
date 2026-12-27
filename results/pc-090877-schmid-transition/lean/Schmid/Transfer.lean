import Schmid.UVConv

/-!
# The literal quantity `P_K` of `Model.lean` in terms of standard Gaussians

`PK_eq` : for `1 ≤ k ≤ K`,
`P_K(w_k) = (L/4) σ_k² expD K (ξ(k,0)² + ξ(k,1)²) / expD K 1`.
-/

namespace Schmid.Lat

open MeasureTheory ProbabilityTheory Finset Real Junction Filter Topology

/-! ### A probability space with countably many independent standard Gaussians -/

/-- Pairs of standard Gaussians, one pair for each mode. -/
noncomputable def P0 : Measure (ℕ → Bool → ℝ) :=
  Measure.infinitePi fun _ : ℕ => Measure.infinitePi fun _ : Bool => gaussianReal 0 1

instance : IsProbabilityMeasure P0 := by unfold P0; infer_instance

/-- The coordinates. -/
def x0 (p : ℕ × Bool) (ω : ℕ → Bool → ℝ) : ℝ := ω p.1 p.2

lemma x0_iid : IIDStd x0 P0 where
  meas p := (measurable_pi_apply p.2).comp (measurable_pi_apply p.1)
  indep := iIndepFun_uncurry_infinitePi' (X := fun (_ : ℕ) (_ : Bool) (x : ℝ) => x)
    (fun _ _ => gaussianReal 0 1) fun _ _ => measurable_id
  law p := by
    have h1 : Measurable fun ω : ℕ → Bool → ℝ => ω p.1 := measurable_pi_apply _
    have h2 : Measurable fun u : Bool → ℝ => u p.2 := measurable_pi_apply _
    change P0.map ((fun u : Bool → ℝ => u p.2) ∘ fun ω => ω p.1) = _
    rw [← Measure.map_map h2 h1, P0, Measure.infinitePi_map_eval, Measure.infinitePi_map_eval]

/-! ### Densities of product measures -/

lemma pi_density {ι X : Type*} [Fintype ι] [MeasureSpace X] [SigmaFinite (volume : Measure X)]
    {φ : ι → X → ℝ} (hm : ∀ i, Measurable (φ i)) (h0 : ∀ i x, 0 ≤ φ i x)
    (hi : ∀ i, Integrable (φ i)) :
    Measure.pi (fun i => (volume : Measure X).withDensity fun x => ENNReal.ofReal (φ i x)) =
      (volume : Measure (ι → X)).withDensity fun v => ENNReal.ofReal (∏ i, φ i (v i)) := by
  have fin : ∀ i, IsFiniteMeasure ((volume : Measure X).withDensity fun x => ENNReal.ofReal (φ i x)) :=
    fun i => isFiniteMeasure_withDensity_ofReal (hi i).2
  refine Measure.pi_eq fun s hs => ?_
  have hS : MeasurableSet (Set.univ.pi s) := MeasurableSet.univ_pi hs
  rw [withDensity_apply _ hS, volume_pi, Measure.restrict_pi_pi]
  have i1 : ∀ i, Integrable (φ i) (volume.restrict (s i)) := fun i => (hi i).restrict
  rw [← ofReal_integral_eq_lintegral_ofReal (Integrable.fintype_prod i1)
    (Eventually.of_forall fun v => prod_nonneg fun i _ => h0 i _),
    integral_fintype_prod_eq_prod, ENNReal.ofReal_prod_of_nonneg fun i _ =>
      integral_nonneg fun x => h0 i x]
  refine prod_congr rfl fun i _ => ?_
  rw [withDensity_apply _ (hs i), ofReal_integral_eq_lintegral_ofReal (i1 i)
    (Eventually.of_forall fun x => h0 i x)]

/-- Density of a pair of independent `N(0, s²)` variables. -/
noncomputable def dens (s : ℝ) (p : ℝ × ℝ) : ℝ :=
  (2 * π * s ^ 2)⁻¹ * exp (-(1 / (2 * s ^ 2)) * (p.1 ^ 2 + p.2 ^ 2))

lemma dens_meas (s : ℝ) : Measurable (dens s) := by unfold dens; fun_prop
lemma dens_nonneg (s : ℝ) (p : ℝ × ℝ) : 0 ≤ dens s p := by unfold dens; positivity

lemma pair_law {s : ℝ} (hs : 0 < s) (k : ℕ) :
    P0.map (fun ω => (s * x0 (k, false) ω, s * x0 (k, true) ω)) =
      (volume : Measure (ℝ × ℝ)).withDensity (fun p => ENNReal.ofReal (dens s p)) ∧
    Integrable (dens s) := by
  let v : NNReal := .mk (s ^ 2) (sq_nonneg s)
  have hv : v ≠ 0 := by
    intro h
    have : ((v : NNReal) : ℝ) = 0 := by rw [h]; rfl
    have : s ^ 2 = 0 := this
    exact (pow_pos hs 2).ne' this
  have vs : (v : ℝ) = s ^ 2 := rfl
  have e : ∀ p : ℝ × ℝ, dens s p = gaussianPDFReal 0 v p.1 * gaussianPDFReal 0 v p.2 := fun p => by
    have h1 : (√(2 * π * s ^ 2))⁻¹ * (√(2 * π * s ^ 2))⁻¹ = (2 * π * s ^ 2)⁻¹ := by
      rw [← mul_inv, mul_self_sqrt (by positivity)]
    simp only [dens, gaussianPDFReal, vs, sub_zero]
    rw [← h1, mul_mul_mul_comm, ← exp_add]
    congr 2; field_simp; ring
  constructor
  · have law : ∀ b, P0.map (fun ω => s * x0 (k, b) ω) = gaussianReal 0 v := fun b => by
      have h1 := x0_iid.law (k, b)
      have h2 : Measurable fun x : ℝ => s * x := measurable_const_mul s
      change P0.map ((fun x => s * x) ∘ x0 (k, b)) = _
      rw [← Measure.map_map h2 (x0_iid.meas _), h1, gaussianReal_map_const_mul]
      congr 1
      · simp
      · simp [v]
    have ind : IndepFun (fun ω => s * x0 (k, false) ω) (fun ω => s * x0 (k, true) ω) P0 :=
      (x0_iid.indep.indepFun (i := (k, false)) (j := (k, true)) (by simp)).comp
        (measurable_const_mul s) (measurable_const_mul s)
    rw [(indepFun_iff_map_prod_eq_prod_map_map ((x0_iid.meas _).const_mul s).aemeasurable
      ((x0_iid.meas _).const_mul s).aemeasurable).1 ind, law, law, gaussianReal_of_var_ne_zero 0 hv,
      prod_withDensity (measurable_gaussianPDF _ _) (measurable_gaussianPDF _ _), Measure.volume_eq_prod]
    congr 1
    funext p
    rw [e, ENNReal.ofReal_mul (gaussianPDFReal_nonneg _ _ _)]; rfl
  · have := (integrable_gaussianPDFReal 0 v).mul_prod (integrable_gaussianPDFReal 0 v)
    exact this.congr (Eventually.of_forall fun p => (e p).symm)

variable {α g M κ L : ℝ}

/-- The amplitudes of the first `K` modes. -/
noncomputable def amp (α M κ L : ℝ) (K : ℕ) (ω : ℕ → Bool → ℝ) (i : Fin K) : ℝ × ℝ :=
  (sig α M κ L (i + 1) * x0 ((i : ℕ) + 1, false) ω, sig α M κ L (i + 1) * x0 ((i : ℕ) + 1, true) ω)

lemma sig_pos (h : JP α g M κ L) {k : ℕ} (hk : 1 ≤ k) : 0 < sig α M κ L k := by
  have := A_pos h.hα h.hM h.hκ (freq_pos h.hL hk).ne'; have := h.hL
  unfold sig; positivity

lemma amp_meas (K : ℕ) : Measurable (amp α M κ L K) :=
  measurable_pi_lambda _ fun _ => ((x0_iid.meas _).const_mul _).prodMk ((x0_iid.meas _).const_mul _)

lemma amp_law (h : JP α g M κ L) (K : ℕ) :
    P0.map (amp α M κ L K) = (volume : Measure (Fin K → ℝ × ℝ)).withDensity
      fun v => ENNReal.ofReal (∏ i : Fin K, dens (sig α M κ L (i + 1)) (v i)) := by
  have hs : ∀ i : Fin K, 0 < sig α M κ L (i + 1) := fun i => sig_pos h (by omega)
  have mi : ∀ i : Fin K, Measurable fun ω => amp α M κ L K ω i := fun i =>
    (measurable_pi_apply i).comp (amp_meas K)
  have ind : iIndepFun (fun (i : Fin K) ω => amp α M κ L K ω i) P0 := by
    have h1 : iIndepFun (fun (k : ℕ) (ω : ℕ → Bool → ℝ) =>
        (sig α M κ L k * ω k false, sig α M κ L k * ω k true)) P0 :=
      iIndepFun_infinitePi (X := fun (k : ℕ) (u : Bool → ℝ) =>
        (sig α M κ L k * u false, sig α M κ L k * u true)) fun k =>
          ((measurable_pi_apply _).const_mul _).prodMk ((measurable_pi_apply _).const_mul _)
    exact h1.precomp (g := fun i : Fin K => (i : ℕ) + 1) fun i j hij => Fin.ext (by simpa using hij)
  have := (iIndepFun_iff_map_fun_eq_pi_map fun i => (mi i).aemeasurable).1 ind
  change P0.map (fun ω i => amp α M κ L K ω i) = _
  rw [this, ← pi_density (fun i => dens_meas _) (fun i => dens_nonneg _) fun i =>
    (pair_law (hs i) (i + 1)).2]
  congr 1
  funext i
  exact (pair_law (hs i) (i + 1)).1

/-- Normalisation. -/
noncomputable def nrm (α M κ L : ℝ) (K : ℕ) : ℝ := ∏ i : Fin K, (2 * π * sig α M κ L (i + 1) ^ 2)⁻¹

lemma nrm_pos (h : JP α g M κ L) (K : ℕ) : 0 < nrm α M κ L K :=
  prod_pos fun i _ => by have := sig_pos h (k := (i : ℕ) + 1) (by omega); have := pi_pos; positivity

lemma dens_gauss (h : JP α g M κ L) {K : ℕ} (v : Fin K → ℝ × ℝ) :
    ∏ i : Fin K, dens (sig α M κ L (i + 1)) (v i) = nrm α M κ L K * gaussWeight α M κ L v := by
  simp only [dens, nrm, gaussWeight, ← prod_mul_distrib]
  refine prod_congr rfl fun i _ => ?_
  have hA := A_pos h.hα h.hM h.hκ (freq_pos h.hL (k := (i : ℕ) + 1) (by omega)).ne'
  have hL := h.hL
  congr 3
  rw [sig_sq_eq h]; push_cast at hA ⊢; field_simp; norm_num

/-- Gaussian integrals over the amplitudes are expectations. -/
lemma integral_amp (h : JP α g M κ L) {K : ℕ} {F : (Fin K → ℝ × ℝ) → ℝ} (hF : Measurable F) :
    ∫ ω, F (amp α M κ L K ω) ∂P0 = nrm α M κ L K * ∫ v, gaussWeight α M κ L v * F v := by
  have dm : Measurable fun v : Fin K → ℝ × ℝ => ENNReal.ofReal (∏ i : Fin K, dens (sig α M κ L (i + 1)) (v i)) :=
    (Finset.measurable_prod _ fun i _ => (dens_meas _).comp (measurable_pi_apply i)).ennreal_ofReal
  rw [← integral_map (amp_meas K).aemeasurable hF.aestronglyMeasurable, amp_law h K,
    integral_withDensity_eq_integral_toReal_smul dm (Eventually.of_forall fun _ => ENNReal.ofReal_lt_top),
    ← integral_const_mul]
  refine integral_congr_ae (Eventually.of_forall fun v => ?_)
  beta_reduce
  rw [ENNReal.toReal_ofReal (prod_nonneg fun i _ => dens_nonneg _ _), dens_gauss h, smul_eq_mul, mul_assoc]

lemma path_amp (K : ℕ) (θ : ℝ) (ω : ℕ → Bool → ℝ) (t : ℝ) :
    path L (θ, amp α M κ L K ω) t = θ + ∑ p ∈ modes K, cC α M κ L K t p * x0 p ω := by
  rw [sum_modes, sum_range_succ', Finset.sum_range]
  have z : ∀ b, cC α M κ L K t (0, b) = 0 := fun b => by simp [cC, sig_zero]
  rw [z, z, zero_mul, zero_mul, add_zero, add_zero, path]
  congr 1
  refine sum_congr rfl fun i _ => ?_
  have hi : (i : ℕ) + 1 ≤ K := i.2
  simp only [amp, cC, hi, ite_true, trig, Bool.false_eq_true, ite_false]
  ring

/-- Integrals against the literal weight. -/
theorem literal_eq (h : JP α g M κ L) {K : ℕ} {R : (Fin K → ℝ × ℝ) → ℝ} (hR : Measurable R)
    (hi : Integrable (fun c : Config K => R c.2 * exp (exponent α g M κ L c)) (refMeasure K)) :
    nrm α M κ L K * ∫ c, R c.2 * exp (exponent α g M κ L c) ∂(refMeasure K) =
      2 * π * expD α g M κ L x0 P0 K (fun ω => R (amp α M κ L K ω)) := by
  have pi0 := pi_pos
  unfold refMeasure at hi ⊢
  rw [integral_prod _ hi, expD, mean, ← mul_assoc, mul_inv_cancel₀ (by positivity), one_mul,
    ← integral_const_mul]
  refine integral_congr_ae (Eventually.of_forall fun θ => ?_)
  have Fm : Measurable fun v : Fin K → ℝ × ℝ => R v * exp (g * ∫ t in (0:ℝ)..L, cos (path L (θ, v) t)) :=
    hR.mul ((pot_cont g L K).comp (Continuous.prodMk_right θ)).measurable
  have := integral_amp h Fm
  beta_reduce
  rw [expT]
  refine Eq.trans ?_ (this.symm.trans ?_)
  · congr 1
    refine integral_congr_ae (Eventually.of_forall fun v => ?_)
    beta_reduce
    rw [exp_exponent α g M κ h.hL]; ring
  · refine integral_congr_ae (Eventually.of_forall fun ω => ?_)
    beta_reduce
    simp only [path_amp, cosInt]

/-- The square of the mode `k`. -/
def rho (k : ℕ) (ω : ℕ → Bool → ℝ) : ℝ := x0 (k, false) ω ^ 2 + x0 (k, true) ω ^ 2

lemma expD_mul (K : ℕ) (a : ℝ) (ρ : (ℕ → Bool → ℝ) → ℝ) :
    expD α g M κ L x0 P0 K (fun ω => a * ρ ω) = a * expD α g M κ L x0 P0 K ρ := by
  have : expT g L (modes K) (cC α M κ L K) x0 P0 (fun ω => a * ρ ω) =
      fun θ => a * expT g L (modes K) (cC α M κ L K) x0 P0 ρ θ := by
    funext θ; simp only [expT, mul_assoc]; rw [integral_const_mul]
  rw [expD, this, mean, integral_const_mul, expD, mean]; ring

/-- `P_K` in terms of standard Gaussians. -/
theorem PK_eq (h : JP α g M κ L) {K k : ℕ} (hk : 1 ≤ k) (hkK : k ≤ K) :
    PK α g M κ L K k = L / 4 * sig α M κ L k ^ 2 * expD α g M κ L x0 P0 K (rho k) /
      expD α g M κ L x0 P0 K (fun _ => 1) := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  let i₀ : Fin K := ⟨j, by omega⟩
  have hN := nrm_pos h K
  have hL := h.hL
  have hf : ∀ c : Config K, ‖fourier L (path L c) (freq L (j + 1 : ℕ))‖ ^ 2 =
      L ^ 2 / 4 * ((c.2 i₀).1 ^ 2 + (c.2 i₀).2 ^ 2) := fun c => norm_fourier_path hL c i₀
  have i1 := integrable_num h.hα h.hg h.hM h.hκ hL i₀ 1 0
  simp only [zero_mul, add_zero] at i1
  have i2 := integrable_num h.hα h.hg h.hM h.hκ hL i₀ 0 (1 / L)
  have i2' : Integrable (fun c : Config K => (L / 4 * ((c.2 i₀).1 ^ 2 + (c.2 i₀).2 ^ 2)) *
      exp (exponent α g M κ L c)) (refMeasure K) := by
    refine i2.congr (Eventually.of_forall fun c => ?_)
    beta_reduce
    have := hf c
    rw [this]; field_simp; ring
  have e1 := literal_eq h (R := fun _ => (1:ℝ)) measurable_const i1
  have e2 := literal_eq h (R := fun v : Fin K → ℝ × ℝ => L / 4 * ((v i₀).1 ^ 2 + (v i₀).2 ^ 2))
    (by fun_prop) i2'
  have e3 : (fun ω => L / 4 * ((amp α M κ L K ω i₀).1 ^ 2 + (amp α M κ L K ω i₀).2 ^ 2)) =
      fun ω => (L / 4 * sig α M κ L (j + 1) ^ 2) * rho (j + 1) ω := by
    funext ω; simp only [amp, rho, i₀]; ring
  rw [e3, expD_mul] at e2
  have num : (∫ c, ‖fourier L (path L c) (freq L (j + 1 : ℕ))‖ ^ 2 / L *
      exp (exponent α g M κ L c) ∂(refMeasure K)) =
      ∫ c, (L / 4 * ((c.2 i₀).1 ^ 2 + (c.2 i₀).2 ^ 2)) * exp (exponent α g M κ L c) ∂(refMeasure K) := by
    refine integral_congr_ae (Eventually.of_forall fun c => ?_)
    beta_reduce
    rw [hf]; field_simp
  have hZ : Z α g M κ L K = ∫ c, 1 * exp (exponent α g M κ L c) ∂(refMeasure K) := by
    simp only [one_mul]; rfl
  have Zp := Z_pos h.hα h.hg h.hM h.hκ hL (K := K) (by omega)
  rw [PK, num, hZ]
  rw [hZ] at Zp
  have pi0 := pi_pos
  have Dp : expD α g M κ L x0 P0 K (fun _ => 1) ≠ 0 := by
    intro h0; rw [h0, mul_zero] at e1
    exact (mul_pos hN Zp).ne' e1
  rw [div_eq_div_iff Zp.ne' Dp]
  apply mul_left_cancel₀ (mul_pos hN (by positivity : (0:ℝ) < 2 * π)).ne'
  linear_combination (2 * π * expD α g M κ L x0 P0 K (fun _ => 1)) * e2 -
    (2 * π * (L / 4 * sig α M κ L (j + 1) ^ 2 * expD α g M κ L x0 P0 K (rho (j + 1)))) * e1

end Schmid.Lat
