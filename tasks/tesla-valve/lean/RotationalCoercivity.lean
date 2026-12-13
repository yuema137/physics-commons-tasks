import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Linarith

/-! Elementary coercivity estimates for the straight-channel reference flow.
Every quantity below is an actual integral. Poincare's estimate and the energy
identity are explicit hypotheses, to be established separately from the PDE. -/
namespace TeslaContinuum

open MeasureTheory

/-- A pointwise Young bound for the rotational convection difference. -/
theorem rotational_young_bound (B a b c d v : ℝ) (hB : |B| ≤ 1) :
    |B * (c-b) * v| ≤ a^2+b^2+c^2+d^2+v^2/2 := by
  calc
    |B * (c-b) * v| = |B| * |(c-b)*v| := by
      rw [mul_assoc, abs_mul]
    _ ≤ |(c-b)*v| := by
      calc
        |B| * |(c-b)*v| ≤ 1 * |(c-b)*v| :=
          mul_le_mul_of_nonneg_right hB (abs_nonneg _)
        _ = _ := one_mul _
    _ ≤ a^2+b^2+c^2+d^2+v^2/2 := by
      apply abs_le.mpr
      constructor <;> nlinarith [sq_nonneg (c-b-v), sq_nonneg (c-b+v),
        sq_nonneg (b+c), sq_nonneg a, sq_nonneg d]

variable {α : Type*} [MeasurableSpace α]

/-- The energy majorant also proves the rotational term is integrable. -/
theorem rotational_integrable (μ : Measure α) (B a b c d v : α → ℝ)
    (hE : Integrable (fun z => (a z)^2+(b z)^2+(c z)^2+(d z)^2) μ)
    (hv : Integrable (fun z => (v z)^2) μ)
    (hm : AEStronglyMeasurable (fun z => B z*(c z-b z)*v z) μ)
    (hB : ∀ᵐ z ∂μ, |B z| ≤ 1) :
    Integrable (fun z => B z*(c z-b z)*v z) μ := by
  apply (hE.add (hv.div_const 2)).mono' hm
  filter_upwards [hB] with z hz
  simpa only [Real.norm_eq_abs, Pi.add_apply] using
    rotational_young_bound (B z) (a z) (b z) (c z) (d z) (v z) hz

/-- Integrating the actual Young bound and vertical Poincare estimate gives
an explicit bound on the signed rotational energy term. -/
theorem integral_rotational_bound (μ : Measure α) (B a b c d v : α → ℝ)
    (hE : Integrable (fun z => (a z)^2+(b z)^2+(c z)^2+(d z)^2) μ)
    (hv : Integrable (fun z => (v z)^2) μ)
    (hC : Integrable (fun z => B z*(c z-b z)*v z) μ)
    (hB : ∀ᵐ z ∂μ, |B z| ≤ 1)
    (hP : (∫ z, (v z)^2 ∂μ) ≤
      4*(∫ z, (a z)^2+(b z)^2+(c z)^2+(d z)^2 ∂μ)) :
    |∫ z, B z*(c z-b z)*v z ∂μ| ≤
      3*(∫ z, (a z)^2+(b z)^2+(c z)^2+(d z)^2 ∂μ) := by
  have hmajorant := hE.add (hv.div_const 2)
  have hpoint : (fun z => |B z*(c z-b z)*v z|) ≤ᵐ[μ]
      (fun z => (a z)^2+(b z)^2+(c z)^2+(d z)^2+(v z)^2/2) := by
    filter_upwards [hB] with z hz
    exact rotational_young_bound (B z) (a z) (b z) (c z) (d z) (v z) hz
  have h := integral_mono_ae hC.abs hmajorant hpoint
  change (∫ z, |B z*(c z-b z)*v z| ∂μ) ≤
    (∫ z, (a z)^2+(b z)^2+(c z)^2+(d z)^2+(v z)^2/2 ∂μ) at h
  rw [integral_add hE (hv.div_const 2), integral_div] at h
  have hnorm := abs_integral_le_integral_abs (f := fun z => B z*(c z-b z)*v z) (μ := μ)
  linarith

/-- The scalar small-Re step uses no unproved uniqueness assertion. -/
theorem energy_zero_of_small_reynolds (E C R : ℝ) (hE : 0 ≤ E)
    (hR : 0 ≤ R) (hsmall : 3*R < 1) (hC : |C| ≤ 3*E)
    (henergy : E + R*C = 0) : E = 0 := by
  have hlow : -(3*E) ≤ C := (abs_le.mp hC).1
  have hmul := mul_le_mul_of_nonneg_left hlow hR
  have hcoerce : (1-3*R)*E ≤ 0 := by nlinarith
  have hpos : 0 < 1-3*R := by linarith
  have : E ≤ 0 := by
    by_contra hn
    have hEp : 0 < E := lt_of_not_ge hn
    have := mul_pos hpos hEp
    linarith
  exact le_antisymm this hE

/-- Convenient exact baseline Reynolds parameter. -/
theorem energy_zero_at_one_hundredth (E C : ℝ) (hE : 0 ≤ E)
    (hC : |C| ≤ 3*E) (henergy : E + (1/100:ℝ)*C = 0) : E = 0 := by
  exact energy_zero_of_small_reynolds E C (1/100) hE (by norm_num)
    (by norm_num) hC henergy

/-- Direct integral corollary for the small-Re channel energy identity. -/
theorem integral_energy_zero_at_one_hundredth (μ : Measure α) (B a b c d v : α → ℝ)
    (hE : Integrable (fun z => (a z)^2+(b z)^2+(c z)^2+(d z)^2) μ)
    (hv : Integrable (fun z => (v z)^2) μ)
    (hC : Integrable (fun z => B z*(c z-b z)*v z) μ)
    (hB : ∀ᵐ z ∂μ, |B z| ≤ 1)
    (hP : (∫ z, (v z)^2 ∂μ) ≤
      4*(∫ z, (a z)^2+(b z)^2+(c z)^2+(d z)^2 ∂μ))
    (hidentity : (∫ z, (a z)^2+(b z)^2+(c z)^2+(d z)^2 ∂μ) +
      (1/100:ℝ)*(∫ z, B z*(c z-b z)*v z ∂μ) = 0) :
    (∫ z, (a z)^2+(b z)^2+(c z)^2+(d z)^2 ∂μ) = 0 := by
  apply energy_zero_at_one_hundredth _ _ _
    (integral_rotational_bound μ B a b c d v hE hv hC hB hP) hidentity
  apply integral_nonneg
  intro z
  exact add_nonneg (add_nonneg (add_nonneg (sq_nonneg _) (sq_nonneg _))
    (sq_nonneg _)) (sq_nonneg _)

end TeslaContinuum
