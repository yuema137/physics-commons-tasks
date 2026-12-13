import WeakVelocity

namespace TeslaContinuum

abbrev Steady := PhysicalSteady

/-- A continuous solution graph rooted at zero, locally unique among actual
steady solutions at nearby signed flux. This makes both endpoint flows belong
to the same primary steady branch. It is not a dynamical stability assertion. -/
def PrimaryBranch (G : Obstacles) (reynolds : ℝ) (family : ℝ → Flow) : Prop :=
  (∀ t ∈ Set.Icc (-1:ℝ) 1, Steady G reynolds t (family t)) ∧
  ((∀ z ∈ ClosedStrip, (family 0).u z=0 ∧ (family 0).v z=0) ∧
    (family 0).gradient=0) ∧
  (∀ t ∈ Set.Icc (-1:ℝ) 1, ∀ ε : ℝ, 0<ε → ∃ δ : ℝ, 0<δ ∧
    ∀ s ∈ Set.Icc (-1:ℝ) 1, |s-t|<δ → Close G (family s) (family t) ε) ∧
  (∀ t ∈ Set.Icc (-1:ℝ) 1, ∃ δ ε : ℝ, 0<δ ∧ 0<ε ∧
    ∀ s ∈ Set.Icc (-1:ℝ) 1, ∀ competitor : Flow,
      |s-t|<δ → Steady G reynolds s competitor → Close G competitor (family t) ε →
      SamePhysicalState competitor (family s))

/-- Pressure bounds at the endpoints of a locally unique primary steady branch. -/
def ContinuumClaim (G : Obstacles) (reynolds fLo fHi rLo rHi : ℝ) : Prop :=
  0 < reynolds ∧ 0 < fLo ∧ fLo ≤ fHi ∧ fHi ≤ 80 ∧ 0 < rLo ∧ rLo ≤ rHi ∧
  ∃ family : ℝ → Flow, PrimaryBranch G reynolds family ∧
    fLo ≤ 4*(family 1).gradient ∧ 4*(family 1).gradient ≤ fHi ∧
    rLo ≤ -4*(family (-1)).gradient ∧ -4*(family (-1)).gradient ≤ rHi

end TeslaContinuum
