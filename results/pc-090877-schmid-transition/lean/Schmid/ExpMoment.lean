import Schmid.RingModes

/-!
# Lemma 6.2 : exponential moments of the modes, uniformly in the ring

`mode_exp` : one mode. `exp_form` : `∑_q ω(q+v) exp(λ ∑_p b_p |U_{p₁}||U_{p₂}|) ≤ 2 N(0)`, all `N`, all `v`.
The paper's product over all modes is replaced by convexity (Jensen) and the bound for one real mode.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory ProbabilityTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

lemma gauss_mgf (t : ℝ) : Integrable (fun g : ℝ => Real.exp (t * g)) (gaussianReal 0 1) ∧
    ∫ g, Real.exp (t * g) ∂(gaussianReal 0 1) = Real.exp (t ^ 2 / 2) := by
  constructor
  · have := (gauss_cexp_int (t:ℂ)).re
    refine this.congr (Filter.Eventually.of_forall fun g => ?_)
    beta_reduce
    rw [← Complex.ofReal_mul, ← Complex.ofReal_exp]; rfl
  · have := gauss_cexp (t:ℂ)
    simp only [← Complex.ofReal_mul, ← Complex.ofReal_exp] at this
    rw [integral_complex_ofReal] at this
    have h : Complex.exp ((t:ℂ) ^ 2 / 2) = ((Real.exp (t ^ 2 / 2) : ℝ) : ℂ) := by push_cast; rfl
    rw [h] at this; exact_mod_cast this

lemma gauss_quarter : Integrable (fun g : ℝ => Real.exp (g ^ 2 / 4)) (gaussianReal 0 1) ∧
    ∫ g, Real.exp (g ^ 2 / 4) ∂(gaussianReal 0 1) ≤ 2 := by
  have e : ∀ g : ℝ, gaussianPDFReal 0 1 g • Real.exp (g ^ 2 / 4) = (√(2 * Real.pi))⁻¹ * Real.exp (-(1 / 4) * g ^ 2) := fun g => by
    rw [gaussianPDFReal, smul_eq_mul, mul_assoc, ← Real.exp_add]
    simp only [NNReal.coe_one, mul_one, sub_zero]
    congr 2; ring
  constructor
  · rw [gaussianReal_of_var_ne_zero 0 one_ne_zero, integrable_withDensity_iff_integrable_smul' (measurable_gaussianPDF 0 1)
      (Filter.Eventually.of_forall fun _ => gaussianPDF_lt_top)]
    simp only [toReal_gaussianPDF, e]
    exact (integrable_exp_neg_mul_sq (by norm_num)).const_mul _
  · rw [integral_gaussianReal_eq_integral_smul one_ne_zero]
    simp only [e]
    rw [integral_const_mul, integral_gaussian]
    have pi0 := Real.pi_pos
    have h0 : 0 < √(2 * Real.pi) := by positivity
    rw [inv_mul_le_iff₀ h0, Real.sqrt_le_left (by positivity), mul_pow, Real.sq_sqrt (by positivity)]
    rw [div_le_iff₀ (by norm_num)]; linarith

section
variable {S : Type*} [Fintype S] [DecidableEq S] [Nonempty S] {B : (S → ℝ) →ₗ[ℝ] (S → ℝ) →ₗ[ℝ] ℝ}

lemma wgt_summable (hB : ∀ u ∈ neut S, 0 ≤ B u u) {a : ℝ} (ha : 0 < a) (v : S → ℝ) : Summable (wgt B a v) :=
  (summable_gas hB (push id) (summable_prod_sites (S := S) (f := fun _ => villain a) (fun _ m => (villain_pos a m).le)
    fun _ => villain_summable ha) v).of_norm

lemma gas0_pos (hB : ∀ u ∈ neut S, 0 ≤ B u u) {a : ℝ} (ha : 0 < a) :
    0 < gas (neut S) B (push id) (fun _ : S => villain a) 0 :=
  gas_pos hB (push id) (fun (_ : S) m => (villain_pos a m).le) (fun _ => villain_pos a 0)
    (summable_prod_sites (S := S) (f := fun _ => villain a) (fun _ m => (villain_pos a m).le) fun _ => villain_summable ha)

lemma gas_le (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ neut S, 0 ≤ B u u) {a : ℝ} (ha : 0 < a) (v : S → ℝ) :
    ∑' q, wgt B a v q ≤ gas (neut S) B (push id) (fun _ => villain a) 0 := by
  have := avg_le_one sB hB (push id) (fun (_ : S) m => (villain_pos a m).le) (fun _ => villain_pos a 0)
    (fun _ => villain_even a) (fun _ => villain_summable ha) (fun _ => villain_toeplitz a ha.le) v
  unfold avg at this
  rwa [div_le_one (gas0_pos hB ha)] at this

/-- Completing the square: a real shift of the test. -/
lemma shift_sum (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ neut S, 0 ≤ B u u) {a : ℝ} (ha : 0 < a) (v : S → ℝ)
    {h : S → ℝ} (hh : ∑ i, h i = 0) (T : Finset (S → ℤ)) (t : ℝ) :
    ∑ q ∈ T, wgt B a v q * Real.exp (t * B h (push id q + v)) ≤
      Real.exp (t ^ 2 * B h h / 2) * gas (neut S) B (push id) (fun _ => villain a) 0 := by
  have hhN : h ∈ neut S := hh
  have e : ∀ q, wgt B a v q * Real.exp (t * B h (push id q + v)) = Real.exp (t ^ 2 * B h h / 2) * wgt B a (v + (-t) • h) q := by
    intro q
    unfold wgt
    rw [show push id q + (v + (-t) • h) = (push id q + v) + (-t) • h by abel]
    generalize push id q + v = u
    by_cases hq : u ∈ neut S
    · rw [boltz, boltz, ite_eq_left hq, ite_eq_left ((neut S).add_mem hq ((neut S).smul_mem _ hhN)), mul_assoc, ← Real.exp_add,
        mul_left_comm, ← Real.exp_add]
      congr 2
      simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul]
      rw [sB u h]; ring
    · have m1 : u + (-t) • h ∉ neut S := fun k => hq (by
        have := (neut S).sub_mem k ((neut S).smul_mem (-t) hhN); rwa [add_sub_cancel_right] at this)
      rw [boltz, boltz, ite_eq_right hq, ite_eq_right m1]; simp
  simp only [e, ← Finset.mul_sum]
  refine mul_le_mul_of_nonneg_left ?_ (Real.exp_pos _).le
  exact ((wgt_summable hB ha _).sum_le_tsum _ fun q _ => wgt_nonneg _ _ _).trans (gas_le sB hB ha _)

/-- One real functional: Gaussian linearisation. -/
lemma linear_exp (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ neut S, 0 ≤ B u u) {a : ℝ} (ha : 0 < a) (v : S → ℝ)
    {h : S → ℝ} (hh : ∑ i, h i = 0) (T : Finset (S → ℤ)) {κ : ℝ} (hκ : 0 ≤ κ) (hs : κ * B h h ≤ 1 / 4) :
    ∑ q ∈ T, wgt B a v q * Real.exp (κ * (B h (push id q + v)) ^ 2) ≤
      2 * gas (neut S) B (push id) (fun _ => villain a) 0 := by
  have Z0 := gas0_pos hB ha
  have sq : √(2 * κ) ^ 2 = 2 * κ := Real.sq_sqrt (by linarith)
  have e : ∀ y : ℝ, Real.exp (κ * y ^ 2) = ∫ g, Real.exp (√(2 * κ) * y * g) ∂(gaussianReal 0 1) := fun y => by
    rw [(gauss_mgf _).2, mul_pow, sq]; congr 1; ring
  simp only [e, ← integral_const_mul]
  rw [← integral_finsetSum _ fun q _ => (gauss_mgf _).1.const_mul _]
  have I : Integrable (fun g : ℝ => ∑ q ∈ T, wgt B a v q * Real.exp (√(2 * κ) * B h (push id q + v) * g)) (gaussianReal 0 1) :=
    integrable_finsetSum _ fun q _ => (gauss_mgf _).1.const_mul _
  refine (integral_mono I (gauss_quarter.1.mul_const (gas (neut S) B (push id) (fun _ => villain a) 0)) fun g => ?_).trans ?_
  · beta_reduce
    have h1 := shift_sum sB hB ha v hh T (√(2 * κ) * g)
    have h2 : ∀ q, √(2 * κ) * B h (push id q + v) * g = √(2 * κ) * g * B h (push id q + v) := fun q => by ring
    simp only [h2]
    refine h1.trans (mul_le_mul_of_nonneg_right (Real.exp_le_exp.2 ?_) Z0.le)
    rw [mul_pow, sq]; nlinarith [sq_nonneg g]
  · rw [integral_mul_const]
    exact mul_le_mul_of_nonneg_right gauss_quarter.2 Z0.le

end

lemma Ch_lower {N : ℕ} [NeZero N] {m : ℤ} (hm : ¬ (N:ℤ) ∣ m) : (N:ℝ) / (24 * |(m:ℝ)|) ≤ Ch N m := by
  have hM : 0 < N := NeZero.pos N
  have hN : (0:ℝ) < N := by exact_mod_cast hM
  have e : |(m:ℝ)| = m.natAbs := by rw [Nat.cast_natAbs]; push_cast; rfl
  have hn : ¬ N ∣ m.natAbs := fun h => hm (Int.natCast_dvd.2 h)
  rw [e]; unfold Ch
  generalize m.natAbs = n at hn ⊢
  have n0 : 0 < n := Nat.pos_of_ne_zero fun h => hn (h ▸ dvd_zero _)
  by_cases h2 : 2 * n ≤ N
  · exact ringChat_bound n0 h2
  · have r0 : 0 < n % N := Nat.pos_of_ne_zero fun h => hn (Nat.dvd_of_mod_eq_zero h)
    have r1 := Nat.mod_lt n hM
    have per : ringChat N n = ringChat N (n % N) := by
      unfold ringChat
      refine Finset.sum_congr rfl fun r _ => ?_
      congr 1
      have h := Nat.mod_add_div n N
      have h' : (n:ℝ) = (n % N : ℕ) + N * (n / N : ℕ) := by exact_mod_cast h.symm
      rw [h', show 2 * Real.pi * (((n % N : ℕ):ℝ) + N * ((n / N : ℕ):ℝ)) / N * r =
        2 * Real.pi * ((n % N : ℕ):ℝ) / N * r + ((n / N * r : ℕ) : ℝ) * (2 * Real.pi) by push_cast; field_simp]
      exact Real.cos_add_nat_mul_two_pi _ _
    have := half_lt_ringC_bound.trans_le (ringC_hat_lower r0 r1)
    rw [per]
    refine le_trans ?_ this.le
    have h3 : (N:ℝ) < 2 * n := by exact_mod_cast (by omega : N < 2 * n)
    rw [div_le_iff₀ (by positivity)]; linarith

section
variable {N : ℕ} [NeZero N]

/-- The partition function of the reference ring. -/
noncomputable abbrev Z0 (N : ℕ) [NeZero N] (d a : ℝ) : ℝ := gas (neut _) (rB N d) (push id) (fun _ : ZMod N => villain a) 0

lemma mode_exp {d : ℝ} (hd : 0 < d) {a : ℝ} (ha : 0 < a) (v : ZMod N → ℝ) (T : Finset (ZMod N → ℤ)) (m : ℤ) {κ : ℝ}
    (hκ : 0 ≤ κ) (hs : κ * (1 + |(m:ℝ)|) ≤ d / 96) :
    ∑ q ∈ T, wgt (rB N d) a v q * Real.exp (κ * ‖Um N m (push id q + v)‖ ^ 2) ≤ 2 * Z0 N d a := by
  have hB := rB_nonneg (N := N) hd.le
  have sB := rB_symm (N := N) d
  have Zp : 0 < Z0 N d a := gas0_pos hB ha
  have hN : (0:ℝ) < N := by exact_mod_cast NeZero.pos N
  by_cases hm : (N:ℤ) ∣ m
  · have h : ∀ q, wgt (rB N d) a v q * Real.exp (κ * ‖Um N m (push id q + v)‖ ^ 2) = wgt (rB N d) a v q := fun q => by
      by_cases hq : push id q + v ∈ neut (ZMod N)
      · have : Um N m (push id q + v) = 0 := by
          unfold Um
          have e : ∀ i : ZMod N, Kernel.e1 m ((i.val : ℝ) / N) = 1 := fun i => by
            rw [e1_ee, ee_eq_one (NeZero.pos N)]; exact hm.mul_right _
          simp only [e, mul_one]
          rw [← Complex.ofReal_sum, show ∑ i, (push id q + v) i = 0 from hq, Complex.ofReal_zero]
        rw [this]; simp
      · unfold wgt; rw [boltz, ite_eq_right hq]; simp
    simp only [h]
    have := ((wgt_summable hB ha v).sum_le_tsum T fun q _ => wgt_nonneg _ _ _).trans (gas_le sB hB ha v)
    linarith
  · have m0 : 0 < |(m:ℝ)| := abs_pos.2 (by exact_mod_cast fun h : m = 0 => hm (h ▸ dvd_zero _))
    have C0 : 0 < Ch N m := lt_of_lt_of_le (by positivity) (Ch_lower hm)
    obtain ⟨z, hz⟩ : ∃ z : ℝ, z = 1 / (2 * d * Ch N m) := ⟨_, rfl⟩
    have z0 : 0 < z := by rw [hz]; positivity
    have zN : z * N ≤ 12 * |(m:ℝ)| / d := by
      have := Ch_lower hm
      rw [div_le_iff₀ (by positivity)] at this
      rw [hz, one_div, inv_mul_le_iff₀ (by positivity)]
      calc (N:ℝ) ≤ _ := this
        _ = _ := by field_simp; ring
    obtain ⟨w, hw⟩ : ∃ w : ZMod N → ℂ, w = fun i => (z:ℂ) * Kernel.e1 m ((i.val : ℝ) / N) := ⟨_, rfl⟩
    have b : ∀ u, BC (rB N d) w u = Um N m u := fun u => by
      rw [hw, BC_eigen, hz]
      have : (Ch N m : ℂ) ≠ 0 := by exact_mod_cast C0.ne'
      have : (d : ℂ) ≠ 0 := by exact_mod_cast hd.ne'
      push_cast; field_simp
    have br : ∀ u, rB N d (fun i => (w i).re) u = (Um N m u).re := fun u => by rw [← b u]; simp [BC]
    have bi : ∀ u, rB N d (fun i => (w i).im) u = (Um N m u).im := fun u => by rw [← b u]; simp [BC]
    have sw : ∑ i, w i = 0 := by rw [hw]; rw [← Finset.mul_sum, sum_e1 hm, mul_zero]
    obtain ⟨s1, s2⟩ := sum_re_im sw
    have nle : ∀ i : ZMod N, (Kernel.e1 m ((i.val : ℝ) / N)).re ^ 2 + (Kernel.e1 m ((i.val : ℝ) / N)).im ^ 2 = 1 := fun i => by
      have := Complex.sq_norm (Kernel.e1 m ((i.val : ℝ) / N))
      rw [norm_e1, Complex.normSq_apply] at this; nlinarith
    have q1 : rB N d (fun i => (w i).re) (fun i => (w i).re) ≤ z * N := by
      rw [br]; unfold Um; rw [Complex.re_sum]
      calc _ ≤ ∑ _i : ZMod N, z := Finset.sum_le_sum fun i _ => by
            rw [Complex.re_ofReal_mul, hw]; beta_reduce; rw [Complex.re_ofReal_mul]
            have := nle i; nlinarith [sq_nonneg (Kernel.e1 m ((i.val : ℝ) / N)).im, sq_nonneg (Kernel.e1 m ((i.val : ℝ) / N)).re]
        _ = _ := by rw [Finset.sum_const, Finset.card_univ, ZMod.card]; simp; ring
    have q2 : rB N d (fun i => (w i).im) (fun i => (w i).im) ≤ z * N := by
      rw [bi]; unfold Um; rw [Complex.im_sum]
      calc _ ≤ ∑ _i : ZMod N, z := Finset.sum_le_sum fun i _ => by
            rw [Complex.im_ofReal_mul, hw]; beta_reduce; rw [Complex.im_ofReal_mul]
            have := nle i; nlinarith [sq_nonneg (Kernel.e1 m ((i.val : ℝ) / N)).im, sq_nonneg (Kernel.e1 m ((i.val : ℝ) / N)).re]
        _ = _ := by rw [Finset.sum_const, Finset.card_univ, ZMod.card]; simp; ring
    have bnd : 2 * κ * (z * N) ≤ 1 / 4 := by
      have : κ * |(m:ℝ)| ≤ d / 96 := (mul_le_mul_of_nonneg_left (by linarith) hκ).trans hs
      calc _ ≤ 2 * κ * (12 * |(m:ℝ)| / d) := mul_le_mul_of_nonneg_left zN (by positivity)
        _ = 24 / d * (κ * |(m:ℝ)|) := by ring
        _ ≤ 24 / d * (d / 96) := mul_le_mul_of_nonneg_left this (by positivity)
        _ = _ := by field_simp; norm_num
    have l1 := linear_exp sB hB ha v s1 T (κ := 2 * κ) (by positivity) ((mul_le_mul_of_nonneg_left q1 (by positivity)).trans bnd)
    have l2 := linear_exp sB hB ha v s2 T (κ := 2 * κ) (by positivity) ((mul_le_mul_of_nonneg_left q2 (by positivity)).trans bnd)
    have pt : ∀ q, wgt (rB N d) a v q * Real.exp (κ * ‖Um N m (push id q + v)‖ ^ 2) ≤
        (wgt (rB N d) a v q * Real.exp (2 * κ * (rB N d (fun i => (w i).re) (push id q + v)) ^ 2) +
          wgt (rB N d) a v q * Real.exp (2 * κ * (rB N d (fun i => (w i).im) (push id q + v)) ^ 2)) / 2 := fun q => by
      rw [br, bi, ← mul_add, mul_div_assoc]
      refine mul_le_mul_of_nonneg_left ?_ (wgt_nonneg _ _ _)
      have n2 : ‖Um N m (push id q + v)‖ ^ 2 = (Um N m (push id q + v)).re ^ 2 + (Um N m (push id q + v)).im ^ 2 := by
        rw [Complex.sq_norm, Complex.normSq_apply]; ring
      rw [n2]
      generalize (Um N m (push id q + v)).re = x
      generalize (Um N m (push id q + v)).im = y
      have e1 : Real.exp (2 * κ * x ^ 2) = Real.exp (κ * x ^ 2) ^ 2 := by rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
      have e2 : Real.exp (2 * κ * y ^ 2) = Real.exp (κ * y ^ 2) ^ 2 := by rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
      rw [e1, e2, mul_add, Real.exp_add]
      nlinarith [sq_nonneg (Real.exp (κ * x ^ 2) - Real.exp (κ * y ^ 2))]
    refine (Finset.sum_le_sum fun q _ => pt q).trans ?_
    rw [← Finset.sum_div, Finset.sum_add_distrib]
    linarith

/-- The dominating quadratic form `∑_p b_p |U_{p₁}| |U_{p₂}|`. -/
noncomputable def Rf (N : ℕ) [NeZero N] (b : ℤ × ℤ → ℝ) (u : ZMod N → ℝ) : ℝ := ∑' p : ℤ × ℤ, b p * (‖Um N p.1 u‖ * ‖Um N p.2 u‖)

lemma Um_le (m : ℤ) (u : ZMod N → ℝ) : ‖Um N m u‖ ≤ ∑ i, |u i| := by
  unfold Um
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun i _ => ?_)
  rw [norm_mul, norm_e1, mul_one, Complex.norm_real, Real.norm_eq_abs]

/-- Lemma 6.2 for a general quadratic form and general weights `W`. -/
theorem exp_form_gen {W : ℤ × ℤ → ℝ} (W1 : ∀ p, 1 + |(p.1:ℝ)| ≤ W p) (W2 : ∀ p, 1 + |(p.2:ℝ)| ≤ W p)
    {d : ℝ} (hd : 0 < d) {a : ℝ} (ha : 0 < a) (v : ZMod N → ℝ) (T : Finset (ZMod N → ℤ))
    {b : ℤ × ℤ → ℝ} (b0 : ∀ p, 0 ≤ b p) (bs : Summable fun p => b p * W p) (hβ : ∑' p, b p * W p ≤ d / 96) :
    ∑ q ∈ T, wgt (rB N d) a v q * Real.exp (Rf N b (push id q + v)) ≤ 2 * Z0 N d a := by
  have hB := rB_nonneg (N := N) hd.le
  have sB := rB_symm (N := N) d
  have Zp : 0 < Z0 N d a := gas0_pos hB ha
  obtain ⟨β, hβ'⟩ : ∃ β, β = ∑' p, b p * W p := ⟨_, rfl⟩
  have k1 : ∀ p, 1 ≤ W p := fun p => (by linarith [abs_nonneg (p.1:ℝ)] : (1:ℝ) ≤ 1 + |(p.1:ℝ)|).trans (W1 p)
  have k0 : ∀ p : ℤ × ℤ, 0 < W p := fun p => zero_lt_one.trans_le (k1 p)
  have t0 : ∀ p, 0 ≤ b p * W p := fun p => mul_nonneg (b0 p) (k0 p).le
  have β0 : 0 ≤ β := by rw [hβ']; exact tsum_nonneg t0
  rcases eq_or_lt_of_le β0 with h0 | hpos
  · have bz : ∀ p, b p = 0 := fun p => by
      have := (hasSum_zero_iff_of_nonneg t0).1 (by have := bs.hasSum; rwa [← hβ', ← h0] at this)
      have := congrFun this p
      exact (mul_eq_zero.1 this).resolve_right (k0 p).ne'
    have : ∀ u, Rf N b u = 0 := fun u => by unfold Rf; simp [bz]
    simp only [this, Real.exp_zero, mul_one]
    have := ((wgt_summable hB ha v).sum_le_tsum T fun q _ => wgt_nonneg _ _ _).trans (gas_le sB hB ha v)
    linarith
  obtain ⟨π, hπ⟩ : ∃ π : ℤ × ℤ → ℝ, π = fun p => b p * W p / β := ⟨_, rfl⟩
  have π0 : ∀ p, 0 ≤ π p := fun p => by rw [hπ]; exact div_nonneg (t0 p) β0
  have πs : HasSum π 1 := by
    have := bs.hasSum.div_const β
    rw [← hβ', div_self hpos.ne'] at this; rw [hπ]; exact this
  -- convexity
  have key : ∀ u : ZMod N → ℝ, (Summable fun p => π p * ((Real.exp (β / W p * ‖Um N p.1 u‖ ^ 2) + Real.exp (β / W p * ‖Um N p.2 u‖ ^ 2)) / 2)) ∧
      Real.exp (Rf N b u) ≤ ∑' p, π p * ((Real.exp (β / W p * ‖Um N p.1 u‖ ^ 2) + Real.exp (β / W p * ‖Um N p.2 u‖ ^ 2)) / 2) := by
    intro u
    obtain ⟨M, hM⟩ : ∃ M, M = ∑ i, |u i| := ⟨_, rfl⟩
    have M0 : 0 ≤ M := by rw [hM]; exact Finset.sum_nonneg fun _ _ => abs_nonneg _
    have um : ∀ m, ‖Um N m u‖ ≤ M := fun m => by rw [hM]; exact Um_le m u
    obtain ⟨x, hx⟩ : ∃ x : ℤ × ℤ → ℝ, x = fun p => β / W p * (‖Um N p.1 u‖ * ‖Um N p.2 u‖) := ⟨_, rfl⟩
    have πx : ∀ p, π p * x p = b p * (‖Um N p.1 u‖ * ‖Um N p.2 u‖) := fun p => by
      rw [hπ, hx]; beta_reduce; have := (k0 p).ne'; field_simp
    have e1 : ∀ m p, Real.exp (β / W p * ‖Um N m u‖ ^ 2) ≤ Real.exp (β * M ^ 2) := fun m p => by
      rw [Real.exp_le_exp]
      exact mul_le_mul (div_le_self β0 (k1 p)) (pow_le_pow_left₀ (norm_nonneg _) (um m) 2) (sq_nonneg _) β0
    have s1 : Summable fun p => π p * ((Real.exp (β / W p * ‖Um N p.1 u‖ ^ 2) + Real.exp (β / W p * ‖Um N p.2 u‖ ^ 2)) / 2) := by
      refine Summable.of_nonneg_of_le (fun p => mul_nonneg (π0 p) (by positivity)) (fun p => ?_) (πs.summable.mul_right (Real.exp (β * M ^ 2)))
      exact mul_le_mul_of_nonneg_left (by linarith [e1 p.1 p, e1 p.2 p]) (π0 p)
    have s2 : Summable fun p => π p * x p := by
      refine Summable.of_nonneg_of_le (fun p => ?_) (fun p => ?_) (πs.summable.mul_right (β * M ^ 2))
      · rw [πx]; exact mul_nonneg (b0 p) (by positivity)
      · refine mul_le_mul_of_nonneg_left ?_ (π0 p)
        rw [hx]; beta_reduce
        refine mul_le_mul (div_le_self β0 (k1 p)) ?_ (by positivity) β0
        rw [sq]; exact mul_le_mul (um _) (um _) (norm_nonneg _) M0
    refine ⟨s1, ?_⟩
    have eR : Rf N b u = ∑' p, π p * x p := by unfold Rf; exact tsum_congr fun p => (πx p).symm
    obtain ⟨r, hr⟩ : ∃ r, r = Rf N b u := ⟨_, rfl⟩
    rw [← hr]
    have low : HasSum (fun p => π p * (Real.exp r * (1 + (x p - r)))) (Real.exp r) := by
      have h1 := (πs.mul_right (1 - r)).add s2.hasSum
      rw [← eR, ← hr] at h1
      have h2 := h1.mul_left (Real.exp r)
      rw [show Real.exp r * (1 * (1 - r) + r) = Real.exp r by ring] at h2
      exact h2.congr_fun fun p => by ring
    refine hasSum_le (fun p => mul_le_mul_of_nonneg_left ?_ (π0 p)) low s1.hasSum
    have c1 : Real.exp r * (1 + (x p - r)) ≤ Real.exp (x p) := by
      have := Real.add_one_le_exp (x p - r)
      calc _ ≤ Real.exp r * Real.exp (x p - r) := mul_le_mul_of_nonneg_left (by linarith) (Real.exp_pos _).le
        _ = _ := by rw [← Real.exp_add]; congr 1; ring
    refine c1.trans ?_
    rw [hx]; beta_reduce
    have g0 : 0 ≤ β / W p := div_nonneg β0 (k0 p).le
    generalize β / W p = g at g0
    generalize ‖Um N p.1 u‖ = y
    generalize ‖Um N p.2 u‖ = z
    have h1 : Real.exp (g * (y * z)) ≤ Real.exp (g * y ^ 2 / 2 + g * z ^ 2 / 2) := by
      rw [Real.exp_le_exp]; nlinarith [mul_nonneg g0 (sq_nonneg (y - z))]
    refine h1.trans ?_
    have e2 : ∀ t : ℝ, Real.exp t = Real.exp (t / 2) ^ 2 := fun t => by rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
    rw [Real.exp_add, e2 (g * y ^ 2), e2 (g * z ^ 2)]
    nlinarith [sq_nonneg (Real.exp (g * y ^ 2 / 2) - Real.exp (g * z ^ 2 / 2))]
  -- sum over the configurations
  have st : ∀ q ∈ T, Summable fun p => wgt (rB N d) a v q * (π p * ((Real.exp (β / W p * ‖Um N p.1 (push id q + v)‖ ^ 2) +
      Real.exp (β / W p * ‖Um N p.2 (push id q + v)‖ ^ 2)) / 2)) := fun q _ => (key _).1.mul_left _
  calc _ ≤ ∑ q ∈ T, ∑' p, wgt (rB N d) a v q * (π p * ((Real.exp (β / W p * ‖Um N p.1 (push id q + v)‖ ^ 2) +
      Real.exp (β / W p * ‖Um N p.2 (push id q + v)‖ ^ 2)) / 2)) := Finset.sum_le_sum fun q _ => by
        rw [tsum_mul_left]; exact mul_le_mul_of_nonneg_left (key _).2 (wgt_nonneg _ _ _)
    _ = ∑' p, ∑ q ∈ T, wgt (rB N d) a v q * (π p * ((Real.exp (β / W p * ‖Um N p.1 (push id q + v)‖ ^ 2) +
      Real.exp (β / W p * ‖Um N p.2 (push id q + v)‖ ^ 2)) / 2)) := (Summable.tsum_finsetSum st).symm
    _ ≤ ∑' p, π p * (2 * Z0 N d a) := by
        refine (summable_sum st).tsum_le_tsum (fun p => ?_) (πs.summable.mul_right _)
        have ex : ∀ q, wgt (rB N d) a v q * (π p * ((Real.exp (β / W p * ‖Um N p.1 (push id q + v)‖ ^ 2) +
            Real.exp (β / W p * ‖Um N p.2 (push id q + v)‖ ^ 2)) / 2)) =
            π p * ((wgt (rB N d) a v q * Real.exp (β / W p * ‖Um N p.1 (push id q + v)‖ ^ 2) +
              wgt (rB N d) a v q * Real.exp (β / W p * ‖Um N p.2 (push id q + v)‖ ^ 2)) / 2) := fun q => by ring
        simp only [ex]
        rw [← Finset.mul_sum, ← Finset.sum_div, Finset.sum_add_distrib]
        refine mul_le_mul_of_nonneg_left ?_ (π0 p)
        have g0 : 0 ≤ β / W p := div_nonneg β0 (k0 p).le
        have kk : ∀ m : ℤ, 1 + |(m:ℝ)| ≤ W p → β / W p * (1 + |(m:ℝ)|) ≤ d / 96 := fun m hm => by
          rw [div_mul_eq_mul_div, div_le_iff₀ (k0 p)]
          have := hβ' ▸ hβ
          nlinarith [mul_le_mul_of_nonneg_left hm β0, mul_le_mul_of_nonneg_right this (k0 p).le]
        have r1 := mode_exp hd ha v T p.1 g0 (kk p.1 (W1 p))
        have r2 := mode_exp hd ha v T p.2 g0 (kk p.2 (W2 p))
        linarith
    _ = _ := by rw [tsum_mul_right, πs.tsum_eq, one_mul]

/-- The form used for Theorem 6.3: `b` summable against the weight of `kNorm`. -/
theorem exp_form {d : ℝ} (hd : 0 < d) {a : ℝ} (ha : 0 < a) (v : ZMod N → ℝ) (T : Finset (ZMod N → ℤ))
    {b : ℤ × ℤ → ℝ} (b0 : ∀ p, 0 ≤ b p) (bs : Summable fun p => b p * kw p) (hβ : ∑' p, b p * kw p ≤ d / 96) :
    ∑ q ∈ T, wgt (rB N d) a v q * Real.exp (Rf N b (push id q + v)) ≤ 2 * Z0 N d a :=
  exp_form_gen (fun p => by nlinarith [kw_ge p, abs_nonneg (p.1:ℝ), abs_nonneg (p.2:ℝ)])
    (fun p => by nlinarith [kw_ge p, abs_nonneg (p.1:ℝ), abs_nonneg (p.2:ℝ)]) hd ha v T b0 bs hβ

end

/-- **Lemma 6.2**, with the weights `(1+|m|)⁻³` of the paper; `ε₁` depends on `d` only. -/
theorem lemma_6_2 {d : ℝ} (hd : 0 < d) : ∃ ε : ℝ, 0 < ε ∧ ∀ (N : ℕ) [NeZero N] (a : ℝ), 0 < a → ∀ v : ZMod N → ℝ,
    (Summable fun q => wgt (rB N d) a v q * Real.exp (ε * ∑' m : ℤ, if m = 0 then 0 else ‖Um N m (push id q + v)‖ ^ 2 / (1 + |(m:ℝ)|) ^ 3)) ∧
    (∑' q, wgt (rB N d) a v q * Real.exp (ε * ∑' m : ℤ, if m = 0 then 0 else ‖Um N m (push id q + v)‖ ^ 2 / (1 + |(m:ℝ)|) ^ 3)) / Z0 N d a ≤ 2 := by
  have sS : Summable fun m : ℤ => 1 / (m:ℝ) ^ 2 := Real.summable_one_div_int_pow.2 (by norm_num)
  obtain ⟨S, hS⟩ : ∃ S, S = ∑' m : ℤ, 1 / (m:ℝ) ^ 2 := ⟨_, rfl⟩
  have S0 : 0 ≤ S := by rw [hS]; exact tsum_nonneg fun m => by positivity
  obtain ⟨ε, hε⟩ : ∃ ε, ε = d / (192 * (S + 1)) := ⟨_, rfl⟩
  have e0 : 0 < ε := by rw [hε]; positivity
  refine ⟨ε, e0, fun N _ a ha v => ?_⟩
  obtain ⟨b, hb⟩ : ∃ b : ℤ × ℤ → ℝ, b = fun p => if p.1 = p.2 ∧ p.1 ≠ 0 then ε / (1 + |(p.1:ℝ)|) ^ 3 else 0 := ⟨_, rfl⟩
  obtain ⟨W, hW⟩ : ∃ W : ℤ × ℤ → ℝ, W = fun p => 1 + |(p.1:ℝ)| + |(p.2:ℝ)| := ⟨_, rfl⟩
  have b0 : ∀ p, 0 ≤ b p := fun p => by rw [hb]; beta_reduce; split_ifs <;> positivity
  have inj : Function.Injective fun m : ℤ => (m, m) := fun m m' h => (Prod.mk.inj h).1
  have off : ∀ p : ℤ × ℤ, p ∉ Set.range (fun m : ℤ => (m, m)) → b p = 0 := fun p hp => by
    rw [hb]; beta_reduce
    refine ite_eq_right fun h => hp ⟨p.1, ?_⟩
    exact Prod.ext rfl h.1
  have dia : ∀ m : ℤ, b (m, m) = if m = 0 then 0 else ε / (1 + |(m:ℝ)|) ^ 3 := fun m => by
    rw [hb]; by_cases h : m = 0 <;> simp [h]
  have le : ∀ m : ℤ, b (m, m) * W (m, m) ≤ 2 * ε * (1 / (m:ℝ) ^ 2) := fun m => by
    rw [dia, hW]; split_ifs with h
    · simp [h]
    · have m0 : 0 < |(m:ℝ)| := abs_pos.2 (by exact_mod_cast h)
      rw [← sq_abs (m:ℝ)]; beta_reduce
      generalize |(m:ℝ)| = t at m0 ⊢
      rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
      have : 2 * ε * (1 / t ^ 2) * (1 + t) ^ 3 = ε * (2 * (1 + t) ^ 3 / t ^ 2) := by ring
      rw [this]; refine mul_le_mul_of_nonneg_left ?_ e0.le
      rw [le_div_iff₀ (by positivity)]
      nlinarith [pow_pos m0 2, pow_pos m0 3]
  have bW0 : ∀ m : ℤ, 0 ≤ b (m, m) * W (m, m) := fun m => mul_nonneg (b0 _) (by rw [hW]; positivity)
  have s1 : Summable fun m : ℤ => b (m, m) * W (m, m) := Summable.of_nonneg_of_le bW0 le (sS.mul_left _)
  have bs : Summable fun p => b p * W p := (inj.summable_iff fun p hp => by rw [off p hp, zero_mul]).1 s1
  have hβ : ∑' p, b p * W p ≤ d / 96 := by
    rw [← inj.tsum_eq (f := fun p => b p * W p) (fun p hp => by
      by_contra h; exact hp (by beta_reduce; rw [off p h, zero_mul]))]
    refine (s1.tsum_le_tsum le (sS.mul_left _)).trans ?_
    rw [tsum_mul_left, ← hS, hε]
    have : 2 * (d / (192 * (S + 1))) * S = d / 96 * (S / (S + 1)) := by rw [← div_div]; ring
    rw [this]
    exact mul_le_of_le_one_right (by positivity) (by rw [div_le_one (by positivity)]; linarith)
  have R : ∀ u : ZMod N → ℝ, Rf N b u = ε * ∑' m : ℤ, if m = 0 then 0 else ‖Um N m u‖ ^ 2 / (1 + |(m:ℝ)|) ^ 3 := fun u => by
    unfold Rf
    rw [← inj.tsum_eq (f := fun p : ℤ × ℤ => b p * (‖Um N p.1 u‖ * ‖Um N p.2 u‖)) (fun p hp => by
      by_contra h; exact hp (by beta_reduce; rw [off p h, zero_mul])), ← tsum_mul_left]
    refine tsum_congr fun m => ?_
    beta_reduce; rw [dia]; split_ifs
    · simp
    · ring
  have B := fun T => exp_form_gen (N := N) (W := W) (fun p => by rw [hW]; linarith [abs_nonneg (p.2:ℝ)]) (fun p => by rw [hW]; linarith [abs_nonneg (p.1:ℝ)]) hd ha v T b0 bs hβ
  simp only [R] at B
  have nn : ∀ q, 0 ≤ wgt (rB N d) a v q * Real.exp (ε * ∑' m : ℤ, if m = 0 then 0 else ‖Um N m (push id q + v)‖ ^ 2 / (1 + |(m:ℝ)|) ^ 3) :=
    fun q => mul_nonneg (wgt_nonneg _ _ _) (Real.exp_pos _).le
  have ss := summable_of_sum_le nn B
  refine ⟨ss, ?_⟩
  rw [div_le_iff₀ (gas0_pos (rB_nonneg (N := N) hd.le) ha)]
  exact ss.tsum_le_of_sum_le B

end Schmid.Scale
