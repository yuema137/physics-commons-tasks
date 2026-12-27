import Mathlib.Analysis.Complex.AbelLimit
import Mathlib.Analysis.SpecialFunctions.Complex.LogBounds
import Mathlib.NumberTheory.Harmonic.EulerMascheroni
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.RingTheory.RootsOfUnity.Complex
import Mathlib.Tactic

/-!
# Lemma 1.1: the Fourier coefficients of the ring kernel

`ringC N 0 = 1`, `ringC N r = -log((N/π) sin(π r/N))`, `0 < r < N`.  With `ν = n/N`, `0 < n < N`:

* `ringC_hat_eq` : `Ĉ_N = 1 - log 2π + (1/2) ∑_j [1/(j+ν) + 1/(j+1-ν) - 2/(j+1)]`
  (the series equals `-2γ - ψ(ν) - ψ(1-ν)`; the digamma function itself is not needed);
* `ringC_hat_lower` : `Ĉ_N ≥ 1 - log(π/2)`;
* `ringC_hat_near` : `|Ĉ_N - 1/(2ν)| ≤ 3` for `ν ≤ 1/2`, where `1/(2ν) = π/|k|`.
-/

namespace Schmid
open Finset Filter Topology

/-- `-log(1-z) = ∑ z^m/m` on the unit circle, `z ≠ 1` (Dirichlet and Abel). -/
lemma log_series_circle {z : ℂ} (hz : ‖z‖ = 1) (h1 : z ≠ 1) :
    Tendsto (fun M => ∑ m ∈ range M, z ^ (m + 1) / ((m:ℂ) + 1)) atTop (𝓝 (-Complex.log (1 - z))) := by
  have hne : (1 - z) ≠ 0 := sub_ne_zero.2 (Ne.symm h1)
  have hre : 0 < (1 - z).re := by
    have h2 : z.re ≤ 1 := (Complex.re_le_norm z).trans hz.le
    have h3 : z.re ≠ 1 := fun h => h1 (by
      have h4 := Complex.normSq_eq_norm_sq z
      rw [hz, Complex.normSq_apply, h] at h4
      exact Complex.ext h (by simp; nlinarith))
    have := lt_of_le_of_ne h2 h3
    simp; linarith
  have cs : CauchySeq fun M => ∑ m ∈ range M, (1 / ((m:ℝ) + 1)) • z ^ (m + 1) := by
    refine Antitone.cauchySeq_series_mul_of_tendsto_zero_of_bounded (b := 2 / ‖1 - z‖)
      (fun a b hab => ?_) tendsto_one_div_add_atTop_nhds_zero_nat fun M => ?_
    · have : (a:ℝ) ≤ b := by exact_mod_cast hab
      exact one_div_le_one_div_of_le (by positivity) (by linarith)
    · have : (∑ i ∈ range M, z ^ (i + 1)) * (1 - z) = z * (1 - z ^ M) := by
        rw [← geom_sum_mul_neg z M]; simp only [pow_succ, ← Finset.sum_mul]; ring
      rw [le_div_iff₀ (norm_pos_iff.2 hne), ← norm_mul, this, norm_mul, hz, one_mul]
      refine (norm_sub_le _ _).trans ?_
      rw [norm_pow, hz]; norm_num
  obtain ⟨l, hl⟩ := cauchySeq_tendsto_of_complete cs
  have hl' : Tendsto (fun M => ∑ m ∈ range M, z ^ (m + 1) / ((m:ℂ) + 1)) atTop (𝓝 l) := by
    refine hl.congr fun M => Finset.sum_congr rfl fun m _ => ?_
    rw [Complex.real_smul]; push_cast; ring
  have ab := Complex.tendsto_tsum_powerSeries_nhdsWithin_lt hl'
  rw [tendsto_map'_iff] at ab
  have c1 : Tendsto (fun x : ℝ => (x:ℂ) * z) (𝓝[<] 1) (𝓝 z) := by
    have : Continuous fun x : ℝ => (x:ℂ) * z := by fun_prop
    have := this.tendsto 1
    simp only [Complex.ofReal_one, one_mul] at this
    exact this.mono_left nhdsWithin_le_nhds
  have c2 : Tendsto (fun x : ℝ => -Complex.log (1 - x * z)) (𝓝[<] 1) (𝓝 (-Complex.log (1 - z))) :=
    ((tendsto_const_nhds.sub c1).clog (Or.inl hre)).neg
  have hbz : Tendsto (fun x : ℝ => (x:ℂ)) (𝓝[<] 1) (𝓝 1) := by
    have := (Complex.continuous_ofReal.tendsto 1).mono_left (nhdsWithin_le_nhds (s := Set.Iio 1))
    simpa using this
  have c3 := hbz.mul ab
  rw [one_mul] at c3
  have ev : ∀ᶠ x : ℝ in 𝓝[<] 1, (x:ℂ) * ((fun w => ∑' n : ℕ, z ^ (n + 1) / ((n:ℂ) + 1) * w ^ n) ∘
      Complex.ofReal) x = -Complex.log (1 - x * z) := by
    filter_upwards [Ioo_mem_nhdsLT (show (0:ℝ) < 1 by norm_num)] with x hx
    have hn : ‖(x:ℂ) * z‖ < 1 := by
      rw [norm_mul, hz, mul_one, Complex.norm_real, Real.norm_of_nonneg hx.1.le]; exact hx.2
    have hs := Complex.hasSum_taylorSeries_neg_log hn
    rw [← hs.tsum_eq, hs.summable.tsum_eq_zero_add, Function.comp, ← tsum_mul_left]
    simp only [Nat.cast_zero, div_zero, zero_add]
    exact tsum_congr fun n => by push_cast; ring
  have := tendsto_nhds_unique (c3.congr' ev) c2
  rwa [this] at hl'

/-- The character `e^{2πi a/N}`. -/
noncomputable def ee (N : ℕ) (a : ℤ) : ℂ := Complex.exp (2 * Real.pi * Complex.I * a / N)

lemma ee_add (N : ℕ) (a b : ℤ) : ee N (a + b) = ee N a * ee N b := by
  unfold ee; rw [← Complex.exp_add]; congr 1; push_cast; ring
lemma ee_pow (N : ℕ) (a : ℤ) (m : ℕ) : ee N a ^ m = ee N (a * m) := by
  unfold ee; rw [← Complex.exp_nat_mul]; congr 1; push_cast; ring
lemma ee_norm (N : ℕ) (a : ℤ) : ‖ee N a‖ = 1 := by
  unfold ee
  rw [show (2 * Real.pi * Complex.I * a / N : ℂ) = ((2 * Real.pi * a / N : ℝ) : ℂ) * Complex.I by
    push_cast; ring]
  exact Complex.norm_exp_ofReal_mul_I _
lemma ee_eq_one {N : ℕ} (hN : 0 < N) (a : ℤ) : ee N a = 1 ↔ (N:ℤ) ∣ a := by
  have hN' : (N:ℂ) ≠ 0 := by exact_mod_cast hN.ne'
  unfold ee
  rw [Complex.exp_eq_one_iff]
  constructor
  · rintro ⟨n, hn⟩
    refine ⟨n, ?_⟩
    field_simp at hn
    exact_mod_cast hn
  · rintro ⟨n, rfl⟩; exact ⟨n, by push_cast; field_simp⟩

/-- `cos(2πa/N)`. -/
noncomputable def cc (N : ℕ) (a : ℤ) : ℝ := (ee N a).re

lemma cc_eq (N : ℕ) (a : ℤ) : cc N a = Real.cos (2 * Real.pi * a / N) := by
  unfold cc ee
  rw [show (2 * Real.pi * Complex.I * a / N : ℂ) = ((2 * Real.pi * a / N : ℝ) : ℂ) * Complex.I by
    push_cast; ring, Complex.exp_ofReal_mul_I_re]

lemma cc_mul (N : ℕ) (a b : ℤ) : cc N a * cc N b = (cc N (a + b) + cc N (a - b)) / 2 := by
  simp only [cc_eq]
  push_cast
  rw [show 2 * Real.pi * ((a:ℝ) + b) / N = 2 * Real.pi * a / N + 2 * Real.pi * b / N by ring,
    show 2 * Real.pi * ((a:ℝ) - b) / N = 2 * Real.pi * a / N - 2 * Real.pi * b / N by ring,
    Real.cos_add, Real.cos_sub]; ring

lemma sum_cc {N : ℕ} (hN : 0 < N) (a : ℤ) :
    ∑ r ∈ range N, cc N (r * a) = if (N:ℤ) ∣ a then (N:ℝ) else 0 := by
  have h : ∑ r ∈ range N, ee N (r * a) = if (N:ℤ) ∣ a then (N:ℂ) else 0 := by
    have e : ∀ r ∈ range N, ee N (r * a) = ee N a ^ r := fun r _ => by rw [ee_pow, mul_comm]
    rw [Finset.sum_congr rfl e]
    split_ifs with h
    · rw [(ee_eq_one hN a).2 h]; simp
    · have h1 : ee N a ≠ 1 := fun h' => h ((ee_eq_one hN a).1 h')
      rw [geom_sum_eq h1, ee_pow, (ee_eq_one hN (a * N)).2 (Dvd.intro_left a rfl)]; simp
  have := congrArg Complex.re h
  rw [Complex.re_sum] at this
  simp only [cc, this]; split_ifs <;> simp

lemma sum_cc' {N : ℕ} (hN : 0 < N) (a : ℤ) :
    ∑ r ∈ Ico 1 N, cc N (r * a) = (if (N:ℤ) ∣ a then (N:ℝ) else 0) - 1 := by
  rw [← sum_cc hN a, Finset.range_eq_Ico, Finset.sum_eq_sum_Ico_succ_bot hN]
  simp [cc, ee]

/-- `-log |1 - e^{2πi r/N}|`, the kernel `Lam (r/N)`. -/
noncomputable def lam (N r : ℕ) : ℝ := -Real.log ‖1 - ee N r‖

lemma lam_eq {N r : ℕ} (hr : r ≤ N) (hN : 0 < N) :
    lam N r = -Real.log (2 * Real.sin (Real.pi * r / N)) := by
  have h0 : 0 ≤ Real.sin (Real.pi * r / N) := by
    apply Real.sin_nonneg_of_nonneg_of_le_pi (by positivity)
    rw [div_le_iff₀ (by exact_mod_cast hN)]
    exact mul_le_mul_of_nonneg_left (by exact_mod_cast hr) Real.pi_pos.le
  have : ‖1 - ee N r‖ = 2 * Real.sin (Real.pi * r / N) := by
    rw [← Real.sqrt_sq (norm_nonneg _), ← Real.sqrt_sq (by positivity : 0 ≤ 2 * Real.sin _)]
    congr 1
    have e : ee N r = Complex.exp (((2 * (Real.pi * r / N) : ℝ) : ℂ) * Complex.I) := by
      unfold ee; congr 1; push_cast; ring
    rw [← Complex.normSq_eq_norm_sq, e, Complex.normSq_apply]
    simp only [Complex.sub_re, Complex.one_re, Complex.exp_ofReal_mul_I_re, Complex.sub_im,
      Complex.one_im, Complex.exp_ofReal_mul_I_im, Real.cos_two_mul, Real.sin_two_mul]
    have := Real.sin_sq_add_cos_sq (Real.pi * r / N)
    set S := Real.sin (Real.pi * r / N)
    set K := Real.cos (Real.pi * r / N)
    have hK : K ^ 2 = 1 - S ^ 2 := by linarith
    linear_combination (4 * K ^ 2 - 4) * hK
  rw [lam, this]

/-- `u_j(ν) = 1/(j+ν) + 1/(j+1-ν) - 2/(j+1)`. -/
noncomputable def uu (ν : ℝ) (j : ℕ) : ℝ := 1 / (j + ν) + 1 / (j + 1 - ν) - 2 / (j + 1)

lemma uu_nonneg {ν : ℝ} (h0 : 0 < ν) (h1 : ν < 1) (j : ℕ) : 0 ≤ uu ν j := by
  have hj : (0:ℝ) ≤ j := Nat.cast_nonneg j
  have a : 1 / ((j:ℝ) + 1) ≤ 1 / (j + ν) := one_div_le_one_div_of_le (by linarith) (by linarith)
  have b : 1 / ((j:ℝ) + 1) ≤ 1 / (j + 1 - ν) := one_div_le_one_div_of_le (by linarith) (by linarith)
  have c : 2 / ((j:ℝ) + 1) = 1 / (j + 1) + 1 / (j + 1) := by ring
  unfold uu; linarith

/-- Partial sums of the cosine series, block by block. -/
lemma block_sum {N n : ℕ} (hn : 0 < n) (hnN : n < N) (J : ℕ) :
    ∑ m ∈ range (N * J), (∑ r ∈ Ico 1 N, cc N (r * (m + 1 : ℤ)) * cc N (r * n)) / ((m:ℝ) + 1) =
      (∑ j ∈ range J, uu (n / N) j) / 2 + harmonic J - harmonic (N * J) := by
  have hN : 0 < N := by omega
  have hNr : (0:ℝ) < N := by exact_mod_cast hN
  have inner : ∀ m : ℕ, ∑ r ∈ Ico 1 N, cc N (r * (m + 1 : ℤ)) * cc N (r * n) =
      ((if (N:ℤ) ∣ m + 1 + n then (N:ℝ) else 0) + (if (N:ℤ) ∣ m + 1 - n then (N:ℝ) else 0)) / 2
        - 1 := fun m => by
    have h1 := sum_cc' hN (m + 1 + n)
    have h2 := sum_cc' hN (m + 1 - n)
    have : ∑ r ∈ Ico 1 N, cc N (r * (m + 1 : ℤ)) * cc N (r * n) =
        (∑ r ∈ Ico 1 N, cc N (r * (m + 1 + n : ℤ)) + ∑ r ∈ Ico 1 N, cc N (r * (m + 1 - n : ℤ))) / 2 := by
      rw [← Finset.sum_add_distrib, Finset.sum_div]
      exact Finset.sum_congr rfl fun r _ => by rw [cc_mul, ← mul_add, ← mul_sub]
    rw [this, h1, h2]; ring
  simp only [inner]
  induction J with
  | zero => simp
  | succ J ih =>
    rw [Nat.mul_succ, Finset.sum_range_add, ih, Finset.sum_range_succ, harmonic_succ]
    have hh : ((harmonic (N * J + N) : ℚ) : ℝ) = harmonic (N * J) +
        ∑ s ∈ range N, 1 / (((N * J + s : ℕ) : ℝ) + 1) := by
      simp only [harmonic]
      rw [Finset.sum_range_add]; push_cast
      simp only [one_div]
    rw [hh]
    have t : ∀ s ∈ range N, (((if (N:ℤ) ∣ ((N * J + s : ℕ) : ℤ) + 1 + n then (N:ℝ) else 0) +
        (if (N:ℤ) ∣ ((N * J + s : ℕ) : ℤ) + 1 - n then (N:ℝ) else 0)) / 2 - 1) /
          (((N * J + s : ℕ) : ℝ) + 1) =
        (if s = N - n - 1 then (N:ℝ) / 2 / (((N * J + s : ℕ) : ℝ) + 1) else 0) +
        (if s = n - 1 then (N:ℝ) / 2 / (((N * J + s : ℕ) : ℝ) + 1) else 0)
        - 1 / (((N * J + s : ℕ) : ℝ) + 1) := by
      intro s hs
      have hs := mem_range.1 hs
      have e1 : (N:ℤ) ∣ ((N * J + s : ℕ) : ℤ) + 1 + n ↔ s = N - n - 1 := by
        rw [show ((N * J + s : ℕ) : ℤ) + 1 + n = N * J + ((s:ℤ) + 1 + n) by push_cast; ring,
          Int.dvd_add_right (Dvd.intro _ rfl)]
        constructor
        · rintro ⟨k, hk⟩
          have k1 : k = 1 := by
            have : 0 < k := by by_contra h; push Not at h; nlinarith
            have : k < 2 := by by_contra h; push Not at h; nlinarith
            omega
          subst k1; omega
        · intro h; exact ⟨1, by omega⟩
      have e2 : (N:ℤ) ∣ ((N * J + s : ℕ) : ℤ) + 1 - n ↔ s = n - 1 := by
        rw [show ((N * J + s : ℕ) : ℤ) + 1 - n = N * J + ((s:ℤ) + 1 - n) by push_cast; ring,
          Int.dvd_add_right (Dvd.intro _ rfl)]
        constructor
        · rintro ⟨k, hk⟩
          have k1 : k = 0 := by
            have : -1 < k := by by_contra h; push Not at h; nlinarith
            have : k < 1 := by by_contra h; push Not at h; nlinarith
            omega
          subst k1; omega
        · intro h; exact ⟨0, by omega⟩
      simp only [e1, e2]
      split_ifs <;> ring
    rw [Finset.sum_congr rfl t, Finset.sum_sub_distrib, Finset.sum_add_distrib,
      Finset.sum_ite_eq' , Finset.sum_ite_eq', ite_eq_left (mem_range.2 (by omega)),
      ite_eq_left (mem_range.2 (by omega))]
    have c1 : (((N * J + (N - n - 1) : ℕ) : ℝ) + 1) = N * (J + 1 - n / N) := by
      have : N * J + (N - n - 1) + 1 + n = N * J + N := by omega
      have : ((N * J + (N - n - 1) : ℕ) : ℝ) + 1 + n = N * J + N := by exact_mod_cast this
      field_simp; linarith
    have c2 : (((N * J + (n - 1) : ℕ) : ℝ) + 1) = N * (J + n / N) := by
      have : N * J + (n - 1) + 1 = N * J + n := by omega
      have : ((N * J + (n - 1) : ℕ) : ℝ) + 1 = N * J + n := by exact_mod_cast this
      field_simp; linarith
    rw [c1, c2, uu]
    have q1 : (N:ℝ) / 2 / (N * (J + 1 - n / N)) = 1 / (J + 1 - n / N) / 2 := by
      rw [div_div, mul_comm (2:ℝ), mul_assoc, ← div_div, div_self hNr.ne', div_div, mul_comm]
    have q2 : (N:ℝ) / 2 / (N * (J + n / N)) = 1 / (J + n / N) / 2 := by
      rw [div_div, mul_comm (2:ℝ), mul_assoc, ← div_div, div_self hNr.ne', div_div, mul_comm]
    rw [q1, q2]; push_cast; rw [← one_div]; ring

/-- `∑_{r=1}^{N-1} Lam(r/N) cos(2πnr/N)`. -/
noncomputable def lamHat (N n : ℕ) : ℝ := ∑ r ∈ Ico 1 N, lam N r * cc N (r * n)

/-- **The exact Fourier coefficient.** -/
theorem hasSum_uu {N n : ℕ} (hn : 0 < n) (hnN : n < N) :
    HasSum (uu (n / N)) (2 * (lamHat N n + Real.log N)) := by
  have hN : 0 < N := by omega
  have hNr : (0:ℝ) < N := by exact_mod_cast hN
  have ν0 : (0:ℝ) < n / N := by positivity
  have ν1 : (n:ℝ) / N < 1 := by rw [div_lt_one hNr]; exact_mod_cast hnN
  rw [hasSum_iff_tendsto_nat_of_nonneg (uu_nonneg ν0 ν1)]
  have l1 : ∀ r ∈ Ico 1 N, Tendsto (fun M => ∑ m ∈ range M, cc N (r * (m + 1 : ℤ)) / ((m:ℝ) + 1))
      atTop (𝓝 (lam N r)) := by
    intro r hr
    have hr := mem_Ico.1 hr
    have h1 : ee N r ≠ 1 := fun h => by
      obtain ⟨k, hk⟩ := (ee_eq_one hN r).1 h
      have : 0 < k := by by_contra h; push Not at h; nlinarith
      nlinarith
    have := (Complex.continuous_re.tendsto _).comp (log_series_circle (ee_norm N r) h1)
    rw [Complex.neg_re, Complex.log_re] at this
    refine this.congr fun M => ?_
    rw [Function.comp, Complex.re_sum]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [ee_pow, show ((m:ℂ) + 1) = ((m + 1 : ℝ) : ℂ) by push_cast; rfl, Complex.div_ofReal_re, cc]
    push_cast; rfl
  have l2 : Tendsto (fun M => ∑ m ∈ range M,
      (∑ r ∈ Ico 1 N, cc N (r * (m + 1 : ℤ)) * cc N (r * n)) / ((m:ℝ) + 1)) atTop
      (𝓝 (lamHat N n)) := by
    have := tendsto_finsetSum (Ico 1 N) fun r hr => (l1 r hr).mul_const (cc N (r * n))
    refine this.congr fun M => ?_
    simp only [Finset.sum_mul, Finset.sum_div]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun m _ => Finset.sum_congr rfl fun r _ => by ring
  have l3 := l2.comp (tendsto_id.const_mul_atTop' hN)
  have l4 : Tendsto (fun J : ℕ => (harmonic (N * J) : ℝ) - harmonic J) atTop (𝓝 (Real.log N)) := by
    have g1 := Real.tendsto_harmonic_sub_log
    have g2 := g1.comp (tendsto_id.const_mul_atTop' hN)
    have g3 := (g2.sub g1).add_const (Real.log N)
    rw [sub_self, zero_add] at g3
    refine g3.congr' ?_
    filter_upwards [eventually_gt_atTop 0] with J hJ
    have hJ' : (0:ℝ) < J := by exact_mod_cast hJ
    simp only [Function.comp, id]
    push_cast
    rw [Real.log_mul hNr.ne' hJ'.ne']; ring
  have l5 := (l3.add l4).const_mul 2
  refine l5.congr fun J => ?_
  simp only [Function.comp, id]
  rw [block_sum hn hnN]; ring

/-! ### The ring kernel -/

/-- `C_N(0) = 1`, `C_N(r) = -log((N/π) sin(πr/N))`. -/
noncomputable def ringC (N r : ℕ) : ℝ :=
  if r = 0 then 1 else -Real.log (N / Real.pi * Real.sin (Real.pi * r / N))

/-- `Ĉ_N(k) = ∑_r C_N(r) cos(kr)`, `k = 2πn/N`. -/
noncomputable def ringChat (N n : ℕ) : ℝ := ∑ r ∈ range N, ringC N r * Real.cos (2 * Real.pi * n / N * r)

theorem ringC_hat_eq {N n : ℕ} (hn : 0 < n) (hnN : n < N) :
    ringChat N n = 1 - Real.log (2 * Real.pi) + (∑' j, uu (n / N) j) / 2 := by
  have hN : 0 < N := by omega
  have hNr : (0:ℝ) < N := by exact_mod_cast hN
  rw [(hasSum_uu hn hnN).tsum_eq]
  have hsum := sum_cc' hN (n:ℤ)
  have hnd : ¬ (N:ℤ) ∣ n := fun h => by
    have := Int.le_of_dvd (by exact_mod_cast hn) h
    omega
  rw [ite_eq_right hnd, zero_sub] at hsum
  have t : ∀ r ∈ Ico 1 N, ringC N r * Real.cos (2 * Real.pi * n / N * r) =
      lam N r * cc N (r * n) - Real.log (N / (2 * Real.pi)) * cc N (r * n) := by
    intro r hr
    have hr := mem_Ico.1 hr
    have hs : 0 < Real.sin (Real.pi * r / N) := by
      have hr0 : (0:ℝ) < r := by exact_mod_cast hr.1
      apply Real.sin_pos_of_pos_of_lt_pi (by positivity)
      rw [div_lt_iff₀ hNr]
      exact mul_lt_mul_of_pos_left (by exact_mod_cast hr.2) Real.pi_pos
    rw [ringC, ite_eq_right (by omega), lam_eq hr.2.le hN, cc_eq,
      show (N:ℝ) / Real.pi * Real.sin (Real.pi * r / N) =
        N / (2 * Real.pi) * (2 * Real.sin (Real.pi * r / N)) by field_simp,
      Real.log_mul (by positivity) (by positivity)]
    push_cast
    rw [show 2 * Real.pi * (r * n : ℝ) / N = 2 * Real.pi * n / N * r by ring]; ring
  rw [ringChat, Finset.range_eq_Ico, Finset.sum_eq_sum_Ico_succ_bot hN, zero_add,
    Finset.sum_congr rfl t, Finset.sum_sub_distrib, ← Finset.mul_sum, hsum, lamHat,
    Real.log_div hNr.ne' (by positivity)]
  simp [ringC]; ring

lemma uu_half (j : ℕ) : uu (1/2) j = 1 / ((j + 1/2) * (j + 1)) := by
  have hj : (0:ℝ) ≤ j := Nat.cast_nonneg j
  have h1 : (j:ℝ) + 1/2 ≠ 0 := by positivity
  have h2 : (j:ℝ) + 1 ≠ 0 := by positivity
  rw [uu, show (j:ℝ) + 1 - 1/2 = j + 1/2 by ring]; field_simp; ring

lemma hasSum_uu_half : HasSum (uu (1/2)) (4 * Real.log 2) := by
  have h := hasSum_uu (N := 2) (n := 1) (by norm_num) (by norm_num)
  have : lamHat 2 1 = Real.log 2 := by
    rw [lamHat, show Ico 1 2 = {1} from rfl, Finset.sum_singleton, lam_eq (by norm_num) (by norm_num),
      cc_eq]
    push_cast
    rw [mul_one, Real.sin_pi_div_two, show 2 * Real.pi * 1 / 2 = Real.pi by ring,
      Real.cos_pi]; ring
  rw [this] at h
  convert h using 1
  · push_cast; rfl
  · push_cast; ring

lemma uu_ge_half {ν : ℝ} (h0 : 0 < ν) (h1 : ν < 1) (j : ℕ) : uu (1/2) j ≤ uu ν j := by
  have hj : (0:ℝ) ≤ j := Nat.cast_nonneg j
  have a : (0:ℝ) < j + ν := by linarith
  have b : (0:ℝ) < j + 1 - ν := by linarith
  have c : (0:ℝ) < j + 1/2 := by linarith
  have key : 2 / ((j:ℝ) + 1/2) ≤ 1 / (j + ν) + 1 / (j + 1 - ν) := by
    rw [div_add_div _ _ a.ne' b.ne', div_le_div_iff₀ c (mul_pos a b)]
    nlinarith [sq_nonneg (ν - 1/2)]
  unfold uu
  rw [show (j:ℝ) + 1 - 1/2 = j + 1/2 by ring]
  have : 2 / ((j:ℝ) + 1/2) = 1 / (j + 1/2) + 1 / (j + 1/2) := by ring
  linarith

/-- **Lemma 1.1, lower bound.** -/
theorem ringC_hat_lower {N n : ℕ} (hn : 0 < n) (hnN : n < N) :
    1 - Real.log (Real.pi / 2) ≤ ringChat N n := by
  have hNr : (0:ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  have ν0 : (0:ℝ) < n / N := by positivity
  have ν1 : (n:ℝ) / N < 1 := by rw [div_lt_one hNr]; exact_mod_cast hnN
  have := hasSum_le (uu_ge_half ν0 ν1) hasSum_uu_half (hasSum_uu hn hnN).summable.hasSum
  rw [ringC_hat_eq hn hnN, Real.log_div Real.pi_pos.ne' two_ne_zero,
    Real.log_mul two_ne_zero Real.pi_pos.ne']
  linarith

/-- `1 - log(π/2) > 1/2`. -/
lemma half_lt_ringC_bound : (1:ℝ)/2 < 1 - Real.log (Real.pi / 2) := by
  have : Real.log (Real.pi / 2) < 1/2 := by
    rw [Real.log_lt_iff_lt_exp (by positivity)]
    have h1 := Real.pi_lt_d2
    have h2 : (1.6:ℝ) < Real.exp (1/2) := by
      have := Real.exp_one_gt_d9
      have h3 : Real.exp (1/2) * Real.exp (1/2) = Real.exp 1 := by
        rw [← Real.exp_add]; norm_num
      nlinarith [Real.exp_pos (1/2:ℝ)]
    linarith
  linarith

/-- **Lemma 1.1, comparison with `π/|k| = 1/(2ν)`,** for `ν = n/N ≤ 1/2`. -/
theorem ringC_hat_near {N n : ℕ} (hn : 0 < n) (hnN : 2 * n ≤ N) :
    |ringChat N n - 1 / (2 * ((n:ℝ) / N))| ≤ 3 := by
  have hNr : (0:ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  have hnN' : n < N := by omega
  obtain ⟨ν, hν⟩ : ∃ ν : ℝ, ν = n / N := ⟨_, rfl⟩
  have ν0 : 0 < ν := by rw [hν]; positivity
  have ν1 : ν ≤ 1/2 := by
    rw [hν, div_le_iff₀ hNr]
    have : (2:ℝ) * n ≤ N := by exact_mod_cast hnN
    linarith
  have hs := (hasSum_uu hn hnN').summable
  rw [ringC_hat_eq hn hnN', ← hν] at *
  rw [hs.tsum_eq_zero_add]
  have b0 : uu ν 0 = 1/ν + 1/(1 - ν) - 2 := by simp [uu]
  have tail0 : 0 ≤ ∑' j, uu ν (j + 1) := tsum_nonneg fun j => uu_nonneg ν0 (by linarith) _
  have tail1 : ∑' j, uu ν (j + 1) ≤ 6 * Real.log 2 := by
    have hh := hasSum_uu_half
    have hh1 := (summable_nat_add_iff 1).2 hh.summable
    have le : ∀ j, uu ν (j + 1) ≤ 3/2 * uu (1/2) (j + 1) := fun j => by
      have hj : (0:ℝ) ≤ j := Nat.cast_nonneg j
      rw [uu_half, uu]; push_cast
      have p1 : (0:ℝ) < (j:ℝ) + 1 := by positivity
      have a1 : 1 / ((j:ℝ) + 1 + ν) ≤ 1 / (j + 1) :=
        one_div_le_one_div_of_le p1 (by linarith)
      have e1 : 1 / ((j:ℝ) + 1 + ν) - 1 / (j + 1 + 1) ≤ (1 - ν) / ((j + 1) * (j + 1 + 1)) := by
        rw [div_sub_div _ _ (by positivity) (by positivity), div_le_div_iff₀ (by positivity) (by positivity)]
        have : 0 ≤ 1 - ν := by linarith
        nlinarith [mul_nonneg this ν0.le, mul_nonneg (mul_nonneg this ν0.le) hj]
      have p2 : (0:ℝ) < j + 1 + 1 - ν := by linarith
      have e2 : 1 / ((j:ℝ) + 1 + 1 - ν) - 1 / (j + 1 + 1) ≤ ν / ((j + 1) * (j + 1 + 1)) := by
        rw [div_sub_div _ _ p2.ne' (by positivity), div_le_div_iff₀ (by positivity) (by positivity)]
        have : 0 ≤ 1 - ν := by linarith
        nlinarith [mul_nonneg this ν0.le, mul_nonneg (mul_nonneg this ν0.le) hj]
      have e3 : 1 / (((j:ℝ) + 1) * (j + 1 + 1)) ≤ 3/2 * (1 / ((j + 1 + 1/2) * (j + 1 + 1))) := by
        rw [mul_one_div, div_le_div_iff₀ (by positivity) (by positivity)]; nlinarith
      have e4 : (1 - ν) / (((j:ℝ) + 1) * (j + 1 + 1)) + ν / ((j + 1) * (j + 1 + 1)) =
          1 / ((j + 1) * (j + 1 + 1)) := by rw [← add_div]; ring_nf
      have e5 : 2 / ((j:ℝ) + 1 + 1) = 1 / (j + 1 + 1) + 1 / (j + 1 + 1) := by ring
      linarith
    have s1 := ((summable_nat_add_iff 1).2 hs).tsum_le_tsum le (hh1.mul_left _)
    rw [tsum_mul_left] at s1
    have s2 : ∑' j, uu (1/2) (j + 1) ≤ 4 * Real.log 2 := by
      have := hh.summable.tsum_eq_zero_add
      rw [hh.tsum_eq] at this
      have p := uu_nonneg (ν := 1/2) (by norm_num) (by norm_num) 0
      linarith
    linarith
  have r1 : 1 ≤ 1 / (1 - ν) := by rw [le_div_iff₀ (by linarith)]; linarith
  have r2 : 1 / (1 - ν) ≤ 2 := by rw [div_le_iff₀ (by linarith)]; linarith
  have r3 : 1 / (2 * ν) = 1 / ν / 2 := by rw [div_div, mul_comm]
  have l2 : Real.log 2 < 0.6931471808 := Real.log_two_lt_d9
  have lp0 : 0 ≤ Real.log (2 * Real.pi) := Real.log_nonneg (by linarith [Real.pi_gt_three])
  have lp1 : Real.log (2 * Real.pi) ≤ 2 := by
    rw [Real.log_le_iff_le_exp (by positivity)]
    have := Real.exp_one_gt_d9
    have h3 : Real.exp 2 = Real.exp 1 * Real.exp 1 := by rw [← Real.exp_add]; norm_num
    rw [h3]; nlinarith [Real.pi_lt_d2]
  have lp2 : 1 ≤ Real.log (2 * Real.pi) := by
    rw [Real.le_log_iff_exp_le (by positivity)]
    linarith [Real.exp_one_lt_d9, Real.pi_gt_three]
  rw [b0, r3, abs_le]
  constructor <;> linarith

end Schmid

