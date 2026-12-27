import Schmid.MoebiusCoeff
import Schmid.StateInterface

/-!
# Moebius invariance of the joint laws of the modes

`Xm r ω m = φ(g_* e_m)`, the mode `m` of the path after the Moebius map with parameter `r`.
`law_inv` : the vectors `(ω 1, …, ω J)` and `(Xm r ω 1, …, Xm r ω J)` have the same law under `P_*`.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

/-- The transformed modes. -/
noncomputable def Xm (r : ℝ) (ω : Om) (m : ℕ) : ℂ := ∑' k : ℕ, (((k:ℝ) / m * bc r m k : ℝ) : ℂ) * ω (k:ℤ)

/-- Real density with positive modes `c 1, c 2, …`. -/
noncomputable def ex (c : ℕ → ℂ) (k : ℤ) : ℂ :=
  if 0 < k then c k.toNat else if k < 0 then (starRingEnd ℂ) (c (-k).toNat) else 0

lemma ex_pos (c : ℕ → ℂ) (j : ℕ) : ex c ((j + 1 : ℕ) : ℤ) = c (j + 1) := by
  unfold ex; rw [ite_eq_left (by omega), Int.toNat_natCast]
lemma ex_neg (c : ℕ → ℂ) (j : ℕ) : ex c (-((j + 1 : ℕ) : ℤ)) = (starRingEnd ℂ) (c (j + 1)) := by
  unfold ex; rw [ite_eq_right (by omega), ite_eq_left (by omega), neg_neg, Int.toNat_natCast]
lemma ex_rl (c : ℕ → ℂ) : Rl (ex c) := fun k => by
  unfold ex
  rcases lt_trichotomy k 0 with h | h | h
  · rw [ite_eq_left (by omega : 0 < -k), ite_eq_right (by omega : ¬ 0 < k), ite_eq_left h, Complex.conj_conj]
  · subst h; simp
  · rw [ite_eq_right (by omega : ¬ 0 < -k), ite_eq_left (by omega : -k < 0), ite_eq_left h, neg_neg]

lemma sum_md (J : ℕ) (f : ℤ → ℂ) : ∑ k ∈ md J, f k = ∑ j ∈ range J, (f ((j + 1 : ℕ) : ℤ) + f (-((j + 1 : ℕ) : ℤ))) := by
  induction J with
  | zero => simp [md]
  | succ J ih =>
    have e : md (J + 1) = insert ((J + 1 : ℕ) : ℤ) (insert (-((J + 1 : ℕ) : ℤ)) (md J)) := by
      ext k; simp only [Finset.mem_insert, mem_md]; omega
    rw [e, Finset.sum_insert (by simp only [Finset.mem_insert, mem_md]; omega), Finset.sum_insert (by simp only [mem_md]; omega), ih,
      Finset.sum_range_succ]; ring

lemma ph_ex (J : ℕ) (c : ℕ → ℂ) {ω : Om} (hω : ∀ k ≠ 0, ω (-k) = (starRingEnd ℂ) (ω k)) :
    ph J (ex c) ω = ((2 * (∑ j ∈ range J, c (j + 1) * ω ((j + 1 : ℕ) : ℤ)).re : ℝ) : ℂ) := by
  unfold ph
  rw [sum_md, ← Complex.add_conj, map_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [ex_pos, ex_neg, hω _ (by omega), map_mul]

lemma trig_ex (J : ℕ) (c : ℕ → ℂ) (x : ℝ) :
    trigF 0 J (ex c) x = 2 * (∑ j ∈ range J, c (j + 1) / (2 * Real.pi * Complex.I * (j + 1 : ℕ)) * e1 ((j + 1 : ℕ) : ℤ) x).re := by
  unfold trigF
  rw [zero_mul, zero_add, sum_md, Finset.sum_add_distrib, Complex.add_re]
  have e : ∑ j ∈ range J, ex c (-((j + 1 : ℕ) : ℤ)) * (e1 (-((j + 1 : ℕ) : ℤ)) x / (2 * Real.pi * Complex.I * ((-((j + 1 : ℕ) : ℤ) : ℤ) : ℂ))) =
      (starRingEnd ℂ) (∑ j ∈ range J, c (j + 1) / (2 * Real.pi * Complex.I * (j + 1 : ℕ)) * e1 ((j + 1 : ℕ) : ℤ) x) := by
    rw [map_sum]; refine Finset.sum_congr rfl fun j _ => ?_
    rw [ex_neg, map_mul, map_div₀, e1_conj, map_mul, map_mul, map_mul, Complex.conj_I, Complex.conj_ofReal, map_ofNat, map_natCast]
    push_cast; rw [mul_neg, mul_neg, neg_mul]; ring
  have e2 : ∑ j ∈ range J, ex c ((j + 1 : ℕ) : ℤ) * (e1 ((j + 1 : ℕ) : ℤ) x / (2 * Real.pi * Complex.I * (((j + 1 : ℕ) : ℤ) : ℂ))) =
      ∑ j ∈ range J, c (j + 1) / (2 * Real.pi * Complex.I * (j + 1 : ℕ)) * e1 ((j + 1 : ℕ) : ℤ) x := by
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [ex_pos, Int.cast_natCast]; ring
  rw [e, e2, Complex.conj_re]; ring

section
variable {d a : ℝ} {μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)} {l : Filter ℕ} {Q : ProbabilityMeasure Om}

/-- Absolutely convergent series of modes. -/
lemma ae_series (h : IsLim d a μ l Q) (hd : 0 ≤ d) (ha : 0 < a) {u : ℕ → ℝ} (u0 : ∀ k, 0 ≤ u k) (hu : Summable u) (z : u 0 = 0) :
    ∀ᵐ ω ∂(Q : Measure Om), Summable fun k : ℕ => u k * ‖ω (k:ℤ)‖ := by
  have b : ∀ k : ℕ, ∫⁻ ω : Om, ENNReal.ofReal (u k * ‖ω (k:ℤ)‖) ∂(Q : Measure Om) ≤ ENNReal.ofReal (u k * (1 + d)) := by
    intro k
    rcases Nat.eq_zero_or_pos k with hk | hk
    · subst hk; simp [z]
    obtain ⟨i, le⟩ := state_second h hd ha (k := k) (by omega)
    have i1 : Integrable (fun ω : Om => ‖ω (k:ℤ)‖) (Q : Measure Om) := (lim_int h (Gr.coord k)).norm
    rw [← ofReal_integral_eq_lintegral_ofReal (i1.const_mul _) (Eventually.of_forall fun ω => mul_nonneg (u0 k) (norm_nonneg _)), integral_const_mul]
    refine ENNReal.ofReal_le_ofReal (mul_le_mul_of_nonneg_left ?_ (u0 k))
    have m := integral_mono i1 ((integrable_const (1:ℝ)).add i) fun ω => by
      simp only [Pi.add_apply]; nlinarith [sq_nonneg (‖ω (k:ℤ)‖ - 1), norm_nonneg (ω (k:ℤ))]
    rw [integral_add' (integrable_const _) i] at m
    simp only [integral_const, probReal_univ, smul_eq_mul, mul_one] at m
    have : d / |((k:ℤ):ℝ)| ≤ d := div_le_self hd (by push_cast; rw [Nat.abs_cast]; exact_mod_cast hk)
    linarith
  have ms : ∀ k : ℕ, Measurable fun ω : Om => ENNReal.ofReal (u k * ‖ω (k:ℤ)‖) := fun k => by fun_prop
  have fin : ∫⁻ ω : Om, ∑' k : ℕ, ENNReal.ofReal (u k * ‖ω (k:ℤ)‖) ∂(Q : Measure Om) ≠ ⊤ := by
    rw [lintegral_tsum fun k => (ms k).aemeasurable]
    refine ne_top_of_le_ne_top ?_ (ENNReal.tsum_le_tsum b)
    rw [← ENNReal.ofReal_tsum_of_nonneg (fun k => mul_nonneg (u0 k) (by linarith)) (hu.mul_right _)]
    exact ENNReal.ofReal_ne_top
  filter_upwards [ae_lt_top (Measurable.tsum ms) fin] with ω hω
  have := ENNReal.summable_toReal hω.ne
  exact this.congr fun k => ENNReal.toReal_ofReal (mul_nonneg (u0 k) (norm_nonneg _))

lemma xw_summable {r : ℝ} (r0 : 0 ≤ r) (r1 : r < 1) (m : ℕ) : Summable fun k : ℕ => |(k:ℝ) / m * bc r m k| := by
  refine ((bc_weight r0 r1 m).mul_right (1 / (m:ℝ))).congr fun k => ?_
  rw [abs_mul, abs_of_nonneg (show (0:ℝ) ≤ (k:ℝ) / m by positivity)]; ring

/-- The series of the transformed modes converge almost surely. -/
lemma Xm_ae (h : IsLim d a μ l Q) (hd : 0 ≤ d) (ha : 0 < a) {r : ℝ} (r0 : 0 ≤ r) (r1 : r < 1) :
    ∀ᵐ ω ∂(Q : Measure Om), ∀ m : ℕ, Summable fun k : ℕ => |(k:ℝ) / m * bc r m k| * ‖ω (k:ℤ)‖ :=
  ae_all_iff.2 fun m => ae_series h hd ha (fun k => abs_nonneg _) (xw_summable r0 r1 m) (by simp)

lemma Xm_hasSum {r : ℝ} {ω : Om} {m : ℕ} (h : Summable fun k : ℕ => |(k:ℝ) / m * bc r m k| * ‖ω (k:ℤ)‖) :
    HasSum (fun k : ℕ => (((k:ℝ) / m * bc r m k : ℝ) : ℂ) * ω (k:ℤ)) (Xm r ω m) := by
  refine Summable.hasSum (Summable.of_norm (h.congr fun k => ?_))
  rw [norm_mul, Complex.norm_real, Real.norm_eq_abs]

lemma Xm_meas (h : IsLim d a μ l Q) (hd : 0 ≤ d) (ha : 0 < a) {r : ℝ} (r0 : 0 ≤ r) (r1 : r < 1) (m : ℕ) :
    AEMeasurable (fun ω => Xm r ω m) (Q : Measure Om) := by
  refine aemeasurable_of_tendsto_metrizable_ae' (f := fun (n : ℕ) (ω : Om) => ∑ k ∈ range n, (((k:ℝ) / m * bc r m k : ℝ) : ℂ) * ω (k:ℤ))
    (fun n => (by fun_prop : Measurable _).aemeasurable) ?_
  filter_upwards [Xm_ae h hd ha r0 r1] with ω hω
  exact (Xm_hasSum (hω m)).tendsto_sum_nat

/-- Moebius invariance of the characteristic functions. -/
theorem char_inv {d : ℝ} (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ : ℝ, 0 < a₀ ∧ ∀ a, a₀ ≤ a →
    ∀ (μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)) (l : Filter ℕ) (Q : ProbabilityMeasure Om), IsLim d a μ l Q →
    ∀ r : ℝ, 0 ≤ r → r < 1 → ∀ (J : ℕ) (c : ℕ → ℂ),
      ∫ ω, Complex.exp (Complex.I * ((2 * (∑ j ∈ range J, c (j + 1) * ω ((j + 1 : ℕ) : ℤ)).re : ℝ) : ℂ)) ∂(Q : Measure Om) =
      ∫ ω, Complex.exp (Complex.I * ((2 * (∑ j ∈ range J, c (j + 1) * Xm r ω (j + 1)).re : ℝ) : ℂ)) ∂(Q : Measure Om) := by
  obtain ⟨a₁, ha₁, H⟩ := moebius_invariance d hd hd1
  obtain ⟨a₂, C₂, ha₂, -, S⟩ := limit_state d hd hd1
  refine ⟨max a₁ a₂, lt_max_of_lt_left ha₁, fun a ha μ l Q h r r0 r1 J c => ?_⟩
  have a1 := (le_max_left _ _).trans ha
  have a2 := (le_max_right _ _).trans ha
  have a0 := ha₁.trans_le a1
  have nb := h.1
  have val : ∀ (J : ℕ) (c : ℕ → ℂ) (Ψ : ℝ), Tendsto (fun n : ℕ => ringAvg (n + 1) d (fun _ _ => 0) a (mass (n + 1) (trigF 0 J (ex c)))) atTop (𝓝 Ψ) →
      ∫ ω, Complex.exp (Complex.I * ((2 * (∑ j ∈ range J, c (j + 1) * ω ((j + 1 : ℕ) : ℤ)).re : ℝ) : ℂ)) ∂(Q : Measure Om) = Ψ := by
    intro J c Ψ hΨ
    have t' := (hΨ.comp ((tendsto_add_atTop_nat 3).mono_left h.2.1)).ofReal
    have t := lim_avg h 0 J (ex_rl c)
    rw [Nat.cast_zero] at t
    refine Eq.trans ?_ (tendsto_nhds_unique t (by push_cast; exact t'))
    refine integral_congr_ae ?_
    filter_upwards [support h] with ω hω
    unfold ev; rw [ph_ex J c hω.2, pow_zero, one_mul]
  obtain ⟨f, g, f1, -, -, gf, fg, hf, Hinv⟩ := H 1 r (by simp) (by rw [Complex.norm_real, Real.norm_of_nonneg r0]; exact r1)
  have hg : ∀ x, circ (g x) = (circ x + r) / (1 + r * circ x) := fun x => by
    have e := hf (g x)
    rw [fg, one_mul, Complex.conj_ofReal] at e
    have n1 : ∀ y, 1 - (r:ℂ) * circ y ≠ 0 := fun y h => by
      have : ‖(r:ℂ) * circ y‖ = r := by rw [norm_mul, circ_norm, mul_one, Complex.norm_real, Real.norm_of_nonneg r0]
      rw [← sub_eq_zero.1 h, norm_one] at this; linarith
    have n2 : ∀ y, 1 + (r:ℂ) * circ y ≠ 0 := fun y h => by
      have : ‖(r:ℂ) * circ y‖ = r := by rw [norm_mul, circ_norm, mul_one, Complex.norm_real, Real.norm_of_nonneg r0]
      rw [show (r:ℂ) * circ y = -1 by linear_combination h, norm_neg, norm_one] at this; linarith
    rw [eq_div_iff (n1 _)] at e
    rw [eq_div_iff (n2 _)]; linear_combination -e
  obtain ⟨⟨Ψ, t1, t2⟩, -⟩ := Hinv _ _ _ (isTest_trigF 0 J (ex c)) a a a1 a1
  rw [val J c Ψ t1]
  -- the transformed density
  obtain ⟨t, ht⟩ : ∃ t : ℕ → ℂ, t = fun k => ∑ j ∈ range J, c (j + 1) / (2 * Real.pi * Complex.I * (j + 1 : ℕ)) * bc r (j + 1) k := ⟨_, rfl⟩
  obtain ⟨c', hc'⟩ : ∃ c' : ℕ → ℂ, c' = fun k : ℕ => ∑ j ∈ range J, c (j + 1) * (((k:ℝ) / (j + 1 : ℕ) * bc r (j + 1) k : ℝ) : ℂ) := ⟨_, rfl⟩
  have tc : ∀ k, c' k = 2 * Real.pi * Complex.I * k * t k := fun k => by
    rw [ht, hc']; beta_reduce; rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    have p : (2 * Real.pi * Complex.I : ℂ) ≠ 0 := by simp [Real.pi_pos.ne']
    have p' : (Real.pi : ℂ) ≠ 0 := by simp [Real.pi_pos.ne']
    have q : ((j + 1 : ℕ) : ℂ) ≠ 0 := by exact_mod_cast Nat.succ_ne_zero j
    have := Complex.I_ne_zero
    push_cast at q ⊢; field_simp
  have cs : Summable fun k => ‖c' k‖ := by
    refine Summable.of_nonneg_of_le (fun _ => norm_nonneg _) (fun k => ?_) (summable_sum fun j (_ : j ∈ range J) => (xw_summable r0 r1 (j + 1)).mul_left ‖c (j + 1)‖)
    rw [hc']; refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun j _ => ?_)
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs]
  obtain ⟨G, hG⟩ : ∃ G : ℝ → ℂ, G = fun x => ∑ j ∈ range J, c (j + 1) / (2 * Real.pi * Complex.I * (j + 1 : ℕ)) * e1 ((j + 1 : ℕ) : ℤ) (g x) := ⟨_, rfl⟩
  have Gs : ∀ x, HasSum (fun k : ℕ => t k * e1 k x) (G x) := fun x => by
    rw [hG, ht]
    refine (hasSum_sum fun j (_ : j ∈ range J) => (bc_comp r0 r1 hg (j + 1) x).mul_left (c (j + 1) / (2 * Real.pi * Complex.I * (j + 1 : ℕ)))).congr_fun fun k => ?_
    beta_reduce
    rw [Finset.sum_mul]; exact Finset.sum_congr rfl fun j _ => by ring
  have Fg : ∀ x, trigF 0 J (ex c) (g x) = 2 * (G x).re := fun x => by rw [trig_ex, hG]
  obtain ⟨D, hD⟩ : ∃ D : ℕ → ℝ, D = fun N => 2 * ∑' k, ‖c' (k + (N + 1))‖ := ⟨_, rfl⟩
  have D0 : Tendsto D atTop (𝓝 0) := by
    have := ((tendsto_sum_nat_add fun k => ‖c' k‖).comp (tendsto_add_atTop_nat 1)).const_mul 2
    rw [mul_zero] at this; rw [hD]; exact this
  have FN : ∀ (N : ℕ) x, trigF 0 N (ex c') x = 2 * (∑ k ∈ range (N + 1), t k * e1 k x - t 0).re := fun N x => by
    rw [trig_ex, Finset.sum_range_succ']
    simp only [Nat.cast_zero, show e1 0 x = 1 by simp [e1], mul_one, add_sub_cancel_right]
    congr 2; refine Finset.sum_congr rfl fun j _ => ?_
    have p : (2 * Real.pi * Complex.I * (j + 1 : ℕ) : ℂ) ≠ 0 := by
      have := two_pi_ne (k := ((j + 1 : ℕ) : ℤ)) (by omega); rwa [Int.cast_natCast] at this
    rw [tc, mul_div_cancel_left₀ _ p]
  have test : ∀ N, IsTest (fun x => trigF 0 J (ex c) (g x) - trigF 0 N (ex c') x) (D N) 0 := by
    intro N
    have rem : ∀ x, HasSum (fun k : ℕ => t (k + (N + 1)) * e1 ((k + (N + 1) : ℕ) : ℤ) x) (G x - ∑ k ∈ range (N + 1), t k * e1 k x) := fun x =>
      (hasSum_nat_add_iff' (N + 1)).2 (Gs x)
    have e : ∀ x, trigF 0 J (ex c) (g x) - trigF 0 N (ex c') x = 2 * (G x - ∑ k ∈ range (N + 1), t k * e1 k x + t 0).re := fun x => by
      rw [Fg, FN]; simp only [Complex.sub_re, Complex.add_re]; ring
    constructor
    · intro x y; beta_reduce
      rw [e, e, ← mul_sub, ← Complex.sub_re, add_sub_add_right_eq_sub, abs_mul, abs_of_pos two_pos, hD]
      beta_reduce; rw [mul_assoc]
      refine mul_le_mul_of_nonneg_left ((Complex.abs_re_le_norm _).trans ?_) two_pos.le
      have s := (cs.comp_injective (add_left_injective (N + 1)))
      rw [← ((rem x).sub (rem y)).tsum_eq, ← tsum_mul_right]
      refine tsum_of_norm_bounded (s.mul_right |x - y|).hasSum fun k => ?_
      rw [← mul_sub, norm_mul, Function.comp_apply, tc, norm_mul]
      have n : ‖(2 * Real.pi * Complex.I * ((k + (N + 1) : ℕ) : ℂ) : ℂ)‖ = 2 * Real.pi * |(((k + (N + 1) : ℕ) : ℤ) : ℝ)| := by
        rw [norm_mul, norm_mul, norm_mul, Complex.norm_I, Complex.norm_real, Real.norm_eq_abs, abs_of_pos Real.pi_pos, Complex.norm_natCast, Int.cast_natCast, Nat.abs_cast]; simp
      rw [n]
      calc _ ≤ ‖t (k + (N + 1))‖ * (2 * Real.pi * |(((k + (N + 1) : ℕ) : ℤ) : ℝ)| * |x - y|) := mul_le_mul_of_nonneg_left (e1_sub _ _ _) (norm_nonneg _)
        _ = _ := by ring
    · intro x; beta_reduce
      have p : ∀ k : ℤ, e1 k (x + 1) = e1 k x := fun k => by have := e1_int k 1 x; rwa [Int.cast_one] at this
      have r' : HasSum (fun k : ℕ => t (k + (N + 1)) * e1 ((k + (N + 1) : ℕ) : ℤ) x) (G (x + 1) - ∑ k ∈ range (N + 1), t k * e1 k (x + 1)) :=
        (rem (x + 1)).congr_fun fun k => by rw [p]
      rw [e, e, r'.unique (rem x), add_zero]
  -- the limits for the truncated densities
  have L : ∀ N, ∃ Ψ', Tendsto (fun n : ℕ => ringAvg (n + 1) d (fun _ _ => 0) a (mass (n + 1) (trigF 0 N (ex c')))) atTop (𝓝 Ψ') := fun N => by
    obtain ⟨⟨Ψ', h1, -⟩, -⟩ := S (fun _ _ => 0) _ smooth_zero.1 smooth_zero.2 _ _ _ (isTest_trigF 0 N (ex c'))
    exact ⟨Ψ', h1 a a2⟩
  choose Ψ' hΨ' using L
  have cl : ∀ N, (Ψ - Ψ' N) ^ 2 ≤ 20 * d * D N ^ 2 := fun N => limit_continuity hd.le smooth_zero.1 smooth_zero.2 a0 (test N) t2 (hΨ' N)
  have lim1 : Tendsto Ψ' atTop (𝓝 Ψ) := by
    have b : Tendsto (fun N => (Ψ - Ψ' N) ^ 2) atTop (𝓝 0) :=
      squeeze_zero (fun N => sq_nonneg _) cl (by simpa using (D0.pow 2).const_mul (20 * d))
    have b2 := (Real.continuous_sqrt.tendsto _).comp b
    rw [Real.sqrt_zero] at b2
    have b3 : Tendsto (fun N => |Ψ - Ψ' N|) atTop (𝓝 0) := b2.congr fun N => Real.sqrt_sq_eq_abs _
    have b4 := (tendsto_zero_iff_abs_tendsto_zero _).2 b3
    have := b4.const_sub Ψ
    simpa using this
  have lim2 : Tendsto (fun N => ∫ ω, Complex.exp (Complex.I * ((2 * (∑ j ∈ range N, c' (j + 1) * ω ((j + 1 : ℕ) : ℤ)).re : ℝ) : ℂ)) ∂(Q : Measure Om)) atTop
      (𝓝 (∫ ω, Complex.exp (Complex.I * ((2 * (∑ j ∈ range J, c (j + 1) * Xm r ω (j + 1)).re : ℝ) : ℂ)) ∂(Q : Measure Om))) := by
    refine tendsto_integral_of_dominated_convergence (fun _ => 1) (fun N => ?_) (integrable_const _) (fun N => Eventually.of_forall fun ω => ?_) ?_
    · have : Continuous fun ω : Om => (∑ j ∈ range N, c' (j + 1) * ω ((j + 1 : ℕ) : ℤ)).re := Complex.continuous_re.comp (by fun_prop)
      exact (by fun_prop : Continuous fun ω : Om => Complex.exp (Complex.I * ((2 * (∑ j ∈ range N, c' (j + 1) * ω ((j + 1 : ℕ) : ℤ)).re : ℝ) : ℂ))).aestronglyMeasurable
    · rw [mul_comm]; exact (Complex.norm_exp_ofReal_mul_I _).le
    · filter_upwards [Xm_ae h hd.le a0 r0 r1] with ω hω
      have s : HasSum (fun k : ℕ => c' k * ω (k:ℤ)) (∑ j ∈ range J, c (j + 1) * Xm r ω (j + 1)) := by
        rw [hc']
        refine (hasSum_sum fun j (_ : j ∈ range J) => (Xm_hasSum (hω (j + 1))).mul_left (c (j + 1))).congr_fun fun k => ?_
        beta_reduce
        rw [Finset.sum_mul]; exact Finset.sum_congr rfl fun j _ => by ring
      have s1 := (hasSum_nat_add_iff' 1).2 s
      have z : c' 0 = 0 := by rw [tc]; simp
      simp only [Finset.sum_range_one, z, zero_mul, sub_zero] at s1
      have t := s1.tendsto_sum_nat
      have cont : Continuous fun z : ℂ => Complex.exp (Complex.I * ((2 * z.re : ℝ) : ℂ)) := by fun_prop
      exact (cont.tendsto _).comp t
  have e : ∀ N, ∫ ω, Complex.exp (Complex.I * ((2 * (∑ j ∈ range N, c' (j + 1) * ω ((j + 1 : ℕ) : ℤ)).re : ℝ) : ℂ)) ∂(Q : Measure Om) = Ψ' N :=
    fun N => val N c' _ (hΨ' N)
  simp only [e] at lim2
  exact tendsto_nhds_unique lim1.ofReal lim2

/-- **Moebius invariance of the joint laws** of finitely many modes. -/
theorem law_inv {d : ℝ} (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ : ℝ, 0 < a₀ ∧ ∀ a, a₀ ≤ a →
    ∀ (μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)) (l : Filter ℕ) (Q : ProbabilityMeasure Om), IsLim d a μ l Q →
    ∀ r : ℝ, 0 ≤ r → r < 1 → ∀ J : ℕ,
      (Q : Measure Om).map (fun ω (j : Fin J) => ω ((j.val + 1 : ℕ) : ℤ)) = (Q : Measure Om).map fun ω (j : Fin J) => Xm r ω (j.val + 1) := by
  obtain ⟨a₀, ha₀, H⟩ := char_inv hd hd1
  refine ⟨a₀, ha₀, fun a ha μ l Q h r r0 r1 J => ?_⟩
  have mU : AEMeasurable (fun (ω : Om) (j : Fin J) => ω ((j.val + 1 : ℕ) : ℤ)) (Q : Measure Om) := (by fun_prop : Measurable _).aemeasurable
  have mV : AEMeasurable (fun (ω : Om) (j : Fin J) => Xm r ω (j.val + 1)) (Q : Measure Om) :=
    aemeasurable_pi_lambda _ fun j => Xm_meas h hd.le (ha₀.trans_le ha) r0 r1 _
  have := Measure.isFiniteMeasure_map (Q : Measure Om) fun (ω : Om) (j : Fin J) => ω ((j.val + 1 : ℕ) : ℤ)
  have := Measure.isFiniteMeasure_map (Q : Measure Om) fun (ω : Om) (j : Fin J) => Xm r ω (j.val + 1)
  refine Measure.ext_of_charFunDual (funext fun L => ?_)
  obtain ⟨c, hc⟩ : ∃ c : ℕ → ℂ, ∀ v : Fin J → ℂ, L v = 2 * (∑ j : Fin J, c (j.val + 1) * v j).re := by
    refine ⟨fun m => if hm : m - 1 < J then ((L (Pi.single ⟨m - 1, hm⟩ 1) : ℂ) - Complex.I * L (Pi.single ⟨m - 1, hm⟩ Complex.I)) / 2 else 0, fun v => ?_⟩
    have dec : v = ∑ j : Fin J, ((v j).re • (Pi.single j 1 : Fin J → ℂ) + (v j).im • (Pi.single j Complex.I : Fin J → ℂ)) := by
      funext i
      rw [Finset.sum_apply, Finset.sum_eq_single i (fun j _ hj => by simp [Pi.single_eq_of_ne' hj]) (by simp)]
      simp [Complex.re_add_im]
    conv_lhs => rw [dec]
    rw [map_sum, Complex.re_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    have hj : j.val + 1 - 1 < J := by simpa using j.2
    beta_reduce
    rw [dite_eq_left hj, map_add, map_smul, map_smul]
    simp only [Nat.add_sub_cancel, Fin.eta, smul_eq_mul]
    simp; ring
  rw [charFunDual_apply, charFunDual_apply,
    integral_map mU (by fun_prop : Continuous _).aestronglyMeasurable, integral_map mV (by fun_prop : Continuous _).aestronglyMeasurable]
  have e := H a ha μ l Q h r r0 r1 J c
  simp only [hc, mul_comm _ Complex.I]
  simpa only [Finset.sum_range] using e
end

end Schmid.Scale
