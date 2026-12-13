import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.NormNum

/-!
The full pendulum/beam model of Czolczynski et al. (2009), equations (1)-(2),
with the hysteretic escapement described in their section 4. No truncated
phase equation, sinusoidal ansatz or pre-supplied flow/existence axiom is used.

Mechanical state: ((beam position,beam velocity),(angles,angular velocities)).
The four modes remember the armed pallet as well as whether it is pushing.
-/
namespace Metronome

noncomputable section

abbrev State (n : ℕ) := (ℝ × ℝ) × ((Fin n → ℝ) × (Fin n → ℝ))

inductive Mode where
  | waitPositive | pushPositive | waitNegative | pushNegative
  deriving DecidableEq

abbrev Modes (n : ℕ) := Fin n → Mode

def gravity : ℝ := 981 / 100
def length : ℝ := gravity / (4 * Real.pi ^ 2)
def gamma : ℝ := Real.pi / 36
def torque (q : Mode) : ℝ :=
  match q with
  | .pushPositive => 3 / 40
  | .pushNegative => -(3 / 40)
  | _ => 0

def residual {n : ℕ} (y : State n) (q : Modes n) (i : Fin n) : ℝ :=
  torque (q i) - (1 / 100) * y.2.2 i - gravity * length * Real.sin (y.2.1 i)

def denominator {n : ℕ} (y : State n) : ℝ :=
  1 + ∑ i : Fin n, (Real.sin (y.2.1 i)) ^ 2

def baseAcceleration {n : ℕ} (y : State n) (q : Modes n) : ℝ :=
  (-(1 / 10) * y.1.2 - y.1.1
    - ∑ i : Fin n, Real.cos (y.2.1 i) * residual y q i / length
    + ∑ i : Fin n, length * (y.2.2 i) ^ 2 * Real.sin (y.2.1 i)) / denominator y

def field {n : ℕ} (y : State n) (q : Modes n) : State n :=
  ((y.1.2, baseAcceleration y q),
   (y.2.2, fun i =>
     (residual y q i - length * baseAcceleration y q * Real.cos (y.2.1 i)) /
       length ^ 2))

/-- Closed flight regions. At a transverse boundary crossing a mode reset is
forced because the outgoing old-mode region would be violated. -/
def ModeAdmissible (a : ℝ) (q : Mode) : Prop :=
  match q with
  | .waitPositive => a ≤ 0
  | .pushPositive => 0 ≤ a ∧ a ≤ gamma
  | .waitNegative => 0 ≤ a
  | .pushNegative => -gamma ≤ a ∧ a ≤ 0

def Admissible {n : ℕ} (y : State n) (q : Modes n) : Prop :=
  ∀ i, ModeAdmissible (y.2.1 i) (q i)

/-- Right-initialized, nongrazing flight data. At a mode boundary the controller
must already be the outgoing mode: its velocity points into that mode's region.
An old pre-switch controller is reset before it is used as initial data. -/
def RightModeAdmissible (a w : ℝ) (q : Mode) : Prop :=
  match q with
  | .waitPositive => a < 0 ∨ (a = 0 ∧ w < 0)
  | .pushPositive => (0 < a ∧ a < gamma) ∨ (a = 0 ∧ 0 < w) ∨
      (a = gamma ∧ w < 0)
  | .waitNegative => 0 < a ∨ (a = 0 ∧ 0 < w)
  | .pushNegative => (-gamma < a ∧ a < 0) ∨ (a = -gamma ∧ 0 < w) ∨
      (a = 0 ∧ w < 0)

def RightAdmissible {n : ℕ} (y : State n) (q : Modes n) : Prop :=
  ∀ i, RightModeAdmissible (y.2.1 i) (y.2.2 i) (q i)

/-- Identity mechanical reset; only the escapement mode changes. An unchanged
mode permits subdividing a smooth flight. Changed modes cross transversely.
Returning through zero before reaching gamma retains the armed pallet. -/
def Reset (a w : ℝ) (old new : Mode) : Prop :=
  old = new ∨
  (old = .waitPositive ∧ new = .pushPositive ∧ a = 0 ∧ 0 < w) ∨
  (old = .pushPositive ∧ new = .waitNegative ∧ a = gamma ∧ 0 < w) ∨
  (old = .pushPositive ∧ new = .waitPositive ∧ a = 0 ∧ w < 0) ∨
  (old = .waitNegative ∧ new = .pushNegative ∧ a = 0 ∧ w < 0) ∨
  (old = .pushNegative ∧ new = .waitPositive ∧ a = -gamma ∧ w < 0) ∨
  (old = .pushNegative ∧ new = .waitNegative ∧ a = 0 ∧ 0 < w)

structure Path (n : ℕ) where
  mechanical : ℝ → State n
  controller : ℝ → Modes n
  knots : ℕ → ℝ

/-- Complete forward hybrid trajectory with a non-Zeno flight partition.
Every open flight satisfies the full ODE. Mechanical coordinates are continuous
through switches, and all simultaneous switches obey their own reset rules. -/
def IsSolution {n : ℕ} (p : Path n) : Prop :=
  p.knots 0 = 0 ∧ StrictMono p.knots ∧
  (∀ t : ℝ, ∃ k : ℕ, t < p.knots k) ∧
  ContinuousOn p.mechanical (Set.Ici 0) ∧
  (∀ k : ℕ, ∀ t ∈ Set.Ico (p.knots k) (p.knots (k+1)),
    p.controller t = p.controller (p.knots k)) ∧
  (∀ k : ℕ, ∀ t ∈ Set.Icc (p.knots k) (p.knots (k+1)),
    Admissible (p.mechanical t) (p.controller (p.knots k))) ∧
  (∀ k : ℕ, ∀ t ∈ Set.Ioo (p.knots k) (p.knots (k+1)),
    HasDerivAt p.mechanical
      (field (p.mechanical t) (p.controller (p.knots k))) t) ∧
  (∀ k : ℕ, ∀ i : Fin n,
    Reset ((p.mechanical (p.knots (k+1))).2.1 i)
      ((p.mechanical (p.knots (k+1))).2.2 i)
      (p.controller (p.knots k) i) (p.controller (p.knots (k+1)) i))

def Periodic {n : ℕ} (p : Path n) (T : ℝ) : Prop :=
  0 < T ∧ ∀ t : ℝ, 0 ≤ t →
    p.mechanical (t+T) = p.mechanical t ∧ p.controller (t+T) = p.controller t

/-- The reference orbit is a regular (nongrazing) right-continuous hybrid orbit. -/
def Regular {n : ℕ} (p : Path n) : Prop :=
  ∀ t : ℝ, 0 ≤ t → RightAdmissible (p.mechanical t) (p.controller t)

/-- Exponential orbital attraction in mechanical state, with compatible initial
escapement modes. Nearby complete trajectories must exist; convergence of an
empty solution class cannot satisfy this definition. The phase along the orbit
is free. A discrete-mode metric is not used across different event times. -/
def Attracting {n : ℕ} (p : Path n) (T : ℝ) : Prop :=
  ∃ delta C rate : ℝ, 0 < delta ∧ 1 ≤ C ∧ 0 < rate ∧
    ∀ s ∈ Set.Ico (0 : ℝ) T, ∀ z : State n,
      RightAdmissible z (p.controller s) →
      ‖z - p.mechanical s‖ < delta →
      (∃ w : Path n, IsSolution w ∧ w.mechanical 0 = z ∧
        w.controller 0 = p.controller s) ∧
      (∀ w : Path n, IsSolution w → w.mechanical 0 = z →
        w.controller 0 = p.controller s →
        ∀ t : ℝ, 0 ≤ t → ∃ r ∈ Set.Icc (0 : ℝ) T,
          ‖w.mechanical t - p.mechanical r‖ ≤
            C * Real.exp (-rate*t) * ‖z - p.mechanical s‖)

/-- Seven genuinely different phase-shifted copies of one oscillation. No
equal-spacing assumption is imposed. Minimal angular period prevents counting
different traversals of the same motion as distinct phase groups. -/
def SevenClusters (p : Path 7) (T : ℝ) : Prop :=
  ∃ phase : Fin 7 → ℝ,
    phase 0 = 0 ∧ Function.Injective phase ∧
    (∀ i, phase i ∈ Set.Ico (0 : ℝ) T) ∧
    (∀ i : Fin 7, ∀ t : ℝ, 0 ≤ t →
      (p.mechanical t).2.1 i = (p.mechanical (t+phase i)).2.1 0 ∧
      (p.mechanical t).2.2 i = (p.mechanical (t+phase i)).2.2 0 ∧
      p.controller t i = p.controller (t+phase i) 0) ∧
    (∀ tau : ℝ, 0 < tau → tau < T → ∃ t : ℝ, 0 ≤ t ∧
      (p.mechanical (t+tau)).2.1 0 ≠ (p.mechanical t).2.1 0) ∧
    (∃ t ∈ Set.Icc (0 : ℝ) T, gamma < (p.mechanical t).2.1 0) ∧
    (∃ t ∈ Set.Icc (0 : ℝ) T, (p.mechanical t).2.1 0 < -gamma) ∧
    (∀ t ∈ Set.Icc (0 : ℝ) T, ∀ i : Fin 7,
      |(p.mechanical t).2.1 i| < 1/2)

/-- The concrete research question for this instance. -/
def NewSevenClusterMotion : Prop :=
  ∃ p : Path 7, IsSolution p ∧ Regular p ∧ ∃ T : ℝ,
    Periodic p T ∧ Attracting p T ∧ SevenClusters p T

/-- Shared physical parameters; units are not fixed by the task. -/
structure Parameters where
  mass : ℝ
  beamMass : ℝ
  pendulumLength : ℝ
  gravity : ℝ
  pendulumDamping : ℝ
  beamDamping : ℝ
  stiffness : ℝ
  driveTorque : ℝ
  escapementAngle : ℝ

def Parameters.Physical (a : Parameters) : Prop :=
  0 < a.mass ∧ 0 < a.beamMass ∧ 0 < a.pendulumLength ∧ 0 < a.gravity ∧
  0 < a.pendulumDamping ∧ 0 < a.beamDamping ∧ 0 < a.stiffness ∧
  0 < a.driveTorque ∧ 0 < a.escapementAngle ∧ a.escapementAngle < Real.pi

namespace General

def torque (a : Parameters) (q : Mode) : ℝ :=
  match q with
  | .pushPositive => a.driveTorque
  | .pushNegative => -a.driveTorque
  | _ => 0

def residual (a : Parameters) {n : ℕ} (y : State n) (q : Modes n) (i : Fin n) : ℝ :=
  torque a (q i) - a.pendulumDamping * y.2.2 i -
    a.mass * a.gravity * a.pendulumLength * Real.sin (y.2.1 i)

def denominator (a : Parameters) {n : ℕ} (y : State n) : ℝ :=
  a.beamMass + a.mass * ∑ i : Fin n, (Real.sin (y.2.1 i)) ^ 2

def baseAcceleration (a : Parameters) {n : ℕ} (y : State n) (q : Modes n) : ℝ :=
  (-a.beamDamping * y.1.2 - a.stiffness * y.1.1
    - ∑ i : Fin n, Real.cos (y.2.1 i) * residual a y q i / a.pendulumLength
    + ∑ i : Fin n, a.mass * a.pendulumLength * (y.2.2 i)^2 *
        Real.sin (y.2.1 i)) / denominator a y

def field (a : Parameters) {n : ℕ} (y : State n) (q : Modes n) : State n :=
  ((y.1.2, baseAcceleration a y q),
   (y.2.2, fun i =>
     (residual a y q i - a.mass * a.pendulumLength * baseAcceleration a y q *
       Real.cos (y.2.1 i)) / (a.mass * a.pendulumLength^2)))

/-- Closed flight regions. At a transverse boundary crossing a mode reset is
forced because the outgoing old-mode region would be violated. -/
def ModeAdmissible (a₀ : Parameters) (a : ℝ) (q : Mode) : Prop :=
  match q with
  | .waitPositive => a ≤ 0
  | .pushPositive => 0 ≤ a ∧ a ≤ a₀.escapementAngle
  | .waitNegative => 0 ≤ a
  | .pushNegative => -a₀.escapementAngle ≤ a ∧ a ≤ 0

def Admissible (a₀ : Parameters) {n : ℕ} (y : State n) (q : Modes n) : Prop :=
  ∀ i, ModeAdmissible a₀ (y.2.1 i) (q i)

/-- Right-initialized, nongrazing flight data. At a mode boundary the controller
must already be the outgoing mode: its velocity points into that mode's region.
An old pre-switch controller is reset before it is used as initial data. -/
def RightModeAdmissible (a₀ : Parameters) (a w : ℝ) (q : Mode) : Prop :=
  match q with
  | .waitPositive => a < 0 ∨ (a = 0 ∧ w < 0)
  | .pushPositive => (0 < a ∧ a < a₀.escapementAngle) ∨ (a = 0 ∧ 0 < w) ∨
      (a = a₀.escapementAngle ∧ w < 0)
  | .waitNegative => 0 < a ∨ (a = 0 ∧ 0 < w)
  | .pushNegative => (-a₀.escapementAngle < a ∧ a < 0) ∨ (a = -a₀.escapementAngle ∧ 0 < w) ∨
      (a = 0 ∧ w < 0)

def RightAdmissible (a₀ : Parameters) {n : ℕ} (y : State n) (q : Modes n) : Prop :=
  ∀ i, RightModeAdmissible a₀ (y.2.1 i) (y.2.2 i) (q i)

/-- Identity mechanical reset; only the escapement mode changes. An unchanged
mode permits subdividing a smooth flight. Changed modes cross transversely.
Returning through zero before reaching a₀.escapementAngle retains the armed pallet. -/
def Reset (a₀ : Parameters) (a w : ℝ) (old new : Mode) : Prop :=
  old = new ∨
  (old = .waitPositive ∧ new = .pushPositive ∧ a = 0 ∧ 0 < w) ∨
  (old = .pushPositive ∧ new = .waitNegative ∧ a = a₀.escapementAngle ∧ 0 < w) ∨
  (old = .pushPositive ∧ new = .waitPositive ∧ a = 0 ∧ w < 0) ∨
  (old = .waitNegative ∧ new = .pushNegative ∧ a = 0 ∧ w < 0) ∨
  (old = .pushNegative ∧ new = .waitPositive ∧ a = -a₀.escapementAngle ∧ w < 0) ∨
  (old = .pushNegative ∧ new = .waitNegative ∧ a = 0 ∧ 0 < w)

/-- Complete forward hybrid trajectory with a non-Zeno flight partition.
Every open flight satisfies the full ODE. Mechanical coordinates are continuous
through switches, and all simultaneous switches obey their own reset rules. -/
def IsSolution (a₀ : Parameters) {n : ℕ} (p : Path n) : Prop :=
  p.knots 0 = 0 ∧ StrictMono p.knots ∧
  (∀ t : ℝ, ∃ k : ℕ, t < p.knots k) ∧
  ContinuousOn p.mechanical (Set.Ici 0) ∧
  (∀ k : ℕ, ∀ t ∈ Set.Ico (p.knots k) (p.knots (k+1)),
    p.controller t = p.controller (p.knots k)) ∧
  (∀ k : ℕ, ∀ t ∈ Set.Icc (p.knots k) (p.knots (k+1)),
    Admissible a₀ (p.mechanical t) (p.controller (p.knots k))) ∧
  (∀ k : ℕ, ∀ t ∈ Set.Ioo (p.knots k) (p.knots (k+1)),
    HasDerivAt p.mechanical
      (field a₀ (p.mechanical t) (p.controller (p.knots k))) t) ∧
  (∀ k : ℕ, ∀ i : Fin n,
    Reset a₀ ((p.mechanical (p.knots (k+1))).2.1 i)
      ((p.mechanical (p.knots (k+1))).2.2 i)
      (p.controller (p.knots k) i) (p.controller (p.knots (k+1)) i))

/-- The reference orbit is a regular (nongrazing) right-continuous hybrid orbit. -/
def Regular (a₀ : Parameters) {n : ℕ} (p : Path n) : Prop :=
  ∀ t : ℝ, 0 ≤ t → RightAdmissible a₀ (p.mechanical t) (p.controller t)

/-- Exponential orbital attraction in mechanical state, with compatible initial
escapement modes. Nearby complete trajectories must exist; convergence of an
empty solution class cannot satisfy this definition. The phase along the orbit
is free. A discrete-mode metric is not used across different event times. -/
def Attracting (a₀ : Parameters) {n : ℕ} (p : Path n) (T : ℝ) : Prop :=
  ∃ delta C rate : ℝ, 0 < delta ∧ 1 ≤ C ∧ 0 < rate ∧
    ∀ s ∈ Set.Ico (0 : ℝ) T, ∀ z : State n,
      RightAdmissible a₀ z (p.controller s) →
      ‖z - p.mechanical s‖ < delta →
      (∃ w : Path n, IsSolution a₀ w ∧ w.mechanical 0 = z ∧
        w.controller 0 = p.controller s) ∧
      (∀ w : Path n, IsSolution a₀ w → w.mechanical 0 = z →
        w.controller 0 = p.controller s →
        ∀ t : ℝ, 0 ≤ t → ∃ r ∈ Set.Icc (0 : ℝ) T,
          ‖w.mechanical t - p.mechanical r‖ ≤
            C * Real.exp (-rate*t) * ‖z - p.mechanical s‖)


/-- Two pendula occupy one cluster exactly when their full driven histories agree. -/
def SameHistory {n : ℕ} (p : Path n) (i j : Fin n) : Prop :=
  ∀ t : ℝ, 0 ≤ t →
    (p.mechanical t).2.1 i = (p.mechanical t).2.1 j ∧
    (p.mechanical t).2.2 i = (p.mechanical t).2.2 j ∧
    p.controller t i = p.controller t j

def ClusterCount {n : ℕ} (p : Path n) (clusterCount : ℕ) : Prop :=
  ∃ label : Fin n → Fin clusterCount, Function.Surjective label ∧
    ∀ i j, label i = label j ↔ SameHistory p i j

/-- Complete even-population antiphase pairing, including unequal cluster sizes
where a pairing of individual pendula is possible. -/
def PairedAntiphase {n : ℕ} (p : Path n) (T : ℝ) : Prop :=
  ∃ partner : Fin n → Fin n, Function.Involutive partner ∧
    (∀ i, partner i ≠ i) ∧
    ∀ i, ¬ SameHistory p i (partner i) ∧
      ∀ t : ℝ, 0 ≤ t →
        (p.mechanical (t+T/2)).2.1 i = (p.mechanical t).2.1 (partner i) ∧
        (p.mechanical (t+T/2)).2.2 i = (p.mechanical t).2.2 (partner i) ∧
        p.controller (t+T/2) i = p.controller t (partner i)

def Primitive {n : ℕ} (p : Path n) (T : ℝ) : Prop :=
  ∀ tau : ℝ, 0 < tau → tau < T → ¬ Periodic p tau

/-- Every pendulum is operating, rather than resting or completing rotations.
The ±pi bounds specify ordinary pendulum libration, not a small-angle model. -/
def Operating (a : Parameters) {n : ℕ} (p : Path n) (T : ℝ) : Prop :=
  (∀ i, ∃ t ∈ Set.Icc (0 : ℝ) T, a.escapementAngle < (p.mechanical t).2.1 i) ∧
  (∀ i, ∃ t ∈ Set.Icc (0 : ℝ) T, (p.mechanical t).2.1 i < -a.escapementAngle) ∧
  (∀ t ∈ Set.Icc (0 : ℝ) T, ∀ i, |(p.mechanical t).2.1 i| < Real.pi)

end General

/-- Are there stable periodic motions with more than five genuine clusters,
beyond the complete antiphase-pair family, in the full shared-beam model? -/
def NewClusterMotion : Prop :=
  ∃ n : ℕ, 2 ≤ n ∧ ∃ a : Parameters, a.Physical ∧
    ∃ p : Path n, General.IsSolution a p ∧ General.Regular a p ∧
      ∃ T : ℝ, Periodic p T ∧ General.Primitive p T ∧
        General.Attracting a p T ∧ General.Operating a p T ∧
        (∃ clusterCount : ℕ, 6 ≤ clusterCount ∧ General.ClusterCount p clusterCount) ∧
        ¬ General.PairedAntiphase p T

end
end Metronome
