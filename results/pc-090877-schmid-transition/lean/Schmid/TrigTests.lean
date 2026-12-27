import Schmid.RingModes

/-!
# Tests with a trigonometric polynomial as density

Density `v₀ + ∑_{0<|k|≤J} c_k e^{2πikx}` with `c_{-k} = conj c_k`.  In the notation of the paper
`c_k = v_{-k}`.  The path of the ring is encoded by `ω 0 = e^{iX(1)}`, `ω k = X(e_k)` for `k ≠ 0`,
so that `e^{iX(v)} = (ω 0)^{v₀} exp(i ∑ c_k ω k)`.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

/-- The space of the modes: `e^{iφ(1)}` at `0`, `φ(e_k)` at `k ≠ 0`. -/
abbrev Om := ℤ → ℂ

/-- The modes `0 < |k| ≤ J`. -/
noncomputable def md (J : ℕ) : Finset ℤ := (Finset.Icc (-(J:ℤ)) J).erase 0

lemma mem_md {J : ℕ} {k : ℤ} : k ∈ md J ↔ k ≠ 0 ∧ -(J:ℤ) ≤ k ∧ k ≤ J := by simp [md]

/-- The coefficients belong to a real density. -/
def Rl (c : ℤ → ℂ) : Prop := ∀ k, c (-k) = (starRingEnd ℂ) (c k)

/-- `φ(v - v₀) = ∑ c_k φ(e_k)`. -/
noncomputable def ph (J : ℕ) (c : ℤ → ℂ) (ω : Om) : ℂ := ∑ k ∈ md J, c k * ω k

/-- `|w|_∞` is at most `|v₀| + ∑ |c_k|`. -/
noncomputable def cn (J : ℕ) (c : ℤ → ℂ) : ℝ := ∑ k ∈ md J, ‖c k‖

/-- Cumulative function of the density. -/
noncomputable def trigF (v₀ : ℝ) (J : ℕ) (c : ℤ → ℂ) (x : ℝ) : ℝ :=
  v₀ * x + (∑ k ∈ md J, c k * (e1 k x / (2 * Real.pi * Complex.I * k))).re

lemma sum_md_neg (J : ℕ) (f : ℤ → ℂ) : ∑ k ∈ md J, f (-k) = ∑ k ∈ md J, f k := by
  refine Finset.sum_nbij' (fun k => -k) (fun k => -k) ?_ ?_ (fun k _ => neg_neg k) (fun k _ => neg_neg k) (fun k _ => rfl)
  all_goals intro k hk; rw [mem_md] at hk ⊢; omega

lemma two_pi_ne {k : ℤ} (hk : k ≠ 0) : (2 * Real.pi * Complex.I * k : ℂ) ≠ 0 := by
  have := Real.pi_pos.ne'; simp [this, hk]

lemma e1_conj (k : ℤ) (x : ℝ) : (starRingEnd ℂ) (e1 k x) = e1 (-k) x := by
  unfold e1; rw [← Complex.exp_conj]; congr 1; simp [map_ofNat]

lemma e1_int (k z : ℤ) (x : ℝ) : e1 k (x + z) = e1 k x := by
  unfold e1; rw [Complex.exp_eq_exp_iff_exists_int]; exact ⟨k * z, by push_cast; ring⟩

lemma isTest_trigF (v₀ : ℝ) (J : ℕ) (c : ℤ → ℂ) : IsTest (trigF v₀ J c) (|v₀| + cn J c) v₀ := by
  constructor
  · intro x y
    have e : trigF v₀ J c x - trigF v₀ J c y = v₀ * (x - y) +
        (∑ k ∈ md J, c k * ((e1 k x - e1 k y) / (2 * Real.pi * Complex.I * k))).re := by
      unfold trigF
      rw [show ∀ a b c d : ℝ, a + b - (c + d) = (a - c) + (b - d) by intros; ring, ← Complex.sub_re, ← Finset.sum_sub_distrib]
      congr 1; · ring
      congr 1; exact Finset.sum_congr rfl fun k _ => by ring
    rw [e, add_mul]
    refine (abs_add_le _ _).trans (add_le_add (abs_mul _ _).le ((Complex.abs_re_le_norm _).trans ((norm_sum_le _ _).trans ?_)))
    unfold cn; rw [Finset.sum_mul]
    refine Finset.sum_le_sum fun k hk => ?_
    rw [norm_mul]
    refine mul_le_mul_of_nonneg_left ?_ (norm_nonneg _)
    have k0 : (k:ℝ) ≠ 0 := by exact_mod_cast (mem_md.1 hk).1
    have n : ‖(2 * Real.pi * Complex.I * k : ℂ)‖ = 2 * Real.pi * |(k:ℝ)| := by
      have h1 : ‖(k:ℂ)‖ = |(k:ℝ)| := by rw [← Complex.ofReal_intCast, Complex.norm_real, Real.norm_eq_abs]
      rw [norm_mul, norm_mul, norm_mul, h1, Complex.norm_I, Complex.norm_real, Real.norm_eq_abs, abs_of_pos Real.pi_pos]; simp
    rw [norm_div, n, div_le_iff₀ (by have := Real.pi_pos; have := abs_pos.2 k0; positivity)]
    refine (e1_sub k x y).trans (le_of_eq (by ring))
  · intro x
    unfold trigF
    have : ∀ k, e1 k (x + 1) = e1 k x := fun k => by have := e1_int k 1 x; push_cast at this; exact this
    simp only [this]; ring

lemma kap_eq {N : ℕ} [NeZero N] (k : ℤ) (i : ZMod N) : wv N k i =
    e1 k (((i.val : ℝ) + 1) / N) / (2 * Real.pi * Complex.I * k) - e1 k ((i.val : ℝ) / N) / (2 * Real.pi * Complex.I * k) := by
  unfold wv kap
  have : e1 k (((i.val : ℝ) + 1) / N) = e1 k (1 / N) * e1 k ((i.val : ℝ) / N) := by
    unfold e1; rw [← Complex.exp_add]; congr 1; push_cast; ring
  rw [this]; ring

lemma wv_conj {N : ℕ} [NeZero N] (k : ℤ) (i : ZMod N) : (starRingEnd ℂ) (wv N k i) = wv N (-k) i := by
  rw [kap_eq, kap_eq, map_sub, map_div₀, map_div₀, e1_conj, e1_conj]
  have : (starRingEnd ℂ) (2 * Real.pi * Complex.I * k : ℂ) = 2 * Real.pi * Complex.I * ((-k : ℤ) : ℂ) := by
    simp [map_ofNat]
  rw [this]

lemma mass_trig {N : ℕ} [NeZero N] (v₀ : ℝ) (J : ℕ) {c : ℤ → ℂ} (hc : Rl c) (i : ZMod N) :
    (mass N (trigF v₀ J c) i : ℂ) = v₀ / N + ∑ k ∈ md J, c k * wv N k i := by
  have hN := (P_pos N).ne'
  have re : (∑ k ∈ md J, c k * wv N k i).re = (∑ k ∈ md J, c k * wv N k i : ℂ) := by
    rw [← Complex.conj_eq_iff_re, map_sum, ← sum_md_neg]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [map_mul, wv_conj, neg_neg, hc k, Complex.conj_conj]
  rw [← re, show (v₀:ℂ) / N = ((v₀ / N : ℝ) : ℂ) by push_cast; rfl, ← Complex.ofReal_add]
  congr 1
  unfold mass trigF
  rw [show ∀ a b c d : ℝ, a + b - (c + d) = (a - c) + (b - d) by intros; ring, ← Complex.sub_re, ← Finset.sum_sub_distrib]
  congr 1
  · field_simp; ring
  · congr 1; exact Finset.sum_congr rfl fun k _ => by rw [kap_eq]; ring

lemma mass_trig_sum {N : ℕ} [NeZero N] (v₀ : ℝ) (J : ℕ) (c : ℤ → ℂ) : ∑ i, mass N (trigF v₀ J c) i = v₀ := by
  rw [mass_sum]; have := (isTest_trigF v₀ J c).2 0; rw [zero_add] at this; linarith

/-- The modes of a path on the ring. -/
noncomputable def enc (N : ℕ) [NeZero N] (x : ZMod N → ℝ) : Om := fun k =>
  if k = 0 then Complex.exp (((∑ i, 1 / (N:ℝ) * x i : ℝ) : ℂ) * Complex.I) else modeX N k x

lemma enc_zero {N : ℕ} [NeZero N] (x : ZMod N → ℝ) : ‖enc N x 0‖ = 1 := by
  unfold enc; rw [ite_eq_left rfl]; exact Complex.norm_exp_ofReal_mul_I _

lemma enc_mode {N : ℕ} [NeZero N] (x : ZMod N → ℝ) {k : ℤ} (hk : k ≠ 0) : enc N x k = modeX N k x := by
  unfold enc; rw [ite_eq_right hk]

lemma modeX_conj {N : ℕ} [NeZero N] (x : ZMod N → ℝ) (k : ℤ) : modeX N (-k) x = (starRingEnd ℂ) (modeX N k x) := by
  unfold modeX; rw [map_sum]
  exact Finset.sum_congr rfl fun i _ => by rw [map_mul, wv_conj, Complex.conj_ofReal]

lemma ph_enc {N : ℕ} [NeZero N] (J : ℕ) {c : ℤ → ℂ} (hc : Rl c) (x : ZMod N → ℝ) :
    ph J c (enc N x) = ((∑ i, mass N (trigF 0 J c) i * x i : ℝ) : ℂ) := by
  rw [Complex.ofReal_sum]
  simp only [Complex.ofReal_mul, mass_trig 0 J hc, Complex.ofReal_zero, zero_div, zero_add, Finset.sum_mul]
  rw [Finset.sum_comm]
  unfold ph
  refine Finset.sum_congr rfl fun k hk => ?_
  rw [enc_mode x (mem_md.1 hk).1, modeX, Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by ring

/-- `e^{iX(v)}` in terms of the modes. -/
lemma expo_enc {N : ℕ} [NeZero N] (v₀ : ℕ) (J : ℕ) {c : ℤ → ℂ} (hc : Rl c) (x : ZMod N → ℝ) :
    expo 0 (mass N (trigF v₀ J c)) x = enc N x 0 ^ v₀ * Complex.exp (Complex.I * ph J c (enc N x)) := by
  rw [ph_enc J hc, enc, ite_eq_left rfl, ← Complex.exp_nat_mul, ← Complex.exp_add]
  unfold expo; congr 1
  have : ∀ i, mass N (trigF v₀ J c) i = v₀ * (1 / N) + mass N (trigF 0 J c) i := fun i => by
    have h1 := mass_trig (N := N) v₀ J hc i
    have h2 := mass_trig (N := N) 0 J hc i
    have : (mass N (trigF v₀ J c) i : ℂ) = ((v₀ * (1 / N) + mass N (trigF 0 J c) i : ℝ) : ℂ) := by
      rw [h1, Complex.ofReal_add, h2]; push_cast; ring
    exact_mod_cast this
  simp only [this, add_mul, Finset.sum_add_distrib, Pi.zero_apply, zero_mul, Finset.sum_const_zero, mul_assoc, ← Finset.mul_sum]
  push_cast; ring

/-- Uniform bound of the free variance of a neutral trigonometric test. -/
lemma trig_var {N : ℕ} [NeZero N] (hN : 4 ≤ N) {d : ℝ} (hd : 0 ≤ d) (J : ℕ) (c : ℤ → ℂ) :
    rB N d (mass N (trigF 0 J c)) (mass N (trigF 0 J c)) ≤ 20 * d * cn J c ^ 2 := by
  have h := isTest_trigF 0 J c
  rw [abs_zero, zero_add] at h
  exact free_var_le N hN hd smooth_zero.1 smooth_zero.2 h

end Schmid.Scale
