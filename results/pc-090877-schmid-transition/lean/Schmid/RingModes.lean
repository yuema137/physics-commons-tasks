import Schmid.RingMoments
import Schmid.Continuity

/-!
# The modes of the reference ring

The characters are eigenvectors of the ring covariance; the masses of the density `e^{2πikx}` are
`κ_k e_k`; the limit of the eigenvalues; second moments of the modes (proof of Theorem 6.3, right side).
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

/-- `Ĉ_N(k)`. -/
noncomputable def Ch (N : ℕ) (k : ℤ) : ℝ := ringChat N k.natAbs

/-- The mode `U_k(u) = ∑ u_i e^{2πiki/N}`. -/
noncomputable def Um (N : ℕ) [NeZero N] (k : ℤ) (u : ZMod N → ℝ) : ℂ := ∑ i, (u i : ℂ) * e1 k ((i.val : ℝ) / N)

/-- `κ_k`: the mass of `e^{2πikx}` in the cell `0`. -/
noncomputable def kap (N : ℕ) (k : ℤ) : ℂ := (e1 k (1 / N) - 1) / (2 * Real.pi * Complex.I * k)

/-- Masses of the density `e^{2πikx}`. -/
noncomputable def wv (N : ℕ) (k : ℤ) (i : ZMod N) : ℂ := kap N k * e1 k ((i.val : ℝ) / N)

lemma e1_ee (N : ℕ) (k : ℤ) (n : ℕ) : e1 k ((n : ℝ) / N) = ee N (k * n) := by
  unfold e1 ee; congr 1; push_cast; ring

section
variable {N : ℕ} [NeZero N]

lemma e1_shift (k : ℤ) (i j : ZMod N) :
    e1 k (((i + j).val : ℝ) / N) = e1 k ((i.val : ℝ) / N) * e1 k ((j.val : ℝ) / N) := by
  have hM : 0 < N := NeZero.pos N
  rw [e1_ee, e1_ee, e1_ee, ← ee_add]
  have h : ((((i + j).val : ℤ) - (i.val + j.val) : ℤ) : ZMod N) = 0 := by push_cast; simp
  obtain ⟨z, hz⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd _ N).1 h
  rw [show k * ((i + j).val : ℤ) = (k * i.val + k * j.val) + N * (k * z) by linear_combination k * hz,
    ee_add _ _ (N * (k * z)), (ee_eq_one hM _).2 (Dvd.intro _ rfl), mul_one]

lemma ringC_neg (r : ZMod N) : ringC N (-r).val = ringC N r.val := by
  have h1 := ringK_eq N 0 r
  have h2 := ringK_eq N r 0
  rw [zero_sub] at h1; rw [sub_zero] at h2
  rw [← h1, ← h2]
  unfold ringK LamP
  by_cases h : r = 0
  · rw [ite_eq_left h, ite_eq_left h.symm]
  · rw [ite_eq_right h, ite_eq_right (Ne.symm h), show Real.pi * (((0:ZMod N).val : ℝ) - r.val) / N =
      -(Real.pi * ((r.val : ℝ) - (0:ZMod N).val) / N) by ring, Real.sin_neg, mul_neg, Real.log_neg_eq_log]

lemma Ch_sum (k : ℤ) : ∑ r : ZMod N, (ringC N r.val : ℂ) * e1 k ((r.val : ℝ) / N) = (Ch N k : ℂ) := by
  have c1 : ∀ r : ZMod N, e1 k (((-r).val : ℝ) / N) = (starRingEnd ℂ) (e1 k ((r.val : ℝ) / N)) := fun r => by
    have h := e1_shift k (-r) r
    rw [neg_add_cancel, ZMod.val_zero, Nat.cast_zero, zero_div, show e1 k 0 = 1 by simp [e1]] at h
    have h2 : (starRingEnd ℂ) (e1 k ((r.val : ℝ) / N)) * e1 k ((r.val : ℝ) / N) = 1 := by
      rw [mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq, norm_e1]; norm_num
    have nz : e1 k ((r.val : ℝ) / N) ≠ 0 := Complex.exp_ne_zero _
    exact mul_right_cancel₀ nz (h.symm.trans h2.symm)
  obtain ⟨T, hT⟩ : ∃ T, T = ∑ r : ZMod N, (ringC N r.val : ℂ) * e1 k ((r.val : ℝ) / N) := ⟨_, rfl⟩
  have h1 : (starRingEnd ℂ) T = T := by
    conv_rhs => rw [hT, ← Equiv.sum_comp (Equiv.neg (ZMod N))]
    rw [hT, map_sum]
    refine Finset.sum_congr rfl fun r _ => ?_
    rw [Equiv.neg_apply, ringC_neg, c1, map_mul, Complex.conj_ofReal]
  rw [← hT, ← Complex.conj_eq_iff_re.1 h1, hT, Complex.re_sum]
  congr 1
  unfold Ch ringChat
  rw [← sum_zmod N fun r => ringC N r * Real.cos (2 * Real.pi * (k.natAbs : ℕ) / N * r)]
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [Complex.re_ofReal_mul, e1, Complex.exp_ofReal_mul_I_re]
  congr 1
  have hk := Int.natAbs_eq k
  generalize k.natAbs = m at hk ⊢
  rcases hk with h | h
  · subst h; congr 1; push_cast; ring
  · subst h; rw [← Real.cos_neg]; congr 1; push_cast; ring

lemma eigen (k : ℤ) (j : ZMod N) :
    ∑ i : ZMod N, e1 k ((i.val : ℝ) / N) * (ringK N i j : ℂ) = (Ch N k : ℂ) * e1 k ((j.val : ℝ) / N) := by
  rw [← Equiv.sum_comp (Equiv.addRight j), ← Ch_sum, Finset.sum_mul]
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [Equiv.coe_addRight, e1_shift, ringK_eq, add_sub_cancel_right]; ring

lemma sum_e1 {k : ℤ} (hk : ¬ (N:ℤ) ∣ k) : ∑ i : ZMod N, e1 k ((i.val : ℝ) / N) = 0 := by
  have hM : 0 < N := NeZero.pos N
  have hz : e1 k (((1 : ZMod N).val : ℝ) / N) ≠ 1 := by
    rw [e1_ee, Ne, ee_eq_one hM]
    intro ⟨z, hz⟩
    apply hk
    rcases eq_or_ne N 1 with h | h
    · subst h; exact one_dvd _
    · have : Fact (1 < N) := ⟨by omega⟩
      rw [ZMod.val_one] at hz; exact ⟨z, by simpa using hz⟩
  have h : (∑ i : ZMod N, e1 k ((i.val : ℝ) / N)) * e1 k (((1 : ZMod N).val : ℝ) / N) = ∑ i : ZMod N, e1 k ((i.val : ℝ) / N) := by
    conv_rhs => rw [← Equiv.sum_comp (Equiv.addRight (1 : ZMod N))]
    rw [Finset.sum_mul]; exact Finset.sum_congr rfl fun i _ => (e1_shift k i 1).symm
  have h2 : (∑ i : ZMod N, e1 k ((i.val : ℝ) / N)) * (e1 k (((1 : ZMod N).val : ℝ) / N) - 1) = 0 := by
    rw [mul_sub, h]; ring
  exact (mul_eq_zero.1 h2).resolve_right (sub_ne_zero.2 hz)

lemma sum_wv {k : ℤ} (hk : ¬ (N:ℤ) ∣ k) : ∑ i : ZMod N, wv N k i = 0 := by
  unfold wv; rw [← Finset.mul_sum, sum_e1 hk, mul_zero]

/-- The covariance `2d C_N` of the reference ring. -/
noncomputable abbrev rB (N : ℕ) [NeZero N] (d : ℝ) : (ZMod N → ℝ) →ₗ[ℝ] (ZMod N → ℝ) →ₗ[ℝ] ℝ := ringB N d fun _ _ => 0

lemma rB_nonneg {d : ℝ} (hd : 0 ≤ d) : ∀ u ∈ neut (ZMod N), 0 ≤ rB N d u u := fun u hu =>
  ringB_nonneg N hd _ 0 smooth_zero.1 smooth_zero.2 u hu

lemma rB_symm (d : ℝ) : ∀ u w, rB N d u w = rB N d w u := ringB_symm N d _

/-- Complex linear extension in the first argument. -/
noncomputable def BC (B : (ZMod N → ℝ) →ₗ[ℝ] (ZMod N → ℝ) →ₗ[ℝ] ℝ) (w : ZMod N → ℂ) (u : ZMod N → ℝ) : ℂ :=
  (B (fun i => (w i).re) u : ℂ) + (B (fun i => (w i).im) u : ℂ) * Complex.I

lemma BC_eigen (d : ℝ) (k : ℤ) (z : ℂ) (u : ZMod N → ℝ) :
    BC (rB N d) (fun i => z * e1 k ((i.val : ℝ) / N)) u = 2 * d * Ch N k * z * Um N k u := by
  have h : ∀ w : ZMod N → ℂ, BC (rB N d) w u = ∑ j, (u j : ℂ) * (2 * d * ∑ i, w i * (ringK N i j : ℂ)) := fun w => by
    unfold BC rB ringB
    rw [bil_apply, bil_apply, Finset.sum_comm, Finset.sum_comm (f := fun i j => (w i).im * u j * _), Complex.ofReal_sum, Complex.ofReal_sum,
      Finset.sum_mul, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Complex.ofReal_sum, Complex.ofReal_sum, Finset.sum_mul, ← Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    conv_rhs => rw [← Complex.re_add_im (w i)]
    push_cast; ring
  rw [h]
  simp only [mul_assoc, ← Finset.mul_sum, eigen]
  unfold Um
  rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => by ring

end

lemma e1_deriv (k : ℤ) (x : ℝ) : HasDerivAt (e1 k) (2 * Real.pi * Complex.I * k * e1 k x) x := by
  have h : HasDerivAt (fun x : ℝ => ((2 * Real.pi * ((k:ℝ) * x) : ℝ) : ℂ) * Complex.I)
      (((2 * Real.pi * k : ℝ) : ℂ) * Complex.I) x := by
    have h1 : HasDerivAt (fun x : ℝ => 2 * Real.pi * ((k:ℝ) * x)) (2 * Real.pi * k) x := by
      have := ((hasDerivAt_id x).const_mul (k:ℝ)).const_mul (2 * Real.pi)
      exact this.congr_deriv (by simp)
    exact h1.ofReal_comp.mul_const _
  refine h.cexp.congr_deriv ?_
  rw [e1]; push_cast; ring

lemma e1_zero' (k : ℤ) : e1 k 0 = 1 := by simp [e1]

lemma kap_tendsto {k : ℤ} (hk : k ≠ 0) : Tendsto (fun n : ℕ => ((n + 1 : ℕ) : ℂ) * kap (n + 1) k) atTop (𝓝 1) := by
  have h := (e1_deriv k 0).tendsto_slope_zero
  rw [e1_zero'] at h
  have t : Tendsto (fun n : ℕ => (1:ℝ) / ((n + 1 : ℕ) : ℝ)) atTop (𝓝[≠] 0) := by
    refine tendsto_nhdsWithin_iff.2 ⟨?_, Filter.Eventually.of_forall fun n => ?_⟩
    · simpa using tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)
    · have : ((n + 1 : ℕ) : ℝ) ≠ 0 := by positivity
      exact one_div_ne_zero this
  have hz : (2 * Real.pi * Complex.I * k : ℂ) ≠ 0 := by
    have := Real.pi_pos.ne'; simp [this, hk]
  have h2 := (h.comp t).div_const (2 * Real.pi * Complex.I * k : ℂ)
  rw [mul_one, div_self hz] at h2
  refine h2.congr fun n => ?_
  have : ((n + 1 : ℕ) : ℝ) ≠ 0 := by positivity
  unfold kap
  simp only [Function.comp, zero_add, one_div, inv_inv, Complex.real_smul]
  rw [mul_div_assoc]; push_cast; rfl

lemma Ch_tendsto {k : ℤ} (hk : k ≠ 0) : Tendsto (fun n : ℕ => Ch (n + 1) k / ((n + 1 : ℕ) : ℝ)) atTop (𝓝 (1 / (2 * |(k:ℝ)|))) := by
  have hk' : (0:ℝ) < k.natAbs := by exact_mod_cast Int.natAbs_pos.2 hk
  have e : |(k:ℝ)| = k.natAbs := by rw [Nat.cast_natAbs]; push_cast; rfl
  rw [e, tendsto_iff_dist_tendsto_zero]
  have t : Tendsto (fun n : ℕ => 3 * ((1:ℝ) / ((n + 1 : ℕ) : ℝ))) atTop (𝓝 0) := by
    simpa using (tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).const_mul 3
  refine squeeze_zero' (Filter.Eventually.of_forall fun _ => dist_nonneg) ?_ t
  filter_upwards [eventually_ge_atTop (2 * k.natAbs)] with n hn
  have h := ringC_hat_near (N := n + 1) (Int.natAbs_pos.2 hk) (by omega)
  have hn' : (0:ℝ) < ((n + 1 : ℕ) : ℝ) := by positivity
  rw [Real.dist_eq, show Ch (n + 1) k / ((n + 1 : ℕ) : ℝ) - 1 / (2 * (k.natAbs : ℝ)) =
    (ringChat (n + 1) k.natAbs - 1 / (2 * ((k.natAbs : ℝ) / ((n + 1 : ℕ) : ℝ)))) * (1 / ((n + 1 : ℕ) : ℝ)) by
      unfold Ch; field_simp, abs_mul, abs_of_pos (by positivity : 0 < 1 / ((n + 1 : ℕ) : ℝ))]
  exact mul_le_mul_of_nonneg_right h (by positivity)

/-- `2d Ĉ_N(k) κ_k → d/|k|`. -/
noncomputable def gk (N : ℕ) (d : ℝ) (k : ℤ) : ℂ := 2 * d * Ch N k * kap N k

lemma gk_tendsto (d : ℝ) {k : ℤ} (hk : k ≠ 0) :
    Tendsto (fun n : ℕ => gk (n + 1) d k) atTop (𝓝 ((d / |(k:ℝ)| : ℝ) : ℂ)) := by
  have h1 := (Complex.continuous_ofReal.tendsto _).comp (Ch_tendsto hk)
  have h2 := ((h1.mul (kap_tendsto hk)).const_mul (2 * d : ℂ))
  have e : ((d / |(k:ℝ)| : ℝ) : ℂ) = 2 * d * (((1 / (2 * |(k:ℝ)|) : ℝ) : ℂ) * 1) := by
    push_cast; ring
  rw [e]
  refine h2.congr fun n => ?_
  have : ((n + 1 : ℕ) : ℂ) ≠ 0 := by exact_mod_cast Nat.succ_ne_zero n
  unfold gk; simp only [Function.comp]
  push_cast at this ⊢; field_simp

section
variable {N : ℕ} [NeZero N]

/-- `X(e_k)`, the mode of the path. -/
noncomputable def modeX (N : ℕ) [NeZero N] (k : ℤ) (x : ZMod N → ℝ) : ℂ := ∑ i, wv N k i * x i

lemma modeX_split (k : ℤ) (x : ZMod N → ℝ) : modeX N k x =
    ((∑ i, (wv N k i).re * x i : ℝ) : ℂ) + ((∑ i, (wv N k i).im * x i : ℝ) : ℂ) * Complex.I := by
  unfold modeX
  rw [Complex.ofReal_sum, Complex.ofReal_sum, Finset.sum_mul, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  conv_lhs => rw [← Complex.re_add_im (wv N k i)]
  push_cast; ring

lemma sum_re_im {w : ZMod N → ℂ} (h : ∑ i, w i = 0) : ∑ i, (w i).re = 0 ∧ ∑ i, (w i).im = 0 := by
  constructor
  · rw [← Complex.re_sum, h]; rfl
  · rw [← Complex.im_sum, h]; rfl

/-- The charge sum `∑_q ω(q+v) U_k U_l`. -/
noncomputable def UU (N : ℕ) [NeZero N] (d a : ℝ) (v : ZMod N → ℝ) (k l : ℤ) (q : ZMod N → ℤ) : ℂ :=
  (wgt (rB N d) a v q : ℂ) * (Um N k (push id q + v) * Um N l (push id q + v))

/-- **Second moments of the modes**: the contact term vanishes if `N ∤ k + l`. -/
theorem modes_moment {d : ℝ} (hd : 0 ≤ d) {a : ℝ} (ha : 0 < a) {μ : Measure (ZMod N → ℝ)}
    (h : IsPath (rB N d) a μ) (v : ZMod N → ℝ) {n : ℤ} (hv : ∑ i, v i = n) {k l : ℤ}
    (hk : ¬ (N:ℤ) ∣ k) (hl : ¬ (N:ℤ) ∣ l) (hkl : ¬ (N:ℤ) ∣ k + l) :
    Integrable (fun x => expo 0 v x * (modeX N k x * modeX N l x)) μ ∧
    (Summable fun q => gk N d k * gk N d l * UU N d a v k l q) ∧
    ∫ x, expo 0 v x * (modeX N k x * modeX N l x) ∂μ =
      -((∑' q, gk N d k * gk N d l * UU N d a v k l q) / (gas (neut _) (rB N d) (push id) (fun _ => villain a) 0 : ℝ)) := by
  obtain ⟨k1, k2⟩ := sum_re_im (sum_wv hk)
  obtain ⟨l1, l2⟩ := sum_re_im (sum_wv hl)
  have hB := rB_nonneg (N := N) hd
  have sB := rB_symm (N := N) d
  obtain ⟨i1, s1, e1⟩ := second_moment sB hB ha h v hv k1 l1
  obtain ⟨i2, s2, e2⟩ := second_moment sB hB ha h v hv k1 l2
  obtain ⟨i3, s3, e3⟩ := second_moment sB hB ha h v hv k2 l1
  obtain ⟨i4, s4, e4⟩ := second_moment sB hB ha h v hv k2 l2
  have ex : ∀ x, expo 0 v x * (modeX N k x * modeX N l x) =
      expo 0 v x * (((∑ i, (wv N k i).re * x i) * (∑ i, (wv N l i).re * x i) : ℝ) : ℂ)
      + expo 0 v x * (((∑ i, (wv N k i).re * x i) * (∑ i, (wv N l i).im * x i) : ℝ) : ℂ) * Complex.I
      + expo 0 v x * (((∑ i, (wv N k i).im * x i) * (∑ i, (wv N l i).re * x i) : ℝ) : ℂ) * Complex.I
      - expo 0 v x * (((∑ i, (wv N k i).im * x i) * (∑ i, (wv N l i).im * x i) : ℝ) : ℂ) := fun x => by
    rw [modeX_split, modeX_split, Complex.ofReal_mul, Complex.ofReal_mul, Complex.ofReal_mul, Complex.ofReal_mul]
    linear_combination expo 0 v x * ((∑ i, (wv N k i).im * x i : ℝ) : ℂ) * ((∑ i, (wv N l i).im * x i : ℝ) : ℂ) * Complex.I_sq
  have bk : ∀ (k : ℤ) u, BC (rB N d) (wv N k) u = gk N d k * Um N k u := fun k u => BC_eigen d k (kap N k) u
  have eq : ∀ q, gk N d k * gk N d l * UU N d a v k l q =
      ((wgt (rB N d) a v q * (rB N d (fun i => (wv N k i).re) (push id q + v) * rB N d (fun i => (wv N l i).re) (push id q + v)) : ℝ) : ℂ)
      + ((wgt (rB N d) a v q * (rB N d (fun i => (wv N k i).re) (push id q + v) * rB N d (fun i => (wv N l i).im) (push id q + v)) : ℝ) : ℂ) * Complex.I
      + ((wgt (rB N d) a v q * (rB N d (fun i => (wv N k i).im) (push id q + v) * rB N d (fun i => (wv N l i).re) (push id q + v)) : ℝ) : ℂ) * Complex.I
      - ((wgt (rB N d) a v q * (rB N d (fun i => (wv N k i).im) (push id q + v) * rB N d (fun i => (wv N l i).im) (push id q + v)) : ℝ) : ℂ) := fun q => by
    have h1 := bk k (push id q + v)
    have h2 := bk l (push id q + v)
    unfold BC at h1 h2
    unfold UU
    rw [show gk N d k * gk N d l * ((wgt (rB N d) a v q : ℂ) * (Um N k (push id q + v) * Um N l (push id q + v))) =
      (wgt (rB N d) a v q : ℂ) * ((gk N d k * Um N k (push id q + v)) * (gk N d l * Um N l (push id q + v))) by ring, ← h1, ← h2]
    push_cast
    linear_combination (wgt (rB N d) a v q : ℂ) * (rB N d (fun i => (wv N k i).im) (push id q + v) : ℂ) *
      (rB N d (fun i => (wv N l i).im) (push id q + v) : ℂ) * Complex.I_sq
  have c : (rB N d (fun i => (wv N k i).re) (fun i => (wv N l i).re) : ℂ)
      + (rB N d (fun i => (wv N k i).re) (fun i => (wv N l i).im) : ℂ) * Complex.I
      + (rB N d (fun i => (wv N k i).im) (fun i => (wv N l i).re) : ℂ) * Complex.I
      - (rB N d (fun i => (wv N k i).im) (fun i => (wv N l i).im) : ℂ) = 0 := by
    have h1 := bk k (fun i => (wv N l i).re)
    have h2 := bk k (fun i => (wv N l i).im)
    have h3 : Um N k (fun i => (wv N l i).re) + Um N k (fun i => (wv N l i).im) * Complex.I = 0 := by
      unfold Um
      rw [Finset.sum_mul, ← Finset.sum_add_distrib]
      have : ∀ i : ZMod N, ((wv N l i).re : ℂ) * Kernel.e1 k ((i.val : ℝ) / N) + ((wv N l i).im : ℂ) * Kernel.e1 k ((i.val : ℝ) / N) * Complex.I =
          kap N l * Kernel.e1 (k + l) ((i.val : ℝ) / N) := fun i => by
        rw [e1_add]
        have := Complex.re_add_im (wv N l i)
        rw [show kap N l * (Kernel.e1 k ((i.val : ℝ) / N) * Kernel.e1 l ((i.val : ℝ) / N)) = Kernel.e1 k ((i.val : ℝ) / N) * wv N l i by unfold wv; ring]
        linear_combination (Kernel.e1 k ((i.val : ℝ) / N)) * this
      simp only [this]
      rw [← Finset.mul_sum, sum_e1 hkl, mul_zero]
    unfold BC at h1 h2
    linear_combination h1 + Complex.I * h2 + gk N d k * h3 - (rB N d (fun i => (wv N k i).im) (fun i => (wv N l i).im) : ℂ) * Complex.I_sq
  have t1 := (Complex.hasSum_ofReal.2 s1.hasSum)
  have t2 := (Complex.hasSum_ofReal.2 s2.hasSum).mul_right Complex.I
  have t3 := (Complex.hasSum_ofReal.2 s3.hasSum).mul_right Complex.I
  have t4 := (Complex.hasSum_ofReal.2 s4.hasSum)
  have t := ((t1.add t2).add t3).sub t4
  have t' := t.congr_fun eq
  have j2 := i2.mul_const Complex.I
  have j3 := i3.mul_const Complex.I
  refine ⟨(((i1.add j2).add j3).sub i4).congr (Filter.Eventually.of_forall fun x => (ex x).symm), t'.summable, ?_⟩
  simp only [ex]
  have j12 : Integrable (fun x => expo 0 v x * (((∑ i, (wv N k i).re * x i) * (∑ i, (wv N l i).re * x i) : ℝ) : ℂ)
      + expo 0 v x * (((∑ i, (wv N k i).re * x i) * (∑ i, (wv N l i).im * x i) : ℝ) : ℂ) * Complex.I) μ := i1.add j2
  have j123 : Integrable (fun x => expo 0 v x * (((∑ i, (wv N k i).re * x i) * (∑ i, (wv N l i).re * x i) : ℝ) : ℂ)
      + expo 0 v x * (((∑ i, (wv N k i).re * x i) * (∑ i, (wv N l i).im * x i) : ℝ) : ℂ) * Complex.I
      + expo 0 v x * (((∑ i, (wv N k i).im * x i) * (∑ i, (wv N l i).re * x i) : ℝ) : ℂ) * Complex.I) μ := j12.add j3
  rw [integral_sub j123 i4, integral_add j12 j3, integral_add i1 j2, integral_mul_const, integral_mul_const, e1, e2, e3, e4, t'.tsum_eq]
  push_cast
  linear_combination ((avg (neut _) (rB N d) (push id) (fun _ => villain a) v : ℝ) : ℂ) * c

end

end Schmid.Scale
