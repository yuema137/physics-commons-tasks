import Definitions

/-! Actual distributional velocity derivatives and weak Navier--Stokes
momentum. These conditions impose the weak equation itself, not an energy
estimate, stability condition, uniqueness conclusion, or discretization. -/
namespace TeslaContinuum

structure ScalarTest where
  value : Point → ℝ
  dx : Point → ℝ
  dy : Point → ℝ
  continuous_value : Continuous value
  continuous_dx : Continuous dx
  continuous_dy : Continuous dy
  derivative_x : ∀ z : Point,
    HasDerivAt (fun x : ℝ => value (x,z.2)) (dx z) z.1
  derivative_y : ∀ z : Point,
    HasDerivAt (fun y : ℝ => value (z.1,y)) (dy z) z.2
  periodic : ∀ z : Point, value (z.1+4,z.2)=value z

def WeakDerivative (G : Obstacles) (value derivative : Point → ℝ)
    (coordinate : ScalarTest → Point → ℝ) : Prop :=
  ∀ φ : ScalarTest,
    MeasureTheory.IntegrableOn (fun z => value z * coordinate φ z) (FluidCell G) ∧
    MeasureTheory.IntegrableOn (fun z => derivative z * φ.value z) (FluidCell G) ∧
    (∫ z in FluidCell G, value z * coordinate φ z) =
      -(∫ z in FluidCell G, derivative z * φ.value z)

/-- Continuous, periodic no-slip H¹ velocity fields. The four `weak_*` fields
are the defining scalar integration identities for genuine weak derivatives.
All squared-component integrability conditions are explicit. -/
structure Admissible (G : Obstacles) (f : Flow) : Prop where
  continuous_u : ContinuousOn f.u ClosedStrip
  continuous_v : ContinuousOn f.v ClosedStrip
  periodic_u : ∀ z : Point, f.u (z.1+4,z.2)=f.u z
  periodic_v : ∀ z : Point, f.v (z.1+4,z.2)=f.v z
  bottom_u : ∀ x : ℝ, f.u (x,0)=0
  bottom_v : ∀ x : ℝ, f.v (x,0)=0
  top_u : ∀ x : ℝ, f.u (x,2)=0
  top_v : ∀ x : ℝ, f.v (x,2)=0
  solid_u : ∀ z : Point, Solid G z → f.u z=0
  solid_v : ∀ z : Point, Solid G z → f.v z=0
  partial_ux : ∀ z ∈ Fluid G,
    HasDerivAt (fun x : ℝ => f.u (x,z.2)) (f.ux z) z.1
  partial_uy : ∀ z ∈ Fluid G,
    HasDerivAt (fun y : ℝ => f.u (z.1,y)) (f.uy z) z.2
  partial_vx : ∀ z ∈ Fluid G,
    HasDerivAt (fun x : ℝ => f.v (x,z.2)) (f.vx z) z.1
  partial_vy : ∀ z ∈ Fluid G,
    HasDerivAt (fun y : ℝ => f.v (z.1,y)) (f.vy z) z.2
  integrable_u : MeasureTheory.IntegrableOn f.u (FluidCell G)
  integrable_v : MeasureTheory.IntegrableOn f.v (FluidCell G)
  integrable_ux : MeasureTheory.IntegrableOn f.ux (FluidCell G)
  integrable_uy : MeasureTheory.IntegrableOn f.uy (FluidCell G)
  integrable_vx : MeasureTheory.IntegrableOn f.vx (FluidCell G)
  integrable_vy : MeasureTheory.IntegrableOn f.vy (FluidCell G)
  integrable_u_sq : MeasureTheory.IntegrableOn (fun z => (f.u z)^2) (FluidCell G)
  integrable_v_sq : MeasureTheory.IntegrableOn (fun z => (f.v z)^2) (FluidCell G)
  integrable_ux_sq : MeasureTheory.IntegrableOn (fun z => (f.ux z)^2) (FluidCell G)
  integrable_uy_sq : MeasureTheory.IntegrableOn (fun z => (f.uy z)^2) (FluidCell G)
  integrable_vx_sq : MeasureTheory.IntegrableOn (fun z => (f.vx z)^2) (FluidCell G)
  integrable_vy_sq : MeasureTheory.IntegrableOn (fun z => (f.vy z)^2) (FluidCell G)
  divergence : ∀ z ∈ Fluid G, f.ux z+f.vy z=0
  weak_ux : WeakDerivative G f.u f.ux ScalarTest.dx
  weak_uy : WeakDerivative G f.u f.uy ScalarTest.dy
  weak_vx : WeakDerivative G f.v f.vx ScalarTest.dx
  weak_vy : WeakDerivative G f.v f.vy ScalarTest.dy

def ViscousIntegrand (f w : Flow) (z : Point) : ℝ :=
  f.ux z*w.ux z + f.uy z*w.uy z + f.vx z*w.vx z + f.vy z*w.vy z

def RotationalIntegrand (f w : Flow) (z : Point) : ℝ :=
  (f.vx z-f.uy z)*(-f.v z*w.u z+f.u z*w.v z)

/-- The actual pressure-free weak momentum equation, tested against all
divergence-free no-slip H¹ fields. Rotational convection differs from
advective convection only by the gradient of half the squared speed. -/
structure WeakMomentum (G : Obstacles) (reynolds : ℝ) (f : Flow) : Prop where
  integrable_viscous : ∀ w : Flow, Admissible G w →
    MeasureTheory.IntegrableOn (ViscousIntegrand f w) (FluidCell G)
  integrable_rotational : ∀ w : Flow, Admissible G w →
    MeasureTheory.IntegrableOn (RotationalIntegrand f w) (FluidCell G)
  momentum : ∀ w : Flow, Admissible G w →
    (∫ z in FluidCell G, ViscousIntegrand f w z) +
      reynolds*(∫ z in FluidCell G, RotationalIntegrand f w z) =
        f.gradient*(∫ z in FluidCell G, w.u z)

def PhysicalSteady (G : Obstacles) (reynolds flux : ℝ) (f : Flow) : Prop :=
  ClassicalSteady G reynolds flux f ∧ Admissible G f ∧ WeakMomentum G reynolds f

end TeslaContinuum
