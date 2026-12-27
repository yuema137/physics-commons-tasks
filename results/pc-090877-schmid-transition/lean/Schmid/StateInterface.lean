import Schmid.DensityStep
import Schmid.StateMoments
import Schmid.MoebiusLift

/-!
# The interface of package 6 (Section 5, measure `P_*`; Section 6; Section 7)

Conventions.  `Q = e^{-a}`; `ω 0 = e^{iφ(1)}`, `ω k = φ(e_k)` for `k ≠ 0`, `e_k = e^{2πikx}`; a real density is
`v₀ + ∑_{0<|k|≤J} c_k e_k` with `c_{-k} = conj c_k` (`Rl c`), and `ev v₀ J c ω = e^{iφ(v)}`.  In the paper `c_k = v_{-k}`.
`IsLim d a μ l Q`: `Q` is a limit, along a filter `l ≤ atTop`, of the path measures of the rings with `n + 4` sites.
It exists (`exists_limit`); that it is unique is not claimed.  `th ω` evaluates polynomials in the dual variables:
`mode g ↦ i φ(e_{-g})`, the action of `∂/∂v_g`.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel MvPolynomial

/-- **The measure `P_*`.**  Existence, support, `Ψ(v) = E_*[e^{iφ(v)}]`, second moments, all moments finite. -/
theorem state_exists {d a : ℝ} (hd : 0 < d) (ha : 0 < a) :
    ∃ (μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)) (l : Filter ℕ) (Q : ProbabilityMeasure Om), IsLim d a μ l Q ∧
    (∀ᵐ ω ∂(Q : Measure Om), ‖ω 0‖ = 1 ∧ ∀ k ≠ 0, ω (-k) = (starRingEnd ℂ) (ω k)) ∧
    (∀ (v₀ J : ℕ) (c : ℤ → ℂ), Rl c → ∀ Ψ : ℝ,
      Tendsto (fun n : ℕ => ringAvg (n + 1) d (fun _ _ => 0) a (mass (n + 1) (trigF v₀ J c))) atTop (𝓝 Ψ) →
        ∫ ω, ev v₀ J c ω ∂(Q : Measure Om) = Ψ) ∧
    (∀ k : ℤ, k ≠ 0 → Integrable (fun ω : Om => ‖ω k‖ ^ 2) (Q : Measure Om) ∧ ∫ ω, ‖ω k‖ ^ 2 ∂(Q : Measure Om) ≤ d / |(k:ℝ)|) ∧
    ∀ (v₀ : ℕ) (p : Modes ℂ), Integrable (fun ω => ω 0 ^ v₀ * th ω p) (Q : Measure Om) := by
  obtain ⟨μ, l, Q, h⟩ := exists_limit hd.le ha
  refine ⟨μ, l, Q, h, support h, fun v₀ J c hc Ψ hΨ => ?_, fun k hk => state_second h hd.le ha hk,
    fun v₀ p => lim_int h (((Gr.coord 0).pow v₀).mul (th_gr p))⟩
  have nb := h.1
  have t' := (hΨ.comp ((tendsto_add_atTop_nat 3).mono_left h.2.1)).ofReal
  exact tendsto_nhds_unique (lim_avg h v₀ J hc) (by push_cast; exact t')

/-- **Lemma 6.2.** -/
theorem moments {d : ℝ} (hd : 0 < d) : ∃ ε : ℝ, 0 < ε ∧ ∀ (N : ℕ) [NeZero N] (a : ℝ), 0 < a → ∀ v : ZMod N → ℝ,
    (Summable fun q => wgt (rB N d) a v q * Real.exp (ε * ∑' m : ℤ, if m = 0 then 0 else ‖Um N m (push id q + v)‖ ^ 2 / (1 + |(m:ℝ)|) ^ 3)) ∧
    (∑' q, wgt (rB N d) a v q * Real.exp (ε * ∑' m : ℤ, if m = 0 then 0 else ‖Um N m (push id q + v)‖ ^ 2 / (1 + |(m:ℝ)|) ^ 3)) / Z0 N d a ≤ 2 :=
  lemma_6_2 hd

/-- **Theorem 6.3**, transposed, for all moments: right and left Ward identities, every charge `v₀ ≥ 0`. -/
theorem ward {d : ℝ} (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ : ℝ, 0 < a₀ ∧ ∀ a, a₀ ≤ a →
    ∀ (μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)) (l : Filter ℕ) (Q : ProbabilityMeasure Om), IsLim d a μ l Q →
    ∀ (v₀ n : ℕ), 1 ≤ n → ∀ p : Modes ℂ,
      ∫ ω, ω 0 ^ v₀ * th ω (wardR (v₀:ℂ) (d:ℂ) n p) ∂(Q : Measure Om) = 0 ∧
      ∫ ω, ω 0 ^ v₀ * th ω (wardL (v₀:ℂ) (d:ℂ) n p) ∂(Q : Measure Om) = 0 :=
  ward_poly hd hd1

/-- **Proposition 7.1.**  `F` is the cumulative function of any bounded density of charge one. -/
theorem charge_one_const {d : ℝ} (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ C : ℝ, 0 < a₀ ∧ 0 < C ∧
    ∀ (F : ℝ → ℝ) (W : ℝ), IsTest F W 1 → ∀ a, a₀ ≤ a →
    Tendsto (fun n : ℕ => ringAvg (n + 1) d (fun _ _ => 0) a (mass (n + 1) F)) atTop (𝓝 C) :=
  prop71 hd hd1

/-- **Corollary 7.2.**  The path is constant with probability at least `C > 0`, `C` depending on `d` only. -/
theorem constant_prob {d : ℝ} (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ C : ℝ, 0 < a₀ ∧ 0 < C ∧ ∀ a, a₀ ≤ a →
    ∀ (μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)) (l : Filter ℕ) (Q : ProbabilityMeasure Om), IsLim d a μ l Q →
      C ≤ (Q : Measure Om).real {ω | ∀ k ≠ 0, ω k = 0} := by
  obtain ⟨a₀, C, h0, hC, H⟩ := charge_one hd hd1
  exact ⟨a₀, C, h0, hC, fun a ha μ l Q h => cor72 h (H a ha μ l Q h).2⟩

end Schmid.Scale
