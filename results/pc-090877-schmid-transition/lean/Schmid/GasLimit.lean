import Schmid.FiniteGas

/-!
# Limit of fine grids (J6) and the bounds `P ≤ 1/A`, `r ≤ 1 + κ w` (J7)

See the header of `FiniteGas.lean` for the interface.
-/

namespace Schmid.Lat

open MeasureTheory ProbabilityTheory Finset Real Junction Filter Topology

variable {α g M κ L : ℝ}

/-! ### Distance of the grid model and the mode model, uniform in the cut-off -/

noncomputable def eS (α M κ L δ : ℝ) (k : ℕ) : ℝ := 2 * sig α M κ L k ^ 2 * min 4 ((freq L k * δ) ^ 2)
noncomputable def dS (α M κ L δ : ℝ) : ℝ := ∑' k, eS α M κ L δ k + δ

lemma eS_nonneg (δ : ℝ) (k : ℕ) : 0 ≤ eS α M κ L δ k := by
  have : (0:ℝ) ≤ min 4 ((freq L k * δ) ^ 2) := le_min (by norm_num) (sq_nonneg _)
  unfold eS; positivity

lemma eS_le (h : JP α g M κ L) (δ : ℝ) (k : ℕ) : ‖eS α M κ L δ k‖ ≤ 10 * (cst M L / (k : ℝ) ^ 2) := by
  have h1 := sig_sq_le h k
  have h2 : 0 ≤ cst M L / (k : ℝ) ^ 2 := div_nonneg (cst_pos h).le (sq_nonneg _)
  rw [Real.norm_of_nonneg (eS_nonneg _ _)]
  have := mul_le_mul_of_nonneg_left (min_le_left (4:ℝ) ((freq L k * δ) ^ 2))
    (by positivity : 0 ≤ 2 * sig α M κ L k ^ 2)
  unfold eS; linarith

lemma dS_lim (h : JP α g M κ L) : Tendsto (dS α M κ L) (𝓝[>] 0) (𝓝 0) := by
  have t0 : Tendsto (fun δ : ℝ => δ) (𝓝[>] 0) (𝓝 0) := tendsto_id.mono_left nhdsWithin_le_nhds
  have := tendsto_tsum_of_dominated_convergence (𝓕 := 𝓝[>] (0:ℝ)) (f := fun δ k => eS α M κ L δ k)
    (g := fun _ => (0:ℝ)) (summable_cst (M := M) (L := L)) (fun k => ?_)
    (Eventually.of_forall fun δ k => eS_le h δ k)
  · rw [tsum_zero] at this
    have := this.add t0
    rw [add_zero] at this
    exact this
  · have t1 := (tendsto_const_nhds (x := (4:ℝ))).min ((t0.const_mul (freq L k)).pow 2)
    have t2 := t1.const_mul (2 * sig α M κ L k ^ 2)
    rw [mul_zero, zero_pow two_ne_zero, min_eq_right (by norm_num : (0:ℝ) ≤ 4), mul_zero] at t2
    exact t2

lemma cG_dist (h : JP α g M κ L) {δ : ℝ} (hδ : 0 < δ) {S : Type} [Fintype S] (G : Grid L δ S) (K : ℕ)
    {t : ℝ} (ht : t ∈ Set.Icc 0 L) :
    ∑ p ∈ modes K, (Tests.cG G α M κ K t p - cC α M κ L K t p) ^ 2 ≤ dS α M κ L δ := by
  have hs : Summable (eS α M κ L δ) := Summable.of_norm_bounded summable_cst (eS_le h δ)
  rw [sum_modes]
  calc _ ≤ ∑ k ∈ range (K + 1), eS α M κ L δ k := by
        refine sum_le_sum fun k hk => ?_
        have hk' : k ≤ K := by have := mem_range.1 hk; omega
        simp only [Tests.cG, cC, hk', ite_true]
        refine (pair_dist _ _ _ _).trans ?_
        have a1 : (freq L k * G.τ (G.cell t) - freq L k * t) ^ 2 ≤ (freq L k * δ) ^ 2 := by
          rw [← mul_sub, mul_pow, mul_pow]
          refine mul_le_mul_of_nonneg_left ?_ (sq_nonneg _)
          exact sq_le_sq' (by linarith [(abs_le.1 (G.mesh t ht)).1]) (abs_le.1 (G.mesh t ht)).2
        have := mul_le_mul_of_nonneg_left (min_le_min_left (4:ℝ) a1)
          (by positivity : 0 ≤ 2 * sig α M κ L k ^ 2)
        unfold eS; linarith
    _ ≤ ∑' k, eS α M κ L δ k := hs.sum_le_tsum _ fun k _ => eS_nonneg δ k
    _ ≤ _ := by unfold dS; linarith

lemma dS_pos {δ : ℝ} (hδ : 0 < δ) : 0 < dS α M κ L δ :=
  add_pos_of_nonneg_of_pos (tsum_nonneg fun k => eS_nonneg δ k) hδ

lemma grid_sub (h : JP α g M κ L) {δ : ℝ} (hδ : 0 < δ) {S : Type} [Fintype S] (G : Grid L δ S) (K : ℕ)
    {ρ : (ℕ → Bool → ℝ) → ℝ} (hρm : Measurable ρ) (hρ0 : ∀ ω, 0 ≤ ρ ω) (hρ2 : MemLp ρ 2 P0) :
    |expC g L (modes K) (Tests.cG G α M κ K) ρ - expD α g M κ L x0 P0 K ρ| ≤
      kst g L P0 ρ * √(dS α M κ L δ) := by
  have ρi : Integrable ρ P0 := hρ2.integrable (by norm_num)
  have cm := Tests.cG_meas (α := α) (M := M) (κ := κ) G K
  refine mean_sub_le (expT_meas x0_iid h.hL cm hρm) (expT_meas x0_iid h.hL (cC_meas K) hρm)
    (expT_abs x0_iid h.hL h.hg cm hρ0 ρi) (expT_abs x0_iid h.hL h.hg (cC_meas K) hρ0 ρi) fun θ => ?_
  refine (cos_compare x0_iid h.hL h.hg cm (cC_meas K) (fun t p => cC_bdd h K _ p) (cC_bdd h K)
    (dS_pos hδ) (fun t ht => cG_dist h hδ G K ht) hρ0 hρ2 θ).trans_eq ?_
  unfold kst; ring

lemma lin_sq (S : Finset (ℕ × Bool)) (d : ℕ × Bool → ℝ) :
    ∫ ω, (∑ p ∈ S, d p * x0 p ω) ^ 2 ∂P0 = ∑ p ∈ S, d p ^ 2 := by
  have := (x0_iid.cgauss (ι := Unit) S fun _ p => d p).cov () ()
  simpa only [sq] using this

/-! ### Cutting the modes of the test -/

namespace Tests
variable {V : Type*} [AddCommGroup V] [Module ℝ V] (T : Tests L V)

noncomputable def tl (α M κ : ℝ) (v : V) (K₀ : ℕ) : ℝ := ∑' k, if K₀ < k then T.pr α M κ v v k else 0

lemma tl_summable (h : JP α g M κ L) (v : V) (K₀ : ℕ) :
    Summable fun k => if K₀ < k then T.pr α M κ v v k else 0 := by
  refine Summable.of_nonneg_of_le (fun k => ?_) (fun k => ?_) (T.pr_summable h v v) <;>
    split_ifs <;> first | exact T.pr_self_nonneg v k | exact le_rfl

lemma tl_lim (h : JP α g M κ L) (v : V) : Tendsto (T.tl α M κ v) atTop (𝓝 0) := by
  have := tendsto_tsum_of_dominated_convergence (𝓕 := atTop)
    (f := fun (K₀ k : ℕ) => if K₀ < k then T.pr α M κ v v k else 0)
    (g := fun _ => (0:ℝ)) (T.pr_summable h v v) (fun k => ?_) (Eventually.of_forall fun K₀ k => ?_)
  · rw [tsum_zero] at this; exact this
  · refine tendsto_const_nhds.congr' ?_
    filter_upwards [eventually_ge_atTop k] with K₀ hK
    rw [ite_eq_right (not_lt.2 hK)]
  · beta_reduce
    split_ifs
    · rw [Real.norm_of_nonneg (T.pr_self_nonneg v k)]
    · rw [norm_zero]; exact T.pr_self_nonneg v k

lemma dv_pair (v : V) (k : ℕ) : T.dv α M κ v (k, false) ^ 2 + T.dv α M κ v (k, true) ^ 2 = T.pr α M κ v v k := by
  unfold dv pr; ring

lemma Y_sq_le (h : JP α g M κ L) (v : V) (K : ℕ) : ∫ ω, T.Y α M κ K v ω ^ 2 ∂P0 ≤ T.form h v v := by
  unfold Y
  rw [lin_sq, sum_modes]
  simp only [dv_pair]
  exact T.formK_le h K v

lemma Y_tail (h : JP α g M κ L) (v : V) {K₀ K : ℕ} (hK : K₀ ≤ K) :
    ∫ ω, (T.Y α M κ K v ω - T.Y α M κ K₀ v ω) ^ 2 ∂P0 ≤ T.tl α M κ v K₀ := by
  have e : ∀ ω, T.Y α M κ K v ω - T.Y α M κ K₀ v ω =
      ∑ p ∈ modes K, (if K₀ < p.1 then T.dv α M κ v p else 0) * x0 p ω := fun ω => by
    have e1 : T.Y α M κ K₀ v ω = ∑ p ∈ modes K, (if K₀ < p.1 then 0 else T.dv α M κ v p) * x0 p ω := by
      unfold Y
      rw [← sum_subset (s₁ := modes K₀) (s₂ := modes K)]
      · refine sum_congr rfl fun p hp => ?_
        have := mem_range.1 (mem_product.1 hp).1
        rw [ite_eq_right (by omega)]
      · intro p hp
        simp only [modes, mem_product, mem_range, mem_univ, and_true] at hp ⊢; omega
      · intro p _ hp
        simp only [modes, mem_product, mem_range, mem_univ, and_true] at hp
        rw [ite_eq_left (by omega), zero_mul]
    rw [e1]; unfold Y
    rw [← sum_sub_distrib]
    refine sum_congr rfl fun p _ => ?_
    split_ifs <;> ring
  simp only [e]
  rw [lin_sq, sum_modes]
  refine le_trans (le_of_eq (sum_congr rfl fun k _ => ?_))
    ((T.tl_summable h v K₀).sum_le_tsum (range (K + 1)) fun k _ => ?_)
  · beta_reduce
    split_ifs
    · exact T.dv_pair v k
    · simp
  · split_ifs
    · exact T.pr_self_nonneg v k
    · exact le_rfl

lemma Y_memLp (K : ℕ) (v : V) : MemLp (fun ω => T.Y α M κ K v ω ^ 2) 2 P0 := lin_memLp (modes K) (T.dv α M κ v)
lemma Y_int (K : ℕ) (v : V) : Integrable (fun ω => T.Y α M κ K v ω ^ 2) P0 :=
  (T.Y_memLp K v).integrable (by norm_num)

lemma cut_sub (h : JP α g M κ L) (v : V) {K₀ K : ℕ} (hK : K₀ ≤ K) {S : Finset (ℕ × Bool)}
    {c : ℝ → ℕ × Bool → ℝ} (hc : ∀ p, Measurable fun t => c t p) {q : ℝ} (hq : 0 < q) :
    |expC g L S c (fun ω => T.Y α M κ K v ω ^ 2) - expC g L S c (fun ω => T.Y α M κ K₀ v ω ^ 2)| ≤
      exp (g * L) * ((1 + 1 / q) * T.tl α M κ v K₀ + q * T.form h v v) := by
  have m1 := T.Y_meas (α := α) (M := M) (κ := κ) K v
  have m2 := T.Y_meas (α := α) (M := M) (κ := κ) K₀ v
  have i1 := T.Y_int (α := α) (M := M) (κ := κ) K v
  have i2 := T.Y_int (α := α) (M := M) (κ := κ) K₀ v
  refine (expC_l1 h hc (m1.pow_const 2) (m2.pow_const 2) i1 i2).trans
    (mul_le_mul_of_nonneg_left ?_ (exp_pos _).le)
  have pw : ∀ ω, |T.Y α M κ K v ω ^ 2 - T.Y α M κ K₀ v ω ^ 2| ≤
      (1 + 1 / q) * (T.Y α M κ K v ω - T.Y α M κ K₀ v ω) ^ 2 + q * T.Y α M κ K₀ v ω ^ 2 := fun ω => by
    generalize T.Y α M κ K v ω = y
    generalize T.Y α M κ K₀ v ω = z
    have a : 0 ≤ (1 / q) * ((y - z) - q * z) ^ 2 := by positivity
    have b : 0 ≤ (1 / q) * ((y - z) + q * z) ^ 2 := by positivity
    have a' : (1 / q) * ((y - z) - q * z) ^ 2 = 1 / q * (y - z) ^ 2 - 2 * (y - z) * z + q * z ^ 2 := by
      field_simp; ring
    have b' : (1 / q) * ((y - z) + q * z) ^ 2 = 1 / q * (y - z) ^ 2 + 2 * (y - z) * z + q * z ^ 2 := by
      field_simp; ring
    rw [abs_le]
    constructor <;> nlinarith [sq_nonneg (y - z)]
  have i3 : Integrable (fun ω => (T.Y α M κ K v ω - T.Y α M κ K₀ v ω) ^ 2) P0 := by
    refine Integrable.mono' ((i1.add i2).const_mul 2) ((m1.sub m2).pow_const 2).aestronglyMeasurable
      (Eventually.of_forall fun ω => ?_)
    simp only [Pi.add_apply]
    rw [Real.norm_of_nonneg (sq_nonneg _)]
    nlinarith [sq_nonneg (T.Y α M κ K v ω + T.Y α M κ K₀ v ω)]
  calc _ ≤ ∫ ω, ((1 + 1 / q) * (T.Y α M κ K v ω - T.Y α M κ K₀ v ω) ^ 2 + q * T.Y α M κ K₀ v ω ^ 2) ∂P0 :=
        integral_mono (i1.sub i2).abs ((i3.const_mul _).add (i2.const_mul _)) pw
    _ = (1 + 1 / q) * (∫ ω, (T.Y α M κ K v ω - T.Y α M κ K₀ v ω) ^ 2 ∂P0) + q * ∫ ω, T.Y α M κ K₀ v ω ^ 2 ∂P0 := by
        rw [integral_add (i3.const_mul _) (i2.const_mul _), integral_const_mul, integral_const_mul]
    _ ≤ _ := add_le_add (mul_le_mul_of_nonneg_left (T.Y_tail h v hK) (by positivity))
        (mul_le_mul_of_nonneg_left (T.Y_sq_le h v K₀) hq.le)

/-! ### The limits -/

lemma rho_int (k : ℕ) : ∫ ω, rho k ω ∂P0 = 2 := by
  unfold rho
  have i : ∀ p, Integrable (fun ω => x0 p ω ^ 2) P0 := fun p => (sq_memLp p).integrable (by norm_num)
  rw [integral_add (i _) (i _)]
  have : ∀ p, ∫ ω, x0 p ω ^ 2 ∂P0 = 1 := fun p => by simpa only [sq] using x0_iid.sq p
  rw [this, this]; norm_num

lemma expD_rho_le (h : JP α g M κ L) (K k : ℕ) : |expD α g M κ L x0 P0 K (rho k)| ≤ exp (g * L) * 2 := by
  have := expC_l1 (S := modes K) h (cC_meas (α := α) (M := M) (κ := κ) (L := L) K) (rho_meas k)
    (measurable_const (a := (0:ℝ))) ((rho_memLp k).integrable (by norm_num)) (integrable_const _)
  have z : expC g L (modes K) (cC α M κ L K) (fun _ => (0:ℝ)) = 0 := by simp [expC, expT, mean]
  rw [z] at this
  simp only [sub_zero, abs_of_nonneg (rho_nonneg k _), rho_int] at this
  exact this

/-- The variance of the test in the mode model converges. -/
lemma diag_lim (h : JP α g M κ L) (v : V) {l : ℕ → ℝ}
    (hl : ∀ k, Tendsto (fun K => expD α g M κ L x0 P0 K (rho k)) atTop (𝓝 (l k))) :
    Tendsto (fun K => expD α g M κ L x0 P0 K fun ω => T.Y α M κ K v ω ^ 2) atTop
      (𝓝 (∑' k, T.pr α M κ v v k / 2 * l k)) := by
  have e : ∀ K, expD α g M κ L x0 P0 K (fun ω => T.Y α M κ K v ω ^ 2) =
      ∑' k, if k ≤ K then T.pr α M κ v v k / 2 * expD α g M κ L x0 P0 K (rho k) else 0 := fun K => by
    unfold Y
    rw [expD_diag h K fun b => by simp [dv, sig_zero], tsum_eq_sum (s := range (K + 1))]
    · refine sum_congr rfl fun k hk => ?_
      rw [ite_eq_left (by have := mem_range.1 hk; omega), dv_pair]
    · intro k hk
      rw [ite_eq_right (by have := mem_range.not.1 hk; omega)]
  simp only [e]
  refine tendsto_tsum_of_dominated_convergence (bound := fun k => T.pr α M κ v v k * exp (g * L))
    ((T.pr_summable h v v).mul_right _) (fun k => ?_) (Eventually.of_forall fun K k => ?_)
  · refine ((hl k).const_mul _).congr' ?_
    filter_upwards [eventually_ge_atTop k] with K hK
    rw [ite_eq_left hK]
  · have p0 := T.pr_self_nonneg (α := α) (M := M) (κ := κ) v k
    beta_reduce
    split_ifs
    · rw [norm_mul, Real.norm_of_nonneg (by linarith), Real.norm_eq_abs]
      calc _ ≤ T.pr α M κ v v k / 2 * (exp (g * L) * 2) :=
            mul_le_mul_of_nonneg_left (expD_rho_le h K k) (by linarith)
        _ = _ := by ring
    · rw [norm_zero]; positivity

variable {δ : ℝ} {S : Type} [Fintype S] (G : Grid L δ S)

/-- Error estimate, all modes included. -/
lemma gasV_near (h : JP α g M κ L) (hδ : 0 < δ) {v : V} (hv : v ∈ T.neutral) {b : ℝ}
    (hb : Tendsto (fun K => expD α g M κ L x0 P0 K fun ω => T.Y α M κ K v ω ^ 2) atTop (𝓝 b))
    (K₀ : ℕ) {q : ℝ} (hq : 0 < q) :
    |T.gasV G h v - b| ≤ 2 * (exp (g * L) * ((1 + 1 / q) * T.tl α M κ v K₀ + q * T.form h v v)) +
      kst g L P0 (fun ω => T.Y α M κ K₀ v ω ^ 2) * √(dS α M κ L δ) := by
  have li := ((T.gas2_lim G h v).sub hb).abs
  refine le_of_tendsto li ?_
  filter_upwards [eventually_ge_atTop K₀] with K hK
  rw [T.gas2_eq G h K hv]
  have a := T.cut_sub h v hK (S := modes K) (cG_meas (α := α) (M := M) (κ := κ) G K) hq
  have c := T.cut_sub h v hK (S := modes K) (cC_meas (α := α) (M := M) (κ := κ) (L := L) K) hq
  have d := grid_sub h hδ G K (ρ := fun ω => T.Y α M κ K₀ v ω ^ 2) ((T.Y_meas K₀ v).pow_const 2)
    (fun ω => sq_nonneg _) (T.Y_memLp K₀ v)
  change |expC g L (modes K) (cC α M κ L K) _ - expC g L (modes K) (cC α M κ L K) _| ≤ _ at c
  change |_ - expC g L (modes K) (cC α M κ L K) _| ≤ _ at d
  change |_ - expC g L (modes K) (cC α M κ L K) _| ≤ _
  rw [abs_le] at a c d ⊢
  constructor <;> linarith [a.1, a.2, c.1, c.2, d.1, d.2]

lemma gasN_near (h : JP α g M κ L) (hδ : 0 < δ) {b : ℝ}
    (hb : Tendsto (fun K => expD α g M κ L x0 P0 K fun _ => 1) atTop (𝓝 b)) :
    |T.gasN G h 0 - b| ≤ kst g L P0 (fun _ => 1) * √(dS α M κ L δ) := by
  refine le_of_tendsto ((T.gas_lim G h 0).sub hb).abs (Eventually.of_forall fun K => ?_)
  rw [T.gas_eq G h K T.neutral.zero_mem]
  simp only [Y_zero, cos_zero]
  exact grid_sub h hδ G K (ρ := fun _ => (1:ℝ)) measurable_const (fun _ => zero_le_one) (memLp_const 1)

omit G in
lemma gasV_unif (h : JP α g M κ L) {v : V} (hv : v ∈ T.neutral) {b : ℝ}
    (hb : Tendsto (fun K => expD α g M κ L x0 P0 K fun ω => T.Y α M κ K v ω ^ 2) atTop (𝓝 b))
    {ε : ℝ} (hε : 0 < ε) : ∃ δ₀ > 0, ∀ δ, 0 < δ → δ ≤ δ₀ → ∀ (S : Type) [Fintype S] (G : Grid L δ S),
      |T.gasV G h v - b| ≤ ε := by
  have E := exp_pos (g * L)
  have F := T.form_nonneg h v
  obtain ⟨q, q0, hq⟩ : ∃ q > 0, 2 * (exp (g * L) * (q * T.form h v v)) ≤ ε / 3 := by
    refine ⟨ε / (6 * exp (g * L) * (T.form h v v + 1)), by positivity, ?_⟩
    rw [show 2 * (exp (g * L) * (ε / (6 * exp (g * L) * (T.form h v v + 1)) * T.form h v v)) =
      ε / 3 * (T.form h v v / (T.form h v v + 1)) by field_simp; ring]
    exact mul_le_of_le_one_right (by positivity) (by rw [div_le_one (by positivity)]; linarith)
  obtain ⟨K₀, hK₀⟩ : ∃ K₀, 2 * (exp (g * L) * ((1 + 1 / q) * T.tl α M κ v K₀)) < ε / 3 := by
    have := (((T.tl_lim h v).const_mul (1 + 1 / q)).const_mul (exp (g * L))).const_mul 2
    simp only [mul_zero] at this
    exact ((tendsto_order.1 this).2 _ (by positivity)).exists
  have l3 := ((continuous_sqrt.tendsto 0).comp (dS_lim h)).const_mul
    (kst g L P0 fun ω => T.Y α M κ K₀ v ω ^ 2)
  rw [sqrt_zero, mul_zero] at l3
  obtain ⟨δ₀, d0, hd⟩ := mem_nhdsGT_iff_exists_Ioc_subset.1 ((tendsto_order.1 l3).2 (ε / 3) (by positivity))
  refine ⟨δ₀, d0, fun δ h1 h2 S _ G => (T.gasV_near G h h1 hv hb K₀ q0).trans ?_⟩
  have := hd ⟨h1, h2⟩
  simp only [Set.mem_setOf_eq, Function.comp] at this
  linarith

omit G in
lemma gasN_unif (h : JP α g M κ L) {b : ℝ}
    (hb : Tendsto (fun K => expD α g M κ L x0 P0 K fun _ => 1) atTop (𝓝 b))
    {ε : ℝ} (hε : 0 < ε) : ∃ δ₀ > 0, ∀ δ, 0 < δ → δ ≤ δ₀ → ∀ (S : Type) [Fintype S] (G : Grid L δ S),
      |T.gasN G h 0 - b| ≤ ε := by
  have l3 := ((continuous_sqrt.tendsto 0).comp (dS_lim h)).const_mul (kst g L P0 fun _ => 1)
  rw [sqrt_zero, mul_zero] at l3
  obtain ⟨δ₀, d0, hd⟩ := mem_nhdsGT_iff_exists_Ioc_subset.1 ((tendsto_order.1 l3).2 ε hε)
  refine ⟨δ₀, d0, fun δ h1 h2 S _ G => (T.gasN_near G h h1 hb).trans ?_⟩
  have := hd ⟨h1, h2⟩
  simp only [Set.mem_setOf_eq, Function.comp] at this
  exact this.le

lemma gasN_pos (h : JP α g M κ L) : 0 < T.gasN G h 0 := by
  have bp : ∀ l : ℝ, 0 ≤ l → 0 < bes l 0 := fun l hl => by
    have s : Summable fun p : {p : ℕ × ℕ // chg2 p = 0} => wt l p := (wt_summable l).of_norm.subtype _
    refine s.tsum_pos (fun p => wt_nonneg hl p) ⟨(0, 0), by simp [chg2]⟩ ?_
    simp [wt]
  refine ((summable_gas (fun u _ => T.form_nonneg h u) (T.chgs G) (site_sum G (g := g)) 0).of_norm).tsum_pos
    (fun q => mul_nonneg (site_nonneg G h q) (boltz_nonneg _)) 0 ?_
  refine mul_pos (prod_pos fun i _ => bp _ (mul_nonneg h.hg (G.len_nonneg i))) ?_
  rw [map_zero, add_zero, boltz, ite_eq_left (Submodule.zero_mem _)]
  exact exp_pos _

/-- Trivial bound: the interacting variance is at most the free one ((1.2) and positivity). -/
lemma gasV_le (h : JP α g M κ L) (v : V) : T.gasV G h v ≤ T.form h v v * T.gasN G h 0 := by
  have s1 := (summable_gas (N := T.neutral) (fun u _ => T.form_nonneg h u) (T.chgs G) (site_sum G (g := g)) 0).of_norm
  unfold gasV gasN gas2 gas
  rw [← tsum_mul_left]
  refine Summable.tsum_le_tsum (fun q => ?_) ?_ (s1.mul_left _)
  · rw [add_zero]
    have a := mul_nonneg (mul_nonneg (site_nonneg G h q) (boltz_nonneg (N := T.neutral) (B := T.form h) (T.chgs G q)))
      (sq_nonneg (T.form h v (T.chgs G q)))
    linarith
  · refine Summable.of_norm_bounded ((site_sum G (g := g)).mul_right (2 * T.form h v v)) fun q => ?_
    rw [norm_mul, Real.norm_of_nonneg (site_nonneg G h q)]
    exact mul_le_mul_of_nonneg_left (term_le (T.form_symm h) (T.form_nonneg h) _ v) (site_nonneg G h q)

/-- **J6.**  For a neutral test the variance in the charge gas on a grid converges to
`(1/L) ∑_{w ≠ 0} |v̂(w)|² P(w)` as the mesh tends to zero, uniformly in the grid.  `P` is the limit of the
literal `P_K` of `Model.lean`. -/
theorem gas_limit (h : JP α g M κ L) {P : ℕ → ℝ}
    (hP : ∀ k ≥ 1, Tendsto (fun K => PK α g M κ L K k) atTop (𝓝 (P k))) {v : V} (hv : v ∈ T.neutral)
    {ε : ℝ} (hε : 0 < ε) : ∃ δ₀ > 0, ∀ δ, 0 < δ → δ ≤ δ₀ → ∀ (S : Type) [Fintype S] (G : Grid L δ S),
      |T.gasV G h v / T.gasN G h 0 -
        2 / L * ∑' k, (T.co v (k + 1, false) ^ 2 + T.co v (k + 1, true) ^ 2) * P (k + 1)| ≤ ε := by
  have ex : ∀ k, ∃ l, Tendsto (fun K => expD α g M κ L x0 P0 K (rho k)) atTop (𝓝 l) := fun k =>
    exists_limit h x0_iid (rho_meas k) (rho_nonneg k) (rho_memLp k)
  choose l hl using ex
  obtain ⟨l1, hl1⟩ := exists_limit h x0_iid (ρ := fun _ => (1:ℝ)) measurable_const
    (fun _ => zero_le_one) (memLp_const 1)
  have l1p : 0 < l1 := (exp_pos _).trans_le (ge_of_tendsto' hl1 (expD_one_ge h))
  have Pe : ∀ k ≥ 1, P k = L / 4 * sig α M κ L k ^ 2 * l k / l1 := fun k hk => by
    have := ((hl k).const_mul (L / 4 * sig α M κ L k ^ 2)).div hl1 l1p.ne'
    refine tendsto_nhds_unique (hP k hk) (this.congr' ?_)
    filter_upwards [eventually_ge_atTop k] with K hK
    exact (PK_eq h hk hK).symm
  obtain ⟨b, hbdef⟩ : ∃ b, b = ∑' k, T.pr α M κ v v k / 2 * l k := ⟨_, rfl⟩
  have hb := T.diag_lim h v hl
  rw [← hbdef] at hb
  have L0 := h.hL
  have sb : Summable fun k => T.pr α M κ v v k / 2 * l k := by
    refine Summable.of_norm_bounded ((T.pr_summable h v v).mul_right (exp (g * L))) fun k => ?_
    have p0 := T.pr_self_nonneg (α := α) (M := M) (κ := κ) v k
    have : |l k| ≤ exp (g * L) * 2 := le_of_tendsto' (hl k).abs fun K => expD_rho_le h K k
    rw [norm_mul, Real.norm_of_nonneg (by linarith), Real.norm_eq_abs]
    calc _ ≤ T.pr α M κ v v k / 2 * (exp (g * L) * 2) := mul_le_mul_of_nonneg_left this (by linarith)
      _ = _ := by ring
  have be : 2 / L * ∑' k, (T.co v (k + 1, false) ^ 2 + T.co v (k + 1, true) ^ 2) * P (k + 1) = b / l1 := by
    rw [hbdef, sb.tsum_eq_zero_add, show T.pr α M κ v v 0 / 2 * l 0 = 0 by simp [pr, sig_zero], zero_add,
      ← tsum_mul_left, ← tsum_div_const]
    refine tsum_congr fun k => ?_
    rw [Pe (k + 1) (by omega), pr]; field_simp; ring
  rw [be]
  -- the quotient
  have bb : 0 < |b| + 1 := by positivity
  obtain ⟨η, η0, h1, h2⟩ : ∃ η > 0, η ≤ l1 / 2 ∧ η * (2 * (l1 + |b|) / l1 ^ 2) ≤ ε := by
    refine ⟨min (l1 / 2) (ε / (2 * (l1 + |b|) / l1 ^ 2)), lt_min (by positivity) (by positivity),
      min_le_left _ _, ?_⟩
    refine (mul_le_mul_of_nonneg_right (min_le_right _ _) (by positivity)).trans_eq ?_
    exact div_mul_cancel₀ _ (by positivity)
  obtain ⟨δ₁, d1, H1⟩ := T.gasV_unif h hv hb η0
  obtain ⟨δ₂, d2, H2⟩ := T.gasN_unif h hl1 η0
  refine ⟨min δ₁ δ₂, lt_min d1 d2, fun δ hδ hle S _ G => ?_⟩
  have A := H1 δ hδ (hle.trans (min_le_left _ _)) S G
  have B := H2 δ hδ (hle.trans (min_le_right _ _)) S G
  have Np := T.gasN_pos G h
  generalize T.gasV G h v = x at A
  generalize T.gasN G h 0 = y at B Np
  have y2 : l1 / 2 ≤ y := by linarith [(abs_le.1 B).1]
  have num : |x * l1 - y * b| ≤ η * (l1 + |b|) := by
    have : x * l1 - y * b = (x - b) * l1 - (y - l1) * b := by ring
    rw [this]
    refine (abs_sub _ _).trans ?_
    rw [abs_mul, abs_mul, abs_of_pos l1p, mul_add]
    exact add_le_add (mul_le_mul_of_nonneg_right A l1p.le) (mul_le_mul_of_nonneg_right B (abs_nonneg _))
  rw [div_sub_div _ _ Np.ne' l1p.ne', abs_div, abs_of_pos (mul_pos Np l1p), div_le_iff₀ (mul_pos Np l1p)]
  refine num.trans ?_
  have k1 : l1 ^ 2 / 2 ≤ y * l1 := by nlinarith
  calc η * (l1 + |b|) = η * (2 * (l1 + |b|) / l1 ^ 2) * (l1 ^ 2 / 2) := by field_simp
    _ ≤ ε * (y * l1) := mul_le_mul h2 k1 (by positivity) hε.le

end Tests

/-! ### Examples of grids and test spaces -/

/-- The equidistant grid with `n + 1` points `i L/(n+1)`. -/
noncomputable def unifGrid (hL : 0 < L) (n : ℕ) : Grid L (L / (n + 1)) (Fin (n + 1)) where
  τ i := i * (L / (n + 1))
  cell t := ⟨min ⌊t / (L / (n + 1))⌋₊ n, by omega⟩
  meas i := by
    have m : Measurable fun t : ℝ => min ⌊t / (L / (n + 1))⌋₊ n :=
      (Nat.measurable_floor.comp (measurable_id.div_const _)).min measurable_const
    have := m (measurableSet_singleton (i : ℕ))
    convert this using 1
    ext t; simp [Fin.ext_iff]
  mesh t ht := by
    have hn : (0:ℝ) < n + 1 := by positivity
    have ha : 0 < L / (n + 1) := by positivity
    have e : (n + 1 : ℝ) * (L / (n + 1)) = L := by field_simp
    have f1 := Nat.floor_le (div_nonneg ht.1 ha.le)
    have f2 := (Nat.lt_floor_add_one (t / (L / (n + 1)))).le
    rw [le_div_iff₀ ha] at f1
    rw [div_le_iff₀ ha] at f2
    rw [abs_le]
    simp only []
    rcases le_total ⌊t / (L / (n + 1))⌋₊ n with hh | hh
    · rw [min_eq_left hh]; constructor <;> nlinarith
    · rw [min_eq_right hh]
      have : (n : ℝ) ≤ ⌊t / (L / (n + 1))⌋₊ := by exact_mod_cast hh
      have h3 := mul_le_mul_of_nonneg_right this ha.le
      have := ht.2
      constructor <;> nlinarith

/-- Finite combinations of point charges. -/
noncomputable def ptTests (L : ℝ) : Tests L (ℝ →₀ ℝ) where
  chg := Finsupp.linearCombination ℝ fun _ => (1:ℝ)
  co := Finsupp.linearCombination ℝ fun (t : ℝ) (p : ℕ × Bool) => trig p.2 (freq L p.1 * t)
  bdd v := by
    induction v using Finsupp.induction_linear with
    | zero => exact ⟨0, fun p => by simp⟩
    | add u w hu hw =>
      obtain ⟨C, hC⟩ := hu
      obtain ⟨D, hD⟩ := hw
      exact ⟨C + D, fun p => by
        rw [map_add, Pi.add_apply]; exact (abs_add_le _ _).trans (add_le_add (hC p) (hD p))⟩
    | single t c =>
      refine ⟨|c|, fun p => ?_⟩
      rw [Finsupp.linearCombination_single, Pi.smul_apply, smul_eq_mul, abs_mul]
      exact mul_le_of_le_one_right (abs_nonneg _) (trig_abs _ _)
  pt t := Finsupp.single t 1
  chg_pt t := by simp
  co_pt t p := by simp

/-- Add one more test of charge `v₀` with given bounded mode coefficients: the paper's index `*`. -/
noncomputable def Tests.adjoin {V : Type*} [AddCommGroup V] [Module ℝ V] (T : Tests L V) (v₀ : ℝ)
    (e : ℕ × Bool → ℝ) (he : ∃ C, ∀ p, |e p| ≤ C) : Tests L (V × ℝ) where
  chg := T.chg.coprod (LinearMap.toSpanSingleton ℝ ℝ v₀)
  co := T.co.coprod (LinearMap.toSpanSingleton ℝ (ℕ × Bool → ℝ) e)
  bdd v := by
    obtain ⟨C, hC⟩ := T.bdd v.1
    obtain ⟨D, hD⟩ := he
    refine ⟨C + |v.2| * D, fun p => ?_⟩
    simp only [LinearMap.coprod_apply, LinearMap.toSpanSingleton_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    refine (abs_add_le _ _).trans (add_le_add (hC p) ?_)
    rw [abs_mul]; exact mul_le_mul_of_nonneg_left (hD p) (abs_nonneg _)
  pt t := (T.pt t, 0)
  chg_pt t := by simp [T.chg_pt]
  co_pt t p := by simp [T.co_pt]

/-- Transport of a charge gas along a linear map, for a family parametrised differently. -/
lemma gas_pull {S V W : Type*} [Fintype S] [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
    (φ : W →ₗ[ℝ] V) (N : Submodule ℝ V) (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (j : (S → ℤ) →+ W) (f : S → ℤ → ℝ) (w : W) :
    gas (N.comap φ) (B.compl₁₂ φ φ) j f w = gas N B (φ.toAddMonoidHom.comp j) f (φ w) ∧
    gas2 (N.comap φ) (B.compl₁₂ φ φ) j f w = gas2 N B (φ.toAddMonoidHom.comp j) f (φ w) := by
  have b : ∀ u, boltz (N.comap φ) (B.compl₁₂ φ φ) u = boltz N B (φ u) := fun u => by
    unfold boltz
    by_cases hu : φ u ∈ N
    · rw [ite_eq_left hu, ite_eq_left (Submodule.mem_comap.2 hu)]; rfl
    · rw [ite_eq_right hu, ite_eq_right fun hh => hu (Submodule.mem_comap.1 hh)]
  constructor
  · exact tsum_congr fun q => by rw [b, map_add]; rfl
  · exact tsum_congr fun q => by rw [b]; rfl

/-! ### J7 -/

/-- **`P(w) ≤ 1/A(w)`.** -/
theorem P_le (h : JP α g M κ L) {P : ℕ → ℝ}
    (hP : ∀ k ≥ 1, Tendsto (fun K => PK α g M κ L K k) atTop (𝓝 (P k))) {k : ℕ} (hk : 1 ≤ k) :
    P k ≤ 1 / A α M κ (freq L k) := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  let e : ℕ × Bool → ℝ := fun p => if p = (j + 1, false) then 1 else 0
  have eb : ∃ C, ∀ p, |e p| ≤ C := ⟨1, fun p => by simp only [e]; split_ifs <;> simp⟩
  let T := (ptTests L).adjoin 0 e eb
  let v : (ℝ →₀ ℝ) × ℝ := (0, 1)
  have hv : v ∈ T.neutral := by
    rw [Tests.neutral, LinearMap.mem_ker]; simp [T, Tests.adjoin, v]
  have cv : ∀ p, T.co v p = e p := fun p => by simp [T, Tests.adjoin, v]
  have L0 := h.hL
  have F : T.form h v v = sig α M κ L (j + 1) ^ 2 := by
    rw [Tests.form_apply, tsum_eq_single (j + 1)]
    · simp [Tests.pr, cv, e]
    · intro k hk; simp [Tests.pr, cv, e, hk]
  have Se : ∑' k, (T.co v (k + 1, false) ^ 2 + T.co v (k + 1, true) ^ 2) * P (k + 1) = P (j + 1) := by
    rw [tsum_eq_single j]
    · simp [cv, e]
    · intro k hk; simp [cv, e, hk]
  have key : 2 / L * P (j + 1) ≤ sig α M κ L (j + 1) ^ 2 := by
    refine le_of_forall_pos_le_add fun ε hε => ?_
    obtain ⟨δ₀, d0, H⟩ := T.gas_limit h hP hv hε
    rw [Se] at H
    obtain ⟨n, hn⟩ : ∃ n : ℕ, L / (n + 1) < δ₀ := by
      have := (tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).const_mul L
      rw [mul_zero] at this
      obtain ⟨n, hn⟩ := ((tendsto_order.1 this).2 _ d0).exists
      exact ⟨n, by rwa [mul_one_div] at hn⟩
    have a := H (L / (n + 1)) (by positivity) hn.le _ (unifGrid L0 n)
    have b := T.gasV_le (unifGrid L0 n) h v
    have c := T.gasN_pos (unifGrid L0 n) h
    rw [← div_le_iff₀ c, F] at b
    linarith [(abs_le.1 a).1]
  have hA := A_pos h.hα h.hM h.hκ (freq_pos L0 hk).ne'
  rw [sig_sq_eq h] at key
  rw [le_div_iff₀ hA]
  rw [div_mul_eq_mul_div, le_div_iff₀ (by positivity), div_mul_eq_mul_div, div_le_iff₀ L0] at key
  have : 2 * L * (P (j + 1) * A α M κ (freq L (j + 1 : ℕ))) ≤ 2 * L * 1 := by linarith
  exact le_of_mul_le_mul_left this (by positivity)

/-- **J7**: part 2 of `MainStatement` for the limit of `r_K`. -/
theorem r_le (h : JP α g M κ L) {r : ℕ → ℝ}
    (hr : ∀ k ≥ 1, Tendsto (fun K => rK α g M κ L K k) atTop (𝓝 (r k))) {k : ℕ} (hk : 1 ≤ k) :
    0 ≤ r k ∧ r k ≤ 1 + κ * freq L k := by
  obtain ⟨P, h1, h2, -⟩ := tendsto_PK h.hα h.hg h.hM h.hκ h.hL
  have e : r k = α / (2 * π) * |freq L k| * P k := tendsto_nhds_unique (hr k hk) ((h1 k hk).const_mul _)
  have w0 := freq_pos h.hL hk
  have pi0 := pi_pos
  have a0 := h.hα
  have k0 := h.hκ
  have hA := A_pos h.hα h.hM h.hκ w0.ne'
  have p1 := P_le h h1 hk
  rw [e, abs_of_pos w0]
  constructor
  · have := h2 k hk; positivity
  · refine (mul_le_mul_of_nonneg_left p1 (by positivity)).trans ?_
    rw [mul_one_div, div_le_iff₀ hA]
    have t : 0 < 1 + κ * freq L k := by positivity
    have : (1 + κ * freq L k) * A α M κ (freq L k) = α / (2 * π) * freq L k +
        (1 + κ * freq L k) * (M * freq L k ^ 2) := by
      unfold A; rw [abs_of_pos w0]; field_simp
    rw [this]
    have := h.hM
    have : 0 ≤ (1 + κ * freq L k) * (M * freq L k ^ 2) := by positivity
    linarith

/-- Parts 1 and 2 of `MainStatement` together, with the consequence of Lemma 9.3. -/
theorem parts_one_two (hα : 0 < α) (hg : 0 ≤ g) (hM : 0 < M) (hκ : 0 ≤ κ) :
    ∃ r : ℝ → ℕ → ℝ,
      (∀ L > 0, ∀ k ≥ 1, Tendsto (fun K => rK α g M κ L K k) atTop (𝓝 (r L k))) ∧
      (∀ L > 0, ∀ k ≥ 1, 0 ≤ r L k ∧ r L k ≤ 1 + κ * freq L k) ∧
      (∀ L > 0, ∀ k ≥ 1, ∀ m ≥ k, r L m ≤ (m : ℝ) / k * r L k) := by
  obtain ⟨r, h1, -, h3⟩ := tendsto_rK hα hg hM hκ
  exact ⟨r, h1, fun L hL k hk => r_le ⟨hα, hg, hM, hκ, hL⟩ (h1 L hL) hk, h3⟩

end Schmid.Lat
