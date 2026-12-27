import Schmid.Dominance

/-!
# Lemma 3.2: the family `h_{z,A}` and domination

`hfam z A m = z^{|m|} e^{-A(m²-|m|)/2}`.  `dominates_hfam` is Lemma 3.2 of the paper,
`villain_of_H` is the consequence (2.1)+(3.4): `(H)_K` implies `f > h^Q` for small `Q`.
-/

namespace Schmid
open Finset

/-- `h_m = z^{|m|} e^{-A(m²-|m|)/2}`. -/
noncomputable def hfam (z A : ℝ) (m : ℤ) : ℝ :=
  z ^ m.natAbs * Real.exp (-A * ((m:ℝ)^2 - |(m:ℝ)|) / 2)

lemma hfam_neg (z A : ℝ) (m : ℤ) : hfam z A (-m) = hfam z A m := by simp [hfam]
lemma hfam_zero (z A : ℝ) : hfam z A 0 = 1 := by simp [hfam]
lemma hfam_nonneg {z : ℝ} (hz : 0 ≤ z) (A : ℝ) (m : ℤ) : 0 ≤ hfam z A m := by
  unfold hfam; positivity

/-- Partial sums of the second difference along a window containing `0` at most once. -/
lemma window_bound {Δ : ℤ → ℝ} {A ℓ : ℝ} (hℓ : A ≤ 2 * ℓ) (h0 : -(2 * ℓ) ≤ Δ 0)
    (h1 : ∀ m, m ≠ 0 → -A ≤ Δ m) (m : ℤ) (l : ℕ) :
    -(2 * ℓ) - 2 * A * l ≤ ∑ j ∈ Icc (-(l:ℤ)) l, Δ (m + j) := by
  have hc : ∑ j ∈ Icc (-(l:ℤ)) l, (-A - (if m + j = 0 then 2 * ℓ - A else 0)) ≤
      ∑ j ∈ Icc (-(l:ℤ)) l, Δ (m + j) := by
    refine Finset.sum_le_sum fun j _ => ?_
    split_ifs with h
    · rw [h]; linarith
    · have := h1 _ h; linarith
  refine le_trans ?_ hc
  rw [Finset.sum_sub_distrib, Finset.sum_const, Int.card_Icc, nsmul_eq_mul]
  have e : ∑ j ∈ Icc (-(l:ℤ)) l, (if m + j = 0 then 2 * ℓ - A else 0) ≤ 2 * ℓ - A := by
    have : ∀ j : ℤ, (if m + j = 0 then 2 * ℓ - A else 0) = if j = -m then 2 * ℓ - A else 0 :=
      fun j => by congr 1; exact propext ⟨fun h => by omega, fun h => by omega⟩
    simp only [this, Finset.sum_ite_eq']
    split_ifs <;> linarith
  have : (((l:ℤ) + 1 - -(l:ℤ)).toNat : ℝ) = 2 * l + 1 := by
    have : (((l:ℤ) + 1 - -(l:ℤ)).toNat : ℤ) = 2 * l + 1 := by omega
    exact_mod_cast this
  rw [this]; linarith

/-- `φ(m+l) + φ(m-l) - 2φ(m) ≥ -A(l²-l) - 2ℓ l`. -/
lemma symm_diff_bound {φ : ℤ → ℝ} {A ℓ : ℝ} (hA : 0 ≤ A) (hℓ : A ≤ 2 * ℓ)
    (h0 : -(2 * ℓ) ≤ φ 1 + φ (-1) - 2 * φ 0)
    (h1 : ∀ m, m ≠ 0 → -A ≤ φ (m + 1) + φ (m - 1) - 2 * φ m) (m : ℤ) (l : ℕ) :
    -A * ((l:ℝ)^2 - l) - 2 * ℓ * l ≤ φ (m + l) + φ (m - l) - 2 * φ m := by
  let Δ : ℤ → ℝ := fun m => φ (m + 1) + φ (m - 1) - 2 * φ m
  have tel : ∀ l : ℕ, ∑ j ∈ Icc (-(l:ℤ)) l, Δ (m + j) =
      (φ (m + l + 1) - φ (m + l)) - (φ (m - l) - φ (m - l - 1)) := by
    intro l
    induction l with
    | zero => simp [Δ]; ring
    | succ l ih =>
      have e : Icc (-((l + 1 : ℕ):ℤ)) ((l + 1 : ℕ):ℤ) =
          insert ((l:ℤ) + 1) (insert (-(l:ℤ) - 1) (Icc (-(l:ℤ)) l)) := by
        ext j; simp only [mem_Icc, mem_insert]; push_cast; omega
      rw [e, Finset.sum_insert (by simp; omega), Finset.sum_insert (by simp), ih]
      simp only [Δ]; push_cast
      rw [show m + ((l:ℤ) + 1) - 1 = m + l by ring, show m + (-(l:ℤ) - 1) + 1 = m - l by ring,
        show m + ((l:ℤ) + 1) + 1 = m + (l + 1) + 1 by ring,
        show m + (-(l:ℤ) - 1) - 1 = m - (l + 1) - 1 by ring,
        show m + (-(l:ℤ) - 1) = m - (l + 1) by ring, show m - (l:ℤ) - 1 = m - (l + 1) by ring,
        show m + (l:ℤ) + 1 = m + (l + 1) by ring]
      ring
  induction l with
  | zero => simp; linarith
  | succ l ih =>
    have w := window_bound (Δ := Δ) hℓ (by simpa [Δ] using h0) h1 m l
    rw [tel l] at w
    push_cast
    rw [show m + ((l:ℤ) + 1) = m + l + 1 by ring, show m - ((l:ℤ) + 1) = m - l - 1 by ring]
    nlinarith

/-- **Lemma 3.2.**  `ℓ` is any number with `e^{-ℓ} ≤ min(f₁/f₀, e^{-A/2})`. -/
theorem dominates_hfam {f : ℤ → ℝ} {A ℓ z : ℝ} (fpos : ∀ m, 0 < f m) (ef : ∀ m, f (-m) = f m)
    (hA : 0 ≤ A) (hℓ : A ≤ 2 * ℓ) (h1 : Real.exp (-ℓ) * f 0 ≤ f 1)
    (hf : ∀ m : ℤ, 1 ≤ m → Real.exp (-A) * f m ^ 2 ≤ f (m - 1) * f (m + 1))
    (z0 : 0 < z) (hz : z ≤ Real.exp (-ℓ) / 3) : Dominates f (hfam z A) := by
  let φ : ℤ → ℝ := fun m => Real.log (f m)
  have hφ1 : ∀ m : ℤ, 1 ≤ m → -A ≤ φ (m + 1) + φ (m - 1) - 2 * φ m := fun m hm => by
    have := Real.log_le_log (by have := fpos m; positivity) (hf m hm)
    rw [Real.log_mul (Real.exp_pos _).ne' (pow_ne_zero _ (fpos m).ne'), Real.log_exp,
      Real.log_pow, Real.log_mul (fpos _).ne' (fpos _).ne'] at this
    simp only [φ]; push_cast at this; linarith
  have eφ : ∀ m, φ (-m) = φ m := fun m => by simp only [φ, ef]
  have hφ : ∀ m : ℤ, m ≠ 0 → -A ≤ φ (m + 1) + φ (m - 1) - 2 * φ m := fun m hm => by
    rcases lt_or_gt_of_ne hm with h | h
    · have := hφ1 (-m) (by omega)
      rw [show -m + 1 = -(m - 1) by ring, show -m - 1 = -(m + 1) by ring, eφ, eφ, eφ] at this
      linarith
    · exact hφ1 m (by omega)
  have hφ0 : -(2 * ℓ) ≤ φ 1 + φ (-1) - 2 * φ 0 := by
    have := Real.log_le_log (mul_pos (Real.exp_pos _) (fpos 0)) h1
    rw [Real.log_mul (Real.exp_pos _).ne' (fpos _).ne', Real.log_exp] at this
    rw [eφ]; simp only [φ]; linarith
  let ρ : ℕ → ℝ := fun l => Real.exp ((A * ((l:ℝ)^2 - l) + 2 * ℓ * l) / 2)
  have hρh : ∀ l : ℕ, hfam z A ((l:ℤ) + 1) * ρ (l + 1) = (z * Real.exp ℓ) ^ (l + 1) := by
    intro l
    have a1 : ((l:ℤ) + 1).natAbs = l + 1 := by omega
    have a2 : |(((l:ℤ) + 1 : ℤ) : ℝ)| = l + 1 := by
      push_cast; exact abs_of_nonneg (by positivity)
    simp only [hfam, ρ]
    rw [a1, a2, mul_pow, ← Real.exp_nat_mul, mul_assoc, ← Real.exp_add]
    congr 2; push_cast; ring
  have hx : z * Real.exp ℓ ≤ 1 / 3 := by
    have := mul_le_mul_of_nonneg_right hz (Real.exp_pos ℓ).le
    rwa [div_mul_eq_mul_div, ← Real.exp_add, neg_add_cancel, Real.exp_zero] at this
  have hx0 : 0 ≤ z * Real.exp ℓ := by positivity
  have gs : Summable fun l : ℕ => (1/3 : ℝ) ^ (l + 1) :=
    (summable_geometric_of_lt_one (by norm_num) (by norm_num)).comp_injective
      (add_left_injective 1)
  have hle : ∀ l : ℕ, (z * Real.exp ℓ) ^ (l + 1) ≤ (1/3 : ℝ) ^ (l + 1) := fun l =>
    pow_le_pow_left₀ hx0 hx _
  have hs : Summable fun l : ℕ => (z * Real.exp ℓ) ^ (l + 1) :=
    Summable.of_nonneg_of_le (fun l => by positivity) hle gs
  refine dominates_of_order ρ fpos (hfam_nonneg z0.le A) (hfam_neg z A) (fun l => Real.exp_pos _)
    (fun l m _ => ?_) (by simpa only [hρh] using hs) ?_
  · have := symm_diff_bound hA hℓ hφ0 hφ m l
    simp only [φ, ρ] at this ⊢
    rw [← Real.exp_nat_mul, ← Real.log_le_log_iff (pow_pos (fpos _) _)
      (mul_pos (Real.exp_pos _) (mul_pos (fpos _) (fpos _))), Real.log_pow,
      Real.log_mul (Real.exp_pos _).ne' (mul_pos (fpos _) (fpos _)).ne', Real.log_exp,
      Real.log_mul (fpos _).ne' (fpos _).ne']
    push_cast; linarith
  · simp only [hρh, hfam_zero]
    have g : ∑' l : ℕ, (1/3 : ℝ) ^ (l + 1) = 1/2 := by
      simp only [pow_succ]; rw [tsum_mul_right, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
      norm_num
    have := hs.tsum_le_tsum hle gs
    rw [g] at this; linarith

end Schmid

