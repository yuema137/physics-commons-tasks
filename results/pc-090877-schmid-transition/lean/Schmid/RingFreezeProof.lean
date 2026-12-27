import Schmid.EnergyFreeze
import Schmid.Freeze
import Schmid.FreeSide
import Mathlib.Algebra.Order.Chebyshev

/-!
# Corollary 8.3 from Lemma 8.1

`ring_freeze_of_dichotomy` : `RingFreeze d` for `0 < d < 1`, if the dichotomy of Lemma 8.1 holds for all `0 < d < 1`.
A test `r` is split into its modes `0 < |j| ≤ J`, which freeze by Theorem 8.2, and the rest, whose free variance is `≤ 4d/J`.
Both bounds use only `∑ r = 0` and `|r_i| ≤ 1/N`.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

section
variable {N : ℕ} [NeZero N]

/-- Coefficients of the low modes. -/
noncomputable def lc (N : ℕ) [NeZero N] (r : ZMod N → ℝ) (j : ℕ) : ℂ := 2 * (starRingEnd ℂ) (Um N j r) / N

/-- The low part of a test. -/
noncomputable def lowP (N : ℕ) [NeZero N] (r : ZMod N → ℝ) (J : ℕ) (i : ZMod N) : ℝ :=
  ∑ j ∈ Finset.Icc 1 J, (lc N r j * e1 j ((i.val : ℝ) / N)).re

lemma U2_Um (u : ZMod N → ℝ) (m : ℤ) : U2 N u m = ‖Um N m u‖ ^ 2 := by
  unfold U2 Um; congr 2
  exact Finset.sum_congr rfl fun i _ => by rw [e1_ee]

lemma Um_low (r : ZMod N → ℝ) (J : ℕ) (m : ℤ) : Um N m (r - lowP N r J) = Um N m r - ∑ j ∈ Finset.Icc 1 J,
    (lc N r j * ∑ i : ZMod N, e1 (m + j) ((i.val : ℝ) / N) + (starRingEnd ℂ) (lc N r j) * ∑ i : ZMod N, e1 (m - j) ((i.val : ℝ) / N)) / 2 := by
  simp only [← Um_re]
  unfold Um lowP
  rw [Finset.sum_comm, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Finset.sum_mul, ← sub_mul, Pi.sub_apply, Complex.ofReal_sub, Complex.ofReal_sum]

lemma low_neut (r : ZMod N → ℝ) {J : ℕ} (hJ : J < N) : ∑ i, lowP N r J i = 0 := by
  unfold lowP
  rw [Finset.sum_comm]
  refine Finset.sum_eq_zero fun j hj => ?_
  rw [Finset.mem_Icc] at hj
  refine (sum_re_im ?_).1
  rw [← Finset.mul_sum, sum_e1 (nat_ndvd (by omega) (by omega)), mul_zero]

/-- The free variance of the high part. -/
lemma tail_bound {d : ℝ} (hd : 0 ≤ d) {r : ZMod N → ℝ} (hr : ∑ i, r i = 0) (h1 : ∀ i, |r i| ≤ 1 / N) {J : ℕ} (J0 : 0 < J)
    (hJ : 2 * J < N) : ringB N d (fun _ _ => 0) (r - lowP N r J) (r - lowP N r J) ≤ 4 * d / J := by
  have N0 : (0:ℝ) < N := by exact_mod_cast NeZero.pos N
  have J0' : (0:ℝ) < J := by exact_mod_cast J0
  obtain ⟨u, hu⟩ : ∃ u, u = r - lowP N r J := ⟨_, rfl⟩
  have us : ∑ i, u i = 0 := by rw [hu]; simp only [Pi.sub_apply, Finset.sum_sub_distrib]; rw [hr, low_neut r (by omega), sub_zero]
  rw [← hu]
  -- modes up to the middle
  have half : ∀ m : ℕ, 0 < m → 2 * m ≤ N → ringChat N m * U2 N u m ≤ 2 * N / J * U2 N r m := by
    intro m m0 m2
    have z1 : ∀ j ∈ Finset.Icc 1 J, ∑ i : ZMod N, e1 ((m:ℤ) + j) ((i.val : ℝ) / N) = 0 := fun j hj => by
      rw [Finset.mem_Icc] at hj
      have := sum_e1 (nat_ndvd (N := N) (k := m + j) (by omega) (by omega))
      push_cast at this; exact this
    have z2 : ∀ j ∈ Finset.Icc 1 J, j ≠ m → ∑ i : ZMod N, e1 ((m:ℤ) - j) ((i.val : ℝ) / N) = 0 := fun j hj hne => by
      rw [Finset.mem_Icc] at hj
      refine sum_e1 fun hd => ?_
      have := Int.le_of_dvd (b := |(m:ℤ) - j|) (by rw [abs_pos]; omega) ((dvd_abs _ _).2 hd)
      rcases abs_cases ((m:ℤ) - j) <;> omega
    have R0 : 0 ≤ 2 * N / J * U2 N r m := by unfold U2; positivity
    have e := Um_low r J (m:ℤ)
    rw [← hu] at e
    by_cases hm : m ≤ J
    · have : Um N m u = 0 := by
        rw [e, Finset.sum_eq_single_of_mem m (Finset.mem_Icc.2 ⟨m0, hm⟩) fun j hj hne => by rw [z1 j hj, z2 j hj hne]; simp,
          z1 m (Finset.mem_Icc.2 ⟨m0, hm⟩), sub_self, sum_e1_zero]
        have : (N:ℂ) ≠ 0 := by exact_mod_cast N0.ne'
        unfold lc
        simp only [map_div₀, map_mul, Complex.conj_conj, map_natCast, map_ofNat]
        field_simp; simp
      rw [U2_Um, this]; simpa using R0
    · have : Um N m u = Um N m r := by
        rw [e, Finset.sum_eq_zero fun j hj => ?_, sub_zero]
        rw [z1 j hj, z2 j hj fun h => hm (h ▸ (Finset.mem_Icc.1 hj).2)]; simp
      rw [U2_Um, this, ← U2_Um]
      refine mul_le_mul_of_nonneg_right ?_ (by unfold U2; positivity)
      have c := (Lat.chat_half (n := N) m0 m2).2.1
      have c1 := (Lat.chat_half (n := N) m0 m2).1
      have mJ : (J:ℝ) ≤ m := by exact_mod_cast (not_le.1 hm).le
      rw [le_div_iff₀ J0']
      rw [div_mul_eq_mul_div, div_le_iff₀ N0] at c
      nlinarith
  have all : ∀ m ∈ range N, ringChat N m * U2 N u m ≤ 2 * N / J * U2 N r m := by
    intro m hm
    rw [Finset.mem_range] at hm
    rcases Nat.eq_zero_or_pos m with h | h
    · subst h
      have : U2 N u ((0:ℕ):ℤ) = 0 := by
        rw [U2_Um]; unfold Um
        have : ∑ i : ZMod N, (u i : ℂ) * e1 ((0:ℕ):ℤ) ((i.val : ℝ) / N) = ((∑ i, u i : ℝ) : ℂ) := by
          rw [Complex.ofReal_sum]; exact Finset.sum_congr rfl fun i _ => by rw [Nat.cast_zero, e1_zero, mul_one]
        rw [this, us]; simp
      rw [this, mul_zero]; unfold U2; positivity
    · rcases le_or_gt (2 * m) N with h2 | h2
      · exact half m h h2
      · have := half (N - m) (by omega) (by omega)
        rwa [Lat.ringChat_refl hm.le, Lat.U2_refl u hm.le, Lat.U2_refl r hm.le] at this
  have ps : ∑ m ∈ range N, U2 N r m ≤ 1 := by
    rw [Lat.U2_parseval]
    have : ∑ i, r i ^ 2 ≤ ∑ _i : ZMod N, (1 / (N:ℝ)) ^ 2 := Finset.sum_le_sum fun i _ => by
      rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) (h1 i) 2
    rw [Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul] at this
    refine (mul_le_mul_of_nonneg_left this N0.le).trans (le_of_eq ?_)
    field_simp
  rw [ringB_form]
  simp only [add_zero]
  rw [ring_form_eq]
  have s := (Finset.sum_le_sum all)
  rw [← Finset.mul_sum] at s
  have s2 := s.trans (mul_le_of_le_one_right (by positivity) ps)
  calc _ ≤ 2 * d * (1 / N * (2 * N / J)) := by gcongr
    _ = _ := by field_simp; ring

/-- The variance of the low part. -/
lemma low_var {d a : ℝ} (hd : 0 ≤ d) (ha : 0 < a) {r : ZMod N → ℝ} (h1 : ∀ i, |r i| ≤ 1 / N) {J : ℕ} (hJ : J < N)
    (hk : ∀ j ∈ Finset.Icc 1 J, 1 / 2 ≤ N * ‖kap N j‖) :
    ringVar N d (fun _ _ => 0) a (lowP N r J) ≤ 16 * J * ∑ j ∈ Finset.Icc 1 J, Vj N d a j := by
  have N0 : (0:ℝ) < N := by exact_mod_cast NeZero.pos N
  obtain ⟨ν, hν⟩ := ring_measure (rB_symm (N := N) d) (rB_nonneg hd) ha
  have pν : IsPath (rB N d) a ν := hν
  have pv := fun {v : ZMod N → ℝ} (hv : ∑ i, v i = 0) => path_var (rB_symm d) (rB_nonneg hd) ha pν hv
  have U1 : ∀ j : ℕ, ‖Um N j r‖ ≤ 1 := fun j => by
    refine (norm_sum_le _ _).trans ((Finset.sum_le_sum (g := fun _ => 1 / (N:ℝ)) fun i _ => ?_).trans (le_of_eq ?_))
    · rw [norm_mul, norm_e1, mul_one, Complex.norm_real]; exact h1 i
    · rw [Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul]; field_simp
  have neu : ∀ j ∈ Finset.Icc 1 J, ∑ i, (wv N j i).re = 0 ∧ ∑ i, (wv N j i).im = 0 := fun j hj => by
    rw [Finset.mem_Icc] at hj; exact sum_re_im (sum_wv (nat_ndvd (by omega) (by omega)))
  have pt : ∀ x : ZMod N → ℝ, (∑ i, lowP N r J i * x i) ^ 2 ≤ 16 * J * ∑ j ∈ Finset.Icc 1 J, ‖modeX N j x‖ ^ 2 := fun x => by
    have e : ∑ i, lowP N r J i * x i = ∑ j ∈ Finset.Icc 1 J, (lc N r j / kap N j * modeX N j x).re := by
      unfold lowP modeX
      simp only [Finset.sum_mul]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j hj => ?_
      have k0 : kap N j ≠ 0 := fun h => by have := hk j hj; rw [h] at this; norm_num at this
      rw [Finset.mul_sum, Complex.re_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← Complex.re_mul_ofReal]; congr 1
      unfold wv; field_simp
    have b : ∀ j ∈ Finset.Icc 1 J, ((lc N r j / kap N j * modeX N j x).re) ^ 2 ≤ 16 * ‖modeX N j x‖ ^ 2 := fun j hj => by
      have hk' := hk j hj
      have k0 : 0 < ‖kap N j‖ := by by_contra h; push Not at h; nlinarith
      have n1 : ‖lc N r j / kap N j‖ ≤ 4 := by
        unfold lc
        rw [norm_div, norm_div, norm_mul, Complex.norm_conj, Complex.norm_natCast, div_div, div_le_iff₀ (by positivity)]
        have := U1 j
        simp only [Complex.norm_ofNat]; linarith
      have n2 : |(lc N r j / kap N j * modeX N j x).re| ≤ 4 * ‖modeX N j x‖ := (Complex.abs_re_le_norm _).trans (by
        rw [norm_mul]; exact mul_le_mul_of_nonneg_right n1 (norm_nonneg _))
      rw [← sq_abs]
      refine (pow_le_pow_left₀ (abs_nonneg _) n2 2).trans (le_of_eq (by ring))
    rw [e]
    refine (sq_sum_le_card_mul_sum_sq).trans ?_
    rw [Nat.card_Icc, Nat.add_sub_cancel]
    have := mul_le_mul_of_nonneg_left (Finset.sum_le_sum b) (Nat.cast_nonneg (α := ℝ) J)
    rw [← Finset.mul_sum] at this
    linarith
  have ij : ∀ j ∈ Finset.Icc 1 J, Integrable (fun x => ‖modeX N j x‖ ^ 2) ν ∧ ∫ x, ‖modeX N j x‖ ^ 2 ∂ν = Vj N d a j := fun j hj => by
    obtain ⟨n1, n2⟩ := neu j hj
    simp only [mode_sq]
    refine ⟨(path_sq pν n1).add (path_sq pν n2), ?_⟩
    rw [integral_add (path_sq pν n1) (path_sq pν n2), pv n1, pv n2]; rfl
  have fin := integral_mono (path_sq pν (low_neut r hJ)) ((integrable_finsetSum _ fun j hj => (ij j hj).1).const_mul (16 * (J:ℝ))) pt
  rw [pv (low_neut r hJ), integral_const_mul, integral_finsetSum _ fun j hj => (ij j hj).1, Finset.sum_congr rfl fun j hj => (ij j hj).2] at fin
  exact fin
end

/-- **Corollary 8.3**, from the dichotomy at one `d > d'`. -/
theorem ring_freeze_of_dichotomy_at {d' d : ℝ} (hd' : 0 < d') (hdd : d' < d) (hd1 : d < 1) (H : EnergyDichotomy d) :
    RingFreeze d' := by
  obtain ⟨a₁, a10, HM⟩ := mode_freeze hd' hdd hd1 H
  refine ⟨a₁, fun a ha ε hε => ?_⟩
  have a0 := a10.trans_le ha
  obtain ⟨J, hJ⟩ := exists_nat_gt (16 * d' / ε)
  have J0' : (0:ℝ) < J := lt_of_le_of_lt (by positivity) hJ
  have J0 : 0 < J := by exact_mod_cast J0'
  have hJ2 : 2 * (4 * d' / J) ≤ ε / 2 := by
    rw [div_lt_iff₀ hε] at hJ
    rw [← mul_div_assoc, div_le_iff₀ J0']; linarith
  have t1 : Tendsto (fun n : ℕ => 2 * (16 * J * ∑ j ∈ Finset.Icc 1 J, Vj (n + 4) d' a j)) atTop (𝓝 0) := by
    have := ((tendsto_finsetSum (Finset.Icc 1 J) fun j hj => HM a ha j (Finset.mem_Icc.1 hj).1).const_mul (16 * (J:ℝ))).const_mul 2
    simpa using this
  have t2 : ∀ᶠ n : ℕ in atTop, ∀ j ∈ Finset.Icc 1 J, 1 / 2 ≤ ((n + 4 : ℕ) : ℝ) * ‖kap (n + 4) j‖ := by
    rw [Filter.eventually_all_finset]
    intro j hj
    have hj' : (j:ℤ) ≠ 0 := by have := (Finset.mem_Icc.1 hj).1; omega
    have t := ((kap_tendsto hj').comp (tendsto_add_atTop_nat 3)).norm
    rw [norm_one] at t
    filter_upwards [t.eventually_const_lt (show (1/2:ℝ) < 1 by norm_num)] with n hn
    simp only [Function.comp, norm_mul, Complex.norm_natCast] at hn
    exact hn.le
  obtain ⟨n₀, h₀⟩ := Filter.eventually_atTop.1 ((t1.eventually_le_const (show 0 < ε / 2 by positivity)).and t2)
  refine ⟨n₀ + 2 * J + 4, fun N _ hN r hr h1 => ?_⟩
  obtain ⟨n, rfl⟩ : ∃ n, N = n + 4 := ⟨N - 4, by omega⟩
  obtain ⟨b1, b2⟩ := h₀ n (by omega)
  have y := ringVar_young hd'.le smooth_zero.1 smooth_zero.2 a0 hr (low_neut r (J := J) (by omega)) one_pos
  have l1 := low_var hd'.le a0 h1 (J := J) (by omega) b2
  have l2 := tail_bound hd'.le hr h1 J0 (by omega)
  rw [inv_one] at y
  linarith

/-- **Corollary 8.3** from Lemma 8.1. -/
theorem ring_freeze_of_dichotomy (H : ∀ d : ℝ, 0 < d → d < 1 → EnergyDichotomy d) {d : ℝ} (hd : 0 < d) (hd1 : d < 1) :
    RingFreeze d :=
  ring_freeze_of_dichotomy_at (d := (d + 1) / 2) hd (by linarith) (by linarith) (H _ (by linarith) (by linarith))

end Schmid.Scale
