import Schmid.SubGrid
import Schmid.TestCells
import Schmid.CellFunction

/-!
# Upper bound of Theorem 9.4 at fixed scale

The family: `p` points in each cell of `S₀ = Idx c N (n+1)`, `R = N b^{n+1}` cells on the circle, with the test
`tst` of `TestCells.lean`; all times are moved by `L/2`, so that they lie in `(0, L)`.
`hypB`  : hypothesis (B) of Proposition 4.1, from `cov_upper`.
`ratio` : hypothesis (H), from Lemma 9.2, with a constant that depends neither on `p` nor on `n`, `ℓ`, `L`.
-/

namespace Schmid.Disc

open Finset Real Junction Lat Schmid.Scale Schmid.Kernel

variable {α g M κ L ℓ : ℝ} {c N n p q R : ℕ} [NeZero c] [NeZero N] [NeZero p] [NeZero R]

/-- The conclusion of `cov_upper` at one scale. -/
def CovB (h : JP α g M κ L) (ℓ c₁ K : ℝ) (R : ℕ) [NeZero R] : Prop :=
  ∀ {ι : Type} [Fintype ι] (c : ι → ZMod R) (s : ι → ℝ), (∀ j, 0 ≤ s j ∧ s j ≤ 1) →
    (∀ j s, 0 ≤ s → s ≤ 1 → c₁ ≤ sin (π * (((c j).val + s) / R)) ^ 2) → ∀ u : ι → ℝ, ∑ j, u j = 0 →
    (ptTests L).form h (∑ j, u j • Finsupp.single (tm L (L / (π * ℓ)) (((c j).val + s j) / R)) 1)
        (∑ j, u j • Finsupp.single (tm L (L / (π * ℓ)) (((c j).val + s j) / R)) 1) ≤
      2 / α * ∑ i, ∑ i', (∑ j ∈ cell c i, u j) * (∑ j ∈ cell c i', u j) * ringK R i i' + K * star c s u

/-- Position of a point of `S₀`. -/
noncomputable def pt0 (e : ZMod R) (s : ℝ) : ℝ := ((e.val:ℝ) + s) / R

/-- Left end of the interval `y` of the cell `x`, moved by `L/2`. -/
noncomputable def lft (L ℓ : ℝ) (c N n p : ℕ) [NeZero c] [NeZero N] (σ : Idx c N n × Fin p) : ℝ :=
  tm L (L / (π * ℓ)) (((emb c N n σ.1).val + (σ.2 : ℝ) / p) / (lev c N n : ℕ)) + L / 2
/-- Right end. -/
noncomputable def rgt (L ℓ : ℝ) (c N n p : ℕ) [NeZero c] [NeZero N] (σ : Idx c N n × Fin p) : ℝ :=
  tm L (L / (π * ℓ)) (((emb c N n σ.1).val + ((σ.2 : ℝ) + 1) / p) / (lev c N n : ℕ)) + L / 2

/-- The test, moved by `L/2`. -/
noncomputable def tsS (L ℓ : ℝ) (R q : ℕ) [NeZero R] : ℝ →₀ ℝ := ∑ θ : Mid R q, rho R q θ • Finsupp.single (tth L ℓ θ + L / 2) 1

/-- Its cell masses. -/
noncomputable def rr (R q : ℕ) [NeZero R] : ZMod R → ℝ := pushR (fun θ : Mid R q => θ.1) (rho R q)

omit [NeZero c] [NeZero N] [NeZero p] in
lemma rr_sum (hR : R = 4 * q) : ∑ i, rr R q i = 0 := by unfold rr; rw [sum_pushR, rho_sum hR]

omit [NeZero c] [NeZero N] [NeZero p] in
lemma rr_abs (i : ZMod R) : |rr R q i| ≤ 1 / R := by
  unfold rr
  by_cases h : ∃ θ : Mid R q, θ.1 = i
  · obtain ⟨θ, rfl⟩ := h
    have := pushR_inj (e := fun θ : Mid R q => θ.1) Subtype.val_injective (rho R q) θ
    rw [this, rho_abs]
  · push Not at h
    rw [pushR_out _ _ h, abs_zero]; positivity

/-- The margin of the cells of `S₀`. -/
lemma emb_sin (x : Idx c N (n + 1)) {s : ℝ} (h0 : 0 ≤ s) (h1 : s ≤ 1) :
    (0 < (((emb c N (n + 1) x).val:ℝ) + s) / (lev c N (n + 1) : ℕ) ∧ (((emb c N (n + 1) x).val:ℝ) + s) / (lev c N (n + 1) : ℕ) < 1) ∧
    1 / (4 * (N:ℝ) ^ 2) ≤ sin (π * ((((emb c N (n + 1) x).val:ℝ) + s) / (lev c N (n + 1) : ℕ))) ^ 2 := by
  obtain ⟨a, b⟩ := emb_range n x
  have a' : (lev c N (n + 1) : ℝ) ≤ 4 * N * (emb c N (n + 1) x).val := by exact_mod_cast a
  have b' : 4 * (N:ℝ) * ((emb c N (n + 1) x).val + 1) + lev c N (n + 1) ≤ 4 * N * lev c N (n + 1) := by exact_mod_cast b
  have R0 : (0:ℝ) < lev c N (n + 1) := by exact_mod_cast lev_pos (c := c) (N := N) (n + 1)
  have N0 : (0:ℝ) < N := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne N)
  generalize ((emb c N (n + 1) x).val : ℝ) = v at *
  generalize (lev c N (n + 1) : ℝ) = R at *
  have x1 : 1 / (4 * (N:ℝ)) ≤ (v + s) / R := by
    rw [div_le_div_iff₀ (by positivity) R0]; nlinarith
  have x2 : (v + s) / R ≤ 1 - 1 / (4 * N) := by
    rw [div_le_iff₀ R0, sub_mul, one_mul, div_mul_eq_mul_div, one_mul, le_sub_iff_add_le, ← le_sub_iff_add_le', div_le_iff₀ (by positivity)]
    nlinarith
  have d0 : 0 < 1 / (4 * (N:ℝ)) := by positivity
  refine ⟨⟨d0.trans_le x1, by linarith⟩, ?_⟩
  refine le_trans (le_of_eq ?_) (sin_ge d0.le x1 x2)
  field_simp

omit [NeZero p] in
lemma fr (y : Fin p) : 0 ≤ (y:ℝ) / p ∧ ((y:ℝ) + 1) / p ≤ 1 ∧ (y:ℝ) / p ≤ ((y:ℝ) + 1) / p ∧ (y:ℝ) / p ≤ 1 := by
  have p0 : (0:ℝ) < p := by exact_mod_cast (Nat.zero_le _).trans_lt y.2
  have : (y:ℝ) + 1 ≤ p := by exact_mod_cast y.2
  refine ⟨by positivity, (div_le_one p0).2 this, div_le_div_of_nonneg_right (by linarith) p0.le, (div_le_one p0).2 (by linarith)⟩

/-- The noise matrix. -/
noncomputable def GG (K : ℝ) (p : ℕ) (y y' : Fin p) : ℝ := 2 * K * (1 + min ((y:ℝ) / p) ((y':ℝ) / p))

omit [NeZero p] in
lemma GG_facts {K : ℝ} (hK : 0 ≤ K) : (∀ y y', GG K p y y' = GG K p y' y) ∧
    (∀ u : Fin p → ℝ, 0 ≤ ∑ y, ∑ y', u y * u y' * GG K p y y') ∧ ∀ y y', GG K p y y' ≤ 4 * K := by
  refine ⟨fun y y' => by unfold GG; rw [min_comm], fun u => ?_, fun y y' => ?_⟩
  · have := noise_nonneg (univ : Finset (Fin p)) (fun y => (y:ℝ) / p) u fun y _ => (fr y).1
    unfold noise at this
    refine (mul_nonneg (by positivity : 0 ≤ 2 * K) this).trans_eq ?_
    rw [mul_sum]
    refine sum_congr rfl fun y _ => ?_
    rw [mul_sum]
    exact sum_congr rfl fun y' _ => by unfold GG; ring
  · have := (min_le_left ((y:ℝ) / p) ((y':ℝ) / p)).trans (fr y).2.2.2
    unfold GG; nlinarith

/-- **Hypothesis (B).** -/
theorem hypB (h : JP α g M κ L) {c₁ K : ℝ} (hK : 0 ≤ K) (hc2 : c₁ ≤ 1 / 2) (hc : c₁ ≤ 1 / (4 * (N:ℝ) ^ 2))
    (hR : lev c N (n + 1) = 4 * q) (H : CovB h ℓ c₁ K (lev c N (n + 1))) (Q : Idx c N (n + 1) × Fin p → ℝ) (t : ℝ)
    (h0 : ∑ σ, Q σ + t * ∑ x, rr (lev c N (n + 1)) q x = 0) :
    (ptTests L).form h (place (ptTests L) (lft L ℓ c N (n + 1) p) (tsS L ℓ (lev c N (n + 1)) q) (Q, t))
        (place (ptTests L) (lft L ℓ c N (n + 1) p) (tsS L ℓ (lev c N (n + 1)) q) (Q, t)) ≤
      ringB (lev c N (n + 1)) (1 / α) (fun _ _ => 0) (pushR (emb c N (n + 1)) (fun x => ∑ y, Q (x, y)) + t • rr (lev c N (n + 1)) q)
          (pushR (emb c N (n + 1)) (fun x => ∑ y, Q (x, y)) + t • rr (lev c N (n + 1)) q)
        + ∑ x, ∑ y, ∑ y', Q (x, y) * Q (x, y') * GG K p y y' + t ^ 2 * (3 * K / lev c N (n + 1)) := by
  classical
  have R0 : (0:ℝ) < lev c N (n + 1) := by exact_mod_cast lev_pos (c := c) (N := N) (n + 1)
  set R := lev c N (n + 1) with hRdef
  set e := emb c N (n + 1) with he
  have ei : Function.Injective e := emb_inj c N (n + 1)
  let cc : (Idx c N (n + 1) × Fin p) ⊕ Mid R q → ZMod R := Sum.elim (fun σ => e σ.1) fun θ => θ.1
  let s : (Idx c N (n + 1) × Fin p) ⊕ Mid R q → ℝ := Sum.elim (fun σ => (σ.2:ℝ) / p) fun _ => 1 / 2
  let q1 : (Idx c N (n + 1) × Fin p) ⊕ Mid R q → ℝ := Sum.elim Q fun _ => 0
  let q2 : (Idx c N (n + 1) × Fin p) ⊕ Mid R q → ℝ := Sum.elim (fun _ => 0) fun θ => t * rho R q θ
  have hs : ∀ j, 0 ≤ s j ∧ s j ≤ 1 := by
    rintro (σ | θ)
    · exact ⟨(fr σ.2).1, (fr σ.2).2.2.2⟩
    · simp only [s, Sum.elim_inr]; norm_num
  have hx : ∀ j s, 0 ≤ s → s ≤ 1 → c₁ ≤ sin (π * (((cc j).val + s) / R)) ^ 2 := by
    rintro (σ | θ) s s0 s1
    · exact hc.trans (emb_sin σ.1 s0 s1).2
    · obtain ⟨a, b⟩ := θ.2
      have a' : (q:ℝ) ≤ θ.1.val := by exact_mod_cast a
      have b' : (θ.1.val:ℝ) + 1 ≤ 3 * q := by exact_mod_cast b
      have Rq : (R:ℝ) = 4 * q := by exact_mod_cast hR
      refine hc2.trans (sin_mid ?_ ?_)
      · simp only [cc, Sum.elim_inr]; rw [le_div_iff₀ R0]; linarith
      · simp only [cc, Sum.elim_inr]; rw [div_le_iff₀ R0]; linarith
  have hu : ∑ j, (q1 j + q2 j) = 0 := by
    rw [sum_add_distrib, Fintype.sum_sum_type, Fintype.sum_sum_type]
    simp only [q1, q2, Sum.elim_inl, Sum.elim_inr, sum_const_zero, add_zero, zero_add]
    rw [← mul_sum, rho_sum hR]; rw [rr_sum hR] at h0; exact h0
  have key := H cc s hs hx (fun j => q1 j + q2 j) hu
  rw [← form_shift h] at key
  have pl : place (ptTests L) (lft L ℓ c N (n + 1) p) (tsS L ℓ R q) (Q, t) =
      ∑ j, (q1 j + q2 j) • Finsupp.single (tm L (L / (π * ℓ)) (((cc j).val + s j) / R) + L / 2) 1 := by
    rw [place_apply, Fintype.sum_sum_type, tsS, smul_sum]
    simp only [q1, q2, Sum.elim_inl, Sum.elim_inr, add_zero, zero_add, mul_smul]
    rfl
  rw [pl]
  refine key.trans ?_
  -- cell masses
  have cm : ∀ i, ∑ j ∈ cell cc i, (q1 j + q2 j) = (pushR e (fun x => ∑ y, Q (x, y)) + t • rr R q) i := by
    intro i
    unfold cell
    rw [sum_filter, Fintype.sum_sum_type, Fintype.sum_prod_type, Pi.add_apply, Pi.smul_apply, smul_eq_mul, rr, pushR, pushR, mul_sum]
    simp only [cc, q1, q2, Sum.elim_inl, Sum.elim_inr, add_zero, zero_add]
    congr 1
    · exact sum_congr rfl fun x _ => by split_ifs <;> simp
    · exact sum_congr rfl fun x _ => by split_ifs <;> simp
  have st := star_add cc s q1 q2 fun j => (hs j).1
  have st1 : 2 * K * Kernel.star cc s q1 = ∑ x, ∑ y, ∑ y', Q (x, y) * Q (x, y') * GG K p y y' := by
    unfold Kernel.star
    rw [Fintype.sum_sum_type]
    simp only [Fintype.sum_sum_type, cc, s, q1, Sum.elim_inl, Sum.elim_inr, mul_zero, zero_mul, ite_self, sum_const_zero, add_zero]
    rw [Fintype.sum_prod_type, mul_sum]
    refine sum_congr rfl fun x _ => ?_
    rw [mul_sum]
    refine sum_congr rfl fun y _ => ?_
    rw [Fintype.sum_prod_type, sum_eq_single x, mul_sum]
    · refine sum_congr rfl fun y' _ => ?_
      simp only [GG, if_true]; ring
    · intro x' _ hx'
      exact sum_eq_zero fun y' _ => ite_eq_right fun hh => hx' (ei hh).symm
    · simp
  have st2 : Kernel.star cc s q2 ≤ t ^ 2 * (3 / 2 / R) := by
    have e1 : Kernel.star cc s q2 = ∑ θ : Mid R q, 3 / 2 * (t * rho R q θ) ^ 2 := by
      unfold Kernel.star
      rw [Fintype.sum_sum_type]
      simp only [Fintype.sum_sum_type, cc, s, q2, Sum.elim_inl, Sum.elim_inr, mul_zero, zero_mul, ite_self, sum_const_zero, zero_add, min_self]
      refine sum_congr rfl fun θ _ => ?_
      rw [sum_eq_single θ (fun θ' _ hh => ite_eq_right fun h' => hh (Subtype.ext h').symm) (by simp)]
      split_ifs with hh
      · ring
      · exact absurd rfl hh
    have e2 : ∀ θ : Mid R q, 3 / 2 * (t * rho R q θ) ^ 2 = 3 / 2 * t ^ 2 * (1 / R) ^ 2 := fun θ => by
      rw [mul_pow, ← sq_abs (rho R q θ), rho_abs]; ring
    rw [e1, sum_congr rfl fun θ _ => e2 θ, sum_const, nsmul_eq_mul, card_univ]
    have cd : (Fintype.card (Mid R q) : ℝ) ≤ R := by
      have := Fintype.card_subtype_le fun i : ZMod R => q ≤ i.val ∧ i.val < 3 * q
      rw [ZMod.card] at this; exact_mod_cast this
    calc _ ≤ (R:ℝ) * (3 / 2 * t ^ 2 * (1 / R) ^ 2) := mul_le_mul_of_nonneg_right cd (by positivity)
      _ = _ := by field_simp
  rw [ringB_form]
  simp only [cm, add_zero]
  have k1 := mul_le_mul_of_nonneg_left st hK
  have k2 := mul_le_mul_of_nonneg_left st2 (by positivity : 0 ≤ 2 * K)
  have r1 : 2 * (1 / α) = 2 / α := by ring
  have r2 : t ^ 2 * (3 * K / R) = 2 * K * (t ^ 2 * (3 / 2 / R)) := by ring
  rw [r1, r2]
  linarith

/-- Lengths of the intervals. -/
lemma len_facts (hL : 0 < L) (hℓ : 0 < ℓ) (hLℓ : 4 * ℓ ≤ L) (h1 : (lev c N (n + 1) : ℝ) ≤ ℓ) (h2 : ℓ ≤ 4 * c * lev c N (n + 1)) :
    (∀ σ, 0 < rgt L ℓ c N (n + 1) p σ - lft L ℓ c N (n + 1) p σ) ∧
    (∀ σ, rgt L ℓ c N (n + 1) p σ - lft L ℓ c N (n + 1) p σ ≤ 16 * π * c * N ^ 2 / p) ∧
    (∀ σ, 0 ≤ lft L ℓ c N (n + 1) p σ ∧ rgt L ℓ c N (n + 1) p σ ≤ L) ∧
    (∀ σ σ', σ ≠ σ' → rgt L ℓ c N (n + 1) p σ ≤ lft L ℓ c N (n + 1) p σ' ∨ rgt L ℓ c N (n + 1) p σ' ≤ lft L ℓ c N (n + 1) p σ) ∧
    ∀ x, π ≤ ∑ y, (rgt L ℓ c N (n + 1) p (x, y) - lft L ℓ c N (n + 1) p (x, y)) ∧
      ∑ y, (rgt L ℓ c N (n + 1) p (x, y) - lft L ℓ c N (n + 1) p (x, y)) ≤ 16 * π * c * N ^ 2 := by
  have pi0 := pi_pos
  have R0 : (0:ℝ) < lev c N (n + 1) := by exact_mod_cast lev_pos (c := c) (N := N) (n + 1)
  have N0 : (0:ℝ) < N := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne N)
  have p0 : (0:ℝ) < p := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne p)
  set B := L / (π * ℓ) with hB
  have B1 : 1 ≤ B := by rw [hB, le_div_iff₀ (by positivity)]; nlinarith [Real.pi_le_four]
  have LB : L / B = π * ℓ := by rw [hB]; field_simp
  -- differences inside a cell
  have D : ∀ (x : Idx c N (n + 1)) s s', 0 ≤ s → s ≤ s' → s' ≤ 1 →
      π * (s' - s) ≤ tm L B ((((emb c N (n + 1) x).val:ℝ) + s') / (lev c N (n + 1) : ℕ)) - tm L B ((((emb c N (n + 1) x).val:ℝ) + s) / (lev c N (n + 1) : ℕ)) ∧
      tm L B ((((emb c N (n + 1) x).val:ℝ) + s') / (lev c N (n + 1) : ℕ)) - tm L B ((((emb c N (n + 1) x).val:ℝ) + s) / (lev c N (n + 1) : ℕ)) ≤ 16 * π * c * N ^ 2 * (s' - s) := by
    intro x s s' h0 h01 h3
    have m : (((emb c N (n + 1) x).val:ℝ) + s) / (lev c N (n + 1) : ℕ) ≤ (((emb c N (n + 1) x).val:ℝ) + s') / (lev c N (n + 1) : ℕ) :=
      div_le_div_of_nonneg_right (by linarith) R0.le
    have a1 := (emb_sin x h0 (h01.trans h3)).1.1
    have a2 := (emb_sin x (h0.trans h01) h3).1.2
    have g1 := tm_ge hL B1 a1 m a2
    have g2 := tm_le hL B1 (c₁ := 1 / (4 * (N:ℝ) ^ 2)) (by positivity) a1 m a2 fun z z1 z2 => by
      rw [div_le_iff₀ R0] at z1
      rw [le_div_iff₀ R0] at z2
      have := (emb_sin x (s := z * (lev c N (n + 1) : ℕ) - (emb c N (n + 1) x).val) (by linarith) (by linarith)).2
      rwa [add_sub_cancel, mul_div_cancel_right₀ _ R0.ne'] at this
    rw [LB, ← sub_div, add_sub_add_left_eq_sub] at g1 g2
    have ds : 0 ≤ s' - s := by linarith
    constructor
    · refine le_trans ?_ g1
      rw [mul_div_assoc', le_div_iff₀ R0]
      nlinarith [mul_nonneg pi0.le ds]
    · refine g2.trans ?_
      rw [div_div_eq_mul_div, div_one, mul_div_assoc', div_le_iff₀ R0]
      have := mul_le_mul_of_nonneg_left h2 (by positivity : 0 ≤ 4 * π * (N:ℝ) ^ 2 * (s' - s))
      linarith
  have dy : ∀ y : Fin p, ((y:ℝ) + 1) / p - (y:ℝ) / p = 1 / p := fun y => by ring
  have dd : ∀ σ : Idx c N (n + 1) × Fin p, rgt L ℓ c N (n + 1) p σ - lft L ℓ c N (n + 1) p σ =
      tm L B ((((emb c N (n + 1) σ.1).val:ℝ) + ((σ.2:ℝ) + 1) / p) / (lev c N (n + 1) : ℕ)) - tm L B ((((emb c N (n + 1) σ.1).val:ℝ) + (σ.2:ℝ) / p) / (lev c N (n + 1) : ℕ)) := fun σ => by
    unfold rgt lft; ring
  have D' := fun σ : Idx c N (n + 1) × Fin p => D σ.1 _ _ (fr σ.2).1 (fr σ.2).2.2.1 (fr σ.2).2.1
  simp only [dy, ← dd] at D'
  refine ⟨fun σ => lt_of_lt_of_le (by positivity) (D' σ).1, fun σ => (D' σ).2.trans_eq (by ring), fun σ => ⟨?_, ?_⟩, ?_, fun x => ?_⟩
  · have := (tm_range (B := B) hL (((emb c N (n + 1) σ.1).val + (σ.2 : ℝ) / p) / (lev c N (n + 1) : ℕ))).1
    unfold lft; linarith
  · have := (tm_range (B := B) hL (((emb c N (n + 1) σ.1).val + ((σ.2 : ℝ) + 1) / p) / (lev c N (n + 1) : ℕ))).2
    unfold rgt; linarith
  · have less : ∀ σ σ' : Idx c N (n + 1) × Fin p, ((emb c N (n + 1) σ.1).val:ℝ) + ((σ.2:ℝ) + 1) / p ≤ (emb c N (n + 1) σ'.1).val + (σ'.2:ℝ) / p →
        rgt L ℓ c N (n + 1) p σ ≤ lft L ℓ c N (n + 1) p σ' := fun σ σ' hh => by
      have := tm_ge hL B1 (emb_sin σ.1 ((fr σ.2).1.trans (fr σ.2).2.2.1) (fr σ.2).2.1).1.1 (div_le_div_of_nonneg_right hh R0.le)
        (emb_sin σ'.1 (fr σ'.2).1 (fr σ'.2).2.2.2).1.2
      have m0 : 0 ≤ L / B * ((((emb c N (n + 1) σ'.1).val:ℝ) + (σ'.2:ℝ) / p) / (lev c N (n + 1) : ℕ) - (((emb c N (n + 1) σ.1).val:ℝ) + ((σ.2:ℝ) + 1) / p) / (lev c N (n + 1) : ℕ)) :=
        mul_nonneg (by rw [LB]; positivity) (sub_nonneg.2 (div_le_div_of_nonneg_right hh R0.le))
      unfold rgt lft; linarith
    rintro ⟨x, y⟩ ⟨x', y'⟩ hne
    rcases lt_trichotomy (emb c N (n + 1) x).val (emb c N (n + 1) x').val with hh | hh | hh
    · left; refine less _ _ ?_
      have : ((emb c N (n + 1) x).val:ℝ) + 1 ≤ (emb c N (n + 1) x').val := by exact_mod_cast hh
      simp only []; linarith [(fr y).2.1, (fr y').1]
    · have hx : x = x' := emb_inj c N (n + 1) (ZMod.val_injective _ hh)
      subst hx
      rcases lt_trichotomy y y' with hy | hy | hy
      · left; refine less _ _ ?_
        have : (y:ℝ) + 1 ≤ y' := by exact_mod_cast hy
        simp only []; linarith [div_le_div_of_nonneg_right this p0.le]
      · exact absurd (by rw [hy]) hne
      · right; refine less _ _ ?_
        have : (y':ℝ) + 1 ≤ y := by exact_mod_cast hy
        simp only []; linarith [div_le_div_of_nonneg_right this p0.le]
    · right; refine less _ _ ?_
      have : ((emb c N (n + 1) x').val:ℝ) + 1 ≤ (emb c N (n + 1) x).val := by exact_mod_cast hh
      simp only []; linarith [(fr y').2.1, (fr y).1]
  · have tel : ∑ y : Fin p, (rgt L ℓ c N (n + 1) p (x, y) - lft L ℓ c N (n + 1) p (x, y)) =
        tm L B ((((emb c N (n + 1) x).val:ℝ) + 1) / (lev c N (n + 1) : ℕ)) - tm L B ((((emb c N (n + 1) x).val:ℝ) + 0) / (lev c N (n + 1) : ℕ)) := by
      let F : ℕ → ℝ := fun j => tm L B ((((emb c N (n + 1) x).val:ℝ) + (j:ℝ) / p) / (lev c N (n + 1) : ℕ))
      have : ∀ y : Fin p, rgt L ℓ c N (n + 1) p (x, y) - lft L ℓ c N (n + 1) p (x, y) = F (y + 1) - F y := fun y => by
        rw [dd]; simp only [F]; push_cast; rfl
      rw [sum_congr rfl fun y _ => this y, Fin.sum_univ_eq_sum_range fun j => F (j + 1) - F j, sum_range_sub]
      simp only [F, Nat.cast_zero, zero_div, div_self p0.ne']
    have := D x 0 1 le_rfl zero_le_one le_rfl
    rw [tel]; simpa using this

/-- The constant of (H). -/
noncomputable def kH (g K Λ : ℝ) : ℝ := max 1 (max (2 * exp (4 * K)) ((2 * exp (g * Λ + 4 * K / 2) / (g * π)) ^ 2))

/-- **Hypothesis (H).** -/
theorem ratio (hg : 0 < g) {K Λ : ℝ} (hK : 0 ≤ K) (l : Fin p → ℝ) (hl : ∀ y, 0 < l y) (h1 : π ≤ ∑ y, l y) (h2 : ∑ y, l y ≤ Λ) :
    (∀ m, 1 ≤ m → cellF (GG K p) (fun y => bes (g * l y)) m ^ 2 ≤
      kH g K Λ * (cellF (GG K p) (fun y => bes (g * l y)) (m - 1) * cellF (GG K p) (fun y => bes (g * l y)) (m + 1))) ∧
    cellF (GG K p) (fun y => bes (g * l y)) 0 ^ 2 ≤ kH g K Λ * cellF (GG K p) (fun y => bes (g * l y)) 1 ^ 2 := by
  classical
  obtain ⟨sG, pG, bG⟩ := GG_facts (p := p) hK
  have l0 : ∀ y, 0 ≤ g * l y := fun y => (mul_pos hg (hl y)).le
  have pi0 := pi_pos
  have F0 : ∀ m, 0 ≤ cellF (GG K p) (fun y => bes (g * l y)) m := fun m =>
    tsum_nonneg fun q => by
      split_ifs
      · exact mul_nonneg (prod_nonneg fun y _ => bes_nonneg (l0 y) _) (exp_pos _).le
      · exact le_rfl
  constructor
  · intro m hm
    refine (cell_ratio l0 sG pG bG hm).trans ?_
    exact mul_le_mul_of_nonneg_right ((le_max_left _ _).trans (le_max_right _ _)) (mul_nonneg (F0 _) (F0 _))
  · have e : ∑ y, g * l y = g * ∑ y, l y := (mul_sum _ _ _).symm
    have S0 : 0 < ∑ y, g * l y := by rw [e]; exact mul_pos hg (pi0.trans_le h1)
    obtain ⟨z0, z1⟩ := cell_zero l0 sG pG bG S0
    have c1 : 2 * exp (∑ y, g * l y + 4 * K / 2) / (∑ y, g * l y) ≤ 2 * exp (g * Λ + 4 * K / 2) / (g * π) := by
      rw [e]; gcongr
    have z2 := z1.trans (mul_le_mul_of_nonneg_right c1 (F0 1))
    calc _ ≤ (2 * exp (g * Λ + 4 * K / 2) / (g * π) * cellF (GG K p) (fun y => bes (g * l y)) 1) ^ 2 := pow_le_pow_left₀ z0 z2 2
      _ = (2 * exp (g * Λ + 4 * K / 2) / (g * π)) ^ 2 * cellF (GG K p) (fun y => bes (g * l y)) 1 ^ 2 := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right ((le_max_right _ _).trans (le_max_right _ _)) (sq_nonneg _)

end Schmid.Disc
