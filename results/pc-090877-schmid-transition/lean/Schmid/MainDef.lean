import Schmid.Model

/-!
# The assertion of the Main Theorem (definition only)

`Schmid.MainStatement` is stated here and proved in `Schmid/Statement.lean` (`Schmid.main_theorem`).

Reading guide.
* `r L k` is the impedance ratio `Z(iw)/R` at `w = 2πk/L`, defined as the limit `K → ∞` of the
  literal finite-mode integrals `rK`.  Part 1 asserts that this limit exists for all `L`, `k`;
  it is unique, so parts 2-4 speak about one definite function.
* `α > 1`: `sup { r(w) : L > 0, w ∈ (2π/L)ℤ, 0 < w ≤ w₀ } → 0`.  `r ≥ 0` is part 2.
* `α < 1`: `inf { ... } → 1`, and `r(w) ≤ 1 + w/w_c = 1 + κ w`.
* The threshold `w₀` depends on `(α, g, M, κ, ε)` and **not** on `L` or `k`: this is the
  uniformity in temperature, lowest Matsubara frequency `k = 1` included.
* `α = 1` is not covered; no rate; imaginary frequency only.
-/

namespace Schmid

open Junction Filter Topology Real

/-- The assertion of the Main Theorem for given parameters. -/
def MainStatement (α g M κ : ℝ) : Prop :=
  ∃ r : ℝ → ℕ → ℝ,
    -- 1. the ultraviolet limit exists
    (∀ L > 0, ∀ k ≥ 1, Tendsto (fun K => rK α g M κ L K k) atTop (𝓝 (r L k))) ∧
    -- 2. trivial bounds, valid for every α
    (∀ L > 0, ∀ k ≥ 1, 0 ≤ r L k ∧ r L k ≤ 1 + κ * freq L k) ∧
    -- 3. superconducting side
    (1 < α → ∀ ε > 0, ∃ w₀ > 0, ∀ L > 0, ∀ k ≥ 1, freq L k ≤ w₀ → r L k ≤ ε) ∧
    -- 4. resistive side
    (α < 1 → ∀ ε > 0, ∃ w₀ > 0, ∀ L > 0, ∀ k ≥ 1, freq L k ≤ w₀ → 1 - ε ≤ r L k)

end Schmid
