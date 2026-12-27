import Schmid.Ginibre

/-!
# When does one site function dominate another?

* `villain_dominates` : `h^Q` dominates `h^{Q'}` for `0 < Q' ≤ Q` (Lemma 2.1(a), Villain case).
* `dominates_of_order` : the order of the paper before (2.1) (`2 ∑_{l≥1} h_l ρ_l(f) ≤ h_0`)
  implies domination (this is the operator bound inside Lemma 2.2).
-/

namespace Schmid

open Finset

lemma parity_psd : PSD fun p r : ℤ => if Even (p + r) then (1:ℝ) else 0 := by
  have h := ((PSD.one (ι := ℤ)).add (PSD.rankOne fun p : ℤ => ((-1 : ℝ) ^ p))).smul
    (a := 1/2) (by norm_num)
  convert h using 3 with p r
  rw [← zpow_add₀ (by norm_num : (-1:ℝ) ≠ 0)]
  split_ifs with e
  · rw [e.neg_one_zpow]; norm_num
  · rw [(Int.not_even_iff_odd.1 e).neg_one_zpow]; norm_num

/-- Villain function `Q^{m²}`, written as an exponential. -/
noncomputable def villain (a : ℝ) (m : ℤ) : ℝ := Real.exp (-a * (m:ℝ)^2)

/-- `a = log 1/Q`: a larger `Q` dominates. -/
lemma villain_dominates {a a' : ℝ} (h : a ≤ a') : Dominates (villain a) (villain a') := by
  have h1 := (PSD.rankOne fun p : ℤ => (p:ℝ)).smul (a := (a' - a)/2) (by linarith)
  have h2 := (PSD.rankOne fun p : ℤ => Real.exp (-(a + a')/4 * (p:ℝ)^2)).mul h1.exp
  unfold Dominates
  convert parity_psd.mul h2 using 3 with p r
  unfold dup
  split_ifs with e
  · obtain ⟨m, hm⟩ := e
    obtain ⟨l, rfl⟩ : ∃ l, p = m + l := ⟨p - m, by ring⟩
    obtain rfl : r = m - l := by omega
    rw [show (m + l + (m - l)) / 2 = m by omega, show (m + l - (m - l)) / 2 = l by omega,
      villain, villain, one_mul, ← Real.exp_add, ← Real.exp_add, ← Real.exp_add]
    congr 1; push_cast; ring
  · simp

/-- Two-point PSD kernel. -/
lemma two_point_psd {ι : Type*} (u w : ι → ℝ) {a b c : ℝ} (ha : 0 < a) (h : c^2 ≤ a * b) :
    PSD fun p r => a * (u p * u r) + c * (u p * w r + w p * u r) + b * (w p * w r) := by
  have h1 := (PSD.rankOne fun p => u p + c / a * w p).smul ha.le
  have h2 := (PSD.rankOne w).smul (a := b - c^2/a) (by
    rw [sub_nonneg, div_le_iff₀ ha]; linarith)
  convert h1.add h2 using 3 with p r
  field_simp; ring

/-- **Domination from the order of the paper.**  `ρ l` is any bound for
`sup_m f_m/(f_{m-l} f_{m+l})^{1/2}`. -/
theorem dominates_of_order {f h : ℤ → ℝ} (ρ : ℕ → ℝ)
    (fpos : ∀ m, 0 < f m) (h0 : ∀ m, 0 ≤ h m) (eh : ∀ m, h (-m) = h m)
    (ρ0 : ∀ l, 0 < ρ l)
    (hρ : ∀ (l : ℕ) (m : ℤ), 1 ≤ l → f m ^ 2 ≤ ρ l ^ 2 * (f (m - l) * f (m + l)))
    (hs : Summable fun l : ℕ => h (l + 1) * ρ (l + 1))
    (hle : 2 * ∑' l : ℕ, h (l + 1) * ρ (l + 1) ≤ h 0) :
    Dominates f h := by
  classical
  let δ : ℤ → ℤ → ℝ := fun a p => if p = a then 1 else 0
  -- diagonal kernel
  have hdiag : PSD fun p r : ℤ => if p = r then f p else 0 := by
    refine PSD.hasSum (σ := ℤ) (L := fun a p r => f a * (δ a p * δ a r))
      (fun a => (PSD.rankOne _).smul (fpos a).le) fun p r => ?_
    convert hasSum_ite_eq p (if p = r then f p else 0) using 2 with a
    simp only [δ]; by_cases h1 : a = p <;> by_cases h2 : p = r <;> grind
  -- the kernel of distance 2l, completed by a diagonal
  have hoff : ∀ l : ℕ, 1 ≤ l → PSD fun p r : ℤ =>
      2 * ρ l * (if p = r then f p else 0) +
        (if p = r + 2 * l ∨ r = p + 2 * l then f ((p + r) / 2) else 0) := by
    intro l hl
    let P : ℤ → ℤ → ℤ → ℝ := fun m p r =>
      (ρ l * f (m + l)) * (δ (m + l) p * δ (m + l) r)
        + f m * (δ (m + l) p * δ (m - l) r + δ (m - l) p * δ (m + l) r)
        + (ρ l * f (m - l)) * (δ (m - l) p * δ (m - l) r)
    refine PSD.hasSum (σ := ℤ) (L := P)
      (fun m => two_point_psd _ _ (mul_pos (ρ0 l) (fpos _)) ?_) fun p r => ?_
    · refine (hρ l m hl).trans_eq (by ring)
    · have s1 : HasSum (fun m => (ρ l * f (m + l)) * (δ (m + l) p * δ (m + l) r))
          (ρ l * (if p = r then f p else 0)) := by
        convert hasSum_ite_eq (p - l) (ρ l * (if p = r then f p else 0)) using 2 with m
        simp only [δ]; by_cases h1 : m = p - l <;> by_cases h2 : p = r <;> grind
      have s2 : HasSum (fun m => (ρ l * f (m - l)) * (δ (m - l) p * δ (m - l) r))
          (ρ l * (if p = r then f p else 0)) := by
        convert hasSum_ite_eq (p + l) (ρ l * (if p = r then f p else 0)) using 2 with m
        simp only [δ]; by_cases h1 : m = p + l <;> by_cases h2 : p = r <;> grind
      have s3 : HasSum (fun m => f m * (δ (m + l) p * δ (m - l) r))
          (if p = r + 2 * l then f ((p + r) / 2) else 0) := by
        convert hasSum_ite_eq (p - l) (if p = r + 2 * l then f ((p + r) / 2) else 0) using 2 with m
        simp only [δ]
        by_cases h1 : m = p - l
        · by_cases h2 : p = r + 2 * l
          · have : (p + r) / 2 = m := by omega
            grind
          · grind
        · grind
      have s4 : HasSum (fun m => f m * (δ (m - l) p * δ (m + l) r))
          (if r = p + 2 * l then f ((p + r) / 2) else 0) := by
        convert hasSum_ite_eq (p + l) (if r = p + 2 * l then f ((p + r) / 2) else 0) using 2 with m
        simp only [δ]
        by_cases h1 : m = p + l
        · by_cases h2 : r = p + 2 * l
          · have : (p + r) / 2 = m := by omega
            grind
          · grind
        · grind
      convert ((s1.add s2).add (s3.add s4)) using 1
      · ext m; simp only [P]; ring
      · by_cases h1 : p = r + 2 * l <;> by_cases h2 : r = p + 2 * l
        · omega
        · rw [ite_eq_left (Or.inl h1), ite_eq_left h1, ite_eq_right h2]; ring
        · rw [ite_eq_left (Or.inr h2), ite_eq_right h1, ite_eq_left h2]; ring
        · rw [ite_eq_right (not_or.2 ⟨h1, h2⟩), ite_eq_right h1, ite_eq_right h2]; ring
  -- assemble
  have hsum : PSD fun p r : ℤ => ∑' l : ℕ, h (l + 1) *
      (2 * ρ (l + 1) * (if p = r then f p else 0) +
        (if p = r + 2 * ((l + 1 : ℕ) : ℤ) ∨ r = p + 2 * ((l + 1 : ℕ) : ℤ)
          then f ((p + r) / 2) else 0)) := by
    refine PSD.hasSum (σ := ℕ) (fun l => (hoff (l + 1) (by omega)).smul (h0 (l + 1))) fun p r => ?_
    refine Summable.hasSum ?_
    have a1 := hs.mul_left (2 * (if p = r then f p else 0))
    have a2 : Summable fun l : ℕ => h (l + 1) *
        (if p = r + 2 * ((l + 1 : ℕ) : ℤ) ∨ r = p + 2 * ((l + 1 : ℕ) : ℤ)
          then f ((p + r) / 2) else 0) := by
      refine summable_of_ne_finset_zero (s := Finset.range ((p - r).natAbs + 1)) fun l hl => ?_
      rw [Finset.mem_range] at hl
      rw [ite_eq_right (by omega), mul_zero]
    refine (a1.add a2).congr fun l => by ring
  have hrest := hdiag.smul (sub_nonneg.2 hle)
  unfold Dominates
  convert hrest.add hsum using 3 with p r
  by_cases hpr : p = r
  · subst hpr
    have e1 : ∀ l : ℕ, h (l + 1) * (2 * ρ (l + 1) * (if p = p then f p else 0) +
        (if p = p + 2 * ((l + 1 : ℕ) : ℤ) ∨ p = p + 2 * ((l + 1 : ℕ) : ℤ)
          then f ((p + p) / 2) else 0)) = (2 * f p) * (h (l + 1) * ρ (l + 1)) := fun l => by
      have hn : ¬ (p = p + 2 * ((l + 1 : ℕ) : ℤ) ∨ p = p + 2 * ((l + 1 : ℕ) : ℤ)) := by omega
      rw [ite_eq_right hn, ite_eq_left rfl]; ring
    rw [tsum_congr e1, tsum_mul_left, ite_eq_left rfl]
    have := dup_add_sub f h p 0
    simp only [add_zero, sub_zero] at this
    rw [this]; ring
  · simp only [hpr, ite_false, mul_zero, zero_add]
    unfold dup
    split_ifs with e
    · obtain ⟨m, hm⟩ := e
      obtain ⟨l, rfl⟩ : ∃ l, p = m + l := ⟨p - m, by ring⟩
      obtain rfl : r = m - l := by omega
      have hl : l ≠ 0 := by rintro rfl; simp at hpr
      rw [tsum_eq_single (l.natAbs - 1)]
      · rw [ite_eq_left (by omega), show (m + l - (m - l)) / 2 = l by omega, mul_comm]
        congr 1
        rcases (by omega : ((l.natAbs - 1 : ℕ) : ℤ) + 1 = l ∨
          ((l.natAbs - 1 : ℕ) : ℤ) + 1 = -l) with h' | h' <;> rw [h']
        exact (eh l).symm
      · intro k hk
        rw [ite_eq_right (by omega), mul_zero]
    · symm
      convert tsum_zero with l
      rw [ite_eq_right, mul_zero]
      rintro (h' | h')
      · exact e ⟨r + (l + 1 : ℕ), by rw [h']; ring⟩
      · exact e ⟨p + (l + 1 : ℕ), by rw [h']; ring⟩

end Schmid

