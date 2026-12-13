import WeakVelocity

open MeasureTheory
open scoped Topology

namespace TeslaContinuum

/-- Equality of actual velocity fields gives equality of their actual first
derivatives in the fluid. Values of derivative witnesses in solids are unused. -/
theorem admissible_partials_eq {G : Obstacles} {f h : Flow}
    (hf : Admissible G f) (hh : Admissible G h)
    (hu : ∀ z ∈ ClosedStrip, f.u z = h.u z)
    (hv : ∀ z ∈ ClosedStrip, f.v z = h.v z) :
    ∀ z ∈ Fluid G,
      f.ux z = h.ux z ∧ f.uy z = h.uy z ∧
      f.vx z = h.vx z ∧ f.vy z = h.vy z := by
  intro z hz
  have hy : 0 < z.2 ∧ z.2 < 2 := ⟨hz.1, hz.2.1⟩
  have hxu : (fun x : ℝ => h.u (x,z.2)) =ᶠ[𝓝 z.1]
      (fun x : ℝ => f.u (x,z.2)) :=
    Filter.Eventually.of_forall fun x =>
      (hu (x,z.2) ⟨le_of_lt hy.1, le_of_lt hy.2⟩).symm
  have hxv : (fun x : ℝ => h.v (x,z.2)) =ᶠ[𝓝 z.1]
      (fun x : ℝ => f.v (x,z.2)) :=
    Filter.Eventually.of_forall fun x =>
      (hv (x,z.2) ⟨le_of_lt hy.1, le_of_lt hy.2⟩).symm
  have hyu : (fun y : ℝ => h.u (z.1,y)) =ᶠ[𝓝 z.2]
      (fun y : ℝ => f.u (z.1,y)) := by
    filter_upwards [Ioo_mem_nhds hy.1 hy.2] with y hy'
    exact (hu (z.1,y) ⟨le_of_lt hy'.1, le_of_lt hy'.2⟩).symm
  have hyv : (fun y : ℝ => h.v (z.1,y)) =ᶠ[𝓝 z.2]
      (fun y : ℝ => f.v (z.1,y)) := by
    filter_upwards [Ioo_mem_nhds hy.1 hy.2] with y hy'
    exact (hv (z.1,y) ⟨le_of_lt hy'.1, le_of_lt hy'.2⟩).symm
  exact ⟨((hf.partial_ux z hz).congr_of_eventuallyEq hxu).unique (hh.partial_ux z hz),
    ((hf.partial_uy z hz).congr_of_eventuallyEq hyu).unique (hh.partial_uy z hz),
    ((hf.partial_vx z hz).congr_of_eventuallyEq hxv).unique (hh.partial_vx z hz),
    ((hf.partial_vy z hz).congr_of_eventuallyEq hyv).unique (hh.partial_vy z hz)⟩

/-- A genuine nonzero-flux weak-momentum probe recovers the pressure gradient
from the physical velocity, without comparing arbitrary pressure constants. -/
theorem same_velocity_same_gradient {G : Obstacles} {reynolds : ℝ}
    {f h probe : Flow}
    (hcell : MeasurableSet (FluidCell G))
    (hf : Admissible G f) (hh : Admissible G h)
    (mf : WeakMomentum G reynolds f) (mh : WeakMomentum G reynolds h)
    (hu : ∀ z ∈ ClosedStrip, f.u z = h.u z)
    (hv : ∀ z ∈ ClosedStrip, f.v z = h.v z)
    (hp : Admissible G probe)
    (hflux : (∫ z in FluidCell G, probe.u z) ≠ 0) :
    f.gradient = h.gradient := by
  have hd := admissible_partials_eq hf hh hu hv
  have hVisc : (∫ z in FluidCell G, ViscousIntegrand f probe z) =
      (∫ z in FluidCell G, ViscousIntegrand h probe z) := by
    apply setIntegral_congr_fun hcell
    intro z hz
    obtain ⟨hux, huy, hvx, hvy⟩ := hd z hz.1
    simp only [ViscousIntegrand, hux, huy, hvx, hvy]
  have hRot : (∫ z in FluidCell G, RotationalIntegrand f probe z) =
      (∫ z in FluidCell G, RotationalIntegrand h probe z) := by
    apply setIntegral_congr_fun hcell
    intro z hz
    obtain ⟨_, huy, hvx, _⟩ := hd z hz.1
    have hs : z ∈ ClosedStrip := ⟨le_of_lt hz.1.1, le_of_lt hz.1.2.1⟩
    simp only [RotationalIntegrand, huy, hvx, hu z hs, hv z hs]
  have heq : f.gradient * (∫ z in FluidCell G, probe.u z) =
      h.gradient * (∫ z in FluidCell G, probe.u z) := by
    rw [← mf.momentum probe hp, ← mh.momentum probe hp, hVisc, hRot]
  exact mul_right_cancel₀ hflux heq

end TeslaContinuum
