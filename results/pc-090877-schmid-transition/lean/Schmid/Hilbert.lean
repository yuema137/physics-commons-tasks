import Mathlib.Data.ZMod.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic

/-!
# The Hilbert inequality on `ℤ/M` (L2)

`‖(cot(π(i-j)/M))_{i≠j}‖ ≤ M`.  Proof without Fourier transform: the identity
`cot A cot B + 1 = cot(A-B)(cot B - cot A)` gives the Gram matrix in closed form, and the row sum
`∑ cot² = (M-1)(M-2)/3` follows from the same identity.
-/

namespace Schmid.Kernel

set_option linter.unusedSectionVars false

open Finset

section abstract_
variable {G : Type*} [AddCommGroup G] [Fintype G] [DecidableEq G] {t : G → ℝ}

lemma sum_sub_left' (f : G → ℝ) (i : G) : ∑ j, f (i - j) = ∑ j, f j :=
  Equiv.sum_comp (Equiv.subLeft i) f

lemma sum_sub_right' (f : G → ℝ) (i : G) : ∑ j, f (j - i) = ∑ j, f j :=
  Equiv.sum_comp (Equiv.subRight i) f

lemma sum_odd (odd : ∀ r, t (-r) = -t r) : ∑ r, t r = 0 := by
  have h : ∑ r, t (-r) = ∑ r, t r := Equiv.sum_comp (Equiv.neg G) t
  simp only [odd, Finset.sum_neg_distrib] at h
  linarith

lemma gram_ne (h0 : t 0 = 0) (odd : ∀ r, t (-r) = -t r)
    (mul : ∀ r s, r ≠ 0 → s ≠ 0 → r ≠ s → t r * t s = t (r - s) * (t s - t r) - 1)
    {i i' : G} (hi : i ≠ i') :
    ∑ j, t (i - j) * t (i' - j) = 2 * t (i - i') ^ 2 - (Fintype.card G - 2) := by
  have e : ∀ j, t (i - j) * t (i' - j) = (t (i - i') * (t (i' - j) - t (i - j)) - 1)
      + ((if i = j then t (i - i') ^ 2 + 1 else 0) + (if i' = j then t (i - i') ^ 2 + 1 else 0)) := by
    intro j
    by_cases h1 : i = j
    · subst h1
      rw [ite_eq_left rfl, ite_eq_right (Ne.symm hi), sub_self, h0, ← neg_sub i i', odd]; ring
    · by_cases h2 : i' = j
      · subst h2
        rw [ite_eq_right h1, ite_eq_left rfl, sub_self, h0]; ring
      · rw [ite_eq_right h1, ite_eq_right h2, mul _ _ (sub_ne_zero.2 h1) (sub_ne_zero.2 h2)
          (fun h => hi (sub_left_injective h)), sub_sub_sub_cancel_right]; ring
  rw [Finset.sum_congr rfl fun j _ => e j, Finset.sum_add_distrib, Finset.sum_add_distrib,
    Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_sub_distrib, sum_sub_left', sum_sub_left']
  simp only [Finset.sum_ite_eq, Finset.mem_univ, ite_true, Finset.sum_const, Finset.card_univ,
    nsmul_eq_mul]
  ring

lemma gram (h0 : t 0 = 0) (odd : ∀ r, t (-r) = -t r)
    (mul : ∀ r s, r ≠ 0 → s ≠ 0 → r ≠ s → t r * t s = t (r - s) * (t s - t r) - 1) (i i' : G) :
    ∑ j, t (i - j) * t (i' - j) = 2 * t (i - i') ^ 2 - (Fintype.card G - 2)
      + if i = i' then (∑ r, t r ^ 2) + (Fintype.card G - 2) else 0 := by
  by_cases hi : i = i'
  · subst hi
    rw [ite_eq_left rfl, sub_self, h0, ← sum_sub_left' (fun r => t r ^ 2) i]
    simp only [pow_two]; ring
  · rw [ite_eq_right hi, gram_ne h0 odd mul hi, add_zero]

/-- The row sum of the squares. -/
lemma sum_sq_eq (h0 : t 0 = 0) (odd : ∀ r, t (-r) = -t r)
    (mul : ∀ r s, r ≠ 0 → s ≠ 0 → r ≠ s → t r * t s = t (r - s) * (t s - t r) - 1) :
    3 * ∑ r, t r ^ 2 = (Fintype.card G - 1) * (Fintype.card G - 2) := by
  have h1 : ∑ i' : G, ∑ j, t (0 - j) * t (i' - j) = 0 := by
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun j _ => ?_
    rw [← Finset.mul_sum, sum_sub_right', sum_odd odd, mul_zero]
  simp only [gram h0 odd mul] at h1
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    sum_sub_left' (fun r => t r ^ 2)] at h1
  simp only [Finset.sum_ite_eq, Finset.mem_univ, ite_true, Finset.sum_const, Finset.card_univ,
    nsmul_eq_mul] at h1
  linarith

lemma hilbert_sq (h0 : t 0 = 0) (odd : ∀ r, t (-r) = -t r)
    (mul : ∀ r s, r ≠ 0 → s ≠ 0 → r ≠ s → t r * t s = t (r - s) * (t s - t r) - 1)
    (h2 : 2 ≤ Fintype.card G) (x : G → ℝ) :
    ∑ j, (∑ i, x i * t (i - j)) ^ 2 ≤ (Fintype.card G : ℝ) ^ 2 * ∑ i, x i ^ 2 := by
  have hM : (2:ℝ) ≤ Fintype.card G := by exact_mod_cast h2
  obtain ⟨M, hMdef⟩ : ∃ M : ℝ, M = (Fintype.card G : ℝ) := ⟨_, rfl⟩
  set D := ∑ r, t r ^ 2 with hD
  have hD3 : 3 * D = (M - 1) * (M - 2) := by rw [hMdef]; exact sum_sq_eq h0 odd mul
  rw [← hMdef] at hM ⊢
  have hx : 0 ≤ ∑ i, x i ^ 2 := Finset.sum_nonneg fun _ _ => sq_nonneg _
  have e1 : ∑ j, (∑ i, x i * t (i - j)) ^ 2 =
      ∑ i, ∑ i', x i * x i' * ∑ j, t (i - j) * t (i' - j) := by
    have : ∀ j, (∑ i, x i * t (i - j)) ^ 2 =
        ∑ i, ∑ i', x i * x i' * (t (i - j) * t (i' - j)) := fun j => by
      rw [pow_two, Finset.sum_mul_sum]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun i' _ => by ring
    rw [Finset.sum_congr rfl fun j _ => this j, Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i' _ => (Finset.mul_sum _ _ _).symm
  have e2 : ∑ i, ∑ i', x i * x i' * ∑ j, t (i - j) * t (i' - j) =
      2 * (∑ i, ∑ i', x i * x i' * t (i - i') ^ 2) - (M - 2) * (∑ i, x i) ^ 2
        + (D + (M - 2)) * ∑ i, x i ^ 2 := by
    have e3 : ∀ i, ∑ i', x i * x i' * ∑ j, t (i - j) * t (i' - j) =
        2 * (∑ i', x i * x i' * t (i - i') ^ 2) - (M - 2) * (x i * ∑ i', x i')
          + (D + (M - 2)) * x i ^ 2 := by
      intro i
      have : ∀ i', x i * x i' * ∑ j, t (i - j) * t (i' - j) =
          2 * (x i * x i' * t (i - i') ^ 2) - (M - 2) * (x i * x i')
            + if i = i' then (D + (M - 2)) * (x i * x i') else 0 := by
        intro i'; rw [gram h0 odd mul i i', ← hMdef]; split_ifs <;> ring
      rw [Finset.sum_congr rfl fun i' _ => this i', Finset.sum_add_distrib, Finset.sum_sub_distrib,
        ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum, Finset.sum_ite_eq]
      simp only [Finset.mem_univ, ite_true]; ring
    rw [Finset.sum_congr rfl fun i _ => e3 i, Finset.sum_add_distrib, Finset.sum_sub_distrib,
      ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.sum_mul]; ring
  have e4 : ∑ i, ∑ i', x i * x i' * t (i - i') ^ 2 ≤ D * ∑ i, x i ^ 2 := by
    have a1 : ∑ i, ∑ i', x i ^ 2 * t (i - i') ^ 2 = D * ∑ i, x i ^ 2 := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← Finset.mul_sum, sum_sub_left' (fun r => t r ^ 2)]; ring
    have a2 : ∑ i, ∑ i', x i' ^ 2 * t (i - i') ^ 2 = D * ∑ i, x i ^ 2 := by
      rw [Finset.sum_comm, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← Finset.mul_sum, sum_sub_right' (fun r => t r ^ 2)]; ring
    have a3 : ∑ i, ∑ i', x i * x i' * t (i - i') ^ 2 ≤
        ∑ i, ∑ i', (x i ^ 2 * t (i - i') ^ 2 + x i' ^ 2 * t (i - i') ^ 2) / 2 := by
      refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun i' _ => ?_
      nlinarith [mul_nonneg (sq_nonneg (x i - x i')) (sq_nonneg (t (i - i')))]
    simp only [← Finset.sum_div, Finset.sum_add_distrib, a1, a2] at a3
    linarith
  rw [e1, e2]
  have : 0 ≤ (M - 2) * (∑ i, x i) ^ 2 := mul_nonneg (by linarith) (sq_nonneg _)
  nlinarith

end abstract_

/-- `cot(π r/M)` on `ℤ/M`, with value `0` at `r = 0`. -/
noncomputable def ct (M : ℕ) (r : ZMod M) : ℝ := Real.cot (Real.pi * r.val / M)

lemma ct_zero (M : ℕ) : ct M 0 = 0 := by simp [ct, Real.cot_eq_cos_div_sin]

lemma sin_val_pos {M : ℕ} [NeZero M] {r : ZMod M} (hr : r ≠ 0) :
    0 < Real.sin (Real.pi * r.val / M) := by
  have h1 : 0 < r.val := Nat.pos_of_ne_zero (by simpa [ZMod.val_eq_zero] using hr)
  have h2 := ZMod.val_lt r
  have hM : (0:ℝ) < M := by exact_mod_cast (NeZero.pos M)
  apply Real.sin_pos_of_pos_of_lt_pi
  · have : (0:ℝ) < r.val := by exact_mod_cast h1
    have := Real.pi_pos; positivity
  · rw [div_lt_iff₀ hM]
    have : (r.val:ℝ) < M := by exact_mod_cast h2
    exact mul_lt_mul_of_pos_left this Real.pi_pos

/-- `val` is additive modulo `M`. -/
lemma val_sub_int (M : ℕ) [NeZero M] (a b : ZMod M) :
    ∃ z : ℤ, ((a - b).val : ℝ) = (a.val : ℝ) - b.val + z * M := by
  have h : ((((a - b).val : ℤ) - (a.val - b.val) : ℤ) : ZMod M) = 0 := by
    push_cast; simp
  obtain ⟨z, hz⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd _ M).1 h
  refine ⟨z, ?_⟩
  have : (((a - b).val : ℤ) : ℝ) = ((a.val - b.val + M * z : ℤ) : ℝ) := by rw [← hz]; ring_nf
  push_cast at this; linarith

lemma cot_add_int (x : ℝ) (z : ℤ) : Real.cot (x + z * Real.pi) = Real.cot x := by
  rw [Real.cot_eq_cos_div_sin, Real.cot_eq_cos_div_sin, Real.cos_add_int_mul_pi,
    Real.sin_add_int_mul_pi]
  have h : ((-1:ℝ)) ^ z ≠ 0 := zpow_ne_zero _ (by norm_num)
  rw [mul_div_mul_left _ _ h]

lemma ct_sub (M : ℕ) [NeZero M] (a b : ZMod M) :
    ct M (a - b) = Real.cot (Real.pi * a.val / M - Real.pi * b.val / M) := by
  obtain ⟨z, hz⟩ := val_sub_int M a b
  have hM : (M:ℝ) ≠ 0 := by exact_mod_cast (NeZero.ne M)
  rw [ct, hz, ← cot_add_int (Real.pi * a.val / M - Real.pi * b.val / M) z]; congr 1; field_simp

lemma ct_neg (M : ℕ) [NeZero M] (r : ZMod M) : ct M (-r) = -ct M r := by
  rw [← zero_sub, ct_sub, ct]
  simp [Real.cot_eq_cos_div_sin, div_neg]

lemma ct_mul (M : ℕ) [NeZero M] (r s : ZMod M) (hr : r ≠ 0) (hs : s ≠ 0) (hrs : r ≠ s) :
    ct M r * ct M s = ct M (r - s) * (ct M s - ct M r) - 1 := by
  have h1 := (sin_val_pos hr).ne'
  have h2 := (sin_val_pos hs).ne'
  have h3 := (sin_val_pos (sub_ne_zero.2 hrs)).ne'
  have h4 : Real.sin (Real.pi * r.val / M - Real.pi * s.val / M) ≠ 0 := by
    obtain ⟨z, hz⟩ := val_sub_int M r s
    have hM : (M:ℝ) ≠ 0 := by exact_mod_cast (NeZero.ne M)
    intro h; apply h3
    rw [hz, show Real.pi * ((r.val:ℝ) - s.val + z * M) / M =
      (Real.pi * r.val / M - Real.pi * s.val / M) + z * Real.pi by field_simp,
      Real.sin_add_int_mul_pi, h, mul_zero]
  rw [ct_sub, ct, ct]
  generalize Real.pi * r.val / M = A at *
  generalize Real.pi * s.val / M = B at *
  rw [Real.cot_eq_cos_div_sin, Real.cot_eq_cos_div_sin, Real.cot_eq_cos_div_sin]
  have h5 := Real.sin_sub A B
  have h6 := Real.cos_sub A B
  field_simp
  rw [h5, h6]; ring

/-- `∑ cot² = (M-1)(M-2)/3`. -/
lemma sum_ct_sq (M : ℕ) [NeZero M] : 3 * ∑ r, ct M r ^ 2 = ((M:ℝ) - 1) * (M - 2) := by
  have := sum_sq_eq (ct_zero M) (ct_neg M) (ct_mul M)
  rwa [ZMod.card] at this

/-- **Hilbert inequality** in the form used below; as an operator bound it says that the matrix
`(π/M) cot(π(i-j)/M)`, `i ≠ j`, has norm at most `π`. -/
theorem hilbert (M : ℕ) [NeZero M] (hM : 2 ≤ M) (x : ZMod M → ℝ) :
    ∑ j, (∑ i, x i * ct M (i - j)) ^ 2 ≤ (M : ℝ) ^ 2 * ∑ i, x i ^ 2 := by
  have := hilbert_sq (ct_zero M) (ct_neg M) (ct_mul M) (by rwa [ZMod.card]) x
  rwa [ZMod.card] at this

theorem hilbert_bilin (M : ℕ) [NeZero M] (hM : 2 ≤ M) (x y : ZMod M → ℝ) :
    |∑ i, ∑ j, x i * y j * (Real.pi / M * ct M (i - j))| ≤
      Real.pi / 2 * (∑ i, x i ^ 2 + ∑ i, y i ^ 2) := by
  have hM' : (0:ℝ) < M := by exact_mod_cast (NeZero.pos M)
  have h := hilbert M hM x
  have e : ∑ i, ∑ j, x i * y j * (Real.pi / M * ct M (i - j)) =
      Real.pi / M * ∑ j, y j * ∑ i, x i * ct M (i - j) := by
    rw [Finset.sum_comm, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.mul_sum, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  have h1 : |∑ j, y j * ∑ i, x i * ct M (i - j)| ≤ M / 2 * (∑ i, x i ^ 2 + ∑ i, y i ^ 2) := by
    calc _ ≤ ∑ j, |y j * ∑ i, x i * ct M (i - j)| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ j, (M / 2 * y j ^ 2 + 1 / (2 * M) * (∑ i, x i * ct M (i - j)) ^ 2) := by
          refine Finset.sum_le_sum fun j _ => ?_
          generalize ∑ i, x i * ct M (i - j) = S
          have : M / 2 * y j ^ 2 + 1 / (2 * M) * S ^ 2 - |y j * S| =
              1 / (2 * M) * (M * |y j| - |S|) ^ 2 := by
            rw [abs_mul, ← sq_abs (y j), ← sq_abs S]; field_simp; ring
          nlinarith [mul_nonneg (by positivity : (0:ℝ) ≤ 1 / (2 * M)) (sq_nonneg (M * |y j| - |S|))]
      _ = M / 2 * ∑ j, y j ^ 2 + 1 / (2 * M) * ∑ j, (∑ i, x i * ct M (i - j)) ^ 2 := by
          rw [Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum]
      _ ≤ M / 2 * ∑ j, y j ^ 2 + 1 / (2 * M) * ((M : ℝ) ^ 2 * ∑ i, x i ^ 2) := by gcongr
      _ = _ := by field_simp; ring
  rw [e, abs_mul, abs_of_pos (by have := Real.pi_pos; positivity)]
  calc _ ≤ Real.pi / M * (M / 2 * (∑ i, x i ^ 2 + ∑ i, y i ^ 2)) := by
        have := Real.pi_pos; gcongr
    _ = _ := by field_simp

end Schmid.Kernel
