import Schmid.DualSmall
import Schmid.FreeSide

/-!
# Theorem 9.5 (T3), the junction for `α < 1`, from Corollary 8.3

`resistive` : if `RingFreeze α` holds (Corollary 8.3, a hypothesis here), then for every junction with this `α < 1`
`r(w) ≥ 1 - ε` for `w ≤ w₀(ε)`, uniformly in `L` and `k`.

Steps: `n = ⌊L/M⌋` pins, `J = ⌊n/(8k)⌋`, test `vt n J`; `dual_bound` supplies the number `b` of `var_lower'` from `dual_small`
(step 4); with `free_side` (step 3) the sum `(1/L) ∑ |v̂|² (1/A - P)` is small; the modes `k ≤ m ≤ (1 + ε/2) k` give the claim
(step 5, `Lemma 9.3`).
-/

namespace Schmid.Lat

open Finset Real Junction Schmid.Kernel Schmid.Scale Schmid.Disc Wind Filter Topology MeasureTheory

variable {α g M κ L : ℝ}

/-- A cell of a grid of mesh `δ` is at most `2δ` long. -/
lemma len_le {δ : ℝ} (hδ : 0 ≤ δ) {S : Type} [Fintype S] (G : Grid L δ S) (x : S) : G.len x ≤ 2 * δ := by
  unfold Grid.len
  rw [measureReal_def, Measure.restrict_apply (G.meas x)]
  have sub : G.cell ⁻¹' {x} ∩ Set.Ioc 0 L ⊆ Set.Icc (G.τ x - δ) (G.τ x + δ) := fun t ht => by
    have := G.mesh t ⟨ht.2.1.le, ht.2.2⟩
    rw [show G.cell t = x from ht.1] at this
    obtain ⟨a, b⟩ := abs_le.1 this
    constructor <;> linarith
  have := ENNReal.toReal_mono (by rw [Real.volume_Icc]; exact ENNReal.ofReal_ne_top) (measure_mono (μ := volume) sub)
  rw [Real.volume_Icc, ENNReal.toReal_ofReal (by linarith)] at this
  linarith

/-- The total length of the grid cells which belong to one cell of the pins. -/
lemma cell_len (hL : 0 < L) (n : ℕ) [NeZero n] (p : ℕ) (i : ZMod n) :
    ∑ x, (if loc L n ((unifGrid hL p).τ x) = i then (unifGrid hL p).len x else 0) ≤ 2 * (L / n) + 2 * (L / (p + 1)) := by
  classical
  have n0 : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
  have p0 : (0:ℝ) < p + 1 := by positivity
  have τe : ∀ x, (unifGrid hL p).τ x / (L / n) = (x : ℕ) * n / (p + 1) := fun x => by
    change ((x:ℕ):ℝ) * (L / (p + 1)) / (L / n) = _
    field_simp
  have fl : ∀ x : Fin (p + 1), 0 ≤ ⌊((x:ℕ):ℝ) * n / (p + 1)⌋ ∧ ⌊((x:ℕ):ℝ) * n / (p + 1)⌋ < n := fun x => by
    have x1 : ((x:ℕ):ℝ) < p + 1 := by exact_mod_cast x.2
    refine ⟨Int.floor_nonneg.2 (by positivity), Int.floor_lt.2 ?_⟩
    rw [div_lt_iff₀ p0]; push_cast; nlinarith
  set S : Finset (Fin (p + 1)) := univ.filter fun x => loc L n ((unifGrid hL p).τ x) = i with hS
  have cd : (S.card : ℝ) ≤ (p + 1) / n + 1 := by
    rw [← card_image_of_injective S Fin.val_injective]
    refine card_diam _ (by positivity) fun a ha b hb => ?_
    obtain ⟨x, hx, rfl⟩ := mem_image.1 ha
    obtain ⟨y, hy, rfl⟩ := mem_image.1 hb
    rw [hS, mem_filter] at hx hy
    have e := hx.2.trans hy.2.symm
    unfold loc at e
    rw [τe, τe, ZMod.intCast_eq_intCast_iff, Int.ModEq, Int.emod_eq_of_lt (fl x).1 (fl x).2, Int.emod_eq_of_lt (fl y).1 (fl y).2] at e
    have a1 := Int.lt_floor_add_one (((x:ℕ):ℝ) * n / (p + 1))
    have a2 := Int.floor_le (((y:ℕ):ℝ) * n / (p + 1))
    rw [e] at a1
    have : ((x:ℕ):ℝ) * n / (p + 1) ≤ (y:ℕ) * n / (p + 1) + 1 := by linarith
    rw [div_add_one p0.ne', div_le_div_iff_of_pos_right p0] at this
    rw [← sub_le_iff_le_add', le_div_iff₀ n0]; linarith
  rw [← sum_filter]
  refine (sum_le_sum fun x _ => len_le (by positivity) (unifGrid hL p) x).trans ?_
  rw [sum_const, nsmul_eq_mul]
  refine (mul_le_mul_of_nonneg_right cd (by positivity)).trans (le_of_eq ?_)
  field_simp

/-- **Step 4 for the junction:** the bound `b` of `var_lower'`. -/
theorem dual_bound (hα : 0 < α) (hα1 : α < 1) (hg : 0 ≤ g) (hM : 0 < M) (H : RingFreeze α) {η : ℝ} (hη : 0 < η) :
    ∃ J₀ : ℕ, ∀ {κ L : ℝ} (_ : JP α g M κ L) (n : ℕ) [NeZero n] (J : ℕ), M * n ≤ L → L ≤ 2 * M * n → 0 < J → J₀ ≤ J → 8 * J ≤ n →
      ∀ δ₀ > 0, ∃ δ, 0 < δ ∧ δ ≤ δ₀ ∧ ∃ (S : Type) (_ : Fintype S) (G : Grid L δ S),
        gas2 (ringN n) (ringQ (Qr α n)) (ringJ n) (dualF L g n G (6 * M * n / L + α)) (vt n J) /
          gas (ringN n) (ringQ (Qr α n)) (ringJ n) (dualF L g n G (6 * M * n / L + α)) 0 ≤ η := by
  have pi0 := pi_pos
  obtain ⟨J₀, HJ⟩ := dual_small hα hα1 H (Λ := g * (6 * M)) (s₁ := (2 * π) ^ 2 * (6 + α) / 2) (by positivity) (by positivity) hη
  refine ⟨J₀, fun {κ L} h n _ J h1 h2 J0 hJ hJn δ₀ hδ₀ => ?_⟩
  have L0 := h.hL
  have n0 : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
  obtain ⟨p, hp⟩ := exists_nat_ge (L / min δ₀ M)
  have m0 : 0 < min δ₀ M := lt_min hδ₀ hM
  have p0 : (0:ℝ) < p + 1 := by positivity
  have δle : L / (p + 1) ≤ min δ₀ M := by
    rw [div_le_iff₀ m0] at hp
    rw [div_le_iff₀ p0]; nlinarith
  refine ⟨L / (p + 1), by positivity, δle.trans (min_le_left _ _), Fin (p + 1), inferInstance, unifGrid L0 p, ?_⟩
  set G := unifGrid L0 p
  have c0 := pinC_pos h n
  have c1 : 6 * M * n / L + α ≤ 6 + α := by
    have : 6 * M * n / L ≤ 6 := by rw [div_le_iff₀ L0]; linarith
    linarith
  have lp : ∀ x, 0 ≤ g * G.len x := fun x => mul_nonneg hg (G.len_nonneg x)
  have Λb : ∀ i, ∑ x, (if loc L n (G.τ x) = i then g * G.len x else 0) ≤ g * (6 * M) := fun i => by
    have e : ∑ x, (if loc L n (G.τ x) = i then g * G.len x else 0) = g * ∑ x, (if loc L n (G.τ x) = i then G.len x else 0) := by
      rw [mul_sum]; exact sum_congr rfl fun x _ => by split_ifs <;> simp
    rw [e]
    refine mul_le_mul_of_nonneg_left ((cell_len L0 n p i).trans ?_) hg
    have a1 : L / n ≤ 2 * M := by rw [div_le_iff₀ n0]; linarith
    have a2 := δle.trans (min_le_right δ₀ M)
    linarith
  have bd := fun i m => cellW_bounds (6 * M * n / L + α) lp (fun x => frc L n (G.τ x)) (fun x => loc L n (G.τ x)) i m
  have ex : ∀ m : ℤ, -((2 * π) ^ 2 * (6 * M * n / L + α) * (m:ℝ) ^ 2) / 2 = -((2 * π) ^ 2 * (6 * M * n / L + α) / 2 * (m:ℝ) ^ 2) := fun m => by ring
  simp only [ex] at bd
  refine HJ n J J0 hJ hJn _ ((2 * π) ^ 2 * (6 * M * n / L + α) / 2) (by positivity) (by gcongr) (fun i m => cellW_neg _ _ _ _ _ _) (fun i m => ?_) fun i m => ?_
  · refine le_trans (mul_le_mul_of_nonneg_right (exp_le_exp.2 ?_) (exp_pos _).le) (bd i m).1
    linarith [Λb i]
  · exact (bd i m).2.trans (mul_le_mul_of_nonneg_right (exp_le_exp.2 (Λb i)) (exp_pos _).le)

/-- Lower bound of the modes of the pin test. -/
lemma Sm_ge (hL : 0 < L) {n : ℕ} [NeZero n] {J k m : ℕ} (hk : 1 ≤ k) (hkm : k ≤ m) (hm : m ≤ 2 * k) (hn : 24 * k ≤ n) (J0 : 0 < J)
    (hJ : 8 * k * J ≤ n) (hJ' : n ≤ 16 * k * J) : α ^ 2 / 4 ≤ Sm L (pinTest L (Qr α n) (vt n J)) m := by
  have pi0 := pi_pos
  have n0 : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
  have m1 : 1 ≤ m := hk.trans hkm
  have m0 : (0:ℝ) < m := by exact_mod_cast m1
  have mn : (12:ℝ) * m ≤ n := by exact_mod_cast (by omega : 12 * m ≤ n)
  rw [pin_modes hL (by omega)]
  have near := (abs_le.1 (ringC_hat_near (N := n) (n := m) (by omega) (by omega))).1
  have c1 : (n:ℝ) / (4 * m) ≤ ringChat n m := by
    have e1 : 1 / (2 * ((m:ℝ) / n)) = n / (4 * m) + n / (4 * m) := by field_simp; norm_num
    have e2 : 3 ≤ (n:ℝ) / (4 * m) := by rw [le_div_iff₀ (by positivity)]; linarith
    linarith
  have s1 : 2 * m / n ≤ sin (π * m / n) := by
    have := Real.mul_le_sin (x := π * m / n) (by positivity) (by rw [div_le_iff₀ n0]; nlinarith)
    refine le_trans (le_of_eq ?_) this; field_simp
  have p1 : 1 / 2 ≤ sin (π * m / n) * ringChat n m := by
    refine le_trans (le_of_eq ?_) (mul_le_mul s1 c1 (by positivity) (le_trans (by positivity) s1))
    field_simp; norm_num
  have p2 : 1 ≤ 4 * sin (π * m / n) ^ 2 * ringChat n m ^ 2 := by nlinarith
  have u : 1 / 16 ≤ U2 n (vt n J) m := by
    have j8 : 8 * J ≤ n := by nlinarith
    refine le_trans ?_ (vt_modes j8 J0 (m := m) (by nlinarith))
    have : (1:ℝ) / 4 ≤ 4 * m * J / n := by
      rw [le_div_iff₀ n0]
      have a : (n:ℝ) ≤ 16 * k * J := by exact_mod_cast hJ'
      have b : (k:ℝ) * J ≤ m * J := by exact_mod_cast Nat.mul_le_mul_right J hkm
      linarith
    nlinarith
  calc α ^ 2 / 4 = 4 * α ^ 2 * 1 * (1 / 16) := by ring
    _ ≤ _ := by gcongr

set_option maxHeartbeats 1600000 in
/-- **Theorem 9.5 (T3).**  Resistive side, from Corollary 8.3 for `d = α`: part 4 of `MainStatement`. -/
theorem resistive (hα : 0 < α) (hα1 : α < 1) (hg : 0 ≤ g) (hM : 0 < M) (hκ : 0 ≤ κ) (H : RingFreeze α) :
    ∀ ε > 0, ∃ w₀ > 0, ∀ L > 0, ∀ k ≥ 1, freq L k ≤ w₀ → ∀ r, Tendsto (fun K => rK α g M κ L K k) atTop (𝓝 r) → 1 - ε ≤ r := by
  intro ε hε
  have pi0 := pi_pos
  set cA := α / (2 * π) + M with hcA
  have cA0 : 0 < cA := by positivity
  set σ := α ^ 2 * ε ^ 2 / (64 * π * cA) with hσ
  have σ0 : 0 < σ := by positivity
  obtain ⟨C, C0, HF⟩ := free_side (κ := κ) hα hM hκ
  obtain ⟨J₀, HD⟩ := dual_bound hα hα1 hg hM H (η := σ / (16 * π ^ 2)) (by positivity)
  obtain ⟨J₁, hJ₁⟩ := exists_nat_ge (8 * C / σ)
  obtain ⟨Jm, hJm⟩ : ∃ Jm, Jm = J₀ + J₁ + 3 := ⟨_, rfl⟩
  have Jm0 : (0:ℝ) < Jm := by exact_mod_cast (by omega : 0 < Jm)
  refine ⟨min (1 / 2) (min (α * ε / (16 * π * M)) (1 / (4 * M * Jm))), by positivity, fun L hL k hk hw r hr => ?_⟩
  by_contra hc
  push Not at hc
  have h : JP α g M κ L := ⟨hα, hg, hM, hκ, hL⟩
  have k0 : (1:ℝ) ≤ k := by exact_mod_cast hk
  have w1 := hw.trans (min_le_left _ _)
  have w2 := hw.trans ((min_le_right _ _).trans (min_le_left _ _))
  have w3 := hw.trans ((min_le_right _ _).trans (min_le_right _ _))
  -- the pins
  have big : 8 * k * Jm + 1 ≤ L / M := by
    unfold freq at w3
    rw [div_le_div_iff₀ hL (by positivity)] at w3
    rw [le_div_iff₀ hM]
    have kJ : (1:ℝ) ≤ k * Jm := by
      have : (1:ℝ) ≤ Jm := by exact_mod_cast (by omega : 1 ≤ Jm)
      nlinarith
    have := mul_le_mul_of_nonneg_right Real.pi_gt_three.le (by positivity : 0 ≤ 8 * M * (k * Jm))
    nlinarith [mul_le_mul_of_nonneg_left kJ hM.le]
  set n := ⌊L / M⌋₊ with hn
  have nl : (n:ℝ) ≤ L / M := Nat.floor_le (by positivity)
  have nu : L / M < n + 1 := Nat.lt_floor_add_one _
  have nJ : 8 * k * Jm ≤ n := by
    have : (8 * k * Jm : ℝ) < n := by linarith
    exact_mod_cast this.le
  have n24 : 24 * k ≤ n := le_trans (by nlinarith) nJ
  have : NeZero n := ⟨by omega⟩
  have n0 : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
  have L1 : M * n ≤ L := by rwa [le_div_iff₀ hM, mul_comm] at nl
  have L2 : L ≤ 2 * M * n := by
    rw [div_lt_iff₀ hM] at nu
    have : (1:ℝ) ≤ n := by exact_mod_cast NeZero.pos n
    nlinarith
  obtain ⟨J, hJ⟩ : ∃ J, J = n / (8 * k) := ⟨_, rfl⟩
  have JJ : Jm ≤ J := by rw [hJ, Nat.le_div_iff_mul_le (by omega)]; linarith
  have Ju : 8 * k * J ≤ n := by rw [hJ]; exact Nat.mul_div_le n (8 * k)
  have Jl : n ≤ 16 * k * J := by
    have a := Nat.lt_mul_div_succ n (by omega : 0 < 8 * k)
    rw [← hJ] at a
    have : 1 ≤ J := by omega
    nlinarith
  have J0 : 0 < J := by omega
  have J8 : 8 * J ≤ n := le_trans (by nlinarith) Ju
  have J1 : (0:ℝ) < J := by exact_mod_cast J0
  -- the inputs
  obtain ⟨P, hP, P0, -⟩ := tendsto_PK hα hg hM hκ hL
  set v' := vt n J with hv'
  have vn : ∑ i, v' i = 0 := vt_neutral J8 J0
  have T2 := var_lower' h hP v' (HD h n J L1 L2 J0 (by omega) J8)
  set v := pinTest L (Qr α n) v' with hv
  have Fr := HF g L h n (by omega) L1 L2 v' vn
  have V2 : C * ∑ i, v' i ^ 2 ≤ σ / 4 := by
    refine (mul_le_mul_of_nonneg_left (vt_sq J8 J0) C0).trans ?_
    have : (J₁:ℝ) ≤ J := by exact_mod_cast (by omega : J₁ ≤ J)
    rw [div_le_iff₀ σ0] at hJ₁
    rw [mul_div_assoc', div_le_iff₀ J1]; nlinarith
  -- the difference
  set G : ℕ → ℝ := fun j => 2 / L * (Sm L v (j + 1) * (1 / A α M κ (freq L (j + 1)))) with hG
  set E : ℕ → ℝ := fun j => 2 / L * (Sm L v (j + 1) * P (j + 1)) with hE
  have AP : ∀ j, 0 < A α M κ (freq L (j + 1)) := fun j => by
    have : 0 < freq L (j + 1) := by unfold freq; positivity
    unfold A; positivity
  have S0 : ∀ j, 0 ≤ Sm L v j := Sm_nonneg v
  have G0 : ∀ j, 0 ≤ G j := fun j => by have := S0 (j + 1); have := AP j; positivity
  have E0 : ∀ j, 0 ≤ E j := fun j => by have := S0 (j + 1); have := P0 (j + 1) (by omega); positivity
  have EG : ∀ j, E j ≤ G j := fun j => by
    have := P_le h hP (k := j + 1) (by omega)
    exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left this (S0 _)) (by positivity)
  have Gb : ∀ K, ∑ j ∈ range K, G j ≤ 4 * π ^ 2 * ringQ (Qr α n) v' v' + C * ∑ i, v' i ^ 2 := fun K => by
    refine le_trans ?_ (Fr (K + 1))
    rw [sum_range_succ']
    refine le_add_of_nonneg_right ?_
    have := S0 0
    have : 0 ≤ A α M κ (freq L 0) := by unfold A; positivity
    positivity
  have Gs : Summable G := summable_of_sum_range_le G0 Gb
  have Gt := Real.tsum_le_of_sum_range_le G0 Gb
  have Es : Summable E := Summable.of_nonneg_of_le E0 EG Gs
  have Et : ∑' j, E j = 2 / L * ∑' j, ((ptTests L).co v (j + 1, false) ^ 2 + (ptTests L).co v (j + 1, true) ^ 2) * P (j + 1) := by
    rw [← tsum_mul_left]; rfl
  rw [← Et] at T2
  have small : ∑' j, (G j - E j) ≤ σ / 2 := by
    rw [Gs.tsum_sub Es]
    have : 4 * π ^ 2 * (σ / (16 * π ^ 2)) = σ / 4 := by field_simp; norm_num
    linarith
  -- step 5
  have f0 : 0 < freq L k := by unfold freq; positivity
  have re : r = α / (2 * π) * freq L k * P k := by
    refine tendsto_nhds_unique hr ?_
    have := (hP k hk).const_mul (α / (2 * π) * |freq L k|)
    rw [show α / (2 * π) * freq L k * P k = α / (2 * π) * |freq L k| * P k by rw [abs_of_pos f0]]
    exact this
  have r0 : 0 ≤ r := by rw [re]; have := P0 k hk; positivity
  have ε1 : ε < 1 := by linarith
  have mono := lemma_9_3 hα hg hM hκ hL hP
  obtain ⟨q, hq⟩ : ∃ q, q = ⌊ε * k / 2⌋₊ := ⟨_, rfl⟩
  have q1 : (q:ℝ) ≤ ε * k / 2 := by rw [hq]; exact Nat.floor_le (by positivity)
  have q2 : ε * k / 2 < q + 1 := by rw [hq]; exact Nat.lt_floor_add_one _
  have each : ∀ i ∈ range (q + 1), α ^ 2 * ε / (32 * π * cA * k) ≤ G (k - 1 + i) - E (k - 1 + i) := by
    intro i hi
    rw [mem_range] at hi
    have hi' : (i:ℝ) ≤ q := by exact_mod_cast (by omega : i ≤ q)
    obtain ⟨m, hm⟩ : ∃ m, m = k + i := ⟨_, rfl⟩
    have me : k - 1 + i + 1 = m := by omega
    have mr : (m:ℝ) = k + i := by rw [hm]; push_cast; ring
    have m0 : (0:ℝ) < m := by rw [mr]; positivity
    have m2 : (m:ℝ) ≤ (1 + ε / 2) * k := by rw [mr]; linarith
    have m2' : m ≤ 2 * k := by
      have : (m:ℝ) ≤ 2 * k := by nlinarith
      exact_mod_cast this
    have fm : freq L m = (m:ℝ) / k * freq L k := by unfold freq; field_simp
    have fm0 : 0 < freq L m := by unfold freq; positivity
    have fm2 : freq L m ≤ 2 * freq L k := by
      rw [fm]; refine mul_le_mul_of_nonneg_right ?_ f0.le
      rw [div_le_iff₀ (by positivity)]; exact_mod_cast m2'
    have Pm := P0 m (by omega)
    have Pmk : P m ≤ P k := mono (Set.mem_Ici.2 hk) (Set.mem_Ici.2 (by omega)) (by omega)
    -- `r(w_m) ≤ 1 - ε/2`
    have rm : α / (2 * π) * freq L m * P m ≤ 1 - ε / 2 := by
      calc α / (2 * π) * freq L m * P m ≤ α / (2 * π) * freq L m * P k := mul_le_mul_of_nonneg_left Pmk (by positivity)
        _ = (m:ℝ) / k * r := by rw [fm, re]; ring
        _ ≤ (1 + ε / 2) * (1 - ε) := mul_le_mul (by rw [div_le_iff₀ (by positivity)]; exact m2) hc.le r0 (by positivity)
        _ ≤ _ := by nlinarith
    have Ab : A α M κ (freq L m) ≤ α / (2 * π) * freq L m + M * freq L m ^ 2 := by
      unfold A; rw [abs_of_pos fm0]
      have : α / (2 * π) * freq L m / (1 + κ * freq L m) ≤ α / (2 * π) * freq L m := div_le_self (by positivity) (by nlinarith [mul_nonneg hκ fm0.le])
      linarith
    have AP' : A α M κ (freq L m) * P m ≤ 1 - ε / 4 := by
      have e1 : M * freq L m ^ 2 * P m = 2 * π * M / α * freq L m * (α / (2 * π) * freq L m * P m) := by field_simp
      have e2 : 2 * π * M / α * freq L m ≤ ε / 4 := by
        calc _ ≤ 2 * π * M / α * (2 * (α * ε / (16 * π * M))) := by
              refine mul_le_mul_of_nonneg_left (fm2.trans ?_) (by positivity)
              linarith
          _ = _ := by field_simp; norm_num
      have rm0 : 0 ≤ α / (2 * π) * freq L m * P m := by positivity
      have e3 : 2 * π * M / α * freq L m * (α / (2 * π) * freq L m * P m) ≤ ε / 4 * 1 :=
        mul_le_mul e2 (by linarith) rm0 (by positivity)
      calc _ ≤ (α / (2 * π) * freq L m + M * freq L m ^ 2) * P m := mul_le_mul_of_nonneg_right Ab Pm
        _ = α / (2 * π) * freq L m * P m + M * freq L m ^ 2 * P m := by ring
        _ ≤ _ := by rw [e1]; linarith
    have Am : 0 < A α M κ (freq L m) := by rw [← me]; exact AP _
    have Ac : A α M κ (freq L m) ≤ 4 * π * k / L * cA := by
      have f1 : freq L m ≤ 1 := by linarith
      have f2 : 2 * freq L k = 4 * π * k / L := by unfold freq; ring
      calc _ ≤ freq L m * cA := by refine Ab.trans ?_; rw [hcA]; nlinarith [mul_nonneg hM.le fm0.le]
        _ ≤ _ := mul_le_mul_of_nonneg_right (by rw [← f2]; exact fm2) cA0.le
    have inv : ε / 4 / (4 * π * k / L * cA) ≤ 1 / A α M κ (freq L m) - P m := by
      have : 1 / A α M κ (freq L m) - P m = (1 - A α M κ (freq L m) * P m) / A α M κ (freq L m) := by field_simp
      rw [this]
      exact div_le_div₀ (by linarith) (by linarith) Am Ac
    have Sg := Sm_ge (α := α) hL hk (by omega : k ≤ m) m2' n24 J0 Ju Jl
    simp only [hG, hE, me]
    calc α ^ 2 * ε / (32 * π * cA * k) = 2 / L * (α ^ 2 / 4 * (ε / 4 / (4 * π * k / L * cA))) := by field_simp; norm_num
      _ ≤ 2 / L * (Sm L v m * (1 / A α M κ (freq L m) - P m)) := by
          refine mul_le_mul_of_nonneg_left (mul_le_mul Sg inv (by positivity) (S0 m)) (by positivity)
      _ = _ := by ring
  have low := sum_le_sum each
  rw [sum_const, card_range, nsmul_eq_mul] at low
  have Ds : Summable fun j => G j - E j := Gs.sub Es
  have sub : ∑ i ∈ range (q + 1), (G (k - 1 + i) - E (k - 1 + i)) ≤ ∑' j, (G j - E j) := by
    have := Ds.sum_le_tsum ((range (q + 1)).image fun i => k - 1 + i) fun j _ => sub_nonneg.2 (EG j)
    rwa [sum_image fun a _ b _ hab => Nat.add_left_cancel hab] at this
  have fin : σ < ((q + 1 : ℕ):ℝ) * (α ^ 2 * ε / (32 * π * cA * k)) := by
    have : σ = ε * k / 2 * (α ^ 2 * ε / (32 * π * cA * k)) := by rw [hσ]; field_simp; norm_num
    rw [this]; push_cast
    exact mul_lt_mul_of_pos_right q2 (by positivity)
  linarith

end Schmid.Lat
