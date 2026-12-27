import Schmid.LogSin
import Schmid.Hilbert

/-!
# Pairs of points in far cells

The estimate shared by the change of scale (R4), sites to cells (P2) and Lemma 9.1.
-/

namespace Schmid.Kernel

open Finset

section cells
variable {ι : Type*} [Fintype ι] {κ : Type*} [DecidableEq κ]

/-- The points in cell `i`. -/
def cell (c : ι → κ) (i : κ) : Finset ι := univ.filter fun k => c k = i

lemma mem_cell {c : ι → κ} {i : κ} {k : ι} : k ∈ cell c i ↔ c k = i := by simp [cell]

variable [Fintype κ]

lemma sum_cell (c : ι → κ) (F : ι → ℝ) : ∑ k, F k = ∑ i, ∑ k ∈ cell c i, F k :=
  (Finset.sum_fiberwise univ c F).symm

lemma sum_cells (c : ι → κ) (F : ι → ι → ℝ) :
    ∑ k, ∑ l, F k l = ∑ i, ∑ j, ∑ k ∈ cell c i, ∑ l ∈ cell c j, F k l := by
  rw [sum_cell c]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_comm (s := univ (α := κ))]
  exact Finset.sum_congr rfl fun k _ => sum_cell c _

lemma star_eq (c : ι → κ) (s u : ι → ℝ) : star c s u = ∑ i, noise (cell c i) s u := by
  unfold star noise
  rw [sum_cell c]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun k hk => ?_
  rw [mem_cell] at hk
  rw [cell, Finset.sum_filter]
  exact Finset.sum_congr rfl fun l _ => by rw [hk]; simp only [eq_comm]

omit [Fintype ι] in
/-- Charge and first moment are controlled by the noise. -/
lemma moment_le [DecidableEq ι] (S : Finset ι) (s q : ι → ℝ) (hs : ∀ k ∈ S, 0 ≤ s k ∧ s k ≤ 1) :
    (∑ k ∈ S, q k * s k) ^ 2 + (∑ k ∈ S, q k) ^ 2 ≤ noise S s q := by
  have h := (abel_aux s q id (ℓ := 1) zero_le_one _ S 0 1 rfl zero_le_one hs
    (fun x y _ _ _ _ => by simp)).2
  have h2 := sq_add_form_le S s q (le_refl (0:ℝ))
  simp only [id, sub_zero, one_pow, one_mul] at h
  linarith

end cells

/-! ### Sums over `ℤ/M` -/

lemma sum_zmod (M : ℕ) [NeZero M] (f : ℕ → ℝ) : ∑ r : ZMod M, f r.val = ∑ n ∈ range M, f n := by
  refine Finset.sum_nbij' (fun r => r.val) (fun n => (n : ZMod M)) ?_ ?_ ?_ ?_ ?_
  · intro r _; exact Finset.mem_range.2 (ZMod.val_lt r)
  · intro n _; exact Finset.mem_univ _
  · intro r _; exact ZMod.natCast_zmod_val r
  · intro n hn; exact ZMod.val_natCast_of_lt (Finset.mem_range.1 hn)
  · intro r _; rfl

lemma sum_inv_sq (m : ℕ) :
    ∑ n ∈ range (m + 2), (if 2 ≤ n then 1 / (n : ℝ) ^ 2 else 0) ≤ 1 - 1 / ((m : ℝ) + 1) := by
  induction m with
  | zero => simp [Finset.sum_range_succ]
  | succ m ih =>
    rw [Finset.sum_range_succ, ite_eq_left (by omega)]
    have : 1 / (((m + 2 : ℕ) : ℝ)) ^ 2 ≤ 1 / ((m:ℝ) + 1) - 1 / ((m:ℝ) + 1 + 1) := by
      have hm : (0:ℝ) ≤ m := Nat.cast_nonneg m
      rw [div_sub_div _ _ (by positivity) (by positivity), div_le_div_iff₀ (by positivity) (by positivity)]
      push_cast; nlinarith
    push_cast at this ih ⊢
    linarith

/-- Equal or neighbouring cells, in terms of the difference. -/
def Near {M : ℕ} (r : ZMod M) : Prop := r = 0 ∨ r = 1 ∨ r = -1

instance {M : ℕ} (r : ZMod M) : Decidable (Near r) := by unfold Near; infer_instance

lemma val_neg' {M : ℕ} [NeZero M] {r : ZMod M} (hr : r ≠ 0) : ((-r).val : ℝ) = M - r.val := by
  rw [ZMod.neg_val, ite_eq_right hr, Nat.cast_sub (ZMod.val_lt r).le]

lemma near_neg {M : ℕ} {r : ZMod M} : Near (-r) ↔ Near r := by
  unfold Near; rw [neg_eq_zero, neg_inj, neg_eq_iff_eq_neg]; tauto

lemma far_val {M : ℕ} [NeZero M] {r : ZMod M} (hr : ¬ Near r) : 2 ≤ r.val := by
  by_contra h
  apply hr
  have h1 : r.val = 0 ∨ r.val = 1 := by omega
  rcases h1 with h1 | h1
  · left; rw [← ZMod.natCast_zmod_val r, h1]; simp
  · right; left; rw [← ZMod.natCast_zmod_val r, h1]; simp

/-- The decay weight, `≥ 1/ρ²` with `ρ` the cyclic distance. -/
noncomputable def farW {M : ℕ} (r : ZMod M) : ℝ :=
  if Near r then 0 else 1 / (r.val : ℝ) ^ 2 + 1 / ((-r).val : ℝ) ^ 2

lemma farW_nonneg {M : ℕ} (r : ZMod M) : 0 ≤ farW r := by
  unfold farW; split_ifs <;> positivity

lemma sum_farW (M : ℕ) [NeZero M] (hM : 2 ≤ M) : ∑ r : ZMod M, farW r ≤ 2 := by
  have h1 : ∑ r : ZMod M, (if 2 ≤ r.val then 1 / (r.val : ℝ) ^ 2 else 0) ≤ 1 := by
    rw [sum_zmod M (fun n => if 2 ≤ n then 1 / (n : ℝ) ^ 2 else 0)]
    obtain ⟨m, rfl⟩ : ∃ m, M = m + 2 := ⟨M - 2, by omega⟩
    refine (sum_inv_sq m).trans ?_
    have : (0:ℝ) ≤ 1 / ((m:ℝ) + 1) := by positivity
    linarith
  have h2 : ∑ r : ZMod M, (if 2 ≤ (-r).val then 1 / ((-r).val : ℝ) ^ 2 else 0) ≤ 1 := by
    exact (Equiv.sum_comp (Equiv.neg (ZMod M))
      (fun r => if 2 ≤ r.val then 1 / (r.val : ℝ) ^ 2 else 0)).trans_le h1
  calc _ ≤ ∑ r : ZMod M, ((if 2 ≤ r.val then 1 / (r.val : ℝ) ^ 2 else 0)
        + (if 2 ≤ (-r).val then 1 / ((-r).val : ℝ) ^ 2 else 0)) := by
        refine Finset.sum_le_sum fun r _ => ?_
        unfold farW
        split_ifs with h a b b a b b
        all_goals try positivity
        · exact le_rfl
        · exact absurd (far_val (mt near_neg.1 h)) b
        · exact absurd (far_val h) a
        · exact absurd (far_val h) a
    _ ≤ 2 := by rw [Finset.sum_add_distrib]; linarith

/-- Schur's test for a kernel depending on the difference of cells. -/
lemma schur_cells (M : ℕ) [NeZero M] (A : ZMod M → ℝ) (N : ZMod M → ℝ) :
    ∑ i, ∑ j, A (i - j) * (N i + N j) = 2 * (∑ r, A r) * ∑ i, N i := by
  have h1 : ∑ i, ∑ j, A (i - j) * N i = (∑ r, A r) * ∑ i, N i := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_mul, sum_sub_left']
  have h2 : ∑ i, ∑ j, A (i - j) * N j = (∑ r, A r) * ∑ i, N i := by
    rw [Finset.sum_comm, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_mul, sum_sub_right']
  simp only [mul_add, Finset.sum_add_distrib, h1, h2]; ring

/-! ### The linear part -/

lemma dLam_val (M : ℕ) (r : ZMod M) : dLam M r.val = -(Real.pi / M * ct M r) := rfl

lemma dLam_one (M : ℕ) [NeZero M] (hM : 4 ≤ M) {r : ZMod M} (hr : r = 1 ∨ r = -1) :
    |dLam M r.val| ≤ Real.pi / 2 := by
  have hM' : (4:ℝ) ≤ M := by exact_mod_cast hM
  have h1 : (1 : ZMod M).val = 1 := by
    have : Fact (1 < M) := ⟨by omega⟩
    exact ZMod.val_one M
  have hne : (1 : ZMod M) ≠ 0 := fun h => by rw [h] at h1; simp at h1
  have key : (1:ℝ) ≤ r.val ∧ (r.val : ℝ) ≤ M - 1 := by
    rcases hr with rfl | rfl
    · rw [h1]; push_cast; constructor <;> linarith
    · rw [val_neg' hne, h1]; push_cast; constructor <;> linarith
  simpa using dLam_abs one_pos key.1 key.2

lemma hilbert_far (M : ℕ) [NeZero M] (hM : 4 ≤ M) (x y : ZMod M → ℝ) :
    |∑ i, ∑ j, x i * y j * (if Near (i - j) then 0 else dLam M (i - j).val)| ≤
      Real.pi * (∑ i, x i ^ 2 + ∑ i, y i ^ 2) := by
  have hM' : (4:ℝ) ≤ M := by exact_mod_cast hM
  have h11 : (1 : ZMod M) ≠ -1 := by
    have : Fact (1 < M) := ⟨by omega⟩
    intro h
    have h1 : (1 : ZMod M).val = 1 := ZMod.val_one M
    have hne : (1 : ZMod M) ≠ 0 := fun h => by rw [h] at h1; simp at h1
    have h2 := val_neg' hne
    rw [← h, h1] at h2; push_cast at h2; linarith
  have hnb : ∀ e : ZMod M, e = 1 ∨ e = -1 →
      |∑ i, ∑ j, x i * y j * (if i - j = e then dLam M e.val else 0)| ≤
        Real.pi / 4 * (∑ i, x i ^ 2 + ∑ i, y i ^ 2) := by
    intro e he
    have e1 : ∀ i, ∑ j, x i * y j * (if i - j = e then dLam M e.val else 0) =
        x i * y (i - e) * dLam M e.val := by
      intro i
      rw [Finset.sum_eq_single (i - e)]
      · simp
      · intro j _ hj
        rw [ite_eq_right (fun h => hj (by rw [← h]; abel)), mul_zero]
      · simp
    rw [Finset.sum_congr rfl fun i _ => e1 i, ← Finset.sum_mul, abs_mul]
    have h3 : |∑ i, x i * y (i - e)| ≤ 1 / 2 * (∑ i, x i ^ 2 + ∑ i, y i ^ 2) := by
      rw [← sum_sub_right' (fun i => y i ^ 2) e, ← Finset.sum_add_distrib, Finset.mul_sum]
      refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun i _ => ?_)
      rw [abs_le]
      constructor <;> nlinarith [sq_nonneg (x i + y (i - e)), sq_nonneg (x i - y (i - e))]
    calc _ ≤ 1 / 2 * (∑ i, x i ^ 2 + ∑ i, y i ^ 2) * (Real.pi / 2) :=
          mul_le_mul h3 (dLam_one M hM he) (abs_nonneg _) (by positivity)
      _ = _ := by ring
  have e : ∑ i, ∑ j, x i * y j * (if Near (i - j) then 0 else dLam M (i - j).val) =
      -(∑ i, ∑ j, x i * y j * (Real.pi / M * ct M (i - j)))
      - (∑ i, ∑ j, x i * y j * (if i - j = 1 then dLam M (1 : ZMod M).val else 0))
      - ∑ i, ∑ j, x i * y j * (if i - j = -1 then dLam M (-1 : ZMod M).val else 0) := by
    rw [← Finset.sum_neg_distrib, ← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_neg_distrib, ← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    generalize i - j = r
    have h0 : (1 : ZMod M) ≠ 0 := fun h => h11 (by rw [h, neg_zero])
    by_cases r0 : r = 0
    · subst r0
      rw [ite_eq_left (show Near (0 : ZMod M) from Or.inl rfl), ite_eq_right (Ne.symm h0),
        ite_eq_right (fun h => h0 (neg_eq_zero.1 h.symm)), ct_zero]; ring
    · by_cases r1 : r = 1
      · subst r1
        rw [ite_eq_left (show Near (1 : ZMod M) from Or.inr (Or.inl rfl)), ite_eq_left rfl, ite_eq_right h11, dLam_val]; ring
      · by_cases r2 : r = -1
        · subst r2
          rw [ite_eq_left (show Near (-1 : ZMod M) from Or.inr (Or.inr rfl)), ite_eq_right (Ne.symm h11), ite_eq_left rfl,
            dLam_val]; ring
        · rw [ite_eq_right (by unfold Near; tauto), ite_eq_right r1, ite_eq_right r2, dLam_val]; ring
  rw [e]
  have a := abs_le.1 (hilbert_bilin M (by omega) x y)
  have b := abs_le.1 (hnb 1 (Or.inl rfl))
  have c := abs_le.1 (hnb (-1) (Or.inr rfl))
  rw [abs_le]
  constructor <;> linarith [a.1, a.2, b.1, b.2, c.1, c.2]

/-! ### The estimate -/

lemma LamP_cells (M : ℕ) [NeZero M] (i j : ZMod M) (h : ℝ) :
    LamP M ((i - j).val + h) = LamP M ((i.val : ℝ) - j.val + h) := by
  obtain ⟨z, hz⟩ := val_sub_int M i j
  rw [hz, show (i.val : ℝ) - j.val + z * M + h = (i.val : ℝ) - j.val + h + z * M by ring,
    LamP_add_int (by exact_mod_cast NeZero.ne M)]

/-- The remainder for one far pair of cells. -/
lemma far_pair {ι : Type*} [DecidableEq ι] (M : ℕ) [NeZero M] (S S' : Finset ι) (s u : ι → ℝ)
    (hs : ∀ k, 0 ≤ s k ∧ s k ≤ 1) {r : ZMod M} (hr : ¬ Near r) :
    |∑ k ∈ S, ∑ l ∈ S', u k * u l * (LamP M (r.val + (s k - s l)) - LamP M r.val
        - dLam M r.val * (s k - s l))| ≤ Real.pi ^ 2 * farW r * (noise S s u + noise S' s u) := by
  have hr0 : r ≠ 0 := fun h => hr (Or.inl h)
  have h2 : (2:ℝ) ≤ r.val := by exact_mod_cast far_val hr
  have h3 : (2:ℝ) ≤ M - r.val := by
    rw [← val_neg' hr0]; exact_mod_cast far_val (mt near_neg.1 hr)
  obtain ⟨m, hm⟩ : ∃ m : ℝ, m = min (r.val : ℝ) (M - r.val) := ⟨_, rfl⟩
  have m1 : m ≤ r.val := hm ▸ min_le_left _ _
  have m2 : m ≤ M - r.val := hm ▸ min_le_right _ _
  have m3 : 2 ≤ m := hm ▸ le_min h2 h3
  have hW : 1 / m ^ 2 ≤ farW r := by
    rw [farW, ite_eq_right hr, val_neg' hr0]
    rcases min_choice (r.val : ℝ) (M - r.val) with h | h <;> rw [hm, h]
    · have : (0:ℝ) ≤ 1 / (M - r.val) ^ 2 := by positivity
      linarith
    · have : (0:ℝ) ≤ 1 / (r.val : ℝ) ^ 2 := by positivity
      linarith
  have hG : Real.pi ^ 2 / (4 * (m - 1) ^ 2) ≤ Real.pi ^ 2 * farW r := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left hW (sq_nonneg _))
    rw [mul_one_div]
    gcongr; nlinarith
  obtain ⟨ρ, hρ⟩ : ∃ ρ : ℝ, ρ = r.val := ⟨_, rfl⟩
  rw [← hρ] at m1 m2 ⊢
  have hI : ∀ h ∈ Set.Icc (-1:ℝ) 1, ρ + h ∈ Set.Icc (m - 1) (M - (m - 1)) := fun h hh =>
    ⟨by linarith [hh.1], by linarith [hh.2]⟩
  have hl : ∀ x ∈ Set.Icc (-1:ℝ) 1, ∀ y ∈ Set.Icc (-1:ℝ) 1,
      |(dLam M (ρ + x) - dLam M ρ) - (dLam M (ρ + y) - dLam M ρ)| ≤ Real.pi ^ 2 * farW r * |x - y| := by
    intro x hx y hy
    have := dLam_lip (P := M) (d := m - 1) (by linarith) (hI x hx) (hI y hy)
    rw [show ρ + x - (ρ + y) = x - y by ring] at this
    rw [show (dLam M (ρ + x) - dLam M ρ) - (dLam M (ρ + y) - dLam M ρ) =
      dLam M (ρ + x) - dLam M (ρ + y) by ring]
    exact this.trans (mul_le_mul_of_nonneg_right hG (abs_nonneg _))
  refine diff_kernel S S' s u s u (fun h => LamP M (ρ + h) - LamP M ρ - dLam M ρ * h)
    (fun h => dLam M (ρ + h) - dLam M ρ) (a := 0) (L := 1)
    (mul_nonneg (sq_nonneg _) (farW_nonneg r)) le_rfl zero_le_one le_rfl
    (fun k _ => by simpa using hs k) (fun k _ => by simpa using hs k) (by simp) ?_ ?_ hl
  · intro h hh
    have hp := hI h hh
    have d1 : HasDerivAt (fun h => LamP M (ρ + h)) (dLam M (ρ + h)) h := by
      have := (hasDerivAt_LamP (P := M) (t := ρ + h) (by linarith [hp.1]) (by linarith [hp.2])).comp h
        ((hasDerivAt_id h).const_add ρ)
      exact this.congr_deriv (by simp)
    have d2 := (d1.sub_const (LamP M ρ)).sub ((hasDerivAt_id h).const_mul (dLam M ρ))
    exact d2.congr_deriv (by ring)
  · intro h hh
    have := hl h hh 0 (by constructor <;> norm_num)
    simp only [add_zero, sub_self, sub_zero] at this
    refine this.trans ?_
    have h1 : |h| ≤ 1 := abs_le.2 hh
    exact mul_le_of_le_one_right (mul_nonneg (sq_nonneg _) (farW_nonneg r)) h1

theorem far_bound' (M : ℕ) [NeZero M] (hM : 4 ≤ M) {ι : Type*} [Fintype ι]
    (c : ι → ZMod M) (s u : ι → ℝ) (hs : ∀ k, 0 ≤ s k ∧ s k ≤ 1) :
    |∑ k, ∑ l, if Near (c k - c l) then 0 else
        u k * u l * (LamP M (((c k).val + s k) - ((c l).val + s l)) - LamP M ((c k).val - (c l).val))|
      ≤ 50 * star c s u := by
  classical
  obtain ⟨Q, hQ⟩ : ∃ Q : ZMod M → ℝ, Q = fun i => ∑ k ∈ cell c i, u k := ⟨_, rfl⟩
  obtain ⟨X, hX⟩ : ∃ X : ZMod M → ℝ, X = fun i => ∑ k ∈ cell c i, u k * s k := ⟨_, rfl⟩
  obtain ⟨N, hN⟩ : ∃ N : ZMod M → ℝ, N = fun i => noise (cell c i) s u := ⟨_, rfl⟩
  obtain ⟨E, hE⟩ : ∃ E : ZMod M → ZMod M → ℝ, E = fun i j => if Near (i - j) then 0 else
      ∑ k ∈ cell c i, ∑ l ∈ cell c j, u k * u l * (LamP M ((i - j).val + (s k - s l))
        - LamP M (i - j).val - dLam M (i - j).val * (s k - s l)) := ⟨_, rfl⟩
  have e1 : (∑ k, ∑ l, if Near (c k - c l) then 0 else
      u k * u l * (LamP M (((c k).val + s k) - ((c l).val + s l)) - LamP M ((c k).val - (c l).val))) =
      ∑ i, ∑ j, E i j
      + (∑ i, ∑ j, X i * Q j * (if Near (i - j) then 0 else dLam M (i - j).val)
        - ∑ i, ∑ j, Q i * X j * (if Near (i - j) then 0 else dLam M (i - j).val)) := by
    rw [sum_cells c, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    by_cases hn : Near (i - j)
    · rw [hE]; simp only [ite_eq_left hn, mul_zero, sub_self, add_zero]
      refine Finset.sum_eq_zero fun k hk => Finset.sum_eq_zero fun l hl => ?_
      rw [mem_cell] at hk hl; rw [hk, hl, ite_eq_left hn]
    · rw [hE, hX, hQ]; simp only [ite_eq_right hn]
      rw [Finset.sum_mul_sum, Finset.sum_mul_sum, Finset.sum_mul, Finset.sum_mul,
        ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun k hk => ?_
      rw [Finset.sum_mul, Finset.sum_mul, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun l hl => ?_
      rw [mem_cell] at hk hl
      have p1 := LamP_cells M i j (s k - s l)
      have p2 := LamP_cells M i j 0
      rw [add_zero, add_zero] at p2
      rw [hk, hl, ite_eq_right hn, p1, p2,
        show (i.val : ℝ) + s k - (j.val + s l) = (i.val : ℝ) - j.val + (s k - s l) by ring]
      ring
  have hNs : star c s u = ∑ i, N i := by rw [hN]; exact star_eq c s u
  have hN0 : ∀ i, X i ^ 2 + Q i ^ 2 ≤ N i := fun i => by
    rw [hX, hQ, hN]; exact moment_le _ s u fun k _ => hs k
  have hNn : 0 ≤ ∑ i, N i := Finset.sum_nonneg fun i _ => by nlinarith [hN0 i, sq_nonneg (X i), sq_nonneg (Q i)]
  have hXQ : ∑ i, X i ^ 2 + ∑ i, Q i ^ 2 ≤ ∑ i, N i := by
    rw [← Finset.sum_add_distrib]; exact Finset.sum_le_sum fun i _ => hN0 i
  have b1 : |∑ i, ∑ j, E i j| ≤ 4 * Real.pi ^ 2 * ∑ i, N i := by
    calc _ ≤ ∑ i, ∑ j, |E i j| := (Finset.abs_sum_le_sum_abs _ _).trans
          (Finset.sum_le_sum fun i _ => Finset.abs_sum_le_sum_abs _ _)
      _ ≤ ∑ i, ∑ j, (Real.pi ^ 2 * farW (i - j)) * (N i + N j) := by
          refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
          rw [hE, hN]
          by_cases hn : Near (i - j)
          · simp [ite_eq_left hn, farW]
          · simp only [ite_eq_right hn]
            exact far_pair M _ _ s u hs hn
      _ = 2 * (∑ r : ZMod M, Real.pi ^ 2 * farW r) * ∑ i, N i :=
          schur_cells M (fun r => Real.pi ^ 2 * farW r) N
      _ ≤ _ := by
          rw [← Finset.mul_sum]
          have := sum_farW M (by omega)
          have := mul_le_mul_of_nonneg_left this (sq_nonneg Real.pi)
          exact mul_le_mul_of_nonneg_right (by linarith) hNn
  have b2 := abs_le.1 (hilbert_far M hM X Q)
  have b3 := abs_le.1 (hilbert_far M hM Q X)
  have hpi := Real.pi_lt_d2
  have hpi0 := Real.pi_pos
  have b4 := mul_le_mul_of_nonneg_left hXQ hpi0.le
  have b5 : 4 * Real.pi ^ 2 + 2 * Real.pi ≤ 50 := by nlinarith
  have b6 := mul_le_mul_of_nonneg_right b5 hNn
  have b1 := abs_le.1 b1
  rw [e1, hNs, abs_le]
  constructor <;> linarith [b1.1, b1.2, b2.1, b2.2, b3.1, b3.2]

lemma near_iff {M : ℕ} (i j : ZMod M) : Near (i - j) ↔ (i = j ∨ i = j + 1 ∨ j = i + 1) := by
  unfold Near
  rw [sub_eq_zero, sub_eq_iff_eq_add', sub_eq_iff_eq_add']
  constructor <;> rintro (h | h | h)
  · exact Or.inl h
  · exact Or.inr (Or.inl h)
  · right; right; rw [h]; abel
  · exact Or.inl h
  · exact Or.inr (Or.inl h)
  · right; right; rw [h]; abel

end Schmid.Kernel
