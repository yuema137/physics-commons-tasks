import Schmid.ScaleDefs

/-!
# The interface between packages 6-7 and the junction: Corollary 8.3

`RingFreeze d` is the only statement of Sections 5-8 which Theorems 9.4 (T1) and 9.5 (T3) use.  It is a definition,
not a theorem: T1 and T3 have it as an explicit hypothesis.  It is proved for `0 < d < 1` by `ring_freeze_of_dichotomy`
(RingFreezeProof.lean) with `energy_dichotomy` (EnergyDichotomy.lean).

A vector `r` on `ℤ/N` with `∑ r = 0`, `|r_i| ≤ 1/N` is the vector of cell masses `v^{(N)}` of `v = w dx`, `w = N r_i` on
the cell `i`, `|w| ≤ 1`, and every `v` with `v_0 = 0`, `|w|_∞ ≤ 1` has such cell masses.  So this is
`eps_N = sup Var_N(v) → 0` of the paper, for each `Q = e^{-a}`, `a ≥ a₁(d)`.
-/

namespace Schmid.Scale

/-- **Corollary 8.3** as a statement. -/
def RingFreeze (d : ℝ) : Prop :=
  ∃ a₁ : ℝ, ∀ a, a₁ ≤ a → ∀ ε : ℝ, 0 < ε → ∃ N₀ : ℕ, ∀ (N : ℕ) [NeZero N], N₀ ≤ N →
    ∀ r : ZMod N → ℝ, ∑ i, r i = 0 → (∀ i, |r i| ≤ 1 / N) → ringVar N d (fun _ _ => 0) a r ≤ ε

end Schmid.Scale
