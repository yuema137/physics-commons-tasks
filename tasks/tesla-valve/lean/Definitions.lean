import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.Calculus.ContDiff.Basic
import Mathlib.Analysis.Convex.Hull
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic

/-! Continuum steady Navier--Stokes in a polygonal periodic channel.
The derivative witnesses below must be proved to be actual derivatives.
No finite-element residual, flow-existence axiom or numerical tolerance is
part of this definition. -/
namespace TeslaContinuum

abbrev Point := ℝ × ℝ
abbrev Triangle := Point × Point × Point
abbrev Obstacles := List Triangle

def triangleSet (t : Triangle) : Set Point :=
  convexHull ℝ ({t.1, t.2.1, t.2.2} : Set Point)

def Solid (G : Obstacles) (z : Point) : Prop :=
  ∃ k : ℤ, ∃ t ∈ G, (z.1 - 4 * (k : ℝ), z.2) ∈ triangleSet t

def Fluid (G : Obstacles) : Set Point :=
  {z | 0 < z.2 ∧ z.2 < 2 ∧ ¬Solid G z}

def ClosedStrip : Set Point := {z | 0 ≤ z.2 ∧ z.2 ≤ 2}

def FluidCell (G : Obstacles) : Set Point :=
  Fluid G ∩ {z | 0 ≤ z.1 ∧ z.1 ≤ 4}

structure Flow where
  u : Point → ℝ
  v : Point → ℝ
  pressure : Point → ℝ
  ux : Point → ℝ
  uy : Point → ℝ
  vx : Point → ℝ
  vy : Point → ℝ
  uxx : Point → ℝ
  uyy : Point → ℝ
  vxx : Point → ℝ
  vyy : Point → ℝ
  px : Point → ℝ
  py : Point → ℝ
  gradient : ℝ

def PartialDerivatives (G : Obstacles) (f : Flow) : Prop :=
  ∀ z ∈ Fluid G,
    HasDerivAt (fun x : ℝ => f.u (x,z.2)) (f.ux z) z.1 ∧
    HasDerivAt (fun y : ℝ => f.u (z.1,y)) (f.uy z) z.2 ∧
    HasDerivAt (fun x : ℝ => f.v (x,z.2)) (f.vx z) z.1 ∧
    HasDerivAt (fun y : ℝ => f.v (z.1,y)) (f.vy z) z.2 ∧
    HasDerivAt (fun x : ℝ => f.ux (x,z.2)) (f.uxx z) z.1 ∧
    HasDerivAt (fun y : ℝ => f.uy (z.1,y)) (f.uyy z) z.2 ∧
    HasDerivAt (fun x : ℝ => f.vx (x,z.2)) (f.vxx z) z.1 ∧
    HasDerivAt (fun y : ℝ => f.vy (z.1,y)) (f.vyy z) z.2 ∧
    HasDerivAt (fun x : ℝ => f.pressure (x,z.2)) (f.px z) z.1 ∧
    HasDerivAt (fun y : ℝ => f.pressure (z.1,y)) (f.py z) z.2

def ClassicalSteady (G : Obstacles) (reynolds flux : ℝ) (f : Flow) : Prop :=
  ContinuousOn f.u ClosedStrip ∧ ContinuousOn f.v ClosedStrip ∧
  ContDiffOn ℝ 2 f.u (Fluid G) ∧ ContDiffOn ℝ 2 f.v (Fluid G) ∧
  ContDiffOn ℝ 1 f.pressure (Fluid G) ∧
  MeasureTheory.IntegrableOn
    (fun z => (f.ux z)^2 + (f.uy z)^2 + (f.vx z)^2 + (f.vy z)^2) (FluidCell G) ∧
  MeasureTheory.IntegrableOn (fun z => (f.pressure z)^2) (FluidCell G) ∧
  PartialDerivatives G f ∧
  (∀ z : Point, f.u (z.1+4,z.2)=f.u z ∧
    f.v (z.1+4,z.2)=f.v z ∧ f.pressure (z.1+4,z.2)=f.pressure z) ∧
  (∀ x : ℝ, f.u (x,0)=0 ∧ f.v (x,0)=0 ∧ f.u (x,2)=0 ∧ f.v (x,2)=0) ∧
  (∀ z : Point, Solid G z → f.u z=0 ∧ f.v z=0) ∧
  (∀ x : ℝ, (∫ y : ℝ in (0 : ℝ)..2, f.u (x,y)) = flux) ∧
  (∀ z ∈ Fluid G,
    f.ux z + f.vy z = 0 ∧
    -f.uxx z - f.uyy z + reynolds*(f.u z*f.ux z + f.v z*f.uy z) + f.px z = f.gradient ∧
    -f.vxx z - f.vyy z + reynolds*(f.u z*f.vx z + f.v z*f.vy z) + f.py z = 0)

/-- Pressure bounds for actual forward and reverse continuum steady flows.
The pressure variable is the periodic fluctuation; the total pressure is
pressure(x,y) - gradient*x. -/
def EndpointClaim (G : Obstacles) (reynolds fLo fHi rLo rHi : ℝ) : Prop :=
  0 < reynolds ∧ 0 < fLo ∧ fLo ≤ fHi ∧ fHi ≤ 80 ∧ 0 < rLo ∧ rLo ≤ rHi ∧
  ∃ forward reverse : Flow,
    ClassicalSteady G reynolds 1 forward ∧ ClassicalSteady G reynolds (-1) reverse ∧
    fLo ≤ 4*forward.gradient ∧ 4*forward.gradient ≤ fHi ∧
    rLo ≤ -4*reverse.gradient ∧ -4*reverse.gradient ≤ rHi

/-- Squared H¹ velocity separation, together with pressure-gradient separation.
The integrability condition is explicit because an undefined integral must never
be mistaken for zero distance. Pressure constants are deliberately absent. -/
def SeparationIntegrand (f h : Flow) (z : Point) : ℝ :=
  (f.u z-h.u z)^2 + (f.v z-h.v z)^2 +
  (f.ux z-h.ux z)^2 + (f.uy z-h.uy z)^2 +
  (f.vx z-h.vx z)^2 + (f.vy z-h.vy z)^2

noncomputable def Separation (G : Obstacles) (f h : Flow) : ℝ :=
  (∫ z in FluidCell G, SeparationIntegrand f h z) + (f.gradient-h.gradient)^2

def Close (G : Obstacles) (f h : Flow) (ε : ℝ) : Prop :=
  MeasureTheory.IntegrableOn (SeparationIntegrand f h) (FluidCell G) ∧
  Separation G f h < ε^2

def SamePhysicalState (f h : Flow) : Prop :=
  (∀ z ∈ ClosedStrip, f.u z=h.u z ∧ f.v z=h.v z) ∧ f.gradient=h.gradient

end TeslaContinuum
