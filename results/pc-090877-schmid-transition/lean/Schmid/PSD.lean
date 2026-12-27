import Mathlib.Analysis.Matrix.Order
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.Normed.Ring.InfiniteSum
import Mathlib.Tactic

/-!
# Positive semidefinite real kernels on an arbitrary index type

`PSD K` : every finite sample matrix `K (φ i) (φ j)` is positive semidefinite.
Repetitions in the sample are allowed, so pull-backs along maps are immediate.
-/

namespace Schmid

open Matrix Finset

/-- A real kernel is positive semidefinite if all finite sample matrices are. -/
def PSD {ι : Type*} (K : ι → ι → ℝ) : Prop :=
  ∀ (n : ℕ) (φ : Fin n → ι), (Matrix.of fun i j => K (φ i) (φ j)).PosSemidef

namespace PSD

variable {ι κ : Type*} {K K' : ι → ι → ℝ}

lemma sample (h : PSD K) {κ : Type*} [Fintype κ] (φ : κ → ι) :
    (Matrix.of fun i j => K (φ i) (φ j)).PosSemidef := by
  have e := (Fintype.equivFin κ)
  have := (h _ (φ ∘ e.symm)).submatrix e
  convert this using 1
  ext i j; simp

lemma sum_nonneg (h : PSD K) {κ : Type*} [Fintype κ] (φ : κ → ι) (c : κ → ℝ) :
    0 ≤ ∑ i, ∑ j, c i * c j * K (φ i) (φ j) := by
  have := (h.sample φ).dotProduct_mulVec_nonneg c
  simp only [dotProduct, mulVec, star_trivial, Matrix.of_apply, Finset.mul_sum] at this
  refine this.trans_eq (Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring)

lemma symm (h : PSD K) (i j : ι) : K i j = K j i := by
  have := (h 2 ![i, j]).isHermitian.apply 1 0
  simpa using this

lemma of_sum_nonneg (hs : ∀ i j, K i j = K j i)
    (h : ∀ (n : ℕ) (φ : Fin n → ι) (c : Fin n → ℝ),
      0 ≤ ∑ i, ∑ j, c i * c j * K (φ i) (φ j)) : PSD K := by
  intro n φ
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg ?_ fun c => ?_
  · ext i j; simp [hs (φ i) (φ j)]
  · refine (h n φ c).trans_eq ?_
    simp only [dotProduct, mulVec, star_trivial, Matrix.of_apply, Finset.mul_sum]
    exact (Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring)

lemma finset_nonneg (h : PSD K) (s : Finset ι) : 0 ≤ ∑ i ∈ s, ∑ j ∈ s, K i j := by
  have := h.sum_nonneg (κ := s) (fun i => (i : ι)) (fun _ => 1)
  simp only [one_mul] at this
  rw [← Finset.sum_coe_sort s]
  refine this.trans_eq (Finset.sum_congr rfl fun i _ => ?_)
  rw [← Finset.sum_coe_sort s]

lemma comp (h : PSD K) (a : κ → ι) : PSD fun x y => K (a x) (a y) :=
  fun n φ => h n (a ∘ φ)

lemma mul (h : PSD K) (h' : PSD K') : PSD fun x y => K x y * K' x y :=
  fun n φ => (h n φ).hadamard (h' n φ)

lemma add (h : PSD K) (h' : PSD K') : PSD fun x y => K x y + K' x y :=
  fun n φ => (h n φ).add (h' n φ)

lemma smul (h : PSD K) {a : ℝ} (ha : 0 ≤ a) : PSD fun x y => a * K x y :=
  of_sum_nonneg (fun i j => by rw [h.symm]) fun n φ c => by
    refine (mul_nonneg ha (h.sum_nonneg φ c)).trans_eq ?_
    simp only [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

/-- Rank one kernels. -/
lemma rankOne (g : ι → ℝ) : PSD fun x y => g x * g y :=
  of_sum_nonneg (fun i j => mul_comm _ _) fun n φ c => by
    have : ∑ i, ∑ j, c i * c j * (g (φ i) * g (φ j)) = (∑ i, c i * g (φ i)) ^ 2 := by
      rw [sq, Finset.sum_mul_sum]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    rw [this]; positivity

lemma one : PSD fun _ _ : ι => (1 : ℝ) := by simpa using rankOne (ι := ι) fun _ => 1

lemma pow (h : PSD K) : ∀ k : ℕ, PSD fun x y => K x y ^ k
  | 0 => by simpa using one
  | k + 1 => by simpa only [pow_succ] using (h.pow k).mul h

lemma prod {σ : Type*} (s : Finset σ) {L : σ → ι → ι → ℝ} (h : ∀ x ∈ s, PSD (L x)) :
    PSD fun p r => ∏ x ∈ s, L x p r := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using one
  | insert a s ha ih =>
    simp only [Finset.prod_insert ha]
    exact (h a (by simp)).mul (ih fun x hx => h x (by simp [hx]))

/-- Pointwise limits (here: sums of series) of PSD kernels are PSD. -/
lemma hasSum {σ : Type*} {L : σ → ι → ι → ℝ} (h : ∀ x, PSD (L x))
    (hK : ∀ i j, HasSum (fun x => L x i j) (K i j)) : PSD K :=
  of_sum_nonneg (fun i j => (hK i j).unique (by simpa only [(h _).symm j i] using hK j i))
    fun n φ c => by
      have : HasSum (fun x => ∑ i, ∑ j, c i * c j * L x (φ i) (φ j))
          (∑ i, ∑ j, c i * c j * K (φ i) (φ j)) :=
        hasSum_sum fun i _ => hasSum_sum fun j _ => (hK _ _).mul_left _
      exact this.nonneg fun x => (h x).sum_nonneg φ c

/-- The entrywise exponential of a PSD kernel is PSD. -/
lemma exp (h : PSD K) : PSD fun x y => Real.exp (K x y) := by
  refine hasSum (σ := ℕ) (L := fun k x y => ((k.factorial : ℝ)⁻¹) * K x y ^ k)
    (fun k => (h.pow k).smul (by positivity)) fun i j => ?_
  have := NormedSpace.expSeries_div_hasSum_exp (𝔸 := ℝ) (K i j)
  rw [← Real.exp_eq_exp_ℝ] at this
  simpa [div_eq_inv_mul] using this

/-- Difference along two maps: `K(a·,a·) - K(a·,b·) - K(b·,a·) + K(b·,b·)` is PSD. -/
lemma diff (h : PSD K) (a b : κ → ι) :
    PSD fun x y => K (a x) (a y) - K (a x) (b y) - K (b x) (a y) + K (b x) (b y) :=
  of_sum_nonneg (fun i j => by
      rw [h.symm (a i) (a j), h.symm (a i) (b j), h.symm (b i) (a j), h.symm (b i) (b j)]; ring)
    fun n φ c => by
      have := h.sum_nonneg (κ := Fin n ⊕ Fin n) (Sum.elim (a ∘ φ) (b ∘ φ)) (Sum.elim c (-c))
      simp only [Fintype.sum_sum_type, Sum.elim_inl, Sum.elim_inr, Function.comp,
        Pi.neg_apply] at this
      refine this.trans_eq ?_
      simp only [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

/-- The sum of a summable PSD kernel over all pairs is nonnegative. -/
lemma tsum_nonneg (h : PSD K) (hs : Summable fun x : ι × ι => K x.1 x.2) :
    0 ≤ ∑' x : ι × ι, K x.1 x.2 := by
  have h1 : Filter.Tendsto (fun s : Finset ι => s ×ˢ s) Filter.atTop Filter.atTop :=
    Filter.tendsto_finsetProd_atTop.comp Filter.tendsto_atTop_diagonal
  refine ge_of_tendsto' (hs.hasSum.comp h1) fun s => ?_
  simpa [Finset.sum_product] using h.finset_nonneg s

/-- Four-term form of `diff`, summed against a PSD weight. -/
lemma tsum_diff {V : Type*} {T : ι → ι → ℝ} {L : V → V → ℝ} (hT : PSD T) (hL : PSD L)
    (a b : ι → V)
    (S1 : Summable fun y : ι × ι => T y.1 y.2 * L (a y.1) (a y.2))
    (S2 : Summable fun y : ι × ι => T y.1 y.2 * L (a y.1) (b y.2))
    (S3 : Summable fun y : ι × ι => T y.1 y.2 * L (b y.1) (a y.2))
    (S4 : Summable fun y : ι × ι => T y.1 y.2 * L (b y.1) (b y.2)) :
    0 ≤ ∑' y : ι × ι, T y.1 y.2 * L (a y.1) (a y.2) - ∑' y : ι × ι, T y.1 y.2 * L (a y.1) (b y.2)
      - ∑' y : ι × ι, T y.1 y.2 * L (b y.1) (a y.2)
      + ∑' y : ι × ι, T y.1 y.2 * L (b y.1) (b y.2) := by
  have e : ∀ y : ι × ι, T y.1 y.2 * (L (a y.1) (a y.2) - L (a y.1) (b y.2) - L (b y.1) (a y.2)
        + L (b y.1) (b y.2)) = T y.1 y.2 * L (a y.1) (a y.2) - T y.1 y.2 * L (a y.1) (b y.2)
        - T y.1 y.2 * L (b y.1) (a y.2) + T y.1 y.2 * L (b y.1) (b y.2) := fun y => by ring
  have hs := ((S1.sub S2).sub S3).add S4
  have pos := (hT.mul (hL.diff a b)).tsum_nonneg (hs.congr fun y => (e y).symm)
  rw [tsum_congr e, ((S1.sub S2).sub S3).tsum_add S4, (S1.sub S2).tsum_sub S3,
    S1.tsum_sub S2] at pos
  exact pos

end PSD
end Schmid
