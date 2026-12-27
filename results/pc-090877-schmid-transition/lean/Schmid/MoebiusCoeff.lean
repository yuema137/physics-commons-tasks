import Schmid.MoebiusLift
import Schmid.DensityStep

/-!
# The matrix of a hyperbolic Moebius map on the modes

`B(z) = (z + r)/(1 + r z)`, `0 ≤ r < 1`, and `B(z)^m = ∑_k bc r m k z^k`.

* `bc_series`, `bc_weight` : absolute convergence, also with the weight `k`, on `|z| ≤ 1`.
* `bc_orth` : `∑_k k (bc r m k) (bc r n k) = m δ_{mn}`: the Dirichlet form is invariant.
* `bc_limit` : `bc r m k → 0` for `r → 1`, `k ≥ 1`.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

/-- Taylor coefficients of `(z+r)/(1+rz)`. -/
noncomputable def q1 (r : ℝ) : ℕ → ℝ
  | 0 => r
  | j + 1 => (1 - r ^ 2) * (-r) ^ j

/-- Taylor coefficients of `((z+r)/(1+rz))^m`. -/
noncomputable def bc (r : ℝ) : ℕ → ℕ → ℝ
  | 0 => fun k => if k = 0 then 1 else 0
  | m + 1 => fun k => ∑ p ∈ antidiagonal k, bc r m p.1 * q1 r p.2

lemma q1_series {r : ℝ} {z : ℂ} (hz : ‖(r:ℂ) * z‖ < 1) :
    (Summable fun j => ‖(q1 r j : ℂ) * z ^ j‖) ∧ HasSum (fun j => (q1 r j : ℂ) * z ^ j) ((z + r) / (1 + r * z)) := by
  have hz' : ‖-((r:ℂ) * z)‖ < 1 := by rwa [norm_neg]
  have e : ∀ j, (q1 r (j + 1) : ℂ) * z ^ (j + 1) = ((1 - r ^ 2) * z) * (-((r:ℂ) * z)) ^ j := fun j => by
    unfold q1; push_cast; rw [neg_pow ((r:ℂ) * z), mul_pow, neg_pow (r:ℂ)]; ring
  have g := (hasSum_geometric_of_norm_lt_one hz').mul_left ((1 - (r:ℂ) ^ 2) * z)
  constructor
  · rw [← summable_nat_add_iff 1]
    simp only [e, norm_mul, norm_pow]
    exact (summable_geometric_of_lt_one (norm_nonneg _) hz').mul_left _
  · rw [← hasSum_nat_add_iff' 1]
    refine HasSum.congr_fun (f := fun j => (1 - (r:ℂ) ^ 2) * z * (-((r:ℂ) * z)) ^ j) ?_ e
    have nz : 1 + (r:ℂ) * z ≠ 0 := fun h => by
      rw [show (r:ℂ) * z = -1 by linear_combination h, norm_neg, norm_one] at hz; exact lt_irrefl _ hz
    have v : (z + r) / (1 + r * z) - ∑ i ∈ range 1, (q1 r i : ℂ) * z ^ i = (1 - (r:ℂ) ^ 2) * z * (1 - -((r:ℂ) * z))⁻¹ := by
      rw [Finset.sum_range_one, pow_zero, mul_one, sub_neg_eq_add, show q1 r 0 = r from rfl, div_sub' nz, div_eq_mul_inv]; ring
    rw [v]; exact g

lemma bc_series {r : ℝ} {z : ℂ} (hz : ‖(r:ℂ) * z‖ < 1) (m : ℕ) :
    (Summable fun k => ‖(bc r m k : ℂ) * z ^ k‖) ∧ HasSum (fun k => (bc r m k : ℂ) * z ^ k) (((z + r) / (1 + r * z)) ^ m) := by
  induction m with
  | zero =>
    have e : ∀ k, k ≠ 0 → (bc r 0 k : ℂ) * z ^ k = 0 := fun k hk => by simp [bc, hk]
    refine ⟨summable_of_ne_finset_zero (s := {0}) fun k hk => by rw [e k (by simpa using hk), norm_zero], ?_⟩
    have := hasSum_single 0 e
    simpa [bc] using this
  | succ m ih =>
    obtain ⟨s1, h1⟩ := q1_series hz
    obtain ⟨s2, h2⟩ := ih
    have e : ∀ k, (bc r (m + 1) k : ℂ) * z ^ k = ∑ p ∈ antidiagonal k, ((bc r m p.1 : ℂ) * z ^ p.1) * ((q1 r p.2 : ℂ) * z ^ p.2) := fun k => by
      rw [show bc r (m + 1) k = ∑ p ∈ antidiagonal k, bc r m p.1 * q1 r p.2 from rfl]
      push_cast; rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun p hp => ?_
      rw [← mem_antidiagonal.1 hp, pow_add]; ring
    simp only [e]
    have s := summable_norm_sum_mul_antidiagonal_of_summable_norm s2 s1
    refine ⟨s, ?_⟩
    have t := tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm s2 s1
    rw [h1.tsum_eq, h2.tsum_eq, ← pow_succ] at t
    rw [t]; exact s.of_norm.hasSum

lemma bc_weight {r : ℝ} (r0 : 0 ≤ r) (r1 : r < 1) (m : ℕ) : Summable fun k : ℕ => (k:ℝ) * |bc r m k| := by
  obtain ⟨R, hR⟩ : ∃ R : ℝ, R = 2 / (1 + r) := ⟨_, rfl⟩
  have hR1 : 1 < R := by rw [hR, lt_div_iff₀ (by linarith)]; linarith
  have hz : ‖(r:ℂ) * (R:ℂ)‖ < 1 := by
    rw [← Complex.ofReal_mul, Complex.norm_real, Real.norm_of_nonneg (by positivity), hR, ← mul_div_assoc, div_lt_one (by linarith)]; linarith
  have s := (bc_series hz m).1
  refine Summable.of_nonneg_of_le (fun k => by positivity) (fun k => ?_) (s.mul_left (1 / (R - 1)))
  have b := one_add_mul_le_pow (show (-2:ℝ) ≤ R - 1 by linarith) k
  rw [add_sub_cancel] at b
  rw [norm_mul, norm_pow, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs, Real.norm_of_nonneg (by linarith), mul_comm (k:ℝ), mul_left_comm]
  refine mul_le_mul_of_nonneg_left ?_ (abs_nonneg _)
  rw [one_div, ← div_eq_inv_mul, le_div_iff₀ (by linarith)]; linarith

lemma bc_abs {r : ℝ} (r0 : 0 ≤ r) (r1 : r < 1) (m : ℕ) : Summable fun k : ℕ => |bc r m k| := by
  have := (bc_series (r := r) (z := 1) (by rw [mul_one, Complex.norm_real, Real.norm_of_nonneg r0]; exact r1) m).1
  simpa using this

lemma e1_circ (m : ℕ) (x : ℝ) : e1 m x = circ x ^ m := by
  unfold e1 circ; rw [← Complex.exp_nat_mul]; congr 1; push_cast; ring

lemma e1_add' (k l : ℤ) (x : ℝ) : e1 k x * e1 l x = e1 (k + l) x := by
  unfold e1; rw [← Complex.exp_add]; congr 1; push_cast; ring

/-- `e_m ∘ g` for a lift `g` of `B`. -/
lemma bc_comp {r : ℝ} (r0 : 0 ≤ r) (r1 : r < 1) {g : ℝ → ℝ} (hg : ∀ x, circ (g x) = (circ x + r) / (1 + r * circ x)) (m : ℕ) (x : ℝ) :
    HasSum (fun k : ℕ => (bc r m k : ℂ) * e1 k x) (e1 m (g x)) := by
  have := (bc_series (r := r) (z := circ x) (by rw [norm_mul, circ_norm, mul_one, Complex.norm_real, Real.norm_of_nonneg r0]; exact r1) m).2
  rw [e1_circ, hg]; simpa only [e1_circ] using this

/-- Termwise integration against a bounded continuous function. -/
lemma int_series {u : ℕ → ℂ} (hu : Summable fun k => ‖u k‖) {F h : ℝ → ℂ} (hF : ∀ x, HasSum (fun k : ℕ => u k * e1 k x) (F x))
    (hh : Continuous h) {M : ℝ} (hM : ∀ x, ‖h x‖ ≤ M) :
    HasSum (fun k : ℕ => u k * ∫ x in (0:ℝ)..1, e1 k x * h x) (∫ x in (0:ℝ)..1, F x * h x) := by
  have := intervalIntegral.hasSum_integral_of_dominated_convergence (μ := volume) (a := 0) (b := 1)
    (F := fun (k : ℕ) x => u k * (e1 k x * h x)) (f := fun x => F x * h x) (fun k _ => ‖u k‖ * M)
    (fun k => (continuous_const.mul ((e1_cont k).mul hh)).aestronglyMeasurable)
    (fun k => Eventually.of_forall fun x _ => by
      rw [norm_mul, norm_mul, norm_e1, one_mul]; exact mul_le_mul_of_nonneg_left (hM x) (norm_nonneg _))
    (Eventually.of_forall fun x _ => hu.mul_right M) intervalIntegrable_const
    (Eventually.of_forall fun x _ => by simpa only [mul_assoc] using (hF x).mul_right (h x))
  simpa only [intervalIntegral.integral_const_mul] using this

/-- **Invariance of the Dirichlet form.** -/
theorem bc_orth {r : ℝ} (r0 : 0 ≤ r) (r1 : r < 1) (m n : ℕ) :
    HasSum (fun k : ℕ => (k:ℝ) * (bc r m k * bc r n k)) (if m = n then (m:ℝ) else 0) := by
  have hw : ‖(-(r:ℂ))‖ < 1 := by rw [norm_neg, Complex.norm_real, Real.norm_of_nonneg r0]; exact r1
  obtain ⟨g, g1, gd, gc, gp, gm⟩ := moebius_lift (ρ := 1) (w := -(r:ℂ)) (by simp) hw
  have hg : ∀ x, circ (g x) = (circ x + r) / (1 + r * circ x) := fun x => by rw [gm]; simp
  obtain ⟨g', hg'⟩ : ∃ g' : ℝ → ℝ, g' = fun x => (1 - ‖(-(r:ℂ))‖ ^ 2) / ‖1 - (starRingEnd ℂ) (-(r:ℂ)) * circ x‖ ^ 2 := ⟨_, rfl⟩
  have gd' : ∀ x, HasDerivAt g (g' x) x := fun x => by rw [hg']; exact gd x
  have gc' : Continuous g' := by rw [hg']; exact gc
  have cg : Continuous g := continuous_iff_continuousAt.2 fun x => (gd x).continuousAt
  have cc : ∀ k : ℤ, Continuous fun x => e1 k (g x) := fun k => (e1_cont k).comp cg
  have de : ∀ (k : ℤ) x, HasDerivAt (fun x => e1 k (g x)) (2 * Real.pi * Complex.I * k * e1 k (g x) * g' x) x := fun k x => by
    have := (e1_deriv k (g x)).scomp x (gd' x)
    refine this.congr_deriv ?_
    rw [Complex.real_smul]; ring
  have e10 : ∀ k : ℤ, e1 k (1:ℝ) = e1 k 0 := fun k => by have := e1_int k 1 0; rw [zero_add, Int.cast_one] at this; exact this
  have g01 : ∀ k : ℤ, e1 k (g 1) = e1 k (g 0) := fun k => by
    have h := g1 0; rw [zero_add] at h
    have := e1_int k 1 (g 0); rw [Int.cast_one] at this; rw [h, this]
  have cG : Continuous fun x => (g' x : ℂ) := Complex.continuous_ofReal.comp gc'
  -- coefficients as integrals
  have co : ∀ (m k : ℕ), (bc r m k : ℂ) = ∫ x in (0:ℝ)..1, e1 m (g x) * e1 (-k) x := fun m k => by
    have hs := int_series (u := fun k => (bc r m k : ℂ)) (by simpa using bc_abs r0 r1 m) (bc_comp r0 r1 hg m) (e1_cont (-k)) (M := 1) fun x => (norm_e1 _ _).le
    have t := hs.tsum_eq
    rw [tsum_eq_single k fun l hl => by
      simp only [e1_add']; rw [e1_integral, ite_eq_right (by omega), mul_zero]] at t
    simp only [e1_add'] at t
    rw [e1_integral, ite_eq_left (by omega), mul_one] at t; exact t
  -- integration by parts
  have parts : ∀ (m k : ℕ), (k:ℂ) * bc r m k = m * ∫ x in (0:ℝ)..1, e1 (-k) x * (g' x * e1 m (g x)) := fun m k => by
    have d : ∀ x, HasDerivAt (fun x => e1 m (g x) * e1 (-k) x)
        (2 * Real.pi * Complex.I * (m * (e1 (-k) x * (g' x * e1 m (g x))) - k * (e1 m (g x) * e1 (-k) x))) x := fun x => by
      refine ((de m x).mul (e1_deriv (-k) x)).congr_deriv ?_
      push_cast; ring
    have c1 : Continuous fun x => (m:ℂ) * (e1 (-k) x * (g' x * e1 m (g x))) := continuous_const.mul ((e1_cont _).mul (cG.mul (cc m)))
    have c2 : Continuous fun x => (k:ℂ) * (e1 m (g x) * e1 (-k) x) := continuous_const.mul ((cc m).mul (e1_cont _))
    have I := intervalIntegral.integral_eq_sub_of_hasDerivAt (a := 0) (b := 1) (fun x _ => d x) ((continuous_const.mul (c1.sub c2)).intervalIntegrable _ _)
    rw [g01, e10, sub_self, intervalIntegral.integral_const_mul, intervalIntegral.integral_sub (c1.intervalIntegrable _ _) (c2.intervalIntegrable _ _),
      intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul, ← co] at I
    have p : (2 * Real.pi * Complex.I : ℂ) ≠ 0 := by simp [Real.pi_pos.ne']
    have := (mul_eq_zero.1 I).resolve_left p
    linear_combination -this
  -- the pairing
  have conj : ∀ x, HasSum (fun k : ℕ => (bc r n k : ℂ) * e1 (-k) x) (e1 (-n) (g x)) := fun x => by
    have := (bc_comp r0 r1 hg n x).map (starRingEnd ℂ) Complex.continuous_conj
    rw [e1_conj] at this
    refine this.congr_fun fun k => ?_
    simp [e1_conj]
  obtain ⟨M, hM⟩ : ∃ M, ∀ x ∈ Set.Icc (0:ℝ) 1, ‖(g' x : ℂ)‖ ≤ M := isCompact_Icc.exists_bound_of_continuousOn cG.continuousOn
  have key : HasSum (fun k : ℕ => (bc r n k : ℂ) * ∫ x in (0:ℝ)..1, e1 (-k) x * (g' x * e1 m (g x)))
      (∫ x in (0:ℝ)..1, e1 (-n) (g x) * (g' x * e1 m (g x))) := by
    have := intervalIntegral.hasSum_integral_of_dominated_convergence (μ := volume) (a := 0) (b := 1)
      (F := fun (k : ℕ) x => (bc r n k : ℂ) * (e1 (-k) x * (g' x * e1 m (g x)))) (f := fun x => e1 (-n) (g x) * (g' x * e1 m (g x)))
      (fun k _ => |bc r n k| * M)
      (fun k => (continuous_const.mul ((e1_cont _).mul (cG.mul (cc m)))).aestronglyMeasurable)
      (fun k => Eventually.of_forall fun x hx => by
        rw [Set.uIoc_of_le zero_le_one] at hx
        rw [norm_mul, norm_mul, norm_mul, norm_e1, norm_e1, one_mul, mul_one, Complex.norm_real, Real.norm_eq_abs]
        exact mul_le_mul_of_nonneg_left (hM x ⟨hx.1.le, hx.2⟩) (abs_nonneg _))
      (Eventually.of_forall fun x _ => (bc_abs r0 r1 n).mul_right M) intervalIntegrable_const
      (Eventually.of_forall fun x _ => by simpa only [mul_assoc] using (conj x).mul_right ((g' x : ℂ) * e1 m (g x)))
    simpa only [intervalIntegral.integral_const_mul] using this
  have val : (m:ℂ) * ∫ x in (0:ℝ)..1, e1 (-n) (g x) * (g' x * e1 m (g x)) = ((if m = n then (m:ℝ) else 0 : ℝ) : ℂ) := by
    have e : ∀ x, e1 (-n) (g x) * (g' x * e1 m (g x)) = e1 ((m:ℤ) - n) (g x) * g' x := fun x => by
      rw [mul_left_comm, e1_add', show -(n:ℤ) + m = m - n by ring]; ring
    simp only [e]
    split_ifs with h
    · subst h
      have e0 : ∀ x, e1 ((m:ℤ) - m) (g x) * g' x = g' x := fun x => by rw [sub_self]; simp [e1]
      simp only [e0]
      have := intervalIntegral.integral_eq_sub_of_hasDerivAt (a := 0) (b := 1) (fun x _ => gd' x) (gc'.intervalIntegrable _ _)
      have h1 := g1 0; rw [zero_add] at h1
      rw [intervalIntegral.integral_ofReal, this, h1]; simp
    · have k0 : (m:ℤ) - n ≠ 0 := by omega
      have c : Continuous fun x => 2 * Real.pi * Complex.I * ((m:ℤ) - n : ℤ) * (e1 ((m:ℤ) - n) (g x) * g' x) := continuous_const.mul ((cc _).mul cG)
      have I := intervalIntegral.integral_eq_sub_of_hasDerivAt (a := 0) (b := 1)
        (fun x _ => (de ((m:ℤ) - n) x).congr_deriv (mul_assoc _ _ _)) (c.intervalIntegrable _ _)
      rw [g01, sub_self, intervalIntegral.integral_const_mul] at I
      rw [(mul_eq_zero.1 I).resolve_left (two_pi_ne k0)]; simp
  have fin := key.mul_left (m:ℂ)
  rw [val] at fin
  rw [← Complex.hasSum_ofReal]
  refine fin.congr_fun fun k => ?_
  have := parts m k
  push_cast; linear_combination (bc r n k : ℂ) * this

lemma q1_limit (j : ℕ) : Continuous (fun r => q1 r j) ∧ q1 1 j = if j = 0 then 1 else 0 := by
  cases j with
  | zero => exact ⟨continuous_id, by simp [q1]⟩
  | succ j => exact ⟨by unfold q1; fun_prop, by simp [q1]⟩

/-- `B → 1` for `r → 1`. -/
lemma bc_limit (m k : ℕ) : Continuous (fun r => bc r m k) ∧ bc 1 m k = if k = 0 then 1 else 0 := by
  induction m generalizing k with
  | zero => exact ⟨continuous_const, rfl⟩
  | succ m ih =>
    constructor
    · unfold bc; exact continuous_finsetSum _ fun p _ => (ih p.1).1.mul (q1_limit p.2).1
    · rw [show bc 1 (m + 1) k = ∑ p ∈ antidiagonal k, bc 1 m p.1 * q1 1 p.2 from rfl]
      simp only [(ih _).2, (q1_limit _).2]
      split_ifs with hk
      · subst hk; simp
      · refine Finset.sum_eq_zero fun p hp => ?_
        rw [mem_antidiagonal] at hp
        by_cases h1 : p.1 = 0
        · have h2 : p.2 ≠ 0 := by omega
          simp [h2]
        · rw [ite_eq_right h1, zero_mul]

end Schmid.Scale
