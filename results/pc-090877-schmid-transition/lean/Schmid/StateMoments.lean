import Schmid.StateProps

/-!
# Second moments of the modes: `E_* |φ_k|² ≤ d / |k|`
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

section ring
variable {N : ℕ} [NeZero N]

lemma path_var_le {d : ℝ} (hd : 0 ≤ d) {a : ℝ} (ha : 0 < a) {μ : Measure (ZMod N → ℝ)} (h : IsPath (rB N d) a μ)
    {b : ZMod N → ℝ} (hb : ∑ i, b i = 0) : ∫ x, (∑ i, b i * x i) ^ 2 ∂μ ≤ rB N d b b := by
  obtain ⟨-, e⟩ := second_diag (rB_symm d) (rB_nonneg hd) ha h 0 (n := 0) (by simp) hb
  have gp := gas_pos (rB_nonneg (N := N) hd) (push id) (fun (_ : ZMod N) m => (villain_pos a m).le) (fun _ => villain_pos a 0)
    (summable_prod_sites (S := ZMod N) (f := fun _ => villain a) (fun _ m => (villain_pos a m).le) fun _ => villain_summable ha)
  have z := avg_zero (rB_nonneg (N := N) hd) (push id) (fun _ m => (villain_pos a m).le) (fun _ => villain_pos a 0)
      (fun _ => villain_even a) (fun _ => villain_summable ha)
  have e0 : ∀ x : ZMod N → ℝ, expo 0 0 x = 1 := fun x => by unfold expo; simp
  simp only [e0, one_mul] at e
  rw [integral_complex_ofReal, z, mul_one] at e
  have e' := Complex.ofReal_injective e
  rw [e']
  have : 0 ≤ (∑' q, wgt (rB N d) a 0 q * (rB N d b (push id q + 0)) ^ 2) / gas (neut (ZMod N)) (rB N d) (push id) (fun _ => villain a) 0 :=
    div_nonneg (tsum_nonneg fun q => mul_nonneg (wgt_nonneg _ _ _) (sq_nonneg _)) gp.le
  linarith

/-- On the ring: `⟨|X(e_k)|²⟩ ≤ 2d Ĉ_N(k) N |κ_k|²`. -/
lemma mode_sq_le {d : ℝ} (hd : 0 ≤ d) {a : ℝ} (ha : 0 < a) {μ : Measure (ZMod N → ℝ)} (h : IsPath (rB N d) a μ)
    {k : ℤ} (hk : ¬ (N:ℤ) ∣ k) : ∫ x, ‖modeX N k x‖ ^ 2 ∂μ ≤ 2 * d * Ch N k * (N * ‖kap N k‖ ^ 2) := by
  obtain ⟨s1, s2⟩ := sum_re_im (sum_wv hk)
  have e : ∀ x, ‖modeX N k x‖ ^ 2 = (∑ i, (wv N k i).re * x i) ^ 2 + (∑ i, (wv N k i).im * x i) ^ 2 := fun x => by
    rw [modeX_split, ← Complex.normSq_eq_norm_sq, Complex.normSq_add_mul_I]
  simp only [e]
  rw [integral_add (path_sq h s1) (path_sq h s2)]
  refine (add_le_add (path_var_le hd ha h s1) (path_var_le hd ha h s2)).trans (le_of_eq ?_)
  have b1 := BC_eigen d k (kap N k) fun i => (wv N k i).re
  have b2 := BC_eigen d k (kap N k) fun i => (wv N k i).im
  have u : Um N k (fun i => (wv N k i).re) - Complex.I * Um N k (fun i => (wv N k i).im) = N * (starRingEnd ℂ) (kap N k) := by
    unfold Um
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    have : ∀ i : ZMod N, ((wv N k i).re : ℂ) * e1 k ((i.val : ℝ) / N) - Complex.I * (((wv N k i).im : ℂ) * e1 k ((i.val : ℝ) / N)) =
        (starRingEnd ℂ) (kap N k) := fun i => by
      have c : (starRingEnd ℂ) (wv N k i) = (wv N k i).re - Complex.I * (wv N k i).im := by
        apply Complex.ext <;> simp
      have n : e1 k ((i.val : ℝ) / N) * (starRingEnd ℂ) (e1 k ((i.val : ℝ) / N)) = 1 := by
        rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, norm_e1]; norm_num
      have c2 : (starRingEnd ℂ) (wv N k i) = (starRingEnd ℂ) (kap N k) * (starRingEnd ℂ) (e1 k ((i.val : ℝ) / N)) := by
        unfold wv; rw [map_mul]
      rw [c] at c2
      linear_combination e1 k ((i.val : ℝ) / N) * c2 + (starRingEnd ℂ) (kap N k) * n
    rw [Finset.sum_congr rfl fun i _ => this i]; simp
  have k2 : kap N k * (starRingEnd ℂ) (kap N k) = ((‖kap N k‖ ^ 2 : ℝ) : ℂ) := by rw [Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have t : BC (rB N d) (fun i => kap N k * e1 k ((i.val : ℝ) / N)) (fun i => (wv N k i).re) -
      Complex.I * BC (rB N d) (fun i => kap N k * e1 k ((i.val : ℝ) / N)) (fun i => (wv N k i).im) =
      ((2 * d * Ch N k * (N * ‖kap N k‖ ^ 2) : ℝ) : ℂ) := by
    rw [b1, b2]; push_cast at k2 ⊢
    linear_combination (2 * d * Ch N k * kap N k) * u + (2 * d * Ch N k * N) * k2
  have t' := congrArg Complex.re t
  rw [Complex.ofReal_re] at t'
  rw [← t']
  change rB N d (fun i => (wv N k i).re) (fun i => (wv N k i).re) + rB N d (fun i => (wv N k i).im) (fun i => (wv N k i).im) =
    (BC (rB N d) (wv N k) (fun i => (wv N k i).re) - Complex.I * BC (rB N d) (wv N k) (fun i => (wv N k i).im)).re
  unfold BC; simp
end ring

lemma Gr.conj {f : Om → ℂ} (hf : Gr f) : Gr fun ω => (starRingEnd ℂ) (f ω) := by
  obtain ⟨c, J, t, C, t0, C0, b⟩ := hf
  exact ⟨Complex.continuous_conj.comp c, J, t, C, t0, C0, fun ω => by rw [Complex.norm_conj]; exact b ω⟩

variable {d a : ℝ} {μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)} {l : Filter ℕ} {Q : ProbabilityMeasure Om}

/-- **Second moments** of `P_*`. -/
theorem state_second (h : IsLim d a μ l Q) (hd : 0 ≤ d) (ha : 0 < a) {k : ℤ} (hk : k ≠ 0) :
    Integrable (fun ω : Om => ‖ω k‖ ^ 2) (Q : Measure Om) ∧ ∫ ω, ‖ω k‖ ^ 2 ∂(Q : Measure Om) ≤ d / |(k:ℝ)| := by
  have g : Gr fun ω => ω k * (starRingEnd ℂ) (ω k) := (Gr.coord k).mul (Gr.coord k).conj
  have e : ∀ z : ℂ, z * (starRingEnd ℂ) z = ((‖z‖ ^ 2 : ℝ) : ℂ) := fun z => by rw [Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have i := lim_int h g
  have t := lim_tendsto h g
  simp only [e] at i t
  refine ⟨i.re.congr (Eventually.of_forall fun ω => Complex.ofReal_re _), ?_⟩
  rw [integral_complex_ofReal] at t
  have t1 : Tendsto (fun n => ∫ x, ‖enc (n + 4) x k‖ ^ 2 ∂(μ n)) l (𝓝 (∫ ω, ‖ω k‖ ^ 2 ∂(Q : Measure Om))) := by
    have := (Complex.continuous_re.tendsto _).comp t
    rw [Complex.ofReal_re] at this
    refine this.congr fun n => ?_
    rw [Function.comp_apply, integral_complex_ofReal, Complex.ofReal_re]
  have nb := h.1
  have k0 : (0:ℝ) < |(k:ℝ)| := abs_pos.2 (by exact_mod_cast hk)
  have b : Tendsto (fun n : ℕ => 2 * d * (Ch (n + 1) k / ((n + 1 : ℕ) : ℝ)) * ‖((n + 1 : ℕ) : ℂ) * kap (n + 1) k‖ ^ 2) atTop (𝓝 (d / |(k:ℝ)|)) := by
    have := ((Ch_tendsto hk).const_mul (2 * d)).mul ((kap_tendsto hk).norm.pow 2)
    refine this.trans (le_of_eq ?_)
    congr 1; rw [norm_one]; field_simp
  have b' := (b.comp (tendsto_add_atTop_nat 3)).mono_left h.2.1
  refine le_of_tendsto_of_tendsto t1 b' ?_
  have big : ∀ᶠ n : ℕ in l, k.natAbs < n + 4 := h.2.1 (by filter_upwards [eventually_ge_atTop k.natAbs] with n hn; omega)
  filter_upwards [big] with n hn
  have nd : ¬ ((n + 4 : ℕ) : ℤ) ∣ k := fun hd => by
    have := Int.natAbs_dvd_natAbs.2 hd
    exact absurd (Nat.le_of_dvd (Int.natAbs_pos.2 hk) this) (by rw [Int.natAbs_natCast]; omega)
  have m := mode_sq_le hd ha (h.2.2.1 n) nd
  have en : ∀ x, enc (n + 4) x k = modeX (n + 4) k x := fun x => by unfold enc; rw [ite_eq_right hk]
  simp only [en]
  refine m.trans (le_of_eq ?_)
  have n0 : ((n + 4 : ℕ) : ℝ) ≠ 0 := by positivity
  change _ = 2 * d * (Ch (n + 4) k / ((n + 4 : ℕ) : ℝ)) * ‖((n + 4 : ℕ) : ℂ) * kap (n + 4) k‖ ^ 2
  rw [norm_mul, Complex.norm_natCast]; field_simp

end Schmid.Scale
