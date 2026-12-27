import Schmid.DualTest
import Schmid.Superconducting

/-!
# Theorem 9.5, step 4: the dual ring is frozen on large scales

`dual_small` : let `0 < α < 1` and let `RingFreeze α` (Corollary 8.3) hold.  For the ring of `n` sites with covariance
`2α C_n` and even site functions between `e^{∓Λ} e^{-s m²}`, `0 < s ≤ s₁`, the variance of the test `vt n J` tends to `0` as
`J → ∞`, uniformly in `n ≥ 8J`, `s` and the site functions.
-/

namespace Schmid.Disc

open Finset Real Schmid.Kernel Schmid.Scale

/-- Cells of `S₀` in the coordinate `x`. -/
lemma emb_win {c N n : ℕ} [NeZero c] [NeZero N] (x : Idx c N (n + 1)) {s : ℝ} (h0 : 0 ≤ s) (h1 : s ≤ 1) :
    1 / (4 * (N:ℝ)) ≤ (((emb c N (n + 1) x).val:ℝ) + s) / (lev c N (n + 1) : ℕ) ∧
    (((emb c N (n + 1) x).val:ℝ) + s) / (lev c N (n + 1) : ℕ) ≤ 1 - 1 / (4 * N) := by
  obtain ⟨a, b⟩ := emb_range n x
  have a' : (lev c N (n + 1) : ℝ) ≤ 4 * N * (emb c N (n + 1) x).val := by exact_mod_cast a
  have b' : 4 * (N:ℝ) * ((emb c N (n + 1) x).val + 1) + lev c N (n + 1) ≤ 4 * N * lev c N (n + 1) := by exact_mod_cast b
  have R0 : (0:ℝ) < lev c N (n + 1) := by exact_mod_cast lev_pos (c := c) (N := N) (n + 1)
  have N0 : (0:ℝ) < N := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne N)
  generalize ((emb c N (n + 1) x).val : ℝ) = v at *
  generalize (lev c N (n + 1) : ℝ) = R at *
  constructor
  · rw [div_le_div_iff₀ (by positivity) R0]; nlinarith
  · rw [div_le_iff₀ R0, sub_mul, one_mul, div_mul_eq_mul_div, one_mul, le_sub_iff_add_le, ← le_sub_iff_add_le', div_le_iff₀ (by positivity)]
    nlinarith

section fixed
variable {n : ℕ} [NeZero n] {ℓ : ℝ} {N : ℕ} [NeZero N]

/-- Pins in the window `1/(4N) ≤ x ≤ 1 - 1/(4N)`. -/
abbrev Win (n : ℕ) [NeZero n] (ℓ : ℝ) (N : ℕ) :=
  {j : ZMod n // j ≠ 0 ∧ 1 / (4 * (N:ℝ)) ≤ Xc n ℓ (tj j) ∧ Xc n ℓ (tj j) ≤ 1 - 1 / (4 * N)}

/-- The cell of a pin. -/
noncomputable def cw (n : ℕ) [NeZero n] (ℓ : ℝ) (N R : ℕ) (k : Win n ℓ N) : ZMod R := (⌊(R:ℝ) * Xc n ℓ (tj k.1)⌋₊ : ℕ)
/-- Its position in the cell. -/
noncomputable def sw (n : ℕ) [NeZero n] (ℓ : ℝ) (N R : ℕ) (k : Win n ℓ N) : ℝ := (R:ℝ) * Xc n ℓ (tj k.1) - ⌊(R:ℝ) * Xc n ℓ (tj k.1)⌋₊

lemma cw_val {R : ℕ} (hR : 0 < R) (k : Win n ℓ N) : (cw n ℓ N R k).val = ⌊(R:ℝ) * Xc n ℓ (tj k.1)⌋₊ := by
  have R0 : (0:ℝ) < R := by exact_mod_cast hR
  refine ZMod.val_cast_of_lt ?_
  have m := Xc_mem n ℓ (tj k.1)
  rw [Nat.floor_lt (by have := m.1; positivity)]
  nlinarith [m.2]

lemma cw_pos {R : ℕ} (hR : 0 < R) (k : Win n ℓ N) : ((cw n ℓ N R k).val:ℝ) + sw n ℓ N R k = R * Xc n ℓ (tj k.1) := by
  rw [cw_val hR, sw]; ring

lemma sw_mem {R : ℕ} (k : Win n ℓ N) : 0 ≤ sw n ℓ N R k ∧ sw n ℓ N R k < 1 := by
  have m := Xc_mem n ℓ (tj k.1)
  have h : 0 ≤ (R:ℝ) * Xc n ℓ (tj k.1) := mul_nonneg (Nat.cast_nonneg _) m.1.le
  have a := Nat.floor_le h
  have b := Nat.lt_floor_add_one ((R:ℝ) * Xc n ℓ (tj k.1))
  unfold sw; constructor <;> linarith

lemma win_sin (k : Win n ℓ N) : 1 / (4 * (N:ℝ) ^ 2) ≤ sin (π * Xc n ℓ (tj k.1)) ^ 2 := by
  refine le_trans (le_of_eq ?_) (sin_ge (δ := 1 / (4 * (N:ℝ))) (by positivity) k.2.2.1 k.2.2.2)
  have N0 : (0:ℝ) < N := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne N)
  field_simp

/-- Pins are separated. -/
lemma win_sep (hℓ : 0 < ℓ) (h4 : 4 * ℓ ≤ n) {R : ℕ} {C : ℝ} (hC : 1 ≤ C) (h2 : ℓ ≤ C * R) (hN : N ≤ R) {k l : Win n ℓ N} (hkl : k ≠ l) (z : ℤ) :
    1 / (4 * π * N ^ 2 * C) ≤ |(R * Xc n ℓ (tj k.1)) - (R * Xc n ℓ (tj l.1)) - z * R| := by
  have pi0 := pi_pos
  have N1 : (1:ℝ) ≤ N := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne N)
  have hN' : (N:ℝ) ≤ R := by exact_mod_cast hN
  have R0 : (0:ℝ) < R := by linarith
  have N2 : (1:ℝ) ≤ (N:ℝ) ^ 2 := one_le_pow₀ N1
  -- ordered pins
  have ord : ∀ k l : Win n ℓ N, tj k.1 < tj l.1 → 1 / (4 * π * N ^ 2 * C) ≤ R * (Xc n ℓ (tj l.1) - Xc n ℓ (tj k.1)) := by
    intro k l h
    have t1 : tj k.1 + 1 ≤ tj l.1 := by
      unfold tj at h ⊢
      have : k.1.val < l.1.val := by exact_mod_cast (sub_lt_sub_iff_right _).1 h
      have : (k.1.val:ℝ) + 1 ≤ l.1.val := by exact_mod_cast this
      linarith
    have := t_le hℓ h4 (tj_abs k.2.1) (tj_abs l.2.1) h.le (δ := 1 / (4 * (N:ℝ) ^ 2)) (by positivity) fun z z1 z2 => by
      refine le_trans (le_of_eq ?_) (sin_ge (δ := 1 / (4 * (N:ℝ))) (by positivity) (k.2.2.1.trans z1) (z2.trans l.2.2.2))
      field_simp
    have x0 : 0 ≤ Xc n ℓ (tj l.1) - Xc n ℓ (tj k.1) := by linarith [Xc_mono hℓ h4 (tj_abs k.2.1) (tj_abs l.2.1) h]
    rw [div_div_eq_mul_div, div_one] at this
    rw [div_le_iff₀ (by positivity)]
    have h3 := mul_le_mul_of_nonneg_right h2 (by positivity : 0 ≤ 4 * π * (N:ℝ) ^ 2 * (Xc n ℓ (tj l.1) - Xc n ℓ (tj k.1)))
    nlinarith
  by_cases hz : z = 0
  · subst hz
    rw [Int.cast_zero, zero_mul, sub_zero, ← mul_sub]
    have tne : tj k.1 ≠ tj l.1 := fun h => hkl (Subtype.ext (ZMod.val_injective n (by unfold tj at h; exact_mod_cast (sub_left_inj.1 h))))
    rcases lt_or_gt_of_ne tne with h | h
    · refine (ord k l h).trans (le_trans (le_of_eq ?_) (neg_le_abs _)); ring
    · exact (ord l k h).trans (le_abs_self _)
  · have z1 : (1:ℝ) ≤ |(z:ℝ)| := by exact_mod_cast Int.one_le_abs hz
    have x1 := k.2.2; have x2 := l.2.2
    have a : |(R * Xc n ℓ (tj k.1)) - (R * Xc n ℓ (tj l.1)) - z * R| = R * |Xc n ℓ (tj k.1) - Xc n ℓ (tj l.1) - z| := by
      rw [show (R * Xc n ℓ (tj k.1)) - (R * Xc n ℓ (tj l.1)) - z * R = R * (Xc n ℓ (tj k.1) - Xc n ℓ (tj l.1) - z) by ring, abs_mul, abs_of_pos R0]
    have b : |Xc n ℓ (tj k.1) - Xc n ℓ (tj l.1)| ≤ 1 - 1 / (2 * N) := by
      have : 1 / (2 * (N:ℝ)) = 1 / (4 * N) + 1 / (4 * N) := by field_simp; norm_num
      rw [this, abs_le]; constructor <;> linarith [x1.1, x1.2, x2.1, x2.2]
    have d : 1 / (2 * (N:ℝ)) ≤ |Xc n ℓ (tj k.1) - Xc n ℓ (tj l.1) - z| := by
      have := abs_sub_abs_le_abs_sub (z:ℝ) (Xc n ℓ (tj k.1) - Xc n ℓ (tj l.1))
      rw [abs_sub_comm (z:ℝ)] at this; linarith
    rw [a]
    have e : 1 / (4 * π * N ^ 2 * C) ≤ 1 / 2 := by
      refine one_div_le_one_div_of_le (by norm_num) ?_
      have := Real.pi_gt_three
      have := mul_le_mul N2 hC (by norm_num) (by positivity)
      nlinarith
    refine e.trans ?_
    calc (1:ℝ) / 2 = N * (1 / (2 * N)) := by field_simp
      _ ≤ _ := mul_le_mul hN' d (by positivity) R0.le

/-- Every cell of the window contains a pin. -/
lemma win_cell (hℓ : 0 < ℓ) (h4 : 4 * ℓ ≤ n) {R : ℕ} [NeZero R] (h1 : (R:ℝ) ≤ ℓ) (i : ZMod R)
    (w1 : 1 / (4 * (N:ℝ)) ≤ (i.val:ℝ) / R) (w2 : ((i.val:ℝ) + 1) / R ≤ 1 - 1 / (4 * N)) : ∃ k : Win n ℓ N, cw n ℓ N R k = i := by
  have pi0 := pi_pos
  have hR : 0 < R := NeZero.pos R
  have R0 : (0:ℝ) < R := by exact_mod_cast hR
  have n0 : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
  have N0 : (0:ℝ) < N := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne N)
  have d0 : 0 < 1 / (4 * (N:ℝ)) := by positivity
  have le01 : (i.val:ℝ) / R ≤ ((i.val:ℝ) + 1) / R := div_le_div_of_nonneg_right (by linarith) R0.le
  have g := tm_ge n0 (B_ge hℓ h4) (d0.trans_le w1) le01 (by linarith)
  rw [show (n:ℝ) / (n / (π * ℓ)) = π * ℓ by field_simp, ← sub_div, add_sub_cancel_left, mul_one_div] at g
  have g1 : 1 < π * ℓ / R := by rw [one_lt_div R0]; nlinarith [Real.pi_gt_three]
  have r0 := tm_range (B := n / (π * ℓ)) n0 ((i.val:ℝ) / R)
  have r1 := tm_range (B := n / (π * ℓ)) n0 (((i.val:ℝ) + 1) / R)
  set T0 := tm n (n / (π * ℓ)) ((i.val:ℝ) / R) with hT0
  set T1 := tm n (n / (π * ℓ)) (((i.val:ℝ) + 1) / R) with hT1
  have p0 : 0 < T0 + n / 2 := by linarith [r0.1]
  have j1 := Nat.le_ceil (T0 + (n:ℝ) / 2)
  have j2 := Nat.ceil_lt_add_one p0.le
  set j := ⌈T0 + (n:ℝ) / 2⌉₊ with hj
  have jn : j < n := by
    have : (j:ℝ) < n := by linarith [r1.2]
    exact_mod_cast this
  have jv : (j : ZMod n).val = j := ZMod.val_cast_of_lt jn
  have j0 : (j : ZMod n) ≠ 0 := fun h => by
    have : j = 0 := by rw [← jv, h, ZMod.val_zero]
    rw [this, Nat.cast_zero] at j1; linarith
  have tv : tj (j : ZMod n) = j - n / 2 := by unfold tj; rw [jv]
  have ta := tj_abs j0
  have X1 : (i.val:ℝ) / R ≤ Xc n ℓ (tj (j : ZMod n)) := by
    by_contra hc
    push Not at hc
    have := t_ge' hℓ h4 ta (by linarith) hc.le
    have q : 0 < π * ℓ * ((i.val:ℝ) / R - Xc n ℓ (tj (j : ZMod n))) := mul_pos (by positivity) (by linarith)
    rw [← hT0, tv] at this
    rw [tv] at q
    linarith
  have X2 : Xc n ℓ (tj (j : ZMod n)) < ((i.val:ℝ) + 1) / R := by
    by_contra hc
    push Not at hc
    have := t_ge hℓ h4 ta (lt_of_lt_of_le (d0.trans_le w1) le01) hc
    have q : 0 ≤ π * ℓ * (Xc n ℓ (tj (j : ZMod n)) - ((i.val:ℝ) + 1) / R) := mul_nonneg (by positivity) (by linarith)
    rw [← hT1, tv] at this
    rw [tv] at q
    linarith
  let k : Win n ℓ N := ⟨j, j0, w1.trans X1, X2.le.trans w2⟩
  refine ⟨k, ZMod.val_injective R ?_⟩
  rw [cw_val hR]
  rw [div_le_iff₀ R0] at X1
  rw [lt_div_iff₀ R0] at X2
  exact (Nat.floor_eq_iff (mul_nonneg R0.le (Xc_mem _ _ _).1.le)).2 ⟨by linarith, by linarith⟩

/-- The test lives in `1/4 ≤ x ≤ 3/4`. -/
lemma vt_mid {J : ℕ} (J0 : 0 < J) (hJ : 8 * J ≤ n) {j : ZMod n} (h : vt n J j ≠ 0) :
    j ≠ 0 ∧ 1 / 4 ≤ Xc n (2 * J) (tj j) ∧ Xc n (2 * J) (tj j) ≤ 3 / 4 := by
  obtain ⟨h0, h1⟩ := vt_supp hJ h
  have J1 : (1:ℝ) ≤ J := by exact_mod_cast J0
  have h4 : 4 * (2 * (J:ℝ)) ≤ n := by have : (8:ℝ) * J ≤ n := by exact_mod_cast hJ
                                      linarith
  obtain ⟨a, b⟩ := abs_le.1 h1
  have ta := tj_abs h0
  refine ⟨h0, ?_, ?_⟩
  · by_contra hc
    push Not at hc
    have := t_ge' (x := 1 / 2) (by positivity) h4 ta (by norm_num) (by linarith)
    rw [tm_half] at this
    have h5 := mul_le_mul_of_nonneg_left (by linarith : 1 / 4 ≤ 1 / 2 - Xc n (2 * J) (tj j)) (by positivity : 0 ≤ π * (2 * (J:ℝ)))
    nlinarith [mul_le_mul_of_nonneg_right Real.pi_gt_d2.le (by linarith : (0:ℝ) ≤ J)]
  · by_contra hc
    push Not at hc
    have := t_ge (x := 1 / 2) (by positivity) h4 ta (by norm_num) (by linarith)
    rw [tm_half] at this
    have h5 := mul_le_mul_of_nonneg_left (by linarith : 1 / 4 ≤ Xc n (2 * J) (tj j) - 1 / 2) (by positivity : 0 ≤ π * (2 * (J:ℝ)))
    nlinarith [mul_le_mul_of_nonneg_right Real.pi_gt_d2.le (by linarith : (0:ℝ) ≤ J)]

/-- Masses of the test in the cells. -/
lemma vt_mass {J : ℕ} (J0 : 0 < J) (hJ : 8 * J ≤ n) {R : ℕ} [NeZero R] (h1 : (R:ℝ) ≤ 2 * J) (i : ZMod R) :
    |pushR (cw n (2 * J) N R) (fun k => vt n J k.1) i| ≤ 16 / R := by
  classical
  have pi0 := pi_pos
  have hR : 0 < R := NeZero.pos R
  have R0 : (0:ℝ) < R := by exact_mod_cast hR
  have J1 : (0:ℝ) < J := by exact_mod_cast J0
  have h4 : 4 * (2 * (J:ℝ)) ≤ n := by have : (8:ℝ) * J ≤ n := by exact_mod_cast hJ
                                      linarith
  set S : Finset (Win n (2 * J) N) := univ.filter fun k => cw n (2 * J) N R k = i ∧ vt n J k.1 ≠ 0 with hS
  have e : pushR (cw n (2 * J) N R) (fun k => vt n J k.1) i = ∑ k ∈ S, vt n J k.1 := by
    unfold pushR
    rw [hS, sum_filter]
    refine sum_congr rfl fun k _ => ?_
    by_cases h : cw n (2 * J) N R k = i
    · by_cases h' : vt n J k.1 = 0
      · rw [ite_eq_left h, ite_eq_right (fun hh => hh.2 h')]; exact h'
      · rw [ite_eq_left h, ite_eq_left ⟨h, h'⟩]
    · rw [ite_eq_right h, ite_eq_right fun hh => h hh.1]
  -- number of pins
  have inj : Function.Injective fun k : Win n (2 * J) N => k.1.val := fun k l h => Subtype.ext (ZMod.val_injective n h)
  have dia : ∀ k ∈ S, ∀ l ∈ S, tj k.1 ≤ tj l.1 → tj l.1 - tj k.1 ≤ 4 * π * J / R := by
    intro k hk l hl hkl
    rw [hS, mem_filter] at hk hl
    obtain ⟨-, a1, a2⟩ := vt_mid J0 hJ hk.2.2
    obtain ⟨-, b1, b2⟩ := vt_mid J0 hJ hl.2.2
    have := t_le (by positivity) h4 (tj_abs k.2.1) (tj_abs l.2.1) hkl (δ := 1 / 2) (by norm_num) fun z z1 z2 => sin_mid (a1.trans z1) (z2.trans b2)
    have c1 := cw_pos hR k; have c2 := cw_pos hR l
    rw [hk.2.1] at c1; rw [hl.2.1] at c2
    have s1 := sw_mem (R := R) k; have s2 := sw_mem (R := R) l
    have x : Xc n (2 * J) (tj l.1) - Xc n (2 * J) (tj k.1) ≤ 1 / R := by rw [le_div_iff₀ R0]; linarith
    refine this.trans ((mul_le_mul_of_nonneg_left x (by positivity)).trans (le_of_eq ?_))
    field_simp; norm_num
  have cd : (S.card:ℝ) ≤ 4 * π * J / R + 1 := by
    rw [← card_image_of_injective S inj]
    refine card_diam _ (by positivity) fun a ha b hb => ?_
    obtain ⟨k, hk, rfl⟩ := mem_image.1 ha
    obtain ⟨l, hl, rfl⟩ := mem_image.1 hb
    have T0 : 0 ≤ 4 * π * J / R := by positivity
    rcases le_total (tj l.1) (tj k.1) with h | h
    · have := dia l hl k hk h
      unfold tj at this; beta_reduce; linarith
    · unfold tj at h; beta_reduce; linarith
  rw [e]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum fun k _ => vt_abs hJ J0 k.1).trans ?_)
  rw [sum_const, nsmul_eq_mul]
  refine (mul_le_mul_of_nonneg_right cd (by positivity)).trans ?_
  have : 4 * π * J / R + 1 ≤ 16 * J / R := by
    rw [div_add_one R0.ne', div_le_div_iff_of_pos_right R0]
    nlinarith [Real.pi_lt_d2]
  refine (mul_le_mul_of_nonneg_right this (by positivity)).trans (le_of_eq ?_)
  field_simp

/-- **The covariance on the window is that of a chain.** -/
lemma win_form (hℓ : 0 < ℓ) (h4 : 4 * ℓ ≤ n) {R : ℕ} (hR : 0 < R) {α : ℝ} (u : Win n ℓ N → ℝ) (hu : ∑ k, u k = 0) :
    Wind.ringQ (Lat.Qr α n) (pushR (fun k : Win n ℓ N => k.1) u) (pushR (fun k : Win n ℓ N => k.1) u) =
      2 * α * ∑ k, ∑ l, u k * u l * chainK R (cw n ℓ N R) (sw n ℓ N R) (fun k => Dk n ℓ R k.1) (fun _ _ => 0) k l := by
  classical
  have dot : ∀ g : ZMod n → ℝ, ∑ i, pushR (fun k : Win n ℓ N => k.1) u i * g i = ∑ k, u k * g k.1 := fun g => by
    unfold pushR
    simp only [sum_mul]
    rw [sum_comm]
    refine sum_congr rfl fun k _ => ?_
    simp only [ite_mul, zero_mul, sum_ite_eq, mem_univ, if_true]
  rw [Wind.ringQ_apply, Lat.Qr_quad]
  congr 1
  have e1 : ∀ i, ∑ j, pushR (fun k : Win n ℓ N => k.1) u i * pushR (fun k : Win n ℓ N => k.1) u j * ringK n i j =
      pushR (fun k : Win n ℓ N => k.1) u i * ∑ l, u l * ringK n i l.1 := fun i => by
    rw [← dot fun j => ringK n i j, mul_sum]
    exact sum_congr rfl fun j _ => by ring
  simp only [e1]
  rw [dot fun i => ∑ l, u l * ringK n i l.1, ← chain_form hℓ h4 hR (fun k : Win n ℓ N => k.1) Subtype.val_injective (fun k => k.2.1)
    (cw n ℓ N R) (sw n ℓ N R) (cw_pos hR) u hu]
  refine sum_congr rfl fun k _ => ?_
  rw [mul_sum]; exact sum_congr rfl fun l _ => by ring

end fixed

/-- **Theorem 9.5, step 4.** -/
theorem dual_small {α : ℝ} (hα : 0 < α) (hα1 : α < 1) (H : RingFreeze α) {Λ s₁ : ℝ} (hΛ : 0 ≤ Λ) (hs₁ : 0 ≤ s₁) {η : ℝ} (hη : 0 < η) :
    ∃ J₀ : ℕ, ∀ (n : ℕ) [NeZero n] (J : ℕ), 0 < J → J₀ ≤ J → 8 * J ≤ n → ∀ (F : ZMod n → ℤ → ℝ) (s : ℝ), 0 < s → s ≤ s₁ →
      (∀ i m, F i (-m) = F i m) → (∀ i (m : ℤ), exp (-Λ) * exp (-(s * (m:ℝ) ^ 2)) ≤ F i m) →
      (∀ i (m : ℤ), F i m ≤ exp Λ * exp (-(s * (m:ℝ) ^ 2))) →
      gas2 (Wind.ringN n) (Wind.ringQ (Lat.Qr α n)) (Wind.ringJ n) F (vt n J) /
        gas (Wind.ringN n) (Wind.ringQ (Lat.Qr α n)) (Wind.ringJ n) F 0 ≤ η := by
  classical
  have pi0 := pi_pos
  obtain ⟨a₁, Ha⟩ := H
  obtain ⟨c, _, a₀, Kb, ha₀, hKb, PR⟩ := cor_4_3 α hα hα1
  obtain ⟨N₀, HN⟩ := Ha (max a₀ a₁) (le_max_right _ _) (η / (3 * 16 ^ 2)) (by positivity)
  obtain ⟨N, hN0, hN4, hNη⟩ : ∃ N : ℕ, N₀ ≤ N ∧ 4 ≤ N ∧ 2 * α * Kb * 16 ^ 2 / (η / 3) ≤ N := by
    obtain ⟨m, hm⟩ := exists_nat_ge (2 * α * Kb * 16 ^ 2 / (η / 3))
    exact ⟨max m (max N₀ 4), by omega, by omega, hm.trans (by exact_mod_cast le_max_left _ _)⟩
  have : NeZero N := ⟨by omega⟩
  have N0 : (0:ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  have N4 : (4:ℝ) ≤ N := by exact_mod_cast hN4
  have c1 : (1:ℝ) ≤ c := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne c)
  obtain ⟨n₀, κ, hκ, Hn⟩ := PR (1 / (4 * π * N ^ 2 * (4 * c))) (1 + log (π * (4 * c) / (1 / (4 * (N:ℝ) ^ 2)))) (s₁ + 2 * Λ + 2) (by positivity) (by positivity)
  obtain ⟨J₁, hJ₁⟩ := exists_nat_ge (4 * κ / (η / 3))
  refine ⟨max J₁ (lev c N (n₀ + 1)), fun n _ J J0 hJJ hJ F s s0 hs Fe F1 F2 => ?_⟩
  have J1 : (0:ℝ) < J := by exact_mod_cast J0
  have hℓ : 0 < 2 * (J:ℝ) := by positivity
  have h4 : 4 * (2 * (J:ℝ)) ≤ n := by have : (8:ℝ) * J ≤ n := by exact_mod_cast hJ
                                      linarith
  obtain ⟨n', hn', l1, l2⟩ := scale c N n₀ (ℓ := 2 * J) (by
    have : (lev c N (n₀ + 1) : ℝ) ≤ J := by exact_mod_cast (le_max_right _ _).trans hJJ
    linarith)
  have hR : 0 < lev c N (n' + 1) := lev_pos _
  have hNR : N ≤ lev c N (n' + 1) := by
    have : ∀ m, N ≤ lev c N m := fun m => by
      induction m with
      | zero => exact le_rfl
      | succ m ih =>
        have c1 : 1 ≤ 4 * c := by have := Nat.pos_of_ne_zero (NeZero.ne c); omega
        exact ih.trans (Nat.le_mul_of_pos_left _ c1)
    exact this _
  set B := Wind.ringQ (Lat.Qr α n) with hB
  have sB : ∀ u w, B u w = B w u := fun u w => by
    rw [hB, Wind.ringQ_apply, Wind.ringQ_apply, Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Lat.Qr_symm, dotProduct_comm]
  have pB : ∀ u ∈ Wind.ringN n, 0 ≤ B u u := fun u hu => Lat.Qr_psd hα u ((Wind.mem_ringN u).1 hu)
  have F0 : ∀ i m, 0 < F i m := fun i m => lt_of_lt_of_le (by positivity) (F1 i m)
  set a' := s₁ + 2 * Λ + 2 with ha'
  have a'0 : 0 < a' := by rw [ha']; positivity
  have vN : vt n J ∈ Wind.ringN n := (Wind.mem_ringN _).2 (vt_neutral hJ J0)
  -- step 1: Villain functions
  have FS : ∀ i, Summable (F i) := fun i => by
    refine Summable.of_nonneg_of_le (fun m => (F0 i m).le) (F2 i) (((villain_summable s0).congr fun m => ?_).mul_left _)
    unfold villain; congr 1; ring
  have k1 := (avg_compare (Wind.ringN n) sB sB pB (fun _ _ => le_rfl) (Wind.ringJ n) (fun i m => (F0 i m).le) (fun i => F0 i 0)
    (h := fun _ => villain a') (fun _ m => (villain_pos a' m).le) (fun _ => villain_pos a' 0) Fe (fun _ => villain_even a') FS
    (fun _ => villain_summable a'0) (fun i => dominates_villain hΛ s0.le (F1 i) (F2 i) (by linarith)) (vt n J)).2 vN
  -- step 2: only the window
  have k2 := (avg_drop (N := Wind.ringN n) sB pB (Wind.ringJ n) (f := fun _ => villain a') (fun _ m => (villain_pos a' m).le)
    (fun _ => villain_pos a' 0) (fun _ => villain_even a') (fun _ => villain_summable a'0) (fun _ => villain_self a')
    (g := fun k : Win n (2 * J) N => k.1) Subtype.val_injective (vt n J)).2 vN
  -- step 3: coordinates on the window
  let φ : (Win n (2 * J) N → ℝ) →ₗ[ℝ] (ZMod n → ℝ) := (pull (fun k : Win n (2 * J) N => k.1) 0).comp (LinearMap.inl ℝ _ _)
  have φe : ∀ u, φ u = pushR (fun k : Win n (2 * J) N => k.1) u := fun u => by
    change pull _ _ (u, 0) = _
    rw [pull_apply]; simp
  let rt : Win n (2 * J) N → ℝ := fun k => vt n J k.1
  have φv : φ rt = vt n J := by
    rw [φe]; funext j
    by_cases h : vt n J j = 0
    · rw [h]
      unfold pushR
      refine sum_eq_zero fun k _ => ?_
      split_ifs with hk
      · have hk' : k.1 = j := hk
        change vt n J k.1 = 0; rw [hk', h]
      · rfl
    · obtain ⟨h0, h1, h2⟩ := vt_mid J0 hJ h
      have w : 1 / (4 * (N:ℝ)) ≤ 1 / 4 := one_div_le_one_div_of_le (by norm_num) (by linarith)
      exact pushR_inj (e := fun k : Win n (2 * J) N => k.1) Subtype.val_injective rt ⟨j, h0, w.trans h1, by linarith⟩
  have Nc : (Wind.ringN n).comap φ = neut (Win n (2 * J) N) := by
    ext u
    rw [Submodule.mem_comap, Wind.mem_ringN, φe, sum_pushR, mem_neut]
  have jc : φ.toAddMonoidHom.comp (push id) = (Wind.ringJ n).comp (ext0 fun k : Win n (2 * J) N => k.1) := by
    refine DFunLike.ext _ _ fun q => funext fun j => ?_
    change φ (push id q) j = ((∑ k : Win n (2 * J) N, if k.1 = j then q k else 0 : ℤ) : ℝ)
    rw [φe]
    simp [pushR, push]
  obtain ⟨p1, -⟩ := Lat.gas_pull φ (Wind.ringN n) B (push id) (fun _ : Win n (2 * J) N => villain a') 0
  obtain ⟨-, p2⟩ := Lat.gas_pull φ (Wind.ringN n) B (push id) (fun _ : Win n (2 * J) N => villain a') rt
  rw [Nc, jc] at p1 p2
  rw [map_zero] at p1
  rw [φv] at p2
  -- step 4: Corollary 4.3
  have rs : ∑ k, rt k = 0 := by
    have := sum_pushR (fun k : Win n (2 * J) N => k.1) rt
    rw [← this, ← φe, φv, vt_neutral hJ J0]
  have k3 := (Hn N hN4 (n' + 1) (by omega) (fun _ _ => 0) 0 smooth_zero.1 smooth_zero.2 (Win n (2 * J) N)
    (cw n (2 * J) N (lev c N (n' + 1))) (sw n (2 * J) N (lev c N (n' + 1))) (fun k => Dk n (2 * J) (lev c N (n' + 1)) k.1) rt
    (B.compl₁₂ φ φ) sw_mem
    (fun k => Dk_abs hℓ h4 hR (by positivity) l1 l2 k.2.1 (win_sin k))
    (fun k l hkl z => by
      rw [cw_pos hR, cw_pos hR]
      exact win_sep hℓ h4 (by linarith) l2 hNR hkl z)
    (fun x => by
      refine win_cell hℓ h4 l1 (emb c N (n' + 1) x) ?_ (emb_win x zero_le_one le_rfl).2
      have := (emb_win x le_rfl zero_le_one).1
      rwa [add_zero] at this)
    (fun u w => sB _ _)
    (fun u hu => by
      have hu' := mem_neut.1 hu
      constructor
      · refine pB _ ?_
        rw [Wind.mem_ringN, φe, sum_pushR]; exact hu'
      · change B (φ u) (φ u) = _
        rw [φe, hB]; exact win_form hℓ h4 hR u hu')
    (max a₀ a₁) (le_max_left _ _)).2 rs
  -- the three errors
  set R := lev c N (n' + 1) with hRd
  set r := pushR (cw n (2 * J) N R) rt with hr
  have ra : ∀ i, |r i| ≤ 16 / R := vt_mass J0 hJ l1
  have r16 : r = (16:ℝ) • ((1 / 16 : ℝ) • r) := by rw [smul_smul]; norm_num
  have ra' : ∀ i, |((1 / 16 : ℝ) • r) i| ≤ 1 / R := fun i => by
    rw [Pi.smul_apply, smul_eq_mul, abs_mul, abs_of_pos (by norm_num)]
    calc 1 / 16 * |r i| ≤ 1 / 16 * (16 / R) := mul_le_mul_of_nonneg_left (ra i) (by norm_num)
      _ = _ := by ring
  have rs' : ∑ i, ((1 / 16 : ℝ) • r) i = 0 := by
    simp only [Pi.smul_apply, smul_eq_mul, ← mul_sum]
    rw [hr, sum_pushR, rs, mul_zero]
  have e1 : ringVar N α (fun _ _ => 0) (max a₀ a₁) (red c N (n' + 1) r) ≤ η / 3 := by
    rw [r16, red_smul, ringVar_smul]
    have := HN N hN0 (red c N (n' + 1) ((1 / 16 : ℝ) • r)) ((red_sum _ _).trans rs') (red_abs _ ra')
    refine (mul_le_mul_of_nonneg_left this (by norm_num)).trans (le_of_eq ?_)
    field_simp
  have e2 : 2 * α * Kb * cost c N (n' + 1) r ≤ η / 3 := by
    have R0 : (0:ℝ) < R := by exact_mod_cast hR
    have q0 : 0 ≤ 1 / (R:ℝ) := by positivity
    have q1 := (cost_le (c := c) (N := N) (n' + 1) _ ra').trans (sub_le_self _ q0)
    rw [r16, cost_smul]
    refine (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left q1 (by norm_num)) (by positivity)).trans ?_
    rw [← mul_assoc, mul_one_div, div_le_iff₀ N0]
    rw [div_le_iff₀ (by positivity)] at hNη; linarith
  have e3 : 2 * κ * ∑ k, rt k ^ 2 ≤ η / 3 := by
    have q1 : ∑ k, rt k ^ 2 ≤ 2 / J := by
      refine le_trans ?_ (vt_sq hJ J0)
      have := sum_le_sum_of_subset_of_nonneg (f := fun j : ZMod n => vt n J j ^ 2) (subset_univ (univ.image fun k : Win n (2 * J) N => k.1))
        fun _ _ _ => sq_nonneg _
      rwa [sum_image fun k _ l _ h => Subtype.val_injective h] at this
    refine (mul_le_mul_of_nonneg_left q1 (by positivity)).trans ?_
    have : (J₁:ℝ) ≤ J := by exact_mod_cast (le_max_left _ _).trans hJJ
    rw [div_le_iff₀ (by positivity)] at hJ₁
    rw [mul_div_assoc', div_le_iff₀ J1]; nlinarith
  change var _ _ _ _ _ ≤ _
  refine k1.trans (k2.trans ?_)
  have k4 : var (Wind.ringN n) B ((Wind.ringJ n).comp (ext0 fun k : Win n (2 * J) N => k.1)) (fun _ => villain a') (vt n J) =
      var (neut (Win n (2 * J) N)) (B.compl₁₂ φ φ) (push id) (fun _ => villain a') rt := by
    unfold var; rw [p1, p2]
  rw [k4]
  linarith

end Schmid.Disc
