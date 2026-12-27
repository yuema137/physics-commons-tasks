import Mathlib.Analysis.SpecialFunctions.Pow.NNReal
import Mathlib.Tactic

/-!
# Summation by parts (R3)

The paper's (3.1), `∑ q_k f(s_k) = f(a) Q + ∫ f' U`, enters only through the bound it gives.
Here that bound is proved for Lipschitz `f` by induction on the number of points: no derivative and
no integral is needed.
-/

namespace Schmid.Kernel

open Finset

variable {ι ι' : Type*}

/-- `∑∑ (min(s,s') - a) q q' = ∫_a U²`. -/
noncomputable def form (S : Finset ι) (s q : ι → ℝ) (a : ℝ) : ℝ :=
  ∑ k ∈ S, ∑ l ∈ S, (min (s k) (s l) - a) * (q k * q l)

lemma abel_aux [DecidableEq ι] (s q : ι → ℝ) (f : ℝ → ℝ) {ℓ : ℝ} (_hℓ : 0 ≤ ℓ) :
    ∀ (n : ℕ) (S : Finset ι) (a a' : ℝ), S.card = n → a ≤ a' →
      (∀ k ∈ S, a ≤ s k ∧ s k ≤ a') →
      (∀ x y, a ≤ x → x ≤ a' → a ≤ y → y ≤ a' → |f x - f y| ≤ ℓ * |x - y|) →
      0 ≤ form S s q a ∧
      (∑ k ∈ S, q k * (f (s k) - f a)) ^ 2 ≤ ℓ ^ 2 * (a' - a) * form S s q a := by
  intro n
  induction n with
  | zero =>
    intro S a a' hS _ _ _
    rw [Finset.card_eq_zero.1 hS]; simp [form]
  | succ n ih =>
    intro S a a' hS haa hs hf
    obtain ⟨k0, hk0, hmin⟩ := Finset.exists_min_image S s (Finset.card_pos.1 (by omega))
    obtain ⟨m, hm⟩ : ∃ m, m = s k0 := ⟨_, rfl⟩
    have ham : a ≤ m := hm ▸ (hs k0 hk0).1
    have hma : m ≤ a' := hm ▸ (hs k0 hk0).2
    obtain ⟨Y0, B2⟩ := ih (S.erase k0) m a' (by rw [Finset.card_erase_of_mem hk0, hS]; rfl) hma
      (fun k hk => ⟨hm ▸ hmin k (Finset.mem_of_mem_erase hk), (hs k (Finset.mem_of_mem_erase hk)).2⟩)
      (fun x y h1 h2 h3 h4 => hf x y (ham.trans h1) h2 (ham.trans h3) h4)
    obtain ⟨Q, hQ⟩ : ∃ Q, Q = ∑ k ∈ S, q k := ⟨_, rfl⟩
    have eY : form S s q m = form (S.erase k0) s q m := by
      unfold form
      rw [← Finset.sum_erase_add _ _ hk0]
      have z1 : ∑ l ∈ S, (min (s k0) (s l) - m) * (q k0 * q l) = 0 :=
        Finset.sum_eq_zero fun l hl => by rw [min_eq_left (hmin l hl), hm]; ring
      rw [z1, add_zero]
      refine Finset.sum_congr rfl fun k hk => ?_
      rw [← Finset.sum_erase_add _ _ hk0, min_eq_right (hmin k (Finset.mem_of_mem_erase hk)), hm]
      ring
    have eB : ∑ k ∈ S, q k * (f (s k) - f m) = ∑ k ∈ S.erase k0, q k * (f (s k) - f m) := by
      rw [← Finset.sum_erase_add _ _ hk0, hm]; ring
    have eX : form S s q a = Q ^ 2 * (m - a) + form S s q m := by
      unfold form
      rw [hQ, pow_two, Finset.sum_mul_sum, Finset.sum_mul, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [Finset.sum_mul, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun l _ => by ring
    have eA : ∑ k ∈ S, q k * (f (s k) - f a) =
        Q * (f m - f a) + ∑ k ∈ S, q k * (f (s k) - f m) := by
      rw [hQ, Finset.sum_mul, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun l _ => by ring
    rw [eY] at eX; rw [eB] at eA
    rw [eX, eA]
    generalize form (S.erase k0) s q m = Y at *
    generalize ∑ k ∈ S.erase k0, q k * (f (s k) - f m) = B at *
    have hA0 : |f m - f a| ≤ ℓ * (m - a) := by
      have := hf m a ham hma le_rfl haa
      rwa [abs_of_nonneg (by linarith : 0 ≤ m - a)] at this
    have hA : (Q * (f m - f a)) ^ 2 ≤ ℓ ^ 2 * (m - a) * (Q ^ 2 * (m - a)) := by
      have : (f m - f a) ^ 2 ≤ (ℓ * (m - a)) ^ 2 := sq_le_sq' (by linarith [abs_le.1 hA0]) (abs_le.1 hA0).2
      nlinarith [mul_le_mul_of_nonneg_left this (sq_nonneg Q)]
    generalize Q * (f m - f a) = A at *
    have hX0 : 0 ≤ Q ^ 2 * (m - a) := mul_nonneg (sq_nonneg _) (by linarith)
    generalize Q ^ 2 * (m - a) = X at *
    have hd : 0 ≤ m - a := by linarith
    have hl : 0 ≤ a' - m := by linarith
    refine ⟨by linarith, ?_⟩
    have e : a' - a = (m - a) + (a' - m) := by ring
    rw [e]
    generalize m - a = δ at *
    generalize a' - m = lam at *
    have hAB : 2 * (A * B) ≤ ℓ ^ 2 * (δ * Y + lam * X) := by
      apply le_of_sq_le_sq _ (by positivity)
      have h1 : A ^ 2 * B ^ 2 ≤ (ℓ ^ 2 * δ * X) * (ℓ ^ 2 * lam * Y) :=
        mul_le_mul hA B2 (sq_nonneg _) (by positivity)
      nlinarith [mul_nonneg (sq_nonneg (ℓ ^ 2)) (sq_nonneg (δ * Y - lam * X))]
    nlinarith
  where
  le_of_sq_le_sq {x y : ℝ} (h : x ^ 2 ≤ y ^ 2) (hy : 0 ≤ y) : x ≤ y := abs_le_of_sq_le_sq' h hy |>.2

lemma form_nonneg [DecidableEq ι] (S : Finset ι) (s q : ι → ℝ) {a : ℝ} (hs : ∀ k ∈ S, a ≤ s k) :
    0 ≤ form S s q a := by
  obtain ⟨a', h1, h2⟩ : ∃ a', a ≤ a' ∧ ∀ k ∈ S, s k ≤ a' := by
    refine ⟨a + ∑ k ∈ S, |s k - a|, by linarith [Finset.sum_nonneg fun k (_ : k ∈ S) => abs_nonneg (s k - a)], fun k hk => ?_⟩
    have := Finset.single_le_sum (f := fun k => |s k - a|) (fun k _ => abs_nonneg _) hk
    have h3 := le_abs_self (s k - a)
    linarith
  exact (abel_aux s q (fun _ => 0) (ℓ := 0) le_rfl _ S a a' rfl h1 (fun k hk => ⟨hs k hk, h2 k hk⟩)
    (by simp)).1

/-- One variable: `|∑ q f(s)| ≤ |f(a)| |Q| + ℓ (∫U²)^{1/2}` on an interval of length at most 1. -/
lemma abel_one [DecidableEq ι] (S : Finset ι) (s q : ι → ℝ) (f : ℝ → ℝ) {ℓ α a a' : ℝ} (hℓ : 0 ≤ ℓ)
    (haa : a ≤ a') (h1 : a' - a ≤ 1) (hs : ∀ k ∈ S, a ≤ s k ∧ s k ≤ a') (h0 : |f a| ≤ α)
    (hf : ∀ x y, a ≤ x → x ≤ a' → a ≤ y → y ≤ a' → |f x - f y| ≤ ℓ * |x - y|) :
    |∑ k ∈ S, q k * f (s k)| ≤ α * |∑ k ∈ S, q k| + ℓ * √(form S s q a) := by
  obtain ⟨F0, h2⟩ := abel_aux s q f hℓ _ S a a' rfl haa hs hf
  have e : ∑ k ∈ S, q k * f (s k) = f a * ∑ k ∈ S, q k + ∑ k ∈ S, q k * (f (s k) - f a) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun k _ => by ring
  have h3 : |∑ k ∈ S, q k * (f (s k) - f a)| ≤ ℓ * √(form S s q a) := by
    apply abs_le_of_sq_le_sq _ (by positivity)
    rw [mul_pow, Real.sq_sqrt F0]
    refine h2.trans ?_
    have : ℓ ^ 2 * (a' - a) ≤ ℓ ^ 2 := by nlinarith [sq_nonneg ℓ]
    exact mul_le_mul_of_nonneg_right this F0
  rw [e]
  refine (abs_add_le _ _).trans (add_le_add ?_ h3)
  rw [abs_mul]; exact mul_le_mul_of_nonneg_right h0 (abs_nonneg _)

/-- `|q|_*² = ∑∑ (1 + min(s,s')) q q'`. -/
noncomputable def noise (S : Finset ι) (s q : ι → ℝ) : ℝ :=
  ∑ k ∈ S, ∑ l ∈ S, (1 + min (s k) (s l)) * (q k * q l)

lemma noise_eq (S : Finset ι) (s q : ι → ℝ) (a : ℝ) :
    noise S s q = (1 + a) * (∑ k ∈ S, q k) ^ 2 + form S s q a := by
  unfold noise form
  rw [pow_two, Finset.sum_mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun l _ => by ring

lemma sq_add_form_le (S : Finset ι) (s q : ι → ℝ) {a : ℝ} (ha : 0 ≤ a) :
    (∑ k ∈ S, q k) ^ 2 + form S s q a ≤ noise S s q := by
  rw [noise_eq S s q a]; nlinarith [mul_nonneg ha (sq_nonneg (∑ k ∈ S, q k))]

lemma noise_nonneg [DecidableEq ι] (S : Finset ι) (s q : ι → ℝ) (hs : ∀ k ∈ S, 0 ≤ s k) :
    0 ≤ noise S s q := by
  have := sq_add_form_le S s q le_rfl
  nlinarith [form_nonneg S s q hs, sq_nonneg (∑ k ∈ S, q k)]

/-- **Two variables.** A kernel with second difference at most `A` costs `A` times the noises. -/
theorem abel_two [DecidableEq ι] [DecidableEq ι'] (S : Finset ι) (S' : Finset ι') (s q : ι → ℝ)
    (s' q' : ι' → ℝ) (R : ℝ → ℝ → ℝ) {A a a' : ℝ} (hA : 0 ≤ A) (h0a : 0 ≤ a) (haa : a ≤ a')
    (h1 : a' - a ≤ 1) (hs : ∀ k ∈ S, a ≤ s k ∧ s k ≤ a') (hs' : ∀ k ∈ S', a ≤ s' k ∧ s' k ≤ a')
    (R0 : |R a a| ≤ A)
    (R1 : ∀ x y, a ≤ x → x ≤ a' → a ≤ y → y ≤ a' → |R x a - R y a| ≤ A * |x - y|)
    (R2 : ∀ x y, a ≤ x → x ≤ a' → a ≤ y → y ≤ a' → |R a x - R a y| ≤ A * |x - y|)
    (R3 : ∀ x y z w, a ≤ x → x ≤ a' → a ≤ y → y ≤ a' → a ≤ z → z ≤ a' → a ≤ w → w ≤ a' →
      |(R x z - R y z) - (R x w - R y w)| ≤ A * |x - y| * |z - w|) :
    |∑ k ∈ S, ∑ l ∈ S', q k * q' l * R (s k) (s' l)| ≤ A * (noise S s q + noise S' s' q') := by
  obtain ⟨P', hP'⟩ : ∃ P, P = |∑ k ∈ S', q' k| + √(form S' s' q' a) := ⟨_, rfl⟩
  have hP0 : 0 ≤ P' := by rw [hP']; positivity
  have e : ∑ k ∈ S, ∑ l ∈ S', q k * q' l * R (s k) (s' l) =
      ∑ k ∈ S, q k * (fun x => ∑ l ∈ S', q' l * R x (s' l)) (s k) := by
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun l _ => by ring
  have F0 : |(fun x => ∑ l ∈ S', q' l * R x (s' l)) a| ≤ A * P' := by
    have := abel_one S' s' q' (R a) hA haa h1 hs' R0 R2
    simp only; rw [hP', mul_add]; exact this
  have F1 : ∀ x y, a ≤ x → x ≤ a' → a ≤ y → y ≤ a' →
      |(fun x => ∑ l ∈ S', q' l * R x (s' l)) x - (fun x => ∑ l ∈ S', q' l * R x (s' l)) y|
        ≤ (A * P') * |x - y| := by
    intro x y hx hx' hy hy'
    have := abel_one S' s' q' (fun z => R x z - R y z) (mul_nonneg hA (abs_nonneg (x - y))) haa h1 hs'
      (R1 x y hx hx' hy hy') (fun z w hz hz' hw hw' => R3 x y z w hx hx' hy hy' hz hz' hw hw')
    simp only
    rw [← Finset.sum_sub_distrib]
    calc _ = |∑ k ∈ S', q' k * (R x (s' k) - R y (s' k))| := by
          congr 1; exact Finset.sum_congr rfl fun k _ => by ring
      _ ≤ _ := this
      _ = _ := by rw [hP']; ring
  have h := abel_one S s q (fun x => ∑ l ∈ S', q' l * R x (s' l)) (mul_nonneg hA hP0) haa h1 hs F0 F1
  rw [e]
  refine h.trans ?_
  have n1 := sq_add_form_le S s q h0a
  have n2 := sq_add_form_le S' s' q' h0a
  have f1 := Real.sq_sqrt (form_nonneg S s q fun k hk => (hs k hk).1)
  have f2 := Real.sq_sqrt (form_nonneg S' s' q' fun k hk => (hs' k hk).1)
  rw [← sq_abs] at n1 n2
  rw [hP']
  generalize |∑ k ∈ S, q k| = Q at *
  generalize |∑ k ∈ S', q' k| = Q' at *
  generalize √(form S s q a) = W at *
  generalize √(form S' s' q' a) = W' at *
  have : A * (Q' + W') * Q + A * (Q' + W') * W = A * ((Q' + W') * (Q + W)) := by ring
  rw [this]
  apply mul_le_mul_of_nonneg_left _ hA
  nlinarith [sq_nonneg (Q + W - Q' - W'), sq_nonneg (Q - W), sq_nonneg (Q' - W')]

end Schmid.Kernel
