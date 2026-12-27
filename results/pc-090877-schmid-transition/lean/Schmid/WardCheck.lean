import Schmid.Ward

/-!
# Checks on the Ward operators

* `sR_mode`, `sL_mode` : in the two-sided notation `X_g`, `g ∈ ℤ∖{0}` (dual variable of `v_g`),
  `sR n X_g = (n - g) X_{g-n}` and `sL n X_g = (n + g) X_{g+n}` (with `X_0 := 0`).  This is
  exactly minus the transpose of `∑_{k≠0} k v_{k+n} ∂/∂v_k`, mode `v_g`: `k = g - n`.  The mode
  `v_0 = v₀` (`k = -n`) gives the term `n v₀ X_{-n} = v₀ mR n` of `wardR`, and
  `(1/d) ∑_j j(n-j) X_{-j} X_{-(n-j)} = d⁻¹ ∑ mR a.1 * mR a.2`.  So `M ∘ wardR = 0` is (6.3).
* `ward_constant` : the constant path (`M` = constant coefficient) satisfies all identities, so
  the hypotheses of `ward_unique` are satisfiable with `M 1 = 1`.
* `ward_solution` : hence every solution is `M 1` times the constant-path functional.
-/

namespace Schmid
open Finset MvPolynomial
variable {K : Type*} [Field K]

/-- Dual variable of the mode `v_g`. -/
noncomputable def mode (g : ℤ) : Modes K :=
  if 0 < g then X (Sum.inl (g.toNat - 1)) else if g < 0 then X (Sum.inr ((-g).toNat - 1)) else 0

lemma mL_mode (k : ℕ) : (mL k : Modes K) = (k : Modes K) * mode (k : ℤ) := by
  cases k with
  | zero => simp [mL]
  | succ k =>
    have h : (0:ℤ) < ((k + 1 : ℕ) : ℤ) := by omega
    rw [mode, ite_eq_left h, mL]; congr 3
lemma mR_mode (k : ℕ) : (mR k : Modes K) = (k : Modes K) * mode (-(k : ℤ)) := by
  cases k with
  | zero => simp [mR]
  | succ k =>
    have h : ¬ (0:ℤ) < -((k + 1 : ℕ) : ℤ) := by omega
    have h' : -((k + 1 : ℕ) : ℤ) < 0 := by omega
    rw [mode, ite_eq_right h, ite_eq_left h', mR]; congr 3

theorem sR_mode (n : ℕ) {g : ℤ} (hg : g ≠ 0) :
    sR n (mode g : Modes K) = (((n:ℤ) - g : ℤ) : Modes K) * mode (g - n) := by
  rcases lt_or_gt_of_ne hg with h | h
  · obtain ⟨i, rfl⟩ : ∃ i : ℕ, g = -((i + 1 : ℕ) : ℤ) := ⟨(-g).toNat - 1, by omega⟩
    have h1 : (mode (-((i + 1 : ℕ) : ℤ)) : Modes K) = X (Sum.inr i) := by
      rw [mode, ite_eq_right (by omega), ite_eq_left (by omega)]; congr 2
    rw [h1, sR, mkDerivation_X]
    change mR (i + 1 + n) = _
    rw [mR_mode]; push_cast; congr 1
    · ring
    · congr 1; ring
  · obtain ⟨i, rfl⟩ : ∃ i : ℕ, g = ((i + 1 : ℕ) : ℤ) := ⟨g.toNat - 1, by omega⟩
    have h1 : (mode ((i + 1 : ℕ) : ℤ) : Modes K) = X (Sum.inl i) := by
      rw [mode, ite_eq_left (by omega)]; congr 2
    rw [h1, sR, mkDerivation_X]
    change (if i + 1 ≤ n then mR (n - (i + 1)) else -mL (i + 1 - n)) = _
    split_ifs with hc
    · rw [mR_mode, Nat.cast_sub hc]; push_cast [Nat.cast_sub hc]; congr 1
      congr 1; ring
    · have hc' : n ≤ i + 1 := by omega
      rw [mL_mode, Nat.cast_sub hc']; push_cast [Nat.cast_sub hc']; ring

theorem sL_mode (n : ℕ) {g : ℤ} (hg : g ≠ 0) :
    sL n (mode g : Modes K) = (((n:ℤ) + g : ℤ) : Modes K) * mode (g + n) := by
  rcases lt_or_gt_of_ne hg with h | h
  · obtain ⟨i, rfl⟩ : ∃ i : ℕ, g = -((i + 1 : ℕ) : ℤ) := ⟨(-g).toNat - 1, by omega⟩
    have h1 : (mode (-((i + 1 : ℕ) : ℤ)) : Modes K) = X (Sum.inr i) := by
      rw [mode, ite_eq_right (by omega), ite_eq_left (by omega)]; congr 2
    rw [h1, sL, mkDerivation_X]
    change (if i + 1 ≤ n then mL (n - (i + 1)) else -mR (i + 1 - n)) = _
    split_ifs with hc
    · rw [mL_mode, Nat.cast_sub hc]; push_cast [Nat.cast_sub hc]
      rw [show (n:ℤ) - (i + 1) = -(i + 1) + n by ring]; ring
    · have hc' : n ≤ i + 1 := by omega
      rw [mR_mode, Nat.cast_sub hc']; push_cast [Nat.cast_sub hc']
      rw [show -((i:ℤ) + 1 - n) = -(i + 1) + n by ring]; ring
  · obtain ⟨i, rfl⟩ : ∃ i : ℕ, g = ((i + 1 : ℕ) : ℤ) := ⟨g.toNat - 1, by omega⟩
    have h1 : (mode ((i + 1 : ℕ) : ℤ) : Modes K) = X (Sum.inl i) := by
      rw [mode, ite_eq_left (by omega)]; congr 2
    rw [h1, sL, mkDerivation_X]
    change mL (i + 1 + n) = _
    rw [mL_mode]; push_cast; ring

/-- The moment functional of the constant path (all nonzero modes vanish). -/
noncomputable def constPath : Modes K →ₗ[K] K where
  toFun p := constantCoeff p
  map_add' p q := map_add _ p q
  map_smul' c p := by
    rw [smul_eq_C_mul, map_mul, constantCoeff_C, RingHom.id_apply, smul_eq_mul]

lemma constPath_apply (p : Modes K) : constPath p = constantCoeff p := rfl

lemma cc_mL (k : ℕ) : constantCoeff (mL k : Modes K) = 0 := by cases k <;> simp [mL]
lemma cc_mR (k : ℕ) : constantCoeff (mR k : Modes K) = 0 := by cases k <;> simp [mR]

lemma cc_deriv (D : Derivation K (Modes K) (Modes K)) (h : ∀ i, constantCoeff (D (X i)) = 0)
    (p : Modes K) : constantCoeff (D p) = 0 := by
  induction p using MvPolynomial.induction_on with
  | C a => rw [← MvPolynomial.algebraMap_eq, D.map_algebraMap, map_zero]
  | add p q hp hq => rw [map_add, map_add, hp, hq, add_zero]
  | mul_X p i hp => simp [Derivation.leibniz, h, hp]

theorem ward_constant (v₀ d : K) (n : ℕ) (p : Modes K) :
    constPath (wardR v₀ d n p) = 0 ∧ constPath (wardL v₀ d n p) = 0 := by
  have hR : constantCoeff (sR n p) = 0 := cc_deriv _ (fun i => by
    rcases i with i | i <;> rw [sR, mkDerivation_X]
    · change constantCoeff (if i + 1 ≤ n then mR (n - (i + 1)) else -mL (i + 1 - n)) = 0
      split_ifs <;> simp [cc_mL, cc_mR]
    · exact cc_mR _) p
  have hL : constantCoeff (sL n p) = 0 := cc_deriv _ (fun i => by
    rcases i with i | i <;> rw [sL, mkDerivation_X]
    · exact cc_mL _
    · change constantCoeff (if i + 1 ≤ n then mL (n - (i + 1)) else -mR (i + 1 - n)) = 0
      split_ifs <;> simp [cc_mL, cc_mR]) p
  constructor
  · simp [constPath_apply, wardR, hR, cc_mR, map_sum]
  · simp [constPath_apply, wardL, hL, cc_mL, map_sum]

/-- **Proposition 7.1, algebraic form.**  Every solution of the Ward identities is a multiple of
the functional of the constant path. -/
theorem ward_solution [CharZero K] {v₀ d : K} (hd : d ≠ 0)
    (hh : ∀ j : ℕ, d * v₀ ^ 2 ≠ (j:K) ^ 2) (M : Modes K →ₗ[K] K)
    (hR : ∀ n, 1 ≤ n → ∀ p, M (wardR v₀ d n p) = 0)
    (hL : ∀ n, 1 ≤ n → ∀ p, M (wardL v₀ d n p) = 0) (p : Modes K) :
    M p = M 1 * constantCoeff p := by
  have := ward_unique hd hh (M - M 1 • constPath)
    (fun n hn p => by simp [hR n hn p, (ward_constant v₀ d n p).1])
    (fun n hn p => by simp [hL n hn p, (ward_constant v₀ d n p).2])
    (by simp [constPath_apply])
  have h := congrArg (fun φ : Modes K →ₗ[K] K => φ p) this
  simp only [LinearMap.sub_apply, LinearMap.smul_apply, constPath_apply, smul_eq_mul,
    LinearMap.zero_apply] at h
  exact sub_eq_zero.1 h

end Schmid

