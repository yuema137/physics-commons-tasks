import Mathlib.MeasureTheory.Function.L2Space
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.Calculus.FDeriv.Measurable
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A vertical channel Poincare estimate requiring continuity at the wall,
not continuity of the derivative there. -/
namespace TeslaContinuum
open MeasureTheory Set
open scoped Interval

/-- A coarse height-two Poincare inequality. Only the lower-wall value is needed. -/
theorem interval_poincare_sq (f : ℝ → ℝ)
    (hc : ContinuousOn f (Icc 0 2))
    (hd : DifferentiableOn ℝ f (Ioo 0 2))
    (hzero : f 0 = 0)
    (hd2 : IntervalIntegrable (fun y => (deriv f y)^2) volume 0 2) :
    (∫ y in (0:ℝ)..2, (f y)^2) ≤
      4 * (∫ y in (0:ℝ)..2, (deriv f y)^2) := by
  have h02 : (0:ℝ) ≤ 2 := by norm_num
  let μ : Measure ℝ := volume.restrict (Ioc 0 2)
  haveI : IsFiniteMeasure μ := ⟨by simp [μ]⟩
  have hdmem : MemLp (deriv f) 2 μ :=
    (memLp_two_iff_integrable_sq (aestronglyMeasurable_deriv f μ)).2 hd2.1
  have hdi : IntervalIntegrable (deriv f) volume 0 2 :=
    (intervalIntegrable_iff_integrableOn_Ioc_of_le h02).2 (hdmem.integrable (by norm_num))
  have hfi : IntervalIntegrable (fun y => (f y)^2) volume 0 2 :=
    (hc.pow 2).intervalIntegrable_of_Icc h02
  have hpoint : ∀ y ∈ Icc (0:ℝ) 2,
      (f y)^2 ≤ 2 * (∫ z in (0:ℝ)..2, (deriv f z)^2) := by
    intro y hy
    have hderiv : ∀ z ∈ Ioo (0:ℝ) y, HasDerivAt f (deriv f z) z := by
      intro z hz
      exact hd.hasDerivAt (Ioo_mem_nhds hz.1 (hz.2.trans_le hy.2))
    have hset : uIcc (0:ℝ) y ⊆ uIcc (0:ℝ) 2 := by
      rw [uIcc_of_le hy.1, uIcc_of_le h02]
      exact Icc_subset_Icc le_rfl hy.2
    have hdiy : IntervalIntegrable (deriv f) volume 0 y := hdi.mono_set hset
    have hd2y : IntervalIntegrable (fun z => (deriv f z)^2) volume 0 y := hd2.mono_set hset
    have hsub := intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hy.1
      (hc.mono (Icc_subset_Icc le_rfl hy.2)) hderiv hdiy
    have hyoung : ∀ z : ℝ, f y * deriv f z ≤ (f y)^2 / 4 + (deriv f z)^2 := by
      intro z
      nlinarith [sq_nonneg (f y / 2 - deriv f z)]
    have hint := intervalIntegral.integral_mono_on hy.1
      (hdiy.const_mul (f y)) ((intervalIntegrable_const).add hd2y)
      (fun z _ => hyoung z)
    rw [intervalIntegral.integral_const_mul, hsub, hzero, sub_zero,
      intervalIntegral.integral_add intervalIntegrable_const hd2y,
      intervalIntegral.integral_const] at hint
    have hmono : (∫ z in (0:ℝ)..y, (deriv f z)^2) ≤
        ∫ z in (0:ℝ)..2, (deriv f z)^2 :=
      intervalIntegral.integral_mono_interval le_rfl hy.1 hy.2
        (Filter.Eventually.of_forall (fun z => sq_nonneg (deriv f z))) hd2
    have hlen : (y - 0) * ((f y)^2 / 4) ≤ (f y)^2 / 2 := by
      nlinarith [sq_nonneg (f y), mul_nonneg (sub_nonneg.mpr hy.2) (sq_nonneg (f y))]
    simp only [smul_eq_mul, sub_zero] at hint
    nlinarith
  have hbound := intervalIntegral.integral_mono_on h02 hfi intervalIntegrable_const hpoint
  simp only [intervalIntegral.integral_const, sub_zero, smul_eq_mul] at hbound
  nlinarith

end TeslaContinuum
