import Schmid.LimitMeasure

/-!
# Properties of the limit measure `P_*`

Functions of moderate growth (`Gr`) are integrable and their averages converge; the support;
`E_*[e^{iφ(v)}]` is the limit of the ring averages.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

/-- Continuous, of exponential growth in finitely many modes. -/
def Gr (h : Om → ℂ) : Prop := Continuous h ∧ ∃ (J : ℕ) (t C : ℝ), 0 ≤ t ∧ 0 ≤ C ∧ ∀ ω, ‖h ω‖ ≤ C * Real.exp (t * Gs J ω)

lemma Gs_mono {J J' : ℕ} (h : J ≤ J') (ω : Om) : Gs J ω ≤ Gs J' ω := by
  unfold Gs
  refine add_le_add le_rfl (Finset.sum_le_sum_of_subset_of_nonneg (fun k hk => ?_) fun _ _ _ => norm_nonneg _)
  rw [mem_md] at *; omega

lemma Gr.const (z : ℂ) : Gr fun _ => z := ⟨continuous_const, 0, 0, ‖z‖, le_rfl, norm_nonneg _, fun ω => by simp⟩

lemma Gr.mul {f g : Om → ℂ} (hf : Gr f) (hg : Gr g) : Gr fun ω => f ω * g ω := by
  obtain ⟨c, J, t, C, t0, C0, h⟩ := hf
  obtain ⟨c', J', t', C', t0', C0', h'⟩ := hg
  refine ⟨c.mul c', max J J', t + t', C * C', by linarith, mul_nonneg C0 C0', fun ω => ?_⟩
  rw [norm_mul, add_mul, Real.exp_add, mul_mul_mul_comm]
  have m1 := Real.exp_le_exp.2 (mul_le_mul_of_nonneg_left (Gs_mono (le_max_left J J') ω) t0)
  have m2 := Real.exp_le_exp.2 (mul_le_mul_of_nonneg_left (Gs_mono (le_max_right J J') ω) t0')
  exact mul_le_mul ((h ω).trans (mul_le_mul_of_nonneg_left m1 C0)) ((h' ω).trans (mul_le_mul_of_nonneg_left m2 C0'))
    (norm_nonneg _) (by positivity)

lemma Gr.add {f g : Om → ℂ} (hf : Gr f) (hg : Gr g) : Gr fun ω => f ω + g ω := by
  obtain ⟨c, J, t, C, t0, C0, h⟩ := hf
  obtain ⟨c', J', t', C', t0', C0', h'⟩ := hg
  refine ⟨c.add c', max J J', t + t', C + C', by linarith, add_nonneg C0 C0', fun ω => ?_⟩
  have g0 := Gs_nonneg (max J J') ω
  have m1 := Real.exp_le_exp.2 (mul_le_mul_of_nonneg_left (Gs_mono (le_max_left J J') ω) t0)
  have m2 := Real.exp_le_exp.2 (mul_le_mul_of_nonneg_left (Gs_mono (le_max_right J J') ω) t0')
  have m3 : Real.exp (t * Gs (max J J') ω) ≤ Real.exp ((t + t') * Gs (max J J') ω) := by rw [Real.exp_le_exp]; nlinarith
  have m4 : Real.exp (t' * Gs (max J J') ω) ≤ Real.exp ((t + t') * Gs (max J J') ω) := by rw [Real.exp_le_exp]; nlinarith
  rw [add_mul]
  exact (norm_add_le _ _).trans (add_le_add ((h ω).trans (mul_le_mul_of_nonneg_left (m1.trans m3) C0))
    ((h' ω).trans (mul_le_mul_of_nonneg_left (m2.trans m4) C0')))

lemma coord_le (k : ℤ) (ω : Om) : ‖ω k‖ ≤ Gs k.natAbs ω := by
  unfold Gs
  rcases eq_or_ne k 0 with h | h
  · subst h; exact le_add_of_nonneg_right (Finset.sum_nonneg fun _ _ => norm_nonneg _)
  · have := Finset.single_le_sum (f := fun k => ‖ω k‖) (fun _ _ => norm_nonneg _) (mem_md.2 ⟨h, by omega, by omega⟩ : k ∈ md k.natAbs)
    beta_reduce at this
    exact this.trans (le_add_of_nonneg_left (norm_nonneg _))

lemma Gr.coord (k : ℤ) : Gr fun ω => ω k := by
  refine ⟨by fun_prop, k.natAbs, 1, 1, zero_le_one, zero_le_one, fun ω => ?_⟩
  have := coord_le k ω
  have := Real.add_one_le_exp (1 * Gs k.natAbs ω)
  linarith

lemma Gr.pow {f : Om → ℂ} (hf : Gr f) (n : ℕ) : Gr fun ω => f ω ^ n := by
  induction n with
  | zero => simpa using Gr.const 1
  | succ n ih => simpa only [pow_succ] using ih.mul hf

lemma Gr.sum {ι : Type*} (S : Finset ι) {f : ι → Om → ℂ} (hf : ∀ i ∈ S, Gr (f i)) : Gr fun ω => ∑ i ∈ S, f i ω := by
  classical
  induction S using Finset.induction_on with
  | empty => simpa using Gr.const 0
  | insert i S hi ih =>
    simp only [Finset.sum_insert hi]
    exact (hf i (Finset.mem_insert_self _ _)).add (ih fun j hj => hf j (Finset.mem_insert_of_mem hj))

lemma ph_gr (J : ℕ) (c : ℤ → ℂ) : Gr (ph J c) := Gr.sum _ fun k _ => (Gr.const (c k)).mul (Gr.coord k)

lemma ph_le (J : ℕ) (c : ℤ → ℂ) (ω : Om) : ‖ph J c ω‖ ≤ cn J c * Gs J ω := by
  unfold ph
  refine (norm_sum_le _ _).trans ?_
  have c0 : ∀ k ∈ md J, ‖c k‖ ≤ cn J c := fun k hk =>
    Finset.single_le_sum (f := fun k => ‖c k‖) (fun _ _ => norm_nonneg _) hk
  have cn0 : 0 ≤ cn J c := Finset.sum_nonneg fun _ _ => norm_nonneg _
  calc _ ≤ ∑ k ∈ md J, cn J c * ‖ω k‖ := Finset.sum_le_sum fun k hk => by
        rw [norm_mul]; exact mul_le_mul_of_nonneg_right (c0 k hk) (norm_nonneg _)
    _ ≤ _ := by
        rw [← Finset.mul_sum]
        exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_left (norm_nonneg _)) cn0

lemma Gr.expph (J : ℕ) (c : ℤ → ℂ) (z : ℂ) : Gr fun ω => Complex.exp (z * ph J c ω) := by
  have cn0 : 0 ≤ cn J c := Finset.sum_nonneg fun _ _ => norm_nonneg _
  refine ⟨Complex.continuous_exp.comp (continuous_const.mul (ph_gr J c).1), J, ‖z‖ * cn J c, 1, by positivity, zero_le_one, fun ω => ?_⟩
  refine (Complex.norm_exp_le_exp_norm _).trans ?_
  rw [one_mul, Real.exp_le_exp, norm_mul, mul_assoc]
  exact mul_le_mul_of_nonneg_left (ph_le J c ω) (norm_nonneg _)

/-- `e^{iφ(v)}`, `v = v₀ + ∑ c_k e_k`. -/
noncomputable def ev (v₀ J : ℕ) (c : ℤ → ℂ) (ω : Om) : ℂ := ω 0 ^ v₀ * Complex.exp (Complex.I * ph J c ω)

lemma ev_gr (v₀ J : ℕ) (c : ℤ → ℂ) : Gr (ev v₀ J c) := ((Gr.coord 0).pow v₀).mul (Gr.expph J c _)

section
variable {d a : ℝ} {μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)} {l : Filter ℕ} {Q : ProbabilityMeasure Om}

lemma lim_int (h : IsLim d a μ l Q) {g : Om → ℂ} (hg : Gr g) : Integrable g (Q : Measure Om) := by
  obtain ⟨nb, _, _, P, _, ue, hl⟩ := h
  obtain ⟨c, J, t, C, t0, C0, b⟩ := hg
  exact (state_conv ue hl J t0 c b).1

lemma lim_tendsto (h : IsLim d a μ l Q) {g : Om → ℂ} (hg : Gr g) :
    Tendsto (fun n => ∫ x, g (enc (n + 4) x) ∂(μ n)) l (𝓝 (∫ ω, g ω ∂(Q : Measure Om))) := by
  obtain ⟨nb, _, _, P, hP, ue, hl⟩ := h
  obtain ⟨c, J, t, C, t0, C0, b⟩ := hg
  refine (state_conv ue hl J t0 c b).2.congr fun n => ?_
  rw [hP n, integral_map enc_cont.measurable.aemeasurable c.aestronglyMeasurable]

/-- With the exponential of a real test. -/
lemma lim_expo (h : IsLim d a μ l Q) (v₀ J : ℕ) {c : ℤ → ℂ} (hc : Rl c) {g : Om → ℂ} (hg : Gr g) :
    Tendsto (fun n => ∫ x, expo 0 (mass (n + 4) (trigF v₀ J c)) x * g (enc (n + 4) x) ∂(μ n)) l
      (𝓝 (∫ ω, ev v₀ J c ω * g ω ∂(Q : Measure Om))) := by
  refine (lim_tendsto h ((ev_gr v₀ J c).mul hg)).congr fun n => ?_
  simp only [expo_enc v₀ J hc]; rfl

/-- `Ψ(v) = E_*[e^{iφ(v)}]`. -/
lemma lim_avg (h : IsLim d a μ l Q) (v₀ J : ℕ) {c : ℤ → ℂ} (hc : Rl c) :
    Tendsto (fun n => ((ringAvg (n + 4) d (fun _ _ => 0) a (mass (n + 4) (trigF v₀ J c)) : ℝ) : ℂ)) l
      (𝓝 (∫ ω, ev v₀ J c ω ∂(Q : Measure Om))) := by
  have := lim_expo h v₀ J hc (Gr.const 1)
  simp only [mul_one] at this
  refine this.congr fun n => ?_
  exact (h.2.2.1 n).2.1 _ v₀ (by rw [mass_trig_sum]; push_cast; rfl)

lemma ae_zero (h : IsLim d a μ l Q) {g : Om → ℂ} (hg : Gr g) (hz : ∀ n x, g (enc (n + 4) x) = 0) : ∀ᵐ ω ∂(Q : Measure Om), g ω = 0 := by
  have nb := h.1
  have cg : Gr fun ω => (starRingEnd ℂ) (g ω) := by
    obtain ⟨c, J, t, C, t0, C0, b⟩ := hg
    exact ⟨Complex.continuous_conj.comp c, J, t, C, t0, C0, fun ω => by rw [Complex.norm_conj]; exact b ω⟩
  have t := lim_tendsto h (hg.mul cg)
  simp only [hz, zero_mul, integral_zero] at t
  have e := tendsto_nhds_unique t tendsto_const_nhds
  have e2 : ∀ ω, g ω * (starRingEnd ℂ) (g ω) = ((‖g ω‖ ^ 2 : ℝ) : ℂ) := fun ω => by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have i := lim_int h (hg.mul cg)
  simp only [e2] at e i
  rw [integral_complex_ofReal] at e
  have e3 : ∫ ω, ‖g ω‖ ^ 2 ∂(Q : Measure Om) = 0 := by exact_mod_cast e
  have i3 : Integrable (fun ω => ‖g ω‖ ^ 2) (Q : Measure Om) := by
    have := i.re; simpa only [RCLike.re_to_complex, Complex.ofReal_re] using this
  rw [integral_eq_zero_iff_of_nonneg (fun ω => sq_nonneg _) i3] at e3
  filter_upwards [e3] with ω hω
  have : ‖g ω‖ ^ 2 = 0 := hω
  exact norm_eq_zero.1 (pow_eq_zero_iff two_ne_zero |>.1 this)

/-- The support: `|ω 0| = 1` and `ω_{-k} = conj ω_k`. -/
theorem support (h : IsLim d a μ l Q) : ∀ᵐ ω ∂(Q : Measure Om), ‖ω 0‖ = 1 ∧ ∀ k ≠ 0, ω (-k) = (starRingEnd ℂ) (ω k) := by
  have cj : ∀ k : ℤ, Gr fun ω => (starRingEnd ℂ) (ω k) := fun k => by
    obtain ⟨c, J, t, C, t0, C0, b⟩ := Gr.coord k
    exact ⟨Complex.continuous_conj.comp c, J, t, C, t0, C0, fun ω => by rw [Complex.norm_conj]; exact b ω⟩
  have h1 := ae_zero h (((Gr.coord 0).mul (cj 0)).add (Gr.const (-1))) fun n x => by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, enc_zero]; norm_num
  have h2 : ∀ k : ℤ, ∀ᵐ ω ∂(Q : Measure Om), k ≠ 0 → ω (-k) = (starRingEnd ℂ) (ω k) := fun k => by
    by_cases hk : k = 0
    · exact Filter.Eventually.of_forall fun ω h => absurd hk h
    · filter_upwards [ae_zero h ((Gr.coord (-k)).add ((Gr.const (-1)).mul (cj k))) fun n x => by
        rw [enc_mode x (neg_ne_zero.2 hk), enc_mode x hk, modeX_conj]; ring] with ω hω _
      linear_combination hω
  filter_upwards [h1, ae_all_iff.2 h2] with ω g1 g2
  refine ⟨?_, g2⟩
  rw [Complex.mul_conj, Complex.normSq_eq_norm_sq] at g1
  have : ‖ω 0‖ ^ 2 = 1 := by
    have : (((‖ω 0‖ ^ 2 : ℝ) : ℂ)) = ((1:ℝ) : ℂ) := by push_cast at g1 ⊢; linear_combination g1
    exact_mod_cast this
  nlinarith [norm_nonneg (ω 0)]

/-- On the support, `φ(v)` is real for real tests. -/
lemma ph_real {J : ℕ} {c : ℤ → ℂ} (hc : Rl c) {ω : Om} (hω : ∀ k ≠ 0, ω (-k) = (starRingEnd ℂ) (ω k)) :
    ((ph J c ω).re : ℂ) = ph J c ω := by
  rw [← Complex.conj_eq_iff_re]
  unfold ph
  rw [map_sum, ← sum_md_neg]
  refine Finset.sum_congr rfl fun k hk => ?_
  rw [map_mul, hω k (mem_md.1 hk).1, hc k, Complex.conj_conj, Complex.conj_conj]

lemma ev_norm {v₀ J : ℕ} {c : ℤ → ℂ} (hc : Rl c) {ω : Om} (h0 : ‖ω 0‖ = 1) (hω : ∀ k ≠ 0, ω (-k) = (starRingEnd ℂ) (ω k)) :
    ‖ev v₀ J c ω‖ = 1 := by
  unfold ev
  rw [norm_mul, norm_pow, h0, one_pow, one_mul, ← ph_real hc hω, mul_comm]
  exact Complex.norm_exp_ofReal_mul_I _
end

end Schmid.Scale
