import Schmid.Ginibre
import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.Analysis.Normed.Group.Tannery
import Mathlib.Algebra.QuadraticDiscriminant

/-!
# Second moments (last sentences of Lemmas 2.1 and 2.2)

For a neutral test `v` the paper's (1.2) reads `⟨(v·X)²⟩ = B(v,v) - ⟨B(v,q)²⟩_q`; `gas2` is its
numerator.  `gas2_compare` : under the hypotheses of `gas_compare`,
`⟨Y²⟩_{f,B} ≤ ⟨Y²⟩_{h,B'}`.  Proof: apply `gas_compare` to `ε v` and let `ε → 0`.
-/

namespace Schmid
open Finset Filter Topology

variable {S : Type*} [Fintype S] {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- Numerator of `⟨Y²⟩` for a neutral test. -/
noncomputable def gas2 (N : Submodule ℝ V) (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (j : (S → ℤ) →+ V) (f : S → ℤ → ℝ) (v : V) : ℝ :=
  ∑' q : S → ℤ, (∏ x, f x (q x)) * (boltz N B (j q) * (B v v - (B v (j q)) ^ 2))

/-- `ε^{-2}(1 - e^{-ε²x/2} cosh(ε y))`. -/
noncomputable def psi (x y ε : ℝ) : ℝ := (1 - Real.exp (-(ε ^ 2 * x) / 2) * Real.cosh (ε * y)) / ε ^ 2

lemma psi_split (x y ε : ℝ) : psi x y ε = (1 - Real.exp (-(ε ^ 2 * x) / 2)) / ε ^ 2
    - Real.exp (-(ε ^ 2 * x) / 2) * (2 * (Real.sinh (ε * y / 2) / ε) ^ 2) := by
  have h : Real.cosh (ε * y) = 1 + 2 * Real.sinh (ε * y / 2) ^ 2 := by
    have h1 := Real.cosh_two_mul (ε * y / 2)
    have h2 := Real.cosh_sq (ε * y / 2)
    rw [show 2 * (ε * y / 2) = ε * y by ring] at h1
    linarith
  rw [psi, h, div_pow]; ring

lemma psi_tendsto (x y : ℝ) : Tendsto (psi x y) (𝓝[≠] 0) (𝓝 ((x - y ^ 2) / 2)) := by
  have c0 : Tendsto (fun ε : ℝ => Real.exp (-(ε ^ 2 * x) / 2)) (𝓝[≠] 0) (𝓝 1) := by
    have : Continuous fun ε : ℝ => Real.exp (-(ε ^ 2 * x) / 2) := by fun_prop
    have := this.tendsto 0
    simp only [ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, zero_mul, neg_zero,
      zero_div, Real.exp_zero] at this
    exact this.mono_left nhdsWithin_le_nhds
  have c1 : Tendsto (fun ε : ℝ => Real.sinh (ε * y / 2) / ε) (𝓝[≠] 0) (𝓝 (y / 2)) := by
    have hd : HasDerivAt (fun ε : ℝ => Real.sinh (ε * y / 2)) (y / 2) 0 := by
      have h1 : HasDerivAt (fun ε : ℝ => ε * y / 2) (y / 2) 0 := by
        simpa using ((hasDerivAt_id (0:ℝ)).mul_const y).div_const 2
      have := h1.sinh
      simpa using this
    have := hd.tendsto_slope_zero
    refine this.congr fun ε => ?_
    simp [div_eq_inv_mul]
  have c2 : Tendsto (fun ε : ℝ => (1 - Real.exp (-(ε ^ 2 * x) / 2)) / ε ^ 2) (𝓝[≠] 0)
      (𝓝 (x / 2)) := by
    have hd : HasDerivAt (fun s : ℝ => Real.exp (-(s * x) / 2)) (-x / 2) 0 := by
      have h1 : HasDerivAt (fun s : ℝ => -(s * x) / 2) (-x / 2) 0 := by
        simpa using (((hasDerivAt_id (0:ℝ)).mul_const x).neg).div_const 2
      have := h1.exp
      simpa using this
    have h2 := hd.tendsto_slope_zero
    have sq0 : Tendsto (fun ε : ℝ => ε ^ 2) (𝓝[≠] 0) (𝓝[≠] 0) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · have : Continuous fun ε : ℝ => ε ^ 2 := by fun_prop
        have := this.tendsto 0
        rw [zero_pow two_ne_zero] at this
        exact this.mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with ε hε
        exact pow_ne_zero 2 hε
    have h3 := (h2.comp sq0).neg
    rw [show -(-x / 2) = x / 2 by ring] at h3
    refine h3.congr fun ε => ?_
    simp [div_eq_inv_mul]; ring
  have := c2.sub (c0.mul ((c1.pow 2).const_mul 2))
  rw [show x / 2 - 1 * (2 * (y / 2) ^ 2) = (x - y ^ 2) / 2 by ring] at this
  exact this.congr fun ε => (psi_split x y ε).symm

lemma psi_bound {x y Q ε : ℝ} (hx : 0 ≤ x) (hQ : 0 ≤ Q) (hy : y ^ 2 ≤ Q * x)
    (hε : ε ≠ 0) (hε1 : |ε| ≤ 1) :
    |Real.exp (-Q / 2) * psi x y ε| ≤ x / 2 + 2 * x * Real.exp x := by
  have e2 : 0 < ε ^ 2 := by positivity
  have hE0 : 0 < Real.exp (-(ε ^ 2 * x) / 2) := Real.exp_pos _
  have hE1 : Real.exp (-(ε ^ 2 * x) / 2) ≤ 1 := by
    rw [Real.exp_le_one_iff]; nlinarith [mul_nonneg e2.le hx]
  have a0 : 0 ≤ (1 - Real.exp (-(ε ^ 2 * x) / 2)) / ε ^ 2 := div_nonneg (by linarith) e2.le
  have a1 : (1 - Real.exp (-(ε ^ 2 * x) / 2)) / ε ^ 2 ≤ x / 2 := by
    rw [div_le_iff₀ e2]
    have := Real.add_one_le_exp (-(ε ^ 2 * x) / 2); linarith
  -- sinh bound
  have s1 : ∀ t : ℝ, |Real.sinh t| ≤ |t| * Real.exp |t| := by
    intro t
    have key : ∀ t : ℝ, 0 ≤ t → Real.sinh t ≤ t * Real.exp t := fun t ht => by
      have h1 := Real.add_one_le_exp (-(2 * t))
      have h2 : Real.exp (-t) = Real.exp t * Real.exp (-(2 * t)) := by
        rw [← Real.exp_add]; congr 1; ring
      rw [Real.sinh_eq, h2]
      nlinarith [Real.exp_pos t]
    rcases le_total 0 t with ht | ht
    · rw [abs_of_nonneg ht, abs_of_nonneg (Real.sinh_nonneg_iff.2 ht)]; exact key t ht
    · rw [abs_of_nonpos ht, abs_of_nonpos (Real.sinh_nonpos_iff.2 ht), ← Real.sinh_neg]
      exact key (-t) (by linarith)
  have b1 : (Real.sinh (ε * y / 2) / ε) ^ 2 ≤ y ^ 2 / 4 * Real.exp |y| := by
    have h1 := s1 (ε * y / 2)
    have h2 : |ε * y / 2| = |ε| * |y| / 2 := by rw [abs_div, abs_mul, abs_two]
    have h3 : |ε * y / 2| ≤ |y| / 2 := by
      rw [h2]; have := mul_le_mul_of_nonneg_right hε1 (abs_nonneg y); linarith
    have h4 : |Real.sinh (ε * y / 2) / ε| ≤ |y| / 2 * Real.exp (|y| / 2) := by
      rw [abs_div, div_le_iff₀ (abs_pos.2 hε)]
      calc |Real.sinh (ε * y / 2)| ≤ |ε * y / 2| * Real.exp |ε * y / 2| := h1
        _ ≤ |ε * y / 2| * Real.exp (|y| / 2) :=
            mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 h3) (abs_nonneg _)
        _ = _ := by rw [h2]; ring
    calc (Real.sinh (ε * y / 2) / ε) ^ 2 = |Real.sinh (ε * y / 2) / ε| ^ 2 := (sq_abs _).symm
      _ ≤ (|y| / 2 * Real.exp (|y| / 2)) ^ 2 := pow_le_pow_left₀ (abs_nonneg _) h4 2
      _ = y ^ 2 / 4 * Real.exp |y| := by
          rw [mul_pow, ← Real.exp_nat_mul, div_pow, sq_abs]; congr 2 <;> [norm_num; (push_cast; ring)]
  have b2 : |y| ≤ Q / 4 + x := by
    refine abs_le_of_sq_le_sq ?_ (by positivity)
    nlinarith [sq_nonneg (Q / 4 - x)]
  have b3 : Real.exp (-Q / 2) * (y ^ 2 / 4 * Real.exp |y|) ≤ x * Real.exp x := by
    have h1 : Real.exp (-Q / 2) * Real.exp |y| ≤ Real.exp (-(Q / 4)) * Real.exp x := by
      rw [← Real.exp_add, ← Real.exp_add, Real.exp_le_exp]; linarith
    have h2 : Q / 4 * Real.exp (-(Q / 4)) ≤ 1 := by
      have h3 := Real.add_one_le_exp (Q / 4)
      rw [Real.exp_neg, ← div_eq_mul_inv, div_le_one (Real.exp_pos _)]; linarith
    calc Real.exp (-Q / 2) * (y ^ 2 / 4 * Real.exp |y|)
        = y ^ 2 / 4 * (Real.exp (-Q / 2) * Real.exp |y|) := by ring
      _ ≤ (Q * x / 4) * (Real.exp (-(Q / 4)) * Real.exp x) :=
          mul_le_mul (by linarith) h1 (by positivity) (by positivity)
      _ = (Q / 4 * Real.exp (-(Q / 4))) * (x * Real.exp x) := by ring
      _ ≤ 1 * (x * Real.exp x) := mul_le_mul_of_nonneg_right h2 (by positivity)
      _ = _ := one_mul _
  have hQe : Real.exp (-Q / 2) ≤ 1 := by rw [Real.exp_le_one_iff]; linarith
  have hQ0 : 0 < Real.exp (-Q / 2) := Real.exp_pos _
  rw [psi_split, mul_sub]
  have t1 : Real.exp (-Q / 2) * ((1 - Real.exp (-(ε ^ 2 * x) / 2)) / ε ^ 2) ≤ x / 2 :=
    (mul_le_of_le_one_left a0 hQe).trans a1
  have t1' := mul_nonneg hQ0.le a0
  have t2 : Real.exp (-Q / 2) * (Real.exp (-(ε ^ 2 * x) / 2) *
      (2 * (Real.sinh (ε * y / 2) / ε) ^ 2)) ≤ 2 * x * Real.exp x := by
    calc _ ≤ Real.exp (-Q / 2) * (1 * (2 * (y ^ 2 / 4 * Real.exp |y|))) := by
          refine mul_le_mul_of_nonneg_left ?_ hQ0.le
          exact mul_le_mul hE1 (by linarith) (by positivity) zero_le_one
      _ = 2 * (Real.exp (-Q / 2) * (y ^ 2 / 4 * Real.exp |y|)) := by ring
      _ ≤ _ := by linarith
  have t2' : 0 ≤ Real.exp (-Q / 2) * (Real.exp (-(ε ^ 2 * x) / 2) *
      (2 * (Real.sinh (ε * y / 2) / ε) ^ 2)) := by positivity
  rw [abs_le]
  have : 0 ≤ 2 * x * Real.exp x := by positivity
  constructor <;> linarith

lemma cauchy_form {N : Submodule ℝ V} {B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ} (sB : ∀ u w, B u w = B w u)
    (hB : ∀ u ∈ N, 0 ≤ B u u) {u v : V} (hu : u ∈ N) (hv : v ∈ N) :
    (B v u) ^ 2 ≤ B u u * B v v := by
  have h : ∀ s : ℝ, 0 ≤ B v v * (s * s) + 2 * B v u * s + B u u := fun s => by
    have := hB (s • v + u) (N.add_mem (N.smul_mem _ hv) hu)
    simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul] at this
    rw [sB u v] at this; linarith
  have := discrim_le_zero h
  unfold discrim at this; nlinarith

/-- Expansion of the charge sum at `v → 0`. -/
theorem gas_expansion {N : Submodule ℝ V} {B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ} (sB : ∀ u w, B u w = B w u)
    (hB : ∀ u ∈ N, 0 ≤ B u u) (j : (S → ℤ) →+ V) {f : S → ℤ → ℝ}
    (ef : ∀ x m, f x (-m) = f x m) (sf : Summable fun q : S → ℤ => ∏ x, f x (q x))
    {v : V} (hv : v ∈ N) :
    Tendsto (fun ε : ℝ => (gas N B j f 0 - gas N B j f (ε • v)) / ε ^ 2) (𝓝[≠] 0)
      (𝓝 (gas2 N B j f v / 2)) := by
  classical
  let P : (S → ℤ) → ℝ := fun q => ∏ x, f x (q x)
  have Pn : ∀ q, P (-q) = P q := fun q => Finset.prod_congr rfl fun x _ => ef x _
  let T : ℝ → (S → ℤ) → ℝ := fun ε q => P q * (boltz N B (j q) * psi (B v v) (B v (j q)) ε)
  have eT : ∀ ε : ℝ, ε ≠ 0 → (gas N B j f 0 - gas N B j f (ε • v)) / ε ^ 2 = ∑' q, T ε q := by
    intro ε hε
    have s0 := (summable_gas hB j sf 0).of_norm
    have s1 := (summable_gas hB j sf (ε • v)).of_norm
    have s2 := (summable_gas hB j sf (-(ε • v))).of_norm
    have hrefl : gas N B j f (ε • v) = ∑' q, P q * boltz N B (j q + -(ε • v)) := by
      unfold gas
      rw [← (Equiv.neg (S → ℤ)).tsum_eq]
      refine tsum_congr fun q => ?_
      have := Pn q
      simp only [P] at this
      rw [Equiv.neg_apply, this, map_neg, ← boltz_neg]
      congr 2; abel
    have half : gas N B j f (ε • v) =
        ∑' q, (P q * boltz N B (j q + ε • v) + P q * boltz N B (j q + -(ε • v))) / 2 := by
      rw [tsum_div_const, s1.tsum_add s2, ← hrefl]
      change gas N B j f (ε • v) = (gas N B j f (ε • v) + gas N B j f (ε • v)) / 2
      ring
    rw [half]; unfold gas
    rw [← s0.tsum_sub ((s1.add s2).div_const 2), ← tsum_div_const]
    refine tsum_congr fun q => ?_
    by_cases hq : j q ∈ N
    · have m1 : j q + ε • v ∈ N := N.add_mem hq (N.smul_mem _ hv)
      have m2 : j q + -(ε • v) ∈ N := N.add_mem hq (N.neg_mem (N.smul_mem _ hv))
      have x1 : Real.exp (-(B (j q + ε • v) (j q + ε • v)) / 2) =
          Real.exp (-(B (j q) (j q)) / 2) * (Real.exp (-(ε ^ 2 * B v v) / 2) *
            Real.exp (-(ε * B v (j q)))) := by
        rw [← Real.exp_add, ← Real.exp_add]; congr 1
        simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul]
        rw [sB (j q) v]; ring
      have x2 : Real.exp (-(B (j q + -(ε • v)) (j q + -(ε • v))) / 2) =
          Real.exp (-(B (j q) (j q)) / 2) * (Real.exp (-(ε ^ 2 * B v v) / 2) *
            Real.exp (ε * B v (j q))) := by
        rw [← Real.exp_add, ← Real.exp_add]; congr 1
        simp only [map_add, map_neg, map_smul, LinearMap.add_apply, LinearMap.neg_apply,
          LinearMap.smul_apply, smul_eq_mul]
        rw [sB (j q) v]; ring
      have x0 : boltz N B (j q + 0) = Real.exp (-(B (j q) (j q)) / 2) := by
        rw [add_zero, boltz, ite_eq_left hq]
      have x0' : boltz N B (j q) = Real.exp (-(B (j q) (j q)) / 2) := by rw [boltz, ite_eq_left hq]
      simp only [T, P]
      rw [x0, x0', show boltz N B (j q + ε • v) = _ from ite_eq_left m1,
        show boltz N B (j q + -(ε • v)) = _ from ite_eq_left m2, x1, x2, psi, Real.cosh_eq]
      ring
    · have m1 : j q + ε • v ∉ N := fun h => hq (by
        simpa using N.sub_mem h (N.smul_mem ε hv))
      have m2 : j q + -(ε • v) ∉ N := fun h => hq (by
        simpa using N.add_mem h (N.smul_mem ε hv))
      simp only [T, P, boltz, add_zero, hq, m1, m2, ite_false]; ring
  have lim : Tendsto (fun ε => ∑' q, T ε q) (𝓝[≠] 0) (𝓝 (gas2 N B j f v / 2)) := by
    have e : gas2 N B j f v / 2 =
        ∑' q, P q * (boltz N B (j q) * ((B v v - (B v (j q)) ^ 2) / 2)) := by
      rw [gas2, ← tsum_div_const]; exact tsum_congr fun q => by simp only [P]; ring
    rw [e]
    refine tendsto_tsum_of_dominated_convergence
      (bound := fun q => |P q| * (B v v / 2 + 2 * B v v * Real.exp (B v v)))
      (sf.abs.mul_right _) (fun q => ?_) ?_
    · exact ((psi_tendsto _ _).const_mul _).const_mul _
    · have ev : ∀ᶠ ε : ℝ in 𝓝[≠] 0, ε ≠ 0 ∧ |ε| ≤ 1 := by
        refine (eventually_nhdsWithin_of_forall fun ε h => h).and ?_
        refine nhdsWithin_le_nhds ?_
        filter_upwards [Metric.ball_mem_nhds (0:ℝ) one_pos] with ε h
        rw [Metric.mem_ball, dist_zero_right, Real.norm_eq_abs] at h
        exact h.le
      filter_upwards [ev] with ε hε q
      simp only [T]
      rw [norm_mul, Real.norm_eq_abs, Real.norm_eq_abs]
      refine mul_le_mul_of_nonneg_left ?_ (abs_nonneg _)
      by_cases hq : j q ∈ N
      · rw [boltz, ite_eq_left hq]
        exact psi_bound (hB v hv) (hB _ hq) (cauchy_form sB hB hq hv) hε.1 hε.2
      · rw [boltz, ite_eq_right hq, zero_mul, abs_zero]
        have := hB v hv; positivity
  refine lim.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with ε hε
  exact (eT ε hε).symm

/-- **Second moments are monotone.**  Same hypotheses as `gas_compare`, neutral test. -/
theorem gas2_compare (N : Submodule ℝ V) (B B' : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (sB : ∀ u w, B u w = B w u) (sB' : ∀ u w, B' u w = B' w u)
    (hB : ∀ u ∈ N, 0 ≤ B u u) (hD : ∀ u ∈ N, B u u ≤ B' u u)
    (j : (S → ℤ) →+ V) (f h : S → ℤ → ℝ)
    (ef : ∀ x m, f x (-m) = f x m) (eh : ∀ x m, h x (-m) = h x m)
    (sf : Summable fun q : S → ℤ => ∏ x, f x (q x))
    (sh : Summable fun q : S → ℤ => ∏ x, h x (q x))
    (dom : ∀ x, Dominates (f x) (h x)) {v : V} (hv : v ∈ N) :
    gas2 N B j f v * gas N B' j h 0 ≤ gas N B j f 0 * gas2 N B' j h v := by
  have hB' : ∀ u ∈ N, 0 ≤ B' u u := fun u hu => (hB u hu).trans (hD u hu)
  have l1 := (gas_expansion sB hB j ef sf hv).mul_const (gas N B' j h 0)
  have l2 := (gas_expansion sB' hB' j eh sh hv).const_mul (gas N B j f 0)
  have := le_of_tendsto_of_tendsto' l1 l2 fun ε => by
    have c := gas_compare N B B' sB sB' hB hD j f h ef eh sf sh dom (ε • v)
    rw [div_mul_eq_mul_div, mul_div_assoc']
    refine div_le_div_of_nonneg_right ?_ (sq_nonneg ε)
    linarith
  linarith

end Schmid

