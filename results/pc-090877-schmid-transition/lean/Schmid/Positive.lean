import Schmid.GasTools

/-!
# Charge gases with positive site weights are characteristic functions

If the matrices `f_x(m - m')` are positive semidefinite (Villain functions), then so is
`N(v - v')`.  Consequences: `|⟨cos Y⟩| ≤ 1`, the continuity bound (5.1), and `0 ≤ ⟨Y²⟩ ≤` free variance.
No measure is constructed; the sum over `ℤ^S` is averaged over boxes.
-/

namespace Schmid.Scale

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false
set_option linter.unusedSimpArgs false

open Finset Filter Topology

section
variable {S : Type*} [Fintype S] [DecidableEq S]

/-- Number of points `p` of the box `[0,L)^S` with `p - q` in the box. -/
lemma box_count (L : ℕ) (hL : 0 < L) (q : S → ℤ) :
    Tendsto (fun L : ℕ => (((Fintype.piFinset fun _ : S => Ico (0:ℤ) L).filter fun p =>
      p - q ∈ Fintype.piFinset fun _ : S => Ico (0:ℤ) L).card : ℝ) / (L:ℝ) ^ Fintype.card S) atTop (𝓝 1) := by
  have h1 : ∀ L : ℕ, (((Fintype.piFinset fun _ : S => Ico (0:ℤ) L).filter fun p =>
      p - q ∈ Fintype.piFinset fun _ : S => Ico (0:ℤ) L).card : ℝ) / (L:ℝ) ^ Fintype.card S =
      ∏ x, (((Ico (0:ℤ) L).filter fun a => a - q x ∈ Ico (0:ℤ) L).card : ℝ) / L := by
    intro L
    have : ((Fintype.piFinset fun _ : S => Ico (0:ℤ) L).filter fun p =>
        p - q ∈ Fintype.piFinset fun _ : S => Ico (0:ℤ) L) =
        Fintype.piFinset fun x => (Ico (0:ℤ) L).filter fun a => a - q x ∈ Ico (0:ℤ) L := by
      ext p
      simp only [mem_filter, Fintype.mem_piFinset, Pi.sub_apply]
      exact ⟨fun h x => ⟨h.1 x, h.2 x⟩, fun h => ⟨fun x => (h x).1, fun x => (h x).2⟩⟩
    rw [this, Fintype.card_piFinset, Finset.prod_div_distrib, Finset.prod_const, card_univ]
    push_cast; rfl
  simp only [h1]
  rw [show (1:ℝ) = ∏ _x : S, (1:ℝ) by simp]
  refine tendsto_finsetProd _ fun x _ => ?_
  have up : ∀ L : ℕ, (((Ico (0:ℤ) L).filter fun a => a - q x ∈ Ico (0:ℤ) L).card : ℝ) ≤ L := fun L => by
    have := Finset.card_filter_le (Ico (0:ℤ) L) fun a => a - q x ∈ Ico (0:ℤ) L
    rw [Int.card_Ico] at this
    exact_mod_cast this.trans (by omega)
  have lo : ∀ L : ℕ, (L:ℝ) - |(q x : ℝ)| ≤ (((Ico (0:ℤ) L).filter fun a => a - q x ∈ Ico (0:ℤ) L).card : ℝ) := fun L => by
    have e : ((Ico (0:ℤ) L).filter fun a => a - q x ∈ Ico (0:ℤ) L) = Ico (max 0 (q x)) (min L (L + q x)) := by
      ext a; simp only [mem_filter, mem_Ico]; omega
    rw [e, Int.card_Ico]
    have : (L:ℤ) - |q x| ≤ ((min (L:ℤ) (L + q x) - max 0 (q x)).toNat : ℤ) := by
      have := abs_cases (q x); omega
    exact_mod_cast this
  have l1 : Tendsto (fun L : ℕ => 1 - |(q x : ℝ)| / L) atTop (𝓝 1) := by
    have := (tendsto_const_div_atTop_nhds_zero_nat |(q x : ℝ)|).const_sub 1
    simpa using this
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' l1 tendsto_const_nhds ?_ ?_
  · filter_upwards [eventually_gt_atTop 0] with L hL
    have : (0:ℝ) < L := by exact_mod_cast hL
    rw [le_div_iff₀ this, sub_mul, div_mul_cancel₀ _ this.ne', one_mul]; exact lo L
  · filter_upwards [eventually_gt_atTop 0] with L hL
    have : (0:ℝ) < L := by exact_mod_cast hL
    rw [div_le_one this]; exact up L

/-- **Averaging over boxes.** -/
lemma tsum_nonneg_of_boxes {H : (S → ℤ) → ℝ} (hs : Summable H)
    (h : ∀ Λ : Finset (S → ℤ), 0 ≤ ∑ p ∈ Λ, ∑ p' ∈ Λ, H (p - p')) : 0 ≤ ∑' q, H q := by
  obtain ⟨n, hn⟩ : ∃ n : ℕ → (S → ℤ) → ℝ, n = fun (L : ℕ) q => (((Fintype.piFinset fun _ : S => Ico (0:ℤ) L).filter fun p =>
      p - q ∈ Fintype.piFinset fun _ : S => Ico (0:ℤ) L).card : ℝ) / (L:ℝ) ^ Fintype.card S := ⟨_, rfl⟩
  have n1 : ∀ L q, 0 ≤ n L q ∧ n L q ≤ 1 := fun L q => by
    rw [hn]
    refine ⟨by positivity, div_le_one_of_le₀ ?_ (by positivity)⟩
    have := Finset.card_filter_le (Fintype.piFinset fun _ : S => Ico (0:ℤ) L) fun p =>
      p - q ∈ Fintype.piFinset fun _ : S => Ico (0:ℤ) L
    rw [Fintype.card_piFinset, Finset.prod_const, card_univ, Int.card_Ico] at this
    have h2 : ((L:ℤ) - 0).toNat = L := by omega
    rw [h2] at this
    exact_mod_cast this
  have lim : Tendsto (fun L => ∑' q, H q * n L q) atTop (𝓝 (∑' q, H q * 1)) := by
    refine tendsto_tsum_of_dominated_convergence (bound := fun q => ‖H q‖) hs.norm (fun q => ?_)
      (Eventually.of_forall fun L q => ?_)
    · rw [hn]; exact (box_count 1 one_pos q).const_mul _
    · rw [norm_mul, Real.norm_of_nonneg (n1 L q).1]
      exact mul_le_of_le_one_right (norm_nonneg _) (n1 L q).2
  simp only [mul_one] at lim
  refine ge_of_tendsto' lim fun L => ?_
  obtain ⟨Λ, hΛ⟩ : ∃ Λ : Finset (S → ℤ), Λ = Fintype.piFinset fun _ : S => Ico (0:ℤ) L := ⟨_, rfl⟩
  have e : ∑ p ∈ Λ, ∑ p' ∈ Λ, H (p - p') = ∑' q, H q * ((Λ.filter fun p => p - q ∈ Λ).card : ℝ) := by
    have e1 : ∀ p, ∑ p' ∈ Λ, H (p - p') = ∑' q, H q * if p - q ∈ Λ then 1 else 0 := by
      intro p
      rw [← (Equiv.subLeft p).tsum_eq fun q => H q * if p - q ∈ Λ then 1 else 0]
      simp only [Equiv.subLeft_apply, sub_sub_cancel, mul_ite, mul_one, mul_zero]
      rw [tsum_eq_sum (s := Λ) fun q hq => ite_eq_right hq]
      exact Finset.sum_congr rfl fun q hq => (ite_eq_left hq).symm
    have s1 : ∀ p, Summable fun q => H q * if p - q ∈ Λ then (1:ℝ) else 0 := fun p =>
      Summable.of_norm_bounded hs.norm fun q => by
        rw [norm_mul]; refine mul_le_of_le_one_right (norm_nonneg _) ?_
        split_ifs <;> simp
    simp only [e1]
    rw [← Summable.tsum_finsetSum fun p _ => s1 p]
    refine tsum_congr fun q => ?_
    rw [← Finset.mul_sum, Finset.sum_boole]
  have := h Λ
  rw [e] at this
  have e2 : ∑' q, H q * n L q = (∑' q, H q * ((Λ.filter fun p => p - q ∈ Λ).card : ℝ)) / (L:ℝ) ^ Fintype.card S := by
    rw [← tsum_div_const]; exact tsum_congr fun q => by rw [hn, hΛ]; ring
  rw [e2]; positivity

lemma psd_class {ι κ : Type*} (g : ι → κ) : 
    PSD fun x y => open Classical in if g x = g y then (1:ℝ) else 0 := by
  classical
  refine PSD.hasSum (σ := κ) (L := fun c x y => (if g x = c then (1:ℝ) else 0) * if g y = c then 1 else 0)
    (fun c => PSD.rankOne fun x => if g x = c then (1:ℝ) else 0) fun i j => ?_
  have := hasSum_single (f := fun c => (if g i = c then (1:ℝ) else 0) * if g j = c then 1 else 0) (g i)
    fun c hc => by simp [Ne.symm hc]
  convert this using 1
  by_cases h : g i = g j
  · simp [h]
  · simp [h, Ne.symm h]

variable {V : Type*} [AddCommGroup V] [Module ℝ V] {N : Submodule ℝ V} {B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ}

/-- Gaussian weights of neutral vectors form a positive definite function. -/
lemma boltz_psd (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ N, 0 ≤ B u u) :
    PSD fun s t => boltz N B (s - t) := by
  classical
  obtain ⟨ν, hν⟩ : ∃ ν : V → V, ν = fun s => s - (Submodule.Quotient.mk (p := N) s).out := ⟨_, rfl⟩
  have νN : ∀ s, ν s ∈ N := fun s => by
    rw [hν]; beta_reduce; rw [← Submodule.Quotient.eq]; exact (Quotient.out_eq _).symm
  have k1 : PSD fun s t : V => B (ν s) (ν t) := PSD.of_sum_nonneg (fun s t => sB _ _) fun n φ c => by
    have := hB (∑ i, c i • ν (φ i)) (N.sum_mem fun i _ => N.smul_mem _ (νN _))
    refine this.trans_eq ?_
    simp only [map_sum, map_smul, LinearMap.sum_apply, LinearMap.smul_apply, smul_eq_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  have k2 := ((psd_class fun s : V => Submodule.Quotient.mk (p := N) s).mul k1.exp).mul
    (PSD.rankOne fun s : V => Real.exp (-(B (ν s) (ν s)) / 2))
  convert k2 using 3 with s t
  unfold boltz
  by_cases h : s - t ∈ N
  · have h' : (Submodule.Quotient.mk (p := N) s) = Submodule.Quotient.mk t := (Submodule.Quotient.eq N).2 h
    rw [ite_eq_left h, ite_eq_left h', one_mul, ← Real.exp_add, ← Real.exp_add]
    have : s - t = ν s - ν t := by rw [hν]; simp only [h']; abel
    rw [this]
    simp only [map_sub, LinearMap.sub_apply]
    rw [sB (ν t) (ν s)]; congr 1; ring
  · have h' : ¬ (Submodule.Quotient.mk (p := N) s) = Submodule.Quotient.mk t := fun h' =>
      h ((Submodule.Quotient.eq N).1 h')
    rw [ite_eq_right h, ite_eq_right h', zero_mul, zero_mul]

/-- **`N(v - v')` is positive definite.** -/
theorem gas_psd (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ N, 0 ≤ B u u) (j : (S → ℤ) →+ V)
    {f : S → ℤ → ℝ} (ef : ∀ x m, f x (-m) = f x m) (sf : Summable fun q : S → ℤ => ∏ x, f x (q x))
    (pf : ∀ x, PSD fun m m' => f x (m - m')) : PSD fun v v' => gas N B j f (v - v') := by
  refine PSD.of_sum_nonneg (fun v v' => ?_) fun n φ c => ?_
  · unfold gas
    rw [← (Equiv.neg (S → ℤ)).tsum_eq]
    refine tsum_congr fun q => ?_
    simp only [Equiv.neg_apply, Pi.neg_apply, ef]
    rw [map_neg, show -j q + (v - v') = -(j q + (v' - v)) by abel, boltz_neg]
  · have sg := fun w => (summable_gas (N := N) (C := B) hB j sf w).of_norm
    have e : ∑ i, ∑ k, c i * c k * gas N B j f (φ i - φ k) =
        ∑' q : S → ℤ, ∑ i, ∑ k, c i * c k * ((∏ x, f x (q x)) * boltz N B (j q + (φ i - φ k))) := by
      rw [Summable.tsum_finsetSum fun i _ => summable_sum fun k _ => (sg _).mul_left _]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Summable.tsum_finsetSum fun k _ => (sg _).mul_left _]
      exact Finset.sum_congr rfl fun k _ => (tsum_mul_left).symm
    rw [e]
    refine tsum_nonneg_of_boxes (summable_sum fun i _ => summable_sum fun k _ => (sg _).mul_left _) fun Λ => ?_
    have F1 : PSD fun p p' : S → ℤ => ∏ x, f x (p x - p' x) :=
      PSD.prod univ fun x _ => (pf x).comp fun p : S → ℤ => p x
    have F2 : PSD fun a b : (S → ℤ) × Fin n => (∏ x, f x (a.1 x - b.1 x)) *
        boltz N B ((j a.1 + φ a.2) - (j b.1 + φ b.2)) :=
      (F1.comp fun a : (S → ℤ) × Fin n => a.1).mul
        ((boltz_psd sB hB).comp fun a : (S → ℤ) × Fin n => j a.1 + φ a.2)
    have F3 := F2.sum_nonneg (κ := Λ × Fin n) (fun a => ((a.1 : S → ℤ), a.2)) (fun a => c a.2)
    refine F3.trans_eq ?_
    simp only [Fintype.sum_prod_type]
    rw [← Finset.sum_coe_sort Λ]
    refine Finset.sum_congr rfl fun p _ => ?_
    rw [Finset.sum_comm, ← Finset.sum_coe_sort Λ]
    refine Finset.sum_congr rfl fun p' _ => ?_
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun k _ => ?_
    rw [map_sub, show j p - j p' + (φ i - φ k) = j p + φ i - (j p' + φ k) by abel]
    rfl

section consequences
variable (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ N, 0 ≤ B u u) (j : (S → ℤ) →+ V)
    {f : S → ℤ → ℝ} (f0 : ∀ x m, 0 ≤ f x m) (f1 : ∀ x, 0 < f x 0)
    (ef : ∀ x m, f x (-m) = f x m) (sf : ∀ x, Summable (f x))
    (pf : ∀ x, PSD fun m m' => f x (m - m'))
include sB hB f0 f1 ef sf pf

lemma avg_psd : PSD fun v v' => avg N B j f (v - v') := by
  have p := gas_pos hB j f0 f1 (summable_prod_sites f0 sf)
  have := (gas_psd sB hB j ef (summable_prod_sites f0 sf) pf).smul (inv_nonneg.2 p.le)
  convert this using 3
  unfold avg; rw [div_eq_inv_mul]

omit sB pf in
lemma avg_zero : avg N B j f 0 = 1 :=
  div_self (gas_pos hB j f0 f1 (summable_prod_sites f0 sf)).ne'

omit sB ef pf f1 in
lemma avg_nonneg (v : V) : 0 ≤ avg N B j f v :=
  div_nonneg (tsum_nonneg fun q => mul_nonneg (Finset.prod_nonneg fun x _ => f0 _ _) (boltz_nonneg _))
    (tsum_nonneg fun q => mul_nonneg (Finset.prod_nonneg fun x _ => f0 _ _) (boltz_nonneg _))

/-- `⟨cos Y⟩ ≤ 1`. -/
lemma avg_le_one (v : V) : avg N B j f v ≤ 1 := by
  have h := (avg_psd sB hB j f0 f1 ef sf pf).sum_nonneg (κ := Fin 2) ![v, 0] ![1, -1]
  have h2 := (avg_psd sB hB j f0 f1 ef sf pf).symm v 0
  simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one, sub_self, sub_zero,
    avg_zero hB j f0 f1 ef sf, zero_sub] at h h2
  rw [← h2] at h; linarith

/-- The free average is a lower bound. -/
lemma avg_ge_free {v : V} (hv : v ∈ N) : Real.exp (-(B v v) / 2) ≤ avg N B j f v := by
  classical
  have d0 : ∀ m, 0 ≤ delta m := fun m => by unfold delta; split_ifs <;> norm_num
  have h := (avg_compare N sB sB hB (fun u _ => le_rfl) j f0 f1 (h := fun _ => delta) (fun _ => d0)
    (fun _ => by simp [delta]) ef (fun _ m => by simp [delta]) sf
    (fun _ => summable_of_ne_finset_zero (s := {0}) fun m hm => by
      rw [delta, ite_eq_right (by simpa using hm)])
    (fun x => dominates_delta (f0 x)) v).1
  have g : ∀ w, gas N B j (fun _ : S => delta) w = boltz N B w := by
    intro w
    unfold gas
    rw [tsum_eq_single 0 fun q hq => ?_]
    · simp [delta]
    · obtain ⟨x, hx⟩ := Function.ne_iff.1 hq
      rw [Finset.prod_eq_zero (Finset.mem_univ x) (show delta (q x) = 0 from ite_eq_right hx), zero_mul]
  refine le_trans (le_of_eq ?_) h
  unfold avg; rw [g, g]
  unfold boltz; rw [ite_eq_left hv, ite_eq_left N.zero_mem]; simp

/-- **(5.1)**: `|⟨cos Y⟩ - ⟨cos Y'⟩|²` is at most the free variance of `Y - Y'`. -/
theorem avg_lip {v v' : V} (hv : v - v' ∈ N) :
    (avg N B j f v - avg N B j f v') ^ 2 ≤ B (v - v') (v - v') := by
  obtain ⟨c, hc⟩ : ∃ c, c = avg N B j f := ⟨_, rfl⟩
  have P := avg_psd sB hB j f0 f1 ef sf pf
  have z := avg_zero hB j f0 f1 ef sf
  have h1 := avg_ge_free sB hB j f0 f1 ef sf pf hv
  have h2 := Real.add_one_le_exp (-(B (v - v') (v - v')) / 2)
  obtain ⟨δ, hδ⟩ : ∃ δ, δ = c v - c v' := ⟨_, rfl⟩
  have h := P.sum_nonneg (κ := Fin 3) ![v, v', 0] ![1, -1, -δ]
  have s1 := P.symm v 0
  have s2 := P.symm v' 0
  have s3 := P.symm v v'
  simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.tail_cons, Matrix.head_cons, Matrix.cons_val, sub_self, sub_zero, zero_sub, z] at h s1 s2 s3
  rw [← s1, ← s2, ← s3] at h
  rw [← hc] at h h1 ⊢
  rw [← hδ]
  have : 2 * (1 - c (v - v')) - 2 * δ * (c v - c v') + δ ^ 2 ≥ 0 := by linarith
  rw [← hδ] at this
  nlinarith

omit pf f1 in
lemma var_le {v : V} (hZ : 0 < gas N B j f 0) (hv : v ∈ N) : var N B j f v ≤ B v v := by
  have sP := summable_prod_sites f0 sf
  unfold var
  rw [div_le_iff₀ hZ]
  unfold gas2 gas
  have s0 := (summable_gas hB j sP 0).of_norm
  rw [← tsum_mul_left]
  by_cases h : Summable fun q : S → ℤ => (∏ x, f x (q x)) * (boltz N B (j q) * (B v v - (B v (j q)) ^ 2))
  · refine h.tsum_le_tsum (fun q => ?_) (s0.mul_left _)
    rw [add_zero]
    have := mul_nonneg (mul_nonneg (Finset.prod_nonneg (s := univ) fun x _ => f0 x (q x))
      (boltz_nonneg (N := N) (B := B) (j q))) (sq_nonneg (B v (j q)))
    nlinarith
  · rw [tsum_eq_zero_of_not_summable h]
    refine tsum_nonneg fun q => mul_nonneg (hB v hv) (mul_nonneg (Finset.prod_nonneg fun x _ => f0 _ _) (boltz_nonneg _))

lemma var_nonneg {v : V} (hv : v ∈ N) : 0 ≤ var N B j f v := by
  have hZ := gas_pos hB j f0 f1 (summable_prod_sites f0 sf)
  refine div_nonneg ?_ hZ.le
  have l := gas_expansion sB hB j ef (summable_prod_sites f0 sf) hv
  have : 0 ≤ gas2 N B j f v / 2 := by
    refine ge_of_tendsto' l fun ε => div_nonneg ?_ (sq_nonneg _)
    have := avg_le_one sB hB j f0 f1 ef sf pf (ε • v)
    unfold avg at this
    rw [div_le_one hZ] at this; linarith
  linarith

omit f1 ef pf in
lemma gas2_summable {v : V} (hv : v ∈ N) :
    Summable fun q : S → ℤ => (∏ x, f x (q x)) * (boltz N B (j q) * (B v v - (B v (j q)) ^ 2)) := by
  refine Summable.of_norm_bounded ((summable_prod_sites f0 sf).mul_right (2 * B v v)) fun q => ?_
  have hP : 0 ≤ ∏ x, f x (q x) := Finset.prod_nonneg fun x _ => f0 _ _
  rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg hP]
  refine mul_le_mul_of_nonneg_left ?_ hP
  have hvv := hB v hv
  by_cases hq : j q ∈ N
  · have c1 := cauchy_form sB hB hq hv
    have c2 := hB _ hq
    have c5 := boltz_nonneg (N := N) (B := B) (j q)
    have c4 := boltz_le_one hB (j q)
    have c6 : boltz N B (j q) * (B (j q) (j q)) ≤ 1 := by
      unfold boltz; rw [ite_eq_left hq]
      have h1 := Real.add_one_le_exp (B (j q) (j q) / 2 - 1)
      have h2 : Real.exp (B (j q) (j q) / 2) = Real.exp 1 * Real.exp (B (j q) (j q) / 2 - 1) := by
        rw [← Real.exp_add]; ring_nf
      have h3 : (2:ℝ) ≤ Real.exp 1 := by have := Real.add_one_le_exp (1:ℝ); linarith
      have h4 := Real.exp_pos (B (j q) (j q) / 2 - 1)
      rw [neg_div, Real.exp_neg, inv_mul_le_iff₀ (Real.exp_pos _), mul_one, h2]; nlinarith
    have c7 : boltz N B (j q) * (B v (j q)) ^ 2 ≤ B v v := by
      calc _ ≤ boltz N B (j q) * (B (j q) (j q) * B v v) := mul_le_mul_of_nonneg_left c1 c5
        _ = boltz N B (j q) * B (j q) (j q) * B v v := by ring
        _ ≤ 1 * B v v := mul_le_mul_of_nonneg_right c6 hvv
        _ = _ := one_mul _
    have c8 := mul_le_of_le_one_left hvv c4
    have c9 := mul_nonneg c5 (sq_nonneg (B v (j q)))
    have c10 := mul_nonneg c5 hvv
    rw [abs_le]; constructor <;> nlinarith
  · unfold boltz; rw [ite_eq_right hq, zero_mul, abs_zero]; linarith

/-- The triangle inequality for `⟨Y²⟩^{1/2}`, in Young's form. -/
theorem var_young {v v' : V} (hv : v ∈ N) (hv' : v' ∈ N) {η : ℝ} (hη : 0 < η) :
    var N B j f v ≤ (1 + η) * var N B j f v' + (1 + η⁻¹) * B (v - v') (v - v') := by
  have hZ := gas_pos hB j f0 f1 (summable_prod_sites f0 sf)
  have hu : v - v' ∈ N := N.sub_mem hv hv'
  obtain ⟨t, ht, ht2⟩ : ∃ t : ℝ, 0 < t ∧ t ^ 2 = η := ⟨√η, Real.sqrt_pos.2 hη, Real.sq_sqrt hη.le⟩
  have hw : t • v' - t⁻¹ • (v - v') ∈ N := N.sub_mem (N.smul_mem _ hv') (N.smul_mem _ hu)
  have key : gas2 N B j f v = (1 + η) * gas2 N B j f v' + (1 + η⁻¹) * gas2 N B j f (v - v')
      - gas2 N B j f (t • v' - t⁻¹ • (v - v')) := by
    have s1 := gas2_summable sB hB j f0 sf hv'
    have s2 := gas2_summable sB hB j f0 sf hu
    have s3 := gas2_summable sB hB j f0 sf hw
    unfold gas2
    rw [← tsum_mul_left, ← tsum_mul_left, ← (s1.mul_left _).tsum_add (s2.mul_left _),
      ← ((s1.mul_left _).add (s2.mul_left _)).tsum_sub s3]
    refine tsum_congr fun q => ?_
    have t0 := ht.ne'
    simp only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul]
    rw [← ht2, sB v' v]
    field_simp
    ring
  have h1 := var_nonneg sB hB j f0 f1 ef sf pf hw
  have h2 := var_le sB hB j f0 ef sf hZ hu
  have h3 : var N B j f v = (1 + η) * var N B j f v' + (1 + η⁻¹) * var N B j f (v - v')
      - var N B j f (t • v' - t⁻¹ • (v - v')) := by unfold var; rw [key]; ring
  have : 0 < η⁻¹ := inv_pos.2 hη
  rw [h3]
  have := mul_le_mul_of_nonneg_left h2 (by linarith : 0 ≤ 1 + η⁻¹)
  linarith
end consequences
end

lemma villain_toeplitz (a : ℝ) (ha : 0 ≤ a) : PSD fun m m' : ℤ => villain a (m - m') := by
  have h := ((PSD.rankOne fun m : ℤ => (m:ℝ)).smul (by linarith : 0 ≤ 2 * a)).exp.mul
    (PSD.rankOne fun m : ℤ => Real.exp (-a * (m:ℝ) ^ 2))
  convert h using 3 with m m'
  unfold villain
  rw [← Real.exp_add, ← Real.exp_add]; congr 1; push_cast; ring

end Schmid.Scale
