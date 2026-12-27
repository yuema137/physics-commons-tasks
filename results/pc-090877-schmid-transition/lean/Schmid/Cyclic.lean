import Mathlib.Algebra.MvPolynomial.Derivation
import Mathlib.Algebra.BigOperators.NatAntidiagonal
import Mathlib.Tactic

/-!
# The Fock space is generated from the vacuum (replaces the Kac determinant, (F1))

`F = K[X₁, X₂, …]`; `y k` is the creation operator of mode `k` (`y 0 = 0`).  For `m ≥ 1`

`C m p = (β y_m + γ ∑_{i+j=m} y_i y_j) p + E_m p`,  `E_m` the derivation `y_k ↦ k y_{k+m}`

is the Virasoro operator `L_{-m}` at `c = 1`, vacuum weight `h = β²/(4γ)`.
`cyclic_top` : if `β² ≠ γ j²` for all `j ∈ ℕ` (that is `4h ≠ j²`) and `γ ≠ 0`, the vacuum
generates `F`.  The proof is one explicit identity (`key_identity`): no determinant, no inner
product, no representation theory.
-/

namespace Schmid
open Finset MvPolynomial

section sums
variable {R : Type*} [CommRing R]

/-- Sum over ordered triples `i + j + n = l`. -/
def S3 (l : ℕ) (g : ℕ → ℕ → ℕ → R) : R :=
  ∑ a ∈ antidiagonal l, ∑ b ∈ antidiagonal a.1, g b.1 b.2 a.2

lemma S3_assoc (l : ℕ) (g : ℕ → ℕ → ℕ → R) :
    S3 l g = ∑ a ∈ antidiagonal l, ∑ b ∈ antidiagonal a.2, g a.1 b.1 b.2 := by
  unfold S3
  rw [Finset.sum_sigma', Finset.sum_sigma']
  refine Finset.sum_nbij' (fun x => ⟨(x.2.1, x.2.2 + x.1.2), (x.2.2, x.1.2)⟩)
    (fun x => ⟨(x.1.1 + x.2.1, x.2.2), (x.1.1, x.2.1)⟩) ?_ ?_ ?_ ?_ ?_
  all_goals
    rintro ⟨⟨a, b⟩, ⟨c, d⟩⟩ h
    obtain ⟨h1, h2⟩ := mem_sigma.1 h
    have h1 := mem_antidiagonal.1 h1
    have h2 := mem_antidiagonal.1 h2
    dsimp only at h1 h2
  · exact mem_sigma.2 ⟨mem_antidiagonal.2 (by dsimp only; omega), mem_antidiagonal.2 rfl⟩
  · exact mem_sigma.2 ⟨mem_antidiagonal.2 (by dsimp only; omega), mem_antidiagonal.2 rfl⟩
  · subst h2; rfl
  · subst h2; rfl
  · rfl

lemma S3_swap12 (l : ℕ) (g : ℕ → ℕ → ℕ → R) : S3 l g = S3 l fun i j n => g j i n :=
  Finset.sum_congr rfl fun a _ =>
    (Finset.Nat.sum_antidiagonal_swap (f := fun b : ℕ × ℕ => g b.1 b.2 a.2)).symm

lemma S3_swap23 (l : ℕ) (g : ℕ → ℕ → ℕ → R) : S3 l g = S3 l fun i j n => g i n j := by
  rw [S3_assoc, S3_assoc]
  exact Finset.sum_congr rfl fun a _ =>
    (Finset.Nat.sum_antidiagonal_swap (f := fun b : ℕ × ℕ => g a.1 b.1 b.2)).symm

/-- Symmetric cubic sums vanish: `∑_{i+j+n=l} (2l - 3(i+j)) x_i x_j x_n = 0`. -/
lemma cubic_zero (x : ℕ → R) (l : ℕ) :
    ∑ a ∈ antidiagonal l, (2 * (l:R) - 3 * (a.1:R)) *
      ((∑ b ∈ antidiagonal a.1, x b.1 * x b.2) * x a.2) = 0 := by
  have h1 : S3 l (fun i j n => (n:R) * (x i * x j * x n)) =
      S3 l (fun i j n => (j:R) * (x i * x j * x n)) := by
    rw [S3_swap23]; unfold S3
    exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => by ring
  have h2 : S3 l (fun i j n => (j:R) * (x i * x j * x n)) =
      S3 l (fun i j n => (i:R) * (x i * x j * x n)) := by
    rw [S3_swap12]; unfold S3
    exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => by ring
  have h3 : ∑ a ∈ antidiagonal l, (2 * (l:R) - 3 * (a.1:R)) *
      ((∑ b ∈ antidiagonal a.1, x b.1 * x b.2) * x a.2) =
      2 * S3 l (fun i j n => (n:R) * (x i * x j * x n))
      - S3 l (fun i j n => (j:R) * (x i * x j * x n))
      - S3 l (fun i j n => (i:R) * (x i * x j * x n)) := by
    unfold S3
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun a ha => ?_
    rw [Finset.sum_mul, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib,
      ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun b hb => ?_
    have e1 : (l:R) = b.1 + b.2 + a.2 := by
      rw [← mem_antidiagonal.1 ha, ← mem_antidiagonal.1 hb]; push_cast; ring
    have e2 : (a.1:R) = b.1 + b.2 := by rw [← mem_antidiagonal.1 hb]; push_cast; ring
    rw [e1, e2]; ring
  rw [h3, ← h2, ← h1]; ring

/-- Symmetrised quadratic sum: `2 ∑ (2l-3m) x_m x_{l-m} = l ∑ x_m x_{l-m}`. -/
lemma quad_sum (x : ℕ → R) (l : ℕ) :
    2 * ∑ a ∈ antidiagonal l, (2 * (l:R) - 3 * (a.1:R)) * (x a.1 * x a.2) =
      l * ∑ a ∈ antidiagonal l, x a.1 * x a.2 := by
  have h := Finset.Nat.sum_antidiagonal_swap (n := l)
    (f := fun a : ℕ × ℕ => (2 * (l:R) - 3 * (a.1:R)) * (x a.1 * x a.2))
  rw [two_mul]
  nth_rewrite 1 [← h]
  rw [← Finset.sum_add_distrib, Finset.mul_sum]
  refine Finset.sum_congr rfl fun a ha => ?_
  have e1 : (l:R) = a.1 + a.2 := by rw [← mem_antidiagonal.1 ha]; push_cast; ring
  simp only [Prod.fst_swap, Prod.snd_swap]
  rw [e1]; ring

lemma lin_sum (l : ℕ) :
    2 * ∑ a ∈ antidiagonal l, (2 * (l:R) - 3 * (a.1:R)) * a.2 = l * (l + 1) ^ 2 := by
  have key : ∀ c : R, ∀ n : ℕ, 2 * ∑ a ∈ antidiagonal n, (c - 3 * (a.1:R)) * a.2 =
      c * (n * (n + 1)) - n * (n + 1) * (n - 1) := by
    intro c n
    rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
    induction n generalizing c with
    | zero => simp
    | succ n ih =>
      rw [Finset.sum_range_succ']
      have := ih (c - 3)
      have e : ∑ k ∈ range n.succ, (c - 3 * (((k + 1 : ℕ), n + 1 - (k + 1)).1 : R)) *
          (((k + 1 : ℕ), n + 1 - (k + 1)).2 : R) =
          ∑ k ∈ range n.succ, (c - 3 - 3 * ((k, n - k).1 : R)) * ((k, n - k).2 : R) :=
        Finset.sum_congr rfl fun k _ => by
          simp only [Nat.add_sub_add_right]; push_cast; ring
      rw [mul_add, e, this]; push_cast; ring
  rw [key]; ring

end sums

section fock
variable {K : Type*} [Field K]

/-- Creation operators: `y 0 = 0`, `y (k+1) = X k`. -/
noncomputable def y : ℕ → MvPolynomial ℕ K
  | 0 => 0
  | k + 1 => X k

/-- The derivation `y_k ↦ k y_{k+m}`. -/
noncomputable def E (m : ℕ) : Derivation K (MvPolynomial ℕ K) (MvPolynomial ℕ K) :=
  mkDerivation K fun i => ((i + 1 : ℕ) : MvPolynomial ℕ K) * y (i + 1 + m)

lemma E_y (m k : ℕ) : E m (y k : MvPolynomial ℕ K) = (k : MvPolynomial ℕ K) * y (k + m) := by
  cases k with
  | zero => simp [y]
  | succ k => simp [y, E, mkDerivation_X]

/-- The quadratic (Sugawara) polynomial `β y_m + γ ∑ y_i y_j`. -/
noncomputable def quad (β γ : K) (m : ℕ) : MvPolynomial ℕ K :=
  C β * y m + C γ * ∑ a ∈ antidiagonal m, y a.1 * y a.2

/-- The Virasoro creation operator `L_{-m}`. -/
noncomputable def Cr (β γ : K) (m : ℕ) (p : MvPolynomial ℕ K) : MvPolynomial ℕ K :=
  quad β γ m * p + E m p

/-- **The key identity.**
`∑_{m+n=l} (2l-3m) L_{-m} y_n |0⟩` contains no cubic term and equals a multiple of
`L_{-l}|0⟩` plus a multiple of `y_l |0⟩`; coefficients cleared of denominators. -/
lemma key_identity (β γ : K) (l : ℕ) :
    C (2 * γ) * ∑ a ∈ antidiagonal l,
        (2 * (l : MvPolynomial ℕ K) - 3 * (a.1 : MvPolynomial ℕ K)) * Cr β γ a.1 (y a.2) =
      C β * (l : MvPolynomial ℕ K) * Cr β γ l 1 + C (l * (γ * (l + 1) ^ 2 - β ^ 2)) * y l := by
  have h1 : ∀ a ∈ antidiagonal l,
      (2 * (l : MvPolynomial ℕ K) - 3 * (a.1 : MvPolynomial ℕ K)) * Cr β γ a.1 (y a.2) =
      C β * ((2 * (l : MvPolynomial ℕ K) - 3 * (a.1 : MvPolynomial ℕ K)) * (y a.1 * y a.2))
      + C γ * ((2 * (l : MvPolynomial ℕ K) - 3 * (a.1 : MvPolynomial ℕ K)) *
          ((∑ b ∈ antidiagonal a.1, y b.1 * y b.2) * y a.2))
      + (2 * (l : MvPolynomial ℕ K) - 3 * (a.1 : MvPolynomial ℕ K)) * (a.2 : MvPolynomial ℕ K) * y l := by
    intro a ha
    rw [Cr, E_y, show a.2 + a.1 = l by rw [add_comm]; exact mem_antidiagonal.1 ha, quad]
    ring
  rw [Finset.sum_congr rfl h1, Finset.sum_add_distrib, Finset.sum_add_distrib,
    ← Finset.mul_sum, ← Finset.mul_sum, cubic_zero, ← Finset.sum_mul]
  have q := quad_sum (R := MvPolynomial ℕ K) y l
  have li := lin_sum (R := MvPolynomial ℕ K) l
  have c1 : Cr β γ l 1 = quad β γ l := by simp [Cr]
  rw [c1, quad]
  simp only [map_mul, map_sub, map_pow, map_add, map_natCast, map_one, map_ofNat]
  linear_combination (C γ * C β) * q + (C γ * y l) * li

/-- The set generated from the vacuum `1` by linear combinations and the operators `L_{-m}`. -/
inductive Cyc (β γ : K) : MvPolynomial ℕ K → Prop
  | vac : Cyc β γ 1
  | add {p q} : Cyc β γ p → Cyc β γ q → Cyc β γ (p + q)
  | smul (c : K) {p} : Cyc β γ p → Cyc β γ (C c * p)
  | cr {m : ℕ} (hm : 1 ≤ m) {p} : Cyc β γ p → Cyc β γ (Cr β γ m p)

namespace Cyc
variable {β γ : K}

lemma zero : Cyc β γ 0 := by simpa using (vac (β := β) (γ := γ)).smul 0

lemma sum {ι : Type*} (s : Finset ι) (f : ι → MvPolynomial ℕ K) (h : ∀ i ∈ s, Cyc β γ (f i)) :
    Cyc β γ (∑ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using zero
  | insert a s ha ih =>
    rw [Finset.sum_insert ha]
    exact (h a (by simp)).add (ih fun i hi => h i (by simp [hi]))

lemma of_smul {c : K} (hc : c ≠ 0) {p : MvPolynomial ℕ K} (h : Cyc β γ (C c * p)) : Cyc β γ p := by
  have := h.smul c⁻¹
  rwa [← mul_assoc, ← C_mul, inv_mul_cancel₀ hc, C_1, one_mul] at this

variable [CharZero K]

/-- All one-particle states are generated. -/
lemma y_mem (hγ : γ ≠ 0) (hh : ∀ j : ℕ, β ^ 2 ≠ γ * (j:K) ^ 2) (l : ℕ) : Cyc β γ (y l) := by
  induction l using Nat.strong_induction_on with
  | _ l ih =>
  rcases Nat.eq_zero_or_pos l with rfl | hl
  · simpa [y] using zero
  have lne : (l:K) ≠ 0 := by exact_mod_cast hl.ne'
  -- isolate the term m = 0 of the key identity
  have key := key_identity β γ l
  have hmem : ((0, l) : ℕ × ℕ) ∈ antidiagonal l := by simp
  rw [← Finset.add_sum_erase _ _ hmem] at key
  have t0 : Cr β γ 0 (y l) = (l : MvPolynomial ℕ K) * y l := by
    rw [Cr, E_y]; simp [quad, y]
  rw [t0] at key
  have hsum : Cyc β γ (∑ a ∈ (antidiagonal l).erase (0, l),
      (2 * (l : MvPolynomial ℕ K) - 3 * (a.1 : MvPolynomial ℕ K)) * Cr β γ a.1 (y a.2)) := by
    refine sum (β := β) (γ := γ) ((antidiagonal l).erase (0, l))
      (fun a : ℕ × ℕ => (2 * (l : MvPolynomial ℕ K) - 3 * (a.1 : MvPolynomial ℕ K)) *
        Cr β γ a.1 (y a.2)) fun a ha => ?_
    obtain ⟨hne, ha⟩ := Finset.mem_erase.1 ha
    have hal := mem_antidiagonal.1 ha
    have h1 : 1 ≤ a.1 := by
      by_contra hc
      exact hne (Prod.ext (by simp; omega) (by simp; omega))
    have := (cr (β := β) (γ := γ) h1 (ih a.2 (by omega))).smul (2 * (l:K) - 3 * (a.1:K))
    simp only [map_sub, map_mul, map_natCast, map_ofNat] at this
    exact this
  have hvac : Cyc β γ (Cr β γ l 1) := cr hl vac
  have hcomb := (hsum.smul (2 * γ)).add (hvac.smul (-(β * l)))
  have e : C (2 * γ) * ∑ a ∈ (antidiagonal l).erase (0, l),
        (2 * (l : MvPolynomial ℕ K) - 3 * (a.1 : MvPolynomial ℕ K)) * Cr β γ a.1 (y a.2)
      + C (-(β * l)) * Cr β γ l 1 =
      C (l * (γ * ((l - 1 : ℕ) : K) ^ 2 - β ^ 2)) * y l := by
    rw [Nat.cast_sub hl]
    simp only [map_mul, map_sub, map_pow, map_add, map_natCast, map_one, map_ofNat, map_neg,
      Nat.cast_one] at key ⊢
    linear_combination key
  rw [e] at hcomb
  exact hcomb.of_smul (mul_ne_zero lne (sub_ne_zero.2 (hh (l - 1)).symm))

/-- The generated set is stable under all creation operators. -/
lemma mul_y (hγ : γ ≠ 0) (hh : ∀ j : ℕ, β ^ 2 ≠ γ * (j:K) ^ 2) {p : MvPolynomial ℕ K}
    (hp : Cyc β γ p) : ∀ k, Cyc β γ (y k * p) := by
  induction hp with
  | vac => intro k; simpa using y_mem hγ hh k
  | add _ _ h1 h2 => intro k; rw [mul_add]; exact (h1 k).add (h2 k)
  | smul c _ h => intro k; rw [mul_left_comm]; exact (h k).smul c
  | @cr m hm p _ h =>
    intro k
    have e : y k * Cr β γ m p =
        Cr β γ m (y k * p) + C (-(k:K)) * (y (k + m) * p) := by
      simp only [Cr, Derivation.leibniz, E_y, smul_eq_mul, map_neg, map_natCast]; ring
    rw [e]; exact (cr hm (h k)).add ((h (k + m)).smul _)

/-- **Cyclicity of the vacuum**: if `4h = β²/γ` is not the square of an integer, the
`L_{-m}`, `m ≥ 1`, generate the whole Fock space from the vacuum. -/
theorem cyclic_top (hγ : γ ≠ 0) (hh : ∀ j : ℕ, β ^ 2 ≠ γ * (j:K) ^ 2) (p : MvPolynomial ℕ K) :
    Cyc β γ p := by
  induction p using MvPolynomial.induction_on with
  | C a => simpa using (vac (β := β) (γ := γ)).smul a
  | add p q hp hq => exact hp.add hq
  | mul_X p i hp => rw [mul_comm]; exact hp.mul_y hγ hh (i + 1)

end Cyc
end fock
end Schmid

