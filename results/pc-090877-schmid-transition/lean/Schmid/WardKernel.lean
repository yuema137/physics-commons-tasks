import Schmid.WardExpand
import Schmid.TrigTests
import Schmid.SmoothMaps

/-!
# The first order of `K_s` for `ξ = Re(λ e^{2πinx})` (proof of Theorem 6.3, right side)

`dK_s/ds = Re(-2πiλ ∑_{j=1}^{n-1} e_j(x) e_{n-j}(y))` + terms in one variable, diagonal included.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

/-- `(z^n - z'^n)(z+z') = (z-z')(z^n + z'^n + 2∑_{0<j<n} z^j z'^{n-j})`. -/
lemma geom_id (z w : ℂ) {n : ℕ} (hn : 1 ≤ n) :
    (z ^ n - w ^ n) * (z + w) = (z - w) * (z ^ n + w ^ n + 2 * ∑ j ∈ Ico 1 n, z ^ j * w ^ (n - j)) := by
  induction n, hn using Nat.le_induction with
  | base => simp
  | succ n hn ih =>
    have e : ∑ j ∈ Ico 1 (n + 1), z ^ j * w ^ (n + 1 - j) = w * ∑ j ∈ Ico 1 n, z ^ j * w ^ (n - j) + z ^ n * w := by
      rw [Finset.sum_Ico_succ_top hn, Finset.mul_sum]
      congr 1
      · refine Finset.sum_congr rfl fun j hj => ?_
        rw [Finset.mem_Ico] at hj
        rw [show n + 1 - j = (n - j) + 1 by omega, pow_succ]; ring
      · rw [show n + 1 - n = 1 by omega, pow_one]
    rw [e, pow_succ, pow_succ]
    linear_combination w * ih

lemma e1_npow (n : ℕ) (x : ℝ) : e1 n x = e1 1 x ^ n := by
  unfold e1; rw [← Complex.exp_nat_mul]; congr 1; push_cast; ring

/-- `cot(π(x-y)) = i (z+z')/(z-z')`. -/
lemma cot_id {x y : ℝ} (h : Real.sin (Real.pi * (x - y)) ≠ 0) :
    ((Real.cos (Real.pi * (x - y)) / Real.sin (Real.pi * (x - y)) : ℝ) : ℂ) * (e1 1 x - e1 1 y) = Complex.I * (e1 1 x + e1 1 y) := by
  obtain ⟨m, hm⟩ : ∃ m, m = Complex.exp (((Real.pi * (x + y) : ℝ) : ℂ) * Complex.I) := ⟨_, rfl⟩
  obtain ⟨p, hp⟩ : ∃ p, p = Complex.exp (((Real.pi * (x - y) : ℝ) : ℂ) * Complex.I) := ⟨_, rfl⟩
  obtain ⟨q, hq⟩ : ∃ q, q = Complex.exp (-((Real.pi * (x - y) : ℝ) : ℂ) * Complex.I) := ⟨_, rfl⟩
  have h1 : e1 1 x = m * p := by rw [hm, hp, e1, ← Complex.exp_add]; congr 1; push_cast; ring
  have h2 : e1 1 y = m * q := by rw [hm, hq, e1, ← Complex.exp_add]; congr 1; push_cast; ring
  have hc : ((Real.cos (Real.pi * (x - y)) : ℝ) : ℂ) = (p + q) / 2 := by rw [Complex.ofReal_cos, Complex.cos, hp, hq]
  have hs : ((Real.sin (Real.pi * (x - y)) : ℝ) : ℂ) = (q - p) * Complex.I / 2 := by rw [Complex.ofReal_sin, Complex.sin, hp, hq]
  have hs0 : ((Real.sin (Real.pi * (x - y)) : ℝ) : ℂ) ≠ 0 := by exact_mod_cast h
  rw [Complex.ofReal_div, div_mul_eq_mul_div, div_eq_iff hs0, hc, hs, h1, h2]
  linear_combination -(m * (p + q) * (q - p) / 2) * Complex.I_sq

section
variable (n : ℕ) (lam : ℂ)

/-- `ξ = Re(λ e^{2πinx})`. -/
noncomputable def xi (x : ℝ) : ℝ := (lam * e1 n x).re
/-- `ξ'`. -/
noncomputable def xi' (x : ℝ) : ℝ := (2 * Real.pi * Complex.I * n * lam * e1 n x).re

lemma xi_deriv (x : ℝ) : HasDerivAt (xi n lam) (xi' n lam x) x := by
  have h := (e1_deriv n x).const_mul lam
  have := Complex.reCLM.hasFDerivAt.comp_hasDerivAt x h
  refine this.congr_deriv ?_
  simp only [Complex.reCLM_apply, xi']; congr 1; push_cast; ring

lemma xi_poly (x : ℝ) : (xi n lam x : ℂ) = lam / 2 * e1 n x + (starRingEnd ℂ) lam / 2 * e1 (-n) x := by
  unfold xi
  rw [Complex.re_eq_add_conj, map_mul, e1_conj]; ring

/-- First derivative of the kernel, off the diagonal. -/
noncomputable def k1 (x y : ℝ) : ℝ :=
  -(Real.pi * (xi n lam x - xi n lam y) * (Real.cos (Real.pi * (x - y)) / Real.sin (Real.pi * (x - y)))) +
    xi' n lam x / 2 + xi' n lam y / 2

lemma k1_eq (hn : 1 ≤ n) {x y : ℝ} (h : Real.sin (Real.pi * (x - y)) ≠ 0) :
    k1 n lam x y = (-(2 * Real.pi * Complex.I) * lam * ∑ j ∈ Ico 1 n, e1 j x * e1 ((n - j : ℕ) : ℤ) y).re +
      (Real.pi * Complex.I * (n - 1) * lam * e1 n x).re + (Real.pi * Complex.I * (n - 1) * lam * e1 n y).re := by
  obtain ⟨c, hc⟩ : ∃ c : ℝ, c = Real.cos (Real.pi * (x - y)) / Real.sin (Real.pi * (x - y)) := ⟨_, rfl⟩
  have ci := cot_id h
  rw [← hc] at ci
  have g := geom_id (e1 1 x) (e1 1 y) hn
  have hne : e1 1 x - e1 1 y ≠ 0 := fun h0 => by
    have := norm_e1_sub x y
    rw [h0, norm_zero] at this
    exact h (abs_eq_zero.1 (by linarith))
  have key : (c : ℂ) * (e1 n x - e1 n y) = Complex.I * (e1 n x + e1 n y + 2 * ∑ j ∈ Ico 1 n, e1 j x * e1 ((n - j : ℕ) : ℤ) y) := by
    apply mul_right_cancel₀ hne
    simp only [e1_npow n, e1_npow (n - _), fun j : ℕ => e1_npow j x]
    linear_combination (e1 1 x ^ n - e1 1 y ^ n) * ci + Complex.I * g
  have e : (k1 n lam x y : ℝ) = (-(Real.pi * lam * ((c : ℂ) * (e1 n x - e1 n y))) + Real.pi * Complex.I * n * lam * e1 n x
      + Real.pi * Complex.I * n * lam * e1 n y).re := by
    have e2 : -(Real.pi * lam * ((c : ℂ) * (e1 n x - e1 n y))) = ((-(Real.pi * c) : ℝ) : ℂ) * (lam * e1 n x - lam * e1 n y) := by
      push_cast; ring
    have e3 : ∀ t, Real.pi * Complex.I * n * lam * e1 n t = ((1 / 2 : ℝ) : ℂ) * (2 * Real.pi * Complex.I * n * lam * e1 n t) := fun t => by
      push_cast; ring
    rw [Complex.add_re, Complex.add_re, e2, e3, e3, Complex.re_ofReal_mul, Complex.re_ofReal_mul, Complex.re_ofReal_mul, Complex.sub_re,
      k1, ← hc]
    unfold xi xi'; ring
  rw [e, key, ← Complex.add_re, ← Complex.add_re]
  congr 1; ring

lemma reparam_lim {x y : ℝ} (h : ∀ z : ℤ, x - y ≠ z) :
    Tendsto (fun t : ℝ => reparamK (xi n lam) (xi' n lam) t x y / t) (𝓝[≠] 0) (𝓝 (k1 n lam x y)) := by
  have hs := sin_ne h
  have e : ∀ t : ℝ, reparamK (xi n lam) (xi' n lam) t x y =
      -Real.log (Real.sin (Real.pi * ((x + t * xi n lam x) - (y + t * xi n lam y))) / Real.sin (Real.pi * (x - y)))
      + Real.log (1 + t * xi' n lam x) / 2 + Real.log (1 + t * xi' n lam y) / 2 := fun t => by
    unfold reparamK
    rw [ite_eq_right (by push Not; exact h), Real.log_abs]
  have d1 : HasDerivAt (fun t : ℝ => Real.sin (Real.pi * ((x + t * xi n lam x) - (y + t * xi n lam y))) / Real.sin (Real.pi * (x - y)))
      (Real.cos (Real.pi * (x - y)) * (Real.pi * (xi n lam x - xi n lam y)) / Real.sin (Real.pi * (x - y))) 0 := by
    have h1 : HasDerivAt (fun t : ℝ => Real.pi * ((x + t * xi n lam x) - (y + t * xi n lam y))) (Real.pi * (xi n lam x - xi n lam y)) 0 := by
      have := ((((hasDerivAt_id (0:ℝ)).mul_const (xi n lam x)).const_add x).sub (((hasDerivAt_id (0:ℝ)).mul_const (xi n lam y)).const_add y)).const_mul Real.pi
      simpa using this
    have := h1.sin.div_const (Real.sin (Real.pi * (x - y)))
    simpa using this
  have d2 : ∀ b : ℝ, HasDerivAt (fun t : ℝ => Real.log (1 + t * b) / 2) (b / 2) 0 := fun b => by
    have h1 : HasDerivAt (fun t : ℝ => 1 + t * b) b 0 := by simpa using ((hasDerivAt_id (0:ℝ)).mul_const b).const_add 1
    have := (h1.log (by simp)).div_const 2
    simpa using this
  have d3 := d1.log (by simp [hs])
  have D := (d3.neg.add (d2 (xi' n lam x))).add (d2 (xi' n lam y))
  have T := D.tendsto_slope_zero
  have v : -(Real.cos (Real.pi * (x - y)) * (Real.pi * (xi n lam x - xi n lam y)) / Real.sin (Real.pi * (x - y)) /
      (Real.sin (Real.pi * ((x + 0 * xi n lam x) - (y + 0 * xi n lam y))) / Real.sin (Real.pi * (x - y)))) + xi' n lam x / 2 + xi' n lam y / 2 =
      k1 n lam x y := by
    unfold k1; rw [zero_mul, zero_mul, add_zero, add_zero, div_self hs]; ring
  rw [v] at T
  refine T.congr fun t => ?_
  rw [e]
  simp only [Pi.add_apply, Pi.neg_apply, zero_add, zero_mul, add_zero, div_self hs, Real.log_one, smul_eq_mul, neg_zero, zero_div, sub_zero]
  try beta_reduce
  ring

section
variable {N : ℕ} [NeZero N]

lemma site_ne {i j : ZMod N} (h : i ≠ j) (z : ℤ) : (i.val : ℝ) / N - (j.val : ℝ) / N ≠ z := by
  intro hz
  have hN := P_pos N
  rw [← sub_div, div_eq_iff hN.ne'] at hz
  have hz' : (i.val : ℤ) - j.val = z * N := by exact_mod_cast hz
  have h1 := ZMod.val_lt i
  have h2 := ZMod.val_lt j
  have hz0 : z = 0 := by
    by_contra hne
    rcases lt_or_gt_of_ne hne with h3 | h3
    · have : z * N ≤ -1 * N := mul_le_mul_of_nonneg_right (by omega) (by positivity)
      omega
    · have : 1 * (N:ℤ) ≤ z * N := mul_le_mul_of_nonneg_right (by omega) (by positivity)
      omega
  subst hz0
  exact h (ZMod.val_injective N (by omega))

lemma Um_conj (k : ℤ) (u : ZMod N → ℝ) : (starRingEnd ℂ) (Um N k u) = Um N (-k) u := by
  unfold Um; rw [map_sum]
  exact Finset.sum_congr rfl fun i _ => by rw [map_mul, Complex.conj_ofReal, e1_conj]

/-- The first order form in terms of the modes. -/
theorem first_form (hn : 1 ≤ n) {d : ℝ} {aa : ℕ → ℤ × ℤ → ℂ} {s₀ : ℝ} (h₀ : 0 < s₀)
    (hK : ∀ s : ℝ, |s| ≤ s₀ → IsSmooth (reparamK (xi n lam) (xi' n lam) s) (fun p => ∑' m, aa m p * (s : ℂ) ^ m))
    (hR : ∀ u : ZMod N → ℝ, ∃ R : ℝ, ∀ t : ℝ, |t| ≤ s₀ →
        |Df N d (fun p => ∑' m, aa m p * (t : ℂ) ^ m) u - t * Df N d (aa 1) u| ≤ t ^ 2 * R)
    {u : ZMod N → ℝ} (hu : ∑ i, u i = 0) :
    (Df N d (aa 1) u : ℂ) = d * (-(Real.pi * Complex.I) * lam * ∑ j ∈ Ico 1 n, Um N j u * Um N ((n - j : ℕ) : ℤ) u +
      Real.pi * Complex.I * (starRingEnd ℂ) lam * ∑ j ∈ Ico 1 n, Um N (-j) u * Um N (-((n - j : ℕ) : ℤ)) u) := by
  obtain ⟨κ, hκ⟩ : ∃ κ : ZMod N → ZMod N → ℝ, κ = fun i j =>
      (-(2 * Real.pi * Complex.I) * lam * ∑ m ∈ Ico 1 n, e1 m ((i.val : ℝ) / N) * e1 ((n - m : ℕ) : ℤ) ((j.val : ℝ) / N)).re +
      ((Real.pi * Complex.I * (n - 1) * lam * e1 n ((i.val : ℝ) / N)).re + (Real.pi * Complex.I * (n - 1) * lam * e1 n ((j.val : ℝ) / N)).re) := ⟨_, rfl⟩
  have lim1 : ∀ i j : ZMod N, Tendsto (fun t : ℝ => reparamK (xi n lam) (xi' n lam) t ((i.val : ℝ) / N) ((j.val : ℝ) / N) / t) (𝓝[≠] 0) (𝓝 (κ i j)) := by
    intro i j
    by_cases h : i = j
    · subst h
      have z : κ i i = 0 := by
        rw [hκ]; beta_reduce
        rw [← Complex.add_re, ← Complex.add_re]
        have : ∀ m ∈ Ico 1 n, e1 m ((i.val : ℝ) / N) * e1 ((n - m : ℕ) : ℤ) ((i.val : ℝ) / N) = e1 n ((i.val : ℝ) / N) := fun m hm => by
          rw [Finset.mem_Ico] at hm
          rw [← e1_add]; congr 1; omega
        rw [Finset.sum_congr rfl this, Finset.sum_const, Nat.card_Ico, nsmul_eq_mul, Nat.cast_sub hn]
        rw [← Complex.zero_re]; congr 1; push_cast; ring
      rw [z]
      refine tendsto_const_nhds.congr fun t => ?_
      unfold reparamK; rw [ite_eq_left ⟨0, by simp⟩, zero_div]
    · have h2 := reparam_lim n lam (site_ne h)
      rw [k1_eq n lam hn (sin_ne (site_ne h)), add_assoc] at h2
      rw [hκ]; exact h2
  have lim2 : Tendsto (fun t : ℝ => Df N d (fun p => ∑' m, aa m p * (t : ℂ) ^ m) u / t) (𝓝[≠] 0) (𝓝 (d * ∑ i, ∑ j, u i * u j * κ i j)) := by
    have := (tendsto_finsetSum univ fun i _ => tendsto_finsetSum univ fun j _ => (lim1 i j).const_mul (u i * u j)).const_mul d
    refine this.congr' ?_
    have ev : ∀ᶠ t : ℝ in 𝓝[≠] 0, |t| ≤ s₀ := nhdsWithin_le_nhds (by
      filter_upwards [Metric.ball_mem_nhds (0:ℝ) h₀] with t h
      rw [Metric.mem_ball, dist_zero_right, Real.norm_eq_abs] at h; exact h.le)
    filter_upwards [ev] with t ht
    rw [Df, ← form_eq (hK t ht), mul_div_assoc, Finset.sum_div]
    congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_div]
    exact Finset.sum_congr rfl fun j _ => by ring
  have lim3 : Tendsto (fun t : ℝ => Df N d (fun p => ∑' m, aa m p * (t : ℂ) ^ m) u / t) (𝓝[≠] 0) (𝓝 (Df N d (aa 1) u)) := by
    obtain ⟨R, hR⟩ := hR u
    rw [tendsto_iff_dist_tendsto_zero]
    have t0 : Tendsto (fun t : ℝ => |t| * R) (𝓝[≠] 0) (𝓝 0) := by
      have : Continuous fun t : ℝ => |t| * R := by fun_prop
      have := this.tendsto 0
      rw [abs_zero, zero_mul] at this
      exact this.mono_left nhdsWithin_le_nhds
    refine squeeze_zero' (Filter.Eventually.of_forall fun _ => dist_nonneg) ?_ t0
    have ev : ∀ᶠ t : ℝ in 𝓝[≠] 0, |t| ≤ s₀ := nhdsWithin_le_nhds (by
      filter_upwards [Metric.ball_mem_nhds (0:ℝ) h₀] with t h
      rw [Metric.mem_ball, dist_zero_right, Real.norm_eq_abs] at h; exact h.le)
    filter_upwards [ev, self_mem_nhdsWithin] with t ht h0
    have h0' : t ≠ 0 := h0
    have p := abs_pos.2 h0'
    have := hR t ht
    rw [Real.dist_eq, show Df N d (fun p => ∑' m, aa m p * (t : ℂ) ^ m) u / t - Df N d (aa 1) u =
      (Df N d (fun p => ∑' m, aa m p * (t : ℂ) ^ m) u - t * Df N d (aa 1) u) / t by field_simp, abs_div, div_le_iff₀ p]
    refine this.trans (le_of_eq ?_)
    rw [← sq_abs]; ring
  have U := tendsto_nhds_unique lim3 lim2
  rw [cov_shift hu (A' := fun i j => (-(2 * Real.pi * Complex.I) * lam * ∑ m ∈ Ico 1 n, e1 m ((i.val : ℝ) / N) * e1 ((n - m : ℕ) : ℤ) ((j.val : ℝ) / N)).re)
    (fun i => (Real.pi * Complex.I * (n - 1) * lam * e1 n ((i.val : ℝ) / N)).re) fun i j => by rw [hκ]] at U
  have S : ∑ i, ∑ j, u i * u j * (-(2 * Real.pi * Complex.I) * lam * ∑ m ∈ Ico 1 n, e1 m ((i.val : ℝ) / N) * e1 ((n - m : ℕ) : ℤ) ((j.val : ℝ) / N)).re =
      (-(2 * Real.pi * Complex.I) * lam * ∑ m ∈ Ico 1 n, Um N m u * Um N ((n - m : ℕ) : ℤ) u).re := by
    have : -(2 * Real.pi * Complex.I) * lam * ∑ m ∈ Ico 1 n, Um N m u * Um N ((n - m : ℕ) : ℤ) u =
        ∑ i, ∑ j, ((u i * u j : ℝ) : ℂ) * (-(2 * Real.pi * Complex.I) * lam * ∑ m ∈ Ico 1 n, e1 m ((i.val : ℝ) / N) * e1 ((n - m : ℕ) : ℤ) ((j.val : ℝ) / N)) := by
      have hm : ∀ m : ℕ, Um N m u * Um N ((n - m : ℕ) : ℤ) u = ∑ i, ∑ j, ((u i * u j : ℝ) : ℂ) *
          (e1 m ((i.val : ℝ) / N) * e1 ((n - m : ℕ) : ℤ) ((j.val : ℝ) / N)) := fun m => by
        unfold Um; rw [Finset.sum_mul_sum]
        exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by push_cast; ring
      simp only [hm]
      rw [Finset.sum_comm, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.sum_comm, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [← Finset.mul_sum]; ring
    rw [this, Complex.re_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Complex.re_sum]
    exact Finset.sum_congr rfl fun j _ => by rw [Complex.re_ofReal_mul]
  rw [U, S, Complex.ofReal_mul, Complex.re_eq_add_conj]
  congr 1
  simp only [map_mul, map_neg, map_sum, Um_conj, Complex.conj_I, Complex.conj_ofReal, map_ofNat]
  ring
end
end

end Schmid.Scale
