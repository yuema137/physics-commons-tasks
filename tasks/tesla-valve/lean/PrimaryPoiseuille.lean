import PrimaryDefinitions
import WeakPoiseuille
import StraightEnergy
import PoiseuilleContinuity
import CellZero
import GradientRecovery

namespace TeslaContinuum
open MeasureTheory

/-- At this concrete positive Reynolds number, every actual finite-energy
steady solution at the prescribed flux has the straight-channel velocity and
pressure gradient. The proof uses the actual weak equations and Poincare. -/
theorem straight_physical_unique (t : ℝ) (f : Flow) (ht : |t|≤1)
    (hf : PhysicalSteady [] (1/100) t f) : SamePhysicalState f (poiseuille t) := by
  have hb := poiseuille_physicalSteady t (1/100)
  let w := subFlow f (poiseuille t)
  have hw : Admissible [] w := admissible_sub [] f (poiseuille t) hf.2.1 hb.2.1
  have he : (∫ z in FluidCell [], GradientEnergy w z)=0 :=
    straight_energy_zero t f ht hf hb
  have hu0 : (∫ z in FluidCell [], (w.u z)^2)=0 := by
    apply le_antisymm
    · have hp := admissible_poincare_u w hw
      rw [he,mul_zero] at hp
      exact hp
    · exact integral_nonneg (fun _ => sq_nonneg _)
  have hv0 : (∫ z in FluidCell [], (w.v z)^2)=0 := by
    apply le_antisymm
    · have hp := admissible_poincare_v w hw
      rw [he,mul_zero] at hp
      exact hp
    · exact integral_nonneg (fun _ => sq_nonneg _)
  have huz := zero_on_strip_of_cell_integral_sq_zero hw.continuous_u hw.periodic_u
    hw.bottom_u hw.top_u hw.integrable_u_sq hu0
  have hvz := zero_on_strip_of_cell_integral_sq_zero hw.continuous_v hw.periodic_v
    hw.bottom_v hw.top_v hw.integrable_v_sq hv0
  have hu : ∀ z ∈ ClosedStrip, f.u z=(poiseuille t).u z := by
    intro z hz
    exact sub_eq_zero.mp (huz z hz)
  have hv : ∀ z ∈ ClosedStrip, f.v z=(poiseuille t).v z := by
    intro z hz
    exact sub_eq_zero.mp (hvz z hz)
  have hcell : MeasurableSet (FluidCell []) := by
    rw [empty_fluid_cell_eq]
    exact measurableSet_Icc.prod measurableSet_Ioo
  have hprobe : (∫ z in FluidCell [], (poiseuille 1).u z) ≠ 0 := by
    rw [poiseuille_cell_flux]
    norm_num
  have hg := same_velocity_same_gradient hcell hf.2.1 hb.2.1 hf.2.2 hb.2.2 hu hv
    (poiseuille_admissible 1) hprobe
  exact ⟨fun z hz => ⟨hu z hz,hv z hz⟩,hg⟩

/-- The primary branch itself, with its full local-uniqueness condition. -/
theorem straight_primary_branch : PrimaryBranch [] (1/100) poiseuille := by
  refine ⟨?_,?_,poiseuille_family_continuous,?_⟩
  · intro t ht
    exact poiseuille_physicalSteady t (1/100)
  · constructor
    · intro z hz
      simp [poiseuille]
    · simp [poiseuille]
  · intro t ht
    refine ⟨1,1,by norm_num,by norm_num,?_⟩
    intro s hs competitor hnear hsteady hclose
    exact straight_physical_unique s competitor (abs_le.mpr hs) hsteady

/-- Complete positive control for the actual submitted primary task. -/
theorem straight_primary_claim : ContinuumClaim [] (1/100) 6 6 6 6 := by
  refine ⟨by norm_num,by norm_num,le_rfl,by norm_num,by norm_num,le_rfl,
    poiseuille,straight_primary_branch,?_,?_,?_,?_⟩ <;> norm_num [poiseuille]

end TeslaContinuum
