import Definitions
import Mathlib.MeasureTheory.Measure.OpenPos
import Mathlib.MeasureTheory.Measure.Haar.Basic
import Mathlib.Tactic.NormNum

open MeasureTheory

namespace TeslaContinuum

/-- A continuous field with zero squared integral vanishes everywhere on a
region whose interior is dense in that region. -/
theorem eqOn_zero_of_integral_sq_zero
    {f : Point → ℝ} {s : Set Point}
    (hf : ContinuousOn f s)
    (hi : IntegrableOn (fun z => (f z)^2) s)
    (hz : (∫ z in s, (f z)^2) = 0)
    (hs : s ⊆ closure (interior s)) :
    Set.EqOn f (fun _ => 0) s := by
  have hae : (fun z => (f z)^2) =ᵐ[volume.restrict s] (fun _ => 0) :=
    (integral_eq_zero_iff_of_nonneg (fun z => sq_nonneg (f z)) hi).mp hz
  have hzero : f =ᵐ[volume.restrict s] (fun _ => 0) := by
    filter_upwards [hae] with z h
    exact (sq_eq_zero_iff).mp h
  exact Measure.eqOn_of_ae_eq hzero hf continuousOn_const hs

end TeslaContinuum
