import Schmid.KernelInterface
import Schmid.SecondMoment
import Schmid.Dominance
import Schmid.SiteFunctions
import Schmid.OneStep

/-!
# Scale iteration: definitions (package 4)

Charge gases on rings, the hierarchy of cells, and the cost of the test.  Plain definitions only.
-/

namespace Schmid.Scale

open Finset Schmid.Kernel

/-- The bilinear form with matrix `k`. -/
noncomputable def bil {ι : Type*} [Fintype ι] (k : ι → ι → ℝ) : (ι → ℝ) →ₗ[ℝ] (ι → ℝ) →ₗ[ℝ] ℝ :=
  LinearMap.mk₂ ℝ (fun u w => ∑ i, ∑ j, u i * w j * k i j)
    (fun u u' w => by simp only [Pi.add_apply, add_mul, Finset.sum_add_distrib])
    (fun a u w => by simp only [Pi.smul_apply, smul_eq_mul, mul_assoc, ← Finset.mul_sum])
    (fun u w w' => by simp only [Pi.add_apply, add_mul, mul_add, Finset.sum_add_distrib])
    (fun a u w => by
      simp only [Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring)

/-- Vectors of total charge `0`. -/
def neut (ι : Type*) [Fintype ι] : Submodule ℝ (ι → ℝ) where
  carrier := {u | ∑ i, u i = 0}
  add_mem' := fun {u w} hu hw => by
    simp only [Set.mem_ofPred_eq, Pi.add_apply, Finset.sum_add_distrib] at *; rw [hu, hw, add_zero]
  zero_mem' := by simp
  smul_mem' := fun a u hu => by
    simp only [Set.mem_ofPred_eq, Pi.smul_apply, smul_eq_mul, ← Finset.mul_sum] at *; rw [hu, mul_zero]

/-- The covariance `2d (C_M + K_M)` of the ring; `K` enters symmetrised, which does not change the
quadratic form (the paper's `K` is symmetric). -/
noncomputable def ringB (M : ℕ) [NeZero M] (d : ℝ) (K : ℝ → ℝ → ℝ) :
    (ZMod M → ℝ) →ₗ[ℝ] (ZMod M → ℝ) →ₗ[ℝ] ℝ :=
  bil fun i j => 2 * d * (ringK M i j +
    (K (i.val / M) (j.val / M) + K (j.val / M) (i.val / M)) / 2)

/-- Integer charges on `P`, placed at the points `e`. -/
def push {P κ : Type*} [Fintype P] [DecidableEq κ] (e : P → κ) : (P → ℤ) →+ (κ → ℝ) where
  toFun q x := ∑ i, if e i = x then (q i : ℝ) else 0
  map_zero' := by funext x; simp
  map_add' q q' := by
    funext x
    simp only [Pi.add_apply, Int.cast_add, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by split_ifs <;> simp

section
variable {S : Type*} [Fintype S] {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- `⟨cos Y⟩`, `v` the test. -/
noncomputable def avg (N : Submodule ℝ V) (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (j : (S → ℤ) →+ V)
    (f : S → ℤ → ℝ) (v : V) : ℝ := gas N B j f v / gas N B j f 0

/-- `⟨Y²⟩` for a neutral test `v`. -/
noncomputable def var (N : Submodule ℝ V) (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (j : (S → ℤ) →+ V)
    (f : S → ℤ → ℝ) (v : V) : ℝ := gas2 N B j f v / gas N B j f 0
end

/-- `Ring(N,d,Q,K)`, `Q = e^{-a}`: `⟨cos(r.X)⟩`. -/
noncomputable def ringAvg (N : ℕ) [NeZero N] (d : ℝ) (K : ℝ → ℝ → ℝ) (a : ℝ) (r : ZMod N → ℝ) : ℝ :=
  avg (neut _) (ringB N d K) (push id) (fun _ => villain a) r

/-- `Ring(N,d,Q,K)`: `⟨(r.X)²⟩` for neutral `r`. -/
noncomputable def ringVar (N : ℕ) [NeZero N] (d : ℝ) (K : ℝ → ℝ → ℝ) (a : ℝ) (r : ZMod N → ℝ) : ℝ :=
  var (neut _) (ringB N d K) (push id) (fun _ => villain a) r

/-! ### The hierarchy of cells, `b = 4c` -/

/-- `N b^n`. -/
def lev (c N : ℕ) : ℕ → ℕ
  | 0 => N
  | n + 1 => 4 * c * lev c N n

instance (c N : ℕ) [NeZero c] [NeZero N] : ∀ n, NeZero (lev c N n)
  | 0 => ‹NeZero N›
  | n + 1 => ⟨Nat.mul_ne_zero (Nat.mul_ne_zero (by norm_num) (NeZero.ne c))
      (instNeZeroNatLev c N n).out⟩

/-- The site `y` of cell `i`. -/
def site {M b : ℕ} (i : ZMod M) (y : ℕ) : ZMod (b * M) := ((b * i.val + y : ℕ) : ZMod (b * M))

/-- Sums over the cells. -/
def coarse {M : ℕ} (b : ℕ) (r : ZMod (b * M) → ℝ) (i : ZMod M) : ℝ := ∑ y : Fin b, r (site i y)

/-- The index set `S₀`: sites which are inner together with their ancestors below level `n`. -/
def Idx (c N : ℕ) : ℕ → Type
  | 0 => ZMod N
  | n + 1 => Idx c N n × Fin (2 * c)

instance (c N : ℕ) [NeZero N] : ∀ n, Fintype (Idx c N n)
  | 0 => inferInstanceAs (Fintype (ZMod N))
  | n + 1 => by have := instFintypeIdxOfNeZeroNat c N n; exact inferInstanceAs (Fintype (Idx c N n × Fin (2 * c)))

instance (c N : ℕ) : ∀ n, DecidableEq (Idx c N n)
  | 0 => inferInstanceAs (DecidableEq (ZMod N))
  | n + 1 => by have := instDecidableEqIdx c N n; exact inferInstanceAs (DecidableEq (Idx c N n × Fin (2 * c)))

/-- `S₀ → ℤ/(N b^n)`; the inner sites of a cell are `c, …, 3c-1`. -/
def emb (c N : ℕ) : ∀ n, Idx c N n → ZMod (lev c N n)
  | 0 => fun i => i
  | n + 1 => fun p => site (emb c N n p.1) (c + p.2)

/-- `r^{(n)}`: the test on the coarse ring. -/
def red (c N : ℕ) : ∀ n, (ZMod (lev c N n) → ℝ) → ZMod N → ℝ
  | 0 => fun r => r
  | n + 1 => fun r => red c N n (coarse (4 * c) r)

/-- `∑_{j<n} |r^{(j)}|²`. -/
def cost (c N : ℕ) [NeZero c] [NeZero N] : ∀ n, (ZMod (lev c N n) → ℝ) → ℝ
  | 0 => fun _ => 0
  | n + 1 => fun r => ∑ x, r x ^ 2 + cost c N n (coarse (4 * c) r)

/-- The cell function: `F_m = ∑_{q, ∑q = m} ∏ f_y(q_y) e^{-q.Gq/2}`, i.e. the Fourier coefficients of
`E ∏ f_y(X + Y_y)`, `Cov Y = G`. -/
noncomputable def cellF {B : Type*} [Fintype B] (G : B → B → ℝ) (f : B → ℤ → ℝ) (m : ℤ) : ℝ :=
  ∑' q : B → ℤ, if ∑ y, q y = m then
    (∏ y, f y (q y)) * Real.exp (-(∑ x, ∑ y, (q x : ℝ) * q y * G x y) / 2) else 0

/-! ### A general family with a test -/

/-- Pairs (charges on `S`, coefficient of the test) of total charge zero; `v₀` is the charge of the
test. -/
def famN (S : Type*) [Fintype S] (v₀ : ℝ) : Submodule ℝ ((S → ℝ) × ℝ) where
  carrier := {p | ∑ x, p.1 x + p.2 * v₀ = 0}
  add_mem' := fun {u w} hu hw => by
    simp only [Set.mem_ofPred_eq, Prod.fst_add, Prod.snd_add, Pi.add_apply,
      Finset.sum_add_distrib] at *
    linear_combination hu + hw
  zero_mem' := by simp
  smul_mem' := fun a u hu => by
    simp only [Set.mem_ofPred_eq, Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul,
      ← Finset.mul_sum] at *
    linear_combination a * hu

/-- Integer charges, test absent. -/
def famJ (S : Type*) : (S → ℤ) →+ (S → ℝ) × ℝ where
  toFun q := (fun x => (q x : ℝ), 0)
  map_zero' := by ext <;> simp
  map_add' q q' := by ext <;> simp

/-- `⟨cos Y⟩` in the family with covariance `BS` on (charges, test). -/
noncomputable def famAvg {S : Type*} [Fintype S] (v₀ : ℝ)
    (BS : (S → ℝ) × ℝ →ₗ[ℝ] (S → ℝ) × ℝ →ₗ[ℝ] ℝ) (f : S → ℤ → ℝ) : ℝ :=
  avg (famN S v₀) BS (famJ S) f (0, 1)

/-- `⟨Y²⟩`, for `v₀ = 0`. -/
noncomputable def famVar {S : Type*} [Fintype S] (v₀ : ℝ)
    (BS : (S → ℝ) × ℝ →ₗ[ℝ] (S → ℝ) × ℝ →ₗ[ℝ] ℝ) (f : S → ℤ → ℝ) : ℝ :=
  var (famN S v₀) BS (famJ S) f (0, 1)

/-- Real charges placed at the points `e`. -/
noncomputable def pushR {P κ : Type*} [Fintype P] [DecidableEq κ] (e : P → κ) (q : P → ℝ) (x : κ) : ℝ :=
  ∑ i, if e i = x then q i else 0

/-- `∑_{j<n} ∑_i q^{(j)}|_i . Γ q^{(j)}|_i`. -/
noncomputable def levelNoise {c : ℕ} (N : ℕ) [NeZero N] (Γ : Fin (2 * c) → Fin (2 * c) → ℝ) :
    ∀ n, (Idx c N n → ℝ) → ℝ
  | 0 => fun _ => 0
  | n + 1 => fun q => ∑ i : Idx c N n, ∑ y, ∑ y', q (i, y) * q (i, y') * Γ y y'
      + levelNoise N Γ n fun i => ∑ y, q (i, y)

/-- The covariance of a chain (Lemma 4.2), up to the factor `2d` and a constant which neutrality
removes: points `c k + s k` on the ring of length `M`, diagonal `D k`. -/
noncomputable def chainK {ι : Type*} [DecidableEq ι] (M : ℕ) (c : ι → ZMod M) (s D : ι → ℝ)
    (K : ℝ → ℝ → ℝ) (k l : ι) : ℝ :=
  (if k = l then D k else LamP M (((c k).val + s k) - ((c l).val + s l)))
    + K (((c k).val + s k) / M) (((c l).val + s l) / M)

end Schmid.Scale
