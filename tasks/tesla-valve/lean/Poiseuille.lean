import Definitions
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace TeslaContinuum

noncomputable def poiseuille (s : ℝ) : Flow where
  u := fun z => s * (3/4) * z.2 * (2-z.2)
  v := fun _ => 0
  pressure := fun _ => 0
  ux := fun _ => 0
  uy := fun z => s * (3/4) * (2-2*z.2)
  vx := fun _ => 0
  vy := fun _ => 0
  uxx := fun _ => 0
  uyy := fun _ => s * (-(3/2))
  vxx := fun _ => 0
  vyy := fun _ => 0
  px := fun _ => 0
  py := fun _ => 0
  gradient := s * (3/2)

theorem noSolid (z : Point) : ¬Solid [] z := by
  simp [Solid]

theorem poiseuille_partials (s : ℝ) : PartialDerivatives [] (poiseuille s) := by
  intro z hz
  dsimp [poiseuille]
  have hu : HasDerivAt (fun y : ℝ => s*(3/4)*y*(2-y))
      (s*(3/4)*(2-2*z.2)) z.2 := by
    have h : HasDerivAt (fun y : ℝ => (s*(3/4))*(y*(2-y)))
        ((s*(3/4))*(1*(2-z.2)+z.2*(0-1))) z.2 :=
      HasDerivAt.const_mul (s*(3/4))
        ((hasDerivAt_id z.2).mul
          ((hasDerivAt_const z.2 (2:ℝ)).sub (hasDerivAt_id z.2)))
    have hf : (fun y : ℝ => (s*(3/4))*(y*(2-y))) =
        (fun y : ℝ => s*(3/4)*y*(2-y)) := by funext y; ring
    have hd : (s*(3/4))*(1*(2-z.2)+z.2*(0-1)) = s*(3/4)*(2-2*z.2) := by ring
    rw [hf, hd] at h
    exact h
  have huy : HasDerivAt (fun y : ℝ => s*(3/4)*(2-2*y))
      (s*(-(3/2))) z.2 := by
    have h : HasDerivAt (fun y : ℝ => s*(3/4)*(2-2*y))
        ((s*(3/4))*(0-2*1)) z.2 :=
      HasDerivAt.const_mul (s*(3/4))
        ((hasDerivAt_const z.2 (2:ℝ)).sub
          (HasDerivAt.const_mul (2:ℝ) (hasDerivAt_id z.2)))
    have hd : ((s*(3/4))*(0-2*1)) = s*(-(3/2)) := by ring
    rw [hd] at h
    exact h
  exact ⟨hasDerivAt_const _ _, hu, hasDerivAt_const _ _, hasDerivAt_const _ _,
    hasDerivAt_const _ _, huy, hasDerivAt_const _ _, hasDerivAt_const _ _,
    hasDerivAt_const _ _, hasDerivAt_const _ _⟩

theorem poiseuille_flux (s x : ℝ) :
    (∫ y : ℝ in (0:ℝ)..2, (poiseuille s).u (x,y)) = s := by
  have hfun : (fun y : ℝ => (poiseuille s).u (x,y)) =
      fun y => s*((3/2)*y-(3/4)*y^2) := by
    ext y
    dsimp [poiseuille]
    ring
  rw [hfun, intervalIntegral.integral_const_mul]
  rw [intervalIntegral.integral_sub]
  · rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul,
      integral_id, integral_pow]
    ring
  · apply Continuous.intervalIntegrable
    fun_prop
  · apply Continuous.intervalIntegrable
    fun_prop

theorem poiseuille_steady (s reynolds : ℝ) : ClassicalSteady [] reynolds s (poiseuille s) := by
  unfold ClassicalSteady
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, poiseuille_partials s, ?_, ?_, ?_, poiseuille_flux s, ?_⟩
  · dsimp [poiseuille]; fun_prop
  · dsimp [poiseuille]; fun_prop
  · dsimp [poiseuille]; fun_prop
  · dsimp [poiseuille]; fun_prop
  · dsimp [poiseuille]; fun_prop
  · have hi : MeasureTheory.IntegrableOn
        (fun z : Point => ((poiseuille s).ux z)^2 + ((poiseuille s).uy z)^2 +
          ((poiseuille s).vx z)^2 + ((poiseuille s).vy z)^2)
        (Set.Icc ((0:ℝ), (0:ℝ)) (4,2)) := by
      apply Continuous.integrableOn_Icc
      dsimp [poiseuille]
      fun_prop
    apply hi.mono_set
    intro z hz
    rcases hz with ⟨hz, hx⟩
    rcases hz with ⟨hy0,hy2,_⟩
    exact ⟨⟨hx.1,le_of_lt hy0⟩,⟨hx.2,le_of_lt hy2⟩⟩
  · simp [poiseuille]
  · intro z
    simp [poiseuille]
  · intro x
    simp [poiseuille]
  · intro z hz
    exact False.elim (noSolid z hz)
  · intro z hz
    dsimp [poiseuille]
    constructor
    · ring
    constructor <;> ring

theorem straightClaim (reynolds : ℝ) (hRe : 0 < reynolds) :
    EndpointClaim [] reynolds 6 6 6 6 := by
  refine ⟨hRe, by norm_num, le_rfl, by norm_num, by norm_num, le_rfl,
    poiseuille 1, poiseuille (-1), poiseuille_steady 1 reynolds,
    poiseuille_steady (-1) reynolds, ?_, ?_, ?_, ?_⟩ <;>
    norm_num [poiseuille]

end TeslaContinuum
