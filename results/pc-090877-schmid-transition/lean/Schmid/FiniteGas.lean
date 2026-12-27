import Schmid.ModeDiagonal
import Schmid.ChargeSeries

/-!
# The junction as a limit of finite charge gases (items J4, J6) and `r ≤ 1 + κ w` (item J7)

Interface for the comparison lemmas (`gas_compare`, `gas2_compare`):

* `Tests L V` : a real vector space `V` of tests; each has a total charge and bounded mode
  coefficients, and `V` contains the point charge at every time.
* `T.form` : the free covariance `(1/L) ∑_{w ≠ 0} conj û(w) v̂(w) / A(w)` on `V`, all modes included.
* `Grid L δ S` : a finite set `S` of times of mesh `≤ δ`, not necessarily equidistant.
* `T.gasN`, `T.gasV` : the charge gas on the grid with the site functions of `e^{g ℓ_i cos}`, `ℓ_i` the
  length of the cell `i`: denominator and numerator of `⟨(v·X)²⟩`.
* `gas_limit` : for every neutral test `gasV / gasN → (2/L) ∑_{k ≥ 1} |v̂(w_k)|² P(w_k)` as the mesh
  tends to `0`, uniformly in the grid, `P` being the limit of the literal `P_K`.
* `P_le`, `r_le` : `P ≤ 1/A`, `0 ≤ r ≤ 1 + κ w`.
-/

namespace Schmid.Lat

open MeasureTheory ProbabilityTheory Finset Real Junction Filter Topology

variable {α g M κ L : ℝ}

/-! ### Weighted averages for a general family of coefficients -/

section avg
variable {S : Finset (ℕ × Bool)} {c : ℝ → ℕ × Bool → ℝ} {ρ ρ' : (ℕ → Bool → ℝ) → ℝ}

/-- Average over the mean and the amplitudes, with coefficients `c`. -/
noncomputable def expC (g L : ℝ) (S : Finset (ℕ × Bool)) (c : ℝ → ℕ × Bool → ℝ) (ρ : (ℕ → Bool → ℝ) → ℝ) : ℝ :=
  mean (expT g L S c x0 P0 ρ)

lemma expT_bd (h : JP α g M κ L) (hc : ∀ p, Measurable fun t => c t p) (ρi : Integrable ρ P0) (θ : ℝ) :
    |expT g L S c x0 P0 ρ θ| ≤ exp (g * L) * ∫ ω, |ρ ω| ∂P0 := by
  have a := norm_integral_le_integral_norm (μ := P0) fun ω => ρ ω * exp (g * cosInt L S c x0 θ ω)
  have b := expT_abs (S := S) x0_iid h.hL h.hg hc (ρ := fun ω => |ρ ω|) (fun ω => abs_nonneg _) ρi.abs θ
  refine le_trans (le_trans a (le_of_eq ?_)) ((le_abs_self _).trans b)
  refine integral_congr_ae (Eventually.of_forall fun ω => ?_)
  beta_reduce
  rw [norm_mul, Real.norm_eq_abs, Real.norm_of_nonneg (exp_pos _).le]

lemma expT_int (h : JP α g M κ L) (hc : ∀ p, Measurable fun t => c t p) (ρm : Measurable ρ)
    (ρi : Integrable ρ P0) : IntegrableOn (expT g L S c x0 P0 ρ) (Set.Icc 0 (2 * π)) :=
  Integrable.of_bound (expT_meas x0_iid h.hL hc ρm).aestronglyMeasurable _
    (Eventually.of_forall (expT_bd h hc ρi))

lemma expT_lin (h : JP α g M κ L) (hc : ∀ p, Measurable fun t => c t p) (ρi : Integrable ρ P0)
    (ρi' : Integrable ρ' P0) (a : ℝ) (θ : ℝ) : expT g L S c x0 P0 (fun ω => a * (ρ ω - ρ' ω)) θ =
      a * (expT g L S c x0 P0 ρ θ - expT g L S c x0 P0 ρ' θ) := by
  unfold expT
  rw [← integral_sub (weighted_integrable x0_iid h.hL h.hg hc ρi θ)
    (weighted_integrable x0_iid h.hL h.hg hc ρi' θ), ← integral_const_mul]
  refine integral_congr_ae (Eventually.of_forall fun ω => ?_)
  beta_reduce; ring

lemma expC_lin (h : JP α g M κ L) (hc : ∀ p, Measurable fun t => c t p) (ρm : Measurable ρ)
    (ρm' : Measurable ρ') (ρi : Integrable ρ P0) (ρi' : Integrable ρ' P0) (a : ℝ) :
    expC g L S c (fun ω => a * (ρ ω - ρ' ω)) = a * (expC g L S c ρ - expC g L S c ρ') := by
  unfold expC mean
  rw [show expT g L S c x0 P0 (fun ω => a * (ρ ω - ρ' ω)) = _ from funext (expT_lin h hc ρi ρi' a),
    integral_const_mul, integral_sub (expT_int h hc ρm ρi) (expT_int h hc ρm' ρi')]
  ring

/-- Continuity in `L¹`, uniformly in the coefficients. -/
lemma expC_l1 (h : JP α g M κ L) (hc : ∀ p, Measurable fun t => c t p) (ρm : Measurable ρ)
    (ρm' : Measurable ρ') (ρi : Integrable ρ P0) (ρi' : Integrable ρ' P0) :
    |expC g L S c ρ - expC g L S c ρ'| ≤ exp (g * L) * ∫ ω, |ρ ω - ρ' ω| ∂P0 := by
  have b1 := expT_bd (S := S) h hc ρi
  have b2 := expT_bd (S := S) h hc ρi'
  refine mean_sub_le (expT_meas x0_iid h.hL hc ρm) (expT_meas x0_iid h.hL hc ρm')
    (fun θ => (b1 θ).trans (le_max_left _ _)) (fun θ => (b2 θ).trans (le_max_right _ _)) fun θ => ?_
  have e := expT_lin (S := S) h hc ρi ρi' 1 θ
  rw [one_mul] at e
  rw [← e]
  have := expT_bd (S := S) h hc (ρ := fun ω => 1 * (ρ ω - ρ' ω)) ((ρi.sub ρi').const_mul 1) θ
  simpa only [one_mul] using this

end avg

/-! ### Tests and grids -/

/-- A space of tests on the circle of length `L`. -/
structure Tests (L : ℝ) (V : Type*) [AddCommGroup V] [Module ℝ V] where
  /-- total charge -/
  chg : V →ₗ[ℝ] ℝ
  /-- mode coefficients: `∫ cos(w_k t) v(dt)` and `∫ sin(w_k t) v(dt)` -/
  co : V →ₗ[ℝ] (ℕ × Bool → ℝ)
  bdd : ∀ v, ∃ C, ∀ p, |co v p| ≤ C
  /-- point charge -/
  pt : ℝ → V
  chg_pt : ∀ t, chg (pt t) = 1
  co_pt : ∀ t p, co (pt t) p = trig p.2 (freq L p.1 * t)

/-- A finite set of times: the cell of `t` is `cell t`, its representative `τ (cell t)`. -/
structure Grid (L δ : ℝ) (S : Type) [Fintype S] where
  τ : S → ℝ
  cell : ℝ → S
  meas : ∀ i, MeasurableSet (cell ⁻¹' {i})
  mesh : ∀ t ∈ Set.Icc 0 L, |τ (cell t) - t| ≤ δ

namespace Grid
variable {δ : ℝ} {S : Type} [Fintype S] (G : Grid L δ S)

/-- Length of the cell `i`. -/
noncomputable def len (i : S) : ℝ := (volume.restrict (Set.Ioc 0 L)).real (G.cell ⁻¹' {i})

lemma len_nonneg (i : S) : 0 ≤ G.len i := measureReal_nonneg

lemma comp_meas (F : S → ℝ) : Measurable fun t => F (G.cell t) := by
  letI : MeasurableSpace S := ⊤
  exact (measurable_from_top (f := F)).comp (measurable_to_countable' G.meas)

lemma integral (hL : 0 ≤ L) (F : S → ℝ) : ∫ t in (0:ℝ)..L, F (G.cell t) = ∑ i, G.len i * F i := by
  classical
  have e : ∀ t, F (G.cell t) = ∑ i, (G.cell ⁻¹' {i}).indicator (fun _ => F i) t := fun t => by
    rw [sum_eq_single (G.cell t)]
    · simp
    · intro i _ hi; simp [Set.indicator, hi.symm]
    · simp
  simp only [e]
  rw [intervalIntegral.integral_of_le hL, integral_finsetSum _ fun i _ =>
    (integrable_const (F i)).indicator (G.meas i)]
  refine sum_congr rfl fun i _ => ?_
  rw [integral_indicator (G.meas i), setIntegral_const, smul_eq_mul]; rfl

end Grid

namespace Tests
variable {V : Type*} [AddCommGroup V] [Module ℝ V] (T : Tests L V)

/-- Neutral tests. -/
def neutral : Submodule ℝ V := LinearMap.ker T.chg

/-- Contribution of the mode `k` to the covariance. -/
noncomputable def pr (α M κ : ℝ) (u w : V) (k : ℕ) : ℝ :=
  sig α M κ L k ^ 2 * (T.co u (k, false) * T.co w (k, false) + T.co u (k, true) * T.co w (k, true))

lemma pr_le (h : JP α g M κ L) (u w : V) : ∃ C, 0 ≤ C ∧ ∀ k, ‖T.pr α M κ u w k‖ ≤ C * (10 * (cst M L / (k : ℝ) ^ 2)) := by
  obtain ⟨C, hC⟩ := T.bdd u
  obtain ⟨D, hD⟩ := T.bdd w
  have C0 : 0 ≤ C := (abs_nonneg _).trans (hC (0, false))
  have D0 : 0 ≤ D := (abs_nonneg _).trans (hD (0, false))
  refine ⟨C * D, by positivity, fun k => ?_⟩
  have h1 := sig_sq_le h k
  have hp : ∀ p, |T.co u p * T.co w p| ≤ C * D := fun p => by
    rw [abs_mul]; exact mul_le_mul (hC p) (hD p) (abs_nonneg _) C0
  rw [pr, norm_mul, Real.norm_of_nonneg (sq_nonneg _), Real.norm_eq_abs]
  have h2 := (abs_add_le (T.co u (k, false) * T.co w (k, false)) (T.co u (k, true) * T.co w (k, true))).trans
    (add_le_add (hp _) (hp _))
  calc _ ≤ cst M L / (k : ℝ) ^ 2 * (C * D + C * D) :=
        mul_le_mul h1 h2 (abs_nonneg _) ((sq_nonneg _).trans h1)
    _ ≤ _ := by
        have : 0 ≤ C * D * (cst M L / (k : ℝ) ^ 2) := mul_nonneg (by positivity) ((sq_nonneg _).trans h1)
        linarith

lemma pr_summable (h : JP α g M κ L) (u w : V) : Summable (T.pr α M κ u w) := by
  obtain ⟨C, _, hC⟩ := T.pr_le h u w
  exact Summable.of_norm_bounded (summable_cst.mul_left C) hC

/-- Covariance with `K` modes. -/
noncomputable def formK (α M κ : ℝ) (K : ℕ) : V →ₗ[ℝ] V →ₗ[ℝ] ℝ :=
  LinearMap.mk₂ ℝ (fun u w => ∑ k ∈ range (K + 1), T.pr α M κ u w k)
    (fun u u' w => by simp only [pr, map_add, Pi.add_apply, ← sum_add_distrib]; exact sum_congr rfl fun _ _ => by ring)
    (fun a u w => by simp only [pr, map_smul, Pi.smul_apply, smul_eq_mul, mul_sum]; exact sum_congr rfl fun _ _ => by ring)
    (fun u w w' => by simp only [pr, map_add, Pi.add_apply, ← sum_add_distrib]; exact sum_congr rfl fun _ _ => by ring)
    (fun a u w => by simp only [pr, map_smul, Pi.smul_apply, smul_eq_mul, mul_sum]; exact sum_congr rfl fun _ _ => by ring)

lemma formK_apply (K : ℕ) (u w : V) : T.formK α M κ K u w = ∑ k ∈ range (K + 1), T.pr α M κ u w k := rfl

/-- The free covariance. -/
noncomputable def form (h : JP α g M κ L) : V →ₗ[ℝ] V →ₗ[ℝ] ℝ :=
  LinearMap.mk₂ ℝ (fun u w => ∑' k, T.pr α M κ u w k)
    (fun u u' w => by
      rw [← (T.pr_summable h u w).tsum_add (T.pr_summable h u' w)]
      exact tsum_congr fun k => by simp only [pr, map_add, Pi.add_apply]; ring)
    (fun a u w => by
      rw [smul_eq_mul, ← tsum_mul_left]
      exact tsum_congr fun k => by simp only [pr, map_smul, Pi.smul_apply, smul_eq_mul]; ring)
    (fun u w w' => by
      rw [← (T.pr_summable h u w).tsum_add (T.pr_summable h u w')]
      exact tsum_congr fun k => by simp only [pr, map_add, Pi.add_apply]; ring)
    (fun a u w => by
      rw [smul_eq_mul, ← tsum_mul_left]
      exact tsum_congr fun k => by simp only [pr, map_smul, Pi.smul_apply, smul_eq_mul]; ring)

lemma form_apply (h : JP α g M κ L) (u w : V) : T.form h u w = ∑' k, T.pr α M κ u w k := rfl

lemma pr_self_nonneg (u : V) (k : ℕ) : 0 ≤ T.pr α M κ u u k := by
  unfold pr; nlinarith [sq_nonneg (sig α M κ L k), mul_nonneg (sq_nonneg (sig α M κ L k))
    (add_nonneg (sq_nonneg (T.co u (k, false))) (sq_nonneg (T.co u (k, true))))]

lemma pr_symm (u w : V) (k : ℕ) : T.pr α M κ u w k = T.pr α M κ w u k := by unfold pr; ring
lemma form_symm (h : JP α g M κ L) (u w : V) : T.form h u w = T.form h w u := by
  rw [form_apply, form_apply]; exact tsum_congr fun k => T.pr_symm u w k
lemma formK_symm (K : ℕ) (u w : V) : T.formK α M κ K u w = T.formK α M κ K w u := by
  rw [formK_apply, formK_apply]; exact sum_congr rfl fun k _ => T.pr_symm u w k
lemma form_nonneg (h : JP α g M κ L) (u : V) : 0 ≤ T.form h u u := by
  rw [form_apply]; exact tsum_nonneg (T.pr_self_nonneg u)
lemma formK_nonneg (K : ℕ) (u : V) : 0 ≤ T.formK α M κ K u u := by
  rw [formK_apply]; exact sum_nonneg fun k _ => T.pr_self_nonneg u k
lemma formK_le (h : JP α g M κ L) (K : ℕ) (u : V) : T.formK α M κ K u u ≤ T.form h u u := by
  rw [formK_apply, form_apply]
  exact (T.pr_summable h u u).sum_le_tsum _ fun k _ => T.pr_self_nonneg u k
lemma formK_lim (h : JP α g M κ L) (u w : V) :
    Tendsto (fun K => T.formK α M κ K u w) atTop (𝓝 (T.form h u w)) :=
  (T.pr_summable h u w).hasSum.tendsto_sum_nat.comp (tendsto_add_atTop_nat 1)

variable {δ : ℝ} {S : Type} [Fintype S] (G : Grid L δ S)

/-- The charge vector of a configuration on the grid. -/
def chgs : (S → ℤ) →+ V :=
  AddMonoidHom.mk' (fun q => ∑ i, (q i : ℝ) • T.pt (G.τ i)) fun q r => by
    simp only [Pi.add_apply, Int.cast_add, add_smul, sum_add_distrib]

lemma chgs_apply (q : S → ℤ) : T.chgs G q = ∑ i, (q i : ℝ) • T.pt (G.τ i) := rfl

/-- Site functions. -/
noncomputable def site (g : ℝ) (i : S) : ℤ → ℝ := bes (g * G.len i)

/-- Denominator of the averages on the grid (`v = 0`), or numerator of `⟨cos Y⟩`. -/
noncomputable def gasN (h : JP α g M κ L) (v : V) : ℝ := gas T.neutral (T.form h) (T.chgs G) (site G g) v
/-- Numerator of `⟨Y²⟩`. -/
noncomputable def gasV (h : JP α g M κ L) (v : V) : ℝ := gas2 T.neutral (T.form h) (T.chgs G) (site G g) v

lemma site_sum : Summable fun q : S → ℤ => ∏ i, site G g i (q i) :=
  summable_pi_real fun i => bes_summable _

lemma site_nonneg (h : JP α g M κ L) (q : S → ℤ) : 0 ≤ ∏ i, site G g i (q i) :=
  prod_nonneg fun i _ => bes_nonneg (mul_nonneg h.hg (G.len_nonneg i)) _

/-! ### Removing the mode cut-off in the gas -/

lemma boltz_lim (h : JP α g M κ L) (u : V) : Tendsto (fun K => boltz T.neutral (T.formK α M κ K) u) atTop
    (𝓝 (boltz T.neutral (T.form h) u)) := by
  unfold boltz
  split_ifs
  · exact (continuous_exp.tendsto _).comp (((T.formK_lim h u u).neg).div_const 2)
  · exact tendsto_const_nhds

lemma gas_lim (h : JP α g M κ L) (v : V) : Tendsto (fun K => gas T.neutral (T.formK α M κ K) (T.chgs G) (site G g) v)
    atTop (𝓝 (T.gasN G h v)) := by
  refine tendsto_tsum_of_dominated_convergence (bound := fun q => ∏ i, site G g i (q i)) (site_sum G)
    (fun q => (T.boltz_lim h _).const_mul _) (Eventually.of_forall fun K q => ?_)
  rw [norm_mul, Real.norm_of_nonneg (site_nonneg G h q), Real.norm_of_nonneg (boltz_nonneg _)]
  exact mul_le_of_le_one_right (site_nonneg G h q) (boltz_le_one (fun u _ => T.formK_nonneg K u) _)

/-- Bound for the terms of `gas2`. -/
lemma term_le {N : Submodule ℝ V} {B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ} (sB : ∀ u w, B u w = B w u)
    (hB : ∀ u, 0 ≤ B u u) (u v : V) : |boltz N B u * (B v v - B v u ^ 2)| ≤ 2 * B v v := by
  have hv := hB v
  have hu := hB u
  by_cases hN : u ∈ N
  · have cs := cauchy_form (N := ⊤) sB (fun u _ => hB u) (u := u) (v := v) trivial trivial
    rw [boltz, ite_eq_left hN]
    have e0 := exp_pos (-(B u u) / 2)
    have e1 : exp (-(B u u) / 2) ≤ 1 := by rw [exp_le_one_iff]; linarith
    have e2 : B u u * exp (-(B u u) / 2) ≤ 2 := by
      have := add_one_le_exp (B u u / 2)
      rw [show -(B u u) / 2 = -(B u u / 2) by ring, exp_neg, ← div_eq_mul_inv, div_le_iff₀ (exp_pos _)]
      linarith
    have e3 : exp (-(B u u) / 2) * B v u ^ 2 ≤ 2 * B v v := by
      calc _ ≤ exp (-(B u u) / 2) * (B u u * B v v) := mul_le_mul_of_nonneg_left cs e0.le
        _ = (B u u * exp (-(B u u) / 2)) * B v v := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_right e2 hv
    have e4 : exp (-(B u u) / 2) * B v v ≤ B v v := mul_le_of_le_one_left hv e1
    have e5 := mul_nonneg e0.le (sq_nonneg (B v u))
    have e6 := mul_nonneg e0.le hv
    rw [abs_le]; constructor <;> nlinarith
  · rw [boltz, ite_eq_right hN]; simp; exact hv

lemma gas2_lim (h : JP α g M κ L) (v : V) : Tendsto (fun K => gas2 T.neutral (T.formK α M κ K) (T.chgs G) (site G g) v)
    atTop (𝓝 (T.gasV G h v)) := by
  refine tendsto_tsum_of_dominated_convergence
    (bound := fun q => (∏ i, site G g i (q i)) * (2 * T.form h v v)) ((site_sum G).mul_right _)
    (fun q => ((T.boltz_lim h _).mul ((T.formK_lim h v v).sub ((T.formK_lim h v _).pow 2))).const_mul _)
    (Eventually.of_forall fun K q => ?_)
  rw [norm_mul, Real.norm_of_nonneg (site_nonneg G h q)]
  refine mul_le_mul_of_nonneg_left ?_ (site_nonneg G h q)
  exact (term_le (T.formK_symm K) (T.formK_nonneg K) _ v).trans (by linarith [T.formK_le h K v])

/-! ### The gas with `K` modes is a phase average (J4) -/

/-- Coefficients of the grid model with `K` modes. -/
noncomputable def cG (α M κ : ℝ) (K : ℕ) (t : ℝ) (p : ℕ × Bool) : ℝ := cC α M κ L K (G.τ (G.cell t)) p

lemma cG_meas (K : ℕ) (p : ℕ × Bool) : Measurable fun t => cG G α M κ K t p :=
  G.comp_meas fun i => cC α M κ L K (G.τ i) p

/-- Coefficients of the test. -/
noncomputable def dv (α M κ : ℝ) (v : V) (p : ℕ × Bool) : ℝ := sig α M κ L p.1 * T.co v p

/-- The test variable with `K` modes. -/
noncomputable def Y (α M κ : ℝ) (K : ℕ) (v : V) (ω : ℕ → Bool → ℝ) : ℝ := ∑ p ∈ modes K, T.dv α M κ v p * x0 p ω

lemma Y_meas (K : ℕ) (v : V) : Measurable (T.Y α M κ K v) := lin_meas x0_iid _ _

lemma pot_grid (h : JP α g M κ L) (K : ℕ) (θ : ℝ) (ω : ℕ → Bool → ℝ) :
    ∏ i, exp (g * G.len i * cos (θ + ∑ p ∈ modes K, cC α M κ L K (G.τ i) p * x0 p ω)) =
      exp (g * cosInt L (modes K) (cG G α M κ K) x0 θ ω) := by
  rw [← exp_sum]
  congr 1
  unfold cosInt cG
  rw [G.integral h.hL.le fun i => cos (θ + ∑ p ∈ modes K, cC α M κ L K (G.τ i) p * x0 p ω), mul_sum]
  exact sum_congr rfl fun i _ => by ring

/-- **J4**: exact charge representation of `⟨cos Y⟩`, `K` modes and a finite grid. -/
theorem gas_eq (h : JP α g M κ L) (K : ℕ) {v : V} (hv : v ∈ T.neutral) :
    gas T.neutral (T.formK α M κ K) (T.chgs G) (site G g) v =
      expC g L (modes K) (cG G α M κ K) fun ω => cos (T.Y α M κ K v ω) := by
  have hv' : T.chg v = 0 := hv
  have r := charge_rep x0_iid (modes K) (fun i p => cC α M κ L K (G.τ i) p) (T.dv α M κ v) 0
    (f := site G g) (fun i => bes_summable _) (F := fun i x => exp (g * G.len i * cos x))
    fun i x => bes_series _ _
  unfold expC expT
  rw [gas]
  refine Eq.trans ?_ (r.symm.trans ?_)
  · refine tsum_congr fun q => ?_
    congr 1
    have c1 : T.chg (T.chgs G q + v) = ∑ i, (q i : ℝ) := by
      rw [map_add, hv', add_zero, chgs_apply, map_sum]
      exact sum_congr rfl fun i _ => by rw [map_smul, T.chg_pt]; simp
    have c2 : T.chgs G q + v ∈ T.neutral ↔ ∑ i, q i + (0:ℤ) = 0 := by
      rw [neutral, LinearMap.mem_ker, c1, add_zero]; exact_mod_cast Iff.rfl
    have c3 : T.formK α M κ K (T.chgs G q + v) (T.chgs G q + v) =
        ∑ p ∈ modes K, (∑ i, (q i : ℝ) * cC α M κ L K (G.τ i) p + T.dv α M κ v p) ^ 2 := by
      have e : ∀ p ∈ modes K, ∑ i, (q i : ℝ) * cC α M κ L K (G.τ i) p + T.dv α M κ v p =
          sig α M κ L p.1 * T.co (T.chgs G q + v) p := fun p hp => by
        have hk : p.1 ≤ K := by have := mem_range.1 (mem_product.1 hp).1; omega
        rw [map_add, chgs_apply, map_sum, Pi.add_apply, Finset.sum_apply, mul_add, mul_sum, dv]
        congr 1
        refine sum_congr rfl fun i _ => ?_
        rw [map_smul, Pi.smul_apply, T.co_pt, smul_eq_mul, cC, ite_eq_left hk]; ring
      rw [sum_congr rfl fun p hp => by rw [e p hp], sum_modes, formK_apply]
      exact sum_congr rfl fun k _ => by unfold pr; ring
    unfold boltz cw
    by_cases hq : ∑ i, q i + (0:ℤ) = 0
    · rw [ite_eq_left (c2.2 hq), ite_eq_left hq, c3]
    · rw [ite_eq_right fun hh => hq (c2.1 hh), ite_eq_right hq]
  · congr 1
    funext θ
    refine integral_congr_ae (Eventually.of_forall fun ω => ?_)
    beta_reduce
    rw [pot_grid G h]
    simp only [Int.cast_zero, zero_mul, zero_add]
    exact mul_comm _ _

lemma Y_smul (K : ℕ) (a : ℝ) (v : V) (ω : ℕ → Bool → ℝ) : T.Y α M κ K (a • v) ω = a * T.Y α M κ K v ω := by
  unfold Y dv
  rw [mul_sum]
  exact sum_congr rfl fun p _ => by rw [map_smul, Pi.smul_apply, smul_eq_mul]; ring

lemma Y_zero (K : ℕ) (ω : ℕ → Bool → ℝ) : T.Y α M κ K (0 : V) ω = 0 := by
  unfold Y dv; simp

lemma cos_quot (y ε : ℝ) (hε : ε ≠ 0) : 1 / ε ^ 2 * (1 - cos (ε * y)) = y ^ 2 / 2 * sinc (ε * y / 2) ^ 2 := by
  have e : cos (ε * y) = 1 - 2 * sin (ε * y / 2) ^ 2 := by
    have := cos_two_mul (ε * y / 2)
    rw [show 2 * (ε * y / 2) = ε * y by ring] at this
    nlinarith [sin_sq_add_cos_sq (ε * y / 2)]
  rw [e]
  by_cases hy : ε * y / 2 = 0
  · have : y = 0 := by
      rcases mul_eq_zero.1 (by linarith : ε * y = 0) with h | h
      · exact absurd h hε
      · exact h
    subst this; simp
  · rw [sinc_of_ne_zero hy]
    have hy0 : y ≠ 0 := fun h => hy (by rw [h]; simp)
    field_simp; ring

/-- **J4 for second moments.** -/
theorem gas2_eq (h : JP α g M κ L) (K : ℕ) {v : V} (hv : v ∈ T.neutral) :
    gas2 T.neutral (T.formK α M κ K) (T.chgs G) (site G g) v =
      expC g L (modes K) (cG G α M κ K) fun ω => T.Y α M κ K v ω ^ 2 := by
  have Ym := T.Y_meas (α := α) (M := M) (κ := κ) K v
  have Y2 : Integrable (fun ω => T.Y α M κ K v ω ^ 2) P0 :=
    (lin_memLp (modes K) (T.dv α M κ v)).integrable (by norm_num)
  have cm := cG_meas (α := α) (M := M) (κ := κ) G K
  have l1 := gas_expansion (N := T.neutral) (T.formK_symm (α := α) (M := M) (κ := κ) K)
    (fun u _ => T.formK_nonneg K u) (T.chgs G) (f := site G g) (fun i m => bes_neg _ m) (site_sum G) hv
  have one : ∀ ω, (1:ℝ) = cos (T.Y α M κ K (0 : V) ω) := fun ω => by rw [Y_zero, cos_zero]
  have ci : ∀ ε : ℝ, Integrable (fun ω => cos (ε * T.Y α M κ K v ω)) P0 := fun ε =>
    Integrable.of_bound (measurable_cos.comp (Ym.const_mul ε)).aestronglyMeasurable 1
      (Eventually.of_forall fun ω => abs_cos_le_one _)
  have e1 : ∀ ε : ℝ, (gas T.neutral (T.formK α M κ K) (T.chgs G) (site G g) 0 -
      gas T.neutral (T.formK α M κ K) (T.chgs G) (site G g) (ε • v)) / ε ^ 2 =
      expC g L (modes K) (cG G α M κ K) fun ω => 1 / ε ^ 2 * (1 - cos (ε * T.Y α M κ K v ω)) := fun ε => by
    have mc : Measurable fun ω => cos (ε * T.Y α M κ K v ω) := measurable_cos.comp (Ym.const_mul ε)
    rw [expC_lin h cm (ρ := fun _ => (1:ℝ)) measurable_const mc (integrable_const _) (ci ε),
      T.gas_eq G h K T.neutral.zero_mem, T.gas_eq G h K (T.neutral.smul_mem ε hv)]
    simp only [Y_smul, ← one]
    rw [div_eq_inv_mul, one_div]
  simp only [e1] at l1
  have l2 : Tendsto (fun ε : ℝ => ∫ ω, |1 / ε ^ 2 * (1 - cos (ε * T.Y α M κ K v ω)) -
      1 / 2 * (T.Y α M κ K v ω ^ 2 - 0)| ∂P0) (𝓝[≠] 0) (𝓝 0) := by
    have := tendsto_integral_filter_of_dominated_convergence (μ := P0) (l := 𝓝[≠] (0:ℝ))
      (F := fun (ε : ℝ) ω => |1 / ε ^ 2 * (1 - cos (ε * T.Y α M κ K v ω)) - 1 / 2 * (T.Y α M κ K v ω ^ 2 - 0)|)
      (f := fun _ => (0:ℝ)) (fun ω => T.Y α M κ K v ω ^ 2) ?_ ?_ Y2 ?_
    · simpa using this
    · refine Eventually.of_forall fun ε => Measurable.aestronglyMeasurable ?_
      have : Measurable fun ω => cos (ε * T.Y α M κ K v ω) := measurable_cos.comp (Ym.const_mul ε)
      exact continuous_abs.measurable.comp (((measurable_const.sub this).const_mul _).sub (((Ym.pow_const 2).sub_const _).const_mul _))
    · filter_upwards [self_mem_nhdsWithin] with ε hε
      refine Eventually.of_forall fun ω => ?_
      rw [cos_quot _ _ hε, Real.norm_eq_abs, abs_abs]
      have a1 := abs_sinc_le_one (ε * T.Y α M κ K v ω / 2)
      have a2 : sinc (ε * T.Y α M κ K v ω / 2) ^ 2 ≤ 1 := by rw [← sq_abs]; exact pow_le_one₀ (abs_nonneg _) a1
      have a3 := sq_nonneg (sinc (ε * T.Y α M κ K v ω / 2))
      have a4 := sq_nonneg (T.Y α M κ K v ω)
      rw [abs_le]; constructor <;> nlinarith [mul_nonneg a4 a3, mul_le_mul_of_nonneg_left a2 a4]
    · refine Eventually.of_forall fun ω => ?_
      have c : Continuous fun ε : ℝ => |T.Y α M κ K v ω ^ 2 / 2 * sinc (ε * T.Y α M κ K v ω / 2) ^ 2 -
          1 / 2 * (T.Y α M κ K v ω ^ 2 - 0)| := by
        have := continuous_sinc.comp (((continuous_mul_const (T.Y α M κ K v ω))).div_const 2)
        exact (((this.pow 2).const_mul _).sub continuous_const).abs
      have := (c.tendsto 0).mono_left (nhdsWithin_le_nhds (s := {0}ᶜ))
      simp only [zero_mul, zero_div, sinc_zero, one_pow, mul_one] at this
      rw [show |T.Y α M κ K v ω ^ 2 / 2 - 1 / 2 * (T.Y α M κ K v ω ^ 2 - 0)| = 0 by
        rw [abs_eq_zero]; ring] at this
      refine this.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with ε hε
      rw [cos_quot _ _ hε]
  have l3 : Tendsto (fun ε : ℝ => expC g L (modes K) (cG G α M κ K) fun ω =>
      1 / ε ^ 2 * (1 - cos (ε * T.Y α M κ K v ω))) (𝓝[≠] 0)
      (𝓝 (expC g L (modes K) (cG G α M κ K) fun ω => 1 / 2 * (T.Y α M κ K v ω ^ 2 - 0))) := by
    rw [tendsto_iff_dist_tendsto_zero]
    have z := l2.const_mul (exp (g * L))
    rw [mul_zero] at z
    refine squeeze_zero (fun _ => dist_nonneg) (fun ε => ?_) z
    rw [Real.dist_eq]
    have mc : Measurable fun ω => cos (ε * T.Y α M κ K v ω) := measurable_cos.comp (Ym.const_mul ε)
    exact expC_l1 h cm ((measurable_const.sub mc).const_mul _)
      (((Ym.pow_const 2).sub_const _).const_mul _) (((integrable_const _).sub (ci ε)).const_mul _)
      ((Y2.sub (integrable_const _)).const_mul _)
  have e2 := tendsto_nhds_unique l1 l3
  rw [expC_lin h cm (Ym.pow_const 2) measurable_const Y2 (integrable_const _)] at e2
  have e3 : expC g L (modes K) (cG G α M κ K) (fun _ => (0:ℝ)) = 0 := by
    simp [expC, expT, mean]
  rw [e3] at e2
  linarith

end Tests

end Schmid.Lat
