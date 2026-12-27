import Mathlib.RingTheory.RootsOfUnity.Complex
import Mathlib.RingTheory.Polynomial.Cyclotomic.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic

/-!
# Reflection positivity implies monotone Fourier coefficients (replaces Widder's theorem)

`G` is an even, `2n`-periodic function on `ℤ` (a two-point function on a time lattice of `2n`
points) that is reflection positive about a bond: the matrix `G (i+j+1)`, `0 ≤ i,j < n`, is
positive semidefinite.  Then its Fourier coefficients are nonincreasing in `k ∈ [0, n]`
(`fourier_antitone`).  This is the lattice form of Lemma 9.3; the proof is an exact sum of
squares, with `g_k(λ) = ∏_{0 ≤ j ≤ n, j ≠ k,k+1} (λ - e^{iπj/n})`:

`∑_{t=1}^{2n-1} [cos(πkt/n) - cos(π(k+1)t/n)] λ^{t-1} = (cos(πk/n) - cos(π(k+1)/n)) g_k(λ) g̅_k(λ)`.
-/

namespace Schmid
open Finset Polynomial

namespace Mono

/-- `ζ = e^{iπ/n}`. -/
noncomputable def ζ (n : ℕ) : ℂ := Complex.exp (2 * Real.pi * Complex.I / ((2 * n : ℕ) : ℂ))

lemma ζ_prim {n : ℕ} (hn : 0 < n) : IsPrimitiveRoot (ζ n) (2 * n) :=
  Complex.isPrimitiveRoot_exp _ (by omega)

lemma ζ_ne (n : ℕ) : ζ n ≠ 0 := Complex.exp_ne_zero _

/-- `cos(πk/n)`. -/
noncomputable def c (n k : ℕ) : ℝ := Real.cos (Real.pi * k / n)

lemma ζ_pow {n : ℕ} (hn : 0 < n) (k : ℕ) :
    ζ n ^ k = Complex.exp ((Real.pi * k / n : ℝ) * Complex.I) := by
  have : (n:ℂ) ≠ 0 := by exact_mod_cast hn.ne'
  rw [ζ, ← Complex.exp_nat_mul]; congr 1; push_cast; field_simp

lemma ζ_add {n : ℕ} (hn : 0 < n) (k : ℕ) : ζ n ^ k + (ζ n ^ k)⁻¹ = 2 * (c n k : ℂ) := by
  rw [ζ_pow hn, ← Complex.exp_neg, c, Complex.ofReal_cos, Complex.two_cos, neg_mul]

lemma ζ_conj {n : ℕ} (hn : 0 < n) (k : ℕ) : (starRingEnd ℂ) (ζ n ^ k) = (ζ n ^ k)⁻¹ := by
  rw [ζ_pow hn, ← Complex.exp_conj, ← Complex.exp_neg]; simp

/-- `D_k = X² - 2 cos(πk/n) X + 1 = (X - ζ^k)(X - ζ^{-k})`. -/
noncomputable def D (n k : ℕ) : ℂ[X] := (X - C (ζ n ^ k)) * (X - C ((ζ n ^ k)⁻¹))

lemma D_eq {n : ℕ} (hn : 0 < n) (k : ℕ) : D n k = X ^ 2 - C (2 * (c n k : ℂ)) * X + 1 := by
  have h : C (ζ n ^ k) * C ((ζ n ^ k)⁻¹) = (1 : ℂ[X]) := by
    rw [← C_mul, mul_inv_cancel₀ (pow_ne_zero _ (ζ_ne n)), C_1]
  rw [D, ← ζ_add hn, C_add]; linear_combination h

lemma prod_all {n : ℕ} (hn : 0 < n) :
    (X : ℂ[X]) ^ (2 * n) - 1 = ∏ j ∈ range (2 * n), (X - C (ζ n ^ j)) := by
  have hp := ζ_prim hn
  rw [X_pow_sub_one_eq_prod (by omega) hp]
  refine (Finset.prod_bij (fun j _ => ζ n ^ j) ?_ ?_ ?_ fun _ _ => rfl).symm
  · intro j _
    rw [mem_nthRootsFinset (by omega), ← pow_mul, mul_comm, pow_mul, hp.pow_eq_one, one_pow]
  · intro i hi j hj h
    exact hp.pow_inj (mem_range.1 hi) (mem_range.1 hj) h
  · intro x hx
    rw [mem_nthRootsFinset (by omega)] at hx
    have : NeZero (2 * n) := ⟨by omega⟩
    obtain ⟨i, hi, rfl⟩ := hp.eq_pow_of_pow_eq_one hx
    exact ⟨i, mem_range.2 hi, rfl⟩

lemma prod_D {n : ℕ} (hn : 0 < n) :
    ∏ j ∈ range (n + 1), D n j = ((X : ℂ[X]) ^ 2 - 1) * (X ^ (2 * n) - 1) := by
  have hp := ζ_prim hn
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have hneg : ζ (m + 1) ^ (m + 1) = -1 := by
    rw [ζ_pow hn]
    have : ((m + 1 : ℕ) : ℝ) ≠ 0 := by positivity
    rw [mul_div_assoc, div_self this, mul_one, Complex.exp_pi_mul_I]
  have h1 : ∏ j ∈ range (m + 1 + 1), (X - C ((ζ (m + 1) ^ j)⁻¹)) =
      ((X : ℂ[X]) ^ 2 - 1) * ∏ j ∈ range m, (X - C (ζ (m + 1) ^ (m + 2 + j))) := by
    rw [Finset.prod_range_succ, Finset.prod_range_succ', hneg,
      ← Finset.prod_range_reflect (fun j => (X : ℂ[X]) - C (ζ (m + 1) ^ (m + 2 + j)))]
    have : ∏ j ∈ range m, ((X : ℂ[X]) - C (ζ (m + 1) ^ (m + 2 + (m - 1 - j)))) =
        ∏ j ∈ range m, (X - C ((ζ (m + 1) ^ (j + 1))⁻¹)) := by
      refine Finset.prod_congr rfl fun j hj => ?_
      have hj := mem_range.1 hj
      congr 2
      refine eq_inv_of_mul_eq_one_left ?_
      rw [← pow_add,
        show m + 2 + (m - 1 - j) + (j + 1) = 2 * (m + 1) by omega, hp.pow_eq_one]
    rw [this]
    simp only [pow_zero, inv_one, C_1, inv_neg, C_neg]; ring
  have h2 := prod_all hn
  rw [show 2 * (m + 1) = m + 2 + m by ring, Finset.prod_range_add] at h2
  simp only [D]
  rw [Finset.prod_mul_distrib, h1, show 2 * (m + 1) = m + 2 + m by ring, h2]; ring

/-- The square root `g_k`. -/
noncomputable def g (n k : ℕ) : ℂ[X] :=
  ∏ j ∈ ((range (n + 1)).erase k).erase (k + 1), (X - C (ζ n ^ j))
noncomputable def g' (n k : ℕ) : ℂ[X] :=
  ∏ j ∈ ((range (n + 1)).erase k).erase (k + 1), (X - C ((ζ n ^ j)⁻¹))

lemma g'_coeff {n : ℕ} (hn : 0 < n) (k i : ℕ) :
    (g' n k).coeff i = (starRingEnd ℂ) ((g n k).coeff i) := by
  have : g' n k = (g n k).map (starRingEnd ℂ) := by
    simp only [g, g', Polynomial.map_prod, Polynomial.map_sub, map_X, map_C, ζ_conj hn]
  rw [this, coeff_map]

lemma g_natDegree {n k : ℕ} (hk : k < n) : (g n k).natDegree < n := by
  rw [g, natDegree_prod _ _ fun j _ => X_sub_C_ne_zero _]
  simp only [natDegree_X_sub_C, sum_const, smul_eq_mul, mul_one]
  rw [card_erase_of_mem (by simp; omega), card_erase_of_mem (by simp; omega), card_range]; omega

lemma g'_natDegree {n k : ℕ} (hk : k < n) : (g' n k).natDegree < n := by
  rw [g', natDegree_prod _ _ fun j _ => X_sub_C_ne_zero _]
  simp only [natDegree_X_sub_C, sum_const, smul_eq_mul, mul_one]
  rw [card_erase_of_mem (by simp; omega), card_erase_of_mem (by simp; omega), card_range]; omega

/-- `∑_{t<N} cos(πkt/n) X^t` -/
noncomputable def F (n k : ℕ) : ℂ[X] :=
  ∑ t ∈ range (2 * n), C ((Real.cos (Real.pi * k / n * t) : ℝ) : ℂ) * X ^ t

lemma F_mul_D {n : ℕ} (hn : 0 < n) (k : ℕ) :
    F n k * D n k = (1 - X ^ (2 * n)) * (1 - C (c n k : ℂ) * X) := by
  set z := ζ n ^ k with hz
  have hz0 : z ≠ 0 := pow_ne_zero _ (ζ_ne n)
  have e1 : ∀ t : ℕ, ((Real.cos (Real.pi * k / n * t) : ℝ) : ℂ) = (z ^ t + z⁻¹ ^ t) / 2 := by
    intro t
    have : z = Complex.exp ((Real.pi * k / n : ℝ) * Complex.I) := ζ_pow hn k
    rw [this, ← Complex.exp_neg, ← Complex.exp_nat_mul, ← Complex.exp_nat_mul,
      Complex.ofReal_cos, Complex.cos]
    congr 2 <;> congr 1 <;> push_cast <;> ring
  have hF : C 2 * F n k = ∑ t ∈ range (2 * n), (C z * X) ^ t +
      ∑ t ∈ range (2 * n), (C z⁻¹ * X) ^ t := by
    rw [F, Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [e1, mul_pow, mul_pow, ← mul_assoc, ← C_mul, ← C_pow, ← C_pow, ← add_mul, ← C_add]
    congr 2; ring
  have hN : z ^ (2 * n) = 1 := by
    rw [hz, ← pow_mul, mul_comm, pow_mul, (ζ_prim hn).pow_eq_one, one_pow]
  have g1 : (∑ t ∈ range (2 * n), (C z * X) ^ t) * (1 - C z * X) = 1 - X ^ (2 * n) := by
    have := geom_sum_mul_neg (C z * X) (2 * n)
    rw [this, mul_pow, ← C_pow, hN, C_1, one_mul]
  have g2 : (∑ t ∈ range (2 * n), (C z⁻¹ * X) ^ t) * (1 - C z⁻¹ * X) = 1 - X ^ (2 * n) := by
    have := geom_sum_mul_neg (C z⁻¹ * X) (2 * n)
    rw [this, mul_pow, ← C_pow, inv_pow, hN, inv_one, C_1, one_mul]
  have hc : (C z + C z⁻¹ : ℂ[X]) = C 2 * C (c n k : ℂ) := by
    rw [← C_add, ζ_add hn, C_mul]
  have hzz : C z * C z⁻¹ = (1 : ℂ[X]) := by rw [← C_mul, mul_inv_cancel₀ hz0, C_1]
  have hD : D n k = (1 - C z * X) * (1 - C z⁻¹ * X) := by
    rw [D]; linear_combination (1 - X ^ 2) * hzz
  have h2 : (C 2 : ℂ[X]) ≠ 0 := C_ne_zero.2 two_ne_zero
  apply mul_left_cancel₀ h2
  rw [← mul_assoc, hF, hD]
  have h2' : (C 2 : ℂ[X]) = 2 := rfl
  rw [h2'] at hc ⊢
  linear_combination (1 - C z⁻¹ * X) * g1 + (1 - C z * X) * g2 - (1 - X ^ (2 * n)) * X * hc

/-- **The sum-of-squares identity.** -/
lemma sos {n k : ℕ} (hk : k < n) :
    F n k - F n (k + 1) = C ((c n k : ℂ) - c n (k + 1)) * X * (g n k * g' n k) := by
  have hn : 0 < n := by omega
  have hprod : D n k * D n (k + 1) * (g n k * g' n k) = (X ^ 2 - 1) * (X ^ (2 * n) - 1) := by
    rw [← prod_D hn, ← Finset.mul_prod_erase (range (n + 1)) _ (a := k) (by simp; omega),
      ← Finset.mul_prod_erase ((range (n + 1)).erase k) _ (a := k + 1) (by simp; omega),
      g, g', ← Finset.prod_mul_distrib, mul_assoc]
    rfl
  have hne : D n k * D n (k + 1) ≠ 0 := by
    simp only [D]
    exact mul_ne_zero (mul_ne_zero (X_sub_C_ne_zero _) (X_sub_C_ne_zero _))
      (mul_ne_zero (X_sub_C_ne_zero _) (X_sub_C_ne_zero _))
  apply mul_left_cancel₀ hne
  have h1 := F_mul_D hn k
  have h2 := F_mul_D hn (k + 1)
  have d1 := D_eq hn k
  have d2 := D_eq hn (k + 1)
  have t2 : (C 2 : ℂ[X]) = 2 := rfl
  simp only [C_mul, t2] at d1 d2
  rw [C_sub]
  calc D n k * D n (k + 1) * (F n k - F n (k + 1))
      = D n (k + 1) * (F n k * D n k) - D n k * (F n (k + 1) * D n (k + 1)) := by ring
    _ = (C (c n k : ℂ) - C (c n (k + 1) : ℂ)) * X * ((X ^ 2 - 1) * (X ^ (2 * n) - 1)) := by
        rw [h1, h2, d1, d2]; ring
    _ = _ := by rw [← hprod]; ring

end Mono

open Mono in
/-- **Monotonicity from reflection positivity** (lattice form of Lemma 9.3).  Only the values
`G 1, …, G (2n-1)` enter the hypothesis; `G 0` is arbitrary. -/
theorem fourier_antitone {n : ℕ} (G : ℕ → ℝ)
    (RP : ∀ x : ℕ → ℝ, 0 ≤ ∑ i ∈ range n, ∑ j ∈ range n, x i * x j * G (i + j + 1))
    {k : ℕ} (hk : k < n) :
    ∑ t ∈ range (2 * n), G t * Real.cos (Real.pi * (k + 1 : ℕ) / n * t) ≤
      ∑ t ∈ range (2 * n), G t * Real.cos (Real.pi * k / n * t) := by
  have hn : 0 < n := by omega
  -- the linear functional `X^t ↦ G t`
  let ℓ : ℂ[X] →ₗ[ℂ] ℂ := Polynomial.lsum fun t => (LinearMap.mulRight ℂ ((G t : ℝ) : ℂ))
  have ℓm : ∀ (a : ℂ) (t : ℕ), ℓ (C a * X ^ t) = a * G t := fun a t => by
    simp only [ℓ, Polynomial.lsum_apply]
    rw [C_mul_X_pow_eq_monomial, sum_monomial_index] <;> simp
  have hF : ∀ k, ℓ (F n k) =
      ((∑ t ∈ range (2 * n), G t * Real.cos (Real.pi * k / n * t) : ℝ) : ℂ) := fun k => by
    rw [F, map_sum, Complex.ofReal_sum]
    exact Finset.sum_congr rfl fun t _ => by rw [ℓm]; push_cast; ring
  let a : ℕ → ℂ := (g n k).coeff
  have hsq : ℓ (X * (g n k * g' n k)) =
      ∑ i ∈ range n, ∑ j ∈ range n, a i * (starRingEnd ℂ) (a j) * G (i + j + 1) := by
    have e1 := (g n k).as_sum_range' n (g_natDegree hk)
    have e2 := (g' n k).as_sum_range' n (g'_natDegree hk)
    have e3 : X * (g n k * g' n k) = ∑ i ∈ range n, ∑ j ∈ range n,
        C (a i * (starRingEnd ℂ) (a j)) * X ^ (i + j + 1) := by
      conv_lhs => rw [e1, e2]
      rw [Finset.sum_mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [g'_coeff hn, ← C_mul_X_pow_eq_monomial, ← C_mul_X_pow_eq_monomial, C_mul]; ring
    rw [e3]; simp only [map_sum, ℓm]
  have hpos : 0 ≤ (ℓ (X * (g n k * g' n k))).re := by
    have h := add_nonneg (RP fun i => (a i).re) (RP fun i => (a i).im)
    rw [hsq]
    simp only [Complex.re_sum]
    rw [← Finset.sum_add_distrib] at h
    refine h.trans_eq (Finset.sum_congr rfl fun i _ => ?_)
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp [Complex.mul_re, Complex.mul_im]; ring
  have key := congrArg ℓ (sos hk)
  rw [map_sub, hF, hF, mul_assoc, ← smul_eq_C_mul, map_smul, smul_eq_mul,
    ← Complex.ofReal_sub, ← Complex.ofReal_sub] at key
  have key' := congrArg Complex.re key
  rw [Complex.ofReal_re, Complex.re_ofReal_mul] at key'
  have hc : 0 ≤ c n k - c n (k + 1) := by
    have n0 : (0:ℝ) < n := by exact_mod_cast hn
    rw [sub_nonneg]
    refine Real.cos_le_cos_of_nonneg_of_le_pi (by positivity) ?_ ?_
    · rw [div_le_iff₀ n0]
      have : ((k + 1 : ℕ) : ℝ) ≤ n := by exact_mod_cast hk
      exact mul_le_mul_of_nonneg_left this Real.pi_pos.le
    · gcongr; simp
  have := mul_nonneg hc hpos
  linarith [key', this]

end Schmid

