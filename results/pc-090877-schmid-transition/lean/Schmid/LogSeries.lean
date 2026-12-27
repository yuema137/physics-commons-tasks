import Mathlib.Analysis.Calculus.SmoothSeries
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Normed.Ring.InfiniteSum
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic

/-!
# The logarithm of a power series, with bounds on the coefficients
-/

namespace Schmid.Kernel

open Finset

/-- `(n+1) L_{n+1}` for `L = log(1 + ∑ p_k s^k)`, from `D' = L' D`. -/
noncomputable def logD (p : ℕ → ℂ) : ℕ → ℂ
  | n => (n + 1) * p (n + 1) - ∑ i : Fin n, logD p i * p (n - i)

/-- The coefficients of `log(1 + ∑_{k≥1} p_k s^k)`. -/
noncomputable def logC (p : ℕ → ℂ) : ℕ → ℂ
  | 0 => 0
  | n + 1 => logD p n / (n + 1)

lemma logD_eq (p : ℕ → ℂ) (n : ℕ) :
    logD p n = (n + 1) * p (n + 1) - ∑ i ∈ range n, logD p i * p (n - i) := by
  rw [logD, Finset.sum_range]

lemma conv_logD (p : ℕ → ℂ) (h0 : p 0 = 1) (n : ℕ) :
    ∑ ij ∈ antidiagonal n, logD p ij.1 * p ij.2 = (n + 1) * p (n + 1) := by
  rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun i j => logD p i * p j),
    Finset.sum_range_succ, Nat.sub_self, h0, mul_one, logD_eq p n]; ring

lemma geom_four (n : ℕ) : ((n:ℝ) + 1) + ∑ i ∈ range n, (4:ℝ) ^ (i + 1) ≤ 4 ^ (n + 1) := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    rw [Finset.sum_range_succ, pow_succ (4:ℝ) (n + 1)]; push_cast
    have : (1:ℝ) ≤ 4 ^ (n + 1) := one_le_pow₀ (by norm_num)
    linarith

/-- A subadditive, submultiplicative bound passes from `p` to `logD p`. The predicate `T F c` reads
"`F` has norm at most `c`". -/
lemma logD_bound {α : Type*} {T : (α → ℂ) → ℝ → Prop}
    (Tmono : ∀ F c c', T F c → c ≤ c' → T F c')
    (Tadd : ∀ F G c d, T F c → T G d → T (fun x => F x + G x) (c + d))
    (Tmul : ∀ F G c d, T F c → T G d → T (fun x => F x * G x) (c * d))
    (Tsmul : ∀ (a : ℂ) F c, T F c → T (fun x => a * F x) (‖a‖ * c))
    {p : ℕ → α → ℂ} {A : ℝ} (hA : 0 ≤ A) (hp : ∀ n, 1 ≤ n → T (p n) (A ^ n)) (n : ℕ) :
    T (fun x => logD (fun k => p k x) n) ((4 * A) ^ (n + 1)) := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    have hsum : ∀ m ≤ n, T (fun x => (n + 1) * p (n + 1) x
        + ∑ i ∈ range m, -1 * (logD (fun k => p k x) i * p (n - i) x))
        (A ^ (n + 1) * ((n + 1) + ∑ i ∈ range m, 4 ^ (i + 1))) := by
      intro m
      induction m with
      | zero =>
        intro _
        have h := Tsmul (n + 1) _ _ (hp (n + 1) (by omega))
        have e : ‖((n:ℂ) + 1)‖ = n + 1 := by
          rw [show ((n:ℂ) + 1) = ((n + 1 : ℕ) : ℂ) by push_cast; ring, Complex.norm_natCast]; push_cast; ring
        rw [e] at h
        simp only [Finset.range_zero, Finset.sum_empty, add_zero]
        rw [mul_comm]; exact h
      | succ m ihm =>
        intro hm
        have h1 := ihm (by omega)
        have h2 := Tsmul (-1) _ _ (Tmul _ _ _ _ (ih m (by omega)) (hp (n - m) (by omega)))
        have h3 := Tadd _ _ _ _ h1 h2
        have e : A ^ (n + 1) * ((n + 1) + ∑ i ∈ range m, 4 ^ (i + 1))
            + ‖(-1:ℂ)‖ * ((4 * A) ^ (m + 1) * A ^ (n - m)) =
            A ^ (n + 1) * ((n + 1) + ∑ i ∈ range (m + 1), 4 ^ (i + 1)) := by
          have : A ^ (n + 1) = A ^ (m + 1) * A ^ (n - m) := by rw [← pow_add]; congr 1; omega
          rw [Finset.sum_range_succ, norm_neg, norm_one, mul_pow, this]; ring
        rw [e] at h3
        refine cast (congrArg₂ T (funext fun x => ?_) rfl) h3
        rw [Finset.sum_range_succ]; ring
    have h := hsum n le_rfl
    refine Tmono _ _ _ (cast (congrArg₂ T (funext fun x => ?_) rfl) h) ?_
    · rw [logD_eq (fun k => p k x) n, sub_eq_add_neg, ← Finset.sum_neg_distrib]
      congr 1; exact Finset.sum_congr rfl fun i _ => by ring
    · rw [mul_pow, mul_comm]
      exact mul_le_mul_of_nonneg_right (geom_four n) (by positivity)

/-- Differentiation of a power series with `|a_n| ≤ B^n`, in the disc `|s| < r`, `B r ≤ 3/4`. -/
lemma hasDerivAt_series {a : ℕ → ℂ} {B r : ℝ} (hB : 0 < B) (hr : 0 < r) (hBr : B * r ≤ 3/4)
    (ha : ∀ n, ‖a n‖ ≤ B ^ n) {s : ℂ} (hs : ‖s‖ < r) :
    HasDerivAt (fun s => ∑' n, a n * s ^ n) (∑' n : ℕ, (n + 1) * a (n + 1) * s ^ n) s ∧
    Summable (fun n : ℕ => ‖(n + 1) * a (n + 1) * s ^ n‖) ∧ Summable (fun n : ℕ => ‖a n * s ^ n‖) := by
  have q0 : 0 ≤ B * r := by positivity
  have q1 : B * r < 1 := by linarith
  have hu : Summable fun n : ℕ => (n:ℝ) * (B * r) ^ n / r := by
    have := summable_pow_mul_geometric_of_norm_lt_one 1 (r := B * r) (by rwa [Real.norm_of_nonneg q0])
    simp only [pow_one] at this
    exact this.div_const r
  have bnd : ∀ n (y : ℂ), ‖y‖ < r → ‖a n * (n * y ^ (n - 1))‖ ≤ (n:ℝ) * (B * r) ^ n / r := by
    intro n y hy
    rcases Nat.eq_zero_or_pos n with h | h
    · subst h; simp
    · obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
      rw [norm_mul, norm_mul, norm_pow, Complex.norm_natCast, Nat.add_sub_cancel]
      calc _ ≤ B ^ (m + 1) * (((m + 1 : ℕ) : ℝ) * r ^ m) := by gcongr; exact ha _
        _ = _ := by rw [mul_pow, pow_succ r]; field_simp
  have sa : ∀ y : ℂ, ‖y‖ < r → Summable (fun n : ℕ => ‖a n * y ^ n‖) := by
    intro y hy
    refine Summable.of_nonneg_of_le (fun _ => norm_nonneg _) (fun n => ?_)
      (summable_geometric_of_lt_one q0 q1)
    rw [norm_mul, norm_pow, mul_pow]
    gcongr; exact ha _
  have h := hasDerivAt_tsum_of_isPreconnected (t := Metric.ball (0:ℂ) r) (g := fun n s => a n * s ^ n)
    (g' := fun n y => a n * (n * y ^ (n - 1))) (y₀ := 0) (y := s) hu Metric.isOpen_ball
    (convex_ball _ _).isPreconnected (fun n y _ => (hasDerivAt_pow n y).const_mul (a n))
    (fun n y hy => bnd n y (by simpa using hy)) (Metric.mem_ball_self hr)
    (sa 0 (by simpa using hr)).of_norm (by simpa using hs)
  have hsum : Summable fun n : ℕ => ‖a n * (n * s ^ (n - 1))‖ :=
    Summable.of_nonneg_of_le (fun _ => norm_nonneg _) (fun n => bnd n s hs) hu
  refine ⟨h.congr_deriv ?_, ?_, sa s hs⟩
  · rw [hsum.of_norm.tsum_eq_zero_add]
    simp only [Nat.cast_zero, zero_mul, mul_zero, zero_add, Nat.add_sub_cancel]
    exact tsum_congr fun n => by push_cast; ring
  · refine ((summable_nat_add_iff 1).2 hsum).congr fun n => ?_
    simp only [Nat.add_sub_cancel]; congr 1; push_cast; ring

/-- **`exp (∑ L_n s^n) = ∑ p_n s^n`** for `p_0 = 1`, `|p_n| ≤ A^n`, `|s| < 1/(8A)`. -/
theorem exp_logC {p : ℕ → ℂ} {A : ℝ} (hA : 0 < A) (h0 : p 0 = 1) (hp : ∀ n, ‖p n‖ ≤ A ^ n)
    {s : ℂ} (hs : ‖s‖ < 1 / (8 * A)) :
    Complex.exp (∑' n, logC p n * s ^ n) = ∑' n, p n * s ^ n := by
  have hD : ∀ n, ‖logD p n‖ ≤ (4 * A) ^ (n + 1) := by
    intro n
    exact logD_bound (α := Unit) (T := fun F c => ‖F ()‖ ≤ c)
      (fun F c c' h h' => h.trans h') (fun F G c d h h' => (norm_add_le _ _).trans (add_le_add h h'))
      (fun F G c d h h' => by
        rw [norm_mul]; exact mul_le_mul h h' (norm_nonneg _) ((norm_nonneg _).trans h))
      (fun a F c h => by rw [norm_mul]; exact mul_le_mul_of_nonneg_left h (norm_nonneg _))
      (p := fun n _ => p n) hA.le (fun n _ => hp n) n
  have hL : ∀ n, ‖logC p n‖ ≤ (4 * A) ^ n := by
    intro n
    cases n with
    | zero => simp [logC]
    | succ n =>
      rw [logC, norm_div]
      have e : ‖((n:ℂ) + 1)‖ = n + 1 := by
        rw [show ((n:ℂ) + 1) = ((n + 1 : ℕ) : ℂ) by push_cast; ring, Complex.norm_natCast]; push_cast; ring
      rw [e]
      refine (div_le_self (norm_nonneg _) (by linarith [(Nat.cast_nonneg n : (0:ℝ) ≤ n)])).trans (hD n)
  have hr : 0 < 1 / (8 * A) := by positivity
  obtain ⟨E, hE⟩ : ∃ E : ℂ → ℂ, E = fun s =>
      (∑' n, p n * s ^ n) * Complex.exp (-(∑' n, logC p n * s ^ n)) := ⟨_, rfl⟩
  have hd : ∀ z ∈ Metric.ball (0:ℂ) (1 / (8 * A)), HasDerivWithinAt E 0 (Metric.ball (0:ℂ) (1 / (8 * A))) z := by
    intro z hz
    have hz : ‖z‖ < 1 / (8 * A) := by simpa using hz
    obtain ⟨d1, s1, s1'⟩ := hasDerivAt_series hA hr (by field_simp; norm_num) hp hz
    obtain ⟨d2, s2, _⟩ := hasDerivAt_series (B := 4 * A) (by positivity) hr (by field_simp; norm_num) hL hz
    have key : ∑' n : ℕ, (n + 1) * p (n + 1) * z ^ n =
        (∑' n : ℕ, (n + 1) * logC p (n + 1) * z ^ n) * ∑' n, p n * z ^ n := by
      rw [tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm s2 s1']
      refine tsum_congr fun n => ?_
      rw [← conv_logD p h0 n, Finset.sum_mul]
      refine Finset.sum_congr rfl fun ij hij => ?_
      have hn : (ij.1 : ℂ) + 1 ≠ 0 := by exact_mod_cast Nat.succ_ne_zero ij.1
      rw [logC, ← Finset.mem_antidiagonal.1 hij, pow_add]; field_simp
    rw [hE]
    refine ((d1.mul d2.neg.cexp).congr_deriv ?_).hasDerivWithinAt
    rw [key]; ring
  have hc := (convex_ball (0:ℂ) (1 / (8 * A))).is_const_of_fderivWithin_eq_zero (𝕜 := ℂ) (f := E)
    (fun z hz => (hd z hz).differentiableWithinAt)
    (fun z hz => by
      have := ((hd z hz).hasFDerivWithinAt).fderivWithin (Metric.isOpen_ball.uniqueDiffWithinAt hz)
      rw [this]; ext; simp)
    (show s ∈ _ by simpa using hs) (Metric.mem_ball_self hr)
  have e0 : E 0 = 1 := by
    rw [hE]; simp only
    rw [tsum_eq_single 0 (fun n hn => by simp [hn]), tsum_eq_single 0 (fun n hn => by simp [hn])]
    simp [h0, logC]
  rw [e0, hE] at hc
  simp only [Complex.exp_neg] at hc
  exact ((mul_inv_eq_one₀ (Complex.exp_ne_zero _)).1 hc).symm

end Schmid.Kernel
