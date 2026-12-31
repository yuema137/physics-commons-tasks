import Mathlib

namespace Dicke
open Finset
open scoped InnerProductSpace
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {ι G : Type*} [Fintype G] [Nonempty G]

theorem disjoint (x y u v w : E) (T : E →ₗᵢ[ℝ] E)
    (outside : ⟪x, y⟫_ℝ = ⟪u, v⟫_ℝ) (inside : ⟪x, w⟫_ℝ = ⟪u, w⟫_ℝ)
    (fix : T u = u) (move : T v = w) : ⟪x, y⟫_ℝ = ⟪x, w⟫_ℝ := by
  rw [outside, inside, ← move]
  simpa only [fix] using (T.inner_map_map u v).symm

theorem sparseRow (s : Finset ι) (b : Finset ι) (x : E) (y w : ι → E)
    (J : ℝ) (hx : ‖x‖ ≤ J) (hy : ∀ j ∈ s, ‖y j‖ ≤ J)
    (hw : ∀ j ∈ s, ‖w j‖ ≤ J)
    (zero : ∀ j ∈ s, j ∉ b → ⟪x, y j⟫_ℝ = ⟪x, w j⟫_ℝ) :
    ∑ j ∈ s, (⟪x, y j⟫_ℝ - ⟪x, w j⟫_ℝ) ≤ b.card * (2*J^2) := by
  classical
  have hj := (norm_nonneg x).trans hx
  calc
    _ ≤ ∑ j ∈ s, if j ∈ b then 2*J^2 else 0 := by
      apply sum_le_sum
      intro j hj'
      split
      · have h₁ := (abs_real_inner_le_norm x (y j)).trans
          (mul_le_mul hx (hy j hj') (norm_nonneg _) hj)
        have h₂ := (abs_real_inner_le_norm x (w j)).trans
          (mul_le_mul hx (hw j hj') (norm_nonneg _) hj)
        nlinarith [(abs_le.mp h₁).2, (abs_le.mp h₂).1]
      · next hn => rw [zero j hj' hn, sub_self]
    _ ≤ _ := by
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast
        (card_le_card (show s.filter (· ∈ b) ⊆ b from fun j hj' =>
          (mem_filter.mp hj').2))) (by positivity)

theorem leakage (s : Finset ι) (x : ι → E) (P : E →ₗ[ℝ] E)
    (w : G → ι → E) (bad : ι → G → Finset ι) (J D : ℝ)
    (orth : ∀ u, ⟪P u, u - P u⟫_ℝ = 0)
    (avg : ∀ j ∈ s, ∑ g, w g j = (Fintype.card G : ℝ) • P (x j))
    (hx : ∀ i ∈ s, ‖x i‖ ≤ J) (hw : ∀ g i, i ∈ s → ‖w g i‖ ≤ J)
    (count : ∀ i ∈ s, ∀ g, ((bad i g).card : ℝ) ≤ D)
    (free : ∀ i ∈ s, ∀ j ∈ s, ∀ g, j ∉ bad i g →
      ⟪x i, x j⟫_ℝ = ⟪x i, w g j⟫_ℝ) :
    ‖(∑ i ∈ s, x i) - P (∑ i ∈ s, x i)‖^2 ≤ s.card * (D * (2*J^2)) := by
  have row (i : ι) (hi : i ∈ s) :
      ∑ j ∈ s, ⟪x i, x j - P (x j)⟫_ℝ ≤ D * (2*J^2) := by
    have h (g : G) := (sparseRow s (bad i g) (x i) x (w g) J (hx i hi) hx
      (hw g) (fun j hj => free i hi j hj g)).trans
        (mul_le_mul_of_nonneg_right (count i hi g) (by positivity))
    have hs := sum_le_sum (s := univ) (fun g _ => h g)
    rw [sum_comm, sum_const, card_univ, nsmul_eq_mul] at hs
    apply le_of_mul_le_mul_left _ (show 0 < (Fintype.card G : ℝ) by positivity)
    rw [mul_sum]
    refine le_trans (sum_le_sum ?_) hs
    intro j hj
    rw [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul, ← inner_sum,
      avg j hj, real_inner_smul_right, inner_sub_right, mul_sub]
  let u := ∑ i ∈ s, x i
  have idn : ‖u - P u‖^2 = ⟪u, u - P u⟫_ℝ := by
    rw [← real_inner_self_eq_norm_sq, inner_sub_left, orth, sub_zero]
  rw [idn]
  unfold u
  rw [map_sum, ← sum_sub_distrib, sum_inner]
  simp_rw [inner_sum]
  simpa only [sum_const, nsmul_eq_mul] using sum_le_sum row

theorem projectedComm {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]
    (s : Finset ι) (z : ι → G → F) (bad : ι → Finset G) (B p : ℝ)
    (hb : 0 ≤ B) (hz : ∀ i ∈ s, ∀ g, ‖z i g‖ ≤ B)
    (disj : ∀ i ∈ s, ∀ g, g ∉ bad i → z i g = 0)
    (rare : ∀ i ∈ s, ((bad i).card : ℝ) ≤ p * Fintype.card G) :
    ‖(Fintype.card G : ℝ)⁻¹ • ∑ i ∈ s, ∑ g, z i g‖ ≤ s.card * (p*B) := by
  classical
  have row (i : ι) (hi : i ∈ s) : ‖∑ g, z i g‖ ≤ p * Fintype.card G * B := by
    rw [← sum_subset (subset_univ (bad i)) (fun g _ h => disj i hi g h)]
    refine (norm_sum_le _ _).trans ?_
    have h := sum_le_sum (s := bad i) (fun g _ => hz i hi g)
    rw [sum_const, nsmul_eq_mul] at h
    exact h.trans (mul_le_mul_of_nonneg_right (rare i hi) hb)
  have h := (norm_sum_le _ _).trans (sum_le_sum row)
  rw [sum_const, nsmul_eq_mul] at h
  rw [norm_smul, Real.norm_of_nonneg (by positivity), inv_mul_le_iff₀ (by positivity)]
  exact h.trans_eq (by ring)

theorem overlapCount {α : Type*} [DecidableEq α] [DecidableEq ι]
    (A : Finset α) (incident : α → Finset ι) (g : Equiv.Perm α)
    (D : ℕ) (density : ∀ a, (incident a).card ≤ D) :
    ((A.biUnion incident) ∪ ((A.image g.symm).biUnion incident)).card ≤
      2 * A.card * D := by
  refine (card_union_le _ _).trans ?_
  have h := card_biUnion_le_card_mul A incident D (fun a _ => density a)
  have h' := card_biUnion_le_card_mul (A.image g.symm) incident D (fun a _ => density a)
  rw [card_image_of_injective _ g.symm.injective] at h'
  rw [mul_assoc]
  omega

theorem interpolate {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]
    (t L C ε : ℝ) (ht : 0 ≤ t) (hL : 0 ≤ L)
    (f df : ℝ → F) (g dg : ℝ → ℝ)
    (hf : ∀ s ∈ Set.Icc 0 t, HasDerivAt f (df s) s)
    (hg : ∀ s ∈ Set.Icc 0 t, HasDerivAt g (dg s) s)
    (hleak : ∀ s ∈ Set.Ico 0 t, ‖df s‖ ≤ C)
    (hcomm : ∀ s ∈ Set.Ico 0 t, ‖dg s‖ ≤ ε)
    (full free : ℝ) (hfree : g 0 = free)
    (hobs : |full - g t| ≤ L * ‖f t - f 0‖) :
    |full - free| ≤ (L*C + ε)*t := by
  have a := norm_image_sub_le_of_norm_deriv_le_segment'
    (fun s hs => (hf s hs).hasDerivWithinAt) hleak t (Set.right_mem_Icc.mpr ht)
  have b := norm_image_sub_le_of_norm_deriv_le_segment'
    (fun s hs => (hg s hs).hasDerivWithinAt) hcomm t (Set.right_mem_Icc.mpr ht)
  rw [sub_zero] at a
  rw [sub_zero, Real.norm_eq_abs, hfree] at b
  calc
    _ ≤ |full - g t| + |g t - free| := abs_sub_le _ _ _
    _ ≤ L*(C*t) + ε*t := add_le_add (hobs.trans (mul_le_mul_of_nonneg_left a hL)) b
    _ = _ := by ring

#print axioms disjoint
#print axioms sparseRow
#print axioms leakage
#print axioms projectedComm
#print axioms overlapCount
#print axioms interpolate

open Polynomial

theorem farPair (N : ℕ) (f : ℕ → ℂ[X])
    (vanish : ∀ r, r+2 ≤ N → ∀ z : ℂ,
      (f (r+2)).eval z - 2*z*(f (r+1)).eval z + z^2*(f r).eval z = 0)
    (r : ℕ) (hr : r+2 ≤ N) :
    f (r+2) = X * (f (r+1) + f (r+1) - X * f r) := by
  apply Polynomial.funext
  intro z
  simp only [eval_mul, eval_X, eval_add, eval_sub]
  linear_combination vanish r hr z

theorem noDoubleJump (N : ℕ) (f : ℕ → ℂ[X])
    (vanish : ∀ r, r+2 ≤ N → ∀ z : ℂ,
      (f (r+2)).eval z - 2*z*(f (r+1)).eval z + z^2*(f r).eval z = 0)
    (n : ℕ) (hn : n+2 ≤ N) : (f (n+2)).coeff n = 0 := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    rw [farPair N f vanish n hn]
    cases n with
    | zero => exact coeff_X_mul_zero _
    | succ n =>
      rw [coeff_X_mul, coeff_sub, coeff_add, ih n (by omega) (by omega)]
      cases n with
      | zero => simp
      | succ m => rw [coeff_X_mul, ih m (by omega) (by omega)]; ring

theorem pairCount (N n : ℕ) (half : N = 2*n) (hn : 3 ≤ n) :
    let A := (N-1) * (N-2).choose n
    A*N = N.choose n * n * (n-1) ∧
    A*N = N.choose (n+2) * (n+1) * (n+2) := by
  dsimp
  have h₁ := Nat.choose_mul_succ_eq (N-2) n
  have h₂ := Nat.choose_mul_succ_eq (N-1) n
  have h₃ := Nat.add_one_mul_choose_eq (N-2) n
  have h₄ := Nat.add_one_mul_choose_eq (N-1) (n+1)
  rw [show N-2+1 = N-1 by omega, show N-1-n = n-1 by omega] at h₁
  rw [show N-1+1 = N by omega, show N-n = n by omega] at h₂
  rw [show N-2+1 = N-1 by omega] at h₃
  rw [show N-1+1 = N by omega] at h₄
  constructor
  · rw [mul_comm (N-1), h₁, mul_right_comm, h₂]
  · rw [h₃, mul_right_comm, mul_comm _ N, h₄]
    ring

theorem matrixSquare (A N B C n : ℝ) (hN : 0 < N) (hB : 0 < B) (hC : 0 < C)
    (h₁ : A*N = B*n*(n-1)) (h₂ : A*N = C*(n+1)*(n+2)) :
    (A / Real.sqrt (B*C))^2 = n*(n-1)*(n+1)*(n+2)/N^2 := by
  rw [div_pow, Real.sq_sqrt (by positivity)]
  field_simp
  linear_combination A*N*h₁ + B*n*(n-1)*h₂

theorem residualFloor {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℂ F]
    (ψ y x t : F) (c : ℂ) (hy : ‖y‖ = 1) (ho : ⟪y, ψ⟫_ℂ = 0)
    (ht : ⟪y, t⟫_ℂ = 0) :
    4 * ‖⟪y, x⟫_ℂ‖^2 ≤ 4 * ‖x - t - c • ψ‖^2 := by
  have h := norm_inner_le_norm y (x - t - c • ψ) (𝕜 := ℂ)
  rw [inner_sub_right, inner_sub_right, inner_smul_right, ho, ht, mul_zero,
    sub_zero, sub_zero, hy, one_mul] at h
  gcongr

#print axioms farPair
#print axioms noDoubleJump
#print axioms pairCount
#print axioms matrixSquare
#print axioms residualFloor
end
end Dicke
