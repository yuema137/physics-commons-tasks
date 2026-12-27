import Schmid.EnergyLaw
import Schmid.EnergyDef

/-!
# Lemma 8.1: a path of the limit state is constant or has infinite energy

Let `h = e^{-E}` (`0` if `E = ∞`) and let `T_r` be the action of the Moebius map with parameter `r`.  The rows of the matrix
of `T_r` are orthonormal for the Dirichlet form (`bc_orth`), so `E ∘ T_r ≤ E` (`energy_contract`), and `(T_r ω)_m → 0` for
`r → 1` if `E(ω) < ∞` (`Xm_tendsto`).  By invariance of the laws
`⟨u_m h⟩ = ⟨(u_m ∘ T_r)(h ∘ T_r)⟩ ≤ ⟨(u_m ∘ T_r) h⟩ + ⟨h ∘ T_r - h⟩ = ⟨(u_m ∘ T_r) h⟩ → 0`, `u_m = min(|ω m|, 1)`.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

/-- `E ∘ T_r ≤ E`: Bessel's inequality. -/
theorem energy_contract {r : ℝ} (r0 : 0 ≤ r) (r1 : r < 1) {ω : Om}
    (hx : ∀ m : ℕ, Summable fun k : ℕ => |(k:ℝ) / m * bc r m k| * ‖ω (k:ℤ)‖)
    {E : ℝ} (hE : HasSum (fun k : ℕ => (k:ℝ) * ‖ω (k:ℤ)‖ ^ 2) E) (J : ℕ) :
    ∑ j ∈ range J, ((j + 1 : ℕ) : ℝ) * ‖Xm r ω (j + 1)‖ ^ 2 ≤ E := by
  obtain ⟨X, hX⟩ : ∃ X : ℕ → ℂ, X = fun j => Xm r ω (j + 1) := ⟨_, rfl⟩
  obtain ⟨S, hS⟩ : ∃ S, S = ∑ j ∈ range J, ((j + 1 : ℕ) : ℝ) * ‖X j‖ ^ 2 := ⟨_, rfl⟩
  obtain ⟨w, hw⟩ : ∃ w : ℕ → ℂ, w = fun k => ∑ j ∈ range J, (bc r (j + 1) k : ℂ) * X j := ⟨_, rfl⟩
  have sq : ∀ z : ℂ, (starRingEnd ℂ) z * z = ((‖z‖ ^ 2 : ℝ) : ℂ) := fun z => by rw [mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have cw : ∀ k, (starRingEnd ℂ) (w k) = ∑ j ∈ range J, (bc r (j + 1) k : ℂ) * (starRingEnd ℂ) (X j) := fun k => by
    rw [hw]; simp [map_sum]
  have A : HasSum (fun k : ℕ => (k:ℂ) * ((starRingEnd ℂ) (w k) * ω (k:ℤ))) (S : ℂ) := by
    have h := hasSum_sum fun j (_ : j ∈ range J) => (Xm_hasSum (hx (j + 1))).mul_left (((j + 1 : ℕ) : ℂ) * (starRingEnd ℂ) (X j))
    have e : ∑ j ∈ range J, ((j + 1 : ℕ) : ℂ) * (starRingEnd ℂ) (X j) * Xm r ω (j + 1) = (S : ℂ) := by
      rw [hS]; push_cast
      refine Finset.sum_congr rfl fun j _ => ?_
      have := sq (X j); rw [show Xm r ω (j + 1) = X j by rw [hX]]; push_cast at this; rw [mul_assoc, this]
    rw [e] at h
    refine h.congr_fun fun k => ?_
    rw [cw, Finset.sum_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    have : ((j + 1 : ℕ) : ℂ) ≠ 0 := by exact_mod_cast Nat.succ_ne_zero j
    push_cast at this ⊢; field_simp
  have B : HasSum (fun k : ℕ => (k:ℂ) * ((starRingEnd ℂ) (w k) * w k)) (S : ℂ) := by
    have h := hasSum_sum fun i (_ : i ∈ range J) => hasSum_sum fun j (_ : j ∈ range J) =>
      (Complex.hasSum_ofReal.2 (bc_orth r0 r1 (i + 1) (j + 1))).mul_left ((starRingEnd ℂ) (X i) * X j)
    have e : ∑ i ∈ range J, ∑ j ∈ range J, (starRingEnd ℂ) (X i) * X j * ((if i + 1 = j + 1 then ((i + 1 : ℕ) : ℝ) else 0 : ℝ) : ℂ) = (S : ℂ) := by
      rw [hS]; push_cast
      refine Finset.sum_congr rfl fun i hi => ?_
      rw [Finset.sum_eq_single i (fun j _ hj => by rw [ite_eq_right (by omega)]; simp) (fun h => absurd hi h)]
      have := sq (X i); push_cast at this; rw [ite_eq_left rfl, this]; push_cast; ring
    rw [e] at h
    refine h.congr_fun fun k => ?_
    beta_reduce
    rw [cw, hw, Finset.sum_mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun j _ => ?_
    push_cast; ring
  have A' := Complex.hasSum_re A
  have B' := Complex.hasSum_re B
  rw [Complex.ofReal_re] at A' B'
  have T := (hE.sub (A'.mul_left 2)).add B'
  suffices pt : ∀ k : ℕ, 0 ≤ (k:ℝ) * ‖ω (k:ℤ)‖ ^ 2 - 2 * ((k:ℂ) * ((starRingEnd ℂ) (w k) * ω (k:ℤ))).re + ((k:ℂ) * ((starRingEnd ℂ) (w k) * w k)).re by
    have nn : 0 ≤ E - 2 * S + S := hasSum_mono hasSum_zero T pt
    have e : ∑ j ∈ range J, ((j + 1 : ℕ) : ℝ) * ‖Xm r ω (j + 1)‖ ^ 2 = S := by rw [hS, hX]
    rw [e]; linarith
  · intro k
    have e : ∀ z : ℂ, (((k:ℕ):ℂ) * z).re = k * z.re := fun z => by rw [← Complex.ofReal_natCast, Complex.re_ofReal_mul]
    rw [e, e]
    generalize w k = p
    generalize ω (k:ℤ) = y
    have h1 : ‖y‖ ^ 2 - 2 * ((starRingEnd ℂ) p * y).re + ((starRingEnd ℂ) p * p).re = ‖y - p‖ ^ 2 := by
      rw [sq p, Complex.ofReal_re, ← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq,
        Complex.normSq_apply, Complex.normSq_apply, Complex.normSq_apply]
      simp; ring
    have := mul_nonneg (Nat.cast_nonneg (α := ℝ) k) (sq_nonneg ‖y - p‖)
    rw [← h1] at this; linarith

/-- On paths of finite energy the transformed modes tend to zero. -/
theorem Xm_tendsto {ω : Om} (hE : Summable fun k : ℕ => (k:ℝ) * ‖ω (k:ℤ)‖ ^ 2) {ρ : ℕ → ℝ} (ρ0 : ∀ n, 0 ≤ ρ n) (ρ1 : ∀ n, ρ n < 1)
    (hρ : Tendsto ρ atTop (𝓝 1)) (hx : ∀ n (m : ℕ), Summable fun k : ℕ => |(k:ℝ) / m * bc (ρ n) m k| * ‖ω (k:ℤ)‖) (m : ℕ) (hm : 1 ≤ m) :
    Tendsto (fun n => Xm (ρ n) ω m) atTop (𝓝 0) := by
  have m0 : (1:ℝ) ≤ m := by exact_mod_cast hm
  rw [Metric.tendsto_atTop]
  intro ε hε
  obtain ⟨δ, hδ⟩ : ∃ δ, δ = ε / 2 := ⟨_, rfl⟩
  have δ0 : 0 < δ := by rw [hδ]; positivity
  have tail := tendsto_sum_nat_add fun k : ℕ => (k:ℝ) * ‖ω (k:ℤ)‖ ^ 2
  obtain ⟨K, hK⟩ := ((tendsto_order.1 tail).2 (δ ^ 2) (by positivity)).exists
  have head : Tendsto (fun n => ∑ k ∈ range K, (((k:ℝ) / m * bc (ρ n) m k : ℝ) : ℂ) * ω (k:ℤ)) atTop (𝓝 0) := by
    have : Tendsto (fun n => ∑ k ∈ range K, (((k:ℝ) / m * bc (ρ n) m k : ℝ) : ℂ) * ω (k:ℤ)) atTop
        (𝓝 (∑ k ∈ range K, (((k:ℝ) / m * bc 1 m k : ℝ) : ℂ) * ω (k:ℤ))) := by
      refine tendsto_finsetSum _ fun k _ => ?_
      have := (((bc_limit m k).1.tendsto 1).comp hρ).const_mul ((k:ℝ) / m)
      exact ((Complex.continuous_ofReal.tendsto _).comp this).mul_const _
    have z : ∑ k ∈ range K, (((k:ℝ) / m * bc 1 m k : ℝ) : ℂ) * ω (k:ℤ) = 0 := by
      refine Finset.sum_eq_zero fun k _ => ?_
      rw [(bc_limit m k).2]; split_ifs with h
      · subst h; simp
      · simp
    rwa [z] at this
  obtain ⟨n₀, hn₀⟩ := (Metric.tendsto_atTop.1 head) δ δ0
  refine ⟨n₀, fun n hn => ?_⟩
  have h1 := hn₀ n hn
  rw [dist_zero_right] at h1 ⊢
  have s := (hasSum_nat_add_iff' K).2 (Xm_hasSum (hx n m))
  have o := bc_orth (ρ0 n) (ρ1 n) m m
  rw [ite_eq_left rfl] at o
  have os := (summable_nat_add_iff K).2 o.summable
  have Es := (summable_nat_add_iff K).2 hE
  have ob : ∑' k : ℕ, ((k + K : ℕ) : ℝ) * (bc (ρ n) m (k + K) * bc (ρ n) m (k + K)) ≤ m := by
    have := o.summable.sum_add_tsum_nat_add K
    rw [o.tsum_eq] at this
    have p := Finset.sum_nonneg fun k (_ : k ∈ range K) => mul_nonneg (Nat.cast_nonneg (α := ℝ) k) (mul_self_nonneg (bc (ρ n) m k))
    linarith
  have t2 : ‖Xm (ρ n) ω m - ∑ k ∈ range K, (((k:ℝ) / m * bc (ρ n) m k : ℝ) : ℂ) * ω (k:ℤ)‖ ≤
      δ / (2 * m) * ∑' k : ℕ, ((k + K : ℕ) : ℝ) * (bc (ρ n) m (k + K) * bc (ρ n) m (k + K)) +
        1 / (2 * δ * m) * ∑' k : ℕ, ((k + K : ℕ) : ℝ) * ‖ω ((k + K : ℕ) : ℤ)‖ ^ 2 := by
    rw [← s.tsum_eq]
    refine tsum_of_norm_bounded ((os.hasSum.mul_left _).add (Es.hasSum.mul_left _)) fun k => ?_
    have c0 : (0:ℝ) ≤ ((k + K : ℕ) : ℝ) := Nat.cast_nonneg _
    have mp : (0:ℝ) < m := by linarith
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_mul, abs_of_nonneg (div_nonneg c0 mp.le)]
    have e : ∀ c b y : ℝ, δ / (2 * m) * (c * (b * b)) + 1 / (2 * δ * m) * (c * y ^ 2) - c / m * |b| * y = c / (2 * δ * m) * (δ * |b| - y) ^ 2 := fun c b y => by
      rw [← abs_mul_abs_self b]; field_simp; ring
    have := e ((k + K : ℕ) : ℝ) (bc (ρ n) m (k + K)) ‖ω ((k + K : ℕ) : ℤ)‖
    have p : 0 ≤ ((k + K : ℕ) : ℝ) / (2 * δ * m) * (δ * |bc (ρ n) m (k + K)| - ‖ω ((k + K : ℕ) : ℤ)‖) ^ 2 := by positivity
    rw [← this] at p; linarith
  have b1 : δ / (2 * m) * ∑' k : ℕ, ((k + K : ℕ) : ℝ) * (bc (ρ n) m (k + K) * bc (ρ n) m (k + K)) ≤ δ / 2 := by
    refine (mul_le_mul_of_nonneg_left ob (by positivity)).trans (le_of_eq ?_); field_simp
  have b2 : 1 / (2 * δ * m) * ∑' k : ℕ, ((k + K : ℕ) : ℝ) * ‖ω ((k + K : ℕ) : ℤ)‖ ^ 2 ≤ δ / 2 := by
    refine (mul_le_mul_of_nonneg_left hK.le (by positivity)).trans ?_
    rw [one_div, inv_mul_le_iff₀ (by positivity)]
    nlinarith [mul_nonneg (sq_nonneg δ) (sub_nonneg.2 m0)]
  have := norm_le_norm_sub_add (Xm (ρ n) ω m) (∑ k ∈ range K, (((k:ℝ) / m * bc (ρ n) m k : ℝ) : ℂ) * ω (k:ℤ))
  rw [hδ] at *; linarith

/-- `e^{-E}`, zero for infinite energy. -/
noncomputable def Eh (v : ℕ → ℂ) : ℝ :=
  open Classical in
  if Summable fun j : ℕ => ((j + 1 : ℕ) : ℝ) * ‖v (j + 1)‖ ^ 2 then Real.exp (-∑' j : ℕ, ((j + 1 : ℕ) : ℝ) * ‖v (j + 1)‖ ^ 2) else 0

lemma Eh_tendsto (v : ℕ → ℂ) : Tendsto (fun J => Real.exp (-∑ j ∈ range J, ((j + 1 : ℕ) : ℝ) * ‖v (j + 1)‖ ^ 2)) atTop (𝓝 (Eh v)) := by
  unfold Eh; split_ifs with h
  · exact (Real.continuous_exp.tendsto _).comp h.hasSum.tendsto_sum_nat.neg
  · exact Real.tendsto_exp_atBot.comp (tendsto_neg_atTop_atBot.comp
      ((not_summable_iff_tendsto_nat_atTop_of_nonneg fun j => by positivity).1 h))

lemma Eh_nonneg (v : ℕ → ℂ) : 0 ≤ Eh v := by unfold Eh; split_ifs <;> positivity
lemma Eh_le (v : ℕ → ℂ) : Eh v ≤ 1 := by
  refine le_of_tendsto (Eh_tendsto v) (Eventually.of_forall fun J => ?_)
  rw [Real.exp_le_one_iff, neg_nonpos]; exact Finset.sum_nonneg fun _ _ => by positivity

section
variable {d a : ℝ} {μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)} {l : Filter ℕ} {Q : ProbabilityMeasure Om}

/-- **Lemma 8.1.** -/
theorem energy_dichotomy {d : ℝ} (hd : 0 < d) (hd1 : d < 1) : EnergyDichotomy d := by
  obtain ⟨a₀, ha₀, H⟩ := law_inv hd hd1
  refine ⟨a₀, ha₀, fun a ha μ l Q h => ?_⟩
  have a0 := ha₀.trans_le ha
  obtain ⟨v, hv⟩ : ∃ v : Om → ℕ → ℂ, v = fun ω k => ω (k:ℤ) := ⟨_, rfl⟩
  have mv : ∀ m, AEMeasurable (fun ω => v ω m) (Q : Measure Om) := fun m => by rw [hv]; exact (by fun_prop : Measurable fun ω : Om => ω (m:ℤ)).aemeasurable
  -- partial functionals and their limits, for any family of modes
  obtain ⟨u, hu⟩ : ∃ u : ℂ → ℝ, u = fun z => min ‖z‖ 1 := ⟨_, rfl⟩
  have cu : Continuous u := by rw [hu]; fun_prop
  have u0 : ∀ z, 0 ≤ u z := fun z => by rw [hu]; exact le_min (norm_nonneg _) zero_le_one
  have u1 : ∀ z, u z ≤ 1 := fun z => by rw [hu]; exact min_le_right _ _
  have mp : ∀ V : Om → ℕ → ℂ, (∀ m, AEMeasurable (fun ω => V ω m) (Q : Measure Om)) → ∀ J : ℕ,
      AEStronglyMeasurable (fun ω => Real.exp (-∑ j ∈ range J, ((j + 1 : ℕ) : ℝ) * ‖V ω (j + 1)‖ ^ 2)) (Q : Measure Om) := fun V hV J =>
    (Real.measurable_exp.comp_aemeasurable (Finset.aemeasurable_fun_sum _ fun j _ => ((hV (j + 1)).norm.pow_const 2).const_mul _).neg).aestronglyMeasurable
  have mE : ∀ V : Om → ℕ → ℂ, (∀ m, AEMeasurable (fun ω => V ω m) (Q : Measure Om)) → AEStronglyMeasurable (fun ω => Eh (V ω)) (Q : Measure Om) := fun V hV =>
    aestronglyMeasurable_of_tendsto_ae atTop (mp V hV) (Eventually.of_forall fun ω => Eh_tendsto _)
  have pe : ∀ (V : Om → ℕ → ℂ) J ω, Real.exp (-∑ j ∈ range J, ((j + 1 : ℕ) : ℝ) * ‖V ω (j + 1)‖ ^ 2) ≤ 1 := fun V J ω => by
    rw [Real.exp_le_one_iff, neg_nonpos]; exact Finset.sum_nonneg fun _ _ => by positivity
  have lE : ∀ V : Om → ℕ → ℂ, (∀ m, AEMeasurable (fun ω => V ω m) (Q : Measure Om)) → ∀ p : ℂ → ℝ, Continuous p → (∀ z, 0 ≤ p z) → (∀ z, p z ≤ 1) → ∀ i : ℕ,
      Tendsto (fun J : ℕ => ∫ ω, p (V ω (i + 1)) * Real.exp (-∑ j ∈ range J, ((j + 1 : ℕ) : ℝ) * ‖V ω (j + 1)‖ ^ 2) ∂(Q : Measure Om)) atTop
        (𝓝 (∫ ω, p (V ω (i + 1)) * Eh (V ω) ∂(Q : Measure Om))) := fun V hV p cp p0 p1 i =>
    tendsto_integral_of_dominated_convergence (fun _ => 1)
      (fun J => (cp.measurable.comp_aemeasurable (hV _)).aestronglyMeasurable.mul (mp V hV J)) (integrable_const _)
      (fun J => Eventually.of_forall fun ω => by
        rw [Real.norm_of_nonneg (mul_nonneg (p0 _) (Real.exp_pos _).le)]; exact mul_le_one₀ (p1 _) (Real.exp_pos _).le (pe V J ω))
      (Eventually.of_forall fun ω => (Eh_tendsto _).const_mul _)
  have inv : ∀ r : ℝ, 0 ≤ r → r < 1 → ∀ p : ℂ → ℝ, Continuous p → (∀ z, 0 ≤ p z) → (∀ z, p z ≤ 1) → ∀ i : ℕ,
      ∫ ω, p (v ω (i + 1)) * Eh (v ω) ∂(Q : Measure Om) = ∫ ω, p (Xm r ω (i + 1)) * Eh (Xm r ω) ∂(Q : Measure Om) := by
    intro r r0 r1 p cp p0 p1 i
    have mX := Xm_meas h hd.le a0 r0 r1
    refine tendsto_nhds_unique (lE v mv p cp p0 p1 i) ((lE (Xm r) mX p cp p0 p1 i).congr' ?_)
    filter_upwards [eventually_gt_atTop i] with J hJ
    have cF : Continuous fun w : Fin J → ℂ => p (w ⟨i, hJ⟩) * Real.exp (-∑ j : Fin J, ((j.val + 1 : ℕ) : ℝ) * ‖w j‖ ^ 2) := by fun_prop
    have e := congrArg (fun ν => ∫ w, p (w ⟨i, hJ⟩) * Real.exp (-∑ j : Fin J, ((j.val + 1 : ℕ) : ℝ) * ‖w j‖ ^ 2) ∂ν) (H a ha μ l Q h r r0 r1 J)
    beta_reduce at e
    rw [integral_map (aemeasurable_pi_lambda _ fun j => (by fun_prop : Measurable fun ω : Om => ω ((j.val + 1 : ℕ) : ℤ)).aemeasurable) cF.aestronglyMeasurable,
      integral_map (aemeasurable_pi_lambda _ fun j => mX _) cF.aestronglyMeasurable] at e
    rw [hv]
    simpa only [Finset.sum_range] using e.symm
  -- a sequence of maps which moves everything to one point
  obtain ⟨ρ, hρ⟩ : ∃ ρ : ℕ → ℝ, ρ = fun n : ℕ => 1 - 1 / ((n:ℝ) + 1) := ⟨_, rfl⟩
  have ρ0 : ∀ n, 0 ≤ ρ n := fun n => by
    rw [hρ]; beta_reduce; rw [sub_nonneg, div_le_one (by positivity)]; linarith [Nat.cast_nonneg (α := ℝ) n]
  have ρ1 : ∀ n, ρ n < 1 := fun n => by rw [hρ]; exact sub_lt_self _ (by positivity)
  have ρl : Tendsto ρ atTop (𝓝 1) := by
    rw [hρ]; simpa using (tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).const_sub 1
  have good : ∀ᵐ ω ∂(Q : Measure Om), ∀ n (m : ℕ), Summable fun k : ℕ => |(k:ℝ) / m * bc (ρ n) m k| * ‖ω (k:ℤ)‖ :=
    ae_all_iff.2 fun n => Xm_ae h hd.le a0 (ρ0 n) (ρ1 n)
  have shift : ∀ ω : Om, (Summable fun j : ℕ => ((j + 1 : ℕ) : ℝ) * ‖v ω (j + 1)‖ ^ 2) ↔ Summable fun k : ℕ => (k:ℝ) * ‖ω (k:ℤ)‖ ^ 2 := fun ω => by
    rw [hv]; exact summable_nat_add_iff (f := fun k : ℕ => (k:ℝ) * ‖ω (k:ℤ)‖ ^ 2) 1
  have mono : ∀ n, ∀ᵐ ω ∂(Q : Measure Om), Eh (v ω) ≤ Eh (Xm (ρ n) ω) := fun n => by
    filter_upwards [good] with ω hω
    by_cases hs : Summable fun k : ℕ => (k:ℝ) * ‖ω (k:ℤ)‖ ^ 2
    · refine ge_of_tendsto (Eh_tendsto (Xm (ρ n) ω)) (Eventually.of_forall fun J => ?_)
      have c := energy_contract (ρ0 n) (ρ1 n) (hω n) hs.hasSum J
      have e : ∑' j : ℕ, ((j + 1 : ℕ) : ℝ) * ‖v ω (j + 1)‖ ^ 2 = ∑' k : ℕ, (k:ℝ) * ‖ω (k:ℤ)‖ ^ 2 := by
        rw [hs.tsum_eq_zero_add, hv]; simp
      unfold Eh; rw [ite_eq_left ((shift ω).2 hs), e, Real.exp_le_exp]; linarith
    · unfold Eh; rw [ite_eq_right fun hh => hs ((shift ω).1 hh)]; exact Eh_nonneg _
  have zero : ∀ i : ℕ, ∀ᵐ ω ∂(Q : Measure Om), u (v ω (i + 1)) * Eh (v ω) = 0 := by
    intro i
    have bd : ∀ (V W : Om → ℕ → ℂ), (∀ m, AEMeasurable (fun ω => V ω m) (Q : Measure Om)) → (∀ m, AEMeasurable (fun ω => W ω m) (Q : Measure Om)) →
        Integrable (fun ω => u (V ω (i + 1)) * Eh (W ω)) (Q : Measure Om) := fun V W hV hW =>
      (integrable_const (1:ℝ)).mono' ((cu.measurable.comp_aemeasurable (hV _)).aestronglyMeasurable.mul (mE W hW)) (Eventually.of_forall fun ω => by
        rw [Real.norm_of_nonneg (mul_nonneg (u0 _) (Eh_nonneg _))]; exact mul_le_one₀ (u1 _) (Eh_nonneg _) (Eh_le _))
    have iE : ∀ V : Om → ℕ → ℂ, (∀ m, AEMeasurable (fun ω => V ω m) (Q : Measure Om)) → Integrable (fun ω => Eh (V ω)) (Q : Measure Om) := fun V hV =>
      (integrable_const (1:ℝ)).mono' (mE V hV) (Eventually.of_forall fun ω => by rw [Real.norm_of_nonneg (Eh_nonneg _)]; exact Eh_le _)
    have mX := fun n => Xm_meas h hd.le a0 (ρ0 n) (ρ1 n)
    have up : ∀ n, ∫ ω, u (v ω (i + 1)) * Eh (v ω) ∂(Q : Measure Om) ≤ ∫ ω, u (Xm (ρ n) ω (i + 1)) * Eh (v ω) ∂(Q : Measure Om) := fun n => by
      have e1 := inv (ρ n) (ρ0 n) (ρ1 n) u cu u0 u1 i
      have e2 := inv (ρ n) (ρ0 n) (ρ1 n) (fun _ => 1) continuous_const (fun _ => zero_le_one) (fun _ => le_rfl) i
      simp only [one_mul] at e2
      have m := integral_mono_ae (bd _ _ (mX n) (mX n)) ((bd _ _ (mX n) mv).add ((iE _ (mX n)).sub (iE _ mv))) (by
        filter_upwards [mono n] with ω hω
        simp only [Pi.add_apply, Pi.sub_apply]
        nlinarith [mul_nonneg (sub_nonneg.2 (u1 (Xm (ρ n) ω (i + 1)))) (sub_nonneg.2 hω)])
      rw [integral_add' (bd _ _ (mX n) mv) ((iE _ (mX n)).sub (iE _ mv)), integral_sub' (iE _ (mX n)) (iE _ mv), ← e2, sub_self, add_zero] at m
      rw [e1]; exact m
    have lim : Tendsto (fun n => ∫ ω, u (Xm (ρ n) ω (i + 1)) * Eh (v ω) ∂(Q : Measure Om)) atTop (𝓝 (∫ ω : Om, (0:ℝ) ∂(Q : Measure Om))) := by
      refine tendsto_integral_of_dominated_convergence (fun _ => 1) (fun n => (bd _ _ (mX n) mv).1) (integrable_const _)
        (fun n => Eventually.of_forall fun ω => by
          rw [Real.norm_of_nonneg (mul_nonneg (u0 _) (Eh_nonneg _))]; exact mul_le_one₀ (u1 _) (Eh_nonneg _) (Eh_le _)) ?_
      filter_upwards [good] with ω hω
      by_cases hs : Summable fun k : ℕ => (k:ℝ) * ‖ω (k:ℤ)‖ ^ 2
      · have := ((cu.tendsto _).comp (Xm_tendsto hs ρ0 ρ1 ρl hω (i + 1) (by omega))).mul_const (Eh (v ω))
        have z : u 0 = 0 := by rw [hu]; simp
        rwa [z, zero_mul] at this
      · have z : Eh (v ω) = 0 := by unfold Eh; rw [ite_eq_right fun hh => hs ((shift ω).1 hh)]
        simp only [z, mul_zero]; exact tendsto_const_nhds
    rw [integral_zero] at lim
    have le0 := ge_of_tendsto lim (Eventually.of_forall up)
    have nn : 0 ≤ fun ω => u (v ω (i + 1)) * Eh (v ω) := fun ω => mul_nonneg (u0 _) (Eh_nonneg _)
    exact (integral_eq_zero_iff_of_nonneg nn (bd _ _ mv mv)).1 (le_antisymm le0 (integral_nonneg nn))
  filter_upwards [ae_all_iff.2 zero, support h] with ω hz hsup
  by_cases hs : Summable fun k : ℕ => (k:ℝ) * ‖ω (k:ℤ)‖ ^ 2
  · left
    have pos : Eh (v ω) ≠ 0 := by unfold Eh; rw [ite_eq_left ((shift ω).2 hs)]; exact (Real.exp_pos _).ne'
    have p : ∀ k : ℕ, 1 ≤ k → ω (k:ℤ) = 0 := fun k hk => by
      have := (mul_eq_zero.1 (hz (k - 1))).resolve_right pos
      rw [Nat.sub_add_cancel hk, hu, hv] at this
      beta_reduce at this
      rcases min_choice ‖ω (k:ℤ)‖ 1 with e | e
      · rw [e] at this; exact norm_eq_zero.1 this
      · rw [e] at this; exact absurd this one_ne_zero
    intro k hk
    rcases lt_or_gt_of_ne hk with h' | h'
    · have e := hsup.2 (-k) (by omega)
      have := p (-k).toNat (by omega)
      rw [Int.toNat_of_nonneg (by omega)] at this
      rw [neg_neg, this, map_zero] at e; exact e
    · have := p k.toNat (by omega)
      rwa [Int.toNat_of_nonneg (by omega)] at this
  · right; exact hs
end

end Schmid.Scale
