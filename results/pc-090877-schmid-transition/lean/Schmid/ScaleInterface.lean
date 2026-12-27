import Schmid.ScaleMain

/-!
# The frozen interface of package 4 (Section 3, Proposition 4.1, Corollary 4.3)
-/

namespace Schmid.Scale

open Finset Schmid.Kernel

/-- **Lemma 3.1 (levels)**, with `c₄ = 170000`. -/
theorem levels (c : ℕ) [NeZero c] : ∃ (Kb : ℝ) (Γ : Fin (2 * c) → Fin (2 * c) → ℝ), 0 ≤ Kb ∧
    (∀ x y, Γ x y = Γ y x) ∧ (∀ u : Fin (2 * c) → ℝ, 0 ≤ ∑ x, ∑ y, u x * u y * Γ x y) ∧
    (∃ s, ∀ x, ∑ y, Γ x y = s) ∧ (∀ x, Γ x x ≤ Real.log (4 * c) + 170000) ∧
    ∀ (N : ℕ) [NeZero N], 4 ≤ N → ∀ (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ), IsSmooth K a → kNorm a ≤ 1 →
    ∀ (n : ℕ) (q : Idx c N n → ℝ) (r : ZMod (lev c N n) → ℝ),
      ∑ x, (pushR (emb c N n) q x + r x) = 0 →
      ringB (lev c N n) 1 K (pushR (emb c N n) q + r) (pushR (emb c N n) q + r) ≤
        ringB N 1 K (red c N n (pushR (emb c N n) q + r)) (red c N n (pushR (emb c N n) q + r))
          + 2 * levelNoise N Γ n q + 2 * Kb * cost c N n r := by
  exact levels_pf c

/-- **Proposition 4.1.**  The system: charges `q` on the points `(x,y)`, `x ∈ S₀`, `y ∈ B`, and the test
with coefficient `t`; `BS` is its covariance.  Hypothesis (B): `BS(q,t)` is at most
`2d ū.(C_M+K_M)ū + ∑_x q_x.G_x q_x + t² ε`, `ū = q̄ + t r`.  The cell functions satisfy (H) with `K₀`. -/
theorem prop_4_1 (d : ℝ) (hd : 0 < d) (hd1 : d < 1) : ∃ (c : ℕ) (_ : NeZero c) (a₀ Kb : ℝ),
    0 < a₀ ∧ 0 ≤ Kb ∧ ∀ K₀ : ℝ, 1 ≤ K₀ → ∃ n₀ : ℕ, ∀ (N : ℕ) [NeZero N], 4 ≤ N → ∀ n, n₀ ≤ n →
    ∀ (K : ℝ → ℝ → ℝ) (aK : ℤ × ℤ → ℂ), IsSmooth K aK → kNorm aK ≤ 1 / 48 →
    ∀ (B : Type) [Fintype B] [DecidableEq B] (f : Idx c N n × B → ℤ → ℝ)
      (BS : (Idx c N n × B → ℝ) × ℝ →ₗ[ℝ] (Idx c N n × B → ℝ) × ℝ →ₗ[ℝ] ℝ)
      (G : Idx c N n → B → B → ℝ) (r : ZMod (lev c N n) → ℝ) (ε : ℝ),
      (∀ p m, f p (-m) = f p m) → (∀ p m, 0 < f p m) → (∀ p, Summable (f p)) →
      (∀ p, Dominates (f p) (f p)) → (∀ u w, BS u w = BS w u) →
      (∀ x y y', G x y y' = G x y' y) →
      (∀ x (u : B → ℝ), 0 ≤ ∑ y, ∑ y', u y * u y' * G x y y') →
      (∀ (q : Idx c N n × B → ℝ) (t : ℝ), ∑ p, q p + t * ∑ x, r x = 0 → 0 ≤ BS (q, t) (q, t) ∧
        BS (q, t) (q, t) ≤
          ringB (lev c N n) d K (pushR (emb c N n) (fun x => ∑ y, q (x, y)) + t • r)
            (pushR (emb c N n) (fun x => ∑ y, q (x, y)) + t • r)
          + ∑ x, ∑ y, ∑ y', q (x, y) * q (x, y') * G x y y' + t ^ 2 * ε) →
      (∀ x m, 1 ≤ m → cellF (G x) (fun y => f (x, y)) m ^ 2 ≤
        K₀ * (cellF (G x) (fun y => f (x, y)) (m - 1) * cellF (G x) (fun y => f (x, y)) (m + 1))) →
      (∀ x, cellF (G x) (fun y => f (x, y)) 0 ^ 2 ≤ K₀ * cellF (G x) (fun y => f (x, y)) 1 ^ 2) →
      ∀ a, a₀ ≤ a →
        Real.exp (-(d * Kb * cost c N n r + ε / 2)) * ringAvg N d K a (red c N n r) ≤
            famAvg (∑ x, r x) BS f ∧
        (∑ x, r x = 0 → famVar (∑ x, r x) BS f ≤
            ringVar N d K a (red c N n r) + 2 * d * Kb * cost c N n r + ε) := by
  exact prop_4_1_pf d hd hd1

/-- **Corollary 4.3 (chains).**  A chain with points `cc k + s k`, mutual cyclic distance at least
`c₁`, whose covariance is `2d` times `chainK` on neutral vectors, and with Villain potential
`e^{-a' m²}` at every point. If every cell of `S₀` contains a point, it is compared with
`Ring(N,d,e^{-a},K)`; `r̃` is the test and `r` its cell sums. -/
theorem cor_4_3 (d : ℝ) (hd : 0 < d) (hd1 : d < 1) : ∃ (c : ℕ) (_ : NeZero c) (a₀ Kb : ℝ),
    0 < a₀ ∧ 0 ≤ Kb ∧ ∀ c₁ D₀ a' : ℝ, 0 < c₁ → 0 < a' → ∃ (n₀ : ℕ) (κ : ℝ), 0 ≤ κ ∧
    ∀ (N : ℕ) [NeZero N], 4 ≤ N → ∀ n, n₀ ≤ n →
    ∀ (K : ℝ → ℝ → ℝ) (aK : ℤ × ℤ → ℂ), IsSmooth K aK → kNorm aK ≤ 1 / 48 →
    ∀ (ι : Type) [Fintype ι] [DecidableEq ι] (cc : ι → ZMod (lev c N n)) (s D rt : ι → ℝ)
      (BS : (ι → ℝ) →ₗ[ℝ] (ι → ℝ) →ₗ[ℝ] ℝ),
      (∀ k, 0 ≤ s k ∧ s k < 1) → (∀ k, |D k| ≤ D₀) →
      (∀ k l, k ≠ l → ∀ z : ℤ, c₁ ≤ |((cc k).val + s k) - ((cc l).val + s l) - z * (lev c N n : ℕ)|) →
      (∀ x : Idx c N n, ∃ k, cc k = emb c N n x) →
      (∀ u w, BS u w = BS w u) →
      (∀ u ∈ neut ι, 0 ≤ BS u u ∧
        BS u u = 2 * d * ∑ k, ∑ l, u k * u l * chainK (lev c N n) cc s D K k l) →
      ∀ a, a₀ ≤ a →
        Real.exp (-(d * Kb * cost c N n (pushR cc rt) + κ * ∑ k, rt k ^ 2)) *
            ringAvg N d K a (red c N n (pushR cc rt)) ≤
          avg (neut ι) BS (push id) (fun _ => villain a') rt ∧
        (∑ k, rt k = 0 → var (neut ι) BS (push id) (fun _ => villain a') rt ≤
          ringVar N d K a (red c N n (pushR cc rt)) + 2 * d * Kb * cost c N n (pushR cc rt)
            + 2 * κ * ∑ k, rt k ^ 2) := by
  exact cor_4_3_pf d hd hd1

end Schmid.Scale
