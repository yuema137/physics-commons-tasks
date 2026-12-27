import Schmid.Ginibre

/-!
# Lemma 3.3 (i): one renormalisation step

`B` : inner sites of a cell, `G` : covariance of the noise (symmetric, `≥ 0`, equal row sums,
diagonal `≤ γ`), `h` : site function.  `blockF m` is the `m`-th Fourier coefficient of
`X ↦ E ∏_{y ∈ B} h(X + Z_y)`.
`one_step` : `F_m² ≤ (2 b₀² e^γ + b₀^{-2} e^{A+γ}) F_{m-1} F_{m+1}` for `m ≥ 1`.
(The paper has `3 b₀²` in place of `2 b₀²`; the proof below is the same with cases 1 and 2 merged.)
-/

namespace Schmid
open Finset

variable {B : Type*} [Fintype B] [DecidableEq B]

/-- Add the charge `s` at the site `x`. -/
def bump (q : B → ℤ) (x : B) (s : ℤ) : B → ℤ := q + Pi.single x s

/-- `(G q)_x` -/
def app (G : B → B → ℝ) (u : B → ℝ) (x : B) : ℝ := ∑ y, G x y * u y

/-- weight of a charge configuration in the cell -/
noncomputable def blockW (G : B → B → ℝ) (h : ℤ → ℝ) (q : B → ℤ) : ℝ :=
  (∏ x, h (q x)) * Real.exp (-(∑ x, (q x : ℝ) * app G (fun y => q y) x) / 2)

/-- weight restricted to total charge `m` -/
noncomputable def blockWm (G : B → B → ℝ) (h : ℤ → ℝ) (m : ℤ) (q : B → ℤ) : ℝ :=
  if ∑ x, q x = m then blockW G h q else 0

noncomputable def blockF (G : B → B → ℝ) (h : ℤ → ℝ) (m : ℤ) : ℝ := ∑' q, blockWm G h m q

section
variable {G : B → B → ℝ} {h : ℤ → ℝ}

omit [DecidableEq B] in
lemma blockW_pos (hp : ∀ m, 0 < h m) (q : B → ℤ) : 0 < blockW G h q :=
  mul_pos (Finset.prod_pos fun _ _ => hp _) (Real.exp_pos _)

omit [DecidableEq B] in
lemma blockWm_nonneg (hp : ∀ m, 0 < h m) (m : ℤ) (q : B → ℤ) : 0 ≤ blockWm G h m q := by
  unfold blockWm; split_ifs
  · exact (blockW_pos hp q).le
  · exact le_rfl

/-- Self-energy after adding `s = ±1` at `x`. -/
lemma energy_shift (sG : ∀ x y, G x y = G y x) (q : B → ℤ) (x : B) (s : ℤ) (hs : s * s = 1) :
    ∑ y, ((bump q x s) y : ℝ) * app G (fun z => (bump q x s) z) y =
      ∑ y, (q y : ℝ) * app G (fun z => q z) y + 2 * s * app G (fun z => q z) x + G x x := by
  have e : ∀ y, (((bump q x s) y : ℤ) : ℝ) = q y + (if y = x then (s:ℝ) else 0) := fun y => by
    by_cases h : y = x
    · subst h; simp [bump]
    · simp [bump, h]
  have a : ∀ y, app G (fun z => (((bump q x s) z : ℤ) : ℝ)) y =
      app G (fun z => (q z : ℝ)) y + G y x * s := fun y => by
    simp only [app, e, mul_add, Finset.sum_add_distrib, mul_ite, mul_zero, Finset.sum_ite_eq',
      Finset.mem_univ, ite_true]
  have hs' : (s:ℝ) * s = 1 := by exact_mod_cast hs
  rw [Finset.sum_congr rfl fun y _ => by rw [a y, e y]]
  simp only [add_mul, mul_add, ite_mul, zero_mul, Finset.sum_add_distrib, Finset.sum_ite_eq',
    Finset.mem_univ, ite_true]
  have : ∑ y, (q y : ℝ) * (G y x * s) = s * app G (fun z => (q z : ℝ)) x := by
    rw [app, Finset.mul_sum]
    exact Finset.sum_congr rfl fun y _ => by rw [sG y x]; ring
  rw [this]; linear_combination (G x x) * hs'

lemma prod_shift (q : B → ℤ) (x : B) (s : ℤ) :
    (∏ y, h ((bump q x s) y)) * h (q x) = (∏ y, h (q y)) * h (q x + s) := by
  rw [← Finset.mul_prod_erase univ (fun y => h ((bump q x s) y)) (mem_univ x),
    ← Finset.mul_prod_erase univ (fun y => h (q y)) (mem_univ x)]
  have : ∏ y ∈ univ.erase x, h ((bump q x s) y) = ∏ y ∈ univ.erase x, h (q y) :=
    Finset.prod_congr rfl fun y hy => by simp [bump, Finset.ne_of_mem_erase hy]
  rw [this]; simp [bump]; ring

/-- Moving one unit of charge from `q` at `x` to `q'` at `y`. -/
lemma move {γ C : ℝ} (hp : ∀ m, 0 < h m) (sG : ∀ x y, G x y = G y x) (hγ : ∀ x, G x x ≤ γ)
    (hC : 0 ≤ C) (q q' : B → ℤ) (x y : B)
    (hh : h (q x) * h (q' y) ≤ C * (h (q x - 1) * h (q' y + 1)))
    (hG : app G (fun z => q' z) y ≤ app G (fun z => q z) x) :
    blockW G h q * blockW G h q' ≤
      C * Real.exp γ * (blockW G h (bump q x (-1)) * blockW G h (bump q' y 1)) := by
  have p1 := prod_shift (h := h) q x (-1)
  have p2 := prod_shift (h := h) q' y 1
  have e1 := energy_shift sG q x (-1) (by norm_num)
  have e2 := energy_shift sG q' y 1 (by norm_num)
  unfold blockW
  rw [e1, e2]
  set P := ∏ z, h (q z)
  set P' := ∏ z, h (q' z)
  set R := ∏ z, h ((bump q x (-1)) z)
  set R' := ∏ z, h ((bump q' y 1) z)
  set U := ∑ y, (q y : ℝ) * app G (fun z => q z) y
  set U' := ∑ y, (q' y : ℝ) * app G (fun z => q' z) y
  have hP : 0 < P := Finset.prod_pos fun _ _ => hp _
  have hP' : 0 < P' := Finset.prod_pos fun _ _ => hp _
  have hR : 0 < R := Finset.prod_pos fun _ _ => hp _
  have hR' : 0 < R' := Finset.prod_pos fun _ _ => hp _
  have hPR : P * P' ≤ C * (R * R') := by
    have a := hp (q x); have b := hp (q' y)
    have : (P * P') * (h (q x) * h (q' y)) ≤ (C * (R * R')) * (h (q x) * h (q' y)) := by
      calc (P * P') * (h (q x) * h (q' y)) ≤ (P * P') * (C * (h (q x - 1) * h (q' y + 1))) :=
            mul_le_mul_of_nonneg_left hh (by positivity)
        _ = C * ((P * h (q x + -1)) * (P' * h (q' y + 1))) := by rw [← sub_eq_add_neg]; ring
        _ = _ := by rw [← p1, ← p2]; ring
    exact le_of_mul_le_mul_right this (by positivity)
  have hE : Real.exp (-U / 2) * Real.exp (-U' / 2) ≤ Real.exp γ *
      (Real.exp (-(U + 2 * ((-1 : ℤ) : ℝ) * app G (fun z => q z) x + G x x) / 2) *
        Real.exp (-(U' + 2 * ((1 : ℤ) : ℝ) * app G (fun z => q' z) y + G y y) / 2)) := by
    rw [← Real.exp_add, ← Real.exp_add, ← Real.exp_add, Real.exp_le_exp]
    have := hγ x; have := hγ y; push_cast; linarith
  calc P * Real.exp (-U / 2) * (P' * Real.exp (-U' / 2))
      = (P * P') * (Real.exp (-U / 2) * Real.exp (-U' / 2)) := by ring
    _ ≤ (C * (R * R')) * _ := mul_le_mul hPR hE (by positivity) (by positivity)
    _ = _ := by ring

end

lemma hasSum_mul_nonneg {ι κ : Type*} {f : ι → ℝ} {g : κ → ℝ} {a b : ℝ} (hf : HasSum f a)
    (hg : HasSum g b) (f0 : ∀ i, 0 ≤ f i) (g0 : ∀ i, 0 ≤ g i) :
    HasSum (fun p : ι × κ => f p.1 * g p.2) (a * b) :=
  hf.mul hg (hf.summable.mul_of_nonneg hg.summable f0 g0)

omit [DecidableEq B] in
/-- Case 2: a nonconstant configuration has two sites with `q_x > q_y`, `(Gq)_x ≥ (Gq)_y`. -/
lemma exists_move_same {G : B → B → ℝ} {s : ℝ}
    (pG : ∀ u : B → ℝ, 0 ≤ ∑ x, u x * app G u x) (sG : ∀ x y, G x y = G y x)
    (row : ∀ x, ∑ y, G x y = s) (q : B → ℤ) (hc : ¬ ∃ ν : ℤ, q = fun _ => ν) :
    ∃ x y, q y + 1 ≤ q x ∧ app G (fun z => q z) y ≤ app G (fun z => q z) x := by
  by_contra hcon
  push Not at hcon
  have hne : ∃ x y, q x ≠ q y := by
    by_contra hall; push Not at hall
    rcases isEmpty_or_nonempty B with hB | hB
    · exact hc ⟨0, funext fun x => (hB.false x).elim⟩
    · exact hc ⟨q (Classical.arbitrary B), funext fun x => hall _ _⟩
  obtain ⟨x₀, y₀, hne⟩ := hne
  have β0 : (0:ℝ) < (Fintype.card B : ℝ) := by exact_mod_cast Fintype.card_pos_iff.2 ⟨x₀⟩
  set β := (Fintype.card B : ℝ) with hβ
  obtain ⟨a, ha⟩ : ∃ a : B → ℝ, a = app G fun z => (q z : ℝ) := ⟨_, rfl⟩
  rw [← ha] at hcon
  have le0 : ∀ x y, ((q x : ℝ) - q y) * (a x - a y) ≤ 0 := fun x y => by
    rcases lt_trichotomy (q x) (q y) with h | h | h
    · have := hcon y x h
      have h' : (q x : ℝ) < q y := by exact_mod_cast h
      nlinarith
    · rw [h]; simp
    · have := hcon x y h
      have h' : (q y : ℝ) < q x := by exact_mod_cast h
      nlinarith
  have lt0 : ((q x₀ : ℝ) - q y₀) * (a x₀ - a y₀) < 0 := by
    rcases lt_or_gt_of_ne hne with h | h
    · have := hcon y₀ x₀ h
      have h' : (q x₀ : ℝ) < q y₀ := by exact_mod_cast h
      nlinarith
    · have := hcon x₀ y₀ h
      have h' : (q y₀ : ℝ) < q x₀ := by exact_mod_cast h
      nlinarith
  have dbl : ∑ x, ∑ y, ((q x : ℝ) - q y) * (a x - a y) < 0 :=
    Finset.sum_neg' (fun x _ => Finset.sum_nonpos fun y _ => le0 x y)
      ⟨x₀, mem_univ _, Finset.sum_neg' (fun y _ => le0 x₀ y) ⟨y₀, mem_univ _, lt0⟩⟩
  have e1 : ∑ x, ∑ y, ((q x : ℝ) - q y) * (a x - a y) =
      2 * (β * ∑ x, (q x : ℝ) * a x - (∑ x, (q x : ℝ)) * ∑ x, a x) := by
    have t : ∀ x, ∑ y, ((q x : ℝ) - q y) * (a x - a y) =
        β * ((q x : ℝ) * a x) - (q x : ℝ) * ∑ y, a y - (∑ y, (q y : ℝ)) * a x
          + ∑ y, (q y : ℝ) * a y := fun x => by
      rw [Finset.mul_sum, Finset.sum_mul, hβ, ← nsmul_eq_mul, ← Finset.card_univ,
        ← Finset.sum_const, ← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib,
        ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun y _ => by ring
    rw [Finset.sum_congr rfl fun x _ => t x, Finset.sum_add_distrib, Finset.sum_sub_distrib,
      Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul, ← Finset.mul_sum,
      Finset.sum_const, Finset.card_univ, nsmul_eq_mul, ← hβ]
    ring
  have e2 : ∑ x, a x = s * ∑ x, (q x : ℝ) := by
    simp only [ha, app]; rw [Finset.sum_comm, Finset.mul_sum]
    refine Finset.sum_congr rfl fun y _ => ?_
    rw [← Finset.sum_mul, ← row y]
    congr 1; exact Finset.sum_congr rfl fun x _ => sG _ _
  obtain ⟨μ, hμ⟩ : ∃ μ : ℝ, β * μ = ∑ y, (q y : ℝ) :=
    ⟨(∑ y, (q y : ℝ)) / β, mul_div_cancel₀ _ β0.ne'⟩
  have pos := pG fun x => (q x : ℝ) - μ
  have e3 : ∀ x, app G (fun x => (q x : ℝ) - μ) x = a x - s * μ := fun x => by
    simp only [app, ha]
    rw [← row x, Finset.sum_mul, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun y _ => by ring
  have e4 : ∑ x, ((q x : ℝ) - μ) * app G (fun x => (q x : ℝ) - μ) x =
      ∑ x, (q x : ℝ) * a x - s * μ * ∑ x, (q x : ℝ) - μ * ∑ x, a x + β * (s * μ * μ) := by
    rw [Finset.mul_sum, Finset.mul_sum, hβ, ← nsmul_eq_mul, ← Finset.card_univ,
      ← Finset.sum_const, ← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib,
      ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun x _ => by rw [e3]; ring
  rw [e4, e2, ← hμ] at pos
  rw [e1, e2, ← hμ] at dbl
  have := mul_nonneg β0.le pos
  nlinarith

omit [DecidableEq B] in
/-- Case 1: different configurations. -/
lemma exists_move_diff {G : B → B → ℝ}
    (pG : ∀ u : B → ℝ, 0 ≤ ∑ x, u x * app G u x) (q q' : B → ℤ) (hqq : q ≠ q') :
    (∃ x, q' x + 1 ≤ q x ∧ app G (fun z => q' z) x ≤ app G (fun z => q z) x) ∨
    (∃ x, q x + 1 ≤ q' x ∧ app G (fun z => q z) x ≤ app G (fun z => q' z) x) := by
  obtain ⟨u, hu⟩ : ∃ u : B → ℝ, u = fun x => (q x : ℝ) - q' x := ⟨_, rfl⟩
  have ux : ∀ x, u x = (q x : ℝ) - q' x := fun x => by rw [hu]
  have au : ∀ x, app G u x = app G (fun z => q z) x - app G (fun z => q' z) x := fun x => by
    simp only [app, ux, mul_sub, Finset.sum_sub_distrib]
  obtain ⟨x, hx1, hx2⟩ : ∃ x, u x ≠ 0 ∧ 0 ≤ u x * app G u x := by
    by_contra hcon; push Not at hcon
    obtain ⟨x₀, hx₀⟩ : ∃ x, q x ≠ q' x := by
      by_contra hall; push Not at hall; exact hqq (funext hall)
    have hux : u x₀ ≠ 0 := by rw [ux]; exact sub_ne_zero.2 (by exact_mod_cast hx₀)
    have : ∑ x, u x * app G u x < 0 := by
      refine Finset.sum_neg' (fun x _ => ?_) ⟨x₀, mem_univ _, hcon x₀ hux⟩
      by_cases h : u x = 0
      · simp [h]
      · exact (hcon x h).le
    exact absurd (pG u) (not_le.2 this)
  rcases lt_or_gt_of_ne hx1 with h | h
  · refine Or.inr ⟨x, ?_, ?_⟩
    · rw [ux] at h
      have : (q x : ℝ) < q' x := by linarith
      exact_mod_cast this
    · have h2 : app G u x ≤ 0 := by by_contra hh; push Not at hh; nlinarith
      rw [au] at h2; linarith
  · refine Or.inl ⟨x, ?_, ?_⟩
    · rw [ux] at h
      have : (q' x : ℝ) < q x := by linarith
      exact_mod_cast this
    · have h2 : 0 ≤ app G u x := by by_contra hh; push Not at hh; nlinarith
      rw [au] at h2; linarith

section step
variable (G : B → B → ℝ) (h : ℤ → ℝ) (m : ℤ)

/-- One image of the pair `(q,q')`. -/
noncomputable def img (x y : B) (q q' : B → ℤ) : ℝ :=
  blockWm G h (m - 1) (bump q x (-1)) * blockWm G h (m + 1) (bump q' y 1)

/-- Sum over all images. -/
noncomputable def imgs (p : (B → ℤ) × (B → ℤ)) : ℝ :=
  ∑ x : B, ∑ y : B, (img G h m x y p.1 p.2 + img G h m x y p.2 p.1)

open Classical in
/-- Square of the weight of a constant configuration. -/
noncomputable def exq (q : B → ℤ) : ℝ :=
  if ∃ ν : ℤ, q = fun _ => ν then blockWm G h m q ^ 2 else 0

variable {G h m}

lemma img_nonneg (hp : ∀ m, 0 < h m) (x y : B) (q q' : B → ℤ) : 0 ≤ img G h m x y q q' :=
  mul_nonneg (blockWm_nonneg hp _ _) (blockWm_nonneg hp _ _)

lemma imgs_nonneg (hp : ∀ m, 0 < h m) (p) : 0 ≤ imgs G h m p :=
  Finset.sum_nonneg fun x _ => Finset.sum_nonneg fun y _ =>
    add_nonneg (img_nonneg hp x y _ _) (img_nonneg hp x y _ _)

lemma img_le_imgs (hp : ∀ m, 0 < h m) (x y : B) (p) :
    img G h m x y p.1 p.2 + img G h m x y p.2 p.1 ≤ imgs G h m p := by
  have t0 : ∀ x y, 0 ≤ img G h m x y p.1 p.2 + img G h m x y p.2 p.1 := fun x y =>
    add_nonneg (img_nonneg hp x y _ _) (img_nonneg hp x y _ _)
  exact (Finset.single_le_sum (f := fun y => img G h m x y p.1 p.2 + img G h m x y p.2 p.1)
      (fun y _ => t0 x y) (mem_univ y)).trans
    (Finset.single_le_sum
      (f := fun x => ∑ y, (img G h m x y p.1 p.2 + img G h m x y p.2 p.1))
      (fun x _ => Finset.sum_nonneg fun y _ => t0 x y) (mem_univ x))

omit [DecidableEq B] in
lemma exq_nonneg (q : B → ℤ) : 0 ≤ exq G h m q := by
  unfold exq; split_ifs <;> positivity

omit [DecidableEq B] in
lemma blockWm_of {q : B → ℤ} (hq : ∑ x, q x = m) : blockWm G h m q = blockW G h q := by
  simp [blockWm, hq]

lemma charge_bump (q : B → ℤ) (x : B) (t : ℤ) : ∑ y, bump q x t y = ∑ y, q y + t := by
  simp [bump, Finset.sum_add_distrib]

/-- `move` for the restricted weights. -/
lemma move_m {γ C : ℝ} (hp : ∀ m, 0 < h m) (sG : ∀ x y, G x y = G y x) (hγ : ∀ x, G x x ≤ γ)
    (hC : 0 ≤ C) {q q' : B → ℤ} {x y : B} (c1 : ∑ x, q x = m) (c2 : ∑ x, q' x = m)
    (hh : h (q x) * h (q' y) ≤ C * (h (q x - 1) * h (q' y + 1)))
    (hG : app G (fun z => q' z) y ≤ app G (fun z => q z) x) :
    blockWm G h m q * blockWm G h m q' ≤ C * Real.exp γ * img G h m x y q q' := by
  have e1 : ∑ z, bump q x (-1) z = m - 1 := by rw [charge_bump, c1]; ring
  have e2 : ∑ z, bump q' y 1 z = m + 1 := by rw [charge_bump, c2]
  rw [img, blockWm_of c1, blockWm_of c2, blockWm_of e1, blockWm_of e2]
  exact move hp sG hγ hC q q' x y hh hG

/-- The pointwise bound for pairs of configurations of charge `m`. -/
lemma pair_bound {γ s : ℝ} (hp : ∀ m, 0 < h m)
    (conc : ∀ k k' : ℤ, k' + 1 ≤ k → h k * h k' ≤ h (k - 1) * h (k' + 1))
    (sG : ∀ x y, G x y = G y x) (hγ : ∀ x, G x x ≤ γ)
    (pG : ∀ u : B → ℝ, 0 ≤ ∑ x, u x * app G u x) (row : ∀ x, ∑ y, G x y = s) (q q' : B → ℤ) :
    blockWm G h m q * blockWm G h m q' ≤
      Real.exp γ * imgs G h m (q, q') + (if q = q' then exq G h m q else 0) := by
  have ex0 : 0 ≤ if q = q' then exq G h m q else 0 := by
    split_ifs
    · exact exq_nonneg q
    · exact le_rfl
  have hR0 := mul_nonneg (Real.exp_pos γ).le (imgs_nonneg (G := G) (m := m) hp (q, q'))
  by_cases c1 : ∑ x, q x = m
  swap
  · rw [show blockWm G h m q = 0 by simp [blockWm, c1], zero_mul]; exact add_nonneg hR0 ex0
  by_cases c2 : ∑ x, q' x = m
  swap
  · rw [show blockWm G h m q' = 0 by simp [blockWm, c2], mul_zero]; exact add_nonneg hR0 ex0
  have fwd : ∀ x y, h (q x) * h (q' y) ≤ h (q x - 1) * h (q' y + 1) →
      app G (fun z => q' z) y ≤ app G (fun z => q z) x →
      blockWm G h m q * blockWm G h m q' ≤ Real.exp γ * imgs G h m (q, q') := fun x y a b => by
    have t := move_m hp sG hγ zero_le_one c1 c2 (by rwa [one_mul]) b
    rw [one_mul] at t
    exact t.trans (mul_le_mul_of_nonneg_left
      ((le_add_of_nonneg_right (img_nonneg hp x y q' q)).trans (img_le_imgs hp x y (q, q')))
      (Real.exp_pos γ).le)
  have bwd : ∀ x y, h (q' x) * h (q y) ≤ h (q' x - 1) * h (q y + 1) →
      app G (fun z => q z) y ≤ app G (fun z => q' z) x →
      blockWm G h m q * blockWm G h m q' ≤ Real.exp γ * imgs G h m (q, q') := fun x y a b => by
    have t := move_m hp sG hγ zero_le_one c2 c1 (by rwa [one_mul]) b
    rw [one_mul, mul_comm] at t
    exact t.trans (mul_le_mul_of_nonneg_left
      ((le_add_of_nonneg_left (img_nonneg hp x y q q')).trans (img_le_imgs hp x y (q, q')))
      (Real.exp_pos γ).le)
  by_cases hqq : q = q'
  · subst hqq
    by_cases hc : ∃ ν : ℤ, q = fun _ => ν
    · have : exq G h m q = blockWm G h m q * blockWm G h m q := by
        rw [exq, ite_eq_left hc, sq]
      rw [ite_eq_left rfl, this]; linarith
    · obtain ⟨x, y, h1, h2⟩ := exists_move_same pG sG row q hc
      exact (fwd x y (conc _ _ h1) h2).trans (le_add_of_nonneg_right ex0)
  · refine le_trans ?_ (le_add_of_nonneg_right ex0)
    rcases exists_move_diff pG q q' hqq with ⟨x, h1, h2⟩ | ⟨x, h1, h2⟩
    · exact fwd x x (conc _ _ h1) h2
    · exact bwd x x (conc _ _ h1) h2

omit [DecidableEq B] in
lemma summable_blockWm (hp : ∀ m, 0 < h m)
    (pG : ∀ u : B → ℝ, 0 ≤ ∑ x, u x * app G u x)
    (sum : Summable fun q : B → ℤ => ∏ x, h (q x)) (m : ℤ) : Summable (blockWm G h m) := by
  refine Summable.of_nonneg_of_le (blockWm_nonneg hp m) (fun q => ?_) sum
  unfold blockWm
  split_ifs
  · unfold blockW
    refine mul_le_of_le_one_right (Finset.prod_nonneg fun _ _ => (hp _).le) ?_
    rw [Real.exp_le_one_iff]; have := pG fun y => (q y : ℝ); linarith
  · exact Finset.prod_nonneg fun _ _ => (hp _).le

lemma hasSum_shift (sW : ∀ m, Summable (blockWm G h m)) (n : ℤ) (x : B) (t : ℤ) :
    HasSum (fun q => blockWm G h n (bump q x t)) (blockF G h n) := by
  have h1 : HasSum (blockWm G h n) (blockF G h n) := by
    unfold blockF; exact (sW n).hasSum
  generalize blockWm G h n = w at h1 ⊢
  generalize blockF G h n = S at h1 ⊢
  have e : (fun q => w (bump q x t)) = w ∘ (Equiv.addRight (Pi.single x t : B → ℤ)) := by
    funext q; rfl
  rw [e]
  exact (Equiv.hasSum_iff _).2 h1

lemma hasSum_img (hp : ∀ m, 0 < h m) (sW : ∀ m, Summable (blockWm G h m)) (x y : B) :
    HasSum (fun p : (B → ℤ) × (B → ℤ) => img G h m x y p.1 p.2)
      (blockF G h (m - 1) * blockF G h (m + 1)) := by
  have this := hasSum_mul_nonneg (hasSum_shift sW (m - 1) x (-1)) (hasSum_shift sW (m + 1) y 1)
    (fun _ => blockWm_nonneg hp _ _) (fun _ => blockWm_nonneg hp _ _)
  have e : (fun p : (B → ℤ) × (B → ℤ) => img G h m x y p.1 p.2) = fun p =>
      blockWm G h (m - 1) (bump p.1 x (-1)) * blockWm G h (m + 1) (bump p.2 y 1) :=
    funext fun p => rfl
  rw [e]; exact this

lemma hasSum_img' (hp : ∀ m, 0 < h m) (sW : ∀ m, Summable (blockWm G h m)) (x y : B) :
    HasSum (fun p : (B → ℤ) × (B → ℤ) => img G h m x y p.2 p.1)
      (blockF G h (m - 1) * blockF G h (m + 1)) := by
  have := hasSum_mul_nonneg (hasSum_shift sW (m + 1) y 1) (hasSum_shift sW (m - 1) x (-1))
    (fun _ => blockWm_nonneg hp _ _) (fun _ => blockWm_nonneg hp _ _)
  rw [mul_comm]
  have e : (fun p : (B → ℤ) × (B → ℤ) => img G h m x y p.2 p.1) = fun p =>
      blockWm G h (m + 1) (bump p.1 y 1) * blockWm G h (m - 1) (bump p.2 x (-1)) :=
    funext fun p => mul_comm _ _
  rw [e]; exact this

lemma hasSum_imgs (hp : ∀ m, 0 < h m) (sW : ∀ m, Summable (blockWm G h m)) :
    HasSum (imgs G h m)
      (2 * (Fintype.card B : ℝ) ^ 2 * (blockF G h (m - 1) * blockF G h (m + 1))) := by
  have key : HasSum (imgs G h m) (∑ _x : B, ∑ _y : B,
      (blockF G h (m - 1) * blockF G h (m + 1) + blockF G h (m - 1) * blockF G h (m + 1))) := by
    unfold imgs
    refine hasSum_sum fun x _ => ?_
    refine hasSum_sum fun y _ => ?_
    exact (hasSum_img hp sW x y).add (hasSum_img' hp sW x y)
  have e : (2 * (Fintype.card B : ℝ) ^ 2 * (blockF G h (m - 1) * blockF G h (m + 1))) =
      ∑ _x : B, ∑ _y : B,
      (blockF G h (m - 1) * blockF G h (m + 1) + blockF G h (m - 1) * blockF G h (m + 1)) := by
    simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]; ring
  rw [e]; exact key

/-- Case 3: constant configurations. -/
lemma exq_le {γ A s : ℝ} [Nonempty B] (hp : ∀ m, 0 < h m)
    (hA : ∀ ν : ℤ, 1 ≤ ν → h ν * h ν ≤ Real.exp A * (h (ν - 1) * h (ν + 1)))
    (sG : ∀ x y, G x y = G y x) (hγ : ∀ x, G x x ≤ γ) (row : ∀ x, ∑ y, G x y = s)
    (sW : ∀ m, Summable (blockWm G h m)) (hm : 1 ≤ m) (q : B → ℤ) :
    exq G h m q ≤ ((Fintype.card B : ℝ) ^ 2)⁻¹ * Real.exp (A + γ) *
      (blockF G h (m - 1) * blockF G h (m + 1)) := by
  have w0 := fun m q => blockWm_nonneg (G := G) hp m q
  have F0 : ∀ m, 0 ≤ blockF G h m := fun m => tsum_nonneg (w0 m)
  have rhs0 : 0 ≤ ((Fintype.card B : ℝ) ^ 2)⁻¹ * Real.exp (A + γ) *
      (blockF G h (m - 1) * blockF G h (m + 1)) :=
    mul_nonneg (by positivity) (mul_nonneg (F0 _) (F0 _))
  unfold exq
  split_ifs with hc
  swap; · exact rhs0
  by_cases c1 : ∑ x, q x = m
  swap; · simpa [blockWm, c1] using rhs0
  obtain ⟨ν, hq⟩ := hc
  have qx : ∀ x, q x = ν := fun x => by rw [hq]
  have hν : 1 ≤ ν := by
    by_contra hneg
    have : ∑ x, q x ≤ 0 := Finset.sum_nonpos fun x _ => by rw [qx]; omega
    omega
  have mv : ∀ x y, blockWm G h m q ^ 2 ≤ Real.exp (A + γ) * img G h m x y q q := by
    intro x y
    rw [sq, Real.exp_add]
    refine move_m hp sG hγ (Real.exp_pos A).le c1 c1 ?_ ?_
    · rw [qx, qx]; exact hA ν hν
    · simp only [app, qx, ← Finset.sum_mul, row]; exact le_rfl
  have inj : ∀ t : ℤ, t ≠ 0 → Function.Injective fun x : B => bump q x t := by
    intro t ht x y hxy
    by_contra hne
    have := congrFun hxy x
    simp [bump, hne] at this
    exact ht this
  have le1 : ∀ (m t : ℤ), t ≠ 0 → ∑ x, blockWm G h m (bump q x t) ≤ blockF G h m :=
    fun m t ht => by
      have := tsum_comp_le_tsum_of_inj (sW m) (w0 m) (inj t ht)
      rwa [tsum_fintype] at this
  rw [mul_assoc, inv_mul_eq_div, le_div_iff₀ (by
    have : (0:ℝ) < Fintype.card B := by exact_mod_cast Fintype.card_pos
    positivity)]
  calc blockWm G h m q ^ 2 * (Fintype.card B : ℝ) ^ 2
      = ∑ _x : B, ∑ _y : B, blockWm G h m q ^ 2 := by
        simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]; ring
    _ ≤ ∑ x : B, ∑ y : B, Real.exp (A + γ) * img G h m x y q q :=
        Finset.sum_le_sum fun x _ => Finset.sum_le_sum fun y _ => mv x y
    _ = Real.exp (A + γ) * ((∑ x, blockWm G h (m - 1) (bump q x (-1))) *
          ∑ y, blockWm G h (m + 1) (bump q y 1)) := by
        rw [Finset.sum_mul_sum, Finset.mul_sum]
        exact Finset.sum_congr rfl fun x _ => by rw [Finset.mul_sum]; rfl
    _ ≤ _ := mul_le_mul_of_nonneg_left
        (mul_le_mul (le1 _ _ (by norm_num)) (le1 _ _ (by norm_num))
          (Finset.sum_nonneg fun _ _ => w0 _ _) (F0 _)) (Real.exp_pos _).le

omit [DecidableEq B] in
/-- At most one constant configuration has charge `m`. -/
lemma exq_unique [Nonempty B] {q q' : B → ℤ} (hq : exq G h m q ≠ 0) (hq' : exq G h m q' ≠ 0) :
    q = q' := by
  have key : ∀ {q : B → ℤ}, exq G h m q ≠ 0 →
      ∃ ν : ℤ, q = (fun _ => ν) ∧ (Fintype.card B : ℤ) * ν = m := by
    intro q hq
    unfold exq at hq
    split_ifs at hq with hc
    · obtain ⟨ν, rfl⟩ := hc
      refine ⟨ν, rfl, ?_⟩
      by_contra hne
      exact hq (by simp [blockWm, hne])
    · exact absurd rfl hq
  obtain ⟨ν, rfl, h1⟩ := key hq
  obtain ⟨μ, rfl, h2⟩ := key hq'
  have hcard : ((Fintype.card B : ℕ) : ℤ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  rw [mul_left_cancel₀ hcard (h1.trans h2.symm)]

omit [DecidableEq B] in
lemma hasSum_exq [Nonempty B] {C : ℝ} (hC : 0 ≤ C) (hb : ∀ q, exq G h m q ≤ C) :
    ∃ S, HasSum (fun p : (B → ℤ) × (B → ℤ) => if p.1 = p.2 then exq G h m p.1 else 0) S
      ∧ S ≤ C := by
  by_cases hq : ∃ q : B → ℤ, exq G h m q ≠ 0
  · obtain ⟨q₀, hq₀⟩ := hq
    refine ⟨_, hasSum_single (q₀, q₀) ?_, ?_⟩
    · rintro ⟨a, b⟩ hab
      by_cases e : a = b
      · subst e
        have : exq G h m a = 0 := by
          by_contra hne; exact hab (by rw [exq_unique hne hq₀])
        simp [this]
      · simp [e]
    · simpa using hb q₀
  · push Not at hq
    refine ⟨0, ?_, hC⟩
    convert hasSum_zero with p
    simp [hq]

/-- **Lemma 3.3 (i).** -/
theorem one_step {γ A s : ℝ} [Nonempty B]
    (hp : ∀ m, 0 < h m)
    (conc : ∀ k k' : ℤ, k' + 1 ≤ k → h k * h k' ≤ h (k - 1) * h (k' + 1))
    (hA : ∀ ν : ℤ, 1 ≤ ν → h ν * h ν ≤ Real.exp A * (h (ν - 1) * h (ν + 1)))
    (sG : ∀ x y, G x y = G y x) (hγ : ∀ x, G x x ≤ γ)
    (pG : ∀ u : B → ℝ, 0 ≤ ∑ x, u x * app G u x)
    (row : ∀ x, ∑ y, G x y = s)
    (sum : Summable fun q : B → ℤ => ∏ x, h (q x))
    (hm : 1 ≤ m) :
    blockF G h m ^ 2 ≤ (2 * (Fintype.card B : ℝ) ^ 2 * Real.exp γ
        + ((Fintype.card B : ℝ) ^ 2)⁻¹ * Real.exp (A + γ))
      * (blockF G h (m - 1) * blockF G h (m + 1)) := by
  have sW := summable_blockWm hp pG sum
  have w0 := fun m q => blockWm_nonneg (G := G) hp m q
  have F0 : ∀ m, 0 ≤ blockF G h m := fun m => tsum_nonneg (w0 m)
  obtain ⟨S, hS, hSle⟩ := hasSum_exq (G := G) (h := h) (m := m)
    (mul_nonneg (by positivity) (mul_nonneg (F0 _) (F0 _))) (exq_le hp hA sG hγ row sW hm)
  have hL := hasSum_mul_nonneg (sW m).hasSum (sW m).hasSum (w0 m) (w0 m)
  have fin := hasSum_le (fun p : (B → ℤ) × (B → ℤ) => pair_bound hp conc sG hγ pG row p.1 p.2) hL
    (((hasSum_imgs hp sW).mul_left (Real.exp γ)).add hS)
  have e : blockF G h m ^ 2 = (∑' q, blockWm G h m q) * ∑' q, blockWm G h m q := by
    rw [sq]; rfl
  rw [e]
  refine fin.trans ?_
  rw [add_mul]
  refine add_le_add (le_of_eq (by ring)) hSle

end step
end Schmid

