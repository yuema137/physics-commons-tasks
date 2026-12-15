import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Prod
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.Topology.Defs.Filter

/- A finite cellular orientable torus map, with integer voltage on each edge.
   Its voltage cover is the actual infinite physical graph. The exact
   topological and Ising-to-polynomial reductions are stated in docs/model.md.
   No critical-temperature bound or root property is an axiom. -/
namespace IsingUpperBound

abbrev Z2 := ℤ × ℤ
abbrev Dart (m : ℕ) := Fin m × Bool

structure Network (n m : ℕ) where
  root : Fin n
  src : Fin m → Fin n
  dst : Fin m → Fin n
  shift : Fin m → Z2
  rotation : Equiv.Perm (Dart m)
  faces : List (List (Dart m))

def origin {n m} (G : Network n m) (d : Dart m) : Fin n :=
  if d.2 then G.dst d.1 else G.src d.1

def reverse {m} (d : Dart m) : Dart m := (d.1, !d.2)

def voltage {n m} (G : Network n m) (d : Dart m) : Z2 :=
  if d.2 then -G.shift d.1 else G.shift d.1

def nextFace {n m} (G : Network n m) (d : Dart m) : Dart m :=
  G.rotation.symm (reverse d)

def cyclicNext {k : ℕ} (i : Fin k) : Fin k :=
  ⟨(i.val + 1) % k, Nat.mod_lt _ (Nat.zero_lt_of_lt i.isLt)⟩

def IsFace {n m} (G : Network n m) (f : List (Dart m)) : Prop :=
  f ≠ [] ∧ (∀ i : Fin f.length, nextFace G (f.get i) = f.get (cyclicNext i)) ∧
  (f.map (voltage G)).sum = 0

abbrev LiftVertex (n : ℕ) := Fin n × Z2

def Adjacent {n m} (G : Network n m) (a b : LiftVertex n) : Prop :=
  ∃ (e : Fin m) (z : Z2),
    (a = (G.src e, z) ∧ b = (G.dst e, z + G.shift e)) ∨
    (b = (G.src e, z) ∧ a = (G.dst e, z + G.shift e))

/- These are finite certificates for connectivity of the INFINITE cover.
   Reachable representatives plus integer combinations of closed-walk
   voltages yielding both coordinate translations connect all lifts. -/
def ConnectedCover {n m} (G : Network n m) : Prop :=
  ∃ p : Fin n → Z2,
    (∀ v, Relation.ReflTransGen (Adjacent G) (G.root, 0) (v, p v)) ∧
    ∃ a b : Fin m → ℤ,
      (∑ e, a e • (p (G.src e) + G.shift e - p (G.dst e))) = (1, 0) ∧
      (∑ e, b e • (p (G.src e) + G.shift e - p (G.dst e))) = (0, 1)

def SimpleCover {n m} (G : Network n m) : Prop :=
  (∀ e, ¬(G.src e = G.dst e ∧ G.shift e = 0)) ∧
  (∀ e f,
    ((G.src e = G.src f ∧ G.dst e = G.dst f ∧ G.shift e = G.shift f) ∨
     (G.src e = G.dst f ∧ G.dst e = G.src f ∧ G.shift e = -G.shift f)) → e = f)

def Admissible {n m} (G : Network n m) (q : ℕ) : Prop :=
  SimpleCover G ∧ ConnectedCover G ∧
  (∀ d, origin G (G.rotation d) = origin G d) ∧
  (∀ d e, origin G d = origin G e → ∃ k : ℕ, (G.rotation^[k]) d = e) ∧
  G.faces.flatten.Nodup ∧ G.faces.flatten.toFinset = Finset.univ ∧
  (∀ f ∈ G.faces, IsFace G f) ∧
  n + G.faces.length = m ∧
  (∀ v : Fin n, (Finset.univ.filter (fun d : Dart m => origin G d = v)).card ≤ q)

def incidence {n m} (G : Network n m) (e : Fin m) (v : Fin n) : ℕ :=
  (if G.src e = v then 1 else 0) + (if G.dst e = v then 1 else 0)

def EvenSubgraph {n m} (G : Network n m) (A : Finset (Fin m)) : Prop :=
  ∀ v : Fin n, (∑ e ∈ A, incidence G e v) % 2 = 0

instance {n m} (G : Network n m) (A : Finset (Fin m)) : Decidable (EvenSubgraph G A) :=
  inferInstanceAs (Decidable (∀ v : Fin n, (∑ e ∈ A, incidence G e v) % 2 = 0))

def trivialHomology {n m} (G : Network n m) (A : Finset (Fin m)) : Prop :=
  (∑ e ∈ A, (G.shift e).1) % 2 = 0 ∧ (∑ e ∈ A, (G.shift e).2) % 2 = 0

instance {n m} (G : Network n m) (A : Finset (Fin m)) : Decidable (trivialHomology G A) :=
  inferInstanceAs (Decidable ((_ : ℤ) % 2 = 0 ∧ (_ : ℤ) % 2 = 0))

noncomputable def criticalPolynomial {n m} (G : Network n m) (x : ℝ) : ℝ :=
  ∑ A ∈ (Finset.univ : Finset (Fin m)).powerset,
    if EvenSubgraph G A then
      (if trivialHomology G A then 1 else -1) * x ^ A.card
    else 0

noncomputable def g (t : ℝ) : ℝ := 2*t / (1+t+Real.sqrt (1+6*t-7*t^2))
noncomputable def h (t : ℝ) : ℝ := t*(1+t)/(1-t+2*t^2)
noncomputable def tTriangle : ℝ := 2 - Real.sqrt 3
noncomputable def kappaTriangle : ℝ :=
  Filter.limUnder Filter.atTop (fun n : ℕ =>
    1 / (g^[n]) tTriangle - 2*(n : ℝ) + 2*Real.log (n : ℝ))
noncomputable def asymptoticA : ℝ := 2 / Real.log 2
noncomputable def kTriangle : ℝ :=
  asymptoticA * Real.log 6 - 2*Real.log (Real.log 2) - kappaTriangle

/- Joseph-Walsh-Boettcher Eq.(14), with exact constants, not the rounded table.
   The underlying analytic convergence theorem is cited in docs/model.md. -/
noncomputable def candidateWeight (q : ℕ) : ℝ :=
  Filter.limUnder Filter.atTop (fun n : ℕ =>
    (h^[n]) (1 / (asymptoticA * Real.log (2^(n : ℕ) * (q : ℝ)) -
      2*Real.log (Real.log (2^(n : ℕ) * (q : ℝ))) - kTriangle)))

/- P is positive below the unique physical critical root and negative above it.
   Hence P(t*(q)) >= 0 is exactly theta_c(G) <= theta*(q).
   This source-backed equivalence is NOT an assumed Lean theorem. -/
def UniversalUpperBound : Prop :=
  ∀ (q n m : ℕ) (G : Network n m),
    6 ≤ q → Admissible G q → 0 ≤ criticalPolynomial G (candidateWeight q)

/- Exact physical maximum degree; quotient loops contribute both darts. -/
def ExactMaxDegree {n m} (G : Network n m) (q : ℕ) : Prop :=
  (∀ v : Fin n, (Finset.univ.filter (fun d : Dart m => origin G d = v)).card ≤ q) ∧
  (∃ v : Fin n, (Finset.univ.filter (fun d : Dart m => origin G d = v)).card = q)

/- Excludes every graph of each smaller actual maximum degree, without a
   cell-size restriction or an assumed monotonicity of the candidate curve. -/
def NoCounterexampleBelow (q₀ : ℕ) : Prop :=
  ∀ (q n m : ℕ) (G : Network n m),
    6 ≤ q → q < q₀ → Admissible G q → ExactMaxDegree G q →
      0 ≤ criticalPolynomial G (candidateWeight q)

end IsingUpperBound
