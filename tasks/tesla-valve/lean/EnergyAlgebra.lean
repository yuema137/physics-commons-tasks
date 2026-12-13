import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace TeslaContinuum

/-- With a horizontal base velocity, testing the difference of the rotational
convection terms against the velocity difference cancels the quadratic terms. -/
theorem rotational_difference (baseCurl differenceCurl B a b : ℝ) :
    (baseCurl + differenceCurl) * (-b*a + (B+a)*b) -
      baseCurl * (B*b) = differenceCurl * B * b := by
  ring

/-- A deliberately loose bound for the normalized Poiseuille profile. -/
theorem poiseuille_profile_abs_le_one (t y : ℝ)
    (ht : |t| ≤ 1) (hy0 : 0 ≤ y) (hy2 : y ≤ 2) :
    |(3/4 : ℝ)*t*y*(2-y)| ≤ 1 := by
  have htlo := (abs_le.mp ht).1
  have hthi := (abs_le.mp ht).2
  have hq0 : 0 ≤ y*(2-y) := mul_nonneg hy0 (by linarith)
  have hq1 : y*(2-y) ≤ 1 := by nlinarith [sq_nonneg (y-1)]
  have hlo := mul_le_mul_of_nonneg_right htlo hq0
  have hhi := mul_le_mul_of_nonneg_right hthi hq0
  rw [abs_le]
  constructor <;> nlinarith


end TeslaContinuum
