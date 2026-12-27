import Schmid.Statement
import Schmid.TaskP
import Mathlib.Probability.BorelCantelli
import Mathlib.Probability.Martingale.Convergence

/-!
# The model with all modes

The ultraviolet limit `r(L,k)` of `MainStatement` is an expectation in the model with infinitely many modes.

* On the probability space `P0` (independent standard Gaussians `x0 (k,b)`) the amplitudes are `σ_k x0 (k,b)`, `k ≥ 1`, with
  `σ_k² = 2/(L A(w_k))`: independent, centred, Gaussian (`amp_indep`, `amp_gauss`); so `⟨|ξ_w|²⟩/L = 1/A(w)`.
* `xi t ω = lim_K ∑_{k ≤ K} σ_k (x0 (k,0) cos w_k t + x0 (k,1) sin w_k t)`.  For every `t` the series converges almost
  surely (`xi_tendsto`, martingale convergence); it does not converge absolutely.  Where it diverges, `xi` is an arbitrary value.
* `refInf` : the mean `θ`, Lebesgue on `[0, 2π]`, times `P0`.  The path is `θ + xi t ω`, its weight `exp(g ∫_0^L cos(θ + xi))`.
* `ZInf`, `PInf`, `rInf` : partition function, `⟨|φ_w|²⟩/L` with `φ_w` the Fourier coefficient of the infinite path, impedance ratio.

`rK_tendsto_rInf` : the literal finite-mode `rK` converges to `rInf`.  `main_theorem_path` : the Main Theorem for `rInf`.

Not proved here: continuity of the paths `t ↦ xi t ω`, and that the law of `xi` on path space is the Gaussian measure with
covariance `(1/L) ∑ e^{iw(t-s)}/A(w)`; neither is used in the definitions.
-/

namespace Schmid.Lat

open MeasureTheory ProbabilityTheory Finset Real Junction Filter Topology

variable {α g M κ L : ℝ}

/-! ### Definitions -/

/-- The space of all amplitudes. -/
abbrev Amp := ℕ → Bool → ℝ

/-- The infinite-mode path without its mean: the limit of the partial sums (`Junction.path` with mean `0`). -/
noncomputable def xi (α M κ L : ℝ) (t : ℝ) (ω : Amp) : ℝ :=
  limUnder atTop fun K : ℕ => path L ((0, amp α M κ L K ω) : Config K) t

/-- The reference measure: the mean uniform over one period, the amplitudes independent Gaussians. -/
noncomputable def refInf : Measure (ℝ × Amp) := (volume.restrict (Set.Icc 0 (2 * π))).prod P0

/-- The interaction `g ∫_0^L cos φ_t dt`. -/
noncomputable def VInf (α g M κ L : ℝ) (c : ℝ × Amp) : ℝ := g * ∫ t in (0:ℝ)..L, cos (c.1 + xi α M κ L t c.2)

/-- The partition function. -/
noncomputable def ZInf (α g M κ L : ℝ) : ℝ := ∫ c, exp (VInf α g M κ L c) ∂refInf

/-- `⟨|φ_{w_k}|²⟩ / L` in the model with all modes. -/
noncomputable def PInf (α g M κ L : ℝ) (k : ℕ) : ℝ :=
  (∫ c, ‖Junction.fourier L (fun t => c.1 + xi α M κ L t c.2) (freq L k)‖ ^ 2 / L * exp (VInf α g M κ L c) ∂refInf) /
    ZInf α g M κ L

/-- The impedance ratio in the model with all modes. -/
noncomputable def rInf (α g M κ L : ℝ) (k : ℕ) : ℝ := α / (2 * π) * |freq L k| * PInf α g M κ L k

/-! ### The amplitudes -/

/-- The amplitudes are independent. -/
theorem amp_indep (α M κ L : ℝ) : iIndepFun (fun (p : ℕ × Bool) ω => sig α M κ L p.1 * x0 p ω) P0 :=
  x0_iid.indep.comp (fun p x => sig α M κ L p.1 * x) fun _ => measurable_const_mul _

/-- The amplitudes of the mode `k ≥ 1` are centred Gaussians of variance `2/(L A(w_k))`. -/
theorem amp_gauss (h : JP α g M κ L) (p : ℕ × Bool) :
    P0.map (fun ω => sig α M κ L p.1 * x0 p ω) = gaussianReal 0 (2 / (L * A α M κ (freq L p.1))).toNNReal := by
  have h2 : Measurable fun x : ℝ => sig α M κ L p.1 * x := measurable_const_mul _
  change P0.map ((fun x => sig α M κ L p.1 * x) ∘ x0 p) = _
  rw [← Measure.map_map h2 (x0_iid.meas _), x0_iid.law, gaussianReal_map_const_mul]
  congr 1
  · simp
  · apply NNReal.eq
    rw [← sig_sq_eq h, Real.coe_toNNReal _ (sq_nonneg _)]; simp

/-! ### Convergence of the series -/

lemma lin_sq0 (S : Finset (ℕ × Bool)) (d : ℕ × Bool → ℝ) :
    Integrable (fun ω => (∑ p ∈ S, d p * x0 p ω) ^ 2) P0 ∧ ∫ ω, (∑ p ∈ S, d p * x0 p ω) ^ 2 ∂P0 = ∑ p ∈ S, d p ^ 2 := by
  have DD : ∀ ω, (∑ p ∈ S, d p * x0 p ω) ^ 2 = ∑ p ∈ S, ∑ r ∈ S, d p * d r * (x0 p ω * x0 r ω) := fun ω => by
    rw [sq, sum_mul_sum]
    exact sum_congr rfl fun p _ => sum_congr rfl fun r _ => by ring
  have ξξ : ∀ p r, Integrable (fun ω => x0 p ω * x0 r ω) P0 := fun p r =>
    (x0_iid.memLp p (p := 2) (by norm_num)).integrable_mul (x0_iid.memLp r (p := 2) (by norm_num))
  simp only [DD]
  refine ⟨integrable_finsetSum _ fun p _ => integrable_finsetSum _ fun r _ => (ξξ p r).const_mul _, ?_⟩
  rw [integral_finsetSum _ fun p _ => integrable_finsetSum _ fun r _ => (ξξ p r).const_mul _]
  refine sum_congr rfl fun p hp => ?_
  rw [integral_finsetSum _ fun r _ => (ξξ p r).const_mul _]
  simp only [integral_const_mul, x0_iid.cov, mul_ite, mul_one, mul_zero]
  rw [sum_ite_eq, ite_eq_left hp, sq]

lemma lin_meas (S : Finset (ℕ × Bool)) (d : ℕ × Bool → ℝ) : Measurable fun ω => ∑ p ∈ S, d p * x0 p ω :=
  Finset.measurable_sum _ fun p _ => (x0_iid.meas p).const_mul _

lemma lin_norm (S : Finset (ℕ × Bool)) (d : ℕ × Bool → ℝ) {δ : ℝ} (hδ : 0 < δ) (h : ∑ p ∈ S, d p ^ 2 ≤ δ) :
    eLpNorm (fun ω => ∑ p ∈ S, d p * x0 p ω) 1 P0 ≤ ENNReal.ofReal √δ := by
  obtain ⟨i2, e2⟩ := lin_sq0 S d
  have i1 : Integrable (fun ω => ∑ p ∈ S, d p * x0 p ω) P0 :=
    integrable_finsetSum _ fun p _ => ((x0_iid.memLp p (p := 1) (by norm_num)).integrable le_rfl).const_mul _
  rw [eLpNorm_one_eq_lintegral_enorm, ← ofReal_integral_norm_eq_lintegral_enorm i1]
  refine ENNReal.ofReal_le_ofReal ?_
  have q0 : 0 < √δ := sqrt_pos.2 hδ
  have q2 : √δ * √δ = δ := mul_self_sqrt hδ.le
  have := integral_mono i1.norm (((integrable_const √δ).add (i2.div_const √δ)).div_const 2) fun ω => by
    simp only [Pi.add_apply]
    rw [Real.norm_eq_abs, le_div_iff₀ two_pos, ← sub_nonneg, ← sq_abs (∑ p ∈ S, d p * x0 p ω)]
    have : √δ + |∑ p ∈ S, d p * x0 p ω| ^ 2 / √δ - |∑ p ∈ S, d p * x0 p ω| * 2 =
        (√δ - |∑ p ∈ S, d p * x0 p ω|) ^ 2 / √δ := by field_simp; ring
    rw [this]; positivity
  refine this.trans ?_
  simp only [Pi.add_apply]
  rw [integral_div, integral_add (integrable_const _) (i2.div_const _), integral_div, e2]
  simp only [integral_const, probReal_univ, one_smul]
  have : (∑ p ∈ S, d p ^ 2) / √δ ≤ √δ := by rw [div_le_iff₀ q0, q2]; exact h
  linarith

lemma pathK_eq (K : ℕ) (ω : Amp) (t : ℝ) :
    path L ((0, amp α M κ L K ω) : Config K) t = ∑ p ∈ modes K, cC α M κ L K t p * x0 p ω := by
  rw [path_amp, zero_add]

lemma path_mean (K : ℕ) (θ : ℝ) (ω : Amp) (t : ℝ) :
    path L ((θ, amp α M κ L K ω) : Config K) t = θ + path L ((0, amp α M κ L K ω) : Config K) t := by
  rw [path_amp, pathK_eq]

/-- The difference of two partial sums. -/
lemma pathK_sub {K K' : ℕ} (hK : K ≤ K') (ω : Amp) (t : ℝ) :
    path L ((0, amp α M κ L K' ω) : Config K') t - path L ((0, amp α M κ L K ω) : Config K) t =
      ∑ p ∈ modes K', (cC α M κ L K' t p - cC α M κ L K t p) * x0 p ω := by
  have : ∑ p ∈ modes K, cC α M κ L K t p * x0 p ω = ∑ p ∈ modes K', cC α M κ L K t p * x0 p ω := by
    refine sum_subset (fun p hp => ?_) fun p _ hp => ?_
    · simp only [modes, mem_product, mem_range, mem_univ, and_true] at hp ⊢; omega
    · simp only [modes, mem_product, mem_range, mem_univ, and_true] at hp
      rw [cC, ite_eq_right (by omega), zero_mul]
  rw [pathK_eq, pathK_eq, this, ← sum_sub_distrib]
  exact sum_congr rfl fun p _ => by ring

lemma pathK_norm (h : JP α g M κ L) {K K' : ℕ} (hK : K ≤ K') (t : ℝ) :
    eLpNorm (fun ω : Amp => path L ((0, amp α M κ L K' ω) : Config K') t - path L ((0, amp α M κ L K ω) : Config K) t) 1 P0 ≤
      ENNReal.ofReal √(dC α M κ L K) := by
  simp only [pathK_sub hK]
  refine lin_norm _ _ (dC_pos K) (le_trans (le_of_eq ?_) (cC_dist h hK t))
  exact sum_congr rfl fun p _ => by ring

/-- One term of the series. -/
noncomputable def term (α M κ L t : ℝ) (k : ℕ) (ω : Amp) : ℝ :=
  sig α M κ L (k + 1) * trig false (freq L (k + 1 : ℕ) * t) * ω (k + 1) false +
    sig α M κ L (k + 1) * trig true (freq L (k + 1 : ℕ) * t) * ω (k + 1) true

lemma pathK_term (K : ℕ) (ω : Amp) (t : ℝ) :
    path L ((0, amp α M κ L K ω) : Config K) t = ∑ k ∈ range K, term α M κ L t k ω := by
  rw [path, zero_add, Finset.sum_range]
  refine sum_congr rfl fun i _ => ?_
  simp only [amp, term, trig, x0, Bool.false_eq_true, if_false, if_true]
  push_cast; ring

lemma term_eq (t : ℝ) (k : ℕ) (ω : Amp) : term α M κ L t k ω =
    ∑ p ∈ {((k + 1, false) : ℕ × Bool), (k + 1, true)}, (sig α M κ L (k + 1) * trig p.2 (freq L (k + 1 : ℕ) * t)) * x0 p ω := by
  rw [sum_pair (by simp)]; rfl

lemma exists_lim (h : JP α g M κ L) (t : ℝ) :
    ∀ᵐ ω ∂P0, ∃ l, Tendsto (fun K : ℕ => path L ((0, amp α M κ L K ω) : Config K) t) atTop (𝓝 l) := by
  have tm : ∀ k, Measurable (term α M κ L t k) := fun k => by
    have : term α M κ L t k = _ := funext (term_eq t k)
    rw [this]; exact lin_meas _ _
  have sm : ∀ k, StronglyMeasurable (term α M κ L t k) := fun k => (tm k).stronglyMeasurable
  have ti : ∀ k, Integrable (term α M κ L t k) P0 := fun k => by
    have : term α M κ L t k = _ := funext (term_eq t k)
    rw [this]
    exact integrable_finsetSum _ fun p _ => ((x0_iid.memLp p (p := 1) (by norm_num)).integrable le_rfl).const_mul _
  have t0 : ∀ k, ∫ ω, term α M κ L t k ω ∂P0 = 0 := fun k => by
    simp only [term_eq]
    rw [integral_finsetSum _ fun p _ => ((x0_iid.memLp p (p := 1) (by norm_num)).integrable le_rfl).const_mul _]
    exact sum_eq_zero fun p _ => by rw [integral_const_mul, x0_iid.mean, mul_zero]
  have ind : iIndepFun (term α M κ L t) P0 := by
    have h1 : iIndepFun (fun (k : ℕ) (ω : Amp) => sig α M κ L k * trig false (freq L k * t) * ω k false +
        sig α M κ L k * trig true (freq L k * t) * ω k true) P0 :=
      iIndepFun_infinitePi (X := fun (k : ℕ) (u : Bool → ℝ) => sig α M κ L k * trig false (freq L k * t) * u false +
        sig α M κ L k * trig true (freq L k * t) * u true) fun k =>
          ((measurable_pi_apply _).const_mul _).add ((measurable_pi_apply _).const_mul _)
    exact h1.precomp (g := fun k : ℕ => k + 1) fun i j hij => by simpa using hij
  let ℱ := Filtration.natural (term α M κ L t) sm
  have ad : ∀ n, StronglyMeasurable[ℱ n] fun ω => ∑ k ∈ range (n + 1), term α M κ L t k ω := fun n =>
    Finset.stronglyMeasurable_fun_sum _ fun k hk =>
      (Filtration.stronglyAdapted_natural sm k).mono (ℱ.mono (by have := mem_range.1 hk; omega))
  have mart : Martingale (fun n ω => ∑ k ∈ range (n + 1), term α M κ L t k ω) ℱ P0 := by
    refine martingale_of_condExp_sub_eq_zero_nat ad (fun n => integrable_finsetSum _ fun k _ => ti k) fun n => ?_
    have e : ((fun ω => ∑ k ∈ range (n + 1 + 1), term α M κ L t k ω) - fun ω => ∑ k ∈ range (n + 1), term α M κ L t k ω) =
        term α M κ L t (n + 1) := by
      funext ω; simp only [Pi.sub_apply]; rw [sum_range_succ (n := n + 1)]; ring
    rw [e]
    refine (ind.condExp_natural_ae_eq_of_lt sm (Nat.lt_succ_self n)).trans ?_
    rw [t0]; rfl
  have conv := mart.submartingale.ae_tendsto_limitProcess (R := (√(dC α M κ L 0)).toNNReal) fun n => by
    have := pathK_norm h (Nat.zero_le (n + 1)) t
    refine le_trans (le_of_eq ?_) this
    congr 1; funext ω
    rw [pathK_term, pathK_term]; simp
  filter_upwards [conv] with ω hω
  refine ⟨_, (tendsto_add_atTop_iff_nat 1).1 (hω.congr fun n => ?_)⟩
  rw [pathK_term]

/-- **The series of the infinite-mode path converges almost surely, for every time.** -/
theorem xi_tendsto (h : JP α g M κ L) (t : ℝ) :
    ∀ᵐ ω ∂P0, Tendsto (fun K : ℕ => path L ((0, amp α M κ L K ω) : Config K) t) atTop (𝓝 (xi α M κ L t ω)) := by
  filter_upwards [exists_lim h t] with ω hω using tendsto_nhds_limUnder hω

lemma pathK_meas (K : ℕ) : Measurable fun p : ℝ × Amp => path L ((0, amp α M κ L K p.2) : Config K) p.1 :=
  (path_cont L K).measurable.comp (((measurable_const.prodMk ((amp_meas K).comp measurable_snd))).prodMk measurable_fst)

lemma xi_meas : Measurable fun p : ℝ × Amp => xi α M κ L p.1 p.2 :=
  (StronglyMeasurable.limUnder (l := atTop) fun K : ℕ => (pathK_meas (α := α) (M := M) (κ := κ) (L := L) K).stronglyMeasurable).measurable

lemma xi_spec {t : ℝ} {ω : Amp}
    (h : ∃ l, Tendsto (fun K : ℕ => path L ((0, amp α M κ L K ω) : Config K) t) atTop (𝓝 l)) :
    Tendsto (fun K : ℕ => path L ((0, amp α M κ L K ω) : Config K) t) atTop (𝓝 (xi α M κ L t ω)) := tendsto_nhds_limUnder h

attribute [local irreducible] xi

lemma pathK_meas_t (K : ℕ) (t : ℝ) : Measurable fun ω : Amp => path L ((0, amp α M κ L K ω) : Config K) t := by
  simp only [pathK_eq]; exact lin_meas _ _

lemma pathK_cont (K : ℕ) (ω : Amp) : Continuous fun t => path L ((0, amp α M κ L K ω) : Config K) t := by
  simp only [path]; fun_prop

lemma xi_meas_t (ω : Amp) : Measurable fun t => xi α M κ L t ω := by
  have h1 : Measurable fun t : ℝ => (t, ω) := measurable_prodMk_right
  exact (xi_meas (α := α) (M := M) (κ := κ) (L := L)).comp h1

/-- The rate of convergence in the mean, uniform in time. -/
theorem xi_norm (h : JP α g M κ L) (K : ℕ) (t : ℝ) :
    ∫⁻ ω, ‖xi α M κ L t ω - path L ((0, amp α M κ L K ω) : Config K) t‖ₑ ∂P0 ≤ ENNReal.ofReal √(dC α M κ L K) := by
  have m : ∀ K : ℕ, Measurable fun ω : Amp => path L ((0, amp α M κ L K ω) : Config K) t := fun K => pathK_meas_t K t
  rw [← eLpNorm_one_eq_lintegral_enorm]
  refine (Lp.eLpNorm_lim_le_liminf_eLpNorm (f := fun (K' : ℕ) (ω : Amp) =>
    path L ((0, amp α M κ L K' ω) : Config K') t - path L ((0, amp α M κ L K ω) : Config K) t)
    (fun K' => ((m K').sub (m K)).aestronglyMeasurable) _ ?_).trans ?_
  · filter_upwards [xi_tendsto h t] with ω hω using hω.sub_const _
  · refine liminf_le_of_frequently_le' (Eventually.frequently ?_)
    filter_upwards [eventually_ge_atTop K] with K' hK using pathK_norm h hK t

/-- Almost every path is the limit of its partial sums at almost every time. -/
lemma xi_ae (h : JP α g M κ L) : ∀ᵐ ω ∂P0, ∀ᵐ t : ℝ,
    Tendsto (fun K : ℕ => path L ((0, amp α M κ L K ω) : Config K) t) atTop (𝓝 (xi α M κ L t ω)) := by
  have ms : MeasurableSet {p : ℝ × Amp | Tendsto (fun K : ℕ => path L ((0, amp α M κ L K p.2) : Config K) p.1) atTop
      (𝓝 (xi α M κ L p.1 p.2))} := by
    have e : {p : ℝ × Amp | Tendsto (fun K : ℕ => path L ((0, amp α M κ L K p.2) : Config K) p.1) atTop (𝓝 (xi α M κ L p.1 p.2))} =
        {p : ℝ × Amp | ∃ c, Tendsto (fun K : ℕ => path L ((0, amp α M κ L K p.2) : Config K) p.1) atTop (𝓝 c)} := by
      ext p; exact ⟨fun h => ⟨_, h⟩, fun h => xi_spec h⟩
    rw [e]; exact MeasureTheory.measurableSet_exists_tendsto fun K => pathK_meas K
  exact (Measure.ae_ae_comm (μ := (volume : Measure ℝ)) (ν := P0) ms).1 (Eventually.of_forall fun t => xi_tendsto h t)

/-! ### The Fourier coefficients of the infinite path -/

lemma fourier_partial (hL : 0 < L) {j K : ℕ} (hK : j + 1 ≤ K) (θ : ℝ) (ω : Amp) :
    ∫ t in (0:ℝ)..L, ((θ + path L ((0, amp α M κ L K ω) : Config K) t : ℝ) : ℂ) *
      Complex.exp (-(Complex.I * freq L (j + 1 : ℕ) * t)) =
    L / 2 * (((sig α M κ L (j + 1) * x0 (j + 1, false) ω : ℝ) : ℂ) - ((sig α M κ L (j + 1) * x0 (j + 1, true) ω : ℝ) : ℂ) * Complex.I) := by
  have := fourier_path hL ((θ, amp α M κ L K ω) : Config K) ⟨j, by omega⟩
  refine Eq.trans ?_ this
  unfold Junction.fourier
  refine intervalIntegral.integral_congr fun t _ => ?_
  beta_reduce
  rw [path_mean K θ]

/-- The `L¹(0,L)` distance of a path to its partial sum. -/
noncomputable def GG (α M κ L : ℝ) (K : ℕ) (ω : Amp) : ENNReal :=
  ∫⁻ t in Set.Ioc 0 L, ‖xi α M κ L t ω - path L ((0, amp α M κ L K ω) : Config K) t‖ₑ

lemma GG_meas (K : ℕ) : Measurable (GG α M κ L K) := by
  have j : Measurable fun p : ℝ × Amp => ‖xi α M κ L p.1 p.2 - path L ((0, amp α M κ L K p.2) : Config K) p.1‖ₑ :=
    ((xi_meas (α := α) (M := M) (κ := κ) (L := L)).sub (pathK_meas (α := α) (M := M) (κ := κ) (L := L) K)).enorm
  have j' : Measurable fun p : Amp × ℝ => ‖xi α M κ L p.2 p.1 - path L ((0, amp α M κ L K p.1) : Config K) p.2‖ₑ :=
    j.comp measurable_swap
  exact j'.lintegral_prod_right'

lemma GG_int (h : JP α g M κ L) (K : ℕ) : ∫⁻ ω, GG α M κ L K ω ∂P0 ≤ ENNReal.ofReal (L * √(dC α M κ L K)) := by
  have j : Measurable fun p : ℝ × Amp => ‖xi α M κ L p.1 p.2 - path L ((0, amp α M κ L K p.2) : Config K) p.1‖ₑ :=
    ((xi_meas (α := α) (M := M) (κ := κ) (L := L)).sub (pathK_meas (α := α) (M := M) (κ := κ) (L := L) K)).enorm
  have j' : Measurable fun p : Amp × ℝ => ‖xi α M κ L p.2 p.1 - path L ((0, amp α M κ L K p.1) : Config K) p.2‖ₑ :=
    j.comp measurable_swap
  unfold GG
  rw [lintegral_lintegral_swap j'.aemeasurable]
  refine (lintegral_mono fun t => xi_norm h K t).trans (le_of_eq ?_)
  rw [lintegral_const, Measure.restrict_apply_univ, Real.volume_Ioc, sub_zero, mul_comm, ← ENNReal.ofReal_mul h.hL.le]

/-- Almost surely the Fourier coefficients of the infinite path are the amplitudes. -/
theorem fourier_xi (h : JP α g M κ L) {k : ℕ} (hk : 1 ≤ k) : ∀ᵐ ω ∂P0, ∀ θ : ℝ,
    Junction.fourier L (fun t => θ + xi α M κ L t ω) (freq L k) =
      L / 2 * (((sig α M κ L k * x0 (k, false) ω : ℝ) : ℂ) - ((sig α M κ L k * x0 (k, true) ω : ℝ) : ℂ) * Complex.I) := by
  have hL := h.hL
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  obtain ⟨c, hc⟩ : ∃ c : Amp → ℂ, c = fun ω => L / 2 * (((sig α M κ L (j + 1) * x0 (j + 1, false) ω : ℝ) : ℂ) -
    ((sig α M κ L (j + 1) * x0 (j + 1, true) ω : ℝ) : ℂ) * Complex.I) := ⟨_, rfl⟩
  obtain ⟨e, he⟩ : ∃ e : ℝ → ℂ, e = fun t : ℝ => Complex.exp (-(Complex.I * freq L (j + 1 : ℕ) * t)) := ⟨_, rfl⟩
  have ec : Continuous e := by rw [he]; fun_prop
  have en : ∀ t, ‖e t‖ = 1 := fun t => by
    rw [he]; beta_reduce
    rw [show (-(Complex.I * (freq L (j + 1 : ℕ) : ℂ) * t) : ℂ) = ((-(freq L (j + 1 : ℕ) * t) : ℝ) : ℂ) * Complex.I by push_cast; ring]
    exact Complex.norm_exp_ofReal_mul_I _
  have fK : ∀ (K : ℕ), j + 1 ≤ K → ∀ (θ : ℝ) (ω : Amp),
      ∫ t in (0:ℝ)..L, ((θ + path L ((0, amp α M κ L K ω) : Config K) t : ℝ) : ℂ) * e t = c ω := fun K hK θ ω => by
    rw [hc, he]; exact fourier_partial hL hK θ ω
  obtain ⟨G, hG⟩ : ∃ G : ℕ → Amp → ENNReal, G = GG α M κ L := ⟨_, rfl⟩
  have pm := fun (K : ℕ) (ω : Amp) => pathK_cont (α := α) (M := M) (κ := κ) (L := L) K ω
  have xm := fun ω : Amp => xi_meas_t (α := α) (M := M) (κ := κ) (L := L) ω
  have Gm : ∀ K, Measurable (G K) := fun K => hG ▸ GG_meas K
  have GI : ∀ K, ∫⁻ ω, G K ω ∂P0 ≤ ENNReal.ofReal (L * √(dC α M κ L K)) := fun K => hG ▸ GG_int h K
  have Glim : Tendsto (fun K => ENNReal.ofReal (L * √(dC α M κ L K))) atTop (𝓝 0) := by
    have := (((continuous_sqrt.tendsto 0).comp (dC_lim h)).const_mul L)
    rw [sqrt_zero, mul_zero] at this
    have t := (ENNReal.continuous_ofReal.tendsto _).comp this
    rw [ENNReal.ofReal_zero] at t; exact t
  -- the infimum over `K` vanishes almost surely
  have z : ∀ᵐ ω ∂P0, ⨅ K : ℕ, G (K + (j + 1)) ω = 0 := by
    refine (lintegral_eq_zero_iff (.iInf fun K => Gm _)).1 (le_antisymm ?_ bot_le)
    refine ge_of_tendsto' (Glim.comp (tendsto_add_atTop_nat (j + 1))) fun K => ?_
    exact (lintegral_mono fun ω => iInf_le _ K).trans (GI _)
  have fin : ∀ᵐ ω ∂P0, G (j + 1) ω < ⊤ :=
    ae_lt_top (Gm _) (ne_top_of_le_ne_top ENNReal.ofReal_ne_top (GI _))
  filter_upwards [z, fin] with ω hz hf θ
  have xI : IntegrableOn (fun t => xi α M κ L t ω) (Set.Ioc 0 L) := by
    have i1 : IntegrableOn (fun t => xi α M κ L t ω - path L ((0, amp α M κ L (j + 1) ω) : Config (j + 1)) t) (Set.Ioc 0 L) :=
      ⟨((xm ω).sub (pm _ ω).measurable).aestronglyMeasurable, by rw [hG] at hf; exact hf⟩
    have := i1.add ((pm (j + 1) ω).integrableOn_Ioc (a := 0) (b := L))
    refine this.congr (Eventually.of_forall fun t => ?_)
    simp
  have bd : ∀ K : ℕ, ‖Junction.fourier L (fun t => θ + xi α M κ L t ω) (freq L (j + 1 : ℕ)) - c ω‖ₑ ≤ G (K + (j + 1)) ω := fun K => by
    have a1 : IntervalIntegrable (fun t => ((θ + xi α M κ L t ω : ℝ) : ℂ) * e t) volume 0 L := by
      rw [intervalIntegrable_iff_integrableOn_Ioc_of_le hL.le]
      exact (((integrable_const θ).add xI).ofReal (𝕜 := ℂ)).mul_bdd (c := 1) ec.aestronglyMeasurable
        (Eventually.of_forall fun t => (en t).le)
    have a2 : IntervalIntegrable (fun t => ((θ + path L ((0, amp α M κ L (K + (j + 1)) ω) : Config (K + (j + 1))) t : ℝ) : ℂ) * e t)
        volume 0 L := by
      refine Continuous.intervalIntegrable ?_ _ _
      exact (Complex.continuous_ofReal.comp (continuous_const.add (pm _ ω))).mul ec
    have e1 : Junction.fourier L (fun t => θ + xi α M κ L t ω) (freq L (j + 1 : ℕ)) =
        ∫ t in (0:ℝ)..L, ((θ + xi α M κ L t ω : ℝ) : ℂ) * e t := by rw [he]; rfl
    rw [e1, ← fK (K + (j + 1)) (by omega) θ ω, ← intervalIntegral.integral_sub a1 a2, intervalIntegral.integral_of_le hL.le, hG, GG]
    refine (enorm_integral_le_lintegral_enorm _).trans (lintegral_mono fun t => le_of_eq ?_)
    rw [← sub_mul, enorm_mul, ← Complex.ofReal_sub, add_sub_add_left_eq_sub]
    rw [show ‖e t‖ₑ = 1 by rw [← ofReal_norm_eq_enorm, en, ENNReal.ofReal_one], mul_one]
    rw [← ofReal_norm_eq_enorm, Complex.norm_real, ofReal_norm_eq_enorm]
  have : ‖Junction.fourier L (fun t => θ + xi α M κ L t ω) (freq L (j + 1 : ℕ)) - c ω‖ₑ = 0 :=
    le_antisymm ((le_iInf bd).trans hz.le) bot_le
  rw [enorm_eq_zero, sub_eq_zero] at this
  rw [this, hc]

/-! ### Convergence of the expectations -/

lemma V_abs (hL : 0 < L) (hg : 0 ≤ g) (u : ℝ → ℝ) : |g * ∫ t in (0:ℝ)..L, cos (u t)| ≤ g * L := by
  rw [abs_mul, abs_of_nonneg hg]
  refine mul_le_mul_of_nonneg_left ?_ hg
  have := intervalIntegral.norm_integral_le_of_norm_le_const (a := 0) (b := L) (C := 1)
    (f := fun t => cos (u t)) fun t _ => abs_cos_le_one _
  simpa [abs_of_pos hL] using this

/-- The interaction with `K` modes. -/
noncomputable def VK (α g M κ L : ℝ) (K : ℕ) (c : ℝ × Amp) : ℝ :=
  g * ∫ t in (0:ℝ)..L, cos (path L ((c.1, amp α M κ L K c.2) : Config K) t)

lemma VK_meas (h : JP α g M κ L) (K : ℕ) : Measurable (VK α g M κ L K) := by
  have : VK α g M κ L K = fun c => g * cosInt L (modes K) (cC α M κ L K) x0 c.1 c.2 := by
    funext c; simp only [VK, path_amp, cosInt]
  rw [this]; exact (cosInt_meas h.hL (cC_meas K) x0_iid.meas).const_mul g

lemma VK_lim (h : JP α g M κ L) : ∀ᵐ c ∂refInf, Tendsto (fun K => VK α g M κ L K c) atTop (𝓝 (VInf α g M κ L c)) := by
  have q : ∀ᵐ c ∂refInf, ∀ᵐ t : ℝ,
      Tendsto (fun K : ℕ => path L ((0, amp α M κ L K c.2) : Config K) t) atTop (𝓝 (xi α M κ L t c.2)) :=
    Measure.quasiMeasurePreserving_snd.ae (xi_ae h)
  filter_upwards [q] with c hc
  refine Tendsto.const_mul g ?_
  refine intervalIntegral.tendsto_integral_filter_of_dominated_convergence (fun _ => 1)
    (Eventually.of_forall fun K => ?_) (Eventually.of_forall fun K => Eventually.of_forall fun t _ => abs_cos_le_one _)
    intervalIntegrable_const ?_
  · exact (continuous_cos.comp ((path_cont L K).comp (Continuous.prodMk_right _))).aestronglyMeasurable
  · filter_upwards [hc] with t ht _
    have := (continuous_cos.tendsto _).comp (ht.const_add c.1)
    refine this.congr fun K => ?_
    simp only [Function.comp]; rw [← path_mean]

instance : IsFiniteMeasure refInf := by
  have : IsFiniteMeasure ((volume : Measure ℝ).restrict (Set.Icc 0 (2 * π))) := ⟨by
    rw [Measure.restrict_apply_univ, Real.volume_Icc]; exact ENNReal.ofReal_lt_top⟩
  unfold refInf; infer_instance

lemma weight_int (h : JP α g M κ L) {ρ : Amp → ℝ} (ρi : Integrable ρ P0) (K : ℕ) :
    Integrable (fun c : ℝ × Amp => ρ c.2 * exp (VK α g M κ L K c)) refInf := by
  have i2 : Integrable (fun c : ℝ × Amp => ρ c.2) refInf := by
    have : IsFiniteMeasure ((volume : Measure ℝ).restrict (Set.Icc 0 (2 * π))) := ⟨by
      rw [Measure.restrict_apply_univ, Real.volume_Icc]; exact ENNReal.ofReal_lt_top⟩
    exact ρi.comp_snd _
  exact i2.mul_bdd (c := exp (g * L)) (VK_meas h K).exp.aestronglyMeasurable (Eventually.of_forall fun c => by
    rw [Real.norm_of_nonneg (exp_pos _).le]; exact exp_le_exp.2 (abs_le.1 (V_abs h.hL h.hg _)).2)

lemma expD_prod (h : JP α g M κ L) {ρ : Amp → ℝ} (ρi : Integrable ρ P0) (K : ℕ) :
    ∫ c, ρ c.2 * exp (VK α g M κ L K c) ∂refInf = 2 * π * expD α g M κ L x0 P0 K ρ := by
  have pi0 := pi_pos
  have i := weight_int h ρi K
  unfold refInf at i ⊢
  rw [integral_prod _ i, expD, mean, ← mul_assoc, mul_inv_cancel₀ (by positivity), one_mul]
  refine integral_congr_ae (Eventually.of_forall fun θ => ?_)
  simp only [expT, VK, path_amp, cosInt]

lemma weight_lim (h : JP α g M κ L) {ρ : Amp → ℝ} (ρi : Integrable ρ P0) :
    Tendsto (fun K => ∫ c, ρ c.2 * exp (VK α g M κ L K c) ∂refInf) atTop (𝓝 (∫ c, ρ c.2 * exp (VInf α g M κ L c) ∂refInf)) := by
  have i2 : Integrable (fun c : ℝ × Amp => ρ c.2) refInf := by
    have : IsFiniteMeasure ((volume : Measure ℝ).restrict (Set.Icc 0 (2 * π))) := ⟨by
      rw [Measure.restrict_apply_univ, Real.volume_Icc]; exact ENNReal.ofReal_lt_top⟩
    exact ρi.comp_snd _
  refine tendsto_integral_of_dominated_convergence (fun c => ‖ρ c.2‖ * exp (g * L))
    (fun K => (weight_int h ρi K).aestronglyMeasurable) (i2.norm.mul_const _) (fun K => Eventually.of_forall fun c => ?_) ?_
  · rw [norm_mul, Real.norm_of_nonneg (exp_pos _).le]
    exact mul_le_mul_of_nonneg_left (exp_le_exp.2 (abs_le.1 (V_abs h.hL h.hg _)).2) (norm_nonneg _)
  · filter_upwards [VK_lim h] with c hc
    exact ((continuous_exp.tendsto _).comp hc).const_mul _

/-- The partition function of the model with all modes is a positive number. -/
theorem ZInf_pos (h : JP α g M κ L) : 0 < ZInf α g M κ L := by
  have pi0 := pi_pos
  have t := weight_lim h (ρ := fun _ => 1) (integrable_const _)
  simp only [one_mul] at t
  refine lt_of_lt_of_le (by positivity : 0 < 2 * π * exp (-(g * L))) (ge_of_tendsto' t fun K => ?_)
  have := expD_prod h (ρ := fun _ => 1) (integrable_const _) K
  simp only [one_mul] at this
  rw [this]
  exact mul_le_mul_of_nonneg_left (expD_one_ge h K) (by positivity)

/-- **The literal finite-mode quantity converges to the expectation in the model with all modes.** -/
theorem PK_tendsto_PInf (h : JP α g M κ L) {k : ℕ} (hk : 1 ≤ k) :
    Tendsto (fun K => PK α g M κ L K k) atTop (𝓝 (PInf α g M κ L k)) := by
  have hL := h.hL
  have pi0 := pi_pos
  have r1 : Integrable (rho k) P0 := (rho_memLp k).integrable (by norm_num)
  have n1 := (weight_lim h r1).const_mul (L / 4 * sig α M κ L k ^ 2)
  have n2 := weight_lim h (ρ := fun _ => 1) (integrable_const _)
  simp only [one_mul] at n2
  have num : ∫ c, ‖Junction.fourier L (fun t => c.1 + xi α M κ L t c.2) (freq L k)‖ ^ 2 / L * exp (VInf α g M κ L c) ∂refInf =
      L / 4 * sig α M κ L k ^ 2 * ∫ c, rho k c.2 * exp (VInf α g M κ L c) ∂refInf := by
    rw [← integral_const_mul]
    refine integral_congr_ae ?_
    have q : ∀ᵐ c ∂refInf, ∀ θ : ℝ, _ := Measure.quasiMeasurePreserving_snd.ae (fourier_xi h hk)
    filter_upwards [q] with c hc
    have e : ‖Junction.fourier L (fun t => c.1 + xi α M κ L t c.2) (freq L k)‖ ^ 2 =
        L ^ 2 / 4 * (sig α M κ L k ^ 2 * rho k c.2) := by
      rw [hc c.1, ← Complex.normSq_eq_norm_sq]
      rw [show (L / 2 * (((sig α M κ L k * x0 (k, false) c.2 : ℝ) : ℂ) - ((sig α M κ L k * x0 (k, true) c.2 : ℝ) : ℂ) * Complex.I) : ℂ) =
        ⟨L / 2 * (sig α M κ L k * x0 (k, false) c.2), -(L / 2 * (sig α M κ L k * x0 (k, true) c.2))⟩ by
          apply Complex.ext <;> simp, Complex.normSq_mk]
      unfold rho; ring
    rw [e]; field_simp
  rw [PInf, num]
  refine (n1.div n2 (ZInf_pos h).ne').congr' ?_
  filter_upwards [eventually_ge_atTop k] with K hK
  rw [PK_eq h hk hK, Pi.div_apply, expD_prod h r1]
  have := expD_prod h (ρ := fun _ => 1) (integrable_const _) K
  simp only [one_mul] at this
  rw [this]
  have d := (exp_pos _).trans_le (expD_one_ge h K)
  field_simp

theorem rK_tendsto_rInf (h : JP α g M κ L) {k : ℕ} (hk : 1 ≤ k) :
    Tendsto (fun K => rK α g M κ L K k) atTop (𝓝 (rInf α g M κ L k)) := (PK_tendsto_PInf h hk).const_mul _

end Schmid.Lat

namespace Schmid

open Junction Filter Topology Lat

/-- Every function `r` as in part 1 of `MainStatement` is the impedance ratio of the model with all modes. -/
theorem r_eq_rInf {α g M κ : ℝ} (hα : 0 < α) (hg : 0 ≤ g) (hM : 0 < M) (hκ : 0 ≤ κ) {r : ℝ → ℕ → ℝ}
    (hr : ∀ L > 0, ∀ k ≥ 1, Tendsto (fun K => rK α g M κ L K k) atTop (𝓝 (r L k))) :
    ∀ L > 0, ∀ k ≥ 1, r L k = rInf α g M κ L k := fun L hL k hk =>
  tendsto_nhds_unique (hr L hL k hk) (rK_tendsto_rInf ⟨hα, hg, hM, hκ, hL⟩ hk)

/-- **The Main Theorem for the model with all modes**: `rInf = (α/2π) w ⟨|φ_w|²⟩/L`, expectation of the Gaussian path weighted
by `exp(g ∫_0^L cos φ)`. -/
theorem main_theorem_path (α g M κ : ℝ) (hα : 0 < α) (hg : 0 < g) (hM : 0 < M) (hκ : 0 ≤ κ) :
    (∀ L > 0, ∀ k ≥ 1, Tendsto (fun K => rK α g M κ L K k) atTop (𝓝 (rInf α g M κ L k))) ∧
    (∀ L > 0, ∀ k ≥ 1, 0 ≤ rInf α g M κ L k ∧ rInf α g M κ L k ≤ 1 + κ * freq L k) ∧
    (1 < α → ∀ ε > 0, ∃ w₀ > 0, ∀ L > 0, ∀ k ≥ 1, freq L k ≤ w₀ → rInf α g M κ L k ≤ ε) ∧
    (α < 1 → ∀ ε > 0, ∃ w₀ > 0, ∀ L > 0, ∀ k ≥ 1, freq L k ≤ w₀ → 1 - ε ≤ rInf α g M κ L k) := by
  obtain ⟨r, h1, h2, h3, h4⟩ := main_theorem α g M κ hα hg hM hκ
  have e := r_eq_rInf hα hg.le hM hκ h1
  refine ⟨fun L hL k hk => e L hL k hk ▸ h1 L hL k hk, fun L hL k hk => e L hL k hk ▸ h2 L hL k hk, fun ha ε e0 => ?_, fun ha ε e0 => ?_⟩
  · obtain ⟨w₀, w0, H⟩ := h3 ha ε e0
    exact ⟨w₀, w0, fun L hL k hk hw => e L hL k hk ▸ H L hL k hk hw⟩
  · obtain ⟨w₀, w0, H⟩ := h4 ha ε e0
    exact ⟨w₀, w0, fun L hL k hk hw => e L hL k hk ▸ H L hL k hk hw⟩

/-- Task (P) for the model with all modes. -/
theorem task_P_path {α g M κ : ℝ} (hα : 0 < α) (hg : 0 < g) (hM : 0 < M) (hκ : 0 ≤ κ) :
    (1 < α → ∀ ε > 0, ∀ᶠ ω in 𝓝[>] (0:ℝ), ∀ᶠ β in atTop, |mu (rInf α g M κ) β ω| ≤ ε) ∧
    (α < 1 → ∀ ε > 0, ∀ᶠ ω in 𝓝[>] (0:ℝ), ∀ᶠ β in atTop, |mu (rInf α g M κ) β ω - 1| ≤ ε) := by
  obtain ⟨r, h1, h3, h4⟩ := task_P hα hg hM hκ
  have e := r_eq_rInf hα hg.le hM hκ h1
  have key : ∀ ω : ℝ, 0 < ω → ∀ β : ℝ, 0 < β → mu (rInf α g M κ) β ω = mu r β ω := fun ω h0 β hβ =>
    (e β hβ _ (freq_ceil hβ h0).1).symm
  refine ⟨fun ha ε e0 => ?_, fun ha ε e0 => ?_⟩
  · filter_upwards [h3 ha ε e0, self_mem_nhdsWithin] with ω hω h0
    filter_upwards [hω, eventually_gt_atTop 0] with β hβ b0
    rw [key ω h0 β b0]; exact hβ
  · filter_upwards [h4 ha ε e0, self_mem_nhdsWithin] with ω hω h0
    filter_upwards [hω, eventually_gt_atTop 0] with β hβ b0
    rw [key ω h0 β b0]; exact hβ

end Schmid
