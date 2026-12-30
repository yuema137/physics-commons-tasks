import Mathlib.Analysis.MeanInequalities
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Complex.Norm
import Mathlib.Tactic.Linarith
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Ring

open Filter Topology ComplexConjugate
namespace LocalAudit

noncomputable def x (b : ℝ) (u : ℂ) := if b = 0 then (0 : ℝ) else u.re
noncomputable def y (b : ℝ) (u : ℂ) := u - (x b u : ℂ)

theorem row (b δ : ℝ) (u v : ℂ) :
    Complex.normSq ((b : ℂ) - δ * u) =
      (b - δ * x b u)^2 + δ^2 * Complex.normSq (y b u) ∧
    (conj u * v).re = x b u * x b v + (conj (y b u) * y b v).re := by
  by_cases h : b = 0 <;> constructor <;>
    simp [x, y, h, Complex.normSq_apply] <;> ring

theorem support (p q : ℝ) :
    Tendsto (fun s : ℝ => p ^ s * q ^ (1 - s)) (𝓝[>] 0)
      (𝓝 (if p = 0 then 0 else q)) := by
  have ht : Tendsto (fun s : ℝ => s) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  split_ifs with hp
  · subst p
    apply tendsto_const_nhds.congr'
    filter_upwards [self_mem_nhdsWithin] with s hs
    rw [Real.zero_rpow (ne_of_gt (show 0 < s from hs)), zero_mul]
  · have h₁ := (tendsto_const_nhds (x := p)).rpow ht (Or.inl hp)
    have h₂ := (tendsto_const_nhds (x := q)).rpow (tendsto_const_nhds.sub ht)
      (Or.inr (show (0 : ℝ) < 1 - 0 by norm_num))
    simpa using h₁.mul h₂

lemma tangent {v z : ℝ} (hv : 0 ≤ v) (hz : 0 ≤ z) (hz' : z ≤ 1) :
    v ^ z ≤ 1 + z * (v - 1) := by
  have h := rpow_one_add_le_one_add_mul_self (show -1 ≤ v - 1 by linarith) hz hz'
  rwa [show 1 + (v - 1) = v by ring] at h

theorem bright {s v : ℝ} (hs : 1/2 ≤ s) (ht : s < 1) (hv : 0 ≤ v) (hu : v ≤ 1) :
    s*v^2 + (1-s) - v^(2*s) ≤ 2*s*(1-s)*(1-v)^2 ∧
    s + (1-s)*v^2 - v^(2*(1-s)) ≤ s*(1-v)^2 := by
  have hz : 0 ≤ 2*s-1 := by linarith
  have hz' : 2*s-1 ≤ 1 := by linarith
  constructor
  · let f := fun w : ℝ => s*w^2 + (1-s) - w^(2*s) - 2*s*(1-s)*(1-w)^2
    have hm : MonotoneOn f (Set.Icc 0 1) := by
      apply monotoneOn_of_hasDerivWithinAt_nonneg (convex_Icc _ _)
        (f' := fun w => 2*s*(1+(2*s-1)*(w-1) - w^(2*s-1)))
      · unfold f
        exact (((continuousOn_const.mul (continuousOn_id.pow 2)).add continuousOn_const).sub
          (continuousOn_id.rpow_const (fun _ _ => Or.inr (by linarith : 0 ≤ 2*s)))).sub
          (continuousOn_const.mul ((continuousOn_const.sub continuousOn_id).pow 2))
      · intro w _
        have hw := hasDerivAt_id' w
        have hd := ((((hw.pow 2).const_mul s).add_const (1-s)).sub
          (hw.rpow_const (p := 2*s) (Or.inr (by linarith)))).sub
          ((((hw.const_sub 1).pow 2).const_mul (2*s*(1-s))))
        apply HasDerivAt.hasDerivWithinAt
        convert hd using 1
        ring
      · intro w hw
        exact mul_nonneg (by linarith) (sub_nonneg.mpr
          (tangent (interior_subset hw : w ∈ Set.Icc (0 : ℝ) 1).1 hz hz'))
    have hh := hm (show v ∈ Set.Icc (0 : ℝ) 1 from ⟨hv, hu⟩)
      (show (1 : ℝ) ∈ Set.Icc (0 : ℝ) 1 from ⟨zero_le_one, le_rfl⟩) hu
    simp only [f, Real.one_rpow] at hh
    linarith
  · have he : v^(2*(1-s)) * v^(2*s-1) = v := by
      rw [← Real.rpow_add' hv (by linarith : 2*(1-s)+(2*s-1) ≠ 0),
        show 2*(1-s)+(2*s-1) = 1 by ring, Real.rpow_one]
    have hn := Real.rpow_nonneg hv (2*(1-s))
    have h := mul_le_mul_of_nonneg_left (tangent hv hz hz') hn
    rw [he] at h
    have hw := mul_nonneg hz (sub_nonneg.mpr hu)
    have hv' : v ≤ v^(2*(1-s)) := by nlinarith [mul_nonneg hn hw]
    nlinarith [mul_le_mul_of_nonneg_right hv' hw]

-- No division by a residual mass; works also if either entry vanishes.
theorem residual (u v : ℂ) {s z : ℝ} (hs : 0 < s) (ht : s < 1)
    (hz : 0 ≤ z) (hz' : z ≤ 1) :
    (Complex.normSq u)^s * (Complex.normSq v)^(1-s) +
      z*((1-s)*Complex.normSq u+s*Complex.normSq v) ≥ -2*z*(conj u*v).re := by
  let p := Complex.normSq u
  let q := Complex.normSq v
  have hp : 0 ≤ p := Complex.normSq_nonneg _
  have hq : 0 ≤ q := Complex.normSq_nonneg _
  let a := p^s * q^(1-s)
  let b := p^(1-s) * q^s
  have ha : 0 ≤ a := mul_nonneg (Real.rpow_nonneg hp _) (Real.rpow_nonneg hq _)
  have hb : 0 ≤ b := mul_nonneg (Real.rpow_nonneg hp _) (Real.rpow_nonneg hq _)
  have he : a*b = p*q := by
    unfold a b
    rw [mul_mul_mul_comm, ← Real.rpow_add' hp (by linarith : s+(1-s) ≠ 0),
      ← Real.rpow_add' hq (by linarith : 1-s+s ≠ 0), show s+(1-s) = 1 by ring,
      show 1-s+s = 1 by ring, Real.rpow_one, Real.rpow_one]
  have hc : (conj u*v).re^2 ≤ p*q := by
    simp only [p, q, Complex.normSq_apply, Complex.mul_re, Complex.conj_re, Complex.conj_im]
    nlinarith only [sq_nonneg (u.re*v.im-u.im*v.re)]
  have hsum : -2*(conj u*v).re ≤ a+b := by
    by_contra! h
    nlinarith only [hc, he, sq_nonneg (a-b),
      mul_pos (sub_pos.mpr h) (show 0 < -2*(conj u*v).re+(a+b) by linarith)]
  have hb' : b ≤ (1-s)*p+s*q :=
    Real.geom_mean_le_arith_mean2_weighted (by linarith) hs.le hp hq (by ring)
  change a + z*((1-s)*p+s*q) ≥ _
  linarith only [mul_le_mul_of_nonneg_left hsum hz, mul_le_mul_of_nonneg_left hb' hz,
    mul_nonneg (sub_nonneg.mpr hz') ha]

theorem envelope {s l r m : ℝ} (hs : 1/2 ≤ s) (ht : s ≤ 1)
    (hl : 0 ≤ l) (hr : 0 ≤ r) (hm : 0 ≤ m) :
    let A := 2*s*(1-s)
    let z := 2*s-1
    let F := A*(1-l)+s*(1-r)-2*A*m + s*l+(1-s)*r + z*((1-s)*l+s*r)-2*z*m
    (l ≤ 2*m → F ≤ 9/8) ∧ (l ≤ 3*m → l ≤ 3/4 → F ≤ 5/4) := by
  intro A z F
  have hz : 0 ≤ z := by unfold z; linarith
  have hz' : z ≤ 1 := by unfold z; linarith
  have hA : 0 ≤ A := mul_nonneg (by linarith) (sub_nonneg.mpr ht)
  have h₀ : F ≤ A+s+z*l-2*(A+z)*m := by
    unfold F A z
    linarith only [mul_nonneg (mul_nonneg hz (sub_nonneg.mpr ht)) hr]
  have h₁ : A+s ≤ 9/8 := by unfold A; nlinarith [sq_nonneg (s-3/4)]
  constructor
  · intro h
    linarith [mul_le_mul_of_nonneg_left h hz, mul_nonneg hA hm]
  · intro h h'
    have h₂ := mul_le_mul_of_nonneg_left h (add_nonneg hA hz)
    rcases le_total z (2*A) with he | he
    · linarith [mul_le_mul_of_nonneg_right he hl]
    · have h₃ : s + A/2 ≤ 1 := by unfold A; nlinarith [sq_nonneg (1-s)]
      linarith [mul_le_mul_of_nonneg_left h' (sub_nonneg.mpr he)]

theorem strict {δ : ℝ} (h : 0 < δ) (h' : δ < 1) :
    (4:ℝ)/3 < 1+(3-2*δ)/(δ^2+2*(3-2*δ)) ∧
    (9:ℝ)/7 < 1+(4-2*δ)/(δ^2+3*(4-2*δ)) := by
  have h₃ : 0 < δ^2+2*(3-2*δ) := by nlinarith
  have h₄ : 0 < δ^2+3*(4-2*δ) := by nlinarith
  constructor <;> rw [← sub_lt_iff_lt_add', lt_div_iff₀ (by assumption)] <;>
    nlinarith [mul_lt_mul_of_pos_left h' h]

theorem witness {ι : Type} [Fintype ι] [Nontrivial ι] [DecidableEq ι] (w : ι → ι → ℝ) :
    ∃ a b : ι, a ≠ b ∧ ∀ i : ι,
      ∑ j ∈ Finset.univ.erase i, w i j ≤ ((Fintype.card ι - 1 : ℕ) : ℝ) * w a b := by
  let pairs := Finset.univ.filter (fun p : ι × ι => p.1 ≠ p.2)
  obtain ⟨u, v, huv⟩ := exists_pair_ne ι
  have hn : pairs.Nonempty := ⟨(u,v), by simp [pairs, huv]⟩
  obtain ⟨⟨a,b⟩, hab, hmax⟩ := pairs.exists_max_image (fun p => w p.1 p.2) hn
  refine ⟨a, b, (Finset.mem_filter.mp hab).2, fun i => ?_⟩
  calc
    _ ≤ ∑ _j ∈ Finset.univ.erase i, w a b := by
      apply Finset.sum_le_sum
      intro j hj
      exact hmax (i,j) (Finset.mem_filter.mpr ⟨Finset.mem_univ _, (Finset.mem_erase.mp hj).1.symm⟩)
    _ = _ := by rw [Finset.sum_const, nsmul_eq_mul, Finset.card_erase_of_mem (Finset.mem_univ _),
                     Finset.card_univ]

#print axioms row
#print axioms witness
#print axioms support
#print axioms tangent
#print axioms bright
#print axioms residual
#print axioms envelope
#print axioms strict
end LocalAudit
