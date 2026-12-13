import Challenge
import Mathlib.Tactic

-- The no-hole case is a known model control. The conjecture itself has 0<a<1.
theorem knownDiskKernel (t : ℝ) :
    VanDerPauw.G 0 t = Real.sin (Real.pi * t) := by
  simp [VanDerPauw.G]

theorem knownDiskResponse :
    VanDerPauw.response 0 (1 / 4) (1 / 2) (3 / 4) = 1 := by
  unfold VanDerPauw.response
  simp only [knownDiskKernel]
  have h₁ : Real.pi * (1 / 4 : ℝ) = Real.pi / 4 := by ring
  have h₂ : Real.pi * (1 / 2 : ℝ) = Real.pi / 2 := by ring
  have h₃ : Real.pi * (3 / 4 : ℝ) = Real.pi - Real.pi / 4 := by ring
  norm_num only at *
  rw [h₁, h₂, h₃, Real.sin_pi_sub, Real.sin_pi_div_four, Real.sin_pi_div_two]
  nlinarith [Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)]

#print axioms knownDiskKernel
#print axioms knownDiskResponse
