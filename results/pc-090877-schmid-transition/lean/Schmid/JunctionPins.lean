import Schmid.Winding
import Schmid.GasLimit

/-!
# Pins and duality for the junction (item T2)

The pins sit at the times `i L/n`.  The energy estimate of Lemma 9.1 (a) for piecewise
linear paths is the hypothesis `EnergyBound` in this file; it is proved in `PinEnergy.lean` (`energy_bound`).

* `cm_bound` : `u(φ)² ≤ C(u,u) · energy(φ)` for a neutral finite charge `u`.
* `junction_lower` : on every grid, `⟨(v·X)²⟩_J ≥ 4π² (v'·Qv' - ⟨(v'·X)²⟩_F)`.
* `var_lower` : the same for `(1/L) ∑_{w≠0} |v̂(w)|² P(w)`, `P` the limit of the literal `P_K`.
-/

namespace Schmid.Lat

open Finset Real Junction Filter Topology Matrix Wind

variable {α g M κ L : ℝ}

/-- `φ` has the Fourier coefficients `c` (up to its mean) and energy `(1/L) ∑_{w≠0} A |φ_w|² ≤ E`. -/
structure HasEnergy (α M κ L : ℝ) (φ : ℝ → ℝ) (E : ℝ) (a₀ : ℝ) (c : ℕ × Bool → ℝ) : Prop where
  series : ∀ t, HasSum (fun k : ℕ => c (k + 1, false) * trig false (freq L (k + 1 : ℕ) * t) +
    c (k + 1, true) * trig true (freq L (k + 1 : ℕ) * t)) (φ t - a₀)
  energy : ∀ K : ℕ, ∑ k ∈ range K, L / 2 * A α M κ (freq L (k + 1 : ℕ)) * (c (k + 1, false) ^ 2 + c (k + 1, true) ^ 2) ≤ E

/-- Action of a finite charge on a path. -/
noncomputable def act (φ : ℝ → ℝ) : (ℝ →₀ ℝ) →ₗ[ℝ] ℝ := Finsupp.linearCombination ℝ φ

theorem cm_bound (h : JP α g M κ L) {φ : ℝ → ℝ} {E a₀ : ℝ} {c : ℕ × Bool → ℝ} (hφ : HasEnergy α M κ L φ E a₀ c)
    {u : ℝ →₀ ℝ} (hu : u ∈ (ptTests L).neutral) : act φ u ^ 2 ≤ (ptTests L).form h u u * E := by
  have hu' : (ptTests L).chg u = 0 := hu
  have s : ∀ u : ℝ →₀ ℝ, HasSum (fun k : ℕ => c (k + 1, false) * (ptTests L).co u (k + 1, false) +
      c (k + 1, true) * (ptTests L).co u (k + 1, true)) (act φ u - a₀ * (ptTests L).chg u) := by
    intro u
    induction u using Finsupp.induction_linear with
    | zero => simp
    | add u w hu hw =>
      have := hu.add hw
      rw [show act φ (u + w) - a₀ * (ptTests L).chg (u + w) = act φ u - a₀ * (ptTests L).chg u +
        (act φ w - a₀ * (ptTests L).chg w) by rw [map_add, map_add]; ring]
      refine this.congr_fun fun k => ?_
      simp only [map_add, Pi.add_apply]; ring
    | single t r =>
      have := (hφ.series t).mul_left r
      have e1 : act φ (Finsupp.single t r) - a₀ * (ptTests L).chg (Finsupp.single t r) = r * (φ t - a₀) := by
        simp [act, ptTests]; ring
      rw [e1]
      refine this.congr_fun fun k => ?_
      simp only [ptTests, Finsupp.linearCombination_single, Pi.smul_apply, smul_eq_mul]; ring
  have s0 := s u
  rw [hu', mul_zero, sub_zero] at s0
  refine le_of_tendsto' (s0.tendsto_sum_nat.pow 2) fun K => ?_
  have L0 := h.hL
  have sp : ∀ k : ℕ, 0 < sig α M κ L (k + 1) := fun k => sig_pos h (by omega)
  have cs := sum_mul_sq_le_sq_mul_sq (range K ×ˢ (univ : Finset Bool))
    (fun p => sig α M κ L (p.1 + 1) * (ptTests L).co u (p.1 + 1, p.2)) fun p => c (p.1 + 1, p.2) / sig α M κ L (p.1 + 1)
  simp only [sum_product, Fintype.sum_bool] at cs
  have f1 : ∀ k : ℕ, ∀ b, sig α M κ L (k + 1) * (ptTests L).co u (k + 1, b) * (c (k + 1, b) / sig α M κ L (k + 1)) =
      c (k + 1, b) * (ptTests L).co u (k + 1, b) := fun k b => by have := (sp k).ne'; field_simp
  simp only [f1] at cs
  have f2 : ∑ k ∈ range K, ((sig α M κ L (k + 1) * (ptTests L).co u (k + 1, true)) ^ 2 +
      (sig α M κ L (k + 1) * (ptTests L).co u (k + 1, false)) ^ 2) ≤ (ptTests L).form h u u := by
    rw [Tests.form_apply, ((ptTests L).pr_summable h u u).tsum_eq_zero_add]
    have := ((summable_nat_add_iff 1).2 ((ptTests L).pr_summable h u u)).sum_le_tsum (range K) fun k _ =>
      (ptTests L).pr_self_nonneg u (k + 1)
    refine le_trans (le_of_eq (sum_congr rfl fun k _ => ?_)) (this.trans (le_add_of_nonneg_left ((ptTests L).pr_self_nonneg u 0)))
    unfold Tests.pr; ring
  have f3 : ∑ k ∈ range K, ((c (k + 1, true) / sig α M κ L (k + 1)) ^ 2 + (c (k + 1, false) / sig α M κ L (k + 1)) ^ 2) ≤ E := by
    refine le_trans (le_of_eq (sum_congr rfl fun k _ => ?_)) (hφ.energy K)
    have hA := A_pos h.hα h.hM h.hκ (freq_pos L0 (k := k + 1) (by omega)).ne'
    rw [div_pow, div_pow, sig_sq_eq h]
    field_simp; ring
  have f4 : ∑ k ∈ range K, (c (k + 1, false) * (ptTests L).co u (k + 1, false) + c (k + 1, true) * (ptTests L).co u (k + 1, true)) =
      ∑ k ∈ range K, (c (k + 1, true) * (ptTests L).co u (k + 1, true) + c (k + 1, false) * (ptTests L).co u (k + 1, false)) :=
    sum_congr rfl fun k _ => add_comm _ _
  rw [f4]
  exact cs.trans (mul_le_mul f2 f3 (sum_nonneg fun k _ => add_nonneg (sq_nonneg _) (sq_nonneg _)) ((ptTests L).form_nonneg h u))

/-! ### Pins on the circle -/

variable {n : ℕ} [NeZero n]

/-- Cell of the time `t`. -/
noncomputable def loc (L : ℝ) (n : ℕ) (t : ℝ) : ZMod n := (⌊t / (L / n)⌋ : ℤ)
/-- Position in the cell. -/
noncomputable def frc (L : ℝ) (n : ℕ) (t : ℝ) : ℝ := Int.fract (t / (L / n))

/-- Linear interpolation of the pinned values. -/
noncomputable def interp (L : ℝ) (y : Fr n → ℝ) (t : ℝ) : ℝ := ext y (loc L n t) + frc L n t * inc y (loc L n t)

/-- Coefficients of the interpolation. -/
noncomputable def hat (L : ℝ) (n : ℕ) (t : ℝ) (j : Fr n) : ℝ :=
  (if loc L n t = j then 1 else 0) + frc L n t * ((if loc L n t + 1 = j then 1 else 0) - if loc L n t = j then 1 else 0)

lemma hat_dot (y : Fr n → ℝ) (t : ℝ) : y ⬝ᵥ hat L n t = interp L y t := by
  have e : y ⬝ᵥ hat L n t = ∑ j : Fr n, (if loc L n t = j then 1 else 0) * y j +
      frc L n t * (∑ j : Fr n, (if loc L n t + 1 = j then 1 else 0) * y j - ∑ j : Fr n, (if loc L n t = j then 1 else 0) * y j) := by
    rw [← sum_sub_distrib, mul_sum, ← sum_add_distrib, dotProduct]
    exact sum_congr rfl fun j _ => by unfold hat; ring
  rw [e, ext_sum, ext_sum]; rfl

/-- Time of the pin `i`. -/
noncomputable def pin (L : ℝ) (n : ℕ) (i : ZMod n) : ℝ := i.val * (L / n)

lemma loc_pin (hL : 0 < L) (i : ZMod n) : loc L n (pin L n i) = i ∧ frc L n (pin L n i) = 0 := by
  have hn : (0:ℝ) < n := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne n)
  have e : pin L n i / (L / n) = ((i.val : ℤ) : ℝ) := by
    unfold pin; rw [mul_div_cancel_right₀ _ (by positivity)]; push_cast; rfl
  unfold loc frc
  rw [e, Int.floor_intCast, Int.fract_intCast]
  exact ⟨by rw [Int.cast_natCast, ZMod.natCast_zmod_val], rfl⟩

lemma interp_pin (hL : 0 < L) (y : Fr n → ℝ) (i : ZMod n) : interp L y (pin L n i) = ext y i := by
  obtain ⟨a, b⟩ := loc_pin hL i
  unfold interp; rw [a, b, zero_mul, add_zero]

/-- The interpolation functional. -/
noncomputable def ev (L : ℝ) (n : ℕ) : (ℝ →₀ ℝ) →ₗ[ℝ] (Fr n → ℝ) := Finsupp.linearCombination ℝ (hat L n)

lemma ev_dot [NeZero n] (y : Fr n → ℝ) (u : ℝ →₀ ℝ) : y ⬝ᵥ ev L n u = act (interp L y) u := by
  induction u using Finsupp.induction_linear with
  | zero => simp
  | add u w hu hw => rw [map_add, dotProduct_add, hu, hw, map_add]
  | single t r =>
    simp only [ev, act, Finsupp.linearCombination_single, dotProduct_smul, hat_dot]

/-- The pin system of the junction on a grid of times `τ`. -/
noncomputable def pinSys (hL : 0 < L) (n : ℕ) [NeZero n] {S : Type} (τ : S → ℝ) : PinSys (ℝ →₀ ℝ) S (Fr n) where
  chg := (ptTests L).chg
  s x := (ptTests L).pt (τ x)
  o i := Finsupp.single (pin L n (i.elim 0 Subtype.val)) 1
  e := ev L n
  chg_s x := (ptTests L).chg_pt _
  chg_o i := (ptTests L).chg_pt _
  e_some i := by
    obtain ⟨a, b⟩ := loc_pin hL (i : ZMod n)
    funext j
    simp only [ev, Finsupp.linearCombination_single, one_smul, Option.elim, hat, a, b, zero_mul, add_zero, Pi.single_apply]
    by_cases h : j = i
    · subst h; simp
    · rw [ite_eq_right h, ite_eq_right fun hh => h (Subtype.ext hh.symm)]
  e_none := by
    obtain ⟨a, b⟩ := loc_pin hL (0 : ZMod n)
    funext j
    simp only [ev, Finsupp.linearCombination_single, one_smul, Option.elim, hat, a, b, zero_mul, add_zero, Pi.zero_apply]
    exact ite_eq_right fun hh => j.2 hh.symm

/-- **The input from Lemma 9.1 (a)** (package 10): the energy of the piecewise linear path with values `y_i` at `i L/n` is
at most `c₀ ∑ dy_i² + (2π)⁻² dy·Q dy`.  In the paper `c₀ = M'/a` and `Q = 2α C_n`. -/
def EnergyBound (α M κ L : ℝ) (n : ℕ) [NeZero n] (c₀ : ℝ) (Q : Matrix (ZMod n) (ZMod n) ℝ) : Prop :=
  ∀ y : Fr n → ℝ, ∃ a₀ c, HasEnergy α M κ L (interp L y) (y ⬝ᵥ Hm c₀ Q *ᵥ y) a₀ c

/-- The pin test `v = -∑_i (Qv')_i (δ_{(i+1)a} - δ_{ia})`. -/
noncomputable def pinTest (L : ℝ) (Q : Matrix (ZMod n) (ZMod n) ℝ) (v' : ZMod n → ℝ) : ℝ →₀ ℝ :=
  -∑ i, (Q *ᵥ v') i • (Finsupp.single (pin L n (i + 1)) 1 - Finsupp.single (pin L n i) 1)

lemma pinTest_neutral (Q : Matrix (ZMod n) (ZMod n) ℝ) (v' : ZMod n → ℝ) : pinTest L Q v' ∈ (ptTests L).neutral := by
  rw [Tests.neutral, LinearMap.mem_ker, pinTest, map_neg, map_sum, neg_eq_zero]
  refine sum_eq_zero fun i _ => ?_
  have := fun t => (ptTests L).chg_pt t
  change ∀ t, (ptTests L).chg (Finsupp.single t 1) = 1 at this
  rw [map_smul, map_sub, this, this, sub_self, smul_zero]

/-- Site functions `F_i` of the dual ring. -/
noncomputable def dualF (L g : ℝ) (n : ℕ) {δ : ℝ} {S : Type} [Fintype S] (G : Grid L δ S) (c₀ : ℝ) : ZMod n → ℤ → ℝ :=
  cellW c₀ (fun x => g * G.len x) (fun x => frc L n (G.τ x)) fun x => loc L n (G.τ x)

/-- **T2 for the junction, on a grid.** -/
theorem junction_lower (h : JP α g M κ L) {δ : ℝ} {S : Type} [Fintype S] (G : Grid L δ S) {c₀ : ℝ} (hc : 0 < c₀)
    {Q : Matrix (ZMod n) (ZMod n) ℝ} (sQ : Qᵀ = Q) (hQ : NeutralPSD Q) (hE : EnergyBound α M κ L n c₀ Q)
    (v' : ZMod n → ℝ) :
    4 * π ^ 2 * (ringQ Q v' v' - gas2 (ringN n) (ringQ Q) (ringJ n) (dualF L g n G c₀) v' /
      gas (ringN n) (ringQ Q) (ringJ n) (dualF L g n G c₀) 0) ≤
      (ptTests L).gasV G h (pinTest L Q v') / (ptTests L).gasN G h 0 := by
  have lp : ∀ x, 0 ≤ g * G.len x := fun x => mul_nonneg h.hg (G.len_nonneg x)
  have key := winding_lower (pinSys h.hL n G.τ) hc sQ hQ lp (cl := fun x => loc L n (G.τ x)) (σ := fun x => frc L n (G.τ x))
    (fun x y => by
      change y ⬝ᵥ ev L n (Finsupp.single (G.τ x) 1) = _
      rw [ev_dot]; simp [act, interp])
    (B := (ptTests L).form h) ((ptTests L).form_symm h) (fun u _ => (ptTests L).form_nonneg h u)
    (fun u hu y => by
      obtain ⟨a₀, c, hy⟩ := hE y
      have := cm_bound h hy (u := u) hu
      rw [← ev_dot] at this
      rw [dotProduct_comm]; exact this)
    (v' := v') (v := pinTest L Q v') (pinTest_neutral Q v') (fun y => by
      change y ⬝ᵥ ev L n (pinTest L Q v') = _
      rw [ev_dot, pinTest, map_neg, map_sum]
      congr 1
      refine sum_congr rfl fun i _ => ?_
      rw [map_smul, map_sub, smul_eq_mul]
      simp only [act, Finsupp.linearCombination_single, one_smul]
      rw [interp_pin h.hL, interp_pin h.hL]; rfl)
  have Np := (ptTests L).gasN_pos G h
  have Rp : 0 < gas (ringN n) (ringQ Q) (ringJ n) (dualF L g n G c₀) 0 := by
    have e := sum_winding Q (dualF L g n G c₀) fun _ => 1
    simp only [mul_one] at e
    have sW : Summable fun k => (pinSys h.hL n G.τ).W (fun x => g * G.len x) (Hm c₀ Q) k :=
      (pinSys h.hL n G.τ).W_summable lp (Hm_posDef hc sQ hQ)
    have sW' := sW
    simp only [W_eq (pinSys h.hL n G.τ) c₀ Q (l := fun x => g * G.len x) (cl := fun x => loc L n (G.τ x))
      (σ := fun x => frc L n (G.τ x)) (fun x y => by
        change y ⬝ᵥ ev L n (Finsupp.single (G.τ x) 1) = _
        rw [ev_dot]; simp [act, interp])] at sW'
    have pos := sW'.tsum_pos (fun k => mul_nonneg (prod_nonneg fun i _ => (cellW_pos _ _ _ _ _ _).le) (exp_pos _).le) 0
      (mul_pos (prod_pos fun i _ => cellW_pos _ _ _ _ _ _) (exp_pos _))
    unfold gas
    simp only [add_zero]
    rw [← e]; exact pos
  change (ptTests L).gasN G h 0 * (4 * π ^ 2 * (ringQ Q v' v' * gas (ringN n) (ringQ Q) (ringJ n) (dualF L g n G c₀) 0 -
    gas2 (ringN n) (ringQ Q) (ringJ n) (dualF L g n G c₀) v')) ≤ gas (ringN n) (ringQ Q) (ringJ n) (dualF L g n G c₀) 0 *
      (ptTests L).gasV G h (pinTest L Q v') at key
  rw [le_div_iff₀ Np]
  refine le_of_mul_le_mul_left ?_ Rp
  refine le_trans (le_of_eq ?_) key
  field_simp

/-- **T2 for the junction.**  If the dual average `⟨(v'·X)²⟩_F` is at most `b` on arbitrarily fine grids, then
`(1/L) ∑_{w≠0} |v̂(w)|² P(w) ≥ 4π² (v'·Qv' - b)` for the pin test `v`. -/
theorem var_lower (h : JP α g M κ L) {P : ℕ → ℝ} (hP : ∀ k ≥ 1, Tendsto (fun K => PK α g M κ L K k) atTop (𝓝 (P k)))
    {c₀ : ℝ} (hc : 0 < c₀) {Q : Matrix (ZMod n) (ZMod n) ℝ} (sQ : Qᵀ = Q) (hQ : NeutralPSD Q)
    (hE : EnergyBound α M κ L n c₀ Q) (v' : ZMod n → ℝ) {b : ℝ}
    (hb : ∀ δ₀ > 0, ∃ δ, 0 < δ ∧ δ ≤ δ₀ ∧ ∃ (S : Type) (_ : Fintype S) (G : Grid L δ S),
      gas2 (ringN n) (ringQ Q) (ringJ n) (dualF L g n G c₀) v' /
        gas (ringN n) (ringQ Q) (ringJ n) (dualF L g n G c₀) 0 ≤ b) :
    4 * π ^ 2 * (ringQ Q v' v' - b) ≤ 2 / L * ∑' k, ((ptTests L).co (pinTest L Q v') (k + 1, false) ^ 2 +
      (ptTests L).co (pinTest L Q v') (k + 1, true) ^ 2) * P (k + 1) := by
  refine le_of_forall_pos_le_add fun ε hε => ?_
  obtain ⟨δ₀, d0, H⟩ := (ptTests L).gas_limit h hP (pinTest_neutral Q v') hε
  obtain ⟨δ, h1, h2, S, _, G, h3⟩ := hb δ₀ d0
  have a := (abs_le.1 (H δ h1 h2 S G)).2
  have c := junction_lower h G hc sQ hQ hE v'
  have p : (0:ℝ) ≤ 4 * π ^ 2 := by positivity
  have := mul_le_mul_of_nonneg_left (sub_le_sub_left h3 (ringQ Q v' v')) p
  linarith

end Schmid.Lat
