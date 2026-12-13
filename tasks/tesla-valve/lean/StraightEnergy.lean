import RelativeEnergy
import Poiseuille
import ChannelPoincareLift
import RotationalCoercivity
import EnergyAlgebra

namespace TeslaContinuum
open MeasureTheory Set

theorem emptycell_poincare_sq (F D : Point → ℝ)
    (hc : ContinuousOn F ClosedStrip)
    (hd : ∀ z ∈ Fluid [], HasDerivAt (fun y => F (z.1,y)) (D z) z.2)
    (hz : ∀ x : ℝ, F (x,0)=0)
    (hFi : IntegrableOn (fun z => (F z)^2) (FluidCell []))
    (hDi : IntegrableOn (fun z => (D z)^2) (FluidCell [])) :
    (∫ z in FluidCell [], (F z)^2) ≤ 4*(∫ z in FluidCell [], (D z)^2) := by
  rw [empty_fluid_cell_rectangle] at hFi hDi ⊢
  apply rectangle_poincare_sq F D _ _ (fun x _ => hz x) hFi hDi
  · intro x hx
    have hmap : Continuous (fun y : ℝ => (x,y)) := by fun_prop
    apply hc.comp hmap.continuousOn
    intro y hy
    exact hy
  · intro x hx y hy
    exact hd (x,y) ⟨hy.1,hy.2,by simp [Solid]⟩

theorem admissible_poincare_u (w : Flow) (hw : Admissible [] w) :
    (∫ z in FluidCell [], (w.u z)^2) ≤ 4*(∫ z in FluidCell [], GradientEnergy w z) := by
  have hp := emptycell_poincare_sq w.u w.uy hw.continuous_u hw.partial_uy hw.bottom_u
    hw.integrable_u_sq hw.integrable_uy_sq
  have hm : (∫ z in FluidCell [], (w.uy z)^2) ≤
      (∫ z in FluidCell [], GradientEnergy w z) := by
    apply integral_mono hw.integrable_uy_sq (integrable_gradient_energy [] w hw)
    intro z
    dsimp [GradientEnergy]
    nlinarith [sq_nonneg (w.ux z),sq_nonneg (w.vx z),sq_nonneg (w.vy z)]
  linarith

theorem admissible_poincare_v (w : Flow) (hw : Admissible [] w) :
    (∫ z in FluidCell [], (w.v z)^2) ≤ 4*(∫ z in FluidCell [], GradientEnergy w z) := by
  have hp := emptycell_poincare_sq w.v w.vy hw.continuous_v hw.partial_vy hw.bottom_v
    hw.integrable_v_sq hw.integrable_vy_sq
  have hm : (∫ z in FluidCell [], (w.vy z)^2) ≤
      (∫ z in FluidCell [], GradientEnergy w z) := by
    apply integral_mono hw.integrable_vy_sq (integrable_gradient_energy [] w hw)
    intro z
    dsimp [GradientEnergy]
    nlinarith [sq_nonneg (w.ux z),sq_nonneg (w.uy z),sq_nonneg (w.vx z)]
  linarith

theorem classical_cell_flux (R t : ℝ) (f : Flow)
    (hc : ClassicalSteady [] R t f) (ha : Admissible [] f) :
    (∫ z in FluidCell [], f.u z)=4*t := by
  rcases hc with ⟨_,_,_,_,_,_,_,_,_,_,_,hflux,_⟩
  rw [empty_fluid_cell_rectangle]
  apply rectangle_integral_of_flux f.u t _ hflux
  simpa only [←empty_fluid_cell_rectangle] using ha.integrable_u

/-- Genuine small-Re uniqueness begins with zero energy of the difference,
derived from the weak equations and the proved vertical Poincare inequality. -/
theorem straight_energy_zero (t : ℝ) (f : Flow) (ht : |t|≤1)
    (hf : PhysicalSteady [] (1/100) t f)
    (hbase : PhysicalSteady [] (1/100) t (poiseuille t)) :
    (∫ z in FluidCell [], GradientEnergy (subFlow f (poiseuille t)) z)=0 := by
  let w := subFlow f (poiseuille t)
  have hw : Admissible [] w := admissible_sub [] f (poiseuille t) hf.2.1 hbase.2.1
  have hflux : (∫ z in FluidCell [], w.u z)=0 := by
    change (∫ z in FluidCell [], f.u z-(poiseuille t).u z)=0
    rw [integral_sub hf.2.1.integrable_u hbase.2.1.integrable_u,
      classical_cell_flux _ _ _ hf.1 hf.2.1,
      classical_cell_flux _ _ _ hbase.1 hbase.2.1,sub_self]
  have hidentity := relative_energy_identity [] (1/100) f (poiseuille t)
    hf.2.1 hbase.2.1 hf.2.2 hbase.2.2 (by intro z; rfl) hflux
  have hC := integrable_cross [] (1/100) f (poiseuille t)
    hf.2.1 hbase.2.1 hf.2.2 hbase.2.2 (by intro z; rfl)
  have hB : ∀ᵐ z ∂volume.restrict (FluidCell []), |(poiseuille t).u z|≤1 := by
    have hs : MeasurableSet (FluidCell []) := by
      rw [empty_fluid_cell_rectangle]
      exact measurableSet_Icc.prod measurableSet_Ioo
    filter_upwards [ae_restrict_mem hs] with z hz
    have hy := hz.1
    have heq : (poiseuille t).u z=(3/4)*t*z.2*(2-z.2) := by dsimp [poiseuille]; ring
    rw [heq]
    exact poiseuille_profile_abs_le_one t z.2 ht (le_of_lt hy.1) (le_of_lt hy.2.1)
  exact integral_energy_zero_at_one_hundredth (volume.restrict (FluidCell []))
    (poiseuille t).u w.ux w.uy w.vx w.vy w.v
    (integrable_gradient_energy [] w hw) hw.integrable_v_sq hC hB
    (admissible_poincare_v w hw) hidentity

end TeslaContinuum
