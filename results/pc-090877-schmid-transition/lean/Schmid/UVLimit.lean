import Schmid.ReflectionPositivity
import Schmid.CosCompare
import Schmid.Sanity
import Mathlib.Analysis.Normed.Group.Tannery
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Sinc
import Mathlib.Analysis.PSeries
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.MeasureTheory.Function.Floor

/-!
# The common ultraviolet limit of the mode model and of the time-lattice model

All variables live on one probability space with independent standard Gaussians `ξ (k,b)`.
With `σ_k² = 2/(L A(w_k))` the model with `K` modes has the path
`θ + ∑_{1≤k≤K} σ_k (ξ (k,false) cos w_k t + ξ (k,true) sin w_k t)`, `θ` uniform on a period; the
lattice model is a step function of the same form with `τ_k` in place of `σ_k` and a broad Gaussian
zero mode.

This file: the amplitudes and their uniform bounds `σ_k², τ_k² ≤ C/k²`, and the distances `dC K`
(mode models with `K` and more modes) and `dL m` (lattice with `2(m+1)` points against `m+1` modes),
both tending to `0`.  The expectations are compared in `UVConv.lean`.
-/

namespace Schmid.Lat

open MeasureTheory ProbabilityTheory Finset Real Junction Filter Topology

/-- Standing assumptions. -/
structure JP (α g M κ L : ℝ) : Prop where
  hα : 0 < α
  hg : 0 ≤ g
  hM : 0 < M
  hκ : 0 ≤ κ
  hL : 0 < L

variable {α g M κ L : ℝ}

/-- Standard deviation of the amplitudes `a_k, b_k`; it is `0` for `k = 0`. -/
noncomputable def sig (α M κ L : ℝ) (k : ℕ) : ℝ := √(2 / (L * A α M κ (freq L k)))

lemma sig_zero : sig α M κ L 0 = 0 := by simp [sig, A, freq]

lemma A_ge (h : JP α g M κ L) (w : ℝ) : M * w ^ 2 ≤ A α M κ w := by
  have := h.hα; have := h.hκ
  unfold A
  have : 0 ≤ α / (2 * π) * |w| / (1 + κ * |w|) := by positivity
  linarith

/-- `C = L/(8M)` : the variances are at most `C/k²`. -/
noncomputable def cst (M L : ℝ) : ℝ := L / (8 * M)

lemma cst_pos (h : JP α g M κ L) : 0 < cst M L := by
  have := h.hM; have := h.hL; unfold cst; positivity

lemma sig_sq_eq (h : JP α g M κ L) (k : ℕ) : sig α M κ L k ^ 2 = 2 / (L * A α M κ (freq L k)) := by
  have h1 := A_ge h (freq L k); have := h.hM; have := h.hL
  have : 0 ≤ A α M κ (freq L k) := le_trans (by positivity) h1
  exact sq_sqrt (by positivity)

lemma sig_sq_le (h : JP α g M κ L) (k : ℕ) : sig α M κ L k ^ 2 ≤ cst M L / k ^ 2 := by
  have hM := h.hM; have hL := h.hL
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · rw [sig_zero]; simp
  have hk' : (0:ℝ) < k := by exact_mod_cast hk
  rw [sig_sq_eq h]
  have h1 := A_ge h (freq L k)
  have h2 : 16 * M * k ^ 2 / L ≤ L * A α M κ (freq L k) := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left h1 hL.le)
    have : L * (M * freq L k ^ 2) = 4 * π ^ 2 * M * k ^ 2 / L := by unfold freq; field_simp; ring
    rw [this]
    have : (4:ℝ) ≤ π ^ 2 := by nlinarith [pi_gt_three]
    gcongr; linarith
  calc _ ≤ 2 / (16 * M * k ^ 2 / L) := div_le_div_of_nonneg_left (by norm_num) (by positivity) h2
    _ = _ := by unfold cst; field_simp; norm_num

/-! ### Lattice amplitudes -/

/-- Regulator of the zero mode. -/
noncomputable def eps (m : ℕ) : ℝ := 1 / ((m : ℝ) + 1)
lemma eps_pos (m : ℕ) : 0 < eps m := by unfold eps; positivity
lemma eps_lim : Tendsto eps atTop (𝓝 0) := tendsto_one_div_add_atTop_nhds_zero_nat

lemma lap_eq {n : ℕ} [NeZero n] (k : ℕ) :
    lap (n := n) (k : ZMod (2 * n)) = (2 * sin (π * k / (2 * n))) ^ 2 := by
  have := cs_int (N := 2 * n) k 1
  push_cast at this
  rw [lap, this, show (2 * π * k * 1 / (2 * n) : ℝ) = 2 * (π * k / (2 * n)) by ring, cos_two_mul]
  nlinarith [sin_sq_add_cos_sq (π * k / (2 * n))]

lemma what_eq {n : ℕ} [NeZero n] (k : ℕ) :
    what L (k : ZMod (2 * n)) = 2 * n / L * |2 * sin (π * k / (2 * n))| := by
  rw [what, lap_eq, sqrt_sq_eq_abs]

lemma tau_sq_le (h : JP α g M κ L) {n : ℕ} [NeZero n] {k : ℕ} (hk : 1 ≤ k) (hkn : k ≤ n) {ε : ℝ}
    (hε : 0 < ε) : tau n α M κ L ε k ^ 2 ≤ cst M L / k ^ 2 := by
  have hM := h.hM; have hL := h.hL
  have hk' : (0:ℝ) < k := by exact_mod_cast hk
  have hn : (0:ℝ) < n := hk'.trans_le (by exact_mod_cast hkn)
  have hkn' : (k:ℝ) ≤ n := by exact_mod_cast hkn
  rw [tau_sq h.hα.le hM.le h.hκ hL hε]
  have hw : 4 * k / L ≤ what L (k : ZMod (2 * n)) := by
    rw [what_eq]
    have j := mul_le_sin (x := π * k / (2 * n)) (by positivity) (by
      rw [div_le_div_iff₀ (by positivity) (by norm_num)]
      nlinarith [pi_pos, mul_le_mul_of_nonneg_left hkn' pi_pos.le])
    have e : 2 / π * (π * k / (2 * n)) = k / n := by have := pi_pos; field_simp
    rw [e] at j
    have h1 : 2 * (k / n) ≤ |2 * sin (π * k / (2 * n))| := le_trans (by linarith) (le_abs_self _)
    calc _ = 2 * n / L * (2 * (k / n) : ℝ) := by field_simp; ring
      _ ≤ _ := mul_le_mul_of_nonneg_left h1 (by positivity)
  have h1 : 16 * M * k ^ 2 / L ≤ L * sym α M κ L ε (k : ZMod (2 * n)) := by
    have a1 := A_ge h (what L (k : ZMod (2 * n)))
    have a2 : (4 * k / L) ^ 2 ≤ what L (k : ZMod (2 * n)) ^ 2 := by gcongr
    have a3 : M * (4 * k / L) ^ 2 ≤ sym α M κ L ε (k : ZMod (2 * n)) := by
      unfold sym; nlinarith
    calc _ = L * (M * (4 * k / L) ^ 2) := by field_simp; ring
      _ ≤ _ := mul_le_mul_of_nonneg_left a3 hL.le
  calc _ ≤ 2 / (16 * M * k ^ 2 / L) := by
        exact div_le_div₀ (by norm_num) (mult_le _ _) (by positivity) h1
    _ = _ := by unfold cst; field_simp; norm_num

lemma scale_lim (k : ℕ) : Tendsto (fun m : ℕ => π * k / (2 * ((m + 1 : ℕ) : ℝ))) atTop (𝓝 0) := by
  have := (tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).const_mul (π * k / 2)
  rw [mul_zero] at this
  refine this.congr fun m => ?_
  push_cast; field_simp

lemma what_lim (h : JP α g M κ L) (k : ℕ) :
    Tendsto (fun m : ℕ => what (n := m + 1) L (k : ZMod (2 * (m + 1)))) atTop (𝓝 |freq L k|) := by
  have h1 := (continuous_sinc.tendsto 0).comp (scale_lim k)
  rw [sinc_zero] at h1
  have h2 := (h1.const_mul (freq L k)).abs
  rw [mul_one] at h2
  have hL := h.hL
  refine h2.congr fun m => ?_
  rw [what_eq]
  have hm : (0:ℝ) < ((m + 1 : ℕ) : ℝ) := by positivity
  have e0 : (0:ℝ) ≤ 2 * ((m + 1 : ℕ) : ℝ) / L := by positivity
  rw [← abs_of_nonneg e0, ← abs_mul]
  congr 1
  simp only [Function.comp]
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp [freq]
  have hk' : (0:ℝ) < k := by exact_mod_cast hk
  have hx : π * k / (2 * ((m + 1 : ℕ) : ℝ)) ≠ 0 := by have := pi_pos; positivity
  rw [sinc_of_ne_zero hx, freq]
  have := pi_pos.ne'
  field_simp

lemma A_cont (hκ : 0 ≤ κ) : Continuous (A α M κ) := by
  unfold A
  refine Continuous.add (Continuous.div (by fun_prop) (by fun_prop) fun w => ?_) (by fun_prop)
  have := abs_nonneg w; positivity

lemma A_abs (w : ℝ) : A α M κ |w| = A α M κ w := by unfold A; rw [abs_abs, sq_abs]

lemma tau_lim (h : JP α g M κ L) {k : ℕ} (hk : 1 ≤ k) :
    Tendsto (fun m : ℕ => tau (m + 1) α M κ L (eps m) k) atTop (𝓝 (sig α M κ L k)) := by
  have hA := A_pos h.hα h.hM h.hκ (freq_pos h.hL hk).ne'
  have h1 : Tendsto (fun m : ℕ => sym (n := m + 1) α M κ L (eps m) (k : ZMod (2 * (m + 1)))) atTop
      (𝓝 (A α M κ (freq L k))) := by
    have := (((A_cont (α := α) (M := M) h.hκ).tendsto |freq L k|).comp (what_lim h k)).add eps_lim
    rw [add_zero, A_abs] at this
    exact this
  have h2 : Tendsto (fun m : ℕ => 2 / (L * sym (n := m + 1) α M κ L (eps m) (k : ZMod (2 * (m + 1)))))
      atTop (𝓝 (2 / (L * A α M κ (freq L k)))) :=
    tendsto_const_nhds.div (h1.const_mul L) (mul_pos h.hL hA).ne'
  refine ((continuous_sqrt.tendsto _).comp h2).congr' ?_
  filter_upwards [eventually_ge_atTop k] with m hm
  simp only [Function.comp, tau]
  rw [mult_mid hk (by omega)]

/-- Zero mode. -/
lemma tau_zero (h : JP α g M κ L) (m : ℕ) :
    tau (m + 1) α M κ L (eps m) 0 = √(((m : ℝ) + 1) / L) := by
  have h0 : lap (n := m + 1) ((0 : ℕ) : ZMod (2 * (m + 1))) = 0 := by rw [lap_eq]; simp
  have h1 : sym (n := m + 1) α M κ L (eps m) ((0 : ℕ) : ZMod (2 * (m + 1))) = eps m := by
    rw [sym, what, h0]; simp [A]
  have hL := h.hL.ne'
  rw [tau, h1]
  congr 1
  simp only [mult, eps]
  rw [ite_eq_left (Nat.succ_pos m)]
  simp only [ite_true, add_zero]
  field_simp

/-! ### Coefficients of the two processes -/

/-- `cos` or `sin`. -/
noncomputable def trig (b : Bool) (x : ℝ) : ℝ := if b then sin x else cos x
lemma trig_abs (b : Bool) (x : ℝ) : |trig b x| ≤ 1 := by
  unfold trig; split_ifs
  · exact abs_sin_le_one x
  · exact abs_cos_le_one x
lemma trig_meas (b : Bool) : Measurable (trig b) := by
  unfold trig; cases b <;> simp <;> fun_prop

/-- Mode model with `K` modes. -/
noncomputable def cC (α M κ L : ℝ) (K : ℕ) (t : ℝ) (p : ℕ × Bool) : ℝ :=
  if p.1 ≤ K then sig α M κ L p.1 * trig p.2 (freq L p.1 * t) else 0

/-- Last lattice time before `t`. -/
noncomputable def stp (L : ℝ) (n : ℕ) (t : ℝ) : ℝ := L / (2 * n) * (⌊t / (L / (2 * n))⌋₊ : ℝ)

/-- Lattice model with `2(m+1)` points, without its zero mode. -/
noncomputable def cL (α M κ L : ℝ) (m : ℕ) (t : ℝ) (p : ℕ × Bool) : ℝ :=
  if 1 ≤ p.1 ∧ p.1 ≤ m + 1 then
    tau (m + 1) α M κ L (eps m) p.1 * trig p.2 (freq L p.1 * stp L (m + 1) t) else 0

lemma cC_meas (K : ℕ) (p : ℕ × Bool) : Measurable fun t => cC α M κ L K t p := by
  unfold cC; split_ifs
  · exact ((trig_meas p.2).comp (measurable_const_mul _)).const_mul _
  · exact measurable_const

lemma stp_meas (n : ℕ) : Measurable (stp L n) := by
  unfold stp
  exact ((measurable_from_top (f := fun j : ℕ => (j : ℝ))).comp
    (Nat.measurable_floor.comp (measurable_id.div_const _))).const_mul _

lemma cL_meas (m : ℕ) (p : ℕ × Bool) : Measurable fun t => cL α M κ L m t p := by
  unfold cL; split_ifs
  · exact ((trig_meas p.2).comp ((stp_meas _).const_mul _)).const_mul _
  · exact measurable_const

lemma amp_le {r C : ℝ} {k : ℕ} (hC : 0 ≤ C) (h : r ^ 2 ≤ C / k ^ 2) : |r| ≤ √C := by
  refine abs_le_sqrt (h.trans ?_)
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simpa using hC
  · have : (1:ℝ) ≤ k := by exact_mod_cast hk
    exact div_le_self hC (by nlinarith)

lemma cC_bdd (h : JP α g M κ L) (K : ℕ) (t : ℝ) (p : ℕ × Bool) : |cC α M κ L K t p| ≤ √(cst M L) := by
  unfold cC; split_ifs
  · rw [abs_mul]
    calc _ ≤ √(cst M L) * 1 := mul_le_mul (amp_le (cst_pos h).le (sig_sq_le h _)) (trig_abs _ _)
          (abs_nonneg _) (sqrt_nonneg _)
      _ = _ := mul_one _
  · simp

lemma cL_bdd (h : JP α g M κ L) (m : ℕ) (t : ℝ) (p : ℕ × Bool) : |cL α M κ L m t p| ≤ √(cst M L) := by
  unfold cL; split_ifs with hp
  · rw [abs_mul]
    calc _ ≤ √(cst M L) * 1 := mul_le_mul (amp_le (cst_pos h).le
            (tau_sq_le h hp.1 hp.2 (eps_pos m))) (trig_abs _ _) (abs_nonneg _) (sqrt_nonneg _)
      _ = _ := mul_one _
  · simp

lemma pair_dist (r s x y : ℝ) :
    (r * trig false x - s * trig false y) ^ 2 + (r * trig true x - s * trig true y) ^ 2 ≤
      2 * (r - s) ^ 2 + 2 * s ^ 2 * min 4 ((x - y) ^ 2) := by
  simp only [trig, Bool.false_eq_true, ite_true, ite_false]
  have h1 : (cos x - cos y) ^ 2 + (sin x - sin y) ^ 2 ≤ min 4 ((x - y) ^ 2) := by
    have e : (cos x - cos y) ^ 2 + (sin x - sin y) ^ 2 = 2 - 2 * cos (x - y) := by
      rw [cos_sub]; nlinarith [sin_sq_add_cos_sq x, sin_sq_add_cos_sq y]
    rw [e]
    refine le_min ?_ ?_
    · linarith [neg_one_le_cos (x - y)]
    · linarith [one_sub_sq_div_two_le_cos (x := x - y)]
  have h2 : (r * cos x - s * cos y) ^ 2 + (r * sin x - s * sin y) ^ 2 ≤
      2 * (r - s) ^ 2 + 2 * s ^ 2 * ((cos x - cos y) ^ 2 + (sin x - sin y) ^ 2) := by
    have := sin_sq_add_cos_sq x
    nlinarith [sq_nonneg ((r - s) * cos x - s * (cos x - cos y)),
      sq_nonneg ((r - s) * sin x - s * (sin x - sin y))]
  nlinarith [mul_le_mul_of_nonneg_left h1 (by positivity : 0 ≤ 2 * s ^ 2)]

lemma summable_cst : Summable fun k : ℕ => 10 * (cst M L / (k : ℝ) ^ 2) := by
  have := (summable_one_div_nat_pow (p := 2)).2 one_lt_two
  refine (this.mul_left (10 * cst M L)).congr fun k => by ring

/-! ### Distance of the mode models -/

/-- Contribution of the mode `k` to the distance of the models with `K` and with more modes. -/
noncomputable def eC (α M κ L : ℝ) (K k : ℕ) : ℝ := if K < k then sig α M κ L k ^ 2 else 0
noncomputable def dC (α M κ L : ℝ) (K : ℕ) : ℝ := ∑' k, eC α M κ L K k + eps K

lemma eC_nonneg (K k : ℕ) : 0 ≤ eC α M κ L K k := by unfold eC; split_ifs <;> positivity
lemma eC_le (h : JP α g M κ L) (K k : ℕ) : ‖eC α M κ L K k‖ ≤ 10 * (cst M L / (k : ℝ) ^ 2) := by
  have h1 := sig_sq_le h k
  have h2 : 0 ≤ cst M L / (k : ℝ) ^ 2 := div_nonneg (cst_pos h).le (sq_nonneg _)
  rw [Real.norm_of_nonneg (eC_nonneg _ _)]; unfold eC; split_ifs <;> linarith

lemma dC_pos (K : ℕ) : 0 < dC α M κ L K :=
  add_pos_of_nonneg_of_pos (tsum_nonneg fun k => eC_nonneg K k) (eps_pos K)

lemma dC_lim (h : JP α g M κ L) : Tendsto (dC α M κ L) atTop (𝓝 0) := by
  have := tendsto_tsum_of_dominated_convergence (𝓕 := atTop) (f := fun K k => eC α M κ L K k)
    (g := fun _ => (0:ℝ)) (summable_cst (M := M) (L := L)) (fun k => ?_)
    (Eventually.of_forall fun K k => eC_le h K k)
  · rw [tsum_zero] at this
    have := this.add eps_lim
    rw [add_zero] at this
    exact this
  · refine tendsto_const_nhds.congr' ?_
    filter_upwards [eventually_ge_atTop k] with K hK
    simp [eC, not_lt.2 hK]

lemma cC_dist (h : JP α g M κ L) {K K' : ℕ} (hK : K ≤ K') (t : ℝ) :
    ∑ p ∈ modes K', (cC α M κ L K t p - cC α M κ L K' t p) ^ 2 ≤ dC α M κ L K := by
  have hs : Summable (eC α M κ L K) := Summable.of_norm_bounded summable_cst (eC_le h K)
  rw [sum_modes]
  calc _ ≤ ∑ k ∈ range (K' + 1), eC α M κ L K k := by
        refine sum_le_sum fun k hk => ?_
        have hk' : k ≤ K' := by have := mem_range.1 hk; omega
        simp only [cC, hk', ite_true, eC, trig, Bool.false_eq_true, ite_false]
        by_cases hkK : k ≤ K
        · simp [hkK, not_lt.2 hkK]
        · simp only [hkK, ite_false, not_le.1 hkK, ite_true]
          nlinarith [sin_sq_add_cos_sq (freq L k * t), sq_nonneg (sig α M κ L k)]
    _ ≤ ∑' k, eC α M κ L K k := hs.sum_le_tsum _ fun k _ => eC_nonneg K k
    _ ≤ _ := by unfold dC; linarith [eps_pos K]

/-! ### Distance of the lattice model and the mode model -/

noncomputable def eL (α M κ L : ℝ) (m k : ℕ) : ℝ :=
  if 1 ≤ k ∧ k ≤ m + 1 then 2 * (tau (m + 1) α M κ L (eps m) k - sig α M κ L k) ^ 2 +
    2 * sig α M κ L k ^ 2 * min 4 ((freq L k * (L / (2 * ((m + 1 : ℕ) : ℝ)))) ^ 2) else 0
noncomputable def dL (α M κ L : ℝ) (m : ℕ) : ℝ := ∑' k, eL α M κ L m k + eps m

lemma eL_nonneg (m k : ℕ) : 0 ≤ eL α M κ L m k := by
  unfold eL; split_ifs
  · have : (0:ℝ) ≤ min 4 ((freq L k * (L / (2 * ((m + 1 : ℕ) : ℝ)))) ^ 2) := le_min (by norm_num) (sq_nonneg _)
    positivity
  · exact le_rfl

lemma eL_le (h : JP α g M κ L) (m k : ℕ) : ‖eL α M κ L m k‖ ≤ 10 * (cst M L / (k : ℝ) ^ 2) := by
  have h1 := sig_sq_le h k
  have h2 : 0 ≤ cst M L / (k : ℝ) ^ 2 := div_nonneg (cst_pos h).le (sq_nonneg _)
  rw [Real.norm_of_nonneg (eL_nonneg _ _)]; unfold eL; split_ifs with hk
  · have h3 := tau_sq_le h hk.1 hk.2 (eps_pos m)
    have a : 0 ≤ tau (m + 1) α M κ L (eps m) k := sqrt_nonneg _
    have b : 0 ≤ sig α M κ L k := sqrt_nonneg _
    have c : min 4 ((freq L k * (L / (2 * ((m + 1 : ℕ) : ℝ)))) ^ 2) ≤ 4 := min_le_left _ _
    have d : 2 * sig α M κ L k ^ 2 * min 4 ((freq L k * (L / (2 * ((m + 1 : ℕ) : ℝ)))) ^ 2) ≤
      2 * sig α M κ L k ^ 2 * 4 := mul_le_mul_of_nonneg_left c (by positivity)
    have e : (tau (m + 1) α M κ L (eps m) k - sig α M κ L k) ^ 2 ≤ cst M L / (k : ℝ) ^ 2 := by
      rcases le_total (tau (m + 1) α M κ L (eps m) k) (sig α M κ L k) with hh | hh
      · nlinarith
      · nlinarith
    linarith
  · positivity

lemma dL_pos (m : ℕ) : 0 < dL α M κ L m :=
  add_pos_of_nonneg_of_pos (tsum_nonneg fun k => eL_nonneg m k) (eps_pos m)

lemma dL_lim (h : JP α g M κ L) : Tendsto (dL α M κ L) atTop (𝓝 0) := by
  have := tendsto_tsum_of_dominated_convergence (𝓕 := atTop) (f := fun m k => eL α M κ L m k)
    (g := fun _ => (0:ℝ)) (summable_cst (M := M) (L := L)) (fun k => ?_)
    (Eventually.of_forall fun K k => eL_le h K k)
  · rw [tsum_zero] at this
    have := this.add eps_lim
    rw [add_zero] at this
    exact this
  · rcases Nat.eq_zero_or_pos k with rfl | hk
    · refine tendsto_const_nhds.congr fun m => ?_
      simp [eL]
    · have t1 := ((tau_lim h hk).sub_const (sig α M κ L k)).pow 2
      have t2 : Tendsto (fun m : ℕ => (freq L k * (L / (2 * ((m + 1 : ℕ) : ℝ)))) ^ 2) atTop (𝓝 0) := by
        have := ((tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).const_mul (freq L k * L / 2)).pow 2
        rw [mul_zero, zero_pow two_ne_zero] at this
        refine this.congr fun m => ?_
        push_cast; congr 1; field_simp
      have t3 := (tendsto_const_nhds (x := (4:ℝ))).min t2
      have t4 := (t1.const_mul 2).add (t3.const_mul (2 * sig α M κ L k ^ 2))
      rw [sub_self, zero_pow two_ne_zero, mul_zero, min_eq_right (by norm_num : (0:ℝ) ≤ 4), mul_zero,
        add_zero] at t4
      refine t4.congr' ?_
      filter_upwards [eventually_ge_atTop k] with m hm
      rw [eL, ite_eq_left ⟨hk, by omega⟩]

lemma stp_dist (hL : 0 < L) {n : ℕ} (hn : 0 < n) {t : ℝ} (ht : 0 ≤ t) :
    (stp L n t - t) ^ 2 ≤ (L / (2 * n)) ^ 2 := by
  have hn' : (0:ℝ) < n := by exact_mod_cast hn
  have ha : 0 < L / (2 * n) := by positivity
  unfold stp
  set a := L / (2 * n : ℝ)
  have h1 := Nat.floor_le (div_nonneg ht ha.le)
  have h2 := (Nat.lt_floor_add_one (t / a)).le
  rw [le_div_iff₀ ha] at h1
  rw [div_le_iff₀ ha] at h2
  exact sq_le_sq' (by nlinarith) (by nlinarith)

lemma cL_dist (h : JP α g M κ L) (m : ℕ) {t : ℝ} (ht : t ∈ Set.Icc 0 L) :
    ∑ p ∈ modes (m + 1), (cL α M κ L m t p - cC α M κ L (m + 1) t p) ^ 2 ≤ dL α M κ L m := by
  have hs : Summable (eL α M κ L m) := Summable.of_norm_bounded summable_cst (eL_le h m)
  rw [sum_modes]
  calc _ ≤ ∑ k ∈ range (m + 1 + 1), eL α M κ L m k := by
        refine sum_le_sum fun k hk => ?_
        have hk' : k ≤ m + 1 := by have := mem_range.1 hk; omega
        rcases Nat.eq_zero_or_pos k with rfl | hk0
        · simp [cC, cL, eL, sig_zero]
        have hk1 : 1 ≤ k ∧ k ≤ m + 1 := ⟨hk0, hk'⟩
        simp only [cC, cL, eL, hk1, hk', and_self, ite_true]
        refine (pair_dist _ _ _ _).trans ?_
        have a1 : (freq L k * stp L (m + 1) t - freq L k * t) ^ 2 ≤
            (freq L k * (L / (2 * ((m + 1 : ℕ) : ℝ)))) ^ 2 := by
          rw [← mul_sub, mul_pow, mul_pow]
          exact mul_le_mul_of_nonneg_left (stp_dist h.hL (Nat.succ_pos m) ht.1) (sq_nonneg _)
        have a2 := min_le_min_left (4:ℝ) a1
        have := mul_le_mul_of_nonneg_left a2 (by positivity : 0 ≤ 2 * sig α M κ L k ^ 2)
        linarith
    _ ≤ ∑' k, eL α M κ L m k := hs.sum_le_tsum _ fun k _ => eL_nonneg m k
    _ ≤ _ := by unfold dL; linarith [eps_pos m]

end Schmid.Lat
