import Schmid.HFam
import Schmid.Kernels

/-!
# Row equalisation: the matrix `Γ` of Lemma 3.1
-/

namespace Schmid.Scale

open Finset Schmid.Kernel

/-- The inner site `c + k` of a cell with `4c` sites. -/
def inn {c : ℕ} (k : Fin (2 * c)) : Fin (4 * c) := ⟨c + k, by omega⟩

/-- `T + 200 (1 + min)` on the inner sites. -/
noncomputable def Gam0 (c : ℕ) (x y : Fin (2 * c)) : ℝ :=
  logT (4 * c) (inn x) (inn y) +
    200 * (1 + min (((inn x : Fin (4 * c)) : ℝ) / (4 * c : ℕ)) (((inn y : Fin (4 * c)) : ℝ) / (4 * c : ℕ)))

/-- Mean of row `x`. -/
noncomputable def rowM (c : ℕ) (x : Fin (2 * c)) : ℝ := (∑ y, Gam0 c x y) / (2 * c)

/-- Mean of all rows. -/
noncomputable def rowMM (c : ℕ) : ℝ := (∑ x, rowM c x) / (2 * c)

noncomputable def thet (c : ℕ) (x : Fin (2 * c)) : ℝ := 1 - (rowM c x - rowMM c)

/-- The row-equalised matrix. -/
noncomputable def Gam (c : ℕ) (x y : Fin (2 * c)) : ℝ := Gam0 c x y + thet c x * thet c y

lemma logT_symm (b : ℕ) (y y' : Fin b) : logT b y y' = logT b y' y := by
  unfold logT; rw [abs_sub_comm]; simp only [eq_comm (a := y)]

lemma Gam0_symm (c : ℕ) (x y : Fin (2 * c)) : Gam0 c x y = Gam0 c y x := by
  unfold Gam0; rw [logT_symm, min_comm]

lemma Gam_symm (c : ℕ) (x y : Fin (2 * c)) : Gam c x y = Gam c y x := by
  unfold Gam; rw [Gam0_symm, mul_comm (thet c x)]

lemma Gam_ge (c : ℕ) (u : Fin (2 * c) → ℝ) :
    ∑ x, ∑ y, u x * u y * Gam0 c x y ≤ ∑ x, ∑ y, u x * u y * Gam c x y := by
  have : ∑ x, ∑ y, u x * u y * Gam c x y =
      ∑ x, ∑ y, u x * u y * Gam0 c x y + (∑ x, u x * thet c x) ^ 2 := by
    rw [pow_two, Finset.sum_mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun x _ => ?_
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun y _ => by unfold Gam; ring
  rw [this]; nlinarith [sq_nonneg (∑ x, u x * thet c x)]

lemma logT_eq_tT {b : ℕ} (y y' : Fin b) : logT b y y' = tT b ((y:ℤ) - (y':ℤ)).natAbs := by
  unfold logT tT
  by_cases h : y = y'
  · subst h; simp
  · have h1 : ((y:ℕ):ℤ) ≠ (y':ℕ) := by
      intro h2; exact h (Fin.ext (by exact_mod_cast h2))
    have h2 := y.2; have h3 := y'.2
    rw [ite_eq_right h, ite_eq_right (by omega), ite_eq_left (by omega), Nat.cast_natAbs]
    push_cast; rfl

lemma Gam0_nonneg {c : ℕ} [NeZero c] (u : Fin (2 * c) → ℝ) :
    0 ≤ ∑ x, ∑ y, u x * u y * Gam0 c x y := by
  have hc := NeZero.pos c
  have h1 := (logT_lower (b := 4 * c) (by omega)).sum_nonneg
    (fun x : Fin (2 * c) => (((inn x : Fin (4 * c)) : ℕ) : ℤ)) u
  have h2 := (min_psd (g := fun x : Fin (2 * c) => (((inn x : Fin (4 * c)) : ℕ) : ℝ) / (4 * c : ℕ))
    fun x => by positivity).sum_nonneg id u
  have l2 : 0 ≤ 1 - Real.log 2 := by linarith [Real.log_two_lt_d9]
  have h3 : 0 ≤ ∑ x : Fin (2 * c), ∑ y : Fin (2 * c), u x * u y *
      ((1 - Real.log 2) * if (((inn x : Fin (4 * c)) : ℕ) : ℤ) = ((inn y : Fin (4 * c)) : ℕ) then 1 else 0) := by
    refine Finset.sum_nonneg fun x _ => Finset.sum_nonneg fun y _ => ?_
    split_ifs with h
    · have : x = y := by
        unfold inn at h; simp only [Nat.cast_inj] at h; exact Fin.ext (by omega)
      subst this; nlinarith [mul_self_nonneg (u x), mul_nonneg (mul_self_nonneg (u x)) l2]
    · simp
  have h4 : (0:ℝ) ≤ (∑ x, u x) * ∑ y, u y := mul_self_nonneg _
  rw [Finset.sum_mul_sum] at h4
  have e : ∑ x, ∑ y, u x * u y * Gam0 c x y =
      (∑ x : Fin (2 * c), ∑ y : Fin (2 * c), u x * u y * (tT (4 * c) (((inn x : Fin (4 * c)) : ℤ) - ((inn y : Fin (4 * c)) : ℤ)).natAbs
        - (1 - Real.log 2) * if (((inn x : Fin (4 * c)) : ℕ) : ℤ) = ((inn y : Fin (4 * c)) : ℕ) then 1 else 0))
      + (∑ x : Fin (2 * c), ∑ y : Fin (2 * c), u x * u y *
      ((1 - Real.log 2) * if (((inn x : Fin (4 * c)) : ℕ) : ℤ) = ((inn y : Fin (4 * c)) : ℕ) then 1 else 0))
      + 200 * (∑ x, ∑ y, u x * u y)
      + 200 * ∑ x : Fin (2 * c), ∑ y : Fin (2 * c), u x * u y * min (((inn x : Fin (4 * c)) : ℝ) / (4 * c : ℕ)) (((inn y : Fin (4 * c)) : ℝ) / (4 * c : ℕ)) := by
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => ?_
    unfold Gam0; rw [logT_eq_tT]; ring
  rw [e]
  simp only [id] at h2
  linarith

lemma Gam_nonneg {c : ℕ} [NeZero c] (u : Fin (2 * c) → ℝ) :
    0 ≤ ∑ x, ∑ y, u x * u y * Gam c x y := (Gam0_nonneg u).trans (Gam_ge c u)

lemma two_c_pos (c : ℕ) [NeZero c] : (0:ℝ) < 2 * c := by
  have : (0:ℝ) < c := by exact_mod_cast NeZero.pos c
  linarith

lemma Gam_row (c : ℕ) [NeZero c] (x : Fin (2 * c)) : ∑ y, Gam c x y = 2 * c * (1 + rowMM c) := by
  have hc := two_c_pos c
  have c0 : (c:ℝ) ≠ 0 := by intro h; rw [h] at hc; simp at hc
  have h1 : ∑ y, Gam0 c x y = 2 * c * rowM c x := by unfold rowM; field_simp
  have h2 : ∑ y, rowM c y = 2 * c * rowMM c := by unfold rowMM; field_simp
  have h3 : ∑ y, thet c y = 2 * c := by
    unfold thet
    rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, h2]; simp
  unfold Gam
  rw [Finset.sum_add_distrib, h1, ← Finset.mul_sum, h3]; unfold thet; ring

/-- `∑_{j=1}^{k} log(b/j) ≤ b`. -/
lemma sum_log_le (b : ℕ) (hb : 0 < b) : ∑ j ∈ range b, Real.log (b / (j + 1)) ≤ b := by
  have hb' : (0:ℝ) < b := by exact_mod_cast hb
  have h : ∀ k : ℕ, ∑ j ∈ range k, Real.log (b / (j + 1)) = Real.log ((b:ℝ) ^ k / k.factorial) := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Finset.sum_range_succ, ih, ← Real.log_mul (by positivity) (by positivity)]
      congr 1; rw [Nat.factorial_succ]; push_cast; field_simp; ring
  rw [h, Real.log_le_iff_le_exp (by positivity)]
  exact Real.pow_div_factorial_le_exp _ hb'.le b

lemma logT_nonneg {b : ℕ} (y y' : Fin b) : 0 ≤ logT b y y' := by
  have hb : 0 < b := y.pos
  have hb' : (1:ℝ) ≤ b := by exact_mod_cast hb
  unfold logT
  split_ifs with h
  · linarith [Real.log_nonneg hb']
  · apply Real.log_nonneg
    have h1 : (y:ℝ) < b := by exact_mod_cast y.2
    have h2 : (y':ℝ) < b := by exact_mod_cast y'.2
    have h5 : (0:ℝ) ≤ y := by positivity
    have h6 : (0:ℝ) ≤ y' := by positivity
    have h3 : (y:ℝ) - y' ≠ 0 := by
      intro h4; apply h; apply Fin.ext; have : (y:ℝ) = y' := by linarith
      exact_mod_cast this
    rw [le_div_iff₀ (abs_pos.2 h3), one_mul, abs_le]; constructor <;> linarith

lemma half_row (b : ℕ) (hb : 0 < b) (s : Finset (Fin b)) (g : Fin b → ℕ) (hg : ∀ y ∈ s, g y < b)
    (hi : ∀ y ∈ s, ∀ y' ∈ s, g y = g y' → y = y') :
    ∑ y ∈ s, Real.log (b / ((g y : ℝ) + 1)) ≤ b := by
  refine le_trans ?_ (sum_log_le b hb)
  rw [← Finset.sum_image (f := fun j : ℕ => Real.log (b / ((j:ℝ) + 1))) (s := s) (g := g) hi]
  refine Finset.sum_le_sum_of_subset_of_nonneg ?_ ?_
  · intro j hj; obtain ⟨y, hy, rfl⟩ := mem_image.1 hj; exact mem_range.2 (hg y hy)
  · intro j hj _
    apply Real.log_nonneg
    have : (j:ℝ) + 1 ≤ b := by exact_mod_cast mem_range.1 hj
    rw [le_div_iff₀ (by positivity)]; linarith

lemma logT_row {b : ℕ} (x : Fin b) : ∑ y, logT b x y ≤ 4 * b := by
  have hb : 0 < b := x.pos
  have hb' : (0:ℝ) < b := by exact_mod_cast hb
  have hl : 1 + Real.log b ≤ b := by linarith [Real.log_le_sub_one_of_pos hb']
  have h1 := half_row b hb (univ.filter fun y => y < x) (fun y => (x:ℕ) - y - 1) (fun y _ => by omega)
    (fun y hy y' hy' h => by simp only [mem_filter, mem_univ, true_and] at hy hy'; exact Fin.ext (by omega))
  have h2 := half_row b hb (univ.filter fun y => x < y) (fun y => (y:ℕ) - x - 1) (fun y _ => by omega)
    (fun y hy y' hy' h => by simp only [mem_filter, mem_univ, true_and] at hy hy'; exact Fin.ext (by omega))
  have e : ∑ y, logT b x y = ∑ y ∈ univ.filter (fun y => y < x), logT b x y +
      ∑ y ∈ univ.filter (fun y => x < y), logT b x y + logT b x x := by
    rw [← Finset.sum_filter_add_sum_filter_not univ (fun y => y < x), add_assoc]
    congr 1
    have : (univ.filter fun y => ¬ y < x) = insert x (univ.filter fun y => x < y) := by
      ext y; simp only [mem_filter, mem_univ, true_and, mem_insert, not_lt]
      exact ⟨fun h => (lt_or_eq_of_le h).symm.imp Eq.symm id, fun h => h.elim (fun h => h.ge) le_of_lt⟩
    rw [this, Finset.sum_insert (by simp), add_comm]
  have e1 : ∑ y ∈ univ.filter (fun y => y < x), logT b x y =
      ∑ y ∈ univ.filter (fun y => y < x), Real.log (b / ((((x:ℕ) - y - 1 : ℕ) : ℝ) + 1)) := by
    refine Finset.sum_congr rfl fun y hy => ?_
    simp only [mem_filter, mem_univ, true_and] at hy
    have h' : (y:ℕ) < x := hy
    rw [logT, ite_eq_right hy.ne']
    have : (((x:ℕ) - y - 1 : ℕ) : ℝ) = x - y - 1 := by
      rw [Nat.sub_sub, Nat.cast_sub (by omega)]; push_cast; ring
    rw [this, abs_of_pos (by have : (y:ℝ) < x := by exact_mod_cast h'
                             linarith)]
    congr 2; ring
  have e2 : ∑ y ∈ univ.filter (fun y => x < y), logT b x y =
      ∑ y ∈ univ.filter (fun y => x < y), Real.log (b / ((((y:ℕ) - x - 1 : ℕ) : ℝ) + 1)) := by
    refine Finset.sum_congr rfl fun y hy => ?_
    simp only [mem_filter, mem_univ, true_and] at hy
    have h' : (x:ℕ) < y := hy
    rw [logT, ite_eq_right hy.ne]
    have : (((y:ℕ) - x - 1 : ℕ) : ℝ) = y - x - 1 := by
      rw [Nat.sub_sub, Nat.cast_sub (by omega)]; push_cast; ring
    rw [this, abs_of_neg (by have : (x:ℝ) < y := by exact_mod_cast h'
                             linarith)]
    congr 2; ring
  have e3 : logT b x x = 1 + Real.log b := by rw [logT, ite_eq_left rfl]
  rw [e, e1, e2, e3]; linarith

lemma inn_frac {c : ℕ} (x : Fin (2 * c)) :
    0 ≤ ((inn x : Fin (4 * c)) : ℝ) / (4 * c : ℕ) ∧ ((inn x : Fin (4 * c)) : ℝ) / (4 * c : ℕ) ≤ 1 := by
  have h : (((inn x : Fin (4 * c)) : ℕ) : ℝ) < (4 * c : ℕ) := by exact_mod_cast (inn x).2
  have h0 : (0:ℝ) ≤ ((inn x : Fin (4 * c)) : ℕ) := by positivity
  exact ⟨by positivity, (div_le_one (h0.trans_lt h)).2 h.le⟩

lemma Gam0_nonneg' {c : ℕ} (x y : Fin (2 * c)) : 0 ≤ Gam0 c x y := by
  have := le_min (inn_frac x).1 (inn_frac y).1
  have := logT_nonneg (inn x) (inn y)
  unfold Gam0; linarith

lemma rowM_nonneg {c : ℕ} (x : Fin (2 * c)) : 0 ≤ rowM c x :=
  div_nonneg (Finset.sum_nonneg fun y _ => Gam0_nonneg' x y) (by positivity)

lemma rowM_le {c : ℕ} [NeZero c] (x : Fin (2 * c)) : rowM c x ≤ 408 := by
  have hc := two_c_pos c
  rw [rowM, div_le_iff₀ hc]
  have h1 : ∑ y : Fin (2 * c), logT (4 * c) (inn x) (inn y) ≤ 4 * ((4 * c : ℕ) : ℝ) := by
    refine le_trans ?_ (logT_row (inn x))
    have inj : Function.Injective (inn : Fin (2 * c) → Fin (4 * c)) := fun y y' h => by
      unfold inn at h; exact Fin.ext (by simpa using h)
    rw [← Finset.sum_image (f := fun z => logT (4 * c) (inn x) z) (s := univ) (g := inn) fun y _ y' _ h => inj h]
    exact Finset.sum_le_sum_of_subset_of_nonneg (subset_univ _) fun z _ _ => logT_nonneg _ _
  have h2 : ∑ y, Gam0 c x y ≤ ∑ y : Fin (2 * c), logT (4 * c) (inn x) (inn y) + ∑ _y : Fin (2 * c), (400:ℝ) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun y _ => ?_
    have := min_le_left (((inn x : Fin (4 * c)) : ℝ) / (4 * c : ℕ)) (((inn y : Fin (4 * c)) : ℝ) / (4 * c : ℕ))
    have := (inn_frac x).2
    unfold Gam0; linarith
  rw [Finset.sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at h2
  push_cast at h1 h2; linarith

lemma Gam_diag {c : ℕ} [NeZero c] (x : Fin (2 * c)) : Gam c x x ≤ Real.log (4 * c) + 170000 := by
  have hc := two_c_pos c
  have m0 : 0 ≤ rowMM c := div_nonneg (Finset.sum_nonneg fun y _ => rowM_nonneg y) hc.le
  have m1 : rowMM c ≤ 408 := by
    rw [rowMM, div_le_iff₀ hc]
    refine (Finset.sum_le_sum fun y _ => rowM_le y).trans ?_
    rw [Finset.sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]; push_cast; linarith
  have t : |thet c x| ≤ 409 := by
    have := rowM_nonneg x; have := rowM_le x
    unfold thet; rw [abs_le]; constructor <;> linarith
  have t2 : thet c x * thet c x ≤ 409 ^ 2 := by
    rw [← abs_mul_abs_self]; nlinarith [abs_nonneg (thet c x)]
  have := (inn_frac x).2
  unfold Gam Gam0
  rw [logT, ite_eq_left rfl, min_self]; push_cast at *; linarith

end Schmid.Scale
