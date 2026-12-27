import Schmid.Levels

/-!
# Lemma 3.3 and the choice of the block size: one step for the family `h_{z,A}`
-/

namespace Schmid.Scale

open Finset Schmid.Kernel

/-- `f ≻ h_{z,A}`, in the form in which it is used. -/
theorem dom_hfam {f : ℤ → ℝ} {A z : ℝ} (fpos : ∀ m, 0 < f m) (ef : ∀ m, f (-m) = f m)
    (hA : 0 ≤ A) (z0 : 0 < z) (h1 : 3 * z * f 0 ≤ f 1)
    (hf : ∀ m : ℤ, 1 ≤ m → f m ^ 2 ≤ Real.exp A * (f (m - 1) * f (m + 1)))
    (hz : 3 * z * Real.exp (A / 2) ≤ 1) : Dominates f (hfam z A) := by
  have e : Real.exp (-(-Real.log (3 * z))) = 3 * z := by rw [neg_neg, Real.exp_log (by positivity)]
  refine dominates_hfam (ℓ := -Real.log (3 * z)) fpos ef hA ?_ (by rw [e]; exact h1) (fun m hm => ?_) z0
    (by rw [e]; linarith)
  · have := Real.log_le_log (by positivity) hz
    rw [Real.log_mul (by positivity) (Real.exp_pos _).ne', Real.log_exp, Real.log_one] at this
    linarith
  · have := mul_le_mul_of_nonneg_left (hf m hm) (Real.exp_pos (-A)).le
    rwa [← mul_assoc, ← Real.exp_add, neg_add_cancel, Real.exp_zero, one_mul] at this

section
variable {B : Type*} [Fintype B]

lemma cellF_block (G : B → B → ℝ) (h : ℤ → ℝ) (m : ℤ) : cellF G (fun _ => h) m = blockF G h m := by
  refine tsum_congr fun q => ?_
  unfold blockWm blockW
  have : ∑ x, (q x : ℝ) * app G (fun y => q y) x = ∑ x, ∑ y, (q x : ℝ) * q y * G x y := by
    refine Finset.sum_congr rfl fun x _ => ?_
    rw [app, Finset.mul_sum]; exact Finset.sum_congr rfl fun y _ => by ring
  rw [this]
end

lemma exp_two : (7:ℝ) ≤ Real.exp 2 := by
  have h := Real.exp_one_gt_d9
  rw [show (2:ℝ) = 1 + 1 by norm_num, Real.exp_add]; nlinarith

/-- **Block size.** -/
lemma exists_block (d : ℝ) (hd : 0 < d) (hd1 : d < 1) : ∃ c : ℕ, 0 < c ∧
    6 * Real.exp (d * (Real.log (4 * c) + 170000)) ≤ c := by
  obtain ⟨c, hc⟩ := exists_nat_ge (Real.exp ((d * 170000 + d * Real.log 4 + Real.log 6) / (1 - d)))
  have c0 : (0:ℝ) < c := (Real.exp_pos _).trans_le hc
  refine ⟨c, by exact_mod_cast c0, ?_⟩
  have h1 : (d * 170000 + d * Real.log 4 + Real.log 6) / (1 - d) ≤ Real.log c := by
    rw [Real.le_log_iff_exp_le c0]; exact hc
  rw [div_le_iff₀ (by linarith)] at h1
  rw [← Real.log_le_log_iff (by positivity) c0, Real.log_mul (by norm_num) (Real.exp_pos _).ne',
    Real.log_exp, Real.log_mul (by norm_num) c0.ne']
  linarith

/-- **Lemma 3.3** for `G = 2dΓ`. -/
theorem level_step (c : ℕ) [NeZero c] {d : ℝ} (hd : 0 < d)
    (hc : 6 * Real.exp (d * (Real.log (4 * c) + 170000)) ≤ c) : ∃ As : ℝ, 0 < As ∧
    ∀ z A : ℝ, 0 < z → As ≤ A → z ≤ 1 / (8 * c) → 6 * z * Real.exp (A / 2) ≤ 1 →
      6 * z * cellF (fun y y' => 2 * d * Gam c y y') (fun _ => hfam z A) 0 ≤
        cellF (fun y y' => 2 * d * Gam c y y') (fun _ => hfam z A) 1 ∧
      ∀ m : ℤ, 1 ≤ m → cellF (fun y y' => 2 * d * Gam c y y') (fun _ => hfam z A) m ^ 2 ≤
        Real.exp (max (A - 1) As) *
          (cellF (fun y y' => 2 * d * Gam c y y') (fun _ => hfam z A) (m - 1) *
            cellF (fun y y' => 2 * d * Gam c y y') (fun _ => hfam z A) (m + 1)) := by
  obtain ⟨γ, hγ⟩ : ∃ γ, γ = 2 * d * (Real.log (4 * c) + 170000) := ⟨_, rfl⟩
  have c0 : (0:ℝ) < c := by exact_mod_cast NeZero.pos c
  have c1 : (1:ℝ) ≤ c := by exact_mod_cast NeZero.pos c
  have hg : 6 * Real.exp (γ / 2) ≤ c := by convert hc using 3; rw [hγ]; ring
  obtain ⟨D, hD⟩ : ∃ D, D = 2 * ((2 * c : ℕ) : ℝ) ^ 2 * Real.exp γ := ⟨_, rfl⟩
  have D0 : 0 < D := by rw [hD]; push_cast; positivity
  refine ⟨max 1 (Real.log (2 * D)), lt_max_of_lt_left one_pos, fun z A z0 hA hz1 hz2 => ?_⟩
  have A0 : 0 ≤ A := le_trans (le_trans zero_le_one (le_max_left _ _)) hA
  have ht : z * Real.exp (A / 2) ≤ 1 := by
    have := mul_pos z0 (Real.exp_pos (A / 2)); linarith
  have z4 : z ≤ 1 / 4 := hz1.trans (by rw [div_le_div_iff₀ (by positivity) (by norm_num)]; linarith)
  have ne : Nonempty (Fin (2 * c)) := ⟨⟨0, by have := NeZero.pos c; omega⟩⟩
  have sh := hfam_summable z0 (by linarith) A0
  have diag : ∀ x, 2 * d * Gam c x x ≤ γ := fun x => by
    rw [hγ]; exact mul_le_mul_of_nonneg_left (Gam_diag x) (by linarith)
  have pG : ∀ u : Fin (2 * c) → ℝ, 0 ≤ ∑ y, ∑ y', u y * u y' * (2 * d * Gam c y y') := fun u => by
    have h := mul_nonneg (by linarith : 0 ≤ 2 * d) (Gam_nonneg u)
    simp only [Finset.mul_sum] at h
    exact h.trans_eq (Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring)
  have hp : ∀ m, 0 < hfam z A m := hfam_pos z0 A
  have sP := summable_prod_sites (S := Fin (2 * c)) (f := fun _ => hfam z A) (fun _ m => (hp m).le) fun _ => sh
  constructor
  · -- F₀ ≤ 2, F₁ ≥ 2 c z e^{-γ/2}
    have f0 : cellF (fun y y' => 2 * d * Gam c y y') (fun _ : Fin (2 * c) => hfam z A) 0 ≤ 2 := by
      have s1 := hasSum_pi (ι := Fin (2 * c)) (fun _ => hfam z A) (fun _ => ∑' m, hfam z A m)
        (fun _ m => (hp m).le) fun _ => sh.hasSum
      have h1 : cellF (fun y y' => 2 * d * Gam c y y') (fun _ : Fin (2 * c) => hfam z A) 0 ≤
          ∏ _i : Fin (2 * c), ∑' m, hfam z A m := by
        rw [cellF_eq, ← s1.tsum_eq]
        refine (cellF_term_summable (fun _ m => (hp m).le) (fun _ => sh) pG 0).tsum_le_tsum (fun q => ?_) s1.summable
        have q0 : 0 ≤ ∏ i, hfam z A (q i) := Finset.prod_nonneg fun i _ => (hp _).le
        split_ifs
        · refine mul_le_of_le_one_right q0 (Real.exp_le_one_iff.2 ?_)
          have := pG fun y => q y
          linarith
        · exact q0
      refine h1.trans ?_
      rw [Finset.prod_const, card_univ, Fintype.card_fin]
      have h2 : ∑' m, hfam z A m ≤ Real.exp (8 / 3 * z) :=
        (hfam_tsum_le z0 z4 A0).trans (by have := Real.add_one_le_exp (8 / 3 * z); linarith)
      refine (pow_le_pow_left₀ (tsum_nonneg fun m => (hp m).le) h2 _).trans ?_
      rw [← Real.exp_nat_mul, ← Real.le_log_iff_exp_le (by norm_num)]
      have h3 : z * (8 * c) ≤ 1 := by rwa [le_div_iff₀ (by positivity)] at hz1
      have := Real.log_two_gt_d9
      push_cast; nlinarith
    have f1 : 2 * c * (z * Real.exp (-γ / 2)) ≤
        cellF (fun y y' => 2 * d * Gam c y y') (fun _ : Fin (2 * c) => hfam z A) 1 := by
      have s1 := cellF_term_summable (G := fun y y' => 2 * d * Gam c y y') (fun _ m => (hp m).le)
        (fun _ : Fin (2 * c) => sh) pG 1
      have inj : Function.Injective fun y : Fin (2 * c) => (Pi.single y 1 : Fin (2 * c) → ℤ) := by
        intro y y' h
        by_contra hne
        have := congrFun h y
        simp [hne] at this
      rw [cellF_eq]
      refine le_trans ?_ (s1.sum_le_tsum (univ.image fun y : Fin (2 * c) => (Pi.single y 1 : Fin (2 * c) → ℤ))
        fun q _ => by split_ifs; exacts [cellT_nonneg (fun _ m => (hp m).le) q, le_rfl])
      rw [Finset.sum_image fun y _ y' _ h => inj h]
      have : ∑ _y : Fin (2 * c), z * Real.exp (-γ / 2) = 2 * c * (z * Real.exp (-γ / 2)) := by
        rw [Finset.sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]; push_cast; ring
      rw [← this]
      refine Finset.sum_le_sum fun y _ => ?_
      rw [ite_eq_left (by simp), cellT]
      have p1 : ∏ x, hfam z A ((Pi.single y 1 : Fin (2 * c) → ℤ) x) = z := by
        rw [Finset.prod_eq_single y (fun x _ hx => by simp [hx, hfam]) (by simp)]
        simp [hfam]
      have p2 : ∑ x, ∑ x', (((Pi.single y 1 : Fin (2 * c) → ℤ) x : ℤ) : ℝ) *
          ((Pi.single y 1 : Fin (2 * c) → ℤ) x' : ℤ) * (2 * d * Gam c x x') = 2 * d * Gam c y y := by
        rw [Finset.sum_eq_single y (fun x _ hx => by simp [hx]) (by simp),
          Finset.sum_eq_single y (fun x _ hx => by simp [hx]) (by simp)]
        simp
      rw [p1, p2]
      refine mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 ?_) z0.le
      have := diag y; linarith
    have h2 : 6 * z * 2 ≤ 2 * c * (z * Real.exp (-γ / 2)) := by
      have h3 : Real.exp (γ / 2) * Real.exp (-γ / 2) = 1 := by rw [← Real.exp_add]; ring_nf; exact Real.exp_zero
      have h4 := mul_le_mul_of_nonneg_right hg (Real.exp_pos (-γ / 2)).le
      have h5 : 6 ≤ c * Real.exp (-γ / 2) := by rw [mul_assoc, h3] at h4; linarith
      nlinarith
    calc _ ≤ 6 * z * 2 := mul_le_mul_of_nonneg_left f0 (by linarith)
      _ ≤ _ := h2.trans f1
  · intro m hm
    simp only [cellF_block]
    have h := one_step (B := Fin (2 * c)) (G := fun y y' => 2 * d * Gam c y y') (h := hfam z A) (m := m)
      (γ := γ) (A := A) (s := 2 * d * (2 * c * (1 + rowMM c))) hp (hfam_conc z0 A0 ht) (hfam_curv z0)
      (fun x y => by rw [Gam_symm]) diag
      (fun u => by
        refine (pG u).trans_eq (Finset.sum_congr rfl fun x _ => ?_)
        rw [app, Finset.mul_sum]; exact Finset.sum_congr rfl fun y _ => by ring)
      (fun x => by rw [← Finset.mul_sum, Gam_row]) sP hm
    refine h.trans (mul_le_mul_of_nonneg_right ?_ ?_)
    · rw [Fintype.card_fin, ← hD]
      obtain ⟨A', hA'⟩ : ∃ A', A' = max (A - 1) (max 1 (Real.log (2 * D))) := ⟨_, rfl⟩
      have a1 : A - 1 ≤ A' := by rw [hA']; exact le_max_left _ _
      have a2 : Real.log (2 * D) ≤ A' := by rw [hA']; exact (le_max_right _ _).trans (le_max_right _ _)
      rw [← hA']
      have b1 : 2 * D ≤ Real.exp A' := (Real.log_le_iff_le_exp (by positivity)).1 a2
      have b2 : (((2 * c : ℕ) : ℝ) ^ 2)⁻¹ * Real.exp (A + γ) ≤ Real.exp A' / 2 := by
        have e1 : Real.exp (A + γ) = Real.exp A * (Real.exp (γ / 2) ^ 2) := by
          rw [← Real.exp_nat_mul, ← Real.exp_add]; congr 1; push_cast; ring
        have e2 : Real.exp A ≤ Real.exp A' * Real.exp 1 := by
          rw [← Real.exp_add]; exact Real.exp_le_exp.2 (by linarith)
        have e3 : Real.exp (γ / 2) ^ 2 ≤ (c / 6) ^ 2 :=
          pow_le_pow_left₀ (Real.exp_pos _).le (by linarith) 2
        have e4 : Real.exp 1 ≤ 3 := by have := Real.exp_one_lt_d9; linarith
        rw [inv_mul_le_iff₀ (by push_cast; positivity), e1]
        calc _ ≤ (Real.exp A' * 3) * (c / 6) ^ 2 :=
              mul_le_mul (e2.trans (mul_le_mul_of_nonneg_left e4 (Real.exp_pos _).le)) e3 (by positivity) (by positivity)
          _ ≤ _ := by push_cast; nlinarith [mul_nonneg (Real.exp_pos A').le (sq_nonneg (c:ℝ))]
      linarith
    · exact mul_nonneg (tsum_nonneg (blockWm_nonneg hp _)) (tsum_nonneg (blockWm_nonneg hp _))

end Schmid.Scale
