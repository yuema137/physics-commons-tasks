import ChannelPoincare
import Definitions
import Mathlib.MeasureTheory.Integral.Prod

namespace TeslaContinuum
open MeasureTheory Set

abbrev EmptyRectangle : Set Point := Icc (0:ℝ) 4 ×ˢ Ioo (0:ℝ) 2

theorem empty_fluid_cell_rectangle : FluidCell [] = EmptyRectangle := by
  ext z
  simp [FluidCell, Fluid, Solid, EmptyRectangle, and_assoc, and_left_comm, and_comm]

/-- Lift the actual one-dimensional vertical estimate through Fubini. -/
theorem rectangle_poincare_sq (F D : Point → ℝ)
    (hc : ∀ x ∈ Icc (0:ℝ) 4, ContinuousOn (fun y => F (x,y)) (Icc 0 2))
    (hd : ∀ x ∈ Icc (0:ℝ) 4, ∀ y ∈ Ioo (0:ℝ) 2,
      HasDerivAt (fun y => F (x,y)) (D (x,y)) y)
    (hz : ∀ x ∈ Icc (0:ℝ) 4, F (x,0)=0)
    (hFi : IntegrableOn (fun z => (F z)^2) EmptyRectangle)
    (hDi : IntegrableOn (fun z => (D z)^2) EmptyRectangle) :
    (∫ z in EmptyRectangle, (F z)^2) ≤ 4*(∫ z in EmptyRectangle, (D z)^2) := by
  let μ : Measure ℝ := volume.restrict (Icc 0 4)
  let ν : Measure ℝ := volume.restrict (Ioo 0 2)
  have hFp : Integrable (fun z : Point => (F z)^2) (μ.prod ν) := by
    simpa only [μ, ν, Measure.prod_restrict, ← Measure.volume_eq_prod, IntegrableOn,
      EmptyRectangle] using hFi
  have hDp : Integrable (fun z : Point => (D z)^2) (μ.prod ν) := by
    simpa only [μ, ν, Measure.prod_restrict, ← Measure.volume_eq_prod, IntegrableOn,
      EmptyRectangle] using hDi
  have hslice : ∀ᵐ x ∂μ,
      (∫ y, (F (x,y))^2 ∂ν) ≤ 4*(∫ y, (D (x,y))^2 ∂ν) := by
    filter_upwards [hDp.prod_right_ae, ae_restrict_mem measurableSet_Icc] with x hdx hx
    have heq : (fun y => (deriv (fun y => F (x,y)) y)^2) =ᵐ[ν]
        (fun y => (D (x,y))^2) := by
      filter_upwards [ae_restrict_mem measurableSet_Ioo] with y hy
      rw [(hd x hx y hy).deriv]
    have hd2 : IntervalIntegrable (fun y => (deriv (fun y => F (x,y)) y)^2) volume 0 2 :=
      (intervalIntegrable_iff_integrableOn_Ioo_of_le (by norm_num : (0:ℝ)≤2)).2
        (hdx.congr heq.symm)
    have hp := interval_poincare_sq (fun y => F (x,y)) (hc x hx)
      (fun y hy => (hd x hx y hy).differentiableAt.differentiableWithinAt) (hz x hx) hd2
    simp only [intervalIntegral.integral_of_le (by norm_num : (0:ℝ)≤2),
      integral_Ioc_eq_integral_Ioo] at hp
    rw [integral_congr_ae heq] at hp
    exact hp
  have hint := integral_mono_ae hFp.integral_prod_left
    (hDp.integral_prod_left.const_mul 4) hslice
  rw [integral_const_mul] at hint
  have hpair : (∫ z, (F z)^2 ∂μ.prod ν) ≤ 4*(∫ z, (D z)^2 ∂μ.prod ν) := by
    rw [integral_prod _ hFp, integral_prod _ hDp]
    exact hint
  simpa only [μ, ν, Measure.prod_restrict,
    ← Measure.volume_eq_prod, EmptyRectangle] using hpair

/-- The cell integral of a field with constant section flux. -/
theorem rectangle_integral_of_flux (F : Point → ℝ) (t : ℝ)
    (hFi : IntegrableOn F EmptyRectangle)
    (hflux : ∀ x : ℝ, (∫ y in (0:ℝ)..2, F (x,y))=t) :
    (∫ z in EmptyRectangle, F z)=4*t := by
  rw [EmptyRectangle, Measure.volume_eq_prod, setIntegral_prod _ hFi]
  have hsection : ∀ x : ℝ, (∫ y in Ioo (0:ℝ) 2, F (x,y))=t := by
    intro x
    simpa only [intervalIntegral.integral_of_le (by norm_num : (0:ℝ)≤2),
      integral_Ioc_eq_integral_Ioo] using hflux x
  simp_rw [hsection]
  norm_num

end TeslaContinuum
