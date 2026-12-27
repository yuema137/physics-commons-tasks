import Schmid.Pins

/-!
# The winding numbers form a ring of charges (item T2, Theorem 9.5 step 1)

Pins sit at the points `i ∈ ℤ/n` of a circle, `J` = all pins but `0`; the path is the linear interpolation.
Energy `y·Hy = c₀ ∑ dy_i² + (2π)⁻² dy·Q dy`, `dy_i = y_{i+1} - y_i`.  Then the winding numbers
`m_i = k_{i+1} - k_i` are neutral integers with weight `∏_i F_i(m_i) e^{-m·Qm/2}`: the charges of a ring
gas `gas (ringN n) (ringQ Q) (cast) F`, with
`F_i(m) = e^{-(2π)² c₀ m²/2} ∏_{x in cell i} e^{λ_x cos(2π σ_x m)}`.

* `winding_lower` : `⟨(v·X)²⟩_J ≥ 4π² (v'·Qv' - ⟨(v'·X)²⟩_F)` in product form, for the pin test `v` with
  `v(φ) = -∑_i (Qv')_i dy_i`.
* `cellW_bounds` : `e^{-Λ_i} e^{-(2π)²c₀m²/2} ≤ F_i(m) ≤ e^{Λ_i} e^{-(2π)²c₀m²/2}`, `Λ_i = ∑_{x in cell i} λ_x`.
-/

namespace Schmid

open Finset Real Matrix

namespace Wind
variable {n : ℕ} [NeZero n]

/-- All pins except the pin `0`. -/
abbrev Fr (n : ℕ) := {i : ZMod n // i ≠ 0}

/-- Extension by `0` at the grounded pin. -/
def ext {R : Type*} [Zero R] (y : Fr n → R) (i : ZMod n) : R := if h : i ≠ 0 then y ⟨i, h⟩ else 0

omit [NeZero n] in
lemma ext_zero {R : Type*} [Zero R] (y : Fr n → R) : ext y 0 = 0 := by simp [ext]
omit [NeZero n] in
lemma ext_coe {R : Type*} [Zero R] (y : Fr n → R) (i : Fr n) : ext y i = y i := by
  unfold ext; rw [dite_eq_left i.2]

/-- Increments. -/
def inc {R : Type*} [AddCommGroup R] (y : Fr n → R) (i : ZMod n) : R := ext y (i + 1) - ext y i

lemma sum_inc {R : Type*} [AddCommGroup R] (y : Fr n → R) : ∑ i, inc y i = 0 := by
  unfold inc
  rw [sum_sub_distrib, sub_eq_zero]
  exact Equiv.sum_comp (Equiv.addRight (1 : ZMod n)) (ext y)

/-- A function on the ring is determined by one value and its increments. -/
lemma ext_eq_sum {R : Type*} [AddCommGroup R] (y : Fr n → R) (j : ℕ) : ext y (j : ZMod n) = ∑ i ∈ range j, inc y (i : ZMod n) := by
  induction j with
  | zero => rw [Nat.cast_zero, ext_zero, range_zero, sum_empty]
  | succ j ih => rw [sum_range_succ, ← ih, inc]; push_cast; abel

lemma inc_inj {R : Type*} [AddCommGroup R] : Function.Injective (inc (n := n) (R := R)) := fun y z h => by
  funext i
  rw [← ext_coe y i, ← ext_coe z i, ← ZMod.natCast_zmod_val (i : ZMod n), ext_eq_sum, ext_eq_sum, h]

/-- Neutral integer vectors are the increments. -/
lemma inc_range (m : ZMod n → ℤ) : m ∈ Set.range (inc (n := n) (R := ℤ)) ↔ ∑ i, m i = 0 := by
  constructor
  · rintro ⟨k, rfl⟩; exact sum_inc k
  · intro hm
    have tot : ∑ i ∈ range n, m (i : ZMod n) = 0 := by
      have := Lat.sum_range_zmod (N := n) fun i => (m i : ℝ)
      have h2 : ∑ i, (m i : ℝ) = 0 := by exact_mod_cast hm
      rw [h2] at this; exact_mod_cast this
    refine ⟨fun i => ∑ j ∈ range (i : ZMod n).val, m (j : ZMod n), funext fun i => ?_⟩
    have e : ∀ i : ZMod n, ext (fun i : Fr n => ∑ j ∈ range (i : ZMod n).val, m (j : ZMod n)) i =
        ∑ j ∈ range i.val, m (j : ZMod n) := fun i => by
      by_cases h : i = 0
      · subst h; rw [ext_zero, ZMod.val_zero, range_zero, sum_empty]
      · exact ext_coe _ (⟨i, h⟩ : Fr n)
    unfold inc
    rw [e, e]
    have lt := ZMod.val_lt i
    by_cases h : i.val + 1 < n
    · have : (i + 1).val = i.val + 1 := by
        have h2 : i + 1 = ((i.val + 1 : ℕ) : ZMod n) := by push_cast; rw [ZMod.natCast_zmod_val]
        rw [h2, ZMod.val_natCast_of_lt h]
      rw [this, sum_range_succ, ZMod.natCast_zmod_val]; ring
    · have hn : i.val + 1 = n := by omega
      have : i + 1 = 0 := by
        have h2 : i + 1 = ((i.val + 1 : ℕ) : ZMod n) := by push_cast; rw [ZMod.natCast_zmod_val]
        rw [h2, hn, ZMod.natCast_self]
      rw [this, ZMod.val_zero, range_zero, sum_empty]
      have t2 : ∑ j ∈ range (i.val + 1), m (j : ZMod n) = 0 := by rw [hn]; exact tot
      rw [sum_range_succ, ZMod.natCast_zmod_val] at t2
      linarith

/-! ### The energy -/

/-- Matrix of the increments. -/
def Lm (n : ℕ) : Matrix (ZMod n) (Fr n) ℝ := fun i j => (if i + 1 = j then 1 else 0) - if i = j then 1 else 0

lemma ext_sum (y : Fr n → ℝ) (i : ZMod n) : ∑ j : Fr n, (if i = j then 1 else 0) * y j = ext y i := by
  by_cases h : i = 0
  · subst h
    rw [ext_zero]
    exact sum_eq_zero fun j _ => by rw [ite_eq_right fun h => j.2 h.symm, zero_mul]
  · rw [sum_eq_single (⟨i, h⟩ : Fr n)]
    · rw [ite_eq_left rfl, one_mul]; exact (ext_coe y ⟨i, h⟩).symm
    · intro j _ hj
      rw [ite_eq_right fun hh => hj (Subtype.ext hh.symm), zero_mul]
    · exact fun h => absurd (mem_univ _) h

lemma Lm_mulVec (y : Fr n → ℝ) : Lm n *ᵥ y = inc y := by
  funext i
  simp only [mulVec, dotProduct, Lm, sub_mul, sum_sub_distrib, inc]
  rw [ext_sum, ext_sum]

/-- The energy form on the free pins. -/
noncomputable def Hm (c₀ : ℝ) (Q : Matrix (ZMod n) (ZMod n) ℝ) : Matrix (Fr n) (Fr n) ℝ :=
  (Lm n)ᵀ * (c₀ • (1 : Matrix (ZMod n) (ZMod n) ℝ) + ((2 * π) ^ 2)⁻¹ • Q) * Lm n

lemma Hm_quad (c₀ : ℝ) (Q : Matrix (ZMod n) (ZMod n) ℝ) (y : Fr n → ℝ) :
    y ⬝ᵥ Hm c₀ Q *ᵥ y = c₀ * ∑ i, inc y i ^ 2 + ((2 * π) ^ 2)⁻¹ * (inc y ⬝ᵥ Q *ᵥ inc y) := by
  rw [Hm, ← mulVec_mulVec, ← mulVec_mulVec, dotProduct_mulVec, vecMul_transpose, Lm_mulVec, add_mulVec, smul_mulVec,
    one_mulVec, smul_mulVec, dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul]
  congr 2
  rw [dotProduct]; exact sum_congr rfl fun i _ => by ring

/-- `Q` is nonnegative on neutral vectors. -/
def NeutralPSD (Q : Matrix (ZMod n) (ZMod n) ℝ) : Prop := ∀ u : ZMod n → ℝ, ∑ i, u i = 0 → 0 ≤ u ⬝ᵥ Q *ᵥ u

lemma Hm_posDef {c₀ : ℝ} (hc : 0 < c₀) {Q : Matrix (ZMod n) (ZMod n) ℝ} (sQ : Qᵀ = Q) (hQ : NeutralPSD Q) :
    (Hm c₀ Q).PosDef := by
  have pi0 := pi_pos
  refine Matrix.PosDef.of_dotProduct_mulVec_pos ?_ fun y hy => ?_
  · rw [IsHermitian, conjTranspose_eq_transpose_of_trivial, Hm]
    simp only [transpose_mul, transpose_add, transpose_smul, transpose_one, transpose_transpose, sQ, Matrix.mul_assoc]
  · rw [star_trivial, Hm_quad]
    have h1 := hQ (inc y) (sum_inc y)
    have h2 : 0 < ∑ i, inc y i ^ 2 := by
      by_contra hle
      have h0 : ∑ i, inc y i ^ 2 = 0 := le_antisymm (not_lt.1 hle) (sum_nonneg fun _ _ => sq_nonneg _)
      have h3 : inc y = inc (0 : Fr n → ℝ) := by
        funext i
        have := (sum_eq_zero_iff_of_nonneg fun i _ => sq_nonneg (inc y i)).1 h0 i (mem_univ i)
        rw [pow_eq_zero_iff two_ne_zero] at this
        rw [this]; simp [inc, ext]
      exact hy (inc_inj h3)
    have : 0 ≤ ((2 * π) ^ 2)⁻¹ * (inc y ⬝ᵥ Q *ᵥ inc y) := by positivity
    have := mul_pos hc h2
    linarith

/-! ### The ring gas -/

/-- Neutral vectors. -/
def ringN (n : ℕ) [NeZero n] : Submodule ℝ (ZMod n → ℝ) :=
  LinearMap.ker (∑ i, LinearMap.proj (R := ℝ) (φ := fun _ : ZMod n => ℝ) i)

lemma mem_ringN (u : ZMod n → ℝ) : u ∈ ringN n ↔ ∑ i, u i = 0 := by
  rw [ringN, LinearMap.mem_ker, LinearMap.sum_apply]; rfl

/-- The form of `Q`. -/
noncomputable def ringQ (Q : Matrix (ZMod n) (ZMod n) ℝ) : (ZMod n → ℝ) →ₗ[ℝ] (ZMod n → ℝ) →ₗ[ℝ] ℝ :=
  LinearMap.mk₂ ℝ (fun u w => u ⬝ᵥ Q *ᵥ w) (fun u u' w => add_dotProduct _ _ _) (fun a u w => smul_dotProduct _ _ _)
    (fun u w w' => by rw [mulVec_add, dotProduct_add]) (fun a u w => by rw [mulVec_smul, dotProduct_smul])

lemma ringQ_apply (Q : Matrix (ZMod n) (ZMod n) ℝ) (u w : ZMod n → ℝ) : ringQ Q u w = u ⬝ᵥ Q *ᵥ w := rfl

/-- Integer charges as real vectors. -/
def ringJ (n : ℕ) [NeZero n] : (ZMod n → ℤ) →+ (ZMod n → ℝ) :=
  AddMonoidHom.mk' (fun q i => (q i : ℝ)) fun q r => by funext i; simp

variable {S : Type} [Fintype S]

/-- Site function of the ring: `cl x` is the cell of the site `x`, `σ x` its position in the cell. -/
noncomputable def cellW (c₀ : ℝ) (l σ : S → ℝ) (cl : S → ZMod n) (i : ZMod n) (m : ℤ) : ℝ :=
  exp (-((2 * π) ^ 2 * c₀ * (m : ℝ) ^ 2) / 2) * ∏ x, if cl x = i then exp (l x * cos (2 * π * (σ x * m))) else 1

lemma cellW_neg (c₀ : ℝ) (l σ : S → ℝ) (cl : S → ZMod n) (i : ZMod n) (m : ℤ) :
    cellW c₀ l σ cl i (-m) = cellW c₀ l σ cl i m := by
  unfold cellW
  have : ∀ x, cos (2 * π * (σ x * ((-m : ℤ) : ℝ))) = cos (2 * π * (σ x * m)) := fun x => by
    rw [← cos_neg]; congr 1; push_cast; ring
  simp only [this]; push_cast; rw [neg_sq]

lemma cellW_pos (c₀ : ℝ) (l σ : S → ℝ) (cl : S → ZMod n) (i : ZMod n) (m : ℤ) : 0 < cellW c₀ l σ cl i m :=
  mul_pos (exp_pos _) (prod_pos fun x _ => by split_ifs <;> [exact exp_pos _; exact one_pos])

lemma cellW_bounds (c₀ : ℝ) {l : S → ℝ} (hl : ∀ x, 0 ≤ l x) (σ : S → ℝ) (cl : S → ZMod n) (i : ZMod n) (m : ℤ) :
    exp (-∑ x, if cl x = i then l x else 0) * exp (-((2 * π) ^ 2 * c₀ * (m : ℝ) ^ 2) / 2) ≤ cellW c₀ l σ cl i m ∧
    cellW c₀ l σ cl i m ≤ exp (∑ x, if cl x = i then l x else 0) * exp (-((2 * π) ^ 2 * c₀ * (m : ℝ) ^ 2) / 2) := by
  have e : ∏ x, (if cl x = i then exp (l x * cos (2 * π * (σ x * m))) else 1) =
      exp (∑ x, if cl x = i then l x * cos (2 * π * (σ x * m)) else 0) := by
    rw [exp_sum]; exact prod_congr rfl fun x _ => by split_ifs <;> simp
  have c1 := fun x => neg_one_le_cos (2 * π * (σ x * m))
  have c2 := fun x => cos_le_one (2 * π * (σ x * m))
  unfold cellW
  rw [e]
  constructor
  · rw [mul_comm]
    refine mul_le_mul_of_nonneg_left (exp_le_exp.2 ?_) (exp_pos _).le
    rw [← sum_neg_distrib]
    refine sum_le_sum fun x _ => ?_
    split_ifs
    · nlinarith [mul_le_mul_of_nonneg_left (c1 x) (hl x)]
    · simp
  · rw [mul_comm]
    refine mul_le_mul_of_nonneg_right (exp_le_exp.2 (sum_le_sum fun x _ => ?_)) (exp_pos _).le
    split_ifs
    · nlinarith [mul_le_mul_of_nonneg_left (c2 x) (hl x)]
    · exact le_rfl

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- The weight of the winding numbers factorises over the cells. -/
lemma W_eq (D : PinSys V S (Fr n)) (c₀ : ℝ) (Q : Matrix (ZMod n) (ZMod n) ℝ) {l σ : S → ℝ} {cl : S → ZMod n}
    (hs : ∀ x (y : Fr n → ℝ), y ⬝ᵥ D.e (D.s x) = ext y (cl x) + σ x * inc y (cl x)) (k : Fr n → ℤ) :
    D.W l (Hm c₀ Q) k = (∏ i, cellW c₀ l σ cl i (inc k i)) *
      exp (-((fun i => ((inc k i : ℤ) : ℝ)) ⬝ᵥ Q *ᵥ fun i => ((inc k i : ℤ) : ℝ)) / 2) := by
  have pi0 := pi_pos
  have x1 : ∀ i, ext (PinSys.yk k) i = 2 * π * ((ext k i : ℤ) : ℝ) := fun i => by
    unfold ext PinSys.yk; split_ifs <;> simp
  have i1 : inc (PinSys.yk k) = (2 * π) • fun i => ((inc k i : ℤ) : ℝ) := by
    funext i; simp only [inc, x1, Pi.smul_apply, smul_eq_mul]; push_cast; ring
  have q1 : PinSys.yk k ⬝ᵥ Hm c₀ Q *ᵥ PinSys.yk k = ∑ i, (2 * π) ^ 2 * c₀ * ((inc k i : ℤ) : ℝ) ^ 2 +
      (fun i => ((inc k i : ℤ) : ℝ)) ⬝ᵥ Q *ᵥ fun i => ((inc k i : ℤ) : ℝ) := by
    rw [Hm_quad, i1, mulVec_smul, smul_dotProduct, dotProduct_smul]
    simp only [Pi.smul_apply, smul_eq_mul]
    rw [mul_sum]
    congr 1
    · exact sum_congr rfl fun i _ => by ring
    · field_simp
  have c1 : ∀ x, cos (PinSys.yk k ⬝ᵥ D.e (D.s x)) = cos (2 * π * (σ x * ((inc k (cl x) : ℤ) : ℝ))) := fun x => by
    rw [hs, x1, i1, ← cos_add_int_mul_two_pi (2 * π * (σ x * ((inc k (cl x) : ℤ) : ℝ))) (ext k (cl x))]
    congr 1; simp only [Pi.smul_apply, smul_eq_mul]; ring
  have p1 : ∏ i, ∏ x, (if cl x = i then exp (l x * cos (2 * π * (σ x * ((inc k i : ℤ) : ℝ)))) else 1) =
      ∏ x, exp (l x * cos (2 * π * (σ x * ((inc k (cl x) : ℤ) : ℝ)))) := by
    rw [prod_comm]
    exact prod_congr rfl fun x _ => by rw [prod_ite_eq, ite_eq_left (mem_univ _)]
  unfold PinSys.W cellW
  simp only [c1]
  have e1 : ∏ i, exp (-((2 * π) ^ 2 * c₀ * ((inc k i : ℤ) : ℝ) ^ 2) / 2) =
      exp (-(∑ i, (2 * π) ^ 2 * c₀ * ((inc k i : ℤ) : ℝ) ^ 2) / 2) := by
    rw [← exp_sum, ← sum_div, sum_neg_distrib]
  rw [prod_mul_distrib, p1, e1, q1, mul_right_comm, ← exp_add]
  congr 2; ring

/-- Sums over the pinned values are sums over neutral charges. -/
lemma sum_winding (Q : Matrix (ZMod n) (ZMod n) ℝ) (F : ZMod n → ℤ → ℝ) (Φ : (ZMod n → ℝ) → ℝ) :
    ∑' k : Fr n → ℤ, (∏ i, F i (inc k i)) * exp (-((fun i => ((inc k i : ℤ) : ℝ)) ⬝ᵥ Q *ᵥ fun i => ((inc k i : ℤ) : ℝ)) / 2) *
      Φ (fun i => ((inc k i : ℤ) : ℝ)) =
    ∑' m : ZMod n → ℤ, (∏ i, F i (m i)) * boltz (ringN n) (ringQ Q) (ringJ n m) * Φ (ringJ n m) := by
  have mem : ∀ m : ZMod n → ℤ, ringJ n m ∈ ringN n ↔ ∑ i, m i = 0 := fun m => by
    rw [mem_ringN]; change ∑ i, (m i : ℝ) = 0 ↔ _; exact_mod_cast Iff.rfl
  rw [← inc_inj.tsum_eq]
  · refine tsum_congr fun k => ?_
    rw [boltz, ite_eq_left ((mem _).2 (sum_inc k))]; rfl
  · intro m hm
    rw [inc_range]
    by_contra hc
    refine hm ?_
    beta_reduce
    rw [boltz, ite_eq_right fun h => hc ((mem m).1 h), mul_zero, zero_mul]

/-- **T2: pins and duality.**  `D` is a system of pins on the ring with linear interpolation, `B` the covariance of the
model, bounded below through the energy `Hm c₀ Q`.  For a neutral `v'` let `v` be the pin test
`v(φ) = -∑_i (Qv')_i dy_i`.  Then `⟨(v·X)²⟩_B ≥ 4π² (v'·Qv' - ⟨(v'·X)²⟩_F)`, the last average being that of the ring gas
with covariance `Q` and site functions `F = cellW`. -/
theorem winding_lower (D : PinSys V S (Fr n)) {c₀ : ℝ} (hc : 0 < c₀) {Q : Matrix (ZMod n) (ZMod n) ℝ} (sQ : Qᵀ = Q)
    (hQ : NeutralPSD Q) {l σ : S → ℝ} (hl : ∀ x, 0 ≤ l x) {cl : S → ZMod n}
    (hs : ∀ x (y : Fr n → ℝ), y ⬝ᵥ D.e (D.s x) = ext y (cl x) + σ x * inc y (cl x))
    {B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ} (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ D.N, 0 ≤ B u u)
    (hE : ∀ u ∈ D.N, ∀ y : Fr n → ℝ, (D.e u ⬝ᵥ y) ^ 2 ≤ B u u * (y ⬝ᵥ Hm c₀ Q *ᵥ y))
    {v' : ZMod n → ℝ} {v : V} (hv : v ∈ D.N)
    (hvv : ∀ y : Fr n → ℝ, y ⬝ᵥ D.e v = -∑ i, (Q *ᵥ v') i * inc y i) :
    gas D.N B (chv D.s) (fun x => bes (l x)) 0 * (4 * π ^ 2 * (ringQ Q v' v' * gas (ringN n) (ringQ Q) (ringJ n) (cellW c₀ l σ cl) 0 -
      gas2 (ringN n) (ringQ Q) (ringJ n) (cellW c₀ l σ cl) v')) ≤
      gas (ringN n) (ringQ Q) (ringJ n) (cellW c₀ l σ cl) 0 * gas2 D.N B (chv D.s) (fun x => bes (l x)) v := by
  have pi0 := pi_pos
  obtain ⟨sm, h⟩ := D.pins_lower hl (Hm_posDef hc sQ hQ) sB hB hE hv
  have a1 : ∀ k : Fr n → ℤ, (PinSys.yk k ⬝ᵥ D.e v) ^ 2 = 4 * π ^ 2 * (ringQ Q v' fun i => ((inc k i : ℤ) : ℝ)) ^ 2 := fun k => by
    have x1 : ∀ i, inc (PinSys.yk k) i = 2 * π * ((inc k i : ℤ) : ℝ) := fun i => by
      unfold inc ext PinSys.yk; split_ifs <;> push_cast <;> ring
    have : ringQ Q v' (fun i => ((inc k i : ℤ) : ℝ)) = ∑ i, (Q *ᵥ v') i * ((inc k i : ℤ) : ℝ) := by
      rw [ringQ_apply, dotProduct_mulVec, ← mulVec_transpose, sQ]; rfl
    rw [hvv, this]; simp only [x1]
    rw [show ∑ i, (Q *ᵥ v') i * (2 * π * ((inc k i : ℤ) : ℝ)) = 2 * π * ∑ i, (Q *ᵥ v') i * ((inc k i : ℤ) : ℝ) by
      rw [mul_sum]; exact sum_congr rfl fun i _ => by ring]
    ring
  have sW : Summable fun k => D.W l (Hm c₀ Q) k := D.W_summable hl (Hm_posDef hc sQ hQ)
  simp only [a1, W_eq D c₀ Q hs] at sm h sW
  have g0 : gas (ringN n) (ringQ Q) (ringJ n) (cellW c₀ l σ cl) 0 =
      ∑' k : Fr n → ℤ, (∏ i, cellW c₀ l σ cl i (inc k i)) *
        exp (-((fun i => ((inc k i : ℤ) : ℝ)) ⬝ᵥ Q *ᵥ fun i => ((inc k i : ℤ) : ℝ)) / 2) := by
    have := sum_winding Q (cellW c₀ l σ cl) fun _ => 1
    simp only [mul_one] at this
    rw [this]; unfold gas; simp only [add_zero]
  have g2 : gas2 (ringN n) (ringQ Q) (ringJ n) (cellW c₀ l σ cl) v' =
      ∑' k : Fr n → ℤ, (∏ i, cellW c₀ l σ cl i (inc k i)) *
        exp (-((fun i => ((inc k i : ℤ) : ℝ)) ⬝ᵥ Q *ᵥ fun i => ((inc k i : ℤ) : ℝ)) / 2) *
        (ringQ Q v' v' - (ringQ Q v' fun i => ((inc k i : ℤ) : ℝ)) ^ 2) := by
    rw [sum_winding Q (cellW c₀ l σ cl) fun u => ringQ Q v' v' - (ringQ Q v' u) ^ 2]
    unfold gas2; exact tsum_congr fun q => by ring
  have sm' : Summable fun k : Fr n → ℤ => (∏ i, cellW c₀ l σ cl i (inc k i)) *
      exp (-((fun i => ((inc k i : ℤ) : ℝ)) ⬝ᵥ Q *ᵥ fun i => ((inc k i : ℤ) : ℝ)) / 2) * (ringQ Q v' fun i => ((inc k i : ℤ) : ℝ)) ^ 2 := by
    refine (sm.mul_left (4 * π ^ 2)⁻¹).congr fun k => ?_
    field_simp
  have e : 4 * π ^ 2 * (ringQ Q v' v' * gas (ringN n) (ringQ Q) (ringJ n) (cellW c₀ l σ cl) 0 -
      gas2 (ringN n) (ringQ Q) (ringJ n) (cellW c₀ l σ cl) v') = ∑' k : Fr n → ℤ, (∏ i, cellW c₀ l σ cl i (inc k i)) *
        exp (-((fun i => ((inc k i : ℤ) : ℝ)) ⬝ᵥ Q *ᵥ fun i => ((inc k i : ℤ) : ℝ)) / 2) *
        (4 * π ^ 2 * (ringQ Q v' fun i => ((inc k i : ℤ) : ℝ)) ^ 2) := by
    rw [g0, g2, ← tsum_mul_left, ← (sW.mul_left _).tsum_sub, ← tsum_mul_left]
    · exact tsum_congr fun k => by ring
    · exact ((sW.mul_left (ringQ Q v' v')).sub sm').congr fun k => by ring
  rw [e, g0]
  exact h

end Wind

end Schmid
