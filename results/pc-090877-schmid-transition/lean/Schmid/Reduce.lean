import Schmid.GasTools

/-!
# Integrating out the noise: from sites to cells
-/

namespace Schmid.Scale

set_option linter.unusedSectionVars false

open Finset Schmid.Kernel

section cellF
variable {B : Type*} [Fintype B] {G : B → B → ℝ} {f : B → ℤ → ℝ}

/-- The weight of a configuration in a cell. -/
noncomputable def cellT (G : B → B → ℝ) (f : B → ℤ → ℝ) (p : B → ℤ) : ℝ :=
  (∏ y, f y (p y)) * Real.exp (-(∑ x, ∑ y, (p x : ℝ) * p y * G x y) / 2)

lemma cellT_nonneg (f0 : ∀ y m, 0 ≤ f y m) (p : B → ℤ) : 0 ≤ cellT G f p :=
  mul_nonneg (Finset.prod_nonneg fun y _ => f0 _ _) (Real.exp_pos _).le

lemma cellT_summable (f0 : ∀ y m, 0 ≤ f y m) (sf : ∀ y, Summable (f y))
    (pG : ∀ u : B → ℝ, 0 ≤ ∑ y, ∑ y', u y * u y' * G y y') : Summable (cellT G f) := by
  refine Summable.of_nonneg_of_le (cellT_nonneg f0) (fun p => ?_) (summable_prod_sites f0 sf)
  refine mul_le_of_le_one_right (Finset.prod_nonneg fun y _ => f0 _ _) (Real.exp_le_one_iff.2 ?_)
  have := pG fun y => p y
  linarith

lemma cellF_eq (m : ℤ) : cellF G f m = ∑' p : B → ℤ, if ∑ y, p y = m then cellT G f p else 0 := rfl

lemma cellF_term_summable (f0 : ∀ y m, 0 ≤ f y m) (sf : ∀ y, Summable (f y))
    (pG : ∀ u : B → ℝ, 0 ≤ ∑ y, ∑ y', u y * u y' * G y y') (m : ℤ) :
    Summable fun p : B → ℤ => if ∑ y, p y = m then cellT G f p else 0 :=
  Summable.of_nonneg_of_le (fun p => by split_ifs; exacts [cellT_nonneg f0 p, le_rfl])
    (fun p => by split_ifs; exacts [le_rfl, cellT_nonneg f0 p]) (cellT_summable f0 sf pG)

lemma cellF_even (ef : ∀ y m, f y (-m) = f y m) (m : ℤ) : cellF G f (-m) = cellF G f m := by
  rw [cellF_eq, cellF_eq, ← (Equiv.neg (B → ℤ)).tsum_eq]
  refine tsum_congr fun p => ?_
  have h1 : (∑ y, (Equiv.neg (B → ℤ)) p y = -m) ↔ ∑ y, p y = m := by
    simp [Finset.sum_neg_distrib]
  have h2 : cellT G f ((Equiv.neg (B → ℤ)) p) = cellT G f p := by
    unfold cellT; simp [ef]
  simp only [h1, h2]

lemma cellF_nonneg (f0 : ∀ y m, 0 ≤ f y m) (m : ℤ) : 0 ≤ cellF G f m :=
  tsum_nonneg fun p => by split_ifs; exacts [cellT_nonneg f0 p, le_rfl]

lemma cellF_pos [DecidableEq B] [Nonempty B] (f0 : ∀ y m, 0 < f y m) (sf : ∀ y, Summable (f y))
    (pG : ∀ u : B → ℝ, 0 ≤ ∑ y, ∑ y', u y * u y' * G y y') (m : ℤ) : 0 < cellF G f m := by
  rw [cellF_eq]
  refine (cellF_term_summable (fun y m => (f0 y m).le) sf pG m).tsum_pos
    (fun p => by split_ifs; exacts [cellT_nonneg (fun y m => (f0 y m).le) p, le_rfl])
    (Pi.single (Classical.arbitrary B) m) ?_
  rw [ite_eq_left (by simp)]
  exact mul_pos (Finset.prod_pos fun y _ => f0 _ _) (Real.exp_pos _)

lemma cellF_summable (f0 : ∀ y m, 0 ≤ f y m) (sf : ∀ y, Summable (f y))
    (pG : ∀ u : B → ℝ, 0 ≤ ∑ y, ∑ y', u y * u y' * G y y') : Summable (cellF G f) := by
  have inj : Function.Injective fun p : B → ℤ => ((∑ y, p y : ℤ), p) := fun p q h => (Prod.mk.inj h).2
  have : Summable fun z : ℤ × (B → ℤ) => if ∑ y, z.2 y = z.1 then cellT G f z.2 else 0 := by
    rw [← inj.summable_iff]
    · exact (cellT_summable f0 sf pG).congr fun p => by simp
    · rintro ⟨m, p⟩ hz
      rw [ite_eq_right]
      intro h; exact hz ⟨p, Prod.ext h rfl⟩
  exact this.prod
end cellF

section
variable {P B κ : Type*} [Fintype P] [Fintype B] [Fintype κ] [DecidableEq κ] [DecidableEq P]

/-- The noise form on the charges. -/
noncomputable def noiseB (G : P → B → B → ℝ) :
    ((P × B → ℝ) × ℝ) →ₗ[ℝ] ((P × B → ℝ) × ℝ) →ₗ[ℝ] ℝ :=
  (bil fun p p' : P × B => if p.1 = p'.1 then G p.1 p.2 p'.2 else 0).compl₁₂
    (LinearMap.fst ℝ _ _) (LinearMap.fst ℝ _ _)

lemma noiseB_apply (G : P → B → B → ℝ) (u w : (P × B → ℝ) × ℝ) :
    noiseB G u w = ∑ x, ∑ y, ∑ y', u.1 (x, y) * w.1 (x, y') * G x y y' := by
  change ∑ p, ∑ p', u.1 p * w.1 p' * (if p.1 = p'.1 then G p.1 p.2 p'.2 else 0) = _
  rw [Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => ?_
  rw [Fintype.sum_prod_type, Finset.sum_eq_single x]
  · simp
  · intro x' _ hx; exact Finset.sum_eq_zero fun y' _ => by simp [Ne.symm hx]
  · simp

/-- `ε t t'`. -/
noncomputable def testB (S : Type*) (ε : ℝ) : ((S → ℝ) × ℝ) →ₗ[ℝ] ((S → ℝ) × ℝ) →ₗ[ℝ] ℝ :=
  ((LinearMap.mul ℝ ℝ).compl₁₂ (ε • LinearMap.snd ℝ (S → ℝ) ℝ) (LinearMap.snd ℝ (S → ℝ) ℝ))

lemma testB_apply (S : Type*) (ε : ℝ) (u w : (S → ℝ) × ℝ) : testB S ε u w = ε * u.2 * w.2 := by
  simp [testB]

/-- The comparison form of hypothesis (B). -/
noncomputable def cmpB (BA : (κ → ℝ) →ₗ[ℝ] (κ → ℝ) →ₗ[ℝ] ℝ) (e : P → κ) (r : κ → ℝ)
    (G : P → B → B → ℝ) (ε : ℝ) : ((P × B → ℝ) × ℝ) →ₗ[ℝ] ((P × B → ℝ) × ℝ) →ₗ[ℝ] ℝ :=
  BA.compl₁₂ (pull (fun p : P × B => e p.1) r) (pull (fun p : P × B => e p.1) r)
    + noiseB G + testB (P × B) ε

lemma cmpB_apply (BA : (κ → ℝ) →ₗ[ℝ] (κ → ℝ) →ₗ[ℝ] ℝ) (e : P → κ) (r : κ → ℝ)
    (G : P → B → B → ℝ) (ε : ℝ) (u w) : cmpB BA e r G ε u w =
      BA (pull (fun p : P × B => e p.1) r u) (pull (fun p : P × B => e p.1) r w)
      + ∑ x, ∑ y, ∑ y', u.1 (x, y) * w.1 (x, y') * G x y y' + ε * u.2 * w.2 := by
  rw [← noiseB_apply, ← testB_apply]; rfl

lemma push_cells (e : P → κ) (q : P × B → ℤ) :
    push (fun p : P × B => e p.1) q = push e (fun x => ∑ y, q (x, y)) := by
  funext z
  change ∑ p : P × B, (if e p.1 = z then (q p : ℝ) else 0) = ∑ x, if e x = z then ((∑ y, q (x, y) : ℤ) : ℝ) else 0
  rw [Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun x _ => ?_
  split_ifs <;> simp

lemma pushR_cells (e : P → κ) (q : P × B → ℝ) :
    pushR (fun p : P × B => e p.1) q = pushR e (fun x => ∑ y, q (x, y)) := by
  funext z
  unfold pushR
  rw [Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun x _ => ?_
  split_ifs <;> simp

lemma mul_exp_le (x : ℝ) : Real.exp (-x / 2) * x ≤ 1 := by
  have h1 := Real.add_one_le_exp (x / 2 - 1)
  have h2 : Real.exp (x / 2) = Real.exp 1 * Real.exp (x / 2 - 1) := by rw [← Real.exp_add]; ring_nf
  have h3 : (2:ℝ) ≤ Real.exp 1 := by have := Real.add_one_le_exp (1:ℝ); linarith
  have h4 := Real.exp_pos (x / 2 - 1)
  have h5 : x ≤ Real.exp (x / 2) := by rw [h2]; nlinarith
  rw [neg_div, Real.exp_neg]
  calc _ ≤ (Real.exp (x / 2))⁻¹ * Real.exp (x / 2) :=
        mul_le_mul_of_nonneg_left h5 (inv_nonneg.2 (Real.exp_pos _).le)
    _ = 1 := inv_mul_cancel₀ (Real.exp_pos _).ne'

variable {BA : (κ → ℝ) →ₗ[ℝ] (κ → ℝ) →ₗ[ℝ] ℝ} {e : P → κ} {r : κ → ℝ} {G : P → B → B → ℝ} {ε : ℝ}
  {f : P × B → ℤ → ℝ}

lemma boltz_cmp (q : P × B → ℤ) (t : ℝ) :
    (∏ p, f p (q p)) * boltz (famN (P × B) (∑ x, r x)) (cmpB BA e r G ε) (famJ _ q + t • (0, 1)) =
      Real.exp (-(ε * t ^ 2) / 2) * ((∏ x, cellT (G x) (fun y => f (x, y)) fun y => q (x, y))
        * boltz (neut κ) BA (push e (fun x => ∑ y, q (x, y)) + t • r)) := by
  have e1 : pull (fun p : P × B => e p.1) r (famJ _ q + t • (0, 1)) =
      push e (fun x => ∑ y, q (x, y)) + t • r := by
    rw [map_add, map_smul, pull_famJ, pull_test, push_cells]
  have e2 : cmpB BA e r G ε (famJ _ q + t • (0, 1)) (famJ _ q + t • (0, 1)) =
      BA (push e (fun x => ∑ y, q (x, y)) + t • r) (push e (fun x => ∑ y, q (x, y)) + t • r)
      + ∑ x, ∑ y, ∑ y', (q (x, y) : ℝ) * q (x, y') * G x y y' + ε * t ^ 2 := by
    rw [cmpB_apply, e1]; simp [famJ, pow_two, mul_assoc]
  unfold boltz
  by_cases h : famJ (P × B) q + t • ((0 : P × B → ℝ), (1:ℝ)) ∈ famN (P × B) (∑ x, r x)
  · rw [ite_eq_left h, ite_eq_left (by rw [← e1]; exact (pull_mem _ _ _).2 h), e2]
    unfold cellT
    rw [Finset.prod_mul_distrib, ← Real.exp_sum, Fintype.prod_prod_type]
    rw [show -(BA (push e (fun x => ∑ y, q (x, y)) + t • r) (push e (fun x => ∑ y, q (x, y)) + t • r)
        + ∑ x, ∑ y, ∑ y', (q (x, y) : ℝ) * q (x, y') * G x y y' + ε * t ^ 2) / 2 =
      -(ε * t ^ 2) / 2 + (∑ x, -(∑ y, ∑ y', (q (x, y) : ℝ) * q (x, y') * G x y y') / 2
        + -(BA (push e (fun x => ∑ y, q (x, y)) + t • r) (push e (fun x => ∑ y, q (x, y)) + t • r)) / 2) by
        rw [← Finset.sum_div, Finset.sum_neg_distrib]; ring, Real.exp_add, Real.exp_add]
    ring
  · rw [ite_eq_right h, ite_eq_right (fun h' => h ((pull_mem _ _ _).1 (by rw [e1]; exact h')))]
    simp

/-- **Integrating out**: the family with covariance `cmpB` is a family on `P` with the cell functions. -/
theorem cmp_eq (sBA : ∀ u w, BA u w = BA w u) (hBA : ∀ u ∈ neut κ, 0 ≤ BA u u)
    (f0 : ∀ p m, 0 ≤ f p m) (sf : ∀ p, Summable (f p))
    (pG : ∀ x (u : B → ℝ), 0 ≤ ∑ y, ∑ y', u y * u y' * G x y y')
    (hpos : 0 < gas (neut κ) BA (push e) (fun x => cellF (G x) fun y => f (x, y)) 0) :
    famAvg (∑ x, r x) (cmpB BA e r G ε) f =
      Real.exp (-ε / 2) * avg (neut κ) BA (push e) (fun x => cellF (G x) fun y => f (x, y)) r ∧
    (∑ x, r x = 0 → famVar (∑ x, r x) (cmpB BA e r G ε) f =
      var (neut κ) BA (push e) (fun x => cellF (G x) fun y => f (x, y)) r + ε) := by
  have t0 : ∀ x p, 0 ≤ cellT (G x) (fun y => f (x, y)) p := fun x p => cellT_nonneg (fun y m => f0 _ _) p
  have ts : ∀ x, Summable (cellT (G x) fun y => f (x, y)) := fun x =>
    cellT_summable (fun y m => f0 _ _) (fun y => sf _) (pG x)
  have bb : ∀ u, |boltz (neut κ) BA u| ≤ 1 := fun u => by
    rw [abs_of_nonneg (boltz_nonneg u)]; exact boltz_le_one hBA u
  have key : ∀ t : ℝ, gas (famN (P × B) (∑ x, r x)) (cmpB BA e r G ε) (famJ _) f (t • (0, 1)) =
      Real.exp (-(ε * t ^ 2) / 2) *
        gas (neut κ) BA (push e) (fun x => cellF (G x) fun y => f (x, y)) (t • r) := by
    intro t
    unfold gas
    rw [tsum_congr fun q => boltz_cmp (BA := BA) (e := e) (r := r) (G := G) (ε := ε) (f := f) q t,
      tsum_mul_left]
    congr 1
    exact cells_sum _ t0 ts (fun Q => boltz (neut κ) BA (push e Q + t • r)) fun Q => bb _
  have k1 := key 1
  have k0 := key 0
  rw [one_smul, one_smul] at k1
  rw [zero_smul, zero_smul] at k0
  simp only [ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, mul_zero, neg_zero, zero_div,
    Real.exp_zero, one_mul, one_pow, mul_one] at k0 k1
  refine ⟨?_, fun hr => ?_⟩
  · unfold famAvg avg; rw [k1, k0]; ring
  · have g2 : gas2 (famN (P × B) (∑ x, r x)) (cmpB BA e r G ε) (famJ _) f (0, 1) =
        gas2 (neut κ) BA (push e) (fun x => cellF (G x) fun y => f (x, y)) r
          + ε * gas (neut κ) BA (push e) (fun x => cellF (G x) fun y => f (x, y)) 0 := by
      have hrr : 0 ≤ BA r r := hBA r (mem_neut.2 hr)
      have b2 : ∀ Q, |boltz (neut κ) BA (push e Q) * (BA r r + ε - (BA r (push e Q)) ^ 2)| ≤
          BA r r + |ε| + BA r r := by
        intro Q
        by_cases h : push e Q ∈ neut κ
        · have c1 := cauchy_form sBA hBA h (mem_neut.2 hr)
          have c2 := hBA _ h
          have c3 := mul_exp_le (BA (push e Q) (push e Q))
          have c4 := boltz_le_one hBA (push e Q)
          have c5 := boltz_nonneg (N := neut κ) (B := BA) (push e Q)
          have c6 : boltz (neut κ) BA (push e Q) * (BA r (push e Q)) ^ 2 ≤ BA r r := by
            calc _ ≤ boltz (neut κ) BA (push e Q) * (BA (push e Q) (push e Q) * BA r r) :=
                  mul_le_mul_of_nonneg_left c1 c5
              _ = Real.exp (-(BA (push e Q) (push e Q)) / 2) * BA (push e Q) (push e Q) * BA r r := by
                  unfold boltz; rw [ite_eq_left h]; ring
              _ ≤ 1 * BA r r := mul_le_mul_of_nonneg_right c3 hrr
              _ = _ := one_mul _
          have c7 := mul_nonneg c5 (sq_nonneg (BA r (push e Q)))
          have c8 : |boltz (neut κ) BA (push e Q) * (BA r r + ε)| ≤ BA r r + |ε| := by
            rw [abs_mul, abs_of_nonneg c5]
            refine (mul_le_of_le_one_left (abs_nonneg _) c4).trans ((abs_add_le _ _).trans ?_)
            rw [abs_of_nonneg hrr]
          rw [mul_sub]
          refine (abs_sub _ _).trans (add_le_add c8 ?_)
          rw [abs_of_nonneg c7]; exact c6
        · unfold boltz; rw [ite_eq_right h, zero_mul, abs_zero]; positivity
      have s2 := cells_sum _ t0 ts _ b2
      have sF : ∀ x, Summable (cellF (G x) fun y => f (x, y)) := fun x =>
        cellF_summable (fun y m => f0 _ _) (fun y => sf _) (pG x)
      have F0 : ∀ x m, 0 ≤ cellF (G x) (fun y => f (x, y)) m := fun x m => cellF_nonneg (fun y m => f0 _ _) m
      have sP := summable_prod_sites F0 sF
      have sg : ∀ C (Ψ : (P → ℤ) → ℝ), (∀ Q, |Ψ Q| ≤ C) → Summable fun Q : P → ℤ =>
          (∏ x, cellF (G x) (fun y => f (x, y)) (Q x)) * Ψ Q := fun C Ψ hΨ => by
        refine Summable.of_norm_bounded (sP.mul_right C) fun Q => ?_
        rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (Finset.prod_nonneg fun x _ => F0 _ _)]
        exact mul_le_mul_of_nonneg_left (hΨ _) (Finset.prod_nonneg fun x _ => F0 _ _)
      have e1 : gas2 (famN (P × B) (∑ x, r x)) (cmpB BA e r G ε) (famJ _) f (0, 1) =
          ∑' q : P × B → ℤ, (∏ x, cellT (G x) (fun y => f (x, y)) fun y => q (x, y)) *
            (fun Q => boltz (neut κ) BA (push e Q) * (BA r r + ε - (BA r (push e Q)) ^ 2))
              (fun x => ∑ y, q (x, y)) := by
        unfold gas2
        refine tsum_congr fun q => ?_
        have h1 := boltz_cmp (BA := BA) (e := e) (r := r) (G := G) (ε := ε) (f := f) q 0
        simp only [zero_smul, add_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow,
          mul_zero, neg_zero, zero_div, Real.exp_zero, one_mul] at h1
        have h2 : cmpB BA e r G ε (0, 1) (0, 1) = BA r r + ε := by
          rw [cmpB_apply, pull_test]; simp
        have h3 : cmpB BA e r G ε (0, 1) (famJ _ q) = BA r (push e fun x => ∑ y, q (x, y)) := by
          rw [cmpB_apply, pull_test, pull_famJ, push_cells]; simp [famJ]
        rw [← mul_assoc, h1, h2, h3]; ring
      rw [e1, s2]
      have b3 : ∀ Q, |boltz (neut κ) BA (push e Q)| ≤ 1 := fun Q => bb _
      have e2 : gas2 (neut κ) BA (push e) (fun x => cellF (G x) fun y => f (x, y)) r =
          ∑' Q : P → ℤ, ((∏ x, cellF (G x) (fun y => f (x, y)) (Q x)) *
            (boltz (neut κ) BA (push e Q) * (BA r r + ε - (BA r (push e Q)) ^ 2))
            - ε * ((∏ x, cellF (G x) (fun y => f (x, y)) (Q x)) * boltz (neut κ) BA (push e Q))) :=
        tsum_congr fun Q => by ring
      rw [e2, (sg _ _ b2).tsum_sub ((sg _ _ b3).mul_left ε), tsum_mul_left]
      have e3 : gas (neut κ) BA (push e) (fun x => cellF (G x) fun y => f (x, y)) 0 =
          ∑' Q : P → ℤ, (∏ x, cellF (G x) (fun y => f (x, y)) (Q x)) * boltz (neut κ) BA (push e Q) :=
        tsum_congr fun Q => by rw [add_zero]
      rw [e3]
      have e4 : ∀ x m, (∑' p : B → ℤ, if ∑ y, p y = m then cellT (G x) (fun y => f (x, y)) p else 0) =
        cellF (G x) (fun y => f (x, y)) m := fun _ _ => rfl
      simp only [e4]; ring
    unfold famVar var
    rw [g2, k0, add_div, mul_div_assoc, div_self hpos.ne', mul_one]

end

end Schmid.Scale
