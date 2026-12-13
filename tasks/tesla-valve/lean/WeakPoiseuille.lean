import WeakVelocity
import Poiseuille
import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace TeslaContinuum
open MeasureTheory Set

def ClosedCell : Set Point := Set.Icc ((0:ℝ),(0:ℝ)) (4,2)

theorem closedCell_prod : ClosedCell = Set.Icc (0:ℝ) 4 ×ˢ Set.Icc (0:ℝ) 2 := by
  ext z
  simp only [ClosedCell, Set.mem_Icc, Set.mem_prod, Prod.le_def]
  tauto

theorem fluidCell_empty_prod : FluidCell [] = Set.Icc (0:ℝ) 4 ×ˢ Set.Ioo (0:ℝ) 2 := by
  ext z
  simp [FluidCell, Fluid, Solid, Set.mem_prod, and_assoc, and_left_comm, and_comm]

theorem fluidCell_empty_ae : FluidCell [] =ᵐ[volume] ClosedCell := by
  rw [fluidCell_empty_prod, closedCell_prod, Measure.volume_eq_prod]
  exact Measure.set_prod_ae_eq Filter.EventuallyEq.rfl Ioo_ae_eq_Icc

theorem integrableOn_cell_of_continuous {f : Point → ℝ} (hf : Continuous f) :
    IntegrableOn f (FluidCell []) := by
  have hi : IntegrableOn f ClosedCell := hf.integrableOn_Icc
  apply hi.mono_set
  intro z hz
  rcases hz with ⟨⟨hy0,hy2,_⟩,hx⟩
  exact ⟨⟨hx.1,le_of_lt hy0⟩,⟨hx.2,le_of_lt hy2⟩⟩

theorem cell_integral_xy (f : Point → ℝ) (hf : Continuous f) :
    (∫ z in FluidCell [], f z) =
      ∫ x in Set.Icc (0:ℝ) 4, ∫ y in Set.Icc (0:ℝ) 2, f (x,y) := by
  rw [MeasureTheory.setIntegral_congr_set fluidCell_empty_ae, closedCell_prod]
  rw [Measure.volume_eq_prod]
  apply MeasureTheory.setIntegral_prod
  rw [← Measure.volume_eq_prod]
  rw [← closedCell_prod]
  exact hf.integrableOn_Icc

theorem cell_integral_yx (f : Point → ℝ) (hf : Continuous f) :
    (∫ z in FluidCell [], f z) =
      ∫ y in Set.Icc (0:ℝ) 2, ∫ x in Set.Icc (0:ℝ) 4, f (x,y) := by
  rw [cell_integral_xy f hf]
  apply MeasureTheory.integral_integral_swap
  rw [Measure.prod_restrict, ← Measure.volume_eq_prod, ← closedCell_prod]
  exact hf.integrableOn_Icc

theorem scalar_horizontal_integral (φ : ScalarTest) (y : ℝ) :
    (∫ x in Set.Icc (0:ℝ) 4, φ.dx (x,y)) = 0 := by
  rw [integral_Icc_eq_integral_Ioc, ← intervalIntegral.integral_of_le (by norm_num : (0:ℝ)≤4)]
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le (by norm_num : (0:ℝ)≤4)
    ((φ.continuous_value.comp (continuous_id.prodMk continuous_const)).continuousOn)
    (fun x _ => φ.derivative_x (x,y))
    ((φ.continuous_dx.comp (continuous_id.prodMk continuous_const)).intervalIntegrable 0 4)]
  have hp := φ.periodic ((0:ℝ),y)
  simpa using sub_eq_zero.mpr hp

theorem poiseuille_cell_flux (t : ℝ) :
    (∫ z in FluidCell [], (poiseuille t).u z) = 4*t := by
  rw [cell_integral_xy _ (by dsimp [poiseuille]; fun_prop)]
  have hy (x : ℝ) : (∫ y in Set.Icc (0:ℝ) 2, (poiseuille t).u (x,y)) = t := by
    rw [integral_Icc_eq_integral_Ioc, ← intervalIntegral.integral_of_le (by norm_num : (0:ℝ)≤2)]
    exact poiseuille_flux t x
  simp_rw [hy]
  norm_num

theorem poiseuille_vertical_deriv (t x y : ℝ) :
    HasDerivAt (fun a : ℝ => (poiseuille t).u (x,a)) ((poiseuille t).uy (x,y)) y := by
  dsimp [poiseuille]
  have h : HasDerivAt (fun a : ℝ => (t*(3/4))*(a*(2-a)))
      ((t*(3/4))*(1*(2-y)+y*(0-1))) y :=
    HasDerivAt.const_mul (t*(3/4))
      ((hasDerivAt_id y).mul
        ((hasDerivAt_const y (2:ℝ)).sub (hasDerivAt_id y)))
  have hf : (fun a : ℝ => (t*(3/4))*(a*(2-a))) =
      (fun a : ℝ => t*(3/4)*a*(2-a)) := by funext a; ring
  have hd : (t*(3/4))*(1*(2-y)+y*(0-1)) = t*(3/4)*(2-2*y) := by ring
  rw [hf,hd] at h
  exact h

theorem weighted_horizontal_zero (a : ℝ → ℝ) (ha : Continuous a) (φ : ScalarTest) :
    (∫ z in FluidCell [], a z.2*φ.dx z) = 0 := by
  rw [cell_integral_yx (fun z => a z.2*φ.dx z)
    ((ha.comp continuous_snd).mul φ.continuous_dx)]
  have hi (y : ℝ) : (∫ x in Set.Icc (0:ℝ) 4, a y*φ.dx (x,y))=0 := by
    rw [integral_const_mul,scalar_horizontal_integral]
    ring
  simp_rw [hi]
  simp

theorem poiseuille_vertical_ibp (t : ℝ) (φ : ScalarTest) :
    (∫ z in FluidCell [], (poiseuille t).u z*φ.dy z) =
      -(∫ z in FluidCell [], (poiseuille t).uy z*φ.value z) := by
  have hB : Continuous (poiseuille t).u := by dsimp [poiseuille]; fun_prop
  have hD : Continuous (poiseuille t).uy := by dsimp [poiseuille]; fun_prop
  rw [cell_integral_xy (fun z => (poiseuille t).u z*φ.dy z) (hB.mul φ.continuous_dy),
    cell_integral_xy (fun z => (poiseuille t).uy z*φ.value z) (hD.mul φ.continuous_value), ← integral_neg]
  apply setIntegral_congr_fun measurableSet_Icc
  intro x hx
  have hBc : Continuous (fun y : ℝ => (poiseuille t).u (x,y)) :=
    hB.comp (continuous_const.prodMk continuous_id)
  have hDc : Continuous (fun y : ℝ => (poiseuille t).uy (x,y)) :=
    hD.comp (continuous_const.prodMk continuous_id)
  have hPc : Continuous (fun y : ℝ => φ.value (x,y)) :=
    φ.continuous_value.comp (continuous_const.prodMk continuous_id)
  have hQc : Continuous (fun y : ℝ => φ.dy (x,y)) :=
    φ.continuous_dy.comp (continuous_const.prodMk continuous_id)
  have hi := intervalIntegral.integral_deriv_mul_eq_sub_of_hasDerivAt
    (a:=(0:ℝ)) (b:=2) hBc.continuousOn hPc.continuousOn
    (fun y _ => poiseuille_vertical_deriv t x y)
    (fun y _ => φ.derivative_y (x,y))
    (hDc.intervalIntegrable 0 2) (hQc.intervalIntegrable 0 2)
  rw [intervalIntegral.integral_add
    (f:=fun y : ℝ => (poiseuille t).uy (x,y)*φ.value (x,y))
    (g:=fun y : ℝ => (poiseuille t).u (x,y)*φ.dy (x,y))
    ((hDc.mul hPc).intervalIntegrable 0 2)
    ((hBc.mul hQc).intervalIntegrable 0 2)] at hi
  have hb0 : (poiseuille t).u (x,0)=0 := by simp [poiseuille]
  have hb2 : (poiseuille t).u (x,2)=0 := by simp [poiseuille]
  rw [hb0,hb2] at hi
  change (∫ y in Set.Icc (0:ℝ) 2, (poiseuille t).u (x,y)*φ.dy (x,y)) =
    -(∫ y in Set.Icc (0:ℝ) 2, (poiseuille t).uy (x,y)*φ.value (x,y))
  rw [integral_Icc_eq_integral_Ioc, ← intervalIntegral.integral_of_le (by norm_num : (0:ℝ)≤2)]
  rw [integral_Icc_eq_integral_Ioc, ← intervalIntegral.integral_of_le (by norm_num : (0:ℝ)≤2)]
  linarith

theorem poiseuille_admissible (t : ℝ) : Admissible [] (poiseuille t) := by
  have hu : Continuous (poiseuille t).u := by dsimp [poiseuille]; fun_prop
  have huy : Continuous (poiseuille t).uy := by dsimp [poiseuille]; fun_prop
  refine {
    continuous_u := hu.continuousOn
    continuous_v := by dsimp [poiseuille]; fun_prop
    periodic_u := by intro z; simp [poiseuille]
    periodic_v := by intro z; simp [poiseuille]
    bottom_u := by intro x; simp [poiseuille]
    bottom_v := by intro x; simp [poiseuille]
    top_u := by intro x; simp [poiseuille]
    top_v := by intro x; simp [poiseuille]
    solid_u := by intro z hz; exact False.elim (noSolid z hz)
    solid_v := by intro z hz; exact False.elim (noSolid z hz)
    partial_ux := by intro z hz; exact (poiseuille_partials t z hz).1
    partial_uy := by intro z hz; exact (poiseuille_partials t z hz).2.1
    partial_vx := by intro z hz; exact (poiseuille_partials t z hz).2.2.1
    partial_vy := by intro z hz; exact (poiseuille_partials t z hz).2.2.2.1
    integrable_u := integrableOn_cell_of_continuous hu
    integrable_v := integrableOn_cell_of_continuous (by dsimp [poiseuille]; fun_prop)
    integrable_ux := integrableOn_cell_of_continuous (by dsimp [poiseuille]; fun_prop)
    integrable_uy := integrableOn_cell_of_continuous huy
    integrable_vx := integrableOn_cell_of_continuous (by dsimp [poiseuille]; fun_prop)
    integrable_vy := integrableOn_cell_of_continuous (by dsimp [poiseuille]; fun_prop)
    integrable_u_sq := integrableOn_cell_of_continuous (by dsimp [poiseuille]; fun_prop)
    integrable_v_sq := integrableOn_cell_of_continuous (by dsimp [poiseuille]; fun_prop)
    integrable_ux_sq := integrableOn_cell_of_continuous (by dsimp [poiseuille]; fun_prop)
    integrable_uy_sq := integrableOn_cell_of_continuous (by dsimp [poiseuille]; fun_prop)
    integrable_vx_sq := integrableOn_cell_of_continuous (by dsimp [poiseuille]; fun_prop)
    integrable_vy_sq := integrableOn_cell_of_continuous (by dsimp [poiseuille]; fun_prop)
    divergence := by intro z hz; simp [poiseuille]
    weak_ux := ?_
    weak_uy := ?_
    weak_vx := by simp [WeakDerivative,poiseuille]
    weak_vy := by simp [WeakDerivative,poiseuille] }
  · intro φ
    refine ⟨integrableOn_cell_of_continuous (hu.mul φ.continuous_dx), ?_, ?_⟩
    · simp [poiseuille]
    · simpa [poiseuille] using weighted_horizontal_zero
        (fun y : ℝ => t*(3/4)*y*(2-y)) (by fun_prop) φ
  · intro φ
    exact ⟨integrableOn_cell_of_continuous (hu.mul φ.continuous_dy),
      integrableOn_cell_of_continuous (huy.mul φ.continuous_value),
      poiseuille_vertical_ibp t φ⟩

noncomputable def shearScalar (t : ℝ) : ScalarTest where
  value := (poiseuille t).uy
  dx := fun _ => 0
  dy := fun _ => t*(-(3/2))
  continuous_value := by dsimp [poiseuille]; fun_prop
  continuous_dx := continuous_const
  continuous_dy := continuous_const
  derivative_x := by
    intro z
    simpa [poiseuille] using hasDerivAt_const z.1 (t*(3/4)*(2-2*z.2))
  derivative_y := by
    intro z
    dsimp [poiseuille]
    have h : HasDerivAt (fun y : ℝ => t*(3/4)*(2-2*y))
        ((t*(3/4))*(0-2*1)) z.2 :=
      HasDerivAt.const_mul (t*(3/4))
        ((hasDerivAt_const z.2 (2:ℝ)).sub
          (HasDerivAt.const_mul (2:ℝ) (hasDerivAt_id z.2)))
    have hd : (t*(3/4))*(0-2*1)=t*(-(3/2)) := by ring
    rw [hd] at h
    exact h
  periodic := by intro z; simp [poiseuille]

noncomputable def kineticScalar (t : ℝ) : ScalarTest where
  value := fun z => ((poiseuille t).u z)^2/2
  dx := fun _ => 0
  dy := fun z => (poiseuille t).u z*(poiseuille t).uy z
  continuous_value := by dsimp [poiseuille]; fun_prop
  continuous_dx := continuous_const
  continuous_dy := by dsimp [poiseuille]; fun_prop
  derivative_x := by
    intro z
    simpa [poiseuille] using hasDerivAt_const z.1 ((t*(3/4)*z.2*(2-z.2))^2/2)
  derivative_y := by
    intro z
    have h := ((poiseuille_vertical_deriv t z.1 z.2).pow 2).div_const 2
    convert! h using 1 <;> dsimp [poiseuille] <;> ring
  periodic := by intro z; simp [poiseuille]

theorem poiseuille_viscous_work (t : ℝ) (w : Flow) (hw : Admissible [] w) :
    IntegrableOn (ViscousIntegrand (poiseuille t) w) (FluidCell []) ∧
    (∫ z in FluidCell [], ViscousIntegrand (poiseuille t) w z) =
      (poiseuille t).gradient*(∫ z in FluidCell [], w.u z) := by
  have hi := hw.weak_uy (shearScalar t)
  have hleft : (fun z => w.u z*(shearScalar t).dy z) =
      (fun z => (-(t*(3/2)))*w.u z) := by
    funext z
    dsimp [shearScalar]
    ring
  have hright : (fun z => w.uy z*(shearScalar t).value z) =
      ViscousIntegrand (poiseuille t) w := by
    funext z
    dsimp [shearScalar,ViscousIntegrand,poiseuille]
    ring
  refine ⟨?_, ?_⟩
  · rw [← hright]
    exact hi.2.1
  · have he := hi.2.2
    rw [hleft,hright,integral_const_mul] at he
    change (∫ z in FluidCell [], ViscousIntegrand (poiseuille t) w z) =
      (t*(3/2))*(∫ z in FluidCell [], w.u z)
    have heq : -((t*(3/2))*(∫ z in FluidCell [], w.u z)) =
        -(∫ z in FluidCell [], ViscousIntegrand (poiseuille t) w z) := by
      simpa only [neg_mul] using he
    exact (neg_injective heq).symm

theorem poiseuille_rotational_work (t : ℝ) (w : Flow) (hw : Admissible [] w) :
    IntegrableOn (RotationalIntegrand (poiseuille t) w) (FluidCell []) ∧
    (∫ z in FluidCell [], RotationalIntegrand (poiseuille t) w z) = 0 := by
  have hux := hw.weak_ux (kineticScalar t)
  have hvy := hw.weak_vy (kineticScalar t)
  have huz : (∫ z in FluidCell [], w.ux z*(kineticScalar t).value z)=0 := by
    have he : (0:ℝ) = -(∫ z in FluidCell [], w.ux z*(kineticScalar t).value z) := by
      simpa only [kineticScalar, mul_zero, integral_zero] using hux.2.2
    exact neg_eq_zero.mp he.symm
  have hm : MeasurableSet (FluidCell []) := by
    rw [fluidCell_empty_prod]
    exact measurableSet_Icc.prod measurableSet_Ioo
  have hd : (∫ z in FluidCell [], w.vy z*(kineticScalar t).value z) =
      -(∫ z in FluidCell [], w.ux z*(kineticScalar t).value z) := by
    rw [← integral_neg]
    apply setIntegral_congr_fun hm
    intro z hz
    have hzdiv := hw.divergence z hz.1
    have hzvy : w.vy z = -w.ux z := by linarith
    dsimp
    rw [hzvy]
    ring
  have hvz : (∫ z in FluidCell [], w.v z*(kineticScalar t).dy z)=0 := by
    rw [hvy.2.2,hd,huz]
    ring
  have heq : RotationalIntegrand (poiseuille t) w =
      (fun z => -(w.v z*(kineticScalar t).dy z)) := by
    funext z
    dsimp [RotationalIntegrand,poiseuille,kineticScalar]
    ring
  rw [heq]
  exact ⟨hvy.1.neg, by rw [integral_neg,hvz]; ring⟩

theorem poiseuille_weakMomentum (t reynolds : ℝ) :
    WeakMomentum [] reynolds (poiseuille t) := by
  refine {
    integrable_viscous := fun w hw => (poiseuille_viscous_work t w hw).1
    integrable_rotational := fun w hw => (poiseuille_rotational_work t w hw).1
    momentum := ?_ }
  intro w hw
  rw [(poiseuille_viscous_work t w hw).2,(poiseuille_rotational_work t w hw).2]
  ring

theorem poiseuille_physicalSteady (t reynolds : ℝ) :
    PhysicalSteady [] reynolds t (poiseuille t) :=
  ⟨poiseuille_steady t reynolds, poiseuille_admissible t, poiseuille_weakMomentum t reynolds⟩

end TeslaContinuum
