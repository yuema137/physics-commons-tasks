import Schmid.DualCoord
import Schmid.Freeze
import Schmid.Density

/-!
# Theorem 9.5, step 4: the test on the dual ring and small tools

`vt n J` : `2J` sites around `h = ⌊n/2⌋`, mass `1/J` at `h+1..h+J` and `-1/J` at `h-J..h-1`.
`vt_modes` : `|v̂'(m)|² ≥ (4mJ/n)²` for `4mJ ≤ n`.
`dominates_villain` : a site function between `e^{∓Λ} e^{-s m²}` dominates `e^{-a m²}`, `a = s + 2Λ + 2`.
`ringVar_smul`, `red_smul`, `cost_smul` : scaling.
-/

namespace Schmid.Disc

open Finset Real Schmid.Kernel Schmid.Scale

section test
variable {n : ℕ} [NeZero n] {J : ℕ}

/-- The test of the dual ring. -/
noncomputable def vt (n J : ℕ) (j : ZMod n) : ℝ :=
  1 / J * ∑ i ∈ range J, ((if j.val = n / 2 + 1 + i then 1 else 0) - if j.val = n / 2 - 1 - i then 1 else 0)

lemma sum_at {E : Type*} [AddCommMonoid E] {a : ℕ} (ha : a < n) (G : ZMod n → ℕ → E) (g : ℕ → E) (hG : ∀ j : ZMod n, j.val = a → G j j.val = g a) :
    ∑ j : ZMod n, (if j.val = a then G j j.val else 0) = g a := by
  have v : (a : ZMod n).val = a := ZMod.val_cast_of_lt ha
  rw [sum_eq_single (a : ZMod n)]
  · rw [ite_eq_left v]; exact hG _ v
  · intro j _ hj
    exact ite_eq_right fun h => hj (ZMod.val_injective n (h.trans v.symm))
  · simp

lemma vt_sum (hJ : 8 * J ≤ n) (J0 : 0 < J) (G : ℕ → ℂ) :
    ∑ j : ZMod n, (vt n J j : ℂ) * G j.val = 1 / J * ∑ i ∈ range J, (G (n / 2 + 1 + i) - G (n / 2 - 1 - i)) := by
  have e : ∀ j : ZMod n, (vt n J j : ℂ) * G j.val = 1 / J * ∑ i ∈ range J,
      ((if j.val = n / 2 + 1 + i then G j.val else 0) - if j.val = n / 2 - 1 - i then G j.val else 0) := fun j => by
    unfold vt; push_cast
    rw [mul_assoc, sum_mul]
    congr 1
    exact sum_congr rfl fun i _ => by split_ifs <;> simp
  simp only [e]
  rw [← mul_sum, sum_comm]
  congr 1
  refine sum_congr rfl fun i hi => ?_
  rw [mem_range] at hi
  rw [sum_sub_distrib, sum_at (by omega) (fun _ => G) G fun j h => by rw [h], sum_at (by omega) (fun _ => G) G fun j h => by rw [h]]

lemma vt_neutral (hJ : 8 * J ≤ n) (J0 : 0 < J) : ∑ j, vt n J j = 0 := by
  have := vt_sum hJ J0 fun _ => 1
  simp only [mul_one, sub_self, sum_const_zero, mul_zero] at this
  exact_mod_cast this

lemma count_le (f : ℕ → ℕ) (hf : ∀ i ∈ range J, ∀ i' ∈ range J, f i = f i' → i = i') (a : ℕ) :
    0 ≤ ∑ i ∈ range J, (if a = f i then (1:ℝ) else 0) ∧ ∑ i ∈ range J, (if a = f i then (1:ℝ) else 0) ≤ 1 := by
  refine ⟨sum_nonneg fun i _ => by split_ifs <;> norm_num, ?_⟩
  rw [sum_boole]
  have : ((range J).filter fun i => a = f i).card ≤ 1 := card_le_one.2 fun i hi i' hi' => by
    rw [mem_filter] at hi hi'
    exact hf i hi.1 i' hi'.1 (hi.2.symm.trans hi'.2)
  exact_mod_cast this

lemma vt_abs (hJ : 8 * J ≤ n) (J0 : 0 < J) (j : ZMod n) : |vt n J j| ≤ 1 / J := by
  have j0 : (0:ℝ) < J := by exact_mod_cast J0
  obtain ⟨a, b⟩ := count_le (J := J) (fun i => n / 2 + 1 + i) (fun i _ i' _ h => by omega) j.val
  obtain ⟨a', b'⟩ := count_le (J := J) (fun i => n / 2 - 1 - i) (fun i hi i' hi' h => by
    rw [mem_range] at hi hi'; omega) j.val
  unfold vt
  rw [abs_mul, abs_of_nonneg (by positivity), sum_sub_distrib]
  refine mul_le_of_le_one_right (by positivity) (abs_le.2 ⟨by linarith, by linarith⟩)

lemma vt_supp (hJ : 8 * J ≤ n) {j : ZMod n} (h : vt n J j ≠ 0) : j ≠ 0 ∧ |tj j| ≤ J + 1 / 2 := by
  obtain ⟨i, hi, h1⟩ := exists_ne_zero_of_sum_ne_zero (right_ne_zero_of_mul h)
  rw [mem_range] at hi
  have c : j.val = n / 2 + 1 + i ∨ j.val = n / 2 - 1 - i := by
    by_contra hc
    push Not at hc
    exact h1 (by rw [ite_eq_right hc.1, ite_eq_right hc.2, sub_zero])
  have n1 : (2:ℝ) * (n / 2 : ℕ) ≤ n := by exact_mod_cast Nat.mul_div_le n 2
  have n2 : (n:ℝ) ≤ 2 * (n / 2 : ℕ) + 1 := by exact_mod_cast (by omega : n ≤ 2 * (n / 2) + 1)
  have r1 : j.val ≤ n / 2 + J := by omega
  have r2 : n / 2 ≤ j.val + J := by omega
  have r1' : (j.val:ℝ) ≤ (n / 2 : ℕ) + J := by exact_mod_cast r1
  have r2' : ((n / 2 : ℕ):ℝ) ≤ j.val + J := by exact_mod_cast r2
  refine ⟨fun h0 => ?_, ?_⟩
  · rw [h0, ZMod.val_zero] at c; omega
  · unfold tj; rw [abs_le]; constructor <;> linarith

lemma vt_sq (hJ : 8 * J ≤ n) (J0 : 0 < J) : ∑ j, vt n J j ^ 2 ≤ 2 / J := by
  have j0 : (0:ℝ) < J := by exact_mod_cast J0
  have a1 : ∑ j : ZMod n, |vt n J j| ≤ 2 := by
    have : ∀ j : ZMod n, |vt n J j| ≤ 1 / J * ∑ i ∈ range J, ((if j.val = n / 2 + 1 + i then 1 else 0) + if j.val = n / 2 - 1 - i then 1 else 0) := fun j => by
      unfold vt
      rw [abs_mul, abs_of_nonneg (by positivity)]
      refine mul_le_mul_of_nonneg_left ((abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)) (by positivity)
      split_ifs <;> norm_num
    refine (sum_le_sum fun j _ => this j).trans (le_of_eq ?_)
    rw [← mul_sum, sum_comm]
    have : ∀ i ∈ range J, ∑ j : ZMod n, (((if j.val = n / 2 + 1 + i then (1:ℝ) else 0) + if j.val = n / 2 - 1 - i then 1 else 0)) = 2 := fun i hi => by
      rw [mem_range] at hi
      rw [sum_add_distrib, sum_at (by omega) (fun _ _ => (1:ℝ)) (fun _ => 1) fun _ _ => rfl,
        sum_at (by omega) (fun _ _ => (1:ℝ)) (fun _ => 1) fun _ _ => rfl]; norm_num
    rw [sum_congr rfl this, sum_const, card_range, nsmul_eq_mul]; field_simp
  calc _ ≤ ∑ j : ZMod n, 1 / J * |vt n J j| := sum_le_sum fun j _ => by
        rw [← sq_abs, sq]; exact mul_le_mul_of_nonneg_right (vt_abs hJ J0 j) (abs_nonneg _)
    _ = 1 / J * ∑ j : ZMod n, |vt n J j| := (mul_sum _ _ _).symm
    _ ≤ 1 / J * 2 := mul_le_mul_of_nonneg_left a1 (by positivity)
    _ = _ := by ring

/-- **The test sees the modes `m ≤ n/(4J)`.** -/
lemma vt_modes (hJ : 8 * J ≤ n) (J0 : 0 < J) {m : ℕ} (hm : 4 * m * J ≤ n) : (4 * m * J / n : ℝ) ^ 2 ≤ U2 n (vt n J) m := by
  have pi0 := pi_pos
  have n0 : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
  have j0 : (0:ℝ) < J := by exact_mod_cast J0
  have hm' : 4 * (m:ℝ) * J ≤ n := by exact_mod_cast hm
  unfold U2
  refine pow_le_pow_left₀ (by positivity) ?_ 2
  rw [vt_sum hJ J0 fun a => ee n (m * a)]
  set S : ℝ := ∑ i ∈ range J, sin (2 * π * (m * (i + 1)) / n) with hS
  have e : 1 / (J:ℂ) * ∑ i ∈ range J, (ee n (m * ((n / 2 + 1 + i : ℕ) : ℤ)) - ee n (m * ((n / 2 - 1 - i : ℕ) : ℤ))) =
      ee n (m * ((n / 2 : ℕ) : ℤ)) * ((2 / J * S : ℝ) * Complex.I) := by
    have t : ∀ i ∈ range J, ee n (m * ((n / 2 + 1 + i : ℕ) : ℤ)) - ee n (m * ((n / 2 - 1 - i : ℕ) : ℤ)) =
        ee n (m * ((n / 2 : ℕ) : ℤ)) * (2 * (sin (2 * π * (m * (i + 1)) / n) : ℝ) * Complex.I) := by
      intro i hi
      rw [mem_range] at hi
      rw [show ((n / 2 + 1 + i : ℕ) : ℤ) = (n / 2 : ℕ) + ((i:ℤ) + 1) by push_cast; ring,
        show ((n / 2 - 1 - i : ℕ) : ℤ) = (n / 2 : ℕ) + -((i:ℤ) + 1) by omega, mul_add (m:ℤ) _ ((i:ℤ) + 1), mul_add (m:ℤ) _ (-((i:ℤ) + 1)), ee_add, ee_add, ← mul_sub]
      congr 1
      unfold ee
      rw [show (2 * (π:ℂ) * Complex.I * ((m * ((i:ℤ) + 1) : ℤ) : ℂ) / n) = ((2 * π * (m * (i + 1)) / n : ℝ) : ℂ) * Complex.I by push_cast; ring,
        show (2 * (π:ℂ) * Complex.I * ((m * -((i:ℤ) + 1) : ℤ) : ℂ) / n) = ((-(2 * π * (m * (i + 1)) / n) : ℝ) : ℂ) * Complex.I by push_cast; ring,
        Complex.exp_mul_I, Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin, ← Complex.ofReal_cos, ← Complex.ofReal_sin, cos_neg, sin_neg]
      push_cast; ring
    rw [sum_congr rfl t, ← mul_sum, ← sum_mul, ← mul_sum, hS]; push_cast; ring
  rw [e, norm_mul, ee_norm, one_mul, norm_mul, Complex.norm_I, mul_one, Complex.norm_real, Real.norm_eq_abs]
  refine le_trans ?_ (le_abs_self _)
  have s1 : ∀ i ∈ range J, 4 * m / n * ((i:ℝ) + 1) ≤ sin (2 * π * (m * (i + 1)) / n) := by
    intro i hi
    rw [mem_range] at hi
    have hi' : (i:ℝ) + 1 ≤ J := by exact_mod_cast hi
    have := Real.mul_le_sin (x := 2 * π * (m * (i + 1)) / n) (by positivity) (by
      rw [div_le_iff₀ n0]
      have := mul_le_mul_of_nonneg_left hi' (by positivity : 0 ≤ 4 * (m:ℝ))
      nlinarith)
    refine le_trans (le_of_eq ?_) this
    field_simp; try ring
  have s2 : 4 * m / n * ((J:ℝ) ^ 2 / 2) ≤ S := by
    refine le_trans ?_ (sum_le_sum s1)
    rw [← mul_sum]
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    clear * -
    induction J with
    | zero => simp
    | succ J ih => rw [sum_range_succ]; push_cast; nlinarith
  calc (4 * m * J / n : ℝ) = 2 / J * (4 * m / n * ((J:ℝ) ^ 2 / 2)) := by field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left s2 (by positivity)

end test

/-- The site functions of the dual ring dominate a Villain function. -/
lemma dominates_villain {F : ℤ → ℝ} {Λ s : ℝ} (hΛ : 0 ≤ Λ) (hs : 0 ≤ s) (F1 : ∀ m : ℤ, exp (-Λ) * exp (-(s * (m:ℝ) ^ 2)) ≤ F m)
    (F2 : ∀ m : ℤ, F m ≤ exp Λ * exp (-(s * (m:ℝ) ^ 2))) {a : ℝ} (ha : s + 2 * Λ + 2 ≤ a) : Dominates F (villain a) := by
  have F0 : ∀ m, 0 < F m := fun m => lt_of_lt_of_le (by positivity) (F1 m)
  have term : ∀ l : ℕ, villain a ((l:ℤ) + 1) * exp (2 * Λ + s * ((l + 1 : ℕ):ℝ) ^ 2) ≤ exp (-2) ^ (l + 1) := by
    intro l
    unfold villain
    rw [← exp_add, ← exp_nat_mul, exp_le_exp]
    push_cast
    have l0 : (0:ℝ) ≤ l := Nat.cast_nonneg l
    nlinarith [mul_le_mul_of_nonneg_right ha (sq_nonneg ((l:ℝ) + 1)), mul_nonneg hΛ l0, mul_nonneg l0 l0, mul_nonneg hΛ (mul_nonneg l0 l0)]
  have e2 : exp (-2) ≤ 1 / 4 := by
    rw [exp_neg, one_div]
    refine inv_anti₀ (by norm_num) ?_
    rw [show (2:ℝ) = 1 + 1 by norm_num, exp_add]
    nlinarith [Real.exp_one_gt_d9]
  have e0 : 0 < exp (-2) := exp_pos _
  have gs : HasSum (fun l : ℕ => exp (-2) ^ (l + 1)) (exp (-2) * (1 - exp (-2))⁻¹) := by
    have := (hasSum_geometric_of_lt_one e0.le (by linarith)).mul_left (exp (-2))
    exact this.congr_fun fun l => by rw [pow_succ]; ring
  have hs' : Summable fun l : ℕ => villain a ((l:ℤ) + 1) * exp (2 * Λ + s * ((l + 1 : ℕ):ℝ) ^ 2) :=
    Summable.of_nonneg_of_le (fun l => (mul_pos (villain_pos _ _) (exp_pos _)).le) term gs.summable
  refine dominates_of_order (fun l => exp (2 * Λ + s * (l:ℝ) ^ 2)) F0 (fun m => (villain_pos a m).le) (villain_even a) (fun l => exp_pos _) ?_ hs' ?_
  · intro l m _
    have h1 := pow_le_pow_left₀ (F0 m).le (F2 m) 2
    have h2 := mul_le_mul (F1 (m - l)) (F1 (m + l)) (by positivity) (F0 _).le
    refine h1.trans (le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_left h2 (by positivity)))
    simp only [pow_two (Real.exp _), pow_two (Real.exp _ * Real.exp _), ← exp_add]
    congr 1; push_cast; ring
  · have := hs'.tsum_le_tsum term gs.summable
    rw [gs.tsum_eq] at this
    rw [show villain a 0 = 1 by simp [villain]]
    have : exp (-2) * (1 - exp (-2))⁻¹ ≤ 1 / 3 := by
      rw [← div_eq_mul_inv, div_le_iff₀ (by linarith)]; linarith
    linarith

section scaling
variable {c N : ℕ} [NeZero c] [NeZero N]

lemma red_smul : ∀ (n : ℕ) (t : ℝ) (r : ZMod (lev c N n) → ℝ), red c N n (t • r) = t • red c N n r
  | 0 => fun _ _ => rfl
  | n + 1 => fun t r => by
    change red c N n (coarse (4 * c) (t • r)) = t • red c N n (coarse (4 * c) r)
    have := coarse_smul (M := lev c N n) (4 * c) t r
    exact (congrArg (red c N n) this).trans (red_smul n t _)

lemma cost_smul : ∀ (n : ℕ) (t : ℝ) (r : ZMod (lev c N n) → ℝ), cost c N n (t • r) = t ^ 2 * cost c N n r
  | 0 => fun _ _ => by change (0:ℝ) = _ * 0; simp
  | n + 1 => fun t r => by
    change ∑ x, (t • r) x ^ 2 + cost c N n (coarse (4 * c) (t • r)) = t ^ 2 * (∑ x, r x ^ 2 + cost c N n (coarse (4 * c) r))
    have := coarse_smul (M := lev c N n) (4 * c) t r
    have h2 := (congrArg (cost c N n) this).trans (cost_smul n t _)
    refine (congrArg₂ (· + ·) ?_ h2).trans (mul_add _ _ _).symm
    rw [mul_sum]
    exact sum_congr rfl fun x _ => by simp only [Pi.smul_apply, smul_eq_mul]; ring

lemma ringVar_smul (d a t : ℝ) (K : ℝ → ℝ → ℝ) (r : ZMod N → ℝ) : ringVar N d K a (t • r) = t ^ 2 * ringVar N d K a r := by
  unfold ringVar var gas2
  rw [← mul_div_assoc, ← tsum_mul_left]
  congr 1
  refine tsum_congr fun q => ?_
  simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]; ring

end scaling

/-- A finite set of integers of diameter `≤ T` has at most `T + 1` elements. -/
lemma card_diam (S : Finset ℕ) {T : ℝ} (hT : 0 ≤ T) (h : ∀ a ∈ S, ∀ b ∈ S, (a:ℝ) ≤ b + T) : (S.card : ℝ) ≤ T + 1 := by
  rcases S.eq_empty_or_nonempty with rfl | hS
  · simp; linarith
  have sub : S ⊆ Finset.Icc (S.min' hS) (S.min' hS + ⌊T⌋₊) := fun a ha => by
    rw [Finset.mem_Icc]
    refine ⟨S.min'_le a ha, ?_⟩
    have h1 := h a ha _ (S.min'_mem hS)
    have : a ≤ ⌊((S.min' hS : ℕ) : ℝ) + T⌋₊ := Nat.le_floor h1
    rwa [add_comm, Nat.floor_add_natCast hT, add_comm] at this
  have := card_le_card sub
  rw [Nat.card_Icc] at this
  have h2 : (S.card:ℝ) ≤ ⌊T⌋₊ + 1 := by exact_mod_cast (by omega : S.card ≤ ⌊T⌋₊ + 1)
  linarith [Nat.floor_le hT]

end Schmid.Disc
