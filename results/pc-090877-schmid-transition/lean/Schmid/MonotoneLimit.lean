import Schmid.Transfer

/-!
# Lemma 9.3: `P(w)` is nonincreasing in `|w|` (item M3), and existence of the ultraviolet limit

No hypothesis on convergence is needed: the limit `K → ∞` of the literal `P_K` is proved to exist
(`tendsto_PK`), and the time-lattice model, which is reflection positive and hence monotone
(`lattice_antitone`), is proved to have the same limit.

* `tendsto_PK` : `P_K(w_k)` converges for every `k ≥ 1`, the limit is `≥ 0` and nonincreasing in `k`.
* `lemma_9_3` : any function `P` that is the pointwise limit of `P_K` is nonincreasing on `k ≥ 1`.
* `tendsto_rK` : part 1 of `MainStatement`, with `r ≥ 0` and `r(w_m) ≤ (m/k) r(w_k)` for `m ≥ k`.
-/

namespace Schmid.Lat

open MeasureTheory ProbabilityTheory Finset Real Junction Filter Topology

variable {α g M κ L : ℝ}

lemma rho_meas (k : ℕ) : Measurable (rho k) :=
  ((x0_iid.meas _).pow_const 2).add ((x0_iid.meas _).pow_const 2)
lemma rho_nonneg (k : ℕ) (ω : ℕ → Bool → ℝ) : 0 ≤ rho k ω := by unfold rho; positivity

lemma sq_memLp (p : ℕ × Bool) : MemLp (fun ω => x0 p ω ^ 2) 2 P0 := by
  have h4 := x0_iid.memLp p (p := 4) (by norm_num)
  have : ENNReal.HolderTriple 4 4 2 := ⟨by
    rw [← two_mul, show (4 : ENNReal) = 2 * 2 by norm_num,
      ENNReal.mul_inv (Or.inl (by norm_num)) (Or.inl (by norm_num)), ← mul_assoc,
      ENNReal.mul_inv_cancel (by norm_num) (by norm_num), one_mul]⟩
  have := h4.mul (r := 2) h4
  refine this.ae_eq (Eventually.of_forall fun ω => ?_)
  simp [sq]

lemma rho_memLp (k : ℕ) : MemLp (rho k) 2 P0 := (sq_memLp _).add (sq_memLp _)

/-- The lattice expectation of the mode `k` converges to the limit of the mode model. -/
lemma expL_lim (h : JP α g M κ L) {k : ℕ} (hk : 1 ≤ k) {l : ℝ}
    (hl : Tendsto (fun K => expD α g M κ L x0 P0 K (rho k)) atTop (𝓝 l)) :
    Tendsto (fun m => expL α g M κ L x0 P0 m (rho k)) atTop (𝓝 l) := by
  have b : ∀ᶠ m in atTop, |expL α g M κ L x0 P0 m (rho k) - expD α g M κ L x0 P0 (m + 1) (rho k)| ≤
      exp (g * L) * (∫ ω, rho k ω ∂P0) * qz α M κ L m + kst g L P0 (rho k) * √(dL α M κ L m) := by
    filter_upwards [eventually_ge_atTop k] with m hm
    have mem : ∀ b, (k, b) ∈ rest m := fun b => by
      simp only [rest, modes, mem_erase, mem_product, mem_range, mem_univ, and_true]
      refine ⟨fun hh => ?_, by omega⟩
      have := congrArg Prod.fst hh
      simp only at this
      omega
    exact lattice_sub h x0_iid m (r := fun u => u ⟨_, mem false⟩ ^ 2 + u ⟨_, mem true⟩ ^ 2)
      (by fun_prop) (fun u => by positivity) rfl (rho_memLp k)
  have z : Tendsto (fun m => exp (g * L) * (∫ ω, rho k ω ∂P0) * qz α M κ L m +
      kst g L P0 (rho k) * √(dL α M κ L m)) atTop (𝓝 0) := by
    have a1 := (qz_lim h).const_mul (exp (g * L) * (∫ ω, rho k ω ∂P0))
    have a2 := ((continuous_sqrt.tendsto 0).comp (dL_lim h)).const_mul (kst g L P0 (rho k))
    have := a1.add a2
    rw [sqrt_zero, mul_zero, mul_zero, add_zero] at this
    exact this
  have d := squeeze_zero_norm' (b.mono fun m hm => by rw [Real.norm_eq_abs]; exact hm) z
  have := d.add (hl.comp (tendsto_add_atTop_nat 1))
  rw [zero_add] at this
  refine this.congr fun m => ?_
  simp [Function.comp]

/-- Lattice monotonicity in terms of `expL`. -/
lemma expL_antitone (h : JP α g M κ L) {k m : ℕ} (hk : 1 ≤ k) (hm : k + 1 < m + 1) :
    tau (m + 1) α M κ L (eps m) (k + 1) ^ 2 * expL α g M κ L x0 P0 m (rho (k + 1)) ≤
      tau (m + 1) α M κ L (eps m) k ^ 2 * expL α g M κ L x0 P0 m (rho k) := by
  have hL := h.hL; have hg := h.hg
  exact lattice_antitone (n := m + 1) x0_iid h.hα.le h.hM.le h.hκ h.hL (eps_pos m)
    (h := g * (L / (2 * ((m + 1 : ℕ) : ℝ)))) (by positivity) hk hm

lemma expD_nonneg (K : ℕ) {ρ : (ℕ → Bool → ℝ) → ℝ} (hρ : ∀ ω, 0 ≤ ρ ω) :
    0 ≤ expD α g M κ L x0 P0 K ρ := by
  have := pi_pos
  exact mul_nonneg (by positivity) (integral_nonneg fun θ =>
    integral_nonneg fun ω => mul_nonneg (hρ ω) (exp_pos _).le)

/-- The normalisation stays away from zero. -/
lemma expD_one_ge (h : JP α g M κ L) (K : ℕ) :
    exp (-(g * L)) ≤ expD α g M κ L x0 P0 K (fun _ => 1) := by
  have pi0 := pi_pos
  have ρi : Integrable (fun _ : ℕ → Bool → ℝ => (1:ℝ)) P0 := integrable_const _
  have lb : ∀ θ, exp (-(g * L)) ≤ expT g L (modes K) (cC α M κ L K) x0 P0 (fun _ => 1) θ := by
    intro θ
    have i := weighted_integrable (S := modes K) x0_iid h.hL h.hg (cC_meas (α := α) (M := M) (κ := κ) (L := L) K) ρi θ
    have := integral_mono (μ := P0) (integrable_const (exp (-(g * L)))) i fun ω => by
      beta_reduce
      rw [one_mul]
      refine exp_le_exp.2 ?_
      have a := (abs_le.1 (cosInt_le (S := modes K) (ξ := x0) h.hL
        (cC_meas (α := α) (M := M) (κ := κ) (L := L) K) θ ω)).1
      have := mul_le_mul_of_nonneg_left a h.hg
      linarith
    simpa [expT] using this
  have m1 := expT_meas (g := g) (S := modes K) x0_iid h.hL (cC_meas (α := α) (M := M) (κ := κ) (L := L) K)
    (measurable_const (a := (1:ℝ)))
  have i1 : IntegrableOn (expT g L (modes K) (cC α M κ L K) x0 P0 fun _ => 1) (Set.Icc 0 (2 * π)) :=
    Integrable.of_bound m1.aestronglyMeasurable _ (Eventually.of_forall
      (expT_abs x0_iid h.hL h.hg (cC_meas K) (fun _ => zero_le_one) ρi))
  have := setIntegral_mono (μ := volume) (s := Set.Icc 0 (2 * π))
    (integrableOn_const (by rw [Real.volume_Icc]; exact ENNReal.ofReal_ne_top)) i1 lb
  have e : ∫ _ in Set.Icc 0 (2 * π), exp (-(g * L)) = 2 * π * exp (-(g * L)) := by simp [pi0.le]
  rw [e] at this
  rw [expD, mean]
  calc _ = (2 * π)⁻¹ * (2 * π * exp (-(g * L))) := by field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left this (by positivity)

/-- **Existence and monotonicity of the ultraviolet limit** of the literal `P_K(w_k)`. -/
theorem tendsto_PK (hα : 0 < α) (hg : 0 ≤ g) (hM : 0 < M) (hκ : 0 ≤ κ) (hL : 0 < L) :
    ∃ P : ℕ → ℝ, (∀ k ≥ 1, Tendsto (fun K => PK α g M κ L K k) atTop (𝓝 (P k))) ∧
      (∀ k ≥ 1, 0 ≤ P k) ∧ ∀ k ≥ 1, P (k + 1) ≤ P k := by
  have h : JP α g M κ L := ⟨hα, hg, hM, hκ, hL⟩
  have ex : ∀ k, ∃ l, Tendsto (fun K => expD α g M κ L x0 P0 K (rho k)) atTop (𝓝 l) := fun k =>
    exists_limit h x0_iid (rho_meas k) (rho_nonneg k) (rho_memLp k)
  choose l hl using ex
  obtain ⟨l1, hl1⟩ := exists_limit h x0_iid (ρ := fun _ => (1:ℝ)) measurable_const
    (fun _ => zero_le_one) (memLp_const 1)
  have l1p : 0 < l1 := (exp_pos _).trans_le (ge_of_tendsto' hl1 (expD_one_ge h))
  have l0 : ∀ k, 0 ≤ l k := fun k => ge_of_tendsto' (hl k) fun K => expD_nonneg K (rho_nonneg k)
  have mono : ∀ k ≥ 1, sig α M κ L (k + 1) ^ 2 * l (k + 1) ≤ sig α M κ L k ^ 2 * l k := by
    intro k hk
    have a := ((tau_lim h (k := k + 1) (by omega)).pow 2).mul (expL_lim h (by omega) (hl (k + 1)))
    have b := ((tau_lim h hk).pow 2).mul (expL_lim h hk (hl k))
    refine le_of_tendsto_of_tendsto a b ?_
    filter_upwards [eventually_gt_atTop k] with m hm
    exact expL_antitone h hk (by omega)
  refine ⟨fun k => L / 4 * sig α M κ L k ^ 2 * l k / l1, fun k hk => ?_, fun k _ => ?_, fun k hk => ?_⟩
  · have := ((hl k).const_mul (L / 4 * sig α M κ L k ^ 2)).div hl1 l1p.ne'
    refine this.congr' ?_
    filter_upwards [eventually_ge_atTop k] with K hK
    exact (PK_eq h hk hK).symm
  · have := l0 k; positivity
  · beta_reduce
    rw [mul_assoc, mul_assoc]
    exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left (mono k hk) (by positivity)) l1p.le

/-- **Lemma 9.3.**  The ultraviolet limit `P(w_k)` of `P_K(w_k)` does not increase in `k ≥ 1`. -/
theorem lemma_9_3 (hα : 0 < α) (hg : 0 ≤ g) (hM : 0 < M) (hκ : 0 ≤ κ) (hL : 0 < L) {P : ℕ → ℝ}
    (hP : ∀ k ≥ 1, Tendsto (fun K => PK α g M κ L K k) atTop (𝓝 (P k))) :
    AntitoneOn P (Set.Ici 1) := by
  obtain ⟨P', h1, -, h3⟩ := tendsto_PK hα hg hM hκ hL
  have e : ∀ k ≥ 1, P k = P' k := fun k hk => tendsto_nhds_unique (hP k hk) (h1 k hk)
  intro k hk m _ hkm
  induction m, hkm using Nat.le_induction with
  | base => exact le_rfl
  | succ m hkm ih =>
    have hm : 1 ≤ m := le_trans hk hkm
    refine le_trans ?_ (ih hm)
    rw [e _ hm, e _ (by omega)]; exact h3 m hm

/-- Part 1 of `MainStatement`, with nonnegativity and the consequence of Lemma 9.3 used in the proof
of Theorem 9.5, step 5. -/
theorem tendsto_rK (hα : 0 < α) (hg : 0 ≤ g) (hM : 0 < M) (hκ : 0 ≤ κ) :
    ∃ r : ℝ → ℕ → ℝ,
      (∀ L > 0, ∀ k ≥ 1, Tendsto (fun K => rK α g M κ L K k) atTop (𝓝 (r L k))) ∧
      (∀ L > 0, ∀ k ≥ 1, 0 ≤ r L k) ∧
      (∀ L > 0, ∀ k ≥ 1, ∀ m ≥ k, r L m ≤ (m : ℝ) / k * r L k) := by
  choose! P h1 h2 _ using fun (L : ℝ) (hL : 0 < L) => tendsto_PK (α := α) (g := g) (M := M) (κ := κ)
    hα hg hM hκ hL
  refine ⟨fun L k => α / (2 * π) * |freq L k| * P L k, fun L hL k hk => ?_, fun L hL k hk => ?_,
    fun L hL k hk m hm => ?_⟩
  · exact (h1 L hL k hk).const_mul _
  · have := h2 L hL k hk; have := pi_pos; positivity
  · have a := lemma_9_3 hα hg hM hκ hL (h1 L hL) (Set.mem_Ici.2 hk) (Set.mem_Ici.2 (le_trans hk hm)) hm
    have pi0 := pi_pos
    have hk' : (0:ℝ) < k := by exact_mod_cast hk
    have f : |freq L m| = (m : ℝ) / k * |freq L k| := by
      rw [← abs_of_nonneg (by positivity : (0:ℝ) ≤ (m : ℝ) / k), ← abs_mul]
      congr 1; unfold freq; field_simp
    beta_reduce
    rw [f]
    calc _ ≤ α / (2 * π) * ((m : ℝ) / k * |freq L k|) * P L k :=
          mul_le_mul_of_nonneg_left a (by positivity)
      _ = _ := by ring

end Schmid.Lat
