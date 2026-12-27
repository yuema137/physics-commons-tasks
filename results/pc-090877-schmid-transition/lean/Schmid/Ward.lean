import Schmid.Cyclic

/-!
# Uniqueness of the solution of the Ward identities (Section 7, Proposition 7.1)

The unknown is the moment functional `M` on polynomials in the modes: for a density of charge
`v₀`, `M (X (inl i) ⋯ X (inr j) ⋯)` stands for the Taylor coefficient
`∂_{v_{i+1}} ⋯ ∂_{v_{-(j+1)}} ⋯ Ψ` at vanishing nonzero modes.  The identity (6.3), differentiated
at zero modes, says `M (wardR n p) = 0` for all `p`; the mirror identity says `M (wardL n p) = 0`.
`ward_unique` : if `d v₀² ≠ j²` for all `j ∈ ℕ`, then `M` is determined by `M 1`.

Compared with the paper: no prefactor `exp(-(d/2)∑ v_k v_{-k}/k)`, no pair of commuting
Virasoro algebras (7.1), no irreducibility theorem, no rotation invariance.
-/

namespace Schmid
open Finset MvPolynomial

section ward
variable {K : Type*} [Field K]

/-- Polynomials in the modes `k > 0` (`inl`) and `k < 0` (`inr`). -/
abbrev Modes (K : Type*) [Field K] := MvPolynomial (ℕ ⊕ ℕ) K

/-- `k ∂/∂v_k`, `k ≥ 1`. -/
noncomputable def mL : ℕ → Modes K
  | 0 => 0
  | k + 1 => ((k + 1 : ℕ) : Modes K) * X (Sum.inl k)

/-- `k ∂/∂v_{-k}`, `k ≥ 1`. -/
noncomputable def mR : ℕ → Modes K
  | 0 => 0
  | k + 1 => ((k + 1 : ℕ) : Modes K) * X (Sum.inr k)

/-- First order part of (6.3), transposed (sign reversed). -/
noncomputable def sR (n : ℕ) : Derivation K (Modes K) (Modes K) :=
  mkDerivation K fun
    | Sum.inl i => if i + 1 ≤ n then mR (n - (i + 1)) else -mL (i + 1 - n)
    | Sum.inr i => mR (i + 1 + n)

/-- Mirror image of `sR`. -/
noncomputable def sL (n : ℕ) : Derivation K (Modes K) (Modes K) :=
  mkDerivation K fun
    | Sum.inr i => if i + 1 ≤ n then mL (n - (i + 1)) else -mR (i + 1 - n)
    | Sum.inl i => mL (i + 1 + n)

/-- Transposed Ward operator of (6.3). -/
noncomputable def wardR (v₀ d : K) (n : ℕ) (p : Modes K) : Modes K :=
  sR n p + (C v₀ * mR n + C d⁻¹ * ∑ a ∈ antidiagonal n, mR a.1 * mR a.2) * p

/-- Mirror image. -/
noncomputable def wardL (v₀ d : K) (n : ℕ) (p : Modes K) : Modes K :=
  sL n p + (C v₀ * mL n + C d⁻¹ * ∑ a ∈ antidiagonal n, mL a.1 * mL a.2) * p

/-- Embeddings of the one-sided Fock space. -/
noncomputable def φR : MvPolynomial ℕ K →ₐ[K] Modes K := aeval fun i => mR (i + 1)
noncomputable def φL : MvPolynomial ℕ K →ₐ[K] Modes K := aeval fun i => mL (i + 1)

lemma φR_y (k : ℕ) : φR (y k : MvPolynomial ℕ K) = mR k := by
  cases k <;> simp [y, φR, mR]
lemma φL_y (k : ℕ) : φL (y k : MvPolynomial ℕ K) = mL k := by
  cases k <;> simp [y, φL, mL]

lemma sR_mR (n k : ℕ) : sR n (mR k : Modes K) = (k : Modes K) * mR (k + n) := by
  cases k with
  | zero => simp [mR]
  | succ k => simp [mR, sR, mkDerivation_X]
lemma sL_mL (n k : ℕ) : sL n (mL k : Modes K) = (k : Modes K) * mL (k + n) := by
  cases k with
  | zero => simp [mL]
  | succ k => simp [mL, sL, mkDerivation_X]

lemma sR_φR (n : ℕ) (p : MvPolynomial ℕ K) : sR n (φR p) = φR (E n p) := by
  induction p using MvPolynomial.induction_on with
  | C a => simp [φR, ← MvPolynomial.algebraMap_eq]
  | add p q hp hq => simp only [map_add, hp, hq]
  | mul_X p i hp =>
    have hX : (X i : MvPolynomial ℕ K) = y (i + 1) := rfl
    rw [hX]
    simp only [map_mul, Derivation.leibniz, smul_eq_mul, map_add, hp, E_y, sR_mR, φR_y,
      map_natCast]
lemma sL_φL (n : ℕ) (p : MvPolynomial ℕ K) : sL n (φL p) = φL (E n p) := by
  induction p using MvPolynomial.induction_on with
  | C a => simp [φL, ← MvPolynomial.algebraMap_eq]
  | add p q hp hq => simp only [map_add, hp, hq]
  | mul_X p i hp =>
    have hX : (X i : MvPolynomial ℕ K) = y (i + 1) := rfl
    rw [hX]
    simp only [map_mul, Derivation.leibniz, smul_eq_mul, map_add, hp, E_y, sL_mL, φL_y,
      map_natCast]

lemma φR_C (c : K) : φR (C c) = C c := by simp [φR, ← MvPolynomial.algebraMap_eq]
lemma φL_C (c : K) : φL (C c) = C c := by simp [φL, ← MvPolynomial.algebraMap_eq]

lemma wardR_φR (v₀ d : K) (n : ℕ) (p : MvPolynomial ℕ K) :
    wardR v₀ d n (φR p) = φR (Cr v₀ d⁻¹ n p) := by
  simp only [wardR, sR_φR, Cr, quad, map_add, map_mul, map_sum, φR_y, φR_C]; ring
lemma wardL_φL (v₀ d : K) (n : ℕ) (p : MvPolynomial ℕ K) :
    wardL v₀ d n (φL p) = φL (Cr v₀ d⁻¹ n p) := by
  simp only [wardL, sL_φL, Cr, quad, map_add, map_mul, map_sum, φL_y, φL_C]; ring

/-- Span of products of positive modes of total weight `< l` with arbitrary negative modes. -/
noncomputable def Low (l : ℕ) : Submodule K (Modes K) :=
  Submodule.span K {p | ∃ (s : Multiset ℕ) (q : MvPolynomial ℕ K),
    s.sum < l ∧ p = (s.map mL).prod * φR q}

lemma mL_mul_low {l k : ℕ} {p : Modes K} (hp : p ∈ Low l) : mL k * p ∈ Low (k + l) := by
  induction hp using Submodule.span_induction with
  | mem p hp =>
    obtain ⟨s, q, hs, rfl⟩ := hp
    exact Submodule.subset_span ⟨k ::ₘ s, q, by simpa using hs, by simp [mul_assoc]⟩
  | zero => simp
  | add p q _ _ hp hq => rw [mul_add]; exact Submodule.add_mem _ hp hq
  | smul c p _ hp => rw [mul_smul_comm]; exact Submodule.smul_mem _ c hp

lemma sR_mL (n i : ℕ) : sR n (mL i : Modes K) =
    (i : Modes K) * (if i ≤ n then mR (n - i) else -mL (i - n)) := by
  cases i with
  | zero => simp [mL]
  | succ i => simp [mL, sR, mkDerivation_X]

/-- The Ward derivation lowers the weight in the positive modes. -/
lemma sR_low {n : ℕ} (hn : 1 ≤ n) (s : Multiset ℕ) :
    sR n ((s.map mL).prod : Modes K) ∈ Low s.sum := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons i s ih =>
    rw [Multiset.map_cons, Multiset.prod_cons, Derivation.leibniz, smul_eq_mul, smul_eq_mul,
      Multiset.sum_cons]
    refine Submodule.add_mem _ (mL_mul_low ih) ?_
    rcases Nat.eq_zero_or_pos i with rfl | hi
    · simp [mL]
    rw [sR_mL]
    split_ifs with h
    · have : ((i : ℕ) : Modes K) * mR (n - i) = φR ((i : MvPolynomial ℕ K) * y (n - i)) := by
        rw [map_mul, map_natCast, φR_y]
      rw [this]
      exact Submodule.subset_span ⟨s, _, by omega, rfl⟩
    · have : (s.map mL).prod * ((i : Modes K) * -mL (i - n)) =
          (((i - n) ::ₘ s).map mL).prod * φR (-(i : MvPolynomial ℕ K)) := by
        rw [Multiset.map_cons, Multiset.prod_cons, map_neg, map_natCast]; ring
      rw [this]
      exact Submodule.subset_span ⟨_, _, by rw [Multiset.sum_cons]; omega, rfl⟩

variable [CharZero K]

/-- **Uniqueness (Proposition 7.1, algebraic part).** -/
theorem ward_unique {v₀ d : K} (hd : d ≠ 0) (hh : ∀ j : ℕ, d * v₀ ^ 2 ≠ (j:K) ^ 2)
    (M : Modes K →ₗ[K] K)
    (hR : ∀ n, 1 ≤ n → ∀ p, M (wardR v₀ d n p) = 0)
    (hL : ∀ n, 1 ≤ n → ∀ p, M (wardL v₀ d n p) = 0)
    (h1 : M 1 = 0) : M = 0 := by
  have hγ : d⁻¹ ≠ 0 := inv_ne_zero hd
  have hh' : ∀ j : ℕ, v₀ ^ 2 ≠ d⁻¹ * (j:K) ^ 2 := fun j e => hh j (by
    rw [e, ← mul_assoc, mul_inv_cancel₀ hd, one_mul])
  have Csm : ∀ (c : K) (p : Modes K), M (C c * p) = c * M p := fun c p => by
    rw [← smul_eq_C_mul, map_smul, smul_eq_mul]
  -- only positive modes
  have left : ∀ p : MvPolynomial ℕ K, M (φL p) = 0 := fun p => by
    induction Cyc.cyclic_top hγ hh' p with
    | vac => simpa using h1
    | add _ _ h h' => rw [map_add, map_add, h, h', add_zero]
    | smul c _ h => rw [map_mul, φL_C, Csm, h, mul_zero]
    | cr hm _ _ => rw [← wardL_φL]; exact hL _ hm _
  -- induction on the weight of the positive modes
  have main : ∀ (l : ℕ) (s : Multiset ℕ), s.sum = l → ∀ q : MvPolynomial ℕ K,
      M ((s.map mL).prod * φR q) = 0 := by
    intro l
    induction l using Nat.strong_induction_on with
    | _ l ih =>
    intro s hs q
    have low : ∀ p ∈ Low (K := K) l, ∀ q, M (p * φR q) = 0 := fun p hp q => by
      induction hp using Submodule.span_induction with
      | mem p hp =>
        obtain ⟨t, r, ht, rfl⟩ := hp
        rw [mul_assoc, ← map_mul]; exact ih _ ht t rfl _
      | zero => simp
      | add p r _ _ hp hr => rw [add_mul, map_add, hp, hr, add_zero]
      | smul c p _ hp => rw [smul_mul_assoc, map_smul, hp, smul_zero]
    induction Cyc.cyclic_top hγ hh' q with
    | vac =>
      have : ((s.map mL).prod : Modes K) = φL ((s.map y).prod) := by
        rw [map_multiset_prod, Multiset.map_map]
        exact congrArg _ (Multiset.map_congr rfl fun k _ => (φL_y k).symm)
      rw [map_one, mul_one, this]; exact left _
    | add _ _ h h' => rw [map_add, mul_add, map_add, h, h', add_zero]
    | smul c _ h => rw [map_mul φR, φR_C, mul_left_comm, Csm, h, mul_zero]
    | @cr m hm q _ _ =>
      have e : (s.map mL).prod * φR (Cr v₀ d⁻¹ m q) =
          wardR v₀ d m ((s.map mL).prod * φR q) - sR m ((s.map mL).prod) * φR q := by
        rw [← wardR_φR]
        simp only [wardR, Derivation.leibniz, smul_eq_mul]; ring
      rw [e, map_sub, hR m hm, low _ (hs ▸ sR_low hm s), sub_zero]
  -- products span everything
  have span : ∀ p : Modes K, p ∈ Submodule.span K
      {p | ∃ (s : Multiset ℕ) (q : MvPolynomial ℕ K), p = (s.map mL).prod * φR q} := by
    intro p
    have cne : ∀ i : ℕ, ((i + 1 : ℕ) : K) ≠ 0 := fun i => by exact_mod_cast i.succ_ne_zero
    induction p using MvPolynomial.induction_on with
    | C a => exact Submodule.subset_span ⟨0, C a, by simp⟩
    | add p q hp hq => exact Submodule.add_mem _ hp hq
    | mul_X p i hp =>
      induction hp using Submodule.span_induction with
      | zero => simp
      | add p q _ _ hp hq => rw [add_mul]; exact Submodule.add_mem _ hp hq
      | smul c p _ hp => rw [smul_mul_assoc]; exact Submodule.smul_mem _ c hp
      | mem p hp =>
        obtain ⟨s, q, rfl⟩ := hp
        rcases i with i | i
        · have : (X (Sum.inl i) : Modes K) = C ((i + 1 : ℕ) : K)⁻¹ * mL (i + 1) := by
            rw [mL, ← map_natCast C, ← mul_assoc, ← C_mul, inv_mul_cancel₀ (cne i), C_1, one_mul]
          refine Submodule.subset_span ⟨(i + 1) ::ₘ s, C ((i + 1 : ℕ) : K)⁻¹ * q, ?_⟩
          rw [this, Multiset.map_cons, Multiset.prod_cons, map_mul, φR_C]; ring
        · have : (X (Sum.inr i) : Modes K) = C ((i + 1 : ℕ) : K)⁻¹ * mR (i + 1) := by
            rw [mR, ← map_natCast C, ← mul_assoc, ← C_mul, inv_mul_cancel₀ (cne i), C_1, one_mul]
          refine Submodule.subset_span ⟨s, C ((i + 1 : ℕ) : K)⁻¹ * (q * y (i + 1)), ?_⟩
          rw [this, map_mul, map_mul, φR_C, φR_y]; ring
  refine LinearMap.ext fun p => ?_
  induction span p using Submodule.span_induction with
  | mem p hp => obtain ⟨s, q, rfl⟩ := hp; exact main _ s rfl q
  | zero => simp
  | add p q _ _ hp hq => rw [map_add, hp, hq]; simp
  | smul c p _ hp => rw [map_smul, hp]; simp

/-- The case used in the paper: charge one, `0 < d < 1`. -/
theorem ward_unique_charge_one {d : ℝ} (h0 : 0 < d) (h1 : d < 1)
    (M : Modes ℂ →ₗ[ℂ] ℂ)
    (hR : ∀ n, 1 ≤ n → ∀ p, M (wardR 1 (d:ℂ) n p) = 0)
    (hL : ∀ n, 1 ≤ n → ∀ p, M (wardL 1 (d:ℂ) n p) = 0)
    (hM : M 1 = 0) : M = 0 := by
  refine ward_unique (by exact_mod_cast h0.ne') (fun j e => ?_) M hR hL hM
  have e' : d = (j:ℝ) ^ 2 := by
    have : (d:ℂ) = ((j:ℝ) ^ 2 : ℝ) := by rw [one_pow, mul_one] at e; rw [e]; push_cast; rfl
    exact_mod_cast this
  rcases Nat.eq_zero_or_pos j with rfl | hj
  · simp at e'; linarith
  · have : (1:ℝ) ≤ j := by exact_mod_cast hj
    nlinarith

end ward
end Schmid

