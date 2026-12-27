import Schmid.ChargeOne
import Schmid.Continuity
import Mathlib.MeasureTheory.Integral.IntervalIntegral.AbsolutelyContinuousFun

/-!
# Proposition 7.1 for all bounded densities

The `L²` form of (5.1): the free variance on the ring is at most `18 d N ∑ mᵢ²` (Schur test with
`ringP_row`), which is at most `18 d ∫ |w - w'|²`; trigonometric densities are dense (Parseval).
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel intervalIntegral

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

lemma ringP_comm (N : ℕ) (i j : ZMod N) : ringP N i j = ringP N j i := by
  unfold ringP ringK LamP
  simp only [eq_comm (a := i)]
  congr 2
  rw [show Real.pi * ((i.val:ℝ) - j.val) / N = -(Real.pi * ((j.val:ℝ) - i.val) / N) by ring, Real.sin_neg, mul_neg, Real.log_neg_eq_log]

/-- Schur test. -/
lemma ringB_l2 (N : ℕ) [NeZero N] (hN4 : 4 ≤ N) {d : ℝ} (hd : 0 ≤ d) {m : ZMod N → ℝ} (hm : ∑ i, m i = 0) :
    ringB N d (fun _ _ => 0) m m ≤ 18 * d * (N * ∑ i, m i ^ 2) := by
  rw [ringB_form, cov_shift hm (A' := fun i j => ringP N i j) (fun _ => -Real.log (N / Real.pi) / 2) fun i j => by unfold ringP; ring]
  have h1 : ∑ i, ∑ j, m i * m j * ringP N i j ≤ ∑ i, ∑ j, (m i ^ 2 / 2 * ringP N i j + m j ^ 2 / 2 * ringP N j i) :=
    Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => by
      have p := (ringP_row N hN4 i).1 j
      rw [ringP_comm N j i]; nlinarith [mul_nonneg p (sq_nonneg (m i - m j))]
  have h2 : ∑ i, ∑ j, m i ^ 2 / 2 * ringP N i j ≤ ∑ i, m i ^ 2 / 2 * (9 * N) := Finset.sum_le_sum fun i _ => by
    rw [← Finset.mul_sum]; exact mul_le_mul_of_nonneg_left (ringP_row N hN4 i).2 (by positivity)
  have h3 : ∑ i, ∑ j, m j ^ 2 / 2 * ringP N j i = ∑ i, ∑ j, m i ^ 2 / 2 * ringP N i j := Finset.sum_comm
  simp only [Finset.sum_add_distrib] at h1
  rw [h3] at h1
  have h4 : ∑ i, m i ^ 2 / 2 * (9 * N) = 9 / 2 * (N * ∑ i, m i ^ 2) := by
    rw [Finset.mul_sum, Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring
  rw [h4] at h2
  calc _ ≤ 2 * d * (9 * (N * ∑ i, m i ^ 2)) := mul_le_mul_of_nonneg_left (by linarith) (by linarith)
    _ = _ := by ring

lemma test_lip {F : ℝ → ℝ} {W v₀ : ℝ} (hF : IsTest F W v₀) : LipschitzWith W.toNNReal F :=
  LipschitzWith.of_dist_le_mul fun x y => by
    rw [Real.dist_eq, Real.dist_eq, Real.coe_toNNReal _ hF.nonneg]; exact hF.1 x y

lemma test_deriv {F : ℝ → ℝ} {W v₀ : ℝ} (hF : IsTest F W v₀) (x : ℝ) : |deriv F x| ≤ W := by
  have := norm_deriv_le_of_lipschitz (x₀ := x) (test_lip hF)
  rwa [Real.norm_eq_abs, Real.coe_toNNReal _ hF.nonneg] at this

lemma bdd_int {g : ℝ → ℝ} (hg : Measurable g) {W : ℝ} (hW : ∀ x, |g x| ≤ W) (a b : ℝ) : IntervalIntegrable g volume a b := by
  refine (intervalIntegrable_const (c := W)).mono_fun hg.aestronglyMeasurable (Eventually.of_forall fun x => ?_)
  beta_reduce; rw [Real.norm_eq_abs, Real.norm_eq_abs]; exact (hW x).trans (le_abs_self _)

lemma ofR {g : ℝ → ℝ} {a b : ℝ} (h : IntervalIntegrable g volume a b) : IntervalIntegrable (fun x => (g x : ℂ)) volume a b :=
  ⟨h.1.ofReal, h.2.ofReal⟩

lemma test_ftc {F : ℝ → ℝ} {W v₀ : ℝ} (hF : IsTest F W v₀) (a b : ℝ) : ∫ x in a..b, deriv F x = F b - F a :=
  ((test_lip hF).lipschitzOnWith).absolutelyContinuousOnInterval.integral_deriv_eq_sub

lemma mass_l2 (N : ℕ) [NeZero N] {F : ℝ → ℝ} {W v₀ : ℝ} (hF : IsTest F W v₀) :
    N * ∑ i, mass N F i ^ 2 ≤ ∫ x in (0:ℝ)..1, deriv F x ^ 2 := by
  have hN := P_pos N
  have mg := measurable_deriv F
  have i1 := bdd_int mg (test_deriv hF)
  have i2 : ∀ a b, IntervalIntegrable (fun x => deriv F x ^ 2) volume a b := bdd_int (mg.pow_const 2) (W := W ^ 2) fun x => by
    rw [abs_pow]; exact pow_le_pow_left₀ (abs_nonneg _) (test_deriv hF x) 2
  have cell : ∀ n : ℕ, N * (F (((n + 1 : ℕ) : ℝ) / N) - F ((n : ℕ) / N)) ^ 2 ≤ ∫ x in ((n:ℕ):ℝ) / N..((n + 1 : ℕ) : ℝ) / N, deriv F x ^ 2 := by
    intro n
    obtain ⟨a, ha⟩ : ∃ a : ℝ, a = (n:ℝ) / N := ⟨_, rfl⟩
    obtain ⟨b, hb⟩ : ∃ b : ℝ, b = ((n + 1 : ℕ) : ℝ) / N := ⟨_, rfl⟩
    have hab : b - a = 1 / N := by rw [ha, hb]; push_cast; ring
    have le : a ≤ b := by have : 0 < 1 / (N:ℝ) := by positivity
                          linarith
    rw [← ha, ← hb]
    obtain ⟨m, hm⟩ : ∃ m, m = F b - F a := ⟨_, rfl⟩
    have p : 0 ≤ ∫ x in a..b, (deriv F x - N * m) ^ 2 := intervalIntegral.integral_nonneg le fun x _ => sq_nonneg _
    have e : ∫ x in a..b, (deriv F x - N * m) ^ 2 = (∫ x in a..b, deriv F x ^ 2) - 2 * (N * m) * m + (N * m) ^ 2 * (1 / N) := by
      have : ∀ x, (deriv F x - N * m) ^ 2 = deriv F x ^ 2 - 2 * (N * m) * deriv F x + (N * m) ^ 2 := fun x => by ring
      simp only [this]
      rw [intervalIntegral.integral_add ((i2 a b).sub ((i1 a b).const_mul _)) intervalIntegrable_const, intervalIntegral.integral_sub (i2 a b) ((i1 a b).const_mul _),
        intervalIntegral.integral_const_mul, test_ftc hF, intervalIntegral.integral_const, hab, ← hm, smul_eq_mul]; ring
    rw [e] at p
    have : (N * m) ^ 2 * (1 / N) = N * m ^ 2 := by field_simp
    rw [← hm]; rw [this] at p; nlinarith
  have h : ∀ i : ZMod N, mass N F i ^ 2 = (fun n : ℕ => (F (((n + 1 : ℕ) : ℝ) / N) - F ((n : ℕ) / N)) ^ 2) i.val := by
    intro i; unfold mass; push_cast; rfl
  simp only [h]
  rw [sum_zmod N fun n : ℕ => (F (((n + 1 : ℕ) : ℝ) / N) - F ((n : ℕ) / N)) ^ 2, Finset.mul_sum]
  refine (Finset.sum_le_sum fun n _ => cell n).trans (le_of_eq ?_)
  rw [intervalIntegral.sum_integral_adjacent_intervals (a := fun n : ℕ => (n:ℝ) / N) fun n _ => i2 _ _]
  simp [hN.ne']

/-- **(5.1) in `L²`**, uniformly in `N`. -/
theorem avg_l2 (N : ℕ) [NeZero N] (hN4 : 4 ≤ N) {d : ℝ} (hd : 0 ≤ d) {a : ℝ} (ha : 0 < a) {F F' : ℝ → ℝ} {D : ℝ}
    (hF : IsTest (fun x => F x - F' x) D 0) :
    (ringAvg N d (fun _ _ => 0) a (mass N F) - ringAvg N d (fun _ _ => 0) a (mass N F')) ^ 2 ≤
      18 * d * ∫ x in (0:ℝ)..1, deriv (fun x => F x - F' x) x ^ 2 := by
  have e : mass N F - mass N F' = mass N fun x => F x - F' x := by
    funext i; simp only [Pi.sub_apply, mass]; ring
  have s : ∑ i, mass N F i = ∑ i, mass N F' i := by
    rw [mass_sum, mass_sum]; have := hF.2 0; beta_reduce at this; rw [zero_add] at this; linarith
  refine (ringAvg_lip hd smooth_zero.1 smooth_zero.2 ha s).trans ?_
  rw [e]
  have s0 : ∑ i, mass N (fun x => F x - F' x) i = 0 := by rw [mass_sum]; have := hF.2 0; rw [zero_add] at this; linarith
  exact (ringB_l2 N hN4 hd s0).trans (mul_le_mul_of_nonneg_left (mass_l2 N hF) (by linarith))

lemma e1_cont (k : ℤ) : Continuous (e1 k) := continuous_iff_continuousAt.2 fun x => (e1_deriv k x).continuousAt

lemma e1_integral (m : ℤ) : ∫ x in (0:ℝ)..1, e1 m x = if m = 0 then 1 else 0 := by
  split_ifs with h
  · subst h; simp [e1]
  · have t := two_pi_ne h
    have := intervalIntegral.integral_eq_sub_of_hasDerivAt (a := 0) (b := 1) (fun x _ => ((e1_deriv m x).div_const (2 * Real.pi * Complex.I * m)))
      (((continuous_const.mul (e1_cont m)).div_const _).intervalIntegrable _ _)
    have e := e1_int m 1 0
    rw [zero_add, Int.cast_one] at e
    rw [e, sub_self] at this
    rw [← this]; congr 1; funext x; field_simp

/-- Trigonometric densities are `L²`-dense among the densities of a given charge. -/
theorem trig_dense {F : ℝ → ℝ} {W : ℝ} (hF : IsTest F W 1) {ε : ℝ} (hε : 0 < ε) : ∃ (J : ℕ) (c : ℤ → ℂ), Rl c ∧
    ∫ x in (0:ℝ)..1, deriv (fun x => F x - trigF 1 J c x) x ^ 2 < ε := by
  obtain ⟨w, hw⟩ : ∃ w, w = deriv F := ⟨_, rfl⟩
  have mw : Measurable w := by rw [hw]; exact measurable_deriv F
  have bw : ∀ x, |w x| ≤ W := by rw [hw]; exact test_deriv hF
  have mW : Measurable fun x => (w x : ℂ) := Complex.measurable_ofReal.comp mw
  have iW : ∀ f : ℝ → ℂ, Continuous f → IntervalIntegrable (fun x => f x * (w x : ℂ)) volume 0 1 := fun f hf =>
    (ofR (bdd_int mw bw 0 1)).continuousOn_mul hf.continuousOn
  obtain ⟨c, hc⟩ : ∃ c : ℤ → ℂ, c = fun k => ∫ x in (0:ℝ)..1, e1 (-k) x * (w x : ℂ) := ⟨_, rfl⟩
  have rc : Rl c := fun k => by
    rw [hc]; beta_reduce
    rw [intervalIntegral.integral_of_le zero_le_one, intervalIntegral.integral_of_le zero_le_one, ← integral_conj]
    exact integral_congr_ae (Eventually.of_forall fun x => by beta_reduce; rw [map_mul, e1_conj, Complex.conj_ofReal])
  have c0 : c 0 = 1 := by
    rw [hc]; beta_reduce
    have : ∀ x, e1 (-0) x * (w x : ℂ) = (w x : ℂ) := fun x => by simp [e1]
    simp only [this]
    rw [intervalIntegral.integral_ofReal, hw, test_ftc hF]
    have := hF.2 0; rw [zero_add] at this; rw [this]; simp
  have cc : ∀ k, c k * c (-k) = ((‖c k‖ ^ 2 : ℝ) : ℂ) := fun k => by
    rw [rc k, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have pars : HasSum (fun k => ‖c k‖ ^ 2) (∫ x in (0:ℝ)..1, w x ^ 2) := by
    have m2 : MemLp (fun x => (w x : ℂ)) 2 (volume.restrict (Set.Ioc (0:ℝ) 1)) :=
      MemLp.of_bound mW.aestronglyMeasurable W (Eventually.of_forall fun x => by rw [Complex.norm_real]; exact bw x)
    have := hasSum_sq_fourierCoeffOn (zero_lt_one' ℝ) m2
    convert this using 1
    · funext k
      rw [fourierCoeffOn_eq_integral, hc]; beta_reduce
      congr 2
      rw [sub_zero, div_one, one_smul]
      refine intervalIntegral.integral_congr fun x _ => ?_
      beta_reduce
      rw [smul_eq_mul]; congr 1
      rw [fourier_coe_apply]; unfold e1; congr 1; push_cast; ring
    · simp
  have tl : Tendsto (fun J : ℕ => (∫ x in (0:ℝ)..1, w x ^ 2) - ∑ k ∈ insert 0 (md J), ‖c k‖ ^ 2) atTop (𝓝 0) := by
    have t := pars.comp (tendsto_atTop_finset_of_monotone (f := fun J : ℕ => insert 0 (md J))
      (fun J J' h => Finset.insert_subset_insert _ fun k hk => by rw [mem_md] at *; omega)
      fun k => ⟨k.natAbs, by rw [Finset.mem_insert, mem_md]; omega⟩)
    have t' := t.const_sub (∫ x in (0:ℝ)..1, w x ^ 2)
    rw [sub_self] at t'; exact t'
  obtain ⟨J, hJ⟩ := ((tendsto_order.1 tl).2 ε hε).exists
  refine ⟨J, c, rc, lt_of_eq_of_lt ?_ hJ⟩
  obtain ⟨S, hS⟩ : ∃ S : ℝ → ℂ, S = fun x => ∑ k ∈ insert 0 (md J), c k * e1 k x := ⟨_, rfl⟩
  have n0 : (0:ℤ) ∉ md J := by simp [md]
  have dS : ∀ x, ((dens 1 J c x : ℝ) : ℂ) = S x := fun x => by
    have r := ph_real (J := J) rc (ω := fun k => e1 k x) fun k _ => (e1_conj k x).symm
    unfold ph at r
    rw [hS]; beta_reduce
    rw [Finset.sum_insert n0, c0, ← r]
    unfold dens; push_cast; simp [e1]
  have ae : ∀ᵐ x ∂(volume : Measure ℝ), deriv (fun x => F x - trigF 1 J c x) x ^ 2 = (w x - dens 1 J c x) ^ 2 := by
    filter_upwards [(test_lip hF).ae_differentiableAt_real] with x hx
    rw [deriv_fun_sub hx (trigF_deriv 1 J c x).differentiableAt, (trigF_deriv 1 J c x).deriv, hw]
  rw [intervalIntegral.integral_congr_ae (ae.mono fun x hx _ => hx)]
  have cS : Continuous S := by
    rw [hS]; exact continuous_finsetSum _ fun k _ => continuous_const.mul (e1_cont k)
  have wS : ∀ k, ∫ x in (0:ℝ)..1, e1 k x * (w x : ℂ) = c (-k) := fun k => by rw [hc]; beta_reduce; rw [neg_neg]
  have I1 : ∫ x in (0:ℝ)..1, S x * (w x : ℂ) = ∑ k ∈ insert 0 (md J), ((‖c k‖ ^ 2 : ℝ) : ℂ) := by
    rw [hS]; simp only [Finset.sum_mul, mul_assoc]
    rw [intervalIntegral.integral_finsetSum fun k _ => (iW _ (e1_cont k)).const_mul _]
    exact Finset.sum_congr rfl fun k _ => by rw [intervalIntegral.integral_const_mul, wS, cc]
  have I2 : ∀ k ∈ insert 0 (md J), ∫ x in (0:ℝ)..1, e1 k x * S x = c (-k) := by
    intro k hk
    have hk' : -k ∈ insert 0 (md J) := by rw [Finset.mem_insert, mem_md] at *; omega
    rw [hS]; simp only [Finset.mul_sum]
    have : ∀ x : ℝ, ∀ l : ℤ, e1 k x * (c l * e1 l x) = c l * e1 (k + l) x := fun x l => by
      unfold e1; rw [mul_left_comm, ← Complex.exp_add]; congr 2; push_cast; ring
    simp only [this]
    rw [intervalIntegral.integral_finsetSum fun l _ => ((e1_cont (k + l)).intervalIntegrable _ _).const_mul _]
    rw [Finset.sum_eq_single (-k) (fun l _ hl => by
      rw [intervalIntegral.integral_const_mul, e1_integral, ite_eq_right (by omega), mul_zero]) fun h => absurd hk' h]
    rw [intervalIntegral.integral_const_mul, e1_integral, ite_eq_left (by omega), mul_one]
  have I3 : ∫ x in (0:ℝ)..1, S x * S x = ∑ k ∈ insert 0 (md J), ((‖c k‖ ^ 2 : ℝ) : ℂ) := by
    have : ∀ x, S x * S x = ∑ k ∈ insert 0 (md J), c k * (e1 k x * S x) := fun x => by
      conv_lhs => rw [hS]
      beta_reduce
      rw [Finset.sum_mul]; refine Finset.sum_congr rfl fun k _ => ?_
      rw [hS]; ring
    simp only [this]
    have ii : ∀ k ∈ insert 0 (md J), IntervalIntegrable (fun x => c k * (e1 k x * S x)) volume 0 1 := fun k _ =>
      (continuous_const.mul ((e1_cont k).mul cS)).intervalIntegrable _ _
    rw [intervalIntegral.integral_finsetSum ii]
    exact Finset.sum_congr rfl fun k hk => by rw [intervalIntegral.integral_const_mul, I2 k hk, cc]
  have i2 : IntervalIntegrable (fun x => w x ^ 2) volume 0 1 := bdd_int (mw.pow_const 2) (W := W ^ 2) (fun x => by
    rw [abs_pow]; exact pow_le_pow_left₀ (abs_nonneg _) (bw x) 2) 0 1
  have fin : ((∫ x in (0:ℝ)..1, (w x - dens 1 J c x) ^ 2 : ℝ) : ℂ) =
      ((∫ x in (0:ℝ)..1, w x ^ 2) - ∑ k ∈ insert 0 (md J), ‖c k‖ ^ 2 : ℝ) := by
    rw [← intervalIntegral.integral_ofReal]
    have : ∀ x, (((w x - dens 1 J c x) ^ 2 : ℝ) : ℂ) = ((w x ^ 2 : ℝ) : ℂ) - 2 * (S x * (w x : ℂ)) + S x * S x := fun x => by
      push_cast; rw [dS]; ring
    simp only [this]
    have iSS : IntervalIntegrable (fun x => S x * S x) volume 0 1 := (cS.mul cS).intervalIntegrable _ _
    rw [intervalIntegral.integral_add ((ofR i2).sub ((iW S cS).const_mul _)) iSS,
      intervalIntegral.integral_sub (ofR i2) ((iW S cS).const_mul _), intervalIntegral.integral_const_mul, I1, I3, intervalIntegral.integral_ofReal]
    push_cast; ring
  exact_mod_cast fin

/-- **Proposition 7.1**: `Ψ(v) = C > 0` for every bounded density of total charge one. -/
theorem prop71 {d : ℝ} (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ C : ℝ, 0 < a₀ ∧ 0 < C ∧ ∀ (F : ℝ → ℝ) (W : ℝ), IsTest F W 1 → ∀ a, a₀ ≤ a →
    Tendsto (fun n : ℕ => ringAvg (n + 1) d (fun _ _ => 0) a (mass (n + 1) F)) atTop (𝓝 C) := by
  obtain ⟨a₁, C, ha₁, C0, H⟩ := charge_one hd hd1
  obtain ⟨a₂, C₂, ha₂, -, S⟩ := limit_state d hd hd1
  refine ⟨max a₁ a₂, C, lt_max_of_lt_left ha₁, C0, fun F W hF a ha => ?_⟩
  have a1 := (le_max_left _ _).trans ha
  have a2 := (le_max_right _ _).trans ha
  have a0 := ha₁.trans_le a1
  have L := fun (F : ℝ → ℝ) (W v₀ : ℝ) (hF : IsTest F W v₀) => (S (fun _ _ => 0) _ smooth_zero.1 smooth_zero.2 F W v₀ hF).1
  have trig : ∀ (J : ℕ) (c : ℤ → ℂ), Rl c →
      Tendsto (fun n : ℕ => ringAvg (n + 1) d (fun _ _ => 0) a (mass (n + 1) (trigF 1 J c))) atTop (𝓝 C) := by
    intro J c hc
    obtain ⟨Ψ, h1, -, -⟩ := L _ _ _ (isTest_trigF 1 J c)
    obtain ⟨μ, l, Q, h⟩ := exists_limit hd.le a0
    have nb := h.1
    have t := lim_avg h 1 J hc
    rw [(H a a1 μ l Q h).2 J c] at t
    have t' := ((h1 a a2).comp ((tendsto_add_atTop_nat 3).mono_left h.2.1)).ofReal
    have e : (C:ℂ) = Ψ := tendsto_nhds_unique t (by push_cast; exact t')
    have e' : C = Ψ := by exact_mod_cast e
    rw [e']; exact h1 a a2
  obtain ⟨Ψ, h1, -, -⟩ := L F W 1 hF
  have h1 := h1 a a2
  have : (Ψ - C) ^ 2 ≤ 0 := by
    refine le_of_forall_pos_le_add fun ε hε => ?_
    obtain ⟨J, c, hc, hJ⟩ := trig_dense hF (ε := ε / (18 * d)) (by positivity)
    have hT := isTest_trigF 1 J c
    have hG : IsTest (fun x => F x - trigF 1 J c x) (W + (|(1:ℝ)| + cn J c)) 0 := by
      constructor
      · intro x y; beta_reduce
        rw [show F x - trigF 1 J c x - (F y - trigF 1 J c y) = (F x - F y) - (trigF 1 J c x - trigF 1 J c y) by ring, add_mul]
        exact (abs_sub _ _).trans (add_le_add (hF.1 x y) (hT.1 x y))
      · intro x; beta_reduce; rw [hF.2, hT.2]; ring
    have b := le_of_tendsto ((h1.sub (trig J c hc)).pow 2) (by
      filter_upwards [eventually_ge_atTop 3] with n hn
      exact avg_l2 (n + 1) (by omega) hd.le a0 hG)
    rw [lt_div_iff₀ (by positivity)] at hJ
    linarith
  have : Ψ = C := by nlinarith [sq_nonneg (Ψ - C), pow_eq_zero_iff (two_ne_zero) |>.1 (le_antisymm this (sq_nonneg (Ψ - C)))]
  rw [← this]; exact h1

end Schmid.Scale
