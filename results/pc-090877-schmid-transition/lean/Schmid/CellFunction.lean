import Schmid.GasTools
import Schmid.CosDominates

/-!
# Lemma 9.2: the cell function (item B3)

`F_m = cellF G (fun y => bes (l y)) m` are the Fourier coefficients of `E exp(∑_y l_y cos(X + Y_y))`, `Cov Y = G`.
`cell_ratio`, `cell_zero`: with `G_yy ≤ κ`, `Λ = ∑ l_y`, for `m ≥ 1`
`F_m² ≤ 2 e^κ F_{m-1} F_{m+1}` and `F_0 ≤ (2 e^{Λ+κ/2}/Λ) F_1`, whatever the number of points `y` and the weights `l_y`.

Proof: `y` carries `z(y,+) ≥ 0` positive and `-z(y,-) ≥ 0` negative charges with weights `t^a/a!`, `t = l_y/2`.
Adding one positive charge is a shift of `z`.
-/

namespace Schmid

open Finset Real Schmid.Scale

/-- `t^a/a!` on `ℤ`. -/
noncomputable def pw (t : ℝ) (a : ℤ) : ℝ := if 0 ≤ a then t ^ a.toNat / (a.toNat).factorial else 0

lemma pw_nonneg {t : ℝ} (ht : 0 ≤ t) (a : ℤ) : 0 ≤ pw t a := by unfold pw; split_ifs <;> positivity

lemma pw_shift (t : ℝ) (a : ℤ) : (a + 1) * pw t (a + 1) = t * pw t a := by
  rcases lt_trichotomy a (-1) with h | h | h
  · rw [pw, pw, ite_eq_right (by omega), ite_eq_right (by omega)]; ring
  · subst h; simp [pw]
  · obtain ⟨n, rfl⟩ : ∃ n : ℕ, a = n := ⟨a.toNat, by omega⟩
    rw [pw, pw, ite_eq_left (by omega), ite_eq_left (by omega), show ((n:ℤ) + 1).toNat = n + 1 by omega, Int.toNat_natCast,
      Nat.factorial_succ, pow_succ]
    push_cast; field_simp

lemma pw_summable (t : ℝ) : Summable (pw t) := by
  have inj : Function.Injective (fun n : ℕ => (n : ℤ)) := Nat.cast_injective
  refine (inj.summable_iff ?_).1 ((Real.summable_pow_div_factorial t).congr fun n => ?_)
  · intro a ha
    rw [pw, ite_eq_right]; intro h
    exact ha ⟨a.toNat, by simp [h]⟩
  · simp [pw]

/-- One site: the pair of charges sums to the Bessel coefficient. -/
lemma bes_pair {l : ℝ} (hl : 0 ≤ l) (m : ℤ) :
    ∑' p : Bool → ℤ, (if ∑ b, p b = m then pw (l / 2) (p true) * pw (l / 2) (-p false) else 0) = bes l m := by
  let i : {p : ℕ × ℕ // chg2 p = m} → Bool → ℤ := fun p b => if b then (p.1.1 : ℤ) else -(p.1.2 : ℤ)
  have inj : Function.Injective i := fun p q h => by
    have h1 := congrFun h true; have h2 := congrFun h false
    simp only [i, if_true, Bool.false_eq_true, if_false] at h1 h2
    exact Subtype.ext (Prod.ext (by exact_mod_cast h1) (by have := neg_inj.1 h2; exact_mod_cast this))
  rw [bes, ← inj.tsum_eq]
  · refine tsum_congr fun p => ?_
    have hp : ∑ b, i p b = m := by
      have := p.2; unfold chg2 at this
      simp only [Fintype.sum_bool, i, if_true, Bool.false_eq_true, if_false]; linarith
    rw [ite_eq_left hp]
    simp only [i, if_true, Bool.false_eq_true, if_false, neg_neg]
    simp [pw, wt]
  · intro p hp
    rw [Function.mem_support] at hp
    have h1 : ∑ b, p b = m := by by_contra h; exact hp (ite_eq_right h)
    rw [ite_eq_left h1] at hp
    have a1 : 0 ≤ p true := by by_contra h; exact hp (by rw [pw, ite_eq_right h, zero_mul])
    have a2 : 0 ≤ -p false := by by_contra h; exact hp (by rw [mul_comm, pw, ite_eq_right h, zero_mul])
    rw [Fintype.sum_bool] at h1
    refine ⟨⟨((p true).toNat, (-p false).toNat), ?_⟩, ?_⟩
    · unfold chg2; simp only; omega
    · funext b; cases b <;> simp only [i, if_true, Bool.false_eq_true, if_false] <;> omega

lemma pair_summable (t : ℝ) : Summable fun p : Bool → ℤ => pw t (p true) * pw t (-p false) := by
  have hn : Summable fun a : ℤ => pw t (-a) := (pw_summable t).comp_injective neg_injective
  have h := summable_pi_real (S := Bool) (f := fun b => if b then pw t else fun a => pw t (-a)) fun b => by
    cases b
    · exact hn
    · exact pw_summable t
  exact h.congr fun p => by simp

section cell
variable {B : Type} [Fintype B] [DecidableEq B] {G : B → B → ℝ} {l : B → ℝ} {κ : ℝ}

/-- Weight of a configuration. -/
noncomputable def Wz (l : B → ℝ) (z : B × Bool → ℤ) : ℝ := ∏ y, pw (l y / 2) (z (y, true)) * pw (l y / 2) (-z (y, false))
/-- Its charge at `y`. -/
def qz (z : B × Bool → ℤ) (y : B) : ℤ := ∑ b, z (y, b)
/-- Number of positive charges. -/
noncomputable def nz (z : B × Bool → ℤ) : ℝ := ∑ y, (z (y, true) : ℝ)
/-- Boltzmann factor. -/
noncomputable def eG (G : B → B → ℝ) (q : B → ℤ) : ℝ := Real.exp (-(∑ x, ∑ y, (q x : ℝ) * q y * G x y) / 2)
/-- One more positive charge at `y`. -/
def ad (y : B) : B × Bool → ℤ := Pi.single (y, true) 1
/-- Its factor. -/
noncomputable def jy (G : B → B → ℝ) (z : B × Bool → ℤ) (y : B) : ℝ := Real.exp (-(∑ x, (qz z x : ℝ) * G x y) - G y y / 2)
/-- `J`. -/
noncomputable def Jz (G : B → B → ℝ) (l : B → ℝ) (z : B × Bool → ℤ) : ℝ := ∑ y, l y / 2 * jy G z y

omit [DecidableEq B] in
lemma Wz_nonneg (hl : ∀ y, 0 ≤ l y) (z : B × Bool → ℤ) : 0 ≤ Wz l z :=
  prod_nonneg fun y _ => mul_nonneg (pw_nonneg (by linarith [hl y]) _) (pw_nonneg (by linarith [hl y]) _)

omit [DecidableEq B] in
lemma Wz_supp {z : B × Bool → ℤ} (h : Wz l z ≠ 0) (y : B) : 0 ≤ z (y, true) ∧ z (y, false) ≤ 0 := by
  have := prod_ne_zero_iff.1 h y (mem_univ y)
  constructor
  · by_contra hh; exact this (by rw [pw, ite_eq_right hh, zero_mul])
  · by_contra hh; exact this (by rw [mul_comm, pw, ite_eq_right (by omega), zero_mul])

lemma ad_true (y x : B) : ad y (x, true) = if x = y then 1 else 0 := by simp [ad, Pi.single_apply]
lemma ad_false (y x : B) : ad y (x, false) = 0 := by simp [ad, Pi.single_apply]

lemma Wz_ad (z : B × Bool → ℤ) (y : B) : Wz l (z + ad y) * (z (y, true) + 1) = l y / 2 * Wz l z := by
  unfold Wz
  rw [← mul_prod_erase univ _ (mem_univ y), ← mul_prod_erase univ (fun x => pw (l x / 2) (z (x, true)) * pw (l x / 2) (-z (x, false))) (mem_univ y)]
  have e : ∏ x ∈ univ.erase y, pw (l x / 2) ((z + ad y) (x, true)) * pw (l x / 2) (-(z + ad y) (x, false)) =
      ∏ x ∈ univ.erase y, pw (l x / 2) (z (x, true)) * pw (l x / 2) (-z (x, false)) := by
    refine prod_congr rfl fun x hx => ?_
    rw [Pi.add_apply, Pi.add_apply, ad_true, ad_false, ite_eq_right (mem_erase.1 hx).1, add_zero, add_zero]
  rw [e, Pi.add_apply, Pi.add_apply, ad_true, ad_false, ite_eq_left rfl, add_zero]
  have := pw_shift (l y / 2) (z (y, true))
  linear_combination (pw (l y / 2) (-z (y, false)) * ∏ x ∈ univ.erase y, pw (l x / 2) (z (x, true)) * pw (l x / 2) (-z (x, false))) * this

lemma nz_ad (z : B × Bool → ℤ) (y : B) : nz (z + ad y) = nz z + 1 := by
  unfold nz
  simp only [Pi.add_apply, ad_true, Int.cast_add, sum_add_distrib]
  simp

lemma qz_ad (z : B × Bool → ℤ) (y x : B) : qz (z + ad y) x = qz z x + if x = y then 1 else 0 := by
  unfold qz
  simp only [Fintype.sum_bool, Pi.add_apply, ad_true, ad_false]; ring

lemma sum_qz_ad (z : B × Bool → ℤ) (y : B) : ∑ x, qz (z + ad y) x = ∑ x, qz z x + 1 := by
  simp only [qz_ad, sum_add_distrib]; simp

lemma eG_ad (sG : ∀ x y, G x y = G y x) (z : B × Bool → ℤ) (y : B) : eG G (qz (z + ad y)) = eG G (qz z) * jy G z y := by
  unfold eG jy
  rw [← Real.exp_add]; congr 1
  have e : ∀ x x', ((qz (z + ad y) x : ℤ) : ℝ) * (qz (z + ad y) x' : ℤ) * G x x' = qz z x * qz z x' * G x x' +
      (if x' = y then qz z x * G x x' else 0) + (if x = y then qz z x' * G x x' + if x' = y then G x x' else 0 else 0) := by
    intro x x'
    rw [qz_ad, qz_ad]; push_cast
    split_ifs <;> ring
  simp only [e, sum_add_distrib, sum_ite_eq', mem_univ, if_true]
  have h1 : ∑ x, (if x = y then ∑ x', ((qz z x' : ℝ) * G x x' + if x' = y then G x x' else 0) else 0) =
      ∑ x', (qz z x' : ℝ) * G x' y + G y y := by
    rw [sum_ite_eq' univ y, ite_eq_left (mem_univ y), sum_add_distrib, sum_ite_eq' univ y, ite_eq_left (mem_univ y)]
    congr 1; exact sum_congr rfl fun x _ => by rw [sG]
  have h2 : ∑ x, ∑ x', (if x = y then (qz z x' : ℝ) * G x x' + (if x' = y then G x x' else 0) else 0) =
      ∑ x, (if x = y then ∑ x', ((qz z x' : ℝ) * G x x' + if x' = y then G x x' else 0) else 0) :=
    sum_congr rfl fun x _ => by split_ifs <;> simp
  rw [h2, h1]; ring

lemma jy_ad (z : B × Bool → ℤ) (y y' : B) : jy G (z + ad y) y' = jy G z y' * Real.exp (-G y y') := by
  unfold jy
  rw [← Real.exp_add]; congr 1
  have : ∑ x, ((qz (z + ad y) x : ℤ) : ℝ) * G x y' = ∑ x, (qz z x : ℝ) * G x y' + G y y' := by
    simp only [qz_ad, Int.cast_add, add_mul, sum_add_distrib]
    congr 1
    simp
  rw [this]; ring

omit [DecidableEq B] in
lemma Jz_nonneg (hl : ∀ y, 0 ≤ l y) (z : B × Bool → ℤ) : 0 ≤ Jz G l z :=
  sum_nonneg fun y _ => mul_nonneg (by linarith [hl y]) (exp_pos _).le

/-- **Shift.** -/
lemma shift_sum (hl : ∀ y, 0 ≤ l y) {Ψ : (B × Bool → ℤ) → ℝ} (h0 : ∀ z, Wz l z ≠ 0 → 0 ≤ Ψ z) {a : ℝ}
    (hs : HasSum (fun z => Wz l z * nz z * Ψ z) a) :
    HasSum (fun z => Wz l z * ∑ y, l y / 2 * Ψ (z + ad y)) a := by
  have t0 : ∀ y z, 0 ≤ Wz l z * z (y, true) * Ψ z := fun y z => by
    by_cases h : Wz l z = 0
    · simp [h]
    · have : (0:ℝ) ≤ z (y, true) := by exact_mod_cast (Wz_supp h y).1
      exact mul_nonneg (mul_nonneg (Wz_nonneg hl z) this) (h0 z h)
  have e : ∀ z, ∑ y, Wz l z * z (y, true) * Ψ z = Wz l z * nz z * Ψ z := fun z => by
    rw [← sum_mul, ← mul_sum]; rfl
  have sy : ∀ y, Summable fun z => Wz l z * z (y, true) * Ψ z := fun y =>
    Summable.of_nonneg_of_le (t0 y) (fun z => by
      rw [← e]; exact single_le_sum (f := fun y => Wz l z * z (y, true) * Ψ z) (fun y _ => t0 y z) (mem_univ y)) hs.summable
  have h1 := hasSum_sum (s := univ) fun y (_ : y ∈ univ) => ((Equiv.addRight (ad y)).hasSum_iff.2 (sy y).hasSum)
  have h2 : ∑ y, ∑' z, Wz l z * z (y, true) * Ψ z = a := by
    rw [← hs.tsum_eq, ← tsum_congr e, Summable.tsum_finsetSum fun y _ => sy y]
  rw [h2] at h1
  refine h1.congr_fun fun z => ?_
  rw [mul_sum]
  refine sum_congr rfl fun y _ => ?_
  simp only [Function.comp, Equiv.coe_addRight]
  have := Wz_ad (l := l) z y
  rw [Pi.add_apply, ad_true, ite_eq_left rfl]; push_cast
  linear_combination (-Ψ (z + ad y)) * this

omit [DecidableEq B] in
lemma eG_le (pG : ∀ u : B → ℝ, 0 ≤ ∑ x, ∑ y, u x * u y * G x y) (q : B → ℤ) : eG G q ≤ 1 := by
  unfold eG; rw [Real.exp_le_one_iff]; have := pG fun x => (q x : ℝ); linarith

omit [DecidableEq B] in
/-- The cell function as a sum over configurations. -/
lemma cellF_hasSum (hl : ∀ y, 0 ≤ l y) (pG : ∀ u : B → ℝ, 0 ≤ ∑ x, ∑ y, u x * u y * G x y) (m : ℤ) :
    HasSum (fun z : B × Bool → ℤ => Wz l z * if ∑ y, qz z y = m then eG G (qz z) else 0) (cellF G (fun y => bes (l y)) m) := by
  classical
  set Φ : (B → ℤ) → ℝ := fun q => if ∑ y, q y = m then eG G q else 0 with hΦ
  have b : ∀ q, |Φ q| ≤ 1 := fun q => by
    simp only [hΦ]; split_ifs
    · rw [abs_of_pos (show 0 < eG G q from exp_pos _)]; exact eG_le pG q
    · simp
  set t : B → (Bool → ℤ) → ℝ := fun y p => pw (l y / 2) (p true) * pw (l y / 2) (-p false) with ht
  have t0 : ∀ y p, 0 ≤ t y p := fun y p => mul_nonneg (pw_nonneg (by linarith [hl y]) _) (pw_nonneg (by linarith [hl y]) _)
  have st : ∀ y, Summable (t y) := fun y => pair_summable (l y / 2)
  have key := cells_sum t t0 st Φ b
  have s1 : Summable fun z : B × Bool → ℤ => ∏ y, t y fun b => z (y, b) := by
    have := (hasSum_pi t _ t0 fun x => (st x).hasSum).summable
    exact (Equiv.curry B Bool ℤ).summable_iff.2 this
  have s2 : Summable fun z : B × Bool → ℤ => (∏ y, t y fun b => z (y, b)) * Φ (fun x => ∑ b, z (x, b)) :=
    Summable.of_norm_bounded (s1.mul_right 1) fun z => by
      rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (show 0 ≤ ∏ y, t y fun b => z (y, b) from prod_nonneg fun x _ => t0 x fun b => z (x, b))]
      exact mul_le_mul_of_nonneg_left (b _) (prod_nonneg fun x _ => t0 x fun b => z (x, b))
  have e : ∑' Q : B → ℤ, (∏ x, ∑' p, if ∑ y, p y = Q x then t x p else 0) * Φ Q = cellF G (fun y => bes (l y)) m := by
    unfold cellF
    refine tsum_congr fun q => ?_
    rw [prod_congr rfl fun x _ => bes_pair (hl x) (q x)]
    simp only [hΦ, eG]; split_ifs <;> simp
  rw [← e, ← key]
  exact s2.hasSum

omit [DecidableEq B] in
lemma nz_ge {z : B × Bool → ℤ} (h : Wz l z ≠ 0) : ((∑ y, qz z y : ℤ) : ℝ) ≤ nz z ∧ 0 ≤ nz z := by
  constructor
  · unfold nz; push_cast
    refine sum_le_sum fun y _ => ?_
    have := (Wz_supp h y).2
    unfold qz; rw [Fintype.sum_bool]; push_cast
    have : (z (y, false) : ℝ) ≤ 0 := by exact_mod_cast this
    linarith
  · exact sum_nonneg fun y _ => by exact_mod_cast (Wz_supp h y).1

/-- One charge removed. -/
lemma cellF_one (hl : ∀ y, 0 ≤ l y) (sG : ∀ x y, G x y = G y x) (pG : ∀ u : B → ℝ, 0 ≤ ∑ x, ∑ y, u x * u y * G x y) {m : ℤ} (hm : 0 ≤ m) :
    HasSum (fun z : B × Bool → ℤ => Wz l z * (if ∑ y, qz z y = m then eG G (qz z) else 0) * (Jz G l z / (nz z + 1)))
      (cellF G (fun y => bes (l y)) (m + 1)) := by
  have h := cellF_hasSum hl pG (m + 1)
  have h' : HasSum (fun z => Wz l z * nz z * ((if ∑ y, qz z y = m + 1 then eG G (qz z) else 0) / nz z))
      (cellF G (fun y => bes (l y)) (m + 1)) := by
    refine h.congr_fun fun z => ?_
    by_cases hW : Wz l z = 0
    · simp [hW]
    · by_cases hq : ∑ y, qz z y = m + 1
      · have := (nz_ge hW).1
        rw [hq] at this; push_cast at this
        have m0 : (0:ℝ) ≤ m := by exact_mod_cast hm
        have : nz z ≠ 0 := by linarith
        field_simp
      · simp [hq]
  have := shift_sum hl (fun z hW => div_nonneg (by split_ifs; exacts [(exp_pos _).le, le_rfl]) (nz_ge hW).2) h'
  refine this.congr_fun fun z => ?_
  rw [mul_assoc]; congr 1
  rw [Jz, mul_div_assoc', mul_sum, sum_div]
  refine sum_congr rfl fun y _ => ?_
  rw [nz_ad, sum_qz_ad, eG_ad sG]
  by_cases hq : ∑ y, qz z y = m
  · rw [ite_eq_left hq, ite_eq_left (by rw [hq])]; ring
  · rw [ite_eq_right hq, ite_eq_right (fun h => hq (by omega))]; ring

/-- **Lemma 9.2, `m ≥ 1`.** -/
theorem cell_ratio (hl : ∀ y, 0 ≤ l y) (sG : ∀ x y, G x y = G y x) (pG : ∀ u : B → ℝ, 0 ≤ ∑ x, ∑ y, u x * u y * G x y)
    (hG : ∀ x y, G x y ≤ κ) {m : ℤ} (hm : 1 ≤ m) :
    cellF G (fun y => bes (l y)) m ^ 2 ≤ 2 * Real.exp κ * (cellF G (fun y => bes (l y)) (m - 1) * cellF G (fun y => bes (l y)) (m + 1)) := by
  obtain ⟨k, rfl⟩ : ∃ k, m = k + 1 := ⟨m - 1, by ring⟩
  have k0 : 0 ≤ k := by omega
  rw [show k + 1 - 1 = k by ring]
  set F := cellF G fun y => bes (l y) with hF
  set A : (B × Bool → ℤ) → ℝ := fun z => Wz l z * if ∑ y, qz z y = k then eG G (qz z) else 0 with hA
  set X : (B × Bool → ℤ) → ℝ := fun z => Jz G l z / (nz z + 1) with hX
  have A0 : ∀ z, 0 ≤ A z := fun z => mul_nonneg (Wz_nonneg hl z) (by split_ifs; exacts [(exp_pos _).le, le_rfl])
  have s0 : HasSum A (F k) := cellF_hasSum hl pG k
  have s1 : HasSum (fun z => A z * X z) (F (k + 1)) := cellF_one hl sG pG k0
  -- two charges removed
  have s2 : HasSum (fun z => A z * ((∑ y, l y / 2 * (jy G z y * Jz G l (z + ad y))) / ((nz z + 1) * (nz z + 2)))) (F (k + 1 + 1)) := by
    have h := cellF_one hl sG pG (m := k + 1) (by omega)
    have h' : HasSum (fun z => Wz l z * nz z * ((if ∑ y, qz z y = k + 1 then eG G (qz z) else 0) * (Jz G l z / (nz z + 1)) / nz z))
        (F (k + 1 + 1)) := by
      refine h.congr_fun fun z => ?_
      by_cases hW : Wz l z = 0
      · simp [hW]
      · by_cases hq : ∑ y, qz z y = k + 1
        · have := (nz_ge hW).1
          rw [hq] at this; push_cast at this
          have m0 : (0:ℝ) ≤ k := by exact_mod_cast k0
          have : nz z ≠ 0 := by linarith
          have : nz z + 1 ≠ 0 := by linarith
          field_simp
        · simp [hq]
    have := shift_sum hl (fun z hW => div_nonneg (mul_nonneg (by split_ifs; exacts [(exp_pos _).le, le_rfl])
      (div_nonneg (Jz_nonneg hl z) (by linarith [(nz_ge hW).2]))) (nz_ge hW).2) h'
    refine this.congr_fun fun z => ?_
    simp only [hA]
    rw [mul_assoc]; congr 1
    rw [mul_div_assoc', mul_sum, sum_div]
    refine sum_congr rfl fun y _ => ?_
    rw [nz_ad, sum_qz_ad, eG_ad sG, show nz z + 1 + 1 = nz z + 2 by ring]
    by_cases hq : ∑ y, qz z y = k
    · rw [ite_eq_left hq, ite_eq_left (by rw [hq])]
      simp only [div_eq_mul_inv, mul_inv]; ring
    · rw [ite_eq_right hq, ite_eq_right (fun h => hq (by omega))]; ring
  -- comparison of squares
  have cmp : ∀ z, A z * X z ^ 2 ≤ 2 * Real.exp κ * (A z * ((∑ y, l y / 2 * (jy G z y * Jz G l (z + ad y))) / ((nz z + 1) * (nz z + 2)))) := by
    intro z
    by_cases hW : Wz l z = 0
    · simp [hA, hW]
    have n0 := (nz_ge hW).2
    have J1 : ∀ y, Real.exp (-κ) * Jz G l z ≤ Jz G l (z + ad y) := fun y => by
      unfold Jz; rw [mul_sum]
      refine sum_le_sum fun y' _ => ?_
      rw [jy_ad]
      have : Real.exp (-κ) ≤ Real.exp (-G y y') := Real.exp_le_exp.2 (by linarith [hG y y'])
      have p : 0 ≤ l y' / 2 * jy G z y' := mul_nonneg (by linarith [hl y']) (exp_pos _).le
      nlinarith [mul_le_mul_of_nonneg_left this p]
    have J2 : Real.exp (-κ) * Jz G l z ^ 2 ≤ ∑ y, l y / 2 * (jy G z y * Jz G l (z + ad y)) := by
      have : Real.exp (-κ) * Jz G l z ^ 2 = ∑ y, l y / 2 * (jy G z y * (Real.exp (-κ) * Jz G l z)) := by
        have e : Real.exp (-κ) * Jz G l z ^ 2 = Jz G l z * (Real.exp (-κ) * Jz G l z) := by ring
        rw [e]; conv_lhs => rw [Jz, sum_mul]
        exact sum_congr rfl fun y _ => by rw [mul_assoc]; rfl
      rw [this]
      exact sum_le_sum fun y _ => mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (J1 y) (exp_pos _).le) (by linarith [hl y])
    have J3 : Jz G l z ^ 2 ≤ Real.exp κ * ∑ y, l y / 2 * (jy G z y * Jz G l (z + ad y)) := by
      have := mul_le_mul_of_nonneg_left J2 (exp_pos κ).le
      rwa [← mul_assoc, ← Real.exp_add, add_neg_cancel, Real.exp_zero, one_mul] at this
    set S := ∑ y, l y / 2 * (jy G z y * Jz G l (z + ad y))
    have S0 : 0 ≤ Real.exp κ * S := (sq_nonneg _).trans J3
    have e : 2 * Real.exp κ * (A z * (S / ((nz z + 1) * (nz z + 2)))) = A z * (2 * (Real.exp κ * S) / ((nz z + 1) * (nz z + 2))) := by ring
    rw [e]
    refine mul_le_mul_of_nonneg_left ?_ (A0 z)
    simp only [hX]
    rw [div_pow, div_le_div_iff₀ (by positivity) (by positivity)]
    have q1 : (nz z + 1) * (nz z + 2) ≤ 2 * (nz z + 1) ^ 2 := by nlinarith
    calc Jz G l z ^ 2 * ((nz z + 1) * (nz z + 2)) ≤ (Real.exp κ * S) * (2 * (nz z + 1) ^ 2) :=
          mul_le_mul J3 q1 (by positivity) S0
      _ = _ := by ring
  have s3 : Summable fun z => A z * X z ^ 2 :=
    Summable.of_nonneg_of_le (fun z => mul_nonneg (A0 z) (sq_nonneg _)) cmp (s2.summable.mul_left _)
  have c3 : ∑' z, A z * X z ^ 2 ≤ 2 * Real.exp κ * F (k + 1 + 1) := by
    rw [← s2.tsum_eq, ← tsum_mul_left]; exact s3.tsum_le_tsum cmp (s2.summable.mul_left _)
  have q : ∀ x : ℝ, 0 ≤ F k * (x * x) + (-2 * F (k + 1)) * x + ∑' z, A z * X z ^ 2 := fun x => by
    have h := ((s0.mul_left (x * x)).add (s1.mul_left (-2 * x))).add s3.hasSum
    have := h.nonneg fun z => by
      have : x * x * A z + -2 * x * (A z * X z) + A z * X z ^ 2 = A z * (x - X z) ^ 2 := by ring
      rw [this]; exact mul_nonneg (A0 z) (sq_nonneg _)
    linarith
  have d := discrim_le_zero q
  unfold discrim at d
  have F0 : 0 ≤ F k := s0.nonneg A0
  nlinarith [mul_le_mul_of_nonneg_left c3 F0]

/-- **Lemma 9.2, `m = 0`.** -/
theorem cell_zero (hl : ∀ y, 0 ≤ l y) (sG : ∀ x y, G x y = G y x) (pG : ∀ u : B → ℝ, 0 ≤ ∑ x, ∑ y, u x * u y * G x y)
    (hG : ∀ x y, G x y ≤ κ) (hΛ : 0 < ∑ y, l y) :
    0 ≤ cellF G (fun y => bes (l y)) 0 ∧
    cellF G (fun y => bes (l y)) 0 ≤ 2 * Real.exp (∑ y, l y + κ / 2) / (∑ y, l y) * cellF G (fun y => bes (l y)) 1 := by
  have f0 : cellF G (fun y => bes (l y)) 0 ≤ Real.exp (∑ y, l y) := by
    have h := pi_series (R := ℝ) (fun y => bes (l y)) fun y => (bes_summable _).norm
    have b1 : ∀ y, ∑' m, bes (l y) m = Real.exp (l y) := fun y => by
      have := bes_series (l y) 0
      simp only [cos_zero, mul_one, mul_zero, Complex.ofReal_zero, zero_mul, Complex.exp_zero] at this
      rw [← Complex.ofReal_tsum] at this
      exact (Complex.ofReal_injective this).symm
    simp only [b1] at h
    rw [Real.exp_sum, ← h.2]
    have sm := summable_pi_real (S := B) (f := fun y => bes (l y)) fun y => bes_summable _
    have p0 : ∀ q : B → ℤ, 0 ≤ ∏ y, bes (l y) (q y) := fun q => prod_nonneg fun y _ => bes_nonneg (hl y) _
    have le : ∀ q : B → ℤ, (if ∑ y, q y = 0 then (∏ y, bes (l y) (q y)) * Real.exp (-(∑ x, ∑ y, (q x : ℝ) * q y * G x y) / 2) else 0) ≤
        ∏ y, bes (l y) (q y) := fun q => by
      split_ifs
      · exact mul_le_of_le_one_right (p0 q) (eG_le pG q)
      · exact p0 q
    exact Summable.tsum_le_tsum le (Summable.of_nonneg_of_le (fun q => by split_ifs; exacts [mul_nonneg (p0 q) (exp_pos _).le, le_rfl]) le sm) sm
  have f1 : (∑ y, l y) / 2 * Real.exp (-(κ / 2)) ≤ cellF G (fun y => bes (l y)) 1 := by
    have s := cellF_one hl sG pG (m := 0) le_rfl
    rw [zero_add] at s
    have t := s.summable.le_tsum 0 fun z _ => by
      by_cases hW : Wz l z = 0
      · simp [hW]
      · exact mul_nonneg (mul_nonneg (Wz_nonneg hl z) (by split_ifs; exacts [(exp_pos _).le, le_rfl]))
          (div_nonneg (Jz_nonneg hl z) (by linarith [(nz_ge hW).2]))
    rw [s.tsum_eq] at t
    refine le_trans ?_ t
    have e : Wz l (0 : B × Bool → ℤ) = 1 := by simp [Wz, pw]
    have e2 : eG G (qz (0 : B × Bool → ℤ)) = 1 := by simp [eG, qz]
    have e3 : nz (0 : B × Bool → ℤ) = 0 := by simp [nz]
    have e4 : ∑ y, qz (0 : B × Bool → ℤ) y = 0 := by simp [qz]
    rw [e, e2, e3, ite_eq_left e4, one_mul, one_mul, zero_add, div_one, Jz, sum_div, sum_mul]
    refine sum_le_sum fun y _ => mul_le_mul_of_nonneg_left ?_ (by linarith [hl y])
    unfold jy
    rw [Real.exp_le_exp]
    have := hG y y
    simp [qz]; linarith
  refine ⟨(cellF_hasSum hl pG 0).nonneg fun z => mul_nonneg (Wz_nonneg hl z) (by split_ifs; exacts [(exp_pos _).le, le_rfl]), ?_⟩
  refine f0.trans ?_
  have := mul_le_mul_of_nonneg_left f1 (by positivity : 0 ≤ 2 * Real.exp (∑ y, l y + κ / 2) / (∑ y, l y))
  refine le_trans (le_of_eq ?_) this
  rw [Real.exp_add, Real.exp_neg]; field_simp

end cell

end Schmid
