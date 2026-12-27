import Schmid.Smooth

/-!
# Pairs of points in equal or neighbouring cells; sites to cells (P2)
-/

namespace Schmid.Kernel

set_option linter.unusedSectionVars false

open Finset

section
variable {ι : Type*} [Fintype ι] {M : ℕ} [NeZero M]

lemma one_facts (hM : 4 ≤ M) : (1 : ZMod M).val = 1 ∧ (1 : ZMod M) ≠ 0 ∧ (1 : ZMod M) ≠ -1 := by
  have h1 : (1 : ZMod M).val = 1 := by
    have : Fact (1 < M) := ⟨by omega⟩
    exact ZMod.val_one M
  have hne : (1 : ZMod M) ≠ 0 := fun h => by rw [h] at h1; simp at h1
  refine ⟨h1, hne, fun h => ?_⟩
  have h2 := val_neg' hne
  have hM' : (4:ℝ) ≤ M := by exact_mod_cast hM
  rw [← h, h1] at h2; push_cast at h2; linarith

/-- The value of a kernel at bounded cyclic distance. -/
lemma LamP_near {t d : ℝ} (hM : 4 ≤ M) (hd : 0 < d) (z : ℤ) (h1 : d ≤ |t - z * M|)
    (h2 : |t - z * M| ≤ 2) : |LamP M t| ≤ 1 + |Real.log (2 * d / Real.pi)| := by
  have hM' : (4:ℝ) ≤ M := by exact_mod_cast hM
  have hM0 : (0:ℝ) < M := by linarith
  have hpi := Real.pi_pos
  have e : LamP M t = LamP M |t - z * M| := by
    have h3 : LamP M t = LamP M (t - z * M) := by
      rw [← LamP_add_int hM0.ne' (t - z * M) z]; congr 1; ring
    rcases abs_choice (t - z * M) with h | h
    · rw [h, h3]
    · rw [h, LamP_neg, h3]
  rw [e]
  generalize |t - z * M| = τ at *
  have hτ : 0 < τ := by linarith
  have h5 : 2 / Real.pi * (Real.pi * τ / M) ≤ Real.sin (Real.pi * τ / M) :=
    Real.mul_le_sin (by positivity) (by rw [div_le_iff₀ hM0]; nlinarith)
  have h6 : Real.sin (Real.pi * τ / M) ≤ Real.pi * τ / M := Real.sin_le (by positivity)
  have h7 : 2 * d / Real.pi ≤ M / Real.pi * Real.sin (Real.pi * τ / M) := by
    calc 2 * d / Real.pi ≤ 2 * τ / Real.pi := by gcongr
      _ = M / Real.pi * (2 / Real.pi * (Real.pi * τ / M)) := by field_simp
      _ ≤ _ := by gcongr
  have h8 : M / Real.pi * Real.sin (Real.pi * τ / M) ≤ 2 := by
    calc _ ≤ M / Real.pi * (Real.pi * τ / M) := by gcongr
      _ = τ := by field_simp
      _ ≤ 2 := h2
  have h9 : 0 < 2 * d / Real.pi := by positivity
  rw [LamP, abs_neg, abs_le]
  have l1 := Real.log_le_log h9 h7
  have l2 := Real.log_le_log (h9.trans_le h7) h8
  have l3 : Real.log 2 ≤ 1 := by have := Real.log_two_lt_d9; linarith
  have l4 := neg_abs_le (Real.log (2 * d / Real.pi))
  have l5 := abs_nonneg (Real.log (2 * d / Real.pi))
  constructor <;> linarith

/-- Neighbouring cells have cyclic distance 0 or 1. -/
lemma near_int {i j : ZMod M} (hM : 4 ≤ M) (h : Near (i - j)) :
    ∃ (z : ℤ) (e : ℝ), (i.val : ℝ) - j.val - z * M = e ∧ |e| ≤ 1 ∧ (i ≠ j → |e| = 1) := by
  obtain ⟨o1, o2, _⟩ := one_facts (M := M) hM
  obtain ⟨z, hz⟩ := val_sub_int M i j
  rcases h with h | h | h
  · refine ⟨-z, 0, ?_, by simp, fun hij => absurd (sub_eq_zero.1 h) hij⟩
    rw [h, ZMod.val_zero] at hz; push_cast at hz ⊢; linarith
  · refine ⟨-z, 1, ?_, by simp, fun _ => by simp⟩
    rw [h, o1] at hz; push_cast at hz ⊢; linarith
  · refine ⟨-z + 1, -1, ?_, by simp, fun _ => by simp⟩
    rw [h, val_neg' o2, o1] at hz; push_cast at hz ⊢; linarith

lemma ringK_near {i j : ZMod M} (hM : 4 ≤ M) (h : Near (i - j)) : |ringK M i j| ≤ 2 := by
  unfold ringK
  split_ifs with hij
  · norm_num
  · obtain ⟨z, e, h1, _, h3⟩ := near_int hM h
    have h3 := h3 hij
    have := LamP_near (t := (i.val : ℝ) - j.val) (d := 1) hM one_pos z (by rw [h1, h3])
      (by rw [h1, h3]; norm_num)
    refine this.trans ?_
    have hpi := Real.pi_pos
    have l : Real.log (2 * 1 / Real.pi) = -Real.log (Real.pi / 2) := by
      rw [← Real.log_inv]; congr 1; field_simp
    have l1 := half_lt_ringC_bound
    have l2 : 0 ≤ Real.log (Real.pi / 2) := Real.log_nonneg (by have := Real.pi_gt_three; linarith)
    rw [l, abs_neg, abs_of_nonneg l2]; linarith

lemma pos_near (hM : 4 ≤ M) {i j : ZMod M} (h : Near (i - j)) {s s' : ℝ} (hs : 0 ≤ s ∧ s ≤ 1)
    (hs' : 0 ≤ s' ∧ s' ≤ 1) : ∃ z : ℤ, |((i.val : ℝ) + s) - (j.val + s') - z * M| ≤ 2 := by
  obtain ⟨z, e, h1, h2, _⟩ := near_int hM h
  refine ⟨z, ?_⟩
  rw [show ((i.val : ℝ) + s) - (j.val + s') - z * M = e + (s - s') by rw [← h1]; ring]
  have : |s - s'| ≤ 1 := abs_le.2 ⟨by linarith [hs.1, hs'.2], by linarith [hs.2, hs'.1]⟩
  exact (abs_add_le _ _).trans (by linarith)

/-- Row sums over near pairs. -/
lemma near_sum (c : ι → ZMod M) (n : ℕ) (hn : ∀ i, (cell c i).card ≤ n) (a : ι → ℝ)
    (ha : ∀ k, 0 ≤ a k) :
    ∑ k, ∑ l, (if Near (c k - c l) then a k else 0) ≤ 3 * n * ∑ k, a k := by
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun k _ => ?_
  have h1 : ∀ e : ZMod M, ∑ l, (if c l = c k - e then a k else 0) ≤ n * a k := by
    intro e
    rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast hn (c k - e)) (ha k)
  calc _ ≤ ∑ l, ((if c l = c k - 0 then a k else 0) + (if c l = c k - 1 then a k else 0)
        + (if c l = c k - (-1) then a k else 0)) := by
        refine Finset.sum_le_sum fun l _ => ?_
        by_cases hk : Near (c k - c l)
        · rw [ite_eq_left hk]
          have := ha k
          rcases hk with h | h | h
          · rw [ite_eq_left (show c l = c k - 0 by rw [← h]; abel)]
            split_ifs <;> linarith
          · rw [ite_eq_left (show c l = c k - 1 by rw [← h]; abel)]
            split_ifs <;> linarith
          · rw [ite_eq_left (show c l = c k - (-1) by rw [← h]; abel)]
            split_ifs <;> linarith
        · rw [ite_eq_right hk]
          have := ha k
          split_ifs <;> linarith
    _ ≤ _ := by
        rw [Finset.sum_add_distrib, Finset.sum_add_distrib]
        linarith [h1 0, h1 1, h1 (-1)]

lemma near_sum' (c : ι → ZMod M) (n : ℕ) (hn : ∀ i, (cell c i).card ≤ n) (a : ι → ℝ)
    (ha : ∀ k, 0 ≤ a k) :
    ∑ k, ∑ l, (if Near (c k - c l) then a l else 0) ≤ 3 * n * ∑ k, a k := by
  rw [Finset.sum_comm]
  refine le_trans (le_of_eq ?_) (near_sum c n hn a ha)
  refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => ?_
  have : Near (c l - c k) ↔ Near (c k - c l) := by rw [← near_neg, neg_sub]
  simp only [this]

/-- A bounded kernel on near pairs. -/
lemma near_form (c : ι → ZMod M) (n : ℕ) (hn : ∀ i, (cell c i).card ≤ n) (D : ι → ι → ℝ) {B : ℝ}
    (hD : ∀ k l, Near (c k - c l) → |D k l| ≤ B) (u v : ι → ℝ) {ε : ℝ} (hε : 0 < ε) :
    |∑ k, ∑ l, (if Near (c k - c l) then u k * v l * D k l else 0)| ≤
      3 * n * (ε * ∑ k, u k ^ 2 + B ^ 2 / ε * ∑ k, v k ^ 2) := by
  calc _ ≤ ∑ k, ∑ l, |if Near (c k - c l) then u k * v l * D k l else 0| :=
        (Finset.abs_sum_le_sum_abs _ _).trans
          (Finset.sum_le_sum fun i _ => Finset.abs_sum_le_sum_abs _ _)
    _ ≤ ∑ k, ∑ l, ((if Near (c k - c l) then ε * u k ^ 2 else 0)
          + (if Near (c k - c l) then B ^ 2 / ε * v l ^ 2 else 0)) := by
        refine Finset.sum_le_sum fun k _ => Finset.sum_le_sum fun l _ => ?_
        split_ifs with h
        · have hB := hD k l h
          have hB0 : 0 ≤ B := (abs_nonneg _).trans hB
          rw [abs_mul, abs_mul]
          have h1 : |u k| * |v l| * |D k l| ≤ |u k| * |v l| * B :=
            mul_le_mul_of_nonneg_left hB (by positivity)
          refine h1.trans ?_
          have h2 : ε * u k ^ 2 + B ^ 2 / ε * v l ^ 2 - 2 * (|u k| * |v l| * B) =
              (ε * |u k| - B * |v l|) ^ 2 / ε := by
            rw [← sq_abs (u k), ← sq_abs (v l)]; field_simp; ring
          have h3 : 0 ≤ (ε * |u k| - B * |v l|) ^ 2 / ε := by positivity
          have h4 : 0 ≤ |u k| * |v l| * B := by positivity
          linarith
        · simp
    _ ≤ _ := by
        simp only [Finset.sum_add_distrib]
        have h1 := near_sum c n hn (fun k => ε * u k ^ 2) (fun k => by positivity)
        have h2 := near_sum' c n hn (fun k => B ^ 2 / ε * v k ^ 2) (fun k => by positivity)
        simp only [← Finset.mul_sum] at h1 h2
        linarith

/-- The noise is at most `2n` times the sum of squares. -/
lemma star_le_sq (c : ι → ZMod M) (n : ℕ) (hn : ∀ i, (cell c i).card ≤ n) (s u : ι → ℝ)
    (hs : ∀ k, 0 ≤ s k ∧ s k ≤ 1) : star c s u ≤ 2 * n * ∑ k, u k ^ 2 := by
  have h1 : ∀ k, ∑ l, (if c l = c k then u k ^ 2 else 0) ≤ n * u k ^ 2 := by
    intro k
    rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast hn (c k)) (sq_nonneg _)
  have h2 : ∑ k, ∑ l, (if c l = c k then u l ^ 2 else 0) ≤ n * ∑ k, u k ^ 2 := by
    rw [Finset.sum_comm, Finset.mul_sum]
    refine Finset.sum_le_sum fun k _ => (le_of_eq ?_).trans (h1 k)
    exact Finset.sum_congr rfl fun l _ => by simp only [eq_comm]
  calc star c s u ≤ ∑ k, ∑ l, ((if c l = c k then u k ^ 2 else 0) + (if c l = c k then u l ^ 2 else 0)) := by
        refine Finset.sum_le_sum fun k _ => Finset.sum_le_sum fun l _ => ?_
        by_cases h : c k = c l
        · rw [ite_eq_left h, ite_eq_left h.symm, ite_eq_left h.symm]
          have m0 : 0 ≤ min (s k) (s l) := le_min (hs k).1 (hs l).1
          have m1 : min (s k) (s l) ≤ 1 := (min_le_left _ _).trans (hs k).2
          have a1 : u k * u l ≤ (u k ^ 2 + u l ^ 2) / 2 := by nlinarith [sq_nonneg (u k - u l)]
          have a2 : 0 ≤ (u k ^ 2 + u l ^ 2) / 2 := by positivity
          nlinarith [mul_le_mul_of_nonneg_left a1 (by linarith : 0 ≤ 1 + min (s k) (s l))]
        · rw [ite_eq_right h, ite_eq_right (Ne.symm h), ite_eq_right (Ne.symm h)]; simp
    _ ≤ _ := by
        simp only [Finset.sum_add_distrib]
        have h3 := Finset.sum_le_sum fun k (_ : k ∈ univ) => h1 k
        rw [← Finset.mul_sum] at h3
        linarith

lemma star_add (c : ι → ZMod M) (s q r : ι → ℝ) (hs : ∀ k, 0 ≤ s k) :
    star c s (fun k => q k + r k) ≤ 2 * star c s q + 2 * star c s r := by
  classical
  have h1 : 0 ≤ star c s (fun k => q k - r k) := by
    rw [star_eq]; exact Finset.sum_nonneg fun i _ => noise_nonneg _ _ _ fun k _ => hs k
  have h2 : star c s (fun k => q k + r k) + star c s (fun k => q k - r k) =
      2 * star c s q + 2 * star c s r := by
    unfold star
    rw [← Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [← Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun l _ => ?_
    split_ifs <;> ring
  linarith

/-- **Splitting.** The difference between the fine kernel (diagonal `D`) with smooth part and the
coarse one: far pairs and the smooth part cost `50 + 20|K|` times the noise, and near pairs remain. -/
lemma split_near [DecidableEq ι] (hM : 4 ≤ M) (c : ι → ZMod M) (s D u : ι → ℝ)
    (hs : ∀ k, 0 ≤ s k ∧ s k ≤ 1) (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ) (hK : IsSmooth K a)
    (hk : kNorm a ≤ 1) :
    |(∑ k, ∑ l, u k * u l * ((if k = l then D k else LamP M (((c k).val + s k) - ((c l).val + s l)))
            + K (((c k).val + s k) / M) (((c l).val + s l) / M))
        - ∑ k, ∑ l, u k * u l * (ringK M (c k) (c l) + K ((c k).val / M) ((c l).val / M)))
      - ∑ k, ∑ l, (if Near (c k - c l) then u k * u l *
          ((if k = l then D k else LamP M (((c k).val + s k) - ((c l).val + s l)))
            - ringK M (c k) (c l)) else 0)| ≤ 70 * star c s u := by
  have h1 := far_bound' M hM c s u hs
  have h2 := smooth_cell_bound' M hM c s u hs K a hK
  have hst : 0 ≤ star c s u := by
    rw [star_eq]; exact Finset.sum_nonneg fun i _ => noise_nonneg _ _ _ fun k _ => (hs k).1
  have h3 : 20 * kNorm a * star c s u ≤ 20 * star c s u := by nlinarith
  refine le_trans (le_of_eq ?_) ((abs_add_le _ _).trans (add_le_add h1 (h2.trans h3)) |>.trans
    (le_of_eq (by ring)))
  congr 1
  simp only [← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => ?_
  by_cases h : Near (c k - c l)
  · rw [ite_eq_left h, ite_eq_left h]; ring
  · have hkl : k ≠ l := fun e => h (by rw [e, sub_self]; exact Or.inl rfl)
    have hc : c k ≠ c l := fun e => h (by rw [e, sub_self]; exact Or.inl rfl)
    rw [ite_eq_right h, ite_eq_right h, ite_eq_right hkl, ringK, ite_eq_right hc]; ring

/-- Points of a cell with mutual distances at least `c₁` are few. -/
lemma card_cell_le [DecidableEq ι] {c₁ : ℝ} (hc : 0 < c₁) (c : ι → ZMod M) (s : ι → ℝ)
    (hs : ∀ k, 0 ≤ s k ∧ s k < 1)
    (sep : ∀ k l, k ≠ l → ∀ z : ℤ, c₁ ≤ |((c k).val + s k) - ((c l).val + s l) - z * M|)
    (i : ZMod M) : (cell c i).card ≤ ⌊1 / c₁⌋₊ + 1 := by
  rw [← Finset.card_range (⌊1 / c₁⌋₊ + 1)]
  refine Finset.card_le_card_of_injOn (fun k => ⌊s k / c₁⌋₊) ?_ ?_
  · intro k _
    rw [Finset.coe_range, Set.mem_Iio, Nat.lt_succ_iff]
    exact Nat.floor_le_floor (by gcongr; exact (hs k).2.le)
  · intro k hk l hl hkl
    by_contra hne
    have h := sep k l hne 0
    have hk := mem_cell.1 (Finset.mem_coe.1 hk)
    have hl := mem_cell.1 (Finset.mem_coe.1 hl)
    rw [hk, hl, show (i.val : ℝ) + s k - (i.val + s l) - (0:ℤ) * M = s k - s l by push_cast; ring] at h
    simp only at hkl
    have a1 := Nat.floor_le (div_nonneg (hs k).1 hc.le)
    have a2 := Nat.lt_floor_add_one (s k / c₁)
    have b1 := Nat.floor_le (div_nonneg (hs l).1 hc.le)
    have b2 := Nat.lt_floor_add_one (s l / c₁)
    rw [hkl] at a1 a2
    have : |s k / c₁ - s l / c₁| < 1 := abs_lt.2 ⟨by linarith, by linarith⟩
    rw [← sub_div, abs_div, abs_of_pos hc, div_lt_one hc] at this
    linarith

end

/-- **Sites to cells** (Lemma 4.2). -/
theorem sites_to_cells' (c₁ D₀ : ℝ) (hc : 0 < c₁) : ∃ C : ℝ, 0 ≤ C ∧
    ∀ (M : ℕ) [NeZero M], 4 ≤ M → ∀ (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ), IsSmooth K a → kNorm a ≤ 1 →
    ∀ (ι : Type) [Fintype ι] [DecidableEq ι] (c : ι → ZMod M) (s D u : ι → ℝ),
      (∀ k, 0 ≤ s k ∧ s k < 1) → (∀ k, |D k| ≤ D₀) →
      (∀ k l, k ≠ l → ∀ z : ℤ, c₁ ≤ |((c k).val + s k) - ((c l).val + s l) - z * M|) →
      |∑ k, ∑ l, u k * u l * ((if k = l then D k else LamP M (((c k).val + s k) - ((c l).val + s l)))
            + K (((c k).val + s k) / M) (((c l).val + s l) / M))
        - ∑ k, ∑ l, u k * u l * (ringK M (c k) (c l) + K ((c k).val / M) ((c l).val / M))|
        ≤ C * ∑ k, u k ^ 2 := by
  obtain ⟨n, hn⟩ : ∃ n : ℕ, n = ⌊1 / c₁⌋₊ + 1 := ⟨_, rfl⟩
  obtain ⟨B, hB⟩ : ∃ B : ℝ, B = |D₀| + (1 + |Real.log (2 * c₁ / Real.pi)|) + 2 := ⟨_, rfl⟩
  have hB0 : 0 ≤ B := by rw [hB]; positivity
  refine ⟨140 * n + 3 * n * (1 + B ^ 2), by positivity, ?_⟩
  intro M _ hM K a hK hk ι _ _ c s D u hs hD sep
  have hs' : ∀ k, 0 ≤ s k ∧ s k ≤ 1 := fun k => ⟨(hs k).1, (hs k).2.le⟩
  have hcard : ∀ i, (cell c i).card ≤ n := hn ▸ card_cell_le hc c s hs sep
  have h1 := split_near hM c s D u hs' K a hK hk
  have h2 := star_le_sq c n hcard s u hs'
  have h3 := near_form c n hcard (fun k l =>
      (if k = l then D k else LamP M (((c k).val + s k) - ((c l).val + s l))) - ringK M (c k) (c l))
    (B := B) (fun k l hkl => by
      have a1 := ringK_near hM hkl
      have a2 : |if k = l then D k else LamP M (((c k).val + s k) - ((c l).val + s l))| ≤
          |D₀| + (1 + |Real.log (2 * c₁ / Real.pi)|) := by
        split_ifs with e
        · exact (hD k).trans ((le_abs_self _).trans (le_add_of_nonneg_right (by positivity)))
        · obtain ⟨z, hz⟩ := pos_near hM hkl (hs' k) (hs' l)
          exact (LamP_near hM hc z (sep k l e z) hz).trans (le_add_of_nonneg_left (abs_nonneg _))
      rw [hB]; exact (abs_sub _ _).trans (add_le_add a2 a1)) u u one_pos
  have h4 := abs_le.1 h1
  have h5 := abs_le.1 h3
  rw [abs_le]
  constructor <;> nlinarith [h4.1, h4.2, h5.1, h5.2]

end Schmid.Kernel
