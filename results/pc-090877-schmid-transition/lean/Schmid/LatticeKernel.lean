import Schmid.Model
import Mathlib.Analysis.SpecialFunctions.Complex.CircleAddChar
import Mathlib.NumberTheory.LegendreSymbol.AddCharacter
import Mathlib.Analysis.Matrix.Order
import Mathlib.MeasureTheory.Integral.IntegralEqImproper
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Arctan
import Mathlib.Analysis.SpecialFunctions.Trigonometric.ArctanDeriv
import Mathlib.Tactic

/-!
# Quadratic kernels on a time lattice that are reflection positive about a bond (item M1)

The time lattice is `ZMod (2n)`; the reflection about the bond `{-1, 0}` is `i ↦ -1 - i`, and the
half circle is `0, …, n-1`.  For an even symbol `f : ZMod (2n) → ℝ` let `ft f` be its inverse
Fourier transform; the operator with symbol `f` has the matrix `ft f (i - j)`, and its block between
the half circle and the reflected half is `crossM f i j = ft f (i + j + 1)`.

* `crossM_inv_psd` : if `f > 0` is even and `-crossM f` is positive semidefinite (an action whose
  couplings across the bond are attractive in this sense), then `crossM f⁻¹` is positive
  semidefinite (the covariance is reflection positive).
* `crossM_lap` : nearest neighbour coupling.
* `friction_mixture` : `w/(1+κw) = (2/π) ∫₀^∞ w²/((w²+s²)(1+κ²s²)) ds`.
* `crossM_action` : the symbol `A(ŵ) + ε` of the junction, with the lattice frequency
  `ŵ = |2 sin(a w/2)|/a` in place of `w`, satisfies the hypothesis.
-/

namespace Schmid.Lat

open Finset Matrix Real MeasureTheory

section chars
variable {N : ℕ} [NeZero N]

/-- `cos(2πkm/N)` as a function on `ZMod N`. -/
noncomputable def cs (k m : ZMod N) : ℝ := (ZMod.stdAddChar (k * m)).re
/-- `sin(2πkm/N)`. -/
noncomputable def sn (k m : ZMod N) : ℝ := (ZMod.stdAddChar (k * m)).im

lemma chi_eq (k m : ZMod N) : ZMod.stdAddChar (k * m) = (cs k m : ℂ) + sn k m * Complex.I :=
  (Complex.re_add_im _).symm

lemma cs_int (k m : ℤ) : cs (k : ZMod N) (m : ZMod N) = cos (2 * π * k * m / N) := by
  have : ((k : ZMod N) * m) = ((k * m : ℤ) : ZMod N) := by push_cast; ring
  rw [cs, this, ZMod.stdAddChar_coe,
    show (2 * π * Complex.I * (k * m : ℤ) / N : ℂ) = ((2 * π * k * m / N : ℝ) : ℂ) * Complex.I by
      push_cast; ring, Complex.exp_ofReal_mul_I_re]

lemma sn_int (k m : ℤ) : sn (k : ZMod N) (m : ZMod N) = sin (2 * π * k * m / N) := by
  have : ((k : ZMod N) * m) = ((k * m : ℤ) : ZMod N) := by push_cast; ring
  rw [sn, this, ZMod.stdAddChar_coe,
    show (2 * π * Complex.I * (k * m : ℤ) / N : ℂ) = ((2 * π * k * m / N : ℝ) : ℂ) * Complex.I by
      push_cast; ring, Complex.exp_ofReal_mul_I_im]

lemma cs_comm (k m : ZMod N) : cs k m = cs m k := by rw [cs, cs, mul_comm]
lemma sn_comm (k m : ZMod N) : sn k m = sn m k := by rw [sn, sn, mul_comm]

lemma exists_int (k : ZMod N) : ∃ z : ℤ, (z : ZMod N) = k := ZMod.intCast_surjective k

lemma cs_neg (k m : ZMod N) : cs k (-m) = cs k m := by
  obtain ⟨k, rfl⟩ := exists_int k; obtain ⟨m, rfl⟩ := exists_int m
  rw [← Int.cast_neg, cs_int, cs_int, ← cos_neg]; congr 1; push_cast; ring
lemma sn_neg (k m : ZMod N) : sn k (-m) = -sn k m := by
  obtain ⟨k, rfl⟩ := exists_int k; obtain ⟨m, rfl⟩ := exists_int m
  rw [← Int.cast_neg, sn_int, sn_int, ← sin_neg]; congr 1; push_cast; ring
lemma cs_neg' (k m : ZMod N) : cs (-k) m = cs k m := by rw [cs_comm, cs_neg, cs_comm]
lemma sn_neg' (k m : ZMod N) : sn (-k) m = -sn k m := by rw [sn_comm, sn_neg, sn_comm]

lemma cs_add (k a b : ZMod N) : cs k (a + b) = cs k a * cs k b - sn k a * sn k b := by
  simp only [cs, sn, mul_add, AddChar.map_add_eq_mul, Complex.mul_re]
lemma cs_sub (k a b : ZMod N) : cs k (a - b) = cs k a * cs k b + sn k a * sn k b := by
  rw [sub_eq_add_neg, cs_add, cs_neg, sn_neg]; ring
lemma sn_add (k a b : ZMod N) : sn k (a + b) = sn k a * cs k b + cs k a * sn k b := by
  simp only [cs, sn, mul_add, AddChar.map_add_eq_mul, Complex.mul_im]; ring
lemma sn_sub (k a b : ZMod N) : sn k (a - b) = sn k a * cs k b - cs k a * sn k b := by
  rw [sub_eq_add_neg, sn_add, cs_neg, sn_neg]; ring

@[simp] lemma cs_zero (k : ZMod N) : cs k 0 = 1 := by simp [cs]
@[simp] lemma sn_zero (k : ZMod N) : sn k 0 = 0 := by simp [sn]
@[simp] lemma cs_zero' (k : ZMod N) : cs 0 k = 1 := by simp [cs]
@[simp] lemma sn_zero' (k : ZMod N) : sn 0 k = 0 := by simp [sn]

lemma cs_sq_add (k m : ZMod N) : cs k m ^ 2 + sn k m ^ 2 = 1 := by
  have := cs_sub k m m; rw [sub_self, cs_zero] at this; nlinarith

lemma sum_chi (m : ZMod N) :
    ∑ k : ZMod N, ZMod.stdAddChar (k * m) = if m = 0 then (N : ℂ) else 0 := by
  classical
  have := AddChar.sum_mulShift m (ZMod.isPrimitive_stdAddChar N)
  rw [ZMod.card] at this
  exact_mod_cast this

lemma sum_cs (m : ZMod N) : ∑ k : ZMod N, cs k m = if m = 0 then (N : ℝ) else 0 := by
  have := congrArg Complex.re (sum_chi m)
  rw [Complex.re_sum] at this
  simp only [cs]; rw [this]; split_ifs <;> simp

lemma sum_sn (m : ZMod N) : ∑ k : ZMod N, sn k m = 0 := by
  have := congrArg Complex.im (sum_chi m)
  rw [Complex.im_sum] at this
  simp only [sn]; rw [this]; split_ifs <;> simp

/-- Inverse Fourier transform of an even real symbol. -/
noncomputable def ft (f : ZMod N → ℝ) (m : ZMod N) : ℝ := (N : ℝ)⁻¹ * ∑ k, f k * cs k m

lemma ft_neg (f : ZMod N → ℝ) (m : ZMod N) : ft f (-m) = ft f m := by simp only [ft, cs_neg]

lemma ft_one (m : ZMod N) : ft (fun _ => 1) m = if m = 0 then 1 else 0 := by
  have : (N : ℝ) ≠ 0 := by exact_mod_cast NeZero.ne N
  simp only [ft, one_mul, sum_cs]; split_ifs <;> simp [this]

lemma ft_complex {f : ZMod N → ℝ} (hf : ∀ k, f (-k) = f k) (m : ZMod N) :
    ((ft f m : ℝ) : ℂ) = (N : ℂ)⁻¹ * ∑ k, (f k : ℂ) * ZMod.stdAddChar (k * m) := by
  have h0 : ∑ k, f k * sn k m = 0 := by
    have : ∑ k, f k * sn k m = ∑ k, f (-k) * sn (-k) m :=
      (Equiv.sum_comp (Equiv.neg (ZMod N)) fun k => f k * sn k m).symm
    simp only [hf, sn_neg', mul_neg, sum_neg_distrib] at this
    linarith
  have h0' : ∑ k, (f k : ℂ) * (sn k m : ℂ) = 0 := by exact_mod_cast h0
  simp only [ft, chi_eq, mul_add, sum_add_distrib, ← mul_assoc, ← sum_mul, h0', zero_mul, add_zero]
  push_cast; rfl

/-- Convolution theorem. -/
lemma ft_conv {f h : ZMod N → ℝ} (hf : ∀ k, f (-k) = f k) (hh : ∀ k, h (-k) = h k)
    (i j : ZMod N) : ∑ l, ft f (i - l) * ft h (l - j) = ft (fun k => f k * h k) (i - j) := by
  have hN : (N : ℂ) ≠ 0 := by exact_mod_cast NeZero.ne N
  have : ((∑ l, ft f (i - l) * ft h (l - j) : ℝ) : ℂ) =
      ((ft (fun k => f k * h k) (i - j) : ℝ) : ℂ) := by
    push_cast
    rw [ft_complex (f := fun k => f k * h k) (fun k => by simp only [hf, hh])]
    simp only [ft_complex hf, ft_complex hh]
    calc ∑ l, (N : ℂ)⁻¹ * (∑ k, (f k : ℂ) * ZMod.stdAddChar (k * (i - l))) *
          ((N : ℂ)⁻¹ * ∑ k', (h k' : ℂ) * ZMod.stdAddChar (k' * (l - j)))
        = ∑ l, ∑ k, ∑ k', (N : ℂ)⁻¹ * (N : ℂ)⁻¹ * (f k * h k' *
            ZMod.stdAddChar (k * i - k' * j)) * ZMod.stdAddChar (l * (k' - k)) := by
          refine sum_congr rfl fun l _ => ?_
          rw [mul_mul_mul_comm, sum_mul_sum, mul_sum]
          refine sum_congr rfl fun k _ => ?_
          rw [mul_sum]
          refine sum_congr rfl fun k' _ => ?_
          have : (ZMod.stdAddChar (k * (i - l)) : ℂ) * ZMod.stdAddChar (k' * (l - j)) =
              ZMod.stdAddChar (k * i - k' * j) * ZMod.stdAddChar (l * (k' - k)) := by
            rw [← AddChar.map_add_eq_mul, ← AddChar.map_add_eq_mul]; congr 1; ring
          linear_combination ((N : ℂ)⁻¹ * (N : ℂ)⁻¹ * f k * h k') * this
      _ = ∑ k, ∑ k', (N : ℂ)⁻¹ * (N : ℂ)⁻¹ * (f k * h k' *
            ZMod.stdAddChar (k * i - k' * j)) * (if k' - k = 0 then (N : ℂ) else 0) := by
          rw [sum_comm]
          refine sum_congr rfl fun k _ => ?_
          rw [sum_comm]
          refine sum_congr rfl fun k' _ => ?_
          rw [← mul_sum, sum_chi]
      _ = _ := by
          rw [mul_sum]
          refine sum_congr rfl fun k _ => ?_
          rw [sum_eq_single k]
          · rw [sub_self, ite_eq_left rfl, mul_sub]; push_cast; field_simp
          · intro b _ hb; rw [ite_eq_right (sub_ne_zero.2 hb), mul_zero]
          · simp
  exact_mod_cast this

end chars

section half
variable {n : ℕ} [NeZero n]

instance : NeZero (2 * n) := ⟨by have := NeZero.ne n; omega⟩

/-- The half circle and its reflection cover the lattice. -/
noncomputable def halves : Fin n ⊕ Fin n ≃ ZMod (2 * n) :=
  Equiv.ofBijective (Sum.elim (fun i => ((i : ℕ) : ZMod (2 * n))) fun i => -1 - ((i : ℕ) : ZMod (2 * n)))
    ((Fintype.bijective_iff_injective_and_card _).2 ⟨by
      have key : ∀ a b : ℕ, a < n → b < n → ((a : ℕ) : ZMod (2 * n)) ≠ -1 - (b : ZMod (2 * n)) := by
        intro a b ha hb h
        have : ((a + b + 1 : ℕ) : ZMod (2 * n)) = 0 := by push_cast; rw [h]; ring
        rw [ZMod.natCast_eq_zero_iff] at this
        exact absurd (Nat.le_of_dvd (by omega) this) (by omega)
      have inj : ∀ a b : ℕ, a < n → b < n → ((a : ℕ) : ZMod (2 * n)) = (b : ZMod (2 * n)) → a = b := by
        intro a b ha hb h
        rw [ZMod.natCast_eq_natCast_iff] at h
        exact Nat.ModEq.eq_of_lt_of_lt h (by omega) (by omega)
      rintro (a | a) (b | b) h
      · exact congrArg _ (Fin.ext (inj _ _ a.2 b.2 h))
      · exact absurd h (key _ _ a.2 b.2)
      · exact absurd h.symm (key _ _ b.2 a.2)
      · exact congrArg _ (Fin.ext (inj _ _ a.2 b.2 (sub_right_injective h))), by
      simp [ZMod.card, two_mul]⟩)

@[simp] lemma halves_inl (i : Fin n) : halves (Sum.inl i) = ((i : ℕ) : ZMod (2 * n)) := rfl
@[simp] lemma halves_inr (i : Fin n) : halves (Sum.inr i) = -1 - ((i : ℕ) : ZMod (2 * n)) := rfl

lemma sum_halves {R : Type*} [AddCommMonoid R] (h : ZMod (2 * n) → R) :
    ∑ l, h l = ∑ i : Fin n, h (i : ℕ) + ∑ i : Fin n, h (-1 - (i : ℕ)) := by
  rw [← Equiv.sum_comp (halves (n := n)), Fintype.sum_sum_type]; rfl

/-- The block of the operator with symbol `f` on the half circle. -/
noncomputable def diagM (f : ZMod (2 * n) → ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  Matrix.of fun i j => ft f ((i : ℕ) - (j : ℕ))
/-- The block between the half circle and its reflection. -/
noncomputable def crossM (f : ZMod (2 * n) → ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  Matrix.of fun i j => ft f ((i : ℕ) + (j : ℕ) + 1)

lemma cross_ne (i j : Fin n) : ((i : ℕ) : ZMod (2 * n)) + (j : ℕ) + 1 ≠ 0 := by
  intro h
  have : ((i + j + 1 : ℕ) : ZMod (2 * n)) = 0 := by push_cast; exact h
  rw [ZMod.natCast_eq_zero_iff] at this
  exact absurd (Nat.le_of_dvd (by omega) this) (by omega)

lemma crossM_one : crossM (n := n) (fun _ => 1) = 0 := by
  ext i j; simp [crossM, ft_one, cross_ne]

lemma diagM_one : diagM (n := n) (fun _ => 1) = 1 := by
  ext i j
  have : (((i : ℕ) : ZMod (2 * n)) - (j : ℕ) = 0) ↔ i = j := by
    rw [sub_eq_zero]
    refine ⟨fun h => ?_, fun h => by rw [h]⟩
    have := halves.injective (a₁ := Sum.inl i) (a₂ := Sum.inl j) h
    exact Sum.inl_injective this
  simp [diagM, ft_one, this, Matrix.one_apply]

lemma diagM_mul {f h : ZMod (2 * n) → ℝ} (hf : ∀ k, f (-k) = f k) (hh : ∀ k, h (-k) = h k) :
    diagM f * diagM h + crossM f * crossM h = diagM fun k => f k * h k := by
  ext i j
  have := ft_conv hf hh ((i : ℕ) : ZMod (2 * n)) (j : ℕ)
  rw [sum_halves] at this
  simp only [diagM, crossM, Matrix.add_apply, Matrix.mul_apply, Matrix.of_apply]
  rw [← this]
  congr 1
  refine sum_congr rfl fun l _ => ?_
  congr 1
  · congr 1; ring
  · rw [← ft_neg]; congr 1; ring

lemma crossM_mul {f h : ZMod (2 * n) → ℝ} (hf : ∀ k, f (-k) = f k) (hh : ∀ k, h (-k) = h k) :
    diagM f * crossM h + crossM f * diagM h = crossM fun k => f k * h k := by
  ext i j
  have := ft_conv hf hh ((i : ℕ) : ZMod (2 * n)) (-1 - (j : ℕ))
  rw [sum_halves] at this
  simp only [diagM, crossM, Matrix.add_apply, Matrix.mul_apply, Matrix.of_apply]
  rw [show ((i : ℕ) : ZMod (2 * n)) + (j : ℕ) + 1 = (i : ℕ) - (-1 - (j : ℕ)) by ring, ← this]
  congr 1
  · refine sum_congr rfl fun l _ => ?_
    congr 2; ring
  · refine sum_congr rfl fun l _ => ?_
    congr 1
    · congr 1; ring
    · rw [← ft_neg]; congr 1; ring

lemma diagM_symm (f : ZMod (2 * n) → ℝ) : (diagM f)ᵀ = diagM f := by
  ext i j; simp only [diagM, Matrix.transpose_apply, Matrix.of_apply]; rw [← ft_neg]; congr 1; ring
lemma crossM_symm (f : ZMod (2 * n) → ℝ) : (crossM f)ᵀ = crossM f := by
  ext i j; simp only [crossM, Matrix.transpose_apply, Matrix.of_apply]; congr 1; ring

/-- Half-integer frequencies: the even and odd parts of the operator are sums of squares. -/
lemma half_angle (k : ZMod (2 * n)) (i j : ℕ) :
    cs k ((i : ZMod (2 * n)) - j) = cos (π * k.val * (i + 1/2) / n) * cos (π * k.val * (j + 1/2) / n)
      + sin (π * k.val * (i + 1/2) / n) * sin (π * k.val * (j + 1/2) / n) ∧
    cs k ((i : ZMod (2 * n)) + j + 1) =
      cos (π * k.val * (i + 1/2) / n) * cos (π * k.val * (j + 1/2) / n)
      - sin (π * k.val * (i + 1/2) / n) * sin (π * k.val * (j + 1/2) / n) := by
  have hn : (n : ℝ) ≠ 0 := by exact_mod_cast NeZero.ne n
  have hk : k = ((k.val : ℤ) : ZMod (2 * n)) := by simp
  constructor
  · rw [← cos_sub]
    conv_lhs => rw [hk, show ((i : ZMod (2 * n)) - j) = ((i - j : ℤ) : ZMod (2 * n)) by push_cast; ring,
      cs_int]
    congr 1; push_cast; field_simp; ring
  · rw [← cos_add]
    conv_lhs => rw [hk, show ((i : ZMod (2 * n)) + j + 1) = ((i + j + 1 : ℤ) : ZMod (2 * n)) by
      push_cast; ring, cs_int]
    congr 1; push_cast; field_simp; ring

lemma psd_of_sum {f : ZMod (2 * n) → ℝ} (hf : ∀ k, 0 ≤ f k) (u : ZMod (2 * n) → Fin n → ℝ)
    {K : Matrix (Fin n) (Fin n) ℝ} (h : ∀ i j, K i j = ∑ k, f k * (u k i * u k j)) :
    K.PosSemidef := by
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg ?_ fun c => ?_
  · ext i j; simp [h, mul_comm (u _ i)]
  · have : star c ⬝ᵥ K *ᵥ c = ∑ k, f k * (∑ i, c i * u k i) ^ 2 := by
      simp only [dotProduct, mulVec, star_trivial, h, sq, mul_sum, sum_mul]
      rw [sum_comm]
      rw [sum_comm' (s := univ) (t := fun _ => univ) (t' := univ) (s' := fun _ => univ) (by simp)]
      conv_rhs => rw [sum_comm]
      refine sum_congr rfl fun i _ => ?_
      conv_rhs => rw [sum_comm]
      refine sum_congr rfl fun j _ => sum_congr rfl fun k _ => by ring
    rw [this]
    exact sum_nonneg fun k _ => mul_nonneg (hf k) (sq_nonneg _)

lemma add_psd {f : ZMod (2 * n) → ℝ} (hf : ∀ k, 0 ≤ f k) : (diagM f + crossM f).PosSemidef := by
  refine psd_of_sum (f := fun k => ((2 * n : ℕ) : ℝ)⁻¹ * 2 * f k)
    (fun k => mul_nonneg (by positivity) (hf k))
    (fun k i => cos (π * k.val * ((i : ℕ) + 1/2) / n)) fun i j => ?_
  simp only [Matrix.add_apply, diagM, crossM, Matrix.of_apply, ft, mul_sum, ← sum_add_distrib]
  refine sum_congr rfl fun k _ => ?_
  rw [(half_angle k i j).1, (half_angle k i j).2]; ring

lemma sub_psd {f : ZMod (2 * n) → ℝ} (hf : ∀ k, 0 ≤ f k) : (diagM f - crossM f).PosSemidef := by
  refine psd_of_sum (f := fun k => ((2 * n : ℕ) : ℝ)⁻¹ * 2 * f k)
    (fun k => mul_nonneg (by positivity) (hf k))
    (fun k i => sin (π * k.val * ((i : ℕ) + 1/2) / n)) fun i j => ?_
  simp only [Matrix.sub_apply, diagM, crossM, Matrix.of_apply, ft, mul_sum, ← sum_sub_distrib]
  refine sum_congr rfl fun k _ => ?_
  rw [(half_angle k i j).1, (half_angle k i j).2]; ring

/-- **From the action to the covariance.**  If the couplings across the bond of a positive
translation invariant action have the good sign, `-crossM f ≥ 0`, the covariance is reflection
positive, `crossM f⁻¹ ≥ 0`. -/
theorem crossM_inv_psd {f : ZMod (2 * n) → ℝ} (hf : ∀ k, f (-k) = f k) (hpos : ∀ k, 0 < f k)
    (h : (-crossM f).PosSemidef) : (crossM fun k => (f k)⁻¹).PosSemidef := by
  set h' : ZMod (2 * n) → ℝ := fun k => (f k)⁻¹ with hh'
  have hh : ∀ k, h' (-k) = h' k := fun k => by simp only [hh', hf]
  have e1 : (fun k => f k * h' k) = fun _ => 1 := by
    funext k; exact mul_inv_cancel₀ (hpos k).ne'
  have e2 : (fun k => h' k * f k) = fun _ => 1 := by
    funext k; exact inv_mul_cancel₀ (hpos k).ne'
  have p1 := diagM_mul hf hh; have p2 := crossM_mul hf hh
  have p3 := diagM_mul hh hf; have p4 := crossM_mul hh hf
  rw [e1, diagM_one] at p1; rw [e1, crossM_one] at p2
  rw [e2, diagM_one] at p3; rw [e2, crossM_one] at p4
  set P := diagM f; set Q := crossM f; set P' := diagM h'; set Q' := crossM h'
  have hS : (P' + Q').PosSemidef := add_psd fun k => (inv_pos.2 (hpos k)).le
  have D1 : (P' - Q') * (P - Q) = 1 := by
    have : (P' - Q') * (P - Q) = (P' * P + Q' * Q) - (P' * Q + Q' * P) := by noncomm_ring
    rw [this, p3, p4, sub_zero]
  have S1 : (P + Q) * (P' + Q') = 1 := by
    have : (P + Q) * (P' + Q') = (P * P' + Q * Q') + (P * Q' + Q * P') := by noncomm_ring
    rw [this, p1, p2, add_zero]
  have D2 : (P - Q) * (P' - Q') = 1 := by
    have : (P - Q) * (P' - Q') = (P * P' + Q * Q') - (P * Q' + Q * P') := by noncomm_ring
    rw [this, p1, p2, sub_zero]
  have Dt : (P' - Q')ᴴ = P' - Q' := by
    rw [conjTranspose_eq_transpose_of_trivial, transpose_sub, diagM_symm, crossM_symm]
  have Qt : (-Q)ᴴ = -Q := by
    rw [conjTranspose_eq_transpose_of_trivial, transpose_neg, crossM_symm]
  have k1 := h.conjTranspose_mul_mul_same (P' - Q')
  have k2 := hS.conjTranspose_mul_mul_same ((-Q) * (P' - Q'))
  rw [conjTranspose_mul, Dt, Qt] at k2
  rw [Dt] at k1
  have key : Q' = (P' - Q') * -Q * (P' - Q') +
      (2:ℝ) • ((P' - Q') * -Q * (P' + Q') * (-Q * (P' - Q'))) := by
    -- `-2Q = (P - Q) - (P + Q)`
    have a1 : (2:ℝ) • ((P' - Q') * -Q * (P' + Q')) = (2:ℝ) • Q' := by
      have : (2:ℝ) • ((P' - Q') * -Q * (P' + Q')) =
          ((P' - Q') * (P - Q)) * (P' + Q') - (P' - Q') * ((P + Q) * (P' + Q')) := by
        rw [two_smul]; noncomm_ring
      rw [this, D1, S1, two_smul]; noncomm_ring
    have a2 : (2:ℝ) • ((P' + Q') * -Q * (P' - Q')) = (2:ℝ) • Q' := by
      have S2 : (P' + Q') * (P + Q) = 1 := by
        have : (P' + Q') * (P + Q) = (P' * P + Q' * Q) + (P' * Q + Q' * P) := by noncomm_ring
        rw [this, p3, p4, add_zero]
      have : (2:ℝ) • ((P' + Q') * -Q * (P' - Q')) =
          (P' + Q') * ((P - Q) * (P' - Q')) - ((P' + Q') * (P + Q)) * (P' - Q') := by
        rw [two_smul]; noncomm_ring
      rw [this, D2, S2, two_smul]; noncomm_ring
    have a2' : (P' + Q') * -Q * (P' - Q') = Q' := by
      have := congrArg (fun K => (2:ℝ)⁻¹ • K) a2
      simpa [smul_smul] using this
    have : (2:ℝ) • ((P' - Q') * -Q * (P' + Q') * (-Q * (P' - Q'))) =
        ((2:ℝ) • ((P' - Q') * -Q * (P' + Q'))) * (-Q * (P' - Q')) := by rw [smul_mul_assoc]
    rw [this, a1, two_smul, ← a2']
    set E := -Q; set S := P' + Q'
    rw [a2']
    have : (P' - Q') * E * (P' - Q') = (S * E * (P' - Q')) - (2:ℝ) • (Q' * (E * (P' - Q'))) := by
      simp only [S, two_smul]; noncomm_ring
    rw [this, a2', two_smul]; noncomm_ring
  rw [key]
  exact k1.add ((by simpa [mul_assoc] using k2 : ((P' - Q') * -Q * (P' + Q') *
    (-Q * (P' - Q'))).PosSemidef).smul (by norm_num))

/-! ### The nearest neighbour coupling and the friction term -/

/-- `4 sin²(θ_k/2) = 2 - 2 cos θ_k`, the symbol of minus the lattice Laplacian. -/
noncomputable def lap (k : ZMod (2 * n)) : ℝ := 2 - 2 * cs k 1

lemma lap_neg (k : ZMod (2 * n)) : lap (-k) = lap k := by rw [lap, lap, cs_neg']
lemma lap_nonneg (k : ZMod (2 * n)) : 0 ≤ lap k := by
  have := cs_sq_add k 1
  unfold lap; nlinarith [sq_nonneg (sn k 1), sq_nonneg (cs k 1 - 1), sq_nonneg (cs k 1 + 1)]

/-- The quadratic form of `crossM f` is linear in `f`. -/
noncomputable def qf (x : Fin n → ℝ) (k : ZMod (2 * n)) : ℝ :=
  ((2 * n : ℕ) : ℝ)⁻¹ * ∑ i, ∑ j, x i * x j * cs k ((i : ℕ) + (j : ℕ) + 1)

lemma quad_crossM (f : ZMod (2 * n) → ℝ) (x : Fin n → ℝ) :
    x ⬝ᵥ crossM f *ᵥ x = ∑ k, f k * qf x k := by
  simp only [dotProduct, mulVec, crossM, Matrix.of_apply, ft, qf, mul_sum, sum_mul]
  rw [sum_comm' (s := univ) (t := fun _ => univ) (t' := univ) (s' := fun _ => univ) (by simp)]
  conv_rhs => rw [sum_comm]
  rw [sum_comm]
  refine sum_congr rfl fun i _ => ?_
  conv_rhs => rw [sum_comm]
  exact sum_congr rfl fun j _ => sum_congr rfl fun k _ => by ring

lemma neg_psd_iff (f : ZMod (2 * n) → ℝ) :
    (-crossM f).PosSemidef ↔ ∀ x : Fin n → ℝ, ∑ k, f k * qf x k ≤ 0 := by
  constructor
  · intro h x
    have := h.dotProduct_mulVec_nonneg x
    rw [star_trivial, neg_mulVec, dotProduct_neg, quad_crossM] at this
    linarith
  · intro h
    refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg ?_ fun x => ?_
    · rw [IsHermitian, conjTranspose_eq_transpose_of_trivial, transpose_neg, crossM_symm]
    · rw [star_trivial, neg_mulVec, dotProduct_neg, quad_crossM]; linarith [h x]

lemma sum_qf (x : Fin n → ℝ) : ∑ k, qf x k = 0 := by
  have := quad_crossM (fun _ => 1) x
  rw [crossM_one] at this; simpa using this.symm

/-- Nearest neighbour coupling: only the bonds `{-1,0}` and `{n-1,n}` cross. -/
lemma crossM_lap (x : Fin n → ℝ) : ∑ k, lap k * qf x k ≤ 0 := by
  have hft : ∀ m : ZMod (2 * n), m ≠ 0 → ft lap m = -((if m - 1 = 0 then 1 else 0) +
      if m + 1 = 0 then (1:ℝ) else 0) := by
    intro m hm
    have hN : ((2 * n : ℕ) : ℝ) ≠ 0 := by exact_mod_cast NeZero.ne (2 * n)
    have e : ∀ k : ZMod (2 * n), lap k * cs k m = 2 * cs k m - (cs k (m - 1) + cs k (m + 1)) := by
      intro k; rw [cs_sub, cs_add, lap]; ring
    rw [ft, sum_congr rfl fun k _ => e k, sum_sub_distrib, sum_add_distrib, ← mul_sum, sum_cs,
      sum_cs, sum_cs, ite_eq_right hm]
    split_ifs <;> field_simp <;> ring
  rw [← quad_crossM]
  have hn : 0 < n := Nat.pos_of_ne_zero (NeZero.ne n)
  let i0 : Fin n := ⟨0, hn⟩
  let i1 : Fin n := ⟨n - 1, by omega⟩
  have c1 : ∀ i j : Fin n, (((i : ℕ) : ZMod (2 * n)) + (j : ℕ) + 1 - 1 = 0) ↔ (i = i0 ∧ j = i0) := by
    intro i j
    rw [show ((i : ℕ) : ZMod (2 * n)) + (j : ℕ) + 1 - 1 = ((i + j : ℕ) : ZMod (2 * n)) by
      push_cast; ring, ZMod.natCast_eq_zero_iff]
    constructor
    · intro h
      have := Nat.eq_zero_of_dvd_of_lt h (by omega)
      have h0 : (i : ℕ) = 0 ∧ (j : ℕ) = 0 := by omega
      exact ⟨Fin.ext h0.1, Fin.ext h0.2⟩
    · rintro ⟨rfl, rfl⟩; simp [i0]
  have c2 : ∀ i j : Fin n, (((i : ℕ) : ZMod (2 * n)) + (j : ℕ) + 1 + 1 = 0) ↔ (i = i1 ∧ j = i1) := by
    intro i j
    rw [show ((i : ℕ) : ZMod (2 * n)) + (j : ℕ) + 1 + 1 = ((i + j + 2 : ℕ) : ZMod (2 * n)) by
      push_cast; ring, ZMod.natCast_eq_zero_iff]
    constructor
    · intro h
      have := Nat.le_of_dvd (by omega) h
      have h0 : (i : ℕ) = n - 1 ∧ (j : ℕ) = n - 1 := by omega
      exact ⟨Fin.ext h0.1, Fin.ext h0.2⟩
    · rintro ⟨rfl, rfl⟩
      simp only [i1]; rw [show n - 1 + (n - 1) + 2 = 2 * n by omega]
  have : x ⬝ᵥ crossM lap *ᵥ x = -(x i0 ^ 2 + x i1 ^ 2) := by
    simp only [dotProduct, mulVec, crossM, Matrix.of_apply, hft _ (cross_ne _ _), c1, c2, ite_and]
    simp only [neg_mul, sum_neg_distrib, add_mul, ite_mul, one_mul, zero_mul, sum_add_distrib,
      mul_neg, mul_add]
    simp only [sum_ite_irrel, sum_ite_eq', mem_univ, ite_true, sum_const_zero, mul_ite, mul_zero]
    ring
  rw [this]; nlinarith [sq_nonneg (x i0), sq_nonneg (x i1)]

/-- One resolvent: `v/(v+u)` has couplings of the good sign. -/
lemma cross_resolvent {u : ℝ} (hu : 0 < u) (x : Fin n → ℝ) :
    ∑ k, lap k / (lap k + u) * qf x k ≤ 0 := by
  have pos : ∀ k : ZMod (2 * n), 0 < lap k + u := fun k => by linarith [lap_nonneg k]
  have h1 : (-crossM (n := n) fun k => lap k + u).PosSemidef := by
    rw [neg_psd_iff]; intro y
    simp only [add_mul, sum_add_distrib, ← mul_sum, sum_qf, mul_zero, add_zero]
    exact crossM_lap y
  have h2 := (crossM_inv_psd (fun k => by rw [lap_neg]) pos h1).dotProduct_mulVec_nonneg x
  rw [star_trivial, quad_crossM] at h2
  have : ∑ k, lap k / (lap k + u) * qf x k =
      ∑ k, qf x k - u * ∑ k, (lap k + u)⁻¹ * qf x k := by
    rw [mul_sum, ← sum_sub_distrib]
    refine sum_congr rfl fun k _ => ?_
    have := (pos k).ne'
    field_simp; ring
  rw [this, sum_qf]; nlinarith

end half

/-! ### The friction term as a positive mixture -/

/-- The integrand of the mixture. -/
noncomputable def mix (κ w s : ℝ) : ℝ := w ^ 2 / ((w ^ 2 + s ^ 2) * (1 + κ ^ 2 * s ^ 2))

lemma mix_aux {κ w : ℝ} (hκ : 0 ≤ κ) (hw : 0 < w) :
    IntegrableOn (mix κ w) (Set.Ioi 0) ∧ ∫ s in Set.Ioi (0:ℝ), mix κ w s = π / 2 * (w / (1 + κ * w)) := by
  have hnn : ∀ s ∈ Set.Ioi (0:ℝ), 0 ≤ mix κ w s := fun s _ => by unfold mix; positivity
  have at1 : Filter.Tendsto (fun s : ℝ => arctan (s / w)) Filter.atTop (nhds (π / 2)) :=
    (tendsto_arctan_atTop.mono_right nhdsWithin_le_nhds).comp
      (Filter.tendsto_id.atTop_div_const hw)
  have d1 : ∀ s : ℝ, HasDerivAt (fun s : ℝ => arctan (s / w)) (w / (w ^ 2 + s ^ 2)) s := by
    intro s
    have := ((hasDerivAt_id s).div_const w).arctan
    refine this.congr_deriv ?_
    simp only [id]; field_simp
  suffices ∃ F : ℝ → ℝ, F 0 = 0 ∧ (∀ s, HasDerivAt F (mix κ w s) s) ∧
      Filter.Tendsto F Filter.atTop (nhds (π / 2 * (w / (1 + κ * w)))) by
    obtain ⟨F, F0, hF, hlim⟩ := this
    refine ⟨integrableOn_Ioi_deriv_of_nonneg' (fun s _ => hF s) hnn hlim, ?_⟩
    rw [integral_Ioi_of_hasDerivAt_of_nonneg' (fun s _ => hF s) hnn hlim, F0, sub_zero]
  by_cases h1 : κ * w = 1
  · have hκ' : κ = 1 / w := by field_simp; linarith
    refine ⟨fun s => w ^ 2 * (s / (2 * (w ^ 2 + s ^ 2)) * 1 + arctan (s / w) / (2 * w)), by simp,
      fun s => ?_, ?_⟩
    · have a : HasDerivAt (fun s : ℝ => 2 * (w ^ 2 + s ^ 2)) (2 * (2 * s)) s := by
        have := ((hasDerivAt_pow 2 s).const_add (w ^ 2)).const_mul 2
        simpa using this
      have hne : 2 * (w ^ 2 + s ^ 2) ≠ 0 := by positivity
      have := ((((hasDerivAt_id s).div a hne).mul_const 1).add ((d1 s).div_const (2 * w))).const_mul
        (w ^ 2)
      refine this.congr_deriv ?_
      simp only [id, mix, hκ']; field_simp; ring
    · have z : Filter.Tendsto (fun s : ℝ => s / (2 * (w ^ 2 + s ^ 2))) Filter.atTop (nhds 0) := by
        refine squeeze_zero' (Filter.eventually_atTop.2 ⟨1, fun s hs => by positivity⟩)
          (Filter.eventually_atTop.2 ⟨1, fun s hs => ?_⟩) tendsto_inv_atTop_zero
        have : (0:ℝ) < s := by linarith
        rw [div_le_iff₀ (by positivity)]; field_simp; nlinarith [sq_nonneg w]
      have := ((z.mul_const 1).add (at1.div_const (2 * w))).const_mul (w ^ 2)
      refine this.trans_eq ?_
      congr 1; rw [h1]; field_simp; ring
  · have hne : 1 - κ ^ 2 * w ^ 2 ≠ 0 := by
      intro h
      have : (1 - κ * w) * (1 + κ * w) = 0 := by linear_combination h
      rcases mul_eq_zero.1 this with h | h
      · exact h1 (by linarith)
      · nlinarith [mul_nonneg hκ hw.le]
    have d2 : ∀ s : ℝ, HasDerivAt (fun s : ℝ => arctan (κ * s)) (κ / (1 + κ ^ 2 * s ^ 2)) s := by
      intro s
      have := ((hasDerivAt_id s).const_mul κ).arctan
      refine this.congr_deriv ?_
      simp only [id]
      rw [show 1 + (κ * s) ^ 2 = 1 + κ ^ 2 * s ^ 2 by ring]; field_simp
    refine ⟨fun s => w ^ 2 / (1 - κ ^ 2 * w ^ 2) * (arctan (s / w) / w - κ * arctan (κ * s)),
      by simp, fun s => ?_, ?_⟩
    · refine ((((d1 s).div_const w).sub ((d2 s).const_mul κ)).const_mul _).congr_deriv ?_
      have h2 : 1 + κ ^ 2 * s ^ 2 ≠ 0 := by positivity
      have h3 : w ^ 2 + s ^ 2 ≠ 0 := by positivity
      have key : w / (w ^ 2 + s ^ 2) / w - κ * (κ / (1 + κ ^ 2 * s ^ 2)) =
          (1 - κ ^ 2 * w ^ 2) / ((w ^ 2 + s ^ 2) * (1 + κ ^ 2 * s ^ 2)) := by
        field_simp; ring
      rw [mix, key]
      generalize 1 - κ ^ 2 * w ^ 2 = D at hne
      field_simp
    · have at2 : Filter.Tendsto (fun s : ℝ => κ * arctan (κ * s)) Filter.atTop
          (nhds (κ * (π / 2))) := by
        rcases hκ.eq_or_lt with h0 | h0
        · subst h0; simp
        · exact ((tendsto_arctan_atTop.mono_right nhdsWithin_le_nhds).comp
            (Filter.tendsto_id.const_mul_atTop h0)).const_mul κ
      refine (((at1.div_const w).sub at2).const_mul (w ^ 2 / (1 - κ ^ 2 * w ^ 2))).trans_eq ?_
      congr 1
      have a1 : 1 + κ * w ≠ 0 := by positivity
      have a2 : 1 - κ * w ≠ 0 := fun h => h1 (by linarith)
      have key : π / 2 / w - κ * (π / 2) = π / 2 * (1 - κ * w) / w := by field_simp
      rw [key, show 1 - κ ^ 2 * w ^ 2 = (1 - κ * w) * (1 + κ * w) by ring]
      generalize 1 - κ * w = D at a2
      field_simp

/-- **Friction as a positive mixture.** -/
theorem friction_mixture {κ w : ℝ} (hκ : 0 ≤ κ) (hw : 0 ≤ w) :
    IntegrableOn (mix κ w) (Set.Ioi 0) ∧
      w / (1 + κ * w) = 2 / π * ∫ s in Set.Ioi (0:ℝ), mix κ w s := by
  rcases hw.eq_or_lt with h | h
  · subst h
    have : mix κ 0 = fun _ => 0 := by funext s; simp [mix]
    rw [this]; simp
  · refine ⟨(mix_aux hκ h).1, ?_⟩
    rw [(mix_aux hκ h).2]; have := pi_pos; field_simp

section action
variable {n : ℕ} [NeZero n]

/-- Lattice frequency `ŵ_k = |2 sin(θ_k/2)|/a`, `a = L/(2n)`. -/
noncomputable def what (L : ℝ) (k : ZMod (2 * n)) : ℝ := 2 * n / L * √(lap k)

lemma what_nonneg {L : ℝ} (hL : 0 < L) (k : ZMod (2 * n)) : 0 ≤ what L k := by
  unfold what; positivity
lemma what_neg (L : ℝ) (k : ZMod (2 * n)) : what L (-k) = what L k := by rw [what, what, lap_neg]
lemma what_sq (L : ℝ) (k : ZMod (2 * n)) : what L k ^ 2 = (2 * n / L) ^ 2 * lap k := by
  rw [what, mul_pow, Real.sq_sqrt (lap_nonneg k)]

/-- The symbol of the lattice action. -/
noncomputable def sym (α M κ L ε : ℝ) (k : ZMod (2 * n)) : ℝ := Junction.A α M κ (what L k) + ε

lemma sym_neg (α M κ L ε : ℝ) (k : ZMod (2 * n)) : sym α M κ L ε (-k) = sym α M κ L ε k := by
  rw [sym, sym, what_neg]

/-- **M1, the action.**  The couplings across the bond of the lattice action of the junction have
the good sign: `∑_{i,j} x_i x_j ft(sym)(i+j+1) ≤ 0`. -/
theorem crossM_action {α M κ L ε : ℝ} (hα : 0 ≤ α) (hM : 0 ≤ M) (hκ : 0 ≤ κ) (hL : 0 < L) :
    (-crossM (n := n) (sym α M κ L ε)).PosSemidef := by
  rw [neg_psd_iff]; intro x
  have hn : (0:ℝ) < n := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne n)
  have hb : (0:ℝ) < (2 * n / L) ^ 2 := by positivity
  -- friction
  have fr : ∑ k : ZMod (2 * n), what L k / (1 + κ * what L k) * qf x k ≤ 0 := by
    have e : ∀ k : ZMod (2 * n), what L k / (1 + κ * what L k) * qf x k =
        2 / π * ∫ s in Set.Ioi (0:ℝ), mix κ (what L k) s * qf x k := by
      intro k
      rw [(friction_mixture hκ (what_nonneg hL k)).2, integral_mul_const, mul_assoc]
    rw [sum_congr rfl fun k _ => e k, ← mul_sum, ← integral_finsetSum _ fun k _ =>
      ((friction_mixture hκ (what_nonneg hL k)).1).mul_const _]
    refine mul_nonpos_of_nonneg_of_nonpos (by positivity)
      (setIntegral_nonpos measurableSet_Ioi fun s hs => ?_)
    have hs : (0:ℝ) < s := hs
    have hu : 0 < s ^ 2 / (2 * n / L) ^ 2 := by positivity
    have := cross_resolvent hu x
    have e2 : ∀ k : ZMod (2 * n), mix κ (what L k) s * qf x k =
        (1 + κ ^ 2 * s ^ 2)⁻¹ * (lap k / (lap k + s ^ 2 / (2 * n / L) ^ 2) * qf x k) := by
      intro k
      have h1 : 0 < lap k + s ^ 2 / (2 * n / L) ^ 2 := by linarith [lap_nonneg k]
      rw [mix, what_sq]
      set b := (2 * n / L : ℝ) ^ 2
      have h2 : b * lap k + s ^ 2 = b * (lap k + s ^ 2 / b) := by field_simp
      have h3 : (1 + κ ^ 2 * s ^ 2) ≠ 0 := by positivity
      rw [h2, ← mul_assoc]; congr 1
      set y := lap k + s ^ 2 / b
      field_simp
    rw [sum_congr rfl fun k _ => e2 k, ← mul_sum]
    exact mul_nonpos_of_nonneg_of_nonpos (by positivity) this
  have ms := crossM_lap x
  have : ∑ k, sym α M κ L ε k * qf x k =
      α / (2 * π) * ∑ k : ZMod (2 * n), what L k / (1 + κ * what L k) * qf x k
        + M * (2 * n / L) ^ 2 * ∑ k, lap k * qf x k + ε * ∑ k, qf x k := by
    simp only [mul_sum, ← sum_add_distrib]
    refine sum_congr rfl fun k _ => ?_
    rw [sym, Junction.A, abs_of_nonneg (what_nonneg hL k), what_sq]; ring
  rw [this, sum_qf]
  have a1 : 0 ≤ α / (2 * π) := by positivity
  have a2 : 0 ≤ M * (2 * n / L) ^ 2 := by positivity
  nlinarith [mul_nonneg a1 (neg_nonneg.2 fr), mul_nonneg a2 (neg_nonneg.2 ms)]

lemma sym_pos {α M κ L ε : ℝ} (hα : 0 ≤ α) (hM : 0 ≤ M) (hκ : 0 ≤ κ) (hL : 0 < L) (hε : 0 < ε)
    (k : ZMod (2 * n)) : 0 < sym α M κ L ε k := by
  have := what_nonneg hL k
  unfold sym Junction.A; positivity

/-- **M1, the covariance.** -/
theorem crossM_cov {α M κ L ε : ℝ} (hα : 0 ≤ α) (hM : 0 ≤ M) (hκ : 0 ≤ κ) (hL : 0 < L) (hε : 0 < ε) :
    (crossM (n := n) fun k => (sym α M κ L ε k)⁻¹).PosSemidef :=
  crossM_inv_psd (sym_neg α M κ L ε) (sym_pos hα hM hκ hL hε) (crossM_action hα hM hκ hL)

end action

end Schmid.Lat
