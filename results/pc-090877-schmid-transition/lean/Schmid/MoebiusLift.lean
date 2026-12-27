import Schmid.SmoothMaps

/-!
# Lifts of the Moebius maps of the circle and invariance of the limit state

`f x = c + x + 2 Re(-log(1 - w̄ e^{2πix}) / (2πi))` is a lift of `z ↦ ρ (z-w)/(1-w̄z)`.
-/

namespace Schmid.Scale

open Finset Schmid.Kernel Filter Topology

lemma circ_norm (x : ℝ) : ‖circ x‖ = 1 := Complex.norm_exp_ofReal_mul_I _

lemma circ_deriv (x : ℝ) : HasDerivAt circ (2 * Real.pi * Complex.I * circ x) x := by
  unfold circ
  have h : HasDerivAt (fun x : ℝ => ((2 * Real.pi * x : ℝ) : ℂ) * Complex.I) (2 * Real.pi * Complex.I) x := by
    have := ((Complex.ofRealCLM.hasDerivAt (x := x)).const_mul ((2 * Real.pi : ℝ) : ℂ)).mul_const Complex.I
    simpa using this
  refine h.cexp.congr_deriv ?_; ring

lemma circ_add_one (x : ℝ) : circ (x + 1) = circ x := by
  unfold circ; rw [Complex.exp_eq_exp_iff_exists_int]; exact ⟨1, by push_cast; ring⟩

lemma exists_circ {ρ : ℂ} (h : ‖ρ‖ = 1) : ∃ c, circ c = ρ := by
  refine ⟨Complex.arg ρ / (2 * Real.pi), ?_⟩
  have hp := Real.pi_pos.ne'
  unfold circ
  rw [show 2 * Real.pi * (Complex.arg ρ / (2 * Real.pi)) = Complex.arg ρ by field_simp]
  have := Complex.norm_mul_exp_arg_mul_I ρ
  rwa [h, Complex.ofReal_one, one_mul] at this

/-- Every Moebius map of the circle has a lift with the properties used in `smooth_maps`. -/
theorem moebius_lift {ρ w : ℂ} (hρ : ‖ρ‖ = 1) (hw : ‖w‖ < 1) : ∃ f : ℝ → ℝ,
    (∀ x, f (x + 1) = f x + 1) ∧
    (∀ x, HasDerivAt f ((1 - ‖w‖ ^ 2) / ‖1 - (starRingEnd ℂ) w * circ x‖ ^ 2) x) ∧
    (Continuous fun x => (1 - ‖w‖ ^ 2) / ‖1 - (starRingEnd ℂ) w * circ x‖ ^ 2) ∧
    (∀ x, 0 < (1 - ‖w‖ ^ 2) / ‖1 - (starRingEnd ℂ) w * circ x‖ ^ 2) ∧
    ∀ x, circ (f x) = ρ * ((circ x - w) / (1 - (starRingEnd ℂ) w * circ x)) := by
  obtain ⟨c, hc⟩ := exists_circ hρ
  have bn : ∀ x, ‖(starRingEnd ℂ) w * circ x‖ = ‖w‖ := fun x => by rw [norm_mul, circ_norm, mul_one, RCLike.norm_conj]
  have re : ∀ x, 0 < (1 - (starRingEnd ℂ) w * circ x).re := fun x => by
    have := Complex.re_le_norm ((starRingEnd ℂ) w * circ x)
    rw [bn] at this; rw [Complex.sub_re, Complex.one_re]; linarith
  have nz : ∀ x, 1 - (starRingEnd ℂ) w * circ x ≠ 0 := fun x h => by
    have := re x; rw [h] at this; simp at this
  have tp : (2 * Real.pi * Complex.I : ℂ) ≠ 0 := by simp [Real.pi_pos.ne']
  have cc : Continuous circ := continuous_iff_continuousAt.2 fun x => (circ_deriv x).continuousAt
  have w1 : 0 < 1 - ‖w‖ ^ 2 := by nlinarith [norm_nonneg w]
  refine ⟨fun x => c + x + 2 * (-Complex.log (1 - (starRingEnd ℂ) w * circ x) / (2 * Real.pi * Complex.I)).re,
    fun x => ?_, fun x => ?_, ?_, fun x => div_pos w1 (pow_pos (norm_pos_iff.2 (nz x)) 2), fun x => ?_⟩
  · beta_reduce; rw [circ_add_one]; ring
  · have d1 : HasDerivAt (fun x => -Complex.log (1 - (starRingEnd ℂ) w * circ x) / (2 * Real.pi * Complex.I))
        ((starRingEnd ℂ) w * circ x / (1 - (starRingEnd ℂ) w * circ x)) x := by
      have := ((((circ_deriv x).const_mul ((starRingEnd ℂ) w)).const_sub 1).clog_real (Or.inl (re x))).neg.div_const (2 * Real.pi * Complex.I)
      refine this.congr_deriv ?_
      have := nz x
      field_simp
    have d2 := ((hasDerivAt_id x).const_add c).add ((Complex.reCLM.hasFDerivAt.comp_hasDerivAt x d1).const_mul 2)
    refine d2.congr_deriv ?_
    rw [← bn x]
    generalize hb : (starRingEnd ℂ) w * circ x = b
    have nb : 1 - b ≠ 0 := by rw [← hb]; exact nz x
    have n2 : Complex.normSq (1 - b) ≠ 0 := by rwa [Ne, Complex.normSq_eq_zero]
    rw [Complex.reCLM_apply, Complex.div_re, ← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq]
    field_simp
    rw [Complex.normSq_apply, Complex.normSq_apply]; simp; ring
  · refine continuous_const.div (by fun_prop) fun x => (pow_pos (norm_pos_iff.2 (nz x)) 2).ne'
  · obtain ⟨L, hL⟩ : ∃ L, L = Complex.log (1 - (starRingEnd ℂ) w * circ x) := ⟨_, rfl⟩
    have eL : Complex.exp L = 1 - (starRingEnd ℂ) w * circ x := by rw [hL, Complex.exp_log (nz x)]
    have eL' : Complex.exp ((starRingEnd ℂ) L) = 1 - w * (starRingEnd ℂ) (circ x) := by
      rw [Complex.exp_conj, eL]; simp
    have zz : circ x * (starRingEnd ℂ) (circ x) = 1 := by
      rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, circ_norm]; norm_num
    beta_reduce; rw [← hL]
    have r : ((2 * (-L / (2 * Real.pi * Complex.I)).re : ℝ) : ℂ) = (-L + (starRingEnd ℂ) L) / (2 * Real.pi * Complex.I) := by
      have := Complex.add_conj (-L / (2 * Real.pi * Complex.I))
      rw [← this, map_div₀, map_neg, map_mul, map_mul, Complex.conj_I, Complex.conj_ofReal, map_ofNat, mul_neg, neg_div_neg_eq, ← add_div]
    have e : circ (c + x + 2 * (-L / (2 * Real.pi * Complex.I)).re) = circ c * circ x * (Complex.exp (-L) * Complex.exp ((starRingEnd ℂ) L)) := by
      unfold circ
      rw [← Complex.exp_add, ← Complex.exp_add, ← Complex.exp_add]; congr 1
      have hp : (Real.pi : ℂ) ≠ 0 := by simp [Real.pi_pos.ne']
      have k : 2 * Real.pi * (((2 * (-L / (2 * Real.pi * Complex.I)).re : ℝ)) : ℂ) * Complex.I = -L + (starRingEnd ℂ) L := by
        rw [r]; have := Complex.I_ne_zero; field_simp
      push_cast at k ⊢; linear_combination k
    rw [e, hc, Complex.exp_neg, eL, eL']
    rw [div_eq_mul_inv]
    linear_combination (-(ρ * w * (1 - (starRingEnd ℂ) w * circ x)⁻¹)) * zz

/-- **`P_*` is invariant under Moebius maps** (consequence of Theorem 6.1), for all bounded densities:
the cumulative function of `f_* v` is `F ∘ f⁻¹`. -/
theorem moebius_invariance (d : ℝ) (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ : ℝ, 0 < a₀ ∧
    ∀ ρ w : ℂ, ‖ρ‖ = 1 → ‖w‖ < 1 → ∃ f g : ℝ → ℝ, (∀ x, f (x + 1) = f x + 1) ∧ StrictMono f ∧ Continuous f ∧
    (∀ x, g (f x) = x) ∧ (∀ x, f (g x) = x) ∧
    (∀ x, circ (f x) = ρ * ((circ x - w) / (1 - (starRingEnd ℂ) w * circ x))) ∧
    ∀ (F : ℝ → ℝ) (W v₀ : ℝ), IsTest F W v₀ → ∀ a a' : ℝ, a₀ ≤ a → a₀ ≤ a' →
    (∃ Ψ, Tendsto (fun n : ℕ => ringAvg (n + 1) d (fun _ _ => 0) a (mass (n + 1) F)) atTop (𝓝 Ψ) ∧
      Tendsto (fun n : ℕ => ringAvg (n + 1) d (fun _ _ => 0) a' (mass (n + 1) fun x => F (g x))) atTop (𝓝 Ψ)) ∧
    (v₀ = 0 → ∃ V, Tendsto (fun n : ℕ => ringVar (n + 1) d (fun _ _ => 0) a (mass (n + 1) F)) atTop (𝓝 V) ∧
      Tendsto (fun n : ℕ => ringVar (n + 1) d (fun _ _ => 0) a' (mass (n + 1) fun x => F (g x))) atTop (𝓝 V)) := by
  obtain ⟨a₀, ha₀, H⟩ := smooth_maps d hd hd1
  refine ⟨a₀, ha₀, fun ρ w hρ hw => ?_⟩
  obtain ⟨f, h1, hf, hc, hp, hm⟩ := moebius_lift hρ hw
  obtain ⟨g, gf, fg⟩ := exists_inverse h1 hf hc hp
  exact ⟨f, g, h1, strictMono_of_hasDerivAt_pos hf hp, continuous_iff_continuousAt.2 fun x => (hf x).continuousAt, gf, fg, hm,
    H f _ g h1 hf hc hp gf fg _ _ smooth_zero.1 smooth_zero.2 (isKf_moebius hρ hw hm)⟩

end Schmid.Scale
