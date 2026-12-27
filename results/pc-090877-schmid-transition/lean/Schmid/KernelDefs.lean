import Mathlib.Data.ZMod.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Complex.Exponential
import Mathlib.Topology.Algebra.InfiniteSum.Basic
import Mathlib.Analysis.Normed.Ring.Lemmas
import Mathlib.Tactic

/-!
# Kernels on rings: definitions (package 3)

Positions on the ring `ℤ/M` are measured in units of the cell: cell `i`, offset `s ∈ [0,1]`,
position `i + s` modulo `M`.  Smooth kernels live on the circle `ℝ/ℤ`, at position `(i+s)/M`.
No assumption is hidden here: these are plain definitions.
-/

namespace Schmid.Kernel

open Finset

/-- `Λ_P(t) = -log((P/π) sin(πt/P))`; `Real.log` takes the absolute value of its argument.
Even and `P`-periodic (Section 3 of the paper, there written `Lam~`). -/
noncomputable def LamP (P t : ℝ) : ℝ := -Real.log (P / Real.pi * Real.sin (Real.pi * t / P))

/-- The ring kernel `C_M`. -/
noncomputable def ringK (M : ℕ) (i j : ZMod M) : ℝ :=
  if i = j then 1 else LamP M ((i.val : ℝ) - j.val)

/-- The position of site `y` of cell `i`, in cell units. -/
noncomputable def pos {M b : ℕ} (p : ZMod M × Fin b) : ℝ := (p.1.val : ℝ) + (p.2 : ℝ) / b

/-- The kernel `C_{bM}` on sites labelled by (cell, position in the cell). -/
noncomputable def siteK (M b : ℕ) (p p' : ZMod M × Fin b) : ℝ :=
  if p = p' then 1 else LamP (b * M) (b * pos p - b * pos p')

/-- `T(y,y') = 1 + log b` on the diagonal, `log(b/|y-y'|)` off it. -/
noncomputable def logT (b : ℕ) (y y' : Fin b) : ℝ :=
  if y = y' then 1 + Real.log b else Real.log (b / |(y : ℝ) - y'|)

/-- `∑_i |u_i|_*²`, the sum over cells of the noise form, for a finite family of points with
cells `c`, offsets `s` and charges `u`. -/
noncomputable def star {ι : Type*} [Fintype ι] {κ : Type*} [DecidableEq κ]
    (c : ι → κ) (s u : ι → ℝ) : ℝ :=
  ∑ k, ∑ l, if c k = c l then (1 + min (s k) (s l)) * (u k * u l) else 0

/-- The weight `(1+|m|)⁴(1+|n|)⁴`. -/
noncomputable def kw (p : ℤ × ℤ) : ℝ := (1 + |(p.1 : ℝ)|) ^ 4 * (1 + |(p.2 : ℝ)|) ^ 4

/-- The norm `|K| = ∑ |K̂_{mn}| (1+|m|)⁴ (1+|n|)⁴`. -/
noncomputable def kNorm (a : ℤ × ℤ → ℂ) : ℝ := ∑' p, ‖a p‖ * kw p

/-- The character `e^{2πi(mx+ny)}`. -/
noncomputable def ch (p : ℤ × ℤ) (x y : ℝ) : ℂ :=
  Complex.exp (((2 * Real.pi * (p.1 * x + p.2 * y) : ℝ) : ℂ) * Complex.I)

/-- `K` is the (real part of the) Fourier series with coefficients `a`, of finite norm. -/
def IsSmooth (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ) : Prop :=
  Summable (fun p => ‖a p‖ * kw p) ∧ ∀ x y, K x y = (∑' p, a p * ch p x y).re

open Classical in
/-- `K_f(x,y) = Λ(f x - f y) - Λ(x-y) + a(x)/2 + a(y)/2`, `a = log f'`, extended by `0` to the
diagonal, for the map `f = x + s ξ(x)` of the circle `ℝ/ℤ` (`ξ'` is passed separately). -/
noncomputable def reparamK (ξ ξ' : ℝ → ℝ) (s x y : ℝ) : ℝ :=
  if ∃ z : ℤ, x - y = z then 0 else
    -Real.log |Real.sin (Real.pi * ((x + s * ξ x) - (y + s * ξ y))) / Real.sin (Real.pi * (x - y))|
      + Real.log (1 + s * ξ' x) / 2 + Real.log (1 + s * ξ' y) / 2

end Schmid.Kernel
