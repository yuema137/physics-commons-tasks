import Schmid.ExpMoment

/-!
# Second order expansion of `g_N(s) = c_N^{K_s}(v)`, uniformly in `N` and `v`

This replaces "uniform `C²` bounds + Arzelà–Ascoli" in the proof of Theorem 6.3.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory ProbabilityTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

section
variable {N : ℕ} [NeZero N]

lemma form_eq {K : ℝ → ℝ → ℝ} {A : ℤ × ℤ → ℂ} (hK : IsSmooth K A) (u : ZMod N → ℝ) :
    ∑ i, ∑ j, u i * u j * K (i.val / N) (j.val / N) = (∑' p : ℤ × ℤ, A p * (Um N p.1 u * Um N p.2 u)).re := by
  have hS : ∀ i j : ZMod N, Summable fun p : ℤ × ℤ =>
      ((u i * u j : ℝ) : ℂ) * (A p * ch p (i.val / N) (j.val / N)) := fun i j =>
    (summable_ch hK _ _).mul_left _
  have e2 : ∀ p : ℤ × ℤ, A p * (Um N p.1 u * Um N p.2 u) = ∑ i, ∑ j,
        ((u i * u j : ℝ) : ℂ) * (A p * ch p ((i.val : ℝ) / N) ((j.val : ℝ) / N)) := by
    intro p
    unfold Um
    rw [Finset.sum_mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [ch_eq]; push_cast; ring
  rw [tsum_congr e2, Summable.tsum_finsetSum fun i _ => summable_sum fun j _ => hS i j, Complex.re_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Summable.tsum_finsetSum fun j _ => hS i j, Complex.re_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [tsum_mul_left, Complex.re_ofReal_mul, ← hK.2]

/-- `d ∑ u_i u_j K(i/N,j/N)`, `K` given by its Fourier coefficients. -/
noncomputable def Df (N : ℕ) [NeZero N] (d : ℝ) (A : ℤ × ℤ → ℂ) (u : ZMod N → ℝ) : ℝ :=
  d * (∑' p : ℤ × ℤ, A p * (Um N p.1 u * Um N p.2 u)).re

lemma wgt_smooth {d : ℝ} {K : ℝ → ℝ → ℝ} {A : ℤ × ℤ → ℂ} (hK : IsSmooth K A) (a : ℝ) (v : ZMod N → ℝ) (q : ZMod N → ℤ) :
    wgt (ringB N d K) a v q = wgt (rB N d) a v q * Real.exp (-Df N d A (push id q + v)) := by
  unfold wgt
  rw [mul_assoc]; congr 1
  generalize push id q + v = u
  unfold boltz
  split_ifs
  · rw [← Real.exp_add]; congr 1
    rw [ringB_form, ringB_form, Df, ← form_eq hK]
    simp only [add_zero, mul_add, Finset.sum_add_distrib]; ring
  · simp

lemma Df_le {d : ℝ} (hd : 0 ≤ d) {A : ℤ × ℤ → ℂ} {b : ℤ × ℤ → ℝ} (hb : Summable b) {c : ℝ} (hc : 0 ≤ c)
    (h : ∀ p, d * ‖A p‖ ≤ c * b p) (u : ZMod N → ℝ) : |Df N d A u| ≤ c * Rf N b u := by
  have M0 : 0 ≤ ∑ i, |u i| := Finset.sum_nonneg fun _ _ => abs_nonneg _
  have b0 : ∀ p, 0 ≤ c * b p := fun p => (mul_nonneg hd (norm_nonneg _)).trans (h p)
  have hU : ∀ p : ℤ × ℤ, ‖Um N p.1 u‖ * ‖Um N p.2 u‖ ≤ (∑ i, |u i|) ^ 2 := fun p => by
    rw [sq]; exact mul_le_mul (Um_le _ _) (Um_le _ _) (norm_nonneg _) M0
  have s : Summable fun p : ℤ × ℤ => c * b p * (‖Um N p.1 u‖ * ‖Um N p.2 u‖) :=
    Summable.of_nonneg_of_le (fun p => mul_nonneg (b0 p) (by positivity))
      (fun p => mul_le_mul_of_nonneg_left (hU p) (b0 p)) ((hb.mul_left c).mul_right _)
  have e : c * Rf N b u = ∑' p : ℤ × ℤ, c * b p * (‖Um N p.1 u‖ * ‖Um N p.2 u‖) := by
    unfold Rf; rw [← tsum_mul_left]; exact tsum_congr fun p => by ring
  unfold Df
  have e' : d * (∑' p : ℤ × ℤ, A p * (Um N p.1 u * Um N p.2 u)).re = (∑' p : ℤ × ℤ, (d:ℂ) * (A p * (Um N p.1 u * Um N p.2 u))).re := by
    rw [tsum_mul_left, Complex.re_ofReal_mul]
  rw [e, e']
  refine (Complex.abs_re_le_norm _).trans (tsum_of_norm_bounded s.hasSum fun p => ?_)
  rw [norm_mul, norm_mul, norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg hd, ← mul_assoc]
  exact mul_le_mul_of_nonneg_right (h p) (by positivity)

/-- Sums dominated by `ω e^{λR}`. -/
lemma dominated_sum {d : ℝ} (hd : 0 < d) {a : ℝ} (ha : 0 < a) (v : ZMod N → ℝ) {b : ℤ × ℤ → ℝ} (b0 : ∀ p, 0 ≤ b p)
    (bs : Summable fun p => b p * kw p) (hβ : ∑' p, b p * kw p ≤ d / 96) {c : ℝ} (hc : 0 ≤ c) {f : (ZMod N → ℤ) → ℝ}
    (hf : ∀ q, |f q| ≤ c * Real.exp (Rf N b (push id q + v))) :
    (Summable fun q => wgt (rB N d) a v q * f q) ∧ |∑' q, wgt (rB N d) a v q * f q| ≤ c * (2 * Z0 N d a) := by
  have g : ∀ T : Finset (ZMod N → ℤ), ∑ q ∈ T, wgt (rB N d) a v q * Real.exp (Rf N b (push id q + v)) ≤ 2 * Z0 N d a :=
    fun T => exp_form hd ha v T b0 bs hβ
  have g0 : ∀ q, 0 ≤ wgt (rB N d) a v q * Real.exp (Rf N b (push id q + v)) := fun q =>
    mul_nonneg (wgt_nonneg _ _ _) (Real.exp_pos _).le
  have s := summable_of_sum_le g0 g
  have l : ∀ q, ‖wgt (rB N d) a v q * f q‖ ≤ c * (wgt (rB N d) a v q * Real.exp (Rf N b (push id q + v))) := fun q => by
    rw [norm_mul, Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg (wgt_nonneg _ _ _), mul_left_comm]
    exact mul_le_mul_of_nonneg_left (hf q) (wgt_nonneg _ _ _)
  refine ⟨Summable.of_norm_bounded (s.mul_left c) l, ?_⟩
  refine (tsum_of_norm_bounded (s.mul_left c).hasSum l).trans ?_
  rw [tsum_mul_left]
  exact mul_le_mul_of_nonneg_left (Real.tsum_le_of_sum_le g0 g) hc
end

lemma exp_second (x : ℝ) : |Real.exp x - 1 - x| ≤ x ^ 2 * Real.exp |x| := by
  have h0 := Real.add_one_le_exp x
  rw [abs_of_nonneg (by linarith)]
  have e1 : (1:ℝ) ≤ Real.exp |x| := Real.one_le_exp (abs_nonneg x)
  by_cases h : |x| ≤ 1
  · have := (le_abs_self _).trans (Real.abs_exp_sub_one_sub_id_le h)
    nlinarith [sq_nonneg x]
  · push Not at h
    have h1 : 1 ≤ x ^ 2 := by rw [← sq_abs]; nlinarith
    rcases abs_cases x with ⟨h2, h3⟩ | ⟨h2, h3⟩
    · rw [h2]; nlinarith [Real.exp_pos x]
    · have h4 : Real.exp x ≤ 1 := by rw [Real.exp_le_one_iff]; linarith
      have h5 : -x ≤ x ^ 2 := by nlinarith
      nlinarith [mul_le_mul_of_nonneg_left e1 (sq_nonneg x)]

/-- The scalar estimate: `D = s L + O(s²)`. -/
lemma scalar_expand {l s R D L : ℝ} (hl : 0 < l) (hs : |s| ≤ l / 2) (hR : 0 ≤ R) (h1 : |D| ≤ |s| * R)
    (h2 : |D - s * L| ≤ s ^ 2 * R) :
    |Real.exp (-D) - 1 + s * L| ≤ s ^ 2 * (8 / l ^ 2 + 1 / l) * Real.exp (l * R) := by
  have e := exp_second (-D)
  rw [abs_neg, neg_sq] at e
  have a1 : |D| ≤ l * R / 2 := h1.trans (by nlinarith)
  have a2 : D ^ 2 ≤ s ^ 2 * R ^ 2 := by
    rw [← sq_abs D, ← sq_abs s, ← mul_pow]; exact pow_le_pow_left₀ (abs_nonneg _) h1 2
  have a3 : R ^ 2 ≤ 8 / l ^ 2 * Real.exp (l * R / 2) := by
    have := sq_le_exp (l * R / 2)
    rw [abs_of_nonneg (by positivity)] at this
    rw [div_mul_eq_mul_div, le_div_iff₀ (by positivity)]
    linarith
  have a4 : R ≤ 1 / l * Real.exp (l * R) := by
    have := Real.add_one_le_exp (l * R)
    rw [one_div, inv_mul_eq_div, le_div_iff₀ hl]; linarith
  have a5 : Real.exp (l * R / 2) * Real.exp (l * R / 2) = Real.exp (l * R) := by rw [← Real.exp_add]; congr 1; ring
  have a6 : D ^ 2 * Real.exp |D| ≤ s ^ 2 * (8 / l ^ 2) * Real.exp (l * R) := by
    calc _ ≤ (s ^ 2 * R ^ 2) * Real.exp (l * R / 2) :=
          mul_le_mul a2 (Real.exp_le_exp.2 a1) (Real.exp_pos _).le (by positivity)
      _ ≤ (s ^ 2 * (8 / l ^ 2 * Real.exp (l * R / 2))) * Real.exp (l * R / 2) :=
          mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left a3 (sq_nonneg _)) (Real.exp_pos _).le
      _ = _ := by rw [← a5]; ring
  have a7 := mul_le_mul_of_nonneg_left a4 (sq_nonneg s)
  calc |Real.exp (-D) - 1 + s * L| = |(Real.exp (-D) - 1 - -D) - (D - s * L)| := by congr 1; ring
    _ ≤ |Real.exp (-D) - 1 - -D| + |D - s * L| := abs_sub _ _
    _ ≤ s ^ 2 * (8 / l ^ 2) * Real.exp (l * R) + s ^ 2 * (1 / l * Real.exp (l * R)) := add_le_add (e.trans a6) (h2.trans a7)
    _ = _ := by ring

/-- The quotient. -/
lemma quotient_expand {X Y x p q s C : ℝ} (hC : 0 ≤ C) (hx : |x| ≤ 1) (hp : |p| ≤ C) (hq : |q| ≤ C)
    (h1 : |X - x + s * p| ≤ C * s ^ 2) (h2 : |Y - 1 + s * q| ≤ C * s ^ 2) (hs : |s| ≤ 1) (hs2 : |s| * (4 * C + 1) ≤ 1) :
    |X / Y - x + s * (p - x * q)| ≤ (8 * C + 8 * C ^ 2) * s ^ 2 := by
  have s0 := abs_nonneg s
  have ss : s ^ 2 = |s| ^ 2 := (sq_abs s).symm
  have sq1 : |s * q| ≤ |s| * C := by rw [abs_mul]; exact mul_le_mul_of_nonneg_left hq s0
  have cs : C * s ^ 2 ≤ C * |s| := by rw [ss]; exact mul_le_mul_of_nonneg_left (by nlinarith) hC
  have hY : 1 / 2 ≤ Y := by
    have a := (abs_le.1 h2).1; have b := (abs_le.1 sq1).2
    nlinarith
  have Y0 : 0 < Y := by linarith
  obtain ⟨r1, hr1⟩ : ∃ r, r = X - x + s * p := ⟨_, rfl⟩
  obtain ⟨r2, hr2⟩ : ∃ r, r = Y - 1 + s * q := ⟨_, rfl⟩
  rw [← hr1] at h1; rw [← hr2] at h2
  have e : X / Y - x + s * (p - x * q) = (r1 - r2 * (x - s * (p - x * q)) + s ^ 2 * (-(q * (p - x * q)))) / Y := by
    rw [eq_div_iff Y0.ne', add_mul, sub_mul, div_mul_cancel₀ _ Y0.ne', hr1, hr2]; ring
  have pq : |p - x * q| ≤ 2 * C := by
    refine (abs_sub _ _).trans ?_
    rw [abs_mul]; nlinarith [abs_nonneg x, abs_nonneg q, mul_le_mul hx hq (abs_nonneg q) zero_le_one]
  have t1 : |x - s * (p - x * q)| ≤ 2 := by
    refine (abs_sub _ _).trans ?_
    rw [abs_mul]; nlinarith [mul_le_mul_of_nonneg_left pq s0]
  have t2 : |r2 * (x - s * (p - x * q))| ≤ C * s ^ 2 * 2 := by
    rw [abs_mul]; exact mul_le_mul h2 t1 (abs_nonneg _) (by positivity)
  have t3 : |s ^ 2 * (-(q * (p - x * q)))| ≤ s ^ 2 * (C * (2 * C)) := by
    rw [abs_mul, abs_of_nonneg (sq_nonneg s), abs_neg, abs_mul]
    exact mul_le_mul_of_nonneg_left (mul_le_mul hq pq (abs_nonneg _) hC) (sq_nonneg s)
  rw [e, abs_div, abs_of_pos Y0, div_le_iff₀ Y0]
  have t4 : |r1 - r2 * (x - s * (p - x * q)) + s ^ 2 * (-(q * (p - x * q)))| ≤ C * s ^ 2 + C * s ^ 2 * 2 + s ^ 2 * (C * (2 * C)) :=
    (abs_add_le _ _).trans (add_le_add ((abs_sub _ _).trans (add_le_add h1 t2)) t3)
  refine t4.trans ?_
  have : 0 ≤ (8 * C + 8 * C ^ 2) * s ^ 2 := by positivity
  nlinarith [mul_nonneg hC (sq_nonneg s), mul_nonneg (mul_nonneg hC hC) (sq_nonneg s)]

/-- First order term: `N(0)^{-1} ∑ ω(q+v) D₁(q+v)`. -/
noncomputable def D1 (N : ℕ) [NeZero N] (d a : ℝ) (A : ℤ × ℤ → ℂ) (v : ZMod N → ℝ) : ℝ :=
  (∑' q, wgt (rB N d) a v q * Df N d A (push id q + v)) / Z0 N d a

/-- **Uniform second order expansion.** -/
theorem expand {d : ℝ} (hd : 0 < d) {a : ℝ} (ha : 0 < a) {aa : ℕ → ℤ × ℤ → ℂ} {s₀ : ℝ} (h₀ : 0 < s₀) (ha0 : aa 0 = 0)
    (aS : ∀ n, Summable fun p => ‖aa n p‖ * kw p) (sN : Summable fun n => kNorm (aa n) * s₀ ^ n)
    {K : ℝ → ℝ → ℝ → ℝ} (hK : ∀ s : ℝ, |s| ≤ s₀ → IsSmooth (K s) (fun p => ∑' n, aa n p * (s : ℂ) ^ n)) :
    ∃ C s₁ : ℝ, 0 ≤ C ∧ 0 < s₁ ∧ s₁ ≤ s₀ ∧ ∀ s : ℝ, |s| ≤ s₁ → ∀ (N : ℕ) [NeZero N] (v : ZMod N → ℝ),
      |ringAvg N d (K s) a v - ringAvg N d (fun _ _ => 0) a v +
        s * (D1 N d a (aa 1) v - ringAvg N d (fun _ _ => 0) a v * D1 N d a (aa 1) 0)| ≤ C * s ^ 2 ∧
      ∀ u : ZMod N → ℝ, ∃ R : ℝ, ∀ t : ℝ, |t| ≤ s₀ →
        |Df N d (fun p => ∑' n, aa n p * (t : ℂ) ^ n) u - t * Df N d (aa 1) u| ≤ t ^ 2 * R := by
  have k0 : ∀ p : ℤ × ℤ, 0 < kw p := fun p => zero_lt_one.trans_le (one_le_kw p)
  -- the dominating coefficients
  have hd1 : Summable fun q : ℕ × (ℤ × ℤ) => ‖aa q.1 q.2‖ * s₀ ^ q.1 * kw q.2 := by
    rw [summable_prod_of_nonneg fun q => by have := k0 q.2; positivity]
    have e : ∀ n, (fun p => ‖aa n p‖ * s₀ ^ n * kw p) = fun p => ‖aa n p‖ * kw p * s₀ ^ n := fun n => by funext p; ring
    refine ⟨fun n => by simp only [e n]; exact (aS n).mul_right _, ?_⟩
    simp only [e, tsum_mul_right]; exact sN
  have hd2 := hd1.prod_symm
  have sp : ∀ p, Summable fun n => ‖aa n p‖ * s₀ ^ n := fun p => by
    have := (hd2.prod_factor p).mul_right (kw p)⁻¹
    refine this.congr fun n => ?_
    simp only [Prod.swap]; have := (k0 p).ne'; field_simp
  obtain ⟨t, ht⟩ : ∃ t : ℤ × ℤ → ℝ, t = fun p => ∑' n, ‖aa n p‖ * s₀ ^ n := ⟨_, rfl⟩
  have t0 : ∀ p, 0 ≤ t p := fun p => by rw [ht]; exact tsum_nonneg fun n => by positivity
  have tS : Summable fun p => t p * kw p := by
    have := hd2.prod
    refine this.congr fun p => ?_
    rw [ht]; beta_reduce; rw [← tsum_mul_right]; rfl
  obtain ⟨c, hc⟩ : ∃ c, c = d * (1 / s₀ + 1 / s₀ ^ 2) := ⟨_, rfl⟩
  have c0 : 0 < c := by rw [hc]; positivity
  obtain ⟨b, hb⟩ : ∃ b : ℤ × ℤ → ℝ, b = fun p => c * t p := ⟨_, rfl⟩
  have b0 : ∀ p, 0 ≤ b p := fun p => by rw [hb]; exact mul_nonneg c0.le (t0 p)
  have bS : Summable fun p => b p * kw p := by
    refine (tS.mul_left c).congr fun p => ?_
    rw [hb]; ring
  have bs : Summable b := Summable.of_nonneg_of_le b0 (fun p => le_mul_of_one_le_right (b0 p) (one_le_kw p)) bS
  -- pointwise coefficient bounds
  have coef : ∀ (j : ℕ), (∀ p (s : ℝ), |s| ≤ s₀ → ∀ n, j ≤ n → ‖aa n p * (s:ℂ) ^ n‖ ≤ |s| ^ j / s₀ ^ j * (‖aa n p‖ * s₀ ^ n)) := by
    intro j p s hs n hn
    rw [norm_mul, norm_pow, Complex.norm_real, Real.norm_eq_abs]
    obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hn
    rw [pow_add, pow_add, show |s| ^ j / s₀ ^ j * (‖aa (j + m) p‖ * (s₀ ^ j * s₀ ^ m)) = ‖aa (j + m) p‖ * (|s| ^ j * s₀ ^ m) by field_simp]
    exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (abs_nonneg _) hs m) (by positivity)) (norm_nonneg _)
  have cs1 : ∀ p (s : ℝ), |s| ≤ s₀ → Summable fun n => aa n p * (s:ℂ) ^ n := fun p s hs => by
    refine Summable.of_norm_bounded (sp p) fun n => ?_
    have := coef 0 p s hs n (Nat.zero_le _); simpa using this
  have A1 : ∀ p (s : ℝ), |s| ≤ s₀ → d * ‖∑' n, aa n p * (s:ℂ) ^ n‖ ≤ |s| * b p := fun p s hs => by
    have h : ‖∑' n, aa n p * (s:ℂ) ^ n‖ ≤ |s| / s₀ * t p := by
      rw [ht]; beta_reduce; rw [← tsum_mul_left]
      refine tsum_of_norm_bounded ((sp p).mul_left _).hasSum fun n => ?_
      rcases Nat.eq_zero_or_pos n with h | h
      · subst h; rw [ha0]; simp only [Pi.zero_apply, zero_mul, norm_zero, mul_zero]; exact le_rfl
      · have := coef 1 p s hs n h; simpa only [pow_one] using this
    calc _ ≤ d * (|s| / s₀ * t p) := mul_le_mul_of_nonneg_left h hd.le
      _ = |s| * (d * (1 / s₀) * t p) := by ring
      _ ≤ _ := by
          rw [hb, hc]; beta_reduce
          refine mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right ?_ (t0 p)) (abs_nonneg _)
          have : 0 ≤ d * (1 / s₀ ^ 2) := by positivity
          nlinarith
  have A2 : ∀ p (s : ℝ), |s| ≤ s₀ → d * ‖∑' n, aa n p * (s:ℂ) ^ n - s * aa 1 p‖ ≤ s ^ 2 * b p := fun p s hs => by
    have h : ‖∑' n, aa n p * (s:ℂ) ^ n - s * aa 1 p‖ ≤ |s| ^ 2 / s₀ ^ 2 * t p := by
      have e : ∑' n, aa n p * (s:ℂ) ^ n - s * aa 1 p = ∑' n, (aa n p * (s:ℂ) ^ n - if n = 1 then (s:ℂ) * aa 1 p else 0) := by
        rw [(cs1 p s hs).tsum_sub (summable_of_ne_finset_zero (s := {1}) fun n hn => by
          rw [ite_eq_right (by simpa using hn)]), tsum_ite_eq]
      rw [e, ht]; beta_reduce; rw [← tsum_mul_left]
      refine tsum_of_norm_bounded ((sp p).mul_left _).hasSum fun n => ?_
      rcases Nat.lt_or_ge n 2 with h | h
      · have nn : 0 ≤ |s| ^ 2 / s₀ ^ 2 * (‖aa n p‖ * s₀ ^ n) := by positivity
        interval_cases n
        · rw [ha0]; simp
        · refine le_trans (le_of_eq ?_) nn
          rw [ite_eq_left rfl, pow_one, mul_comm, sub_self, norm_zero]
      · rw [ite_eq_right (by omega), sub_zero]; exact coef 2 p s hs n h
    calc _ ≤ d * (|s| ^ 2 / s₀ ^ 2 * t p) := mul_le_mul_of_nonneg_left h hd.le
      _ = s ^ 2 * (d * (1 / s₀ ^ 2) * t p) := by rw [sq_abs]; ring
      _ ≤ _ := by
          rw [hb, hc]; beta_reduce
          refine mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right ?_ (t0 p)) (sq_nonneg _)
          have : 0 ≤ d * (1 / s₀) := by positivity
          nlinarith
  have A3 : ∀ p, d * ‖aa 1 p‖ ≤ 1 * b p := fun p => by
    have h : ‖aa 1 p‖ * s₀ ^ 1 ≤ t p := by
      rw [ht]; exact (sp p).le_tsum 1 fun n _ => by positivity
    have h2 : ‖aa 1 p‖ ≤ 1 / s₀ * t p := by
      rw [pow_one] at h; rw [one_div, inv_mul_eq_div, le_div_iff₀ h₀]; exact h
    calc _ ≤ d * (1 / s₀ * t p) := mul_le_mul_of_nonneg_left h2 hd.le
      _ ≤ _ := by
          rw [hb, hc, one_mul]; beta_reduce
          have : 0 ≤ d * (1 / s₀ ^ 2) * t p := mul_nonneg (by positivity) (t0 p)
          nlinarith
  have fo : ∀ s : ℝ, |s| ≤ s₀ → ∀ (N : ℕ) [NeZero N] (u : ZMod N → ℝ),
      |Df N d (fun p => ∑' n, aa n p * (s:ℂ) ^ n) u - s * Df N d (aa 1) u| ≤ s ^ 2 * Rf N b u := fun s hs0 N _ u => by
    have h := Df_le hd.le bs (sq_nonneg s) (fun p => A2 p s hs0) u
    refine le_trans (le_of_eq ?_) h
    congr 1
    have sA : ∀ A : ℤ × ℤ → ℂ, (∀ p, d * ‖A p‖ ≤ 1 * (max 1 |s| * b p)) → Summable fun p : ℤ × ℤ => A p * (Um N p.1 u * Um N p.2 u) := by
      intro A hA
      refine Summable.of_norm_bounded ((bs.mul_left (max 1 |s| / d)).mul_right ((∑ i, |u i|) ^ 2)) fun p => ?_
      rw [norm_mul, norm_mul]
      have M0 : 0 ≤ ∑ i, |u i| := Finset.sum_nonneg fun _ _ => abs_nonneg _
      refine mul_le_mul ?_ (by rw [sq]; exact mul_le_mul (Um_le _ _) (Um_le _ _) (norm_nonneg _) M0) (by positivity)
        (mul_nonneg (by positivity) (b0 p))
      have := hA p
      rw [div_mul_eq_mul_div, le_div_iff₀ hd]; linarith
    unfold Df
    rw [← mul_assoc, mul_comm s d, mul_assoc, ← mul_sub, ← Complex.re_ofReal_mul, ← Complex.sub_re, ← tsum_mul_left,
      ← (sA _ fun p => ?_).tsum_sub ((sA (aa 1) fun p => ?_).mul_left _)]
    · congr 3; funext p; ring
    · rw [one_mul]; exact (A1 p s hs0).trans (mul_le_mul_of_nonneg_right (le_max_right _ _) (b0 p))
    · rw [one_mul]; exact (A3 p).trans (mul_le_mul_of_nonneg_right (le_max_left _ _) (b0 p))
  -- the scale of the exponential moment
  obtain ⟨β, hβ⟩ : ∃ β, β = ∑' p, b p * kw p := ⟨_, rfl⟩
  have β0 : 0 ≤ β := by rw [hβ]; exact tsum_nonneg fun p => mul_nonneg (b0 p) (k0 p).le
  obtain ⟨l, hl⟩ : ∃ l, l = d / 96 / (β + 1) := ⟨_, rfl⟩
  have l0 : 0 < l := by rw [hl]; positivity
  have lb0 : ∀ p, 0 ≤ l * b p := fun p => mul_nonneg l0.le (b0 p)
  have lbS : Summable fun p => l * b p * kw p := (bS.mul_left l).congr fun p => by ring
  have lbβ : ∑' p, l * b p * kw p ≤ d / 96 := by
    simp only [mul_assoc]
    rw [tsum_mul_left, ← hβ, hl, div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    exact mul_le_mul_of_nonneg_left (by linarith) (by positivity)
  have Rl : ∀ (N : ℕ) [NeZero N] (u : ZMod N → ℝ), Rf N (fun p => l * b p) u = l * Rf N b u := fun N _ u => by
    unfold Rf; rw [← tsum_mul_left]; exact tsum_congr fun p => by ring
  obtain ⟨C', hC'⟩ : ∃ C', C' = 2 * (8 / l ^ 2 + 1 / l) := ⟨_, rfl⟩
  have C0 : 0 ≤ C' := by rw [hC']; positivity
  refine ⟨8 * C' + 8 * C' ^ 2, min (min s₀ (l / 2)) (min 1 (1 / (4 * C' + 1))), by positivity, by positivity,
    (min_le_left _ _).trans (min_le_left _ _), fun s hs N _ v => ⟨?_, fun u => ⟨Rf N b u, fun t ht => fo t ht N u⟩⟩⟩
  have hs0 : |s| ≤ s₀ := hs.trans ((min_le_left _ _).trans (min_le_left _ _))
  have hsl : |s| ≤ l / 2 := hs.trans ((min_le_left _ _).trans (min_le_right _ _))
  have hs1 : |s| ≤ 1 := hs.trans ((min_le_right _ _).trans (min_le_left _ _))
  have hs2 : |s| * (4 * C' + 1) ≤ 1 := by
    have := hs.trans ((min_le_right _ _).trans (min_le_right _ _))
    rwa [le_div_iff₀ (by positivity)] at this
  have hB := rB_nonneg (N := N) hd.le
  have sB := rB_symm (N := N) d
  have Zp : 0 < Z0 N d a := gas0_pos hB ha
  have R0 : ∀ u, 0 ≤ Rf N b u := fun u => tsum_nonneg fun p => mul_nonneg (b0 p) (by positivity)
  -- one numerator
  have num : ∀ v : ZMod N → ℝ, |D1 N d a (aa 1) v| ≤ C' ∧
      |(∑' q, wgt (ringB N d (K s)) a v q) / Z0 N d a - ringAvg N d (fun _ _ => 0) a v + s * D1 N d a (aa 1) v| ≤ C' * s ^ 2 := by
    intro v
    have q1 : ∀ u : ZMod N → ℝ, |Df N d (aa 1) u| ≤ 1 / l * Real.exp (Rf N (fun p => l * b p) u) := fun u => by
      have h := Df_le hd.le bs zero_le_one A3 u
      have h2 := Real.add_one_le_exp (l * Rf N b u)
      rw [Rl, one_div, inv_mul_eq_div, le_div_iff₀ l0]; rw [one_mul] at h
      nlinarith [mul_le_mul_of_nonneg_left h l0.le]
    obtain ⟨S1, S2⟩ := dominated_sum hd ha v lb0 lbS lbβ (by positivity : 0 ≤ 1 / l) fun q => q1 (push id q + v)
    have q2 : ∀ u : ZMod N → ℝ, |Real.exp (-Df N d (fun p => ∑' n, aa n p * (s:ℂ) ^ n) u) - 1 + s * Df N d (aa 1) u| ≤
        s ^ 2 * (8 / l ^ 2 + 1 / l) * Real.exp (Rf N (fun p => l * b p) u) := fun u => by
      rw [Rl]
      exact scalar_expand l0 hsl (R0 u) (Df_le hd.le bs (abs_nonneg s) (fun p => A1 p s hs0) u) (fo s hs0 N u)
    obtain ⟨T1, T2⟩ := dominated_sum hd ha v lb0 lbS lbβ (by positivity : 0 ≤ s ^ 2 * (8 / l ^ 2 + 1 / l)) fun q => q2 (push id q + v)
    constructor
    · unfold D1
      rw [abs_div, abs_of_pos Zp, div_le_iff₀ Zp]
      refine S2.trans ?_
      rw [hC']; have : 0 ≤ 8 / l ^ 2 * Z0 N d a := by positivity
      nlinarith
    · have sw := wgt_summable hB ha v
      have e : ∑' q, wgt (ringB N d (K s)) a v q = ∑' q, wgt (rB N d) a v q -
          s * ∑' q, wgt (rB N d) a v q * Df N d (aa 1) (push id q + v) +
          ∑' q, wgt (rB N d) a v q * (Real.exp (-Df N d (fun p => ∑' n, aa n p * (s:ℂ) ^ n) (push id q + v)) - 1 +
            s * Df N d (aa 1) (push id q + v)) := by
        rw [← tsum_mul_left, ← sw.tsum_sub (S1.mul_left s), ← (sw.sub (S1.mul_left s)).tsum_add T1]
        refine tsum_congr fun q => ?_
        rw [wgt_smooth (hK s hs0)]; ring
      have e2 : ringAvg N d (fun _ _ => 0) a v = (∑' q, wgt (rB N d) a v q) / Z0 N d a := rfl
      rw [e, e2, D1]
      rw [show (∑' q, wgt (rB N d) a v q - s * ∑' q, wgt (rB N d) a v q * Df N d (aa 1) (push id q + v) +
          ∑' q, wgt (rB N d) a v q * (Real.exp (-Df N d (fun p => ∑' n, aa n p * (s:ℂ) ^ n) (push id q + v)) - 1 +
            s * Df N d (aa 1) (push id q + v))) / Z0 N d a - (∑' q, wgt (rB N d) a v q) / Z0 N d a +
          s * ((∑' q, wgt (rB N d) a v q * Df N d (aa 1) (push id q + v)) / Z0 N d a) =
          (∑' q, wgt (rB N d) a v q * (Real.exp (-Df N d (fun p => ∑' n, aa n p * (s:ℂ) ^ n) (push id q + v)) - 1 +
            s * Df N d (aa 1) (push id q + v))) / Z0 N d a by ring, abs_div, abs_of_pos Zp, div_le_iff₀ Zp]
      refine T2.trans (le_of_eq ?_)
      rw [hC']; ring
  obtain ⟨n1, n2⟩ := num v
  obtain ⟨n3, n4⟩ := num 0
  have z1 : ringAvg N d (fun _ _ => 0) a 0 = 1 := div_self Zp.ne'
  rw [z1] at n4
  have hx : |ringAvg N d (fun _ _ => 0) a v| ≤ 1 := by
    rw [abs_le]
    have h0 : 0 ≤ ringAvg N d (fun _ _ => 0) a v := div_nonneg (tsum_nonneg fun q => wgt_nonneg _ _ _) Zp.le
    have h1 : ringAvg N d (fun _ _ => 0) a v ≤ 1 := by
      change (∑' q, wgt (rB N d) a v q) / Z0 N d a ≤ 1
      rw [div_le_one Zp]; exact gas_le sB hB ha v
    constructor <;> linarith
  have := quotient_expand C0 hx n1 n3 n2 n4 hs1 hs2
  have e3 : ringAvg N d (K s) a v = (∑' q, wgt (ringB N d (K s)) a v q) / Z0 N d a / ((∑' q, wgt (ringB N d (K s)) a 0 q) / Z0 N d a) := by
    rw [div_div_div_cancel_right₀ Zp.ne']; rfl
  rw [e3]; exact this

end Schmid.Scale
