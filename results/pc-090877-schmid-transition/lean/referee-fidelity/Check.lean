import Schmid.Statement
/-! Referee tests (fidelity of the statement). Not part of the project. -/
open Schmid Schmid.Junction Filter Topology Real MeasureTheory ProbabilityTheory
namespace RefereeFid

-- statement printed with explicit coercions / full names
set_option pp.coercions.types true in
#print Schmid.Junction.exponent
set_option pp.coercions.types true in
#print Schmid.Junction.path
set_option pp.fullNames true in
#print Schmid.MainStatement
#print Schmid.Junction.A
#check @Schmid.main_theorem

/-- The mode index is `i+1 ∈ ℕ`, no wrap-around in `Fin K`. -/
example (L : ℝ) (K : ℕ) (i : Fin K) : freq L (i + 1) = 2 * π * ((i.val : ℝ) + 1) / L := by
  simp [freq]

/-- The weight, in the amplitudes. -/
theorem weight_eq (α g M κ : ℝ) {L : ℝ} (hL : 0 < L) {K : ℕ} (c : Config K) :
    exponent α g M κ L c = -(L / 4) * ∑ i : Fin K, A α M κ (freq L (i + 1)) * ((c.2 i).1 ^ 2 + (c.2 i).2 ^ 2)
      + g * ∫ t in (0:ℝ)..L, cos (path L c t) := by
  unfold exponent
  congr 1
  rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [norm_fourier_path hL]; field_simp

lemma int_sq (p : ℕ × Bool) : ∫ ω, Lat.x0 p ω ^ 2 ∂Lat.P0 = 1 := by
  simpa [pow_two] using Lat.x0_iid.sq p

lemma int_rho (k : ℕ) : ∫ ω, Lat.rho k ω ∂Lat.P0 = 2 := by
  have i : ∀ p, Integrable (fun ω => Lat.x0 p ω ^ 2) Lat.P0 := fun p => (Lat.sq_memLp p).integrable (by norm_num)
  unfold Lat.rho
  rw [integral_add (i _) (i _), int_sq, int_sq]; norm_num

lemma expD_free (α M κ L : ℝ) (K : ℕ) (ρ : (ℕ → Bool → ℝ) → ℝ) :
    Lat.expD α 0 M κ L Lat.x0 Lat.P0 K ρ = ∫ ω, ρ ω ∂Lat.P0 := by
  have pi0 := pi_pos
  simp only [Lat.expD, Lat.expT, zero_mul, exp_zero, mul_one, mean]
  rw [setIntegral_const]
  simp [pi0.le]; field_simp

/-- Free junction: `P_K(w) = 1/A(w)`, exactly, for every `K ≥ k`. -/
theorem free_PK {α M κ L : ℝ} (hα : 0 < α) (hM : 0 < M) (hκ : 0 ≤ κ) (hL : 0 < L) {K k : ℕ}
    (hk : 1 ≤ k) (hK : k ≤ K) : PK α 0 M κ L K k = 1 / A α M κ (freq L k) := by
  have h : Lat.JP α 0 M κ L := ⟨hα, le_rfl, hM, hκ, hL⟩
  have a := A_pos hα hM hκ (freq_pos hL hk).ne'
  rw [Lat.PK_eq h hk hK, expD_free, expD_free, int_rho, Lat.sig, sq_sqrt (by positivity)]
  simp; field_simp; norm_num

/-- Free junction: `r = 1/(1/(1+κw) + (2πM/α) w)`; `2πM/α = RC`: resistor (with series inductance) parallel to `C`. -/
theorem free_rK {α M κ L : ℝ} (hα : 0 < α) (hM : 0 < M) (hκ : 0 ≤ κ) (hL : 0 < L) {K k : ℕ}
    (hk : 1 ≤ k) (hK : k ≤ K) :
    rK α 0 M κ L K k = 1 / (1 / (1 + κ * freq L k) + 2 * π * M / α * freq L k) := by
  have w0 := freq_pos hL hk
  have pi0 := pi_pos
  rw [rK, free_PK hα hM hκ hL hk hK, A, abs_of_pos w0]
  field_simp

/-- Hence part 3 is not a triviality: at `g = 0` the main statement is false for `α > 1`. -/
theorem fails_free {α M κ : ℝ} (hα : 1 < α) (hM : 0 < M) (hκ : 0 ≤ κ) : ¬ MainStatement α 0 M κ := by
  rintro ⟨r, h1, -, h3, -⟩
  have a0 : 0 < α := by linarith
  have pi0 := pi_pos
  obtain ⟨w₀, w0, H⟩ := h3 hα (1/4) (by norm_num)
  let c := 2 * π * M / α
  have c0 : 0 < c := by positivity
  let w := min w₀ (1 / c)
  have wp : 0 < w := lt_min w0 (by positivity)
  have L0 : 0 < 2 * π / w := by positivity
  have fw : freq (2 * π / w) 1 = w := by unfold freq; push_cast; field_simp
  have b := H _ L0 1 le_rfl (by rw [fw]; exact min_le_left _ _)
  have e : r (2 * π / w) 1 = 1 / (1 / (1 + κ * w) + c * w) := by
    refine tendsto_nhds_unique (h1 _ L0 1 le_rfl) (tendsto_const_nhds.congr' ?_)
    filter_upwards [eventually_ge_atTop 1] with K hK
    rw [free_rK a0 hM hκ L0 le_rfl hK, fw]
  have cw : c * w ≤ 1 := by
    calc c * w ≤ c * (1 / c) := mul_le_mul_of_nonneg_left (min_le_right _ _) c0.le
      _ = 1 := by field_simp
  have d : 1 / (1 + κ * w) ≤ 1 := (div_le_one (by positivity)).2 (by nlinarith [mul_nonneg hκ wp.le])
  have p : 0 < 1 / (1 + κ * w) + c * w := by positivity
  have : 1 / 2 ≤ 1 / (1 / (1 + κ * w) + c * w) := one_div_le_one_div_of_le p (by linarith)
  rw [e] at b; linarith

/-- `k > K` : `P_K = 0` (the path has no such mode); harmless for `K → ∞`. -/
theorem high_mode_K0 (α g M κ L : ℝ) (hL : 0 < L) (k : ℕ) (hk : 1 ≤ k) : PK α g M κ L 0 k = 0 := by
  have : ∀ c : Config 0, Schmid.Junction.fourier L (path L c) (freq L k) = 0 := fun c => by
    have e0 : ∀ t : ℝ, Complex.exp (-(Complex.I * freq L k * t)) = Schmid.Junction.ch L (-(k:ℤ)) t := fun t => by
      unfold Schmid.Junction.ch freq; congr 1; push_cast; ring
    simp only [Schmid.Junction.fourier, path, Finset.univ_eq_empty, Finset.sum_empty, add_zero, e0]
    rw [intervalIntegral.integral_const_mul, integral_ch hL, ite_eq_right_iff.2 (by omega), mul_zero]
  simp [PK, this]


/-- The Task (P) of PROBLEM.md in the ordered limits, `n = ⌈βω/2π⌉`, given the identification of `r` with the path measure. -/
noncomputable def mu (r : ℝ → ℕ → ℝ) (β ω : ℝ) : ℝ := r β ⌈β * ω / (2 * π)⌉₊

lemma freq_ceil {β ω : ℝ} (hβ : 0 < β) (hω : 0 < ω) :
    1 ≤ ⌈β * ω / (2 * π)⌉₊ ∧ freq β ⌈β * ω / (2 * π)⌉₊ ≤ ω + 2 * π / β := by
  have pi0 := pi_pos
  refine ⟨Nat.one_le_ceil_iff.2 (by positivity), ?_⟩
  have h := (Nat.ceil_lt_add_one (a := β * ω / (2 * π)) (by positivity)).le
  unfold freq
  calc 2 * π * (⌈β * ω / (2 * π)⌉₊ : ℝ) / β ≤ 2 * π * (β * ω / (2 * π) + 1) / β := by gcongr
    _ = _ := by field_simp

theorem task_P {α g M κ : ℝ} (hα : 0 < α) (hg : 0 < g) (hM : 0 < M) (hκ : 0 ≤ κ) :
    ∃ r : ℝ → ℕ → ℝ, (∀ L > 0, ∀ k ≥ 1, Tendsto (fun K => rK α g M κ L K k) atTop (𝓝 (r L k))) ∧
      (1 < α → ∀ ε > 0, ∀ᶠ ω in 𝓝[>] (0:ℝ), ∀ᶠ β in atTop, |mu r β ω| ≤ ε) ∧
      (α < 1 → ∀ ε > 0, ∀ᶠ ω in 𝓝[>] (0:ℝ), ∀ᶠ β in atTop, |mu r β ω - 1| ≤ ε) := by
  obtain ⟨r, h1, h2, h3, h4⟩ := main_theorem α g M κ hα hg hM hκ
  have pi0 := pi_pos
  have key : ∀ w₀ > 0, ∀ᶠ ω in 𝓝[>] (0:ℝ), ∀ᶠ β in atTop, 0 < β ∧ 1 ≤ ⌈β * ω / (2 * π)⌉₊ ∧
      freq β ⌈β * ω / (2 * π)⌉₊ ≤ w₀ := by
    intro w₀ w0
    filter_upwards [Ioo_mem_nhdsGT (half_pos w0)] with ω hω
    filter_upwards [eventually_gt_atTop 0, eventually_ge_atTop (2 * π / (w₀ / 2))] with β b0 b1
    obtain ⟨c1, c2⟩ := freq_ceil b0 hω.1
    refine ⟨b0, c1, c2.trans ?_⟩
    have : 2 * π / β ≤ w₀ / 2 := by
      rw [div_le_iff₀ (by positivity)] at b1; rw [div_le_iff₀ b0]; linarith
    linarith [hω.2]
  refine ⟨r, h1, fun ha ε e0 => ?_, fun ha ε e0 => ?_⟩
  · obtain ⟨w₀, w0, H⟩ := h3 ha ε e0
    filter_upwards [key w₀ w0] with ω hω
    filter_upwards [hω] with β ⟨b0, k1, f⟩
    rw [mu, abs_of_nonneg (h2 β b0 _ k1).1]; exact H β b0 _ k1 f
  · obtain ⟨w₀, w0, H⟩ := h4 ha ε e0
    have q : 0 < min w₀ (ε / (κ + 1)) := lt_min w0 (by positivity)
    filter_upwards [key _ q] with ω hω
    filter_upwards [hω] with β ⟨b0, k1, f⟩
    have u := (h2 β b0 _ k1).2
    have l := H β b0 _ k1 (f.trans (min_le_left _ _))
    have m : κ * freq β ⌈β * ω / (2 * π)⌉₊ ≤ ε := by
      have f' := f.trans (min_le_right _ _)
      calc _ ≤ κ * (ε / (κ + 1)) := mul_le_mul_of_nonneg_left f' hκ
        _ ≤ (κ + 1) * (ε / (κ + 1)) := by gcongr; linarith
        _ = ε := by field_simp
    rw [mu, abs_le]; constructor <;> linarith

#print axioms free_rK
#print axioms fails_free
#print axioms task_P
end RefereeFid
