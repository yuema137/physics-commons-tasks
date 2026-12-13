import VelocityDifference
import Mathlib.Tactic.Ring

namespace TeslaContinuum

def GradientEnergy (w : Flow) (z : Point) : ℝ :=
  (w.ux z)^2+(w.uy z)^2+(w.vx z)^2+(w.vy z)^2

def CrossIntegrand (base w : Flow) (z : Point) : ℝ :=
  base.u z*(w.vx z-w.uy z)*w.v z

theorem integrable_gradient_energy (G : Obstacles) (w : Flow)
    (hw : Admissible G w) :
    MeasureTheory.IntegrableOn (GradientEnergy w) (FluidCell G) :=
  ((hw.integrable_ux_sq.add hw.integrable_uy_sq).add hw.integrable_vx_sq).add
    hw.integrable_vy_sq

theorem viscous_difference_pointwise (f h : Flow) (z : Point) :
    ViscousIntegrand f (subFlow f h) z-ViscousIntegrand h (subFlow f h) z =
      GradientEnergy (subFlow f h) z := by
  dsimp [ViscousIntegrand,GradientEnergy,subFlow]
  ring

theorem rotational_difference_pointwise (f h : Flow) (z : Point) (hh : h.v z=0) :
    RotationalIntegrand f (subFlow f h) z-RotationalIntegrand h (subFlow f h) z =
      CrossIntegrand h (subFlow f h) z := by
  dsimp [RotationalIntegrand,CrossIntegrand,subFlow]
  rw [hh]
  ring

theorem integrable_cross (G : Obstacles) (R : ℝ) (f h : Flow)
    (hf : Admissible G f) (hh : Admissible G h)
    (hfM : WeakMomentum G R f) (hhM : WeakMomentum G R h)
    (hhorizontal : ∀ z : Point, h.v z=0) :
    MeasureTheory.IntegrableOn (CrossIntegrand h (subFlow f h)) (FluidCell G) := by
  have hw := admissible_sub G f h hf hh
  apply ((hfM.integrable_rotational _ hw).sub (hhM.integrable_rotational _ hw)).congr
  filter_upwards [] with z
  exact rotational_difference_pointwise f h z (hhorizontal z)

/-- This identity follows from the actual two weak momentum equations, tested
against their admissible velocity difference. No energy law is assumed. -/
theorem relative_energy_identity (G : Obstacles) (R : ℝ) (f h : Flow)
    (hf : Admissible G f) (hh : Admissible G h)
    (hfM : WeakMomentum G R f) (hhM : WeakMomentum G R h)
    (hhorizontal : ∀ z : Point, h.v z=0)
    (hflux : (∫ z in FluidCell G, (subFlow f h).u z)=0) :
    (∫ z in FluidCell G, GradientEnergy (subFlow f h) z) +
      R*(∫ z in FluidCell G, CrossIntegrand h (subFlow f h) z)=0 := by
  have hw := admissible_sub G f h hf hh
  have hfe := hfM.momentum (subFlow f h) hw
  have hhe := hhM.momentum (subFlow f h) hw
  rw [hflux,mul_zero] at hfe hhe
  have hv : (∫ z in FluidCell G, GradientEnergy (subFlow f h) z) =
      (∫ z in FluidCell G, ViscousIntegrand f (subFlow f h) z)-
      (∫ z in FluidCell G, ViscousIntegrand h (subFlow f h) z) := by
    rw [←MeasureTheory.integral_sub
      (hfM.integrable_viscous _ hw) (hhM.integrable_viscous _ hw)]
    apply MeasureTheory.integral_congr_ae
    filter_upwards [] with z
    exact (viscous_difference_pointwise f h z).symm
  have hc : (∫ z in FluidCell G, CrossIntegrand h (subFlow f h) z) =
      (∫ z in FluidCell G, RotationalIntegrand f (subFlow f h) z)-
      (∫ z in FluidCell G, RotationalIntegrand h (subFlow f h) z) := by
    rw [←MeasureTheory.integral_sub
      (hfM.integrable_rotational _ hw) (hhM.integrable_rotational _ hw)]
    apply MeasureTheory.integral_congr_ae
    filter_upwards [] with z
    exact (rotational_difference_pointwise f h z (hhorizontal z)).symm
  rw [hv,hc]
  linarith

end TeslaContinuum
