import Schmid.ScaleMain
import Schmid.Positive
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Periodic
import Mathlib.Analysis.Normed.Module.FiniteDimension

/-!
# Tests of bounded density, and their masses on the cells

A test `v = w dx`, `|w| ≤ W`, of charge `v₀` enters only through its cumulative function
`F(x) = ∫₀ˣ w`: `F` is `W`-Lipschitz and `F(x+1) = F(x) + v₀` (`isTest_cumul`).  The image `f_* v` has
the cumulative function `F ∘ f⁻¹`.
-/

namespace Schmid.Scale

open Finset Schmid.Kernel

/-- `F` is the cumulative function of a test with density at most `W` and charge `v₀`. -/
def IsTest (F : ℝ → ℝ) (W v₀ : ℝ) : Prop :=
  (∀ x y, |F x - F y| ≤ W * |x - y|) ∧ ∀ x, F (x + 1) = F x + v₀

/-- The masses `v^{(N)}` on the cells `[i/N,(i+1)/N)`. -/
noncomputable def mass (N : ℕ) (F : ℝ → ℝ) (i : ZMod N) : ℝ :=
  F (((i.val : ℝ) + 1) / N) - F ((i.val : ℝ) / N)

theorem isTest_cumul {w : ℝ → ℝ} {W : ℝ} (hw : ∀ x, |w x| ≤ W) (hp : ∀ x, w (x + 1) = w x)
    (hi : ∀ a b, IntervalIntegrable w MeasureTheory.volume a b) :
    IsTest (fun x => ∫ t in (0:ℝ)..x, w t) W (∫ t in (0:ℝ)..1, w t) := by
  constructor
  · intro x y
    beta_reduce
    rw [intervalIntegral.integral_interval_sub_left (hi _ _) (hi _ _)]
    have := intervalIntegral.norm_integral_le_of_norm_le_const (a := y) (b := x) (f := w) (C := W)
      fun t _ => hw t
    simpa using this
  · intro x
    beta_reduce
    have hper : Function.Periodic w 1 := hp
    rw [← intervalIntegral.integral_add_adjacent_intervals (hi 0 x) (hi x (x + 1))]
    have := hper.intervalIntegral_add_eq x 0
    rw [zero_add] at this
    rw [this]

lemma IsTest.nonneg {F : ℝ → ℝ} {W v₀ : ℝ} (h : IsTest F W v₀) : 0 ≤ W := by
  have := (abs_nonneg _).trans (h.1 1 0); simpa using this

lemma IsTest.add_int {F : ℝ → ℝ} {W v₀ : ℝ} (h : IsTest F W v₀) (x : ℝ) (z : ℤ) :
    F (x + z) = F x + z * v₀ := by
  induction z using Int.induction_on with
  | zero => simp
  | succ n ih => push_cast at ih ⊢; rw [← add_assoc, h.2, ih]; ring
  | pred n ih =>
    push_cast at ih ⊢
    have := h.2 (x + (-n - 1)); rw [show x + (-(n:ℝ) - 1) + 1 = x + -n by ring, ih] at this
    linarith

lemma sum_zmod (N : ℕ) [NeZero N] (g : ℕ → ℝ) : ∑ i : ZMod N, g i.val = ∑ i ∈ range N, g i := by
  refine Finset.sum_nbij' (fun i => i.val) (fun n => (n : ZMod N)) (fun i _ => mem_range.2 (ZMod.val_lt i))
    (fun n _ => mem_univ _) (fun i _ => ZMod.natCast_zmod_val i)
    (fun n hn => ZMod.val_cast_of_lt (mem_range.1 hn)) (fun i _ => rfl)

lemma mass_sum (N : ℕ) [NeZero N] (F : ℝ → ℝ) : ∑ i, mass N F i = F 1 - F 0 := by
  have h : ∀ i : ZMod N, mass N F i = (fun n : ℕ => F (((n + 1 : ℕ) : ℝ) / N) - F ((n : ℕ) / N)) i.val := by
    intro i; unfold mass; push_cast; rfl
  simp only [h]
  rw [sum_zmod N fun n : ℕ => F (((n + 1 : ℕ) : ℝ) / N) - F ((n : ℕ) / N),
    Finset.sum_range_sub fun n : ℕ => F ((n : ℕ) / N)]
  have : (N:ℝ) ≠ 0 := by exact_mod_cast NeZero.ne N
  rw [div_self this]; simp

lemma coarse_mass (b M : ℕ) [NeZero b] [NeZero M] (F : ℝ → ℝ) :
    coarse b (mass (b * M) F) = mass M F := by
  obtain ⟨E, h1, _, _⟩ := exists_siteEquiv M b
  have : NeZero (b * M) := ⟨Nat.mul_ne_zero (NeZero.ne b) (NeZero.ne M)⟩
  have hb : (b:ℝ) ≠ 0 := by exact_mod_cast NeZero.ne b
  have hM : (M:ℝ) ≠ 0 := by exact_mod_cast NeZero.ne M
  funext i
  have hv : ∀ y : Fin b, (site i (y:ℕ) : ZMod (b * M)).val = b * i.val + y := fun y => by
    rw [site, ← h1 (i, y), ZMod.natCast_zmod_val]
  have h : ∀ y : Fin b, mass (b * M) F (site i y) =
      (fun n : ℕ => F ((b * i.val + (n + 1 : ℕ) : ℝ) / (b * M)) - F ((b * i.val + (n : ℕ)) / (b * M))) y := by
    intro y; unfold mass; rw [hv]; push_cast; congr 3; ring
  unfold coarse
  simp only [h]
  rw [Fin.sum_univ_eq_sum_range fun n : ℕ => F ((b * i.val + (n + 1 : ℕ) : ℝ) / (b * M)) - F ((b * i.val + (n : ℕ)) / (b * M)),
    Finset.sum_range_sub fun n : ℕ => F ((b * i.val + (n : ℕ) : ℝ) / (b * M))]
  unfold mass
  congr 2
  · field_simp
  · push_cast; rw [add_zero, mul_div_mul_left _ _ hb]

lemma red_mass (c N : ℕ) [NeZero c] [NeZero N] (F : ℝ → ℝ) : ∀ n, red c N n (mass (lev c N n) F) = mass N F
  | 0 => rfl
  | n + 1 => by
    have : NeZero (4 * c) := ⟨Nat.mul_ne_zero (by norm_num) (NeZero.ne c)⟩
    change red c N n (coarse (4 * c) (mass (4 * c * lev c N n) F)) = _
    rw [coarse_mass, red_mass c N F n]

/-- The cost of a test of bounded density, up to an error `2W/M`. -/
lemma cost_mass (c N : ℕ) [NeZero c] [NeZero N] {H : ℝ → ℝ} {W W₁ : ℝ} (hW : 0 ≤ W)
    (hH : ∀ x y, |H x - H y| ≤ W * |x - y| + W₁) : ∀ n, W₁ ≤ 2 * W / (lev c N n : ℕ) →
    cost c N n (mass (lev c N n) H) ≤ 9 * W ^ 2 * (1 / N - 1 / (lev c N n : ℕ))
  | 0 => fun _ => by change (0:ℝ) ≤ 9 * W ^ 2 * (1 / N - 1 / N); simp
  | n + 1 => fun h1 => by
    have : NeZero (4 * c) := ⟨Nat.mul_ne_zero (by norm_num) (NeZero.ne c)⟩
    have : NeZero (4 * c * lev c N n) := instNeZeroNatLev c N (n + 1)
    have c1 : (1:ℝ) ≤ c := by exact_mod_cast NeZero.pos c
    have L0 : (0:ℝ) < (lev c N n : ℕ) := by exact_mod_cast NeZero.pos (lev c N n)
    have eL : ((lev c N (n + 1) : ℕ) : ℝ) = 4 * c * (lev c N n : ℕ) := by
      change ((4 * c * lev c N n : ℕ) : ℝ) = _; push_cast; ring
    have hle : 1 / ((lev c N (n + 1) : ℕ) : ℝ) ≤ 1 / (lev c N n : ℕ) / 4 := by
      rw [eL, div_div]; exact one_div_le_one_div_of_le (by positivity) (by nlinarith)
    have ih := cost_mass c N hW hH n (h1.trans (by
      rw [mul_div_assoc, mul_div_assoc, div_eq_mul_one_div, div_eq_mul_one_div W]
      have := mul_le_mul_of_nonneg_left hle hW
      have := mul_nonneg hW (one_div_nonneg.2 L0.le)
      linarith))
    change ∑ x : ZMod (4 * c * lev c N n), mass (4 * c * lev c N n) H x ^ 2 +
      cost c N n (coarse (4 * c) (mass (4 * c * lev c N n) H)) ≤ _
    rw [coarse_mass]
    obtain ⟨L, hL⟩ : ∃ L : ℝ, L = ((lev c N (n + 1) : ℕ) : ℝ) := ⟨_, rfl⟩
    have hL' : ((4 * c * lev c N n : ℕ) : ℝ) = L := by rw [hL]; rfl
    have Lp : 0 < L := by rw [hL, eL]; positivity
    rw [← hL] at h1 hle ⊢
    have hm : ∀ x, mass (4 * c * lev c N n) H x ^ 2 ≤ (3 * W / L) ^ 2 := fun x => by
      unfold mass
      rw [hL', ← sq_abs]
      refine pow_le_pow_left₀ (abs_nonneg _) ((hH _ _).trans ?_) 2
      have : ((ZMod.val x : ℝ) + 1) / L - (ZMod.val x : ℝ) / L = 1 / L := by ring
      rw [this, abs_of_pos (by positivity)]
      calc _ ≤ W * (1 / L) + 2 * W / L := by linarith
        _ = _ := by ring
    have hs : ∑ x : ZMod (4 * c * lev c N n), mass (4 * c * lev c N n) H x ^ 2 ≤ 9 * W ^ 2 * (1 / L) := by
      refine (Finset.sum_le_sum fun x _ => hm x).trans (le_of_eq ?_)
      rw [Finset.sum_const, card_univ, ZMod.card, nsmul_eq_mul, hL']; field_simp; ring
    have := mul_le_mul_of_nonneg_left hle (by positivity : 0 ≤ 9 * W ^ 2)
    have h9 := mul_nonneg (by positivity : 0 ≤ 9 * W ^ 2) (one_div_nonneg.2 L0.le)
    nlinarith

/-- `IsSmooth` kernels are periodic. -/
lemma smooth_periodic {K : ℝ → ℝ → ℝ} {a : ℤ × ℤ → ℂ} (h : IsSmooth K a) (x y : ℝ) (m n : ℤ) :
    K (x + m) (y + n) = K x y := by
  rw [h.2, h.2]
  congr 2; funext p; congr 1
  unfold ch
  rw [Complex.exp_eq_exp_iff_exists_int]
  exact ⟨p.1 * m + p.2 * n, by push_cast; ring⟩

lemma smooth_bound {K : ℝ → ℝ → ℝ} {a : ℤ × ℤ → ℂ} (h : IsSmooth K a) (x y : ℝ) : |K x y| ≤ kNorm a := by
  rw [h.2]
  have e : ∀ p, ‖a p * ch p x y‖ = ‖a p‖ := fun p => by
    unfold ch; rw [norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one]
  have one_le : ∀ p : ℤ × ℤ, ‖a p‖ ≤ ‖a p‖ * kw p := fun p =>
    le_mul_of_one_le_right (norm_nonneg _) (one_le_kw p)
  have s : Summable fun p => ‖a p * ch p x y‖ := by
    simp only [e]; exact Summable.of_nonneg_of_le (fun _ => norm_nonneg _) one_le h.1
  refine (Complex.abs_re_le_norm _).trans ((norm_tsum_le_tsum_norm s).trans ?_)
  exact s.tsum_le_tsum (fun p => (e p).trans_le (one_le p)) h.1

lemma smooth_zero : IsSmooth (fun _ _ => 0) 0 ∧ kNorm 0 ≤ 1 / 48 := by
  refine ⟨⟨by simp, fun x y => by simp⟩, by simp [kNorm]⟩

end Schmid.Scale
