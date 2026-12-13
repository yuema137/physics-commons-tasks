import EnergyZero
import Mathlib.Algebra.Field.Periodic
import Mathlib.Topology.Order.DenselyOrdered
import Mathlib.Topology.Constructions.SumProd

namespace TeslaContinuum

open MeasureTheory

/-- The empty-obstacle cell is the full channel rectangle, excluding its walls. -/
theorem empty_fluid_cell_eq :
    FluidCell [] = Set.Icc (0:ℝ) 4 ×ˢ Set.Ioo (0:ℝ) 2 := by
  ext z
  simp [FluidCell, Fluid, Solid, Set.mem_prod, and_assoc, and_left_comm, and_comm]

/-- Every point in the channel cell is a limit of its interior points. -/
theorem empty_fluid_cell_subset_closure_interior :
    FluidCell [] ⊆ closure (interior (FluidCell [])) := by
  have hopen : IsOpen (Set.Ioo (0:ℝ) 4 ×ˢ Set.Ioo (0:ℝ) 2) :=
    isOpen_Ioo.prod isOpen_Ioo
  have hsub : Set.Ioo (0:ℝ) 4 ×ˢ Set.Ioo (0:ℝ) 2 ⊆ FluidCell [] := by
    rw [empty_fluid_cell_eq]
    intro z hz
    exact ⟨⟨le_of_lt hz.1.1, le_of_lt hz.1.2⟩, hz.2⟩
  have hint := hopen.subset_interior_iff.mpr hsub
  intro z hz
  apply closure_mono hint
  rw [closure_prod_eq, closure_Ioo (by norm_num : (0:ℝ) ≠ 4),
    closure_Ioo (by norm_num : (0:ℝ) ≠ 2)]
  rw [empty_fluid_cell_eq] at hz
  exact ⟨hz.1, ⟨le_of_lt hz.2.1, le_of_lt hz.2.2⟩⟩

/-- Periodicity extends zero L² energy on one cell to pointwise zero throughout
 the channel; the two walls are handled by the stated no-slip values. -/
theorem zero_on_strip_of_cell_integral_sq_zero {f : Point → ℝ}
    (hf : ContinuousOn f ClosedStrip)
    (hperiod : ∀ z : Point, f (z.1+4,z.2)=f z)
    (hwall0 : ∀ x : ℝ, f (x,0)=0)
    (hwall2 : ∀ x : ℝ, f (x,2)=0)
    (hi : IntegrableOn (fun z => (f z)^2) (FluidCell []))
    (hz : (∫ z in FluidCell [], (f z)^2) = 0) :
    ∀ z ∈ ClosedStrip, f z=0 := by
  have hfcell : ContinuousOn f (FluidCell []) := hf.mono (by
    intro z hz'
    rw [empty_fluid_cell_eq] at hz'
    exact ⟨le_of_lt hz'.2.1, le_of_lt hz'.2.2⟩)
  have hzero := eqOn_zero_of_integral_sq_zero hfcell hi hz
    empty_fluid_cell_subset_closure_interior
  intro z hstrip
  by_cases hy0 : z.2=0
  · change f (z.1,z.2)=0
    rw [hy0]
    exact hwall0 z.1
  by_cases hy2 : z.2=2
  · change f (z.1,z.2)=0
    rw [hy2]
    exact hwall2 z.1
  have hy0p : 0 < z.2 := lt_of_le_of_ne hstrip.1 (Ne.symm hy0)
  have hy2p : z.2 < 2 := lt_of_le_of_ne hstrip.2 hy2
  have hp : Function.Periodic (fun x : ℝ => f (x,z.2)) 4 := by
    intro x
    exact hperiod (x,z.2)
  rcases hp.exists_mem_Ico₀ (by norm_num : 0 < (4:ℝ)) z.1 with ⟨x,hx,heq⟩
  have hmem : (x,z.2) ∈ FluidCell [] := by
    rw [empty_fluid_cell_eq]
    exact ⟨⟨hx.1, le_of_lt hx.2⟩, hy0p, hy2p⟩
  exact heq.trans (hzero hmem)

end TeslaContinuum
