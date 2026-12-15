import Challenge
import Instance

theorem submittedProof : IsingUpperBound.NoCounterexampleBelow 6 := by
  intro q n m G hlow hhigh
  exact False.elim ((Nat.not_lt_of_ge hlow) hhigh)
