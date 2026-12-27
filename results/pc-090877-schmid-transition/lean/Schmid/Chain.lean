import Schmid.Density

/-!
# Chains on the circle, in a coordinate in which they are quasi-uniform

`X : ℤ → ℝ` is the lift of the chain, `X (k+P) = X k + 1`, with gaps between `c₂/P` and `C₂/P`.  The test
gives to the point `k` the mass of the density on `[X k, X (k+1))`.
-/

namespace Schmid.Scale

open Finset Schmid.Kernel

set_option linter.unusedSectionVars false

/-- The lift of a quasi-uniform chain of `P` points. -/
def IsChain (P : ℕ) (c₂ C₂ : ℝ) (X : ℤ → ℝ) : Prop :=
  (∀ k, X (k + P) = X k + 1) ∧ ∀ k, c₂ / P ≤ X (k + 1) - X k ∧ X (k + 1) - X k ≤ C₂ / P

/-- Masses of the test between consecutive points. -/
noncomputable def chainTest (P : ℕ) (F : ℝ → ℝ) (X : ℤ → ℝ) (k : ZMod P) : ℝ :=
  F (X ((k.val : ℤ) + 1)) - F (X (k.val : ℤ))

/-- The cell of a point of the circle. -/
noncomputable def cel (M : ℕ) (x : ℝ) : ZMod M := ((⌊M * Int.fract x⌋₊ : ℕ) : ZMod M)

/-- Its offset. -/
noncomputable def cof (M : ℕ) (x : ℝ) : ℝ := M * Int.fract x - ((⌊M * Int.fract x⌋₊ : ℕ) : ℝ)

section cells
variable {M : ℕ} [NeZero M]

omit [NeZero M] in
lemma cof_mem (x : ℝ) : 0 ≤ cof M x ∧ cof M x < 1 := by
  have h : 0 ≤ (M:ℝ) * Int.fract x := mul_nonneg (Nat.cast_nonneg _) (Int.fract_nonneg _)
  have h1 := Nat.floor_le h
  have h2 := Nat.lt_floor_add_one ((M:ℝ) * Int.fract x)
  unfold cof; constructor <;> linarith

lemma cel_val (x : ℝ) : (cel M x).val = ⌊M * Int.fract x⌋₊ := by
  have hM : (0:ℝ) < M := by exact_mod_cast NeZero.pos M
  refine ZMod.val_cast_of_lt ((Nat.floor_lt (mul_nonneg hM.le (Int.fract_nonneg _))).2 ?_)
  have := Int.fract_lt_one x; nlinarith

lemma cel_add_cof (x : ℝ) : ((cel M x).val : ℝ) + cof M x = M * Int.fract x := by
  rw [cel_val, cof]; ring

lemma cel_eq_iff (x : ℝ) (i : ZMod M) :
    cel M x = i ↔ ∃ z : ℤ, (i.val : ℝ) / M ≤ x - z ∧ x - z < ((i.val : ℝ) + 1) / M := by
  have hM : (0:ℝ) < M := by exact_mod_cast NeZero.pos M
  constructor
  · rintro rfl
    have h1 := cof_mem (M := M) x
    have h2 := cel_add_cof (M := M) x
    refine ⟨⌊x⌋, ?_, ?_⟩
    · rw [div_le_iff₀ hM, Int.self_sub_floor]; linarith
    · rw [lt_div_iff₀ hM, Int.self_sub_floor]; linarith
  · rintro ⟨z, h1, h2⟩
    have hi : ((i.val : ℝ) + 1) ≤ M := by exact_mod_cast ZMod.val_lt i
    have h3 : 0 ≤ x - z := le_trans (by positivity) h1
    have h4 : x - z < 1 := h2.trans_le ((div_le_one hM).2 hi)
    have hz : ⌊x⌋ = z := Int.floor_eq_iff.2 ⟨by linarith, by linarith⟩
    rw [div_le_iff₀ hM] at h1
    rw [lt_div_iff₀ hM] at h2
    have h5 : ⌊(M:ℝ) * Int.fract x⌋₊ = i.val := by
      rw [Nat.floor_eq_iff (mul_nonneg hM.le (Int.fract_nonneg _)), ← Int.self_sub_floor, hz]
      constructor <;> linarith
    unfold cel; rw [h5, ZMod.natCast_zmod_val]
end cells

section chain
variable {P : ℕ} [NeZero P] {c₂ C₂ : ℝ} {X : ℤ → ℝ}

lemma P_pos (P : ℕ) [NeZero P] : (0:ℝ) < P := by exact_mod_cast NeZero.pos P

omit [NeZero P] in
lemma chain_mul (h : IsChain P c₂ C₂ X) (k t : ℤ) : X (k + t * P) = X k + t := by
  induction t using Int.induction_on with
  | zero => simp
  | succ n ih =>
    rw [show k + ((n:ℤ) + 1) * P = k + n * P + P by ring, h.1, ih]; push_cast; ring
  | pred n ih =>
    have := h.1 (k + (-(n:ℤ) - 1) * P)
    rw [show k + (-(n:ℤ) - 1) * P + P = k + -n * P by ring, ih] at this
    push_cast at this ⊢; linarith

omit [NeZero P] in
lemma chain_sep (h : IsChain P c₂ C₂ X) (k : ℤ) : ∀ n : ℕ, n * (c₂ / P) ≤ X (k + n) - X k := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    have := (h.2 (k + n)).1
    push_cast; rw [← add_assoc]; linarith

lemma chain_dist (h : IsChain P c₂ C₂ X) (hc : 0 < c₂) {k l : ℤ} (hkl : k ≠ l) :
    c₂ / P ≤ |X k - X l| := by
  have hg : 0 < c₂ / P := div_pos hc (P_pos P)
  wlog hlt : l < k generalizing k l
  · rw [abs_sub_comm]; exact this hkl.symm (by omega)
  obtain ⟨n, hn⟩ : ∃ n : ℕ, k = l + (n + 1 : ℕ) := ⟨(k - l - 1).toNat, by omega⟩
  have h1 := chain_sep h l (n + 1)
  rw [← hn] at h1
  have h2 : c₂ / P ≤ ((n + 1 : ℕ) : ℝ) * (c₂ / P) := le_mul_of_one_le_left hg.le (by push_cast; linarith [Nat.cast_nonneg (α := ℝ) n])
  exact (h2.trans h1).trans (le_abs_self _)

lemma chain_mono (h : IsChain P c₂ C₂ X) (hc : 0 < c₂) : StrictMono X :=
  strictMono_int_of_lt_succ fun k => by
    have := (h.2 k).1; have := div_pos hc (P_pos P); linarith

/-- `κ y` is the first point not before `y`. -/
lemma exists_first (h : IsChain P c₂ C₂ X) (hc : 0 < c₂) :
    ∃ κ : ℝ → ℤ, ∀ y k, κ y ≤ k ↔ y ≤ X k := by
  have hX := chain_mono h hc
  have key : ∀ y, ∃ m : ℤ, ∀ k, m ≤ k ↔ y ≤ X k := by
    intro y
    obtain ⟨t, ht⟩ := exists_int_lt (y - X 0)
    obtain ⟨s, hs⟩ := exists_int_ge (y - X 0)
    have e1 := chain_mul h 0 t
    have e2 := chain_mul h 0 s
    rw [zero_add] at e1 e2
    obtain ⟨m, hm1, hm2⟩ := Int.exists_least_of_bdd (P := fun k => y ≤ X k)
      ⟨t * P, fun z hz => by
        by_contra hcon
        push Not at hcon
        have := hX hcon; linarith⟩ ⟨s * P, by linarith⟩
    exact ⟨m, fun k => ⟨fun hk => hm1.trans (hX.monotone hk), fun hk => hm2 k hk⟩⟩
  choose κ hκ using key
  exact ⟨κ, hκ⟩

variable {κ : ℝ → ℤ}

lemma first_spec (h : IsChain P c₂ C₂ X) (hκ : ∀ y k, κ y ≤ k ↔ y ≤ X k) (y : ℝ) :
    y ≤ X (κ y) ∧ X (κ y) < y + C₂ / P := by
  have h1 := (hκ y (κ y)).1 le_rfl
  have h2 : ¬ y ≤ X (κ y - 1) := fun hy => by have := (hκ y _).2 hy; omega
  have h3 := (h.2 (κ y - 1)).2
  rw [sub_add_cancel] at h3
  exact ⟨h1, by push Not at h2; linarith⟩

lemma first_add_one (h : IsChain P c₂ C₂ X) (hκ : ∀ y k, κ y ≤ k ↔ y ≤ X k) (y : ℝ) :
    κ (y + 1) = κ y + P := by
  apply le_antisymm
  · rw [hκ, h.1]; have := (hκ y (κ y)).1 le_rfl; linarith
  · have h1 := (hκ (y + 1) (κ (y + 1))).1 le_rfl
    have h2 := h.1 (κ (y + 1) - P)
    rw [sub_add_cancel] at h2
    have := (hκ y (κ (y + 1) - P)).2 (by linarith)
    omega

lemma sum_Ico_tele (G : ℤ → ℝ) (a b : ℤ) (hab : a ≤ b) : ∑ m ∈ Ico a b, (G (m + 1) - G m) = G b - G a := by
  induction b, hab using Int.leInduction with
  | base => simp
  | succ b hb ih =>
    have : Ico a (b + 1) = insert b (Ico a b) := by ext x; simp only [mem_Ico, mem_insert]; omega
    rw [this, Finset.sum_insert (by simp), ih]; ring

/-- The cell sums of the test of the chain are the masses of the step function `F ∘ X ∘ κ`. -/
lemma push_chain (h : IsChain P c₂ C₂ X) (hc : 0 < c₂) (hκ : ∀ y k, κ y ≤ k ↔ y ≤ X k) {F : ℝ → ℝ} {W v₀ : ℝ}
    (hF : IsTest F W v₀) (M : ℕ) [NeZero M] :
    pushR (fun k : ZMod P => cel M (X (k.val : ℤ))) (chainTest P F X) = mass M fun y => F (X (κ y)) := by
  have hM := P_pos M
  have hX := chain_mono h hc
  funext i
  have mono : ∀ y y', y ≤ y' → κ y ≤ κ y' := fun y y' hy => (hκ _ _).2 (hy.trans ((hκ _ _).1 le_rfl))
  have h01 : (i.val : ℝ) / M ≤ ((i.val : ℝ) + 1) / M := div_le_div_of_nonneg_right (by linarith) hM.le
  have hi : ((i.val : ℝ) + 1) ≤ M := by exact_mod_cast ZMod.val_lt i
  have len : κ (((i.val : ℝ) + 1) / M) ≤ κ ((i.val : ℝ) / M) + P := by
    rw [← first_add_one h hκ]; apply mono
    rw [add_div]
    have : 1 / (M:ℝ) ≤ 1 := (div_le_one hM).2 (by have : 0 ≤ (i.val:ℝ) := by positivity
                                                  linarith)
    linarith
  have hR : ∀ m : ℤ, F (X (m + 1)) - F (X m) = chainTest P F X (m : ZMod P) := by
    intro m
    have hv : (((m : ZMod P).val : ℕ) : ℤ) = m % P := ZMod.val_intCast m
    have e : m = m % P + (m / P) * P := by have := Int.emod_add_mul_ediv m P; linarith
    unfold chainTest
    rw [hv]
    conv_lhs => rw [e]
    rw [show m % P + m / P * P + 1 = m % P + 1 + m / P * P by ring, chain_mul h, chain_mul h,
      hF.add_int, hF.add_int]; ring
  unfold mass
  rw [← sum_Ico_tele (fun m => F (X m)) _ _ (mono _ _ h01)]
  unfold pushR
  rw [← Finset.sum_filter]
  symm
  refine Finset.sum_bij (fun m _ => (m : ZMod P)) (fun m hm => ?_) (fun m hm m' hm' he => ?_) (fun k hk => ?_)
    fun m _ => hR m
  · rw [mem_Ico, hκ] at hm
    have h2 : X m < ((i.val : ℝ) + 1) / M := by
      by_contra hcon; push Not at hcon; have := (hκ _ _).2 hcon; omega
    rw [mem_filter]
    refine ⟨mem_univ _, (cel_eq_iff _ _).2 ⟨-(m / P), ?_⟩⟩
    have hv : (((m : ZMod P).val : ℕ) : ℤ) = m + (-(m / P)) * P := by
      rw [ZMod.val_intCast m]; have := Int.emod_add_mul_ediv m P; linarith
    rw [hv, chain_mul h]
    constructor <;> [linarith; linarith]
  · rw [mem_Ico] at hm hm'
    have := (ZMod.intCast_eq_intCast_iff_dvd_sub m m' P).1 he
    obtain ⟨t, ht⟩ := this
    have hP : (0:ℤ) < P := by exact_mod_cast NeZero.pos P
    have t1 : t < 1 := by by_contra hcon; push Not at hcon; nlinarith
    have t2 : -1 < t := by by_contra hcon; push Not at hcon; nlinarith
    obtain rfl : t = 0 := by omega
    omega
  · rw [mem_filter] at hk
    obtain ⟨z, h1, h2⟩ := (cel_eq_iff _ _).1 hk.2
    have e := chain_mul h (k.val : ℤ) (-z)
    push_cast at e
    refine ⟨(k.val : ℤ) + (-z) * P, ?_, ?_⟩
    · rw [mem_Ico]
      constructor
      · rw [hκ, e]; linarith
      · by_contra hcon; push Not at hcon
        rw [hκ, e] at hcon; linarith
    · push_cast; rw [ZMod.natCast_self, mul_zero, add_zero, ZMod.natCast_zmod_val]

lemma step_test (h : IsChain P c₂ C₂ X) (hκ : ∀ y k, κ y ≤ k ↔ y ≤ X k) {F : ℝ → ℝ} {W v₀ : ℝ}
    (hF : IsTest F W v₀) (y : ℝ) : |F (X (κ y)) - F y| ≤ W * (C₂ / P) := by
  obtain ⟨h1, h2⟩ := first_spec h hκ y
  refine (hF.1 _ _).trans (mul_le_mul_of_nonneg_left ?_ hF.nonneg)
  rw [abs_of_nonneg (by linarith)]; linarith

lemma every_cell (h : IsChain P c₂ C₂ X) (hκ : ∀ y k, κ y ≤ k ↔ y ≤ X k) (M : ℕ) [NeZero M]
    (hg : C₂ / P ≤ 1 / M) (i : ZMod M) : ∃ k : ZMod P, cel M (X (k.val : ℤ)) = i := by
  obtain ⟨h1, h2⟩ := first_spec h hκ ((i.val : ℝ) / M)
  obtain ⟨m, hm⟩ : ∃ m, m = κ ((i.val : ℝ) / M) := ⟨_, rfl⟩
  rw [← hm] at h1 h2
  refine ⟨(m : ZMod P), (cel_eq_iff _ _).2 ⟨-(m / P), ?_⟩⟩
  have hv : (((m : ZMod P).val : ℕ) : ℤ) = m + (-(m / P)) * P := by
    rw [ZMod.val_intCast m]; have := Int.emod_add_mul_ediv m P; linarith
  rw [hv, chain_mul h, add_div]
  constructor <;> linarith

lemma chain_far (h : IsChain P c₂ C₂ X) (hc : 0 < c₂) {k l : ZMod P} (hkl : k ≠ l) (z : ℤ) :
    c₂ / P ≤ |X (k.val : ℤ) - X (l.val : ℤ) - z| := by
  have e := chain_mul h (l.val : ℤ) z
  rw [show X (k.val : ℤ) - X (l.val : ℤ) - z = X (k.val : ℤ) - X ((l.val : ℤ) + z * P) by rw [e]; ring]
  refine chain_dist h hc fun he => hkl ?_
  have := congrArg (fun m : ℤ => (m : ZMod P)) he
  push_cast at this
  rwa [ZMod.natCast_self, mul_zero, add_zero, ZMod.natCast_zmod_val, ZMod.natCast_zmod_val] at this
end chain

lemma abs_sin_int (t : ℝ) (z : ℤ) : |Real.sin (Real.pi * (t - z))| = |Real.sin (Real.pi * t)| := by
  rw [show Real.pi * (t - z) = Real.pi * t - z * Real.pi by ring, Real.sin_sub_int_mul_pi, abs_mul]
  simp

lemma sin_ne {t : ℝ} (h : ∀ z : ℤ, t ≠ z) : Real.sin (Real.pi * t) ≠ 0 := by
  intro h0
  obtain ⟨n, hn⟩ := Real.sin_eq_zero_iff.1 h0
  apply h n
  have := Real.pi_pos.ne'
  exact mul_left_cancel₀ this (by linarith)

/-- `Λ_M(M(x - y)) = -log(M/π) - log|sin π(x-y)|`. -/
lemma LamP_cell (M : ℕ) [NeZero M] (x y : ℝ) (h : ∀ z : ℤ, x - y ≠ z) :
    LamP M ((((cel M x).val : ℝ) + cof M x) - (((cel M y).val : ℝ) + cof M y)) =
      -Real.log |Real.sin (Real.pi * (x - y))| - Real.log (M / Real.pi) := by
  have hM := P_pos M
  rw [cel_add_cof, cel_add_cof, LamP]
  rw [show Real.pi * (M * Int.fract x - M * Int.fract y) / M = Real.pi * (x - y - ((⌊x⌋ - ⌊y⌋ : ℤ) : ℝ)) by
    rw [← Int.self_sub_floor, ← Int.self_sub_floor]; push_cast; field_simp; ring]
  have h1 : Real.sin (Real.pi * (x - y - ((⌊x⌋ - ⌊y⌋ : ℤ) : ℝ))) ≠ 0 := sin_ne fun z hz =>
    h (z + (⌊x⌋ - ⌊y⌋)) (by push_cast at hz ⊢; linarith)
  rw [Real.log_mul (by positivity) h1, ← Real.log_abs (Real.sin _), abs_sin_int]; ring

/-- The bound for the free variance at fixed `N`. -/
lemma ringB_le (N : ℕ) [NeZero N] : ∃ R : ℝ, 0 ≤ R ∧ ∀ {d : ℝ}, 0 ≤ d → ∀ (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ),
    IsSmooth K a → kNorm a ≤ 1 / 48 → ∀ (u : ZMod N → ℝ) (m : ℝ), (∀ i, |u i| ≤ m) →
    ringB N d K u u ≤ d * R * m ^ 2 := by
  refine ⟨2 * ∑ i : ZMod N, ∑ j : ZMod N, (|ringK N i j| + 1), by positivity, fun hd K a hK hk u m hu => ?_⟩
  rw [ringB_form, show ∀ d : ℝ, d * (2 * ∑ i : ZMod N, ∑ j : ZMod N, (|ringK N i j| + 1)) * m ^ 2 =
    2 * d * ∑ i : ZMod N, ∑ j : ZMod N, m ^ 2 * (|ringK N i j| + 1) by
      intro d; simp only [← Finset.mul_sum]; ring]
  refine mul_le_mul_of_nonneg_left (Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_) (by linarith)
  have h1 := smooth_bound hK ((i.val : ℝ) / N) ((j.val : ℝ) / N)
  have m0 := (abs_nonneg _).trans (hu i)
  calc _ ≤ |u i * u j * (ringK N i j + K (i.val / N) (j.val / N))| := le_abs_self _
    _ = |u i| * |u j| * |ringK N i j + K (i.val / N) (j.val / N)| := by rw [abs_mul, abs_mul]
    _ ≤ (m * m) * (|ringK N i j| + 1) := by
        refine mul_le_mul (mul_le_mul (hu i) (hu j) (abs_nonneg _) m0) ((abs_add_le _ _).trans ?_)
          (abs_nonneg _) (mul_nonneg m0 m0)
        linarith
    _ = _ := by ring

end Schmid.Scale
