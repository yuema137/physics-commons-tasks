import Schmid.ChainLimit
import Mathlib.Analysis.Calculus.MeanValue

/-!
# Theorems 5.1 and 6.1: the limit `N → ∞` of the rings, and smooth maps of the circle
-/

namespace Schmid.Scale

open Finset Schmid.Kernel Filter Topology

/-- Two sequences with eventual lower bounds by each other have the same limit. -/
lemma cross_limit {x y a b : ℕ → ℝ} {B : ℝ} (ha : Tendsto (fun n => x n - a n) atTop (𝓝 0))
    (hb : Tendsto (fun n => y n - b n) atTop (𝓝 0)) (Ba : ∀ n, a n ≤ B) (Bb : ∀ n, b n ≤ B)
    (h1 : ∀ n, 3 ≤ n → ∀ δ, 0 < δ → ∃ p₀ : ℕ, ∀ p, p₀ ≤ p → a n - δ ≤ y p)
    (h2 : ∀ n, 3 ≤ n → ∀ δ, 0 < δ → ∃ p₀ : ℕ, ∀ p, p₀ ≤ p → b n - δ ≤ x p) :
    ∃ Ψ, Tendsto x atTop (𝓝 Ψ) ∧ Tendsto y atTop (𝓝 Ψ) ∧ (∀ n, 3 ≤ n → a n ≤ Ψ) ∧ ∀ n, 3 ≤ n → b n ≤ Ψ := by
  have sup : ∀ a : ℕ → ℝ, (∀ n, a n ≤ B) → ∃ A, (∀ n, 3 ≤ n → a n ≤ A) ∧ ∀ δ, 0 < δ → ∃ n, 3 ≤ n ∧ A - δ < a n := by
    intro a Ba
    have bd : BddAbove (a '' Set.Ici 3) := ⟨B, by rintro _ ⟨n, _, rfl⟩; exact Ba n⟩
    refine ⟨sSup (a '' Set.Ici 3), fun n hn => le_csSup bd ⟨n, hn, rfl⟩, fun δ hδ => ?_⟩
    obtain ⟨_, ⟨n, hn, rfl⟩, h⟩ := exists_lt_of_lt_csSup (s := a '' Set.Ici 3) ⟨a 3, 3, le_refl (3:ℕ), rfl⟩
      (show sSup (a '' Set.Ici 3) - δ < sSup (a '' Set.Ici 3) by linarith)
    exact ⟨n, hn, h⟩
  obtain ⟨A, A1, A2⟩ := sup a Ba
  obtain ⟨A', A1', A2'⟩ := sup b Bb
  have lowy : ∀ δ, 0 < δ → ∀ᶠ p in atTop, A - δ ≤ y p := fun δ hδ => by
    obtain ⟨n, hn, h⟩ := A2 (δ / 2) (by linarith)
    obtain ⟨p₀, hp⟩ := h1 n hn (δ / 2) (by linarith)
    filter_upwards [eventually_ge_atTop p₀] with p hpp
    have := hp p hpp; linarith
  have lowx : ∀ δ, 0 < δ → ∀ᶠ p in atTop, A' - δ ≤ x p := fun δ hδ => by
    obtain ⟨n, hn, h⟩ := A2' (δ / 2) (by linarith)
    obtain ⟨p₀, hp⟩ := h2 n hn (δ / 2) (by linarith)
    filter_upwards [eventually_ge_atTop p₀] with p hpp
    have := hp p hpp; linarith
  have upx : ∀ δ, 0 < δ → ∀ᶠ p in atTop, x p ≤ A + δ := fun δ hδ => by
    filter_upwards [eventually_ge_atTop 3, ha.eventually (gt_mem_nhds hδ)] with p hp h
    have := A1 p hp; linarith
  have upy : ∀ δ, 0 < δ → ∀ᶠ p in atTop, y p ≤ A' + δ := fun δ hδ => by
    filter_upwards [eventually_ge_atTop 3, hb.eventually (gt_mem_nhds hδ)] with p hp h
    have := A1' p hp; linarith
  have e1 : A ≤ A' := le_of_forall_pos_le_add fun δ hδ => by
    obtain ⟨p, h3, h4⟩ := ((lowy (δ / 2) (by linarith)).and (upy (δ / 2) (by linarith))).exists
    linarith
  have e2 : A' ≤ A := le_of_forall_pos_le_add fun δ hδ => by
    obtain ⟨p, h3, h4⟩ := ((lowx (δ / 2) (by linarith)).and (upx (δ / 2) (by linarith))).exists
    linarith
  obtain rfl : A = A' := le_antisymm e1 e2
  have fin : ∀ z : ℕ → ℝ, (∀ δ, 0 < δ → ∀ᶠ p in atTop, A - δ ≤ z p) → (∀ δ, 0 < δ → ∀ᶠ p in atTop, z p ≤ A + δ) →
      Tendsto z atTop (𝓝 A) := fun z l u => by
    rw [Metric.tendsto_atTop']
    intro δ hδ
    obtain ⟨n, hn⟩ := eventually_atTop.1 ((l (δ / 2) (by linarith)).and (u (δ / 2) (by linarith)))
    refine ⟨n, fun p hp => ?_⟩
    have := hn p hp.le
    rw [Real.dist_eq, abs_lt]; constructor <;> linarith [this.1, this.2]
  exact ⟨A, fin x lowx upx, fin y lowy upy, A1, A1'⟩

lemma cov_shift {ι : Type*} [Fintype ι] {u : ι → ℝ} (hu : ∑ k, u k = 0) {A A' : ι → ι → ℝ} (h : ι → ℝ)
    (hA : ∀ k l, A k l = A' k l + (h k + h l)) : ∑ k, ∑ l, u k * u l * A k l = ∑ k, ∑ l, u k * u l * A' k l := by
  have e : ∀ k l, u k * u l * A k l = u k * u l * A' k l + (u k * h k) * u l + u k * (u l * h l) := fun k l => by
    rw [hA]; ring
  simp only [e, Finset.sum_add_distrib, ← Finset.mul_sum, hu, mul_zero, Finset.sum_const_zero, add_zero,
    ← Finset.sum_mul, zero_mul]

/-- The ring as a chain with `X k = k/P`. -/
lemma ring_cov (P : ℕ) [NeZero P] (hP : 1 < P) (d : ℝ) (K : ℝ → ℝ → ℝ) {u : ZMod P → ℝ} (hu : ∑ k, u k = 0) :
    ringB P d K u u = 2 * d * ∑ k, ∑ l, u k * u l * ((if k = l then 1 + Real.log (P / Real.pi) else
      -Real.log |Real.sin (Real.pi * ((k.val : ℝ) / P - (l.val : ℝ) / P))|) + K (k.val / P) (l.val / P)) := by
  have hP0 := P_pos P
  rw [ringB_form]; congr 1
  refine cov_shift hu (fun _ => -Real.log (P / Real.pi) / 2) fun k l => ?_
  unfold ringK
  by_cases h : k = l
  · rw [ite_eq_left h, ite_eq_left h]; ring
  · rw [ite_eq_right h, ite_eq_right h, LamP]
    have hne : (k.val : ℤ) ≠ l.val := fun h' => h (ZMod.val_injective P (by exact_mod_cast h'))
    have e : Real.pi * ((k.val : ℝ) - l.val) / P = Real.pi * ((k.val : ℝ) / P - (l.val : ℝ) / P) := by ring
    have h1 : Real.sin (Real.pi * ((k.val : ℝ) / P - (l.val : ℝ) / P)) ≠ 0 := sin_ne fun z hz => by
      have h2 : ((k.val : ℤ) : ℝ) - ((l.val : ℤ) : ℝ) = ((z * P : ℤ) : ℝ) := by
        push_cast; rw [← hz]; field_simp
      have h3 : (k.val : ℤ) - l.val = z * P := by exact_mod_cast h2
      have a1 := ZMod.val_lt k; have a2 := ZMod.val_lt l
      have t1 : z < 1 := by by_contra hcon; push Not at hcon; nlinarith
      have t2 : -1 < z := by by_contra hcon; push Not at hcon; nlinarith
      obtain rfl : z = 0 := by omega
      omega
    rw [e, Real.log_mul (by positivity) h1, Real.log_abs]; ring

/-- A map of the circle: lift `f`, inverse lift `g`, difference quotients between `m` and `m'`; and
`l`, which is `log f'` in the applications. The kernels `K` (in the coordinate `x`) and `K'` (in the
coordinate `f x`) correspond to each other. -/
def Corr (f g l : ℝ → ℝ) (m m' s : ℝ) (K K' : ℝ → ℝ → ℝ) : Prop :=
  0 < m ∧ 0 < m' ∧ (∀ x, f (x + 1) = f x + 1) ∧ (∀ x, g (f x) = x) ∧ (∀ x, f (g x) = x) ∧
  (∀ x y, x ≤ y → m * (y - x) ≤ f y - f x ∧ f y - f x ≤ m' * (y - x)) ∧ (∀ x, |l x| ≤ s) ∧
  ∀ x y : ℝ, (∀ z : ℤ, x - y ≠ z) →
    -Real.log |Real.sin (Real.pi * (f x - f y))| + K' (f x) (f y) + (l x / 2 + l y / 2) =
      -Real.log |Real.sin (Real.pi * (x - y))| + K x y

section corr
variable {f g l : ℝ → ℝ} {m m' s : ℝ} {K K' : ℝ → ℝ → ℝ} (h : Corr f g l m m' s K K')
include h

lemma corr_inv_one (x : ℝ) : g (x + 1) = g x + 1 := by
  obtain ⟨_, _, h1, h2, h3, _⟩ := h
  have := h1 (g x); rw [h3] at this; rw [← this, h2]

lemma corr_inv_gap {x y : ℝ} (hxy : x ≤ y) : 1 / m' * (y - x) ≤ g y - g x ∧ g y - g x ≤ 1 / m * (y - x) := by
  obtain ⟨m0, m0', _, h2, h3, h4, _⟩ := h
  have hg : g x ≤ g y := by
    by_contra hcon; push Not at hcon
    have := (h4 _ _ hcon.le).1
    rw [h3, h3] at this; nlinarith
  obtain ⟨q1, q2⟩ := h4 _ _ hg
  rw [h3, h3] at q1 q2
  constructor
  · rw [one_div, inv_mul_le_iff₀ m0']; exact q2
  · rw [one_div, ← div_eq_inv_mul, le_div_iff₀ m0]; linarith

lemma chain_f (P : ℕ) [NeZero P] : IsChain P m m' fun k : ℤ => f ((k:ℝ) / P) := by
  have hP := P_pos P
  obtain ⟨m0, m0', h1, h2, h3, h4, _⟩ := h
  constructor
  · intro k; beta_reduce; rw [← h1]; congr 1; push_cast; field_simp
  · intro k; beta_reduce
    have := h4 ((k:ℝ) / P) (((k + 1 : ℤ) : ℝ) / P) (div_le_div_of_nonneg_right (by push_cast; linarith) hP.le)
    have e : ((k + 1 : ℤ) : ℝ) / P - (k:ℝ) / P = 1 / P := by push_cast; ring
    rw [e, mul_one_div, mul_one_div] at this; exact this

lemma chain_g (P : ℕ) [NeZero P] : IsChain P (1 / m') (1 / m) fun k : ℤ => g ((k:ℝ) / P) := by
  have hP := P_pos P
  constructor
  · intro k; beta_reduce; rw [← corr_inv_one h]; congr 1; push_cast; field_simp
  · intro k; beta_reduce
    have := corr_inv_gap h (x := (k:ℝ) / P) (y := ((k + 1 : ℤ) : ℝ) / P)
      (div_le_div_of_nonneg_right (by push_cast; linarith) hP.le)
    have e : ((k + 1 : ℤ) : ℝ) / P - (k:ℝ) / P = 1 / P := by push_cast; ring
    rw [e, mul_one_div, mul_one_div] at this; exact this

lemma test_g {F : ℝ → ℝ} {W v₀ : ℝ} (hF : IsTest F W v₀) : IsTest (fun x => F (g x)) (W / m) v₀ := by
  have m0 := h.1
  constructor
  · intro x y
    refine (hF.1 _ _).trans ?_
    rw [div_mul_eq_mul_div, mul_div_assoc]
    refine mul_le_mul_of_nonneg_left ?_ hF.nonneg
    wlog hxy : x ≤ y generalizing x y
    · rw [abs_sub_comm, abs_sub_comm x]; exact this y x (le_of_not_ge hxy)
    have hg := corr_inv_gap h hxy
    have := h.2.1
    have h0 : 0 ≤ g y - g x := le_trans (mul_nonneg (by positivity) (by linarith)) hg.1
    rw [abs_sub_comm, abs_of_nonneg h0, abs_sub_comm, abs_of_nonneg (by linarith : 0 ≤ y - x)]
    exact hg.2.trans_eq (by ring)
  · intro x; beta_reduce; rw [corr_inv_one h, hF.2]
end corr

lemma selfE {P : ℕ} [NeZero P] {k k' l s : ℝ} (h1 : |k| ≤ 1 / 48) (h2 : |k'| ≤ 1 / 48) (h3 : |l| ≤ s) :
    |1 + Real.log (P / Real.pi) + k - k' + l - Real.log P| ≤ 2 + Real.log Real.pi + s := by
  rw [Real.log_div (P_pos P).ne' Real.pi_pos.ne']
  have h0 : 0 ≤ Real.log Real.pi := Real.log_nonneg (by linarith [Real.pi_gt_three])
  rw [abs_le] at *
  constructor <;> linarith [h1.1, h1.2, h2.1, h2.2, h3.1, h3.2]

/-- **Both comparisons of Theorem 6.1**, for arbitrary corresponding kernels. `x`-side: ring with `K` and
test `F`; `f x`-side: ring with `K'` and test `F ∘ g`. -/
theorem transport (d : ℝ) (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ C : ℝ, 0 < a₀ ∧ 0 ≤ C ∧
    ∀ (f g l : ℝ → ℝ) (m m' s : ℝ) (K K' : ℝ → ℝ → ℝ) (aK aK' : ℤ × ℤ → ℂ),
    Corr f g l m m' s K K' → IsSmooth K aK → kNorm aK ≤ 1 / 48 → IsSmooth K' aK' → kNorm aK' ≤ 1 / 48 →
    ∀ (F : ℝ → ℝ) (W v₀ : ℝ), IsTest F W v₀ → ∀ a a' : ℝ, a₀ ≤ a → a₀ ≤ a' →
    (∃ Ψ, Tendsto (fun n : ℕ => ringAvg (n + 1) d K a (mass (n + 1) F)) atTop (𝓝 Ψ) ∧
      Tendsto (fun n : ℕ => ringAvg (n + 1) d K' a' (mass (n + 1) fun x => F (g x))) atTop (𝓝 Ψ) ∧
      ∀ n : ℕ, 3 ≤ n → Real.exp (-(C * W ^ 2 / (n + 1 : ℕ))) * ringAvg (n + 1) d K a (mass (n + 1) F) ≤ Ψ) ∧
    (v₀ = 0 → ∃ V, Tendsto (fun n : ℕ => ringVar (n + 1) d K a (mass (n + 1) F)) atTop (𝓝 V) ∧
      Tendsto (fun n : ℕ => ringVar (n + 1) d K' a' (mass (n + 1) fun x => F (g x))) atTop (𝓝 V) ∧
      ∀ n : ℕ, 3 ≤ n → V ≤ ringVar (n + 1) d K a (mass (n + 1) F) + C * W ^ 2 / (n + 1 : ℕ)) := by
  obtain ⟨a₀, C, ha₀, hC, H⟩ := chain_limit d hd hd1
  refine ⟨a₀, C, ha₀, hC, fun f g l m m' s K K' aK aK' hcor hK hk hK' hk' F W v₀ hF a a' ha ha' => ?_⟩
  have hFg := test_g hcor hF
  have m0 := hcor.1
  have m0' := hcor.2.1
  have a0 := ha₀.trans_le ha
  have a0' := ha₀.trans_le ha'
  obtain ⟨-, -, f1, gf, fg, -, hl, rel⟩ := id hcor
  -- chain = ring with `K'`, points `g (k/P)`, compared with the ring with `K`
  have D1 : ∀ n : ℕ, 3 ≤ n → ∀ δ, 0 < δ → ∃ p₀ : ℕ, ∀ p, p₀ ≤ p →
      Real.exp (-(C * W ^ 2 / (n + 1 : ℕ))) * ringAvg (n + 1) d K a (mass (n + 1) F) - δ ≤
        ringAvg (p + 1) d K' a' (mass (p + 1) fun x => F (g x)) ∧
      (v₀ = 0 → ringVar (p + 1) d K' a' (mass (p + 1) fun x => F (g x)) ≤
        ringVar (n + 1) d K a (mass (n + 1) F) + C * W ^ 2 / (n + 1 : ℕ) + δ) := by
    intro n hn δ hδ
    obtain ⟨P₀, h1⟩ := H (1 / m') (1 / m) (2 + Real.log Real.pi + s) a' (by positivity) (by positivity) a0'
      (n + 1) (by omega) W δ hδ
    refine ⟨P₀ + 1, fun p hp => ?_⟩
    have hch := chain_g hcor (p + 1)
    have h2 := h1 (p + 1) (by omega) K aK hK hk F v₀ hF _ hch
      (fun k => 1 + Real.log ((p + 1 : ℕ) / Real.pi) + K' ((k.val : ℝ) / (p + 1 : ℕ)) ((k.val : ℝ) / (p + 1 : ℕ))
        - K (g ((k.val : ℝ) / (p + 1 : ℕ))) (g ((k.val : ℝ) / (p + 1 : ℕ))) + l (g ((k.val : ℝ) / (p + 1 : ℕ))))
      (fun k => selfE ((smooth_bound hK' _ _).trans hk') ((smooth_bound hK _ _).trans hk) (hl _))
      (ringB (p + 1) d K') (ringB_symm _ d K')
      (fun u hu => ⟨ringB_nonneg _ hd.le K' aK' hK' hk' u hu, by
        have hu0 : ∑ k, u k = 0 := mem_neut.1 hu
        rw [ring_cov (p + 1) (by omega) d K' hu0]
        congr 1
        refine cov_shift hu0 (fun k => -l (g ((k.val : ℝ) / (p + 1 : ℕ))) / 2) fun k j => ?_
        by_cases hkj : k = j
        · subst hkj
          rw [ite_eq_left rfl, ite_eq_left rfl]; push_cast; ring
        · rw [ite_eq_right hkj, ite_eq_right hkj]
          have r := rel (g ((k.val : ℝ) / (p + 1 : ℕ))) (g ((j.val : ℝ) / (p + 1 : ℕ))) fun z hz => by
            have := chain_far hch (by positivity) hkj z
            beta_reduce at this
            push_cast at hz this
            rw [hz, sub_self, abs_zero] at this
            exact absurd this (not_le.2 (by positivity))
          rw [fg, fg] at r
          push_cast at r ⊢
          linarith⟩) a ha
    have e : chainTest (p + 1) F (fun k : ℤ => g ((k:ℝ) / (p + 1 : ℕ))) = mass (p + 1) fun x => F (g x) := by
      funext k; unfold chainTest mass; push_cast; rfl
    rw [e] at h2
    exact h2
  -- chain = ring with `K`, points `f (k/P)`, compared with the ring with `K'`
  have D2 : ∀ n : ℕ, 3 ≤ n → ∀ δ, 0 < δ → ∃ p₀ : ℕ, ∀ p, p₀ ≤ p →
      Real.exp (-(C * (W / m) ^ 2 / (n + 1 : ℕ))) * ringAvg (n + 1) d K' a' (mass (n + 1) fun x => F (g x)) - δ ≤
        ringAvg (p + 1) d K a (mass (p + 1) F) ∧
      (v₀ = 0 → ringVar (p + 1) d K a (mass (p + 1) F) ≤
        ringVar (n + 1) d K' a' (mass (n + 1) fun x => F (g x)) + C * (W / m) ^ 2 / (n + 1 : ℕ) + δ) := by
    intro n hn δ hδ
    obtain ⟨P₀, h1⟩ := H m m' (2 + Real.log Real.pi + s) a m0 m0' a0 (n + 1) (by omega) (W / m) δ hδ
    refine ⟨P₀ + 1, fun p hp => ?_⟩
    have hch := chain_f hcor (p + 1)
    have h2 := h1 (p + 1) (by omega) K' aK' hK' hk' (fun x => F (g x)) v₀ hFg _ hch
      (fun k => 1 + Real.log ((p + 1 : ℕ) / Real.pi) + K ((k.val : ℝ) / (p + 1 : ℕ)) ((k.val : ℝ) / (p + 1 : ℕ))
        - K' (f ((k.val : ℝ) / (p + 1 : ℕ))) (f ((k.val : ℝ) / (p + 1 : ℕ))) + -l ((k.val : ℝ) / (p + 1 : ℕ)))
      (fun k => selfE ((smooth_bound hK _ _).trans hk) ((smooth_bound hK' _ _).trans hk') (by rw [abs_neg]; exact hl _))
      (ringB (p + 1) d K) (ringB_symm _ d K)
      (fun u hu => ⟨ringB_nonneg _ hd.le K aK hK hk u hu, by
        have hu0 : ∑ k, u k = 0 := mem_neut.1 hu
        rw [ring_cov (p + 1) (by omega) d K hu0]
        congr 1
        refine cov_shift hu0 (fun k => l ((k.val : ℝ) / (p + 1 : ℕ)) / 2) fun k j => ?_
        by_cases hkj : k = j
        · subst hkj
          rw [ite_eq_left rfl, ite_eq_left rfl]; push_cast; ring
        · rw [ite_eq_right hkj, ite_eq_right hkj]
          have r := rel ((k.val : ℝ) / (p + 1 : ℕ)) ((j.val : ℝ) / (p + 1 : ℕ)) fun z hz => by
            have e2 : f ((k.val : ℝ) / (p + 1 : ℕ)) = f ((j.val : ℝ) / (p + 1 : ℕ)) + z := by
              have : ∀ (x : ℝ) (z : ℤ), f (x + z) = f x + z := by
                have ft : IsTest f (max m m') 1 := ⟨fun x y => by
                  wlog hxy : x ≤ y generalizing x y
                  · rw [abs_sub_comm, abs_sub_comm x]; exact this y x (le_of_not_ge hxy)
                  have h4 := hcor.2.2.2.2.2.1 x y hxy
                  have h5 := le_max_right m m'
                  rw [abs_sub_comm, abs_of_nonneg (le_trans (mul_nonneg m0.le (by linarith)) h4.1),
                    abs_sub_comm, abs_of_nonneg (by linarith : 0 ≤ y - x)]
                  exact h4.2.trans (mul_le_mul_of_nonneg_right h5 (by linarith)), f1⟩
                intro x z; have := ft.add_int x z; rw [mul_one] at this; exact this
              rw [← this]; congr 1; linarith
            have := chain_far hch m0 hkj z
            beta_reduce at this
            push_cast at e2 this
            rw [e2, show ∀ q : ℝ, q + (z:ℝ) - q - z = 0 by intro q; ring, abs_zero] at this
            exact absurd this (not_le.2 (by positivity))
          push_cast at r ⊢
          linarith⟩) a' ha'
    have e : chainTest (p + 1) (fun x => F (g x)) (fun k : ℤ => f ((k:ℝ) / (p + 1 : ℕ))) = mass (p + 1) F := by
      funext k; unfold chainTest mass; simp only [gf]; push_cast; rfl
    rw [e] at h2
    exact h2
  -- limits
  have elim : ∀ w : ℝ, Tendsto (fun n : ℕ => C * w ^ 2 / ((n + 1 : ℕ) : ℝ)) atTop (𝓝 0) := fun w =>
    (tendsto_const_div_atTop_nhds_zero_nat (C * w ^ 2)).comp (tendsto_add_atTop_nat 1)
  have e0 : ∀ (w : ℝ) (n : ℕ), 0 ≤ C * w ^ 2 / ((n + 1 : ℕ) : ℝ) := fun w n => by positivity
  have glim : ∀ (w : ℝ) (x : ℕ → ℝ), (∀ n, 0 ≤ x n) → (∀ n, x n ≤ 1) →
      Tendsto (fun n : ℕ => x n - Real.exp (-(C * w ^ 2 / ((n + 1 : ℕ) : ℝ))) * x n) atTop (𝓝 0) := by
    intro w x x0 x1
    refine squeeze_zero (fun n => ?_) (fun n => ?_) (elim w)
    · have := mul_le_of_le_one_left (x0 n) (Real.exp_le_one_iff.2 (neg_nonpos.2 (e0 w n))); linarith
    · have h1 := Real.add_one_le_exp (-(C * w ^ 2 / ((n + 1 : ℕ) : ℝ)))
      have h2 := mul_le_mul_of_nonneg_right h1 (x0 n)
      have h3 := mul_le_of_le_one_right (e0 w n) (x1 n)
      linarith
  constructor
  · have x0 := fun n : ℕ => ringAvg_nonneg (N := n + 1) hd.le hK hk a0 (mass (n + 1) F)
    have x1 := fun n : ℕ => ringAvg_le_one (N := n + 1) hd.le hK hk a0 (mass (n + 1) F)
    have y0 := fun n : ℕ => ringAvg_nonneg (N := n + 1) hd.le hK' hk' a0' (mass (n + 1) fun x => F (g x))
    have y1 := fun n : ℕ => ringAvg_le_one (N := n + 1) hd.le hK' hk' a0' (mass (n + 1) fun x => F (g x))
    obtain ⟨Ψ, h1, h2, h3, _⟩ := cross_limit (B := 1) (glim W _ x0 x1) (glim (W / m) _ y0 y1)
      (fun n => (mul_le_of_le_one_left (x0 n) (Real.exp_le_one_iff.2 (neg_nonpos.2 (e0 W n)))).trans (x1 n))
      (fun n => (mul_le_of_le_one_left (y0 n) (Real.exp_le_one_iff.2 (neg_nonpos.2 (e0 (W / m) n)))).trans (y1 n))
      (fun n hn δ hδ => (D1 n hn δ hδ).imp fun _ h p hp => (h p hp).1)
      (fun n hn δ hδ => (D2 n hn δ hδ).imp fun _ h p hp => (h p hp).1)
    exact ⟨Ψ, h1, h2, h3⟩
  · intro hv
    have sF : ∀ n : ℕ, ∑ i, mass (n + 1) F i = 0 := fun n => by
      rw [mass_sum]; have := hF.2 0; rw [zero_add, hv] at this; linarith
    have sG : ∀ n : ℕ, ∑ i, mass (n + 1) (fun x => F (g x)) i = 0 := fun n => by
      rw [mass_sum]; have := hFg.2 0; beta_reduce at this; rw [zero_add, hv] at this; linarith
    have x0 := fun n : ℕ => ringVar_nonneg (N := n + 1) hd.le hK hk a0 (sF n)
    have y0 := fun n : ℕ => ringVar_nonneg (N := n + 1) hd.le hK' hk' a0' (sG n)
    obtain ⟨V, h1, h2, h3, _⟩ := cross_limit (B := 0)
      (x := fun n : ℕ => -ringVar (n + 1) d K a (mass (n + 1) F))
      (y := fun n : ℕ => -ringVar (n + 1) d K' a' (mass (n + 1) fun x => F (g x)))
      (a := fun n : ℕ => -ringVar (n + 1) d K a (mass (n + 1) F) - C * W ^ 2 / ((n + 1 : ℕ) : ℝ))
      (b := fun n : ℕ => -ringVar (n + 1) d K' a' (mass (n + 1) fun x => F (g x)) - C * (W / m) ^ 2 / ((n + 1 : ℕ) : ℝ))
      (by simpa using elim W) (by simpa using elim (W / m))
      (fun n => by have := x0 n; have := e0 W n; linarith) (fun n => by have := y0 n; have := e0 (W / m) n; linarith)
      (fun n hn δ hδ => (D1 n hn δ hδ).imp fun _ h p hp => by have := (h p hp).2 hv; linarith)
      (fun n hn δ hδ => (D2 n hn δ hδ).imp fun _ h p hp => by have := (h p hp).2 hv; linarith)
    refine ⟨-V, by simpa using h1.neg, by simpa using h2.neg, fun n hn => ?_⟩
    have := h3 n hn; linarith

lemma corr_id (K : ℝ → ℝ → ℝ) : Corr id id (fun _ => 0) 1 1 0 K K :=
  ⟨one_pos, one_pos, fun _ => rfl, fun _ => rfl, fun _ => rfl, fun x y _ => by simp, fun _ => by simp,
    fun x y _ => by simp⟩

/-- `c_N(v) > 0` for every integer charge. -/
lemma ringAvg_pos {N : ℕ} [NeZero N] {d : ℝ} (hd : 0 ≤ d) {K : ℝ → ℝ → ℝ} {aK : ℤ × ℤ → ℂ}
    (hK : IsSmooth K aK) (hk : kNorm aK ≤ 1 / 48) {a : ℝ} (ha : 0 < a) (v : ZMod N → ℝ) (z : ℤ)
    (hv : ∑ i, v i = z) : 0 < ringAvg N d K a v := by
  classical
  have hB := fun u hu => ringB_nonneg N hd K aK hK hk u hu
  have sP := summable_prod_sites (S := ZMod N) (f := fun _ => villain a) (fun _ m => (villain_pos a m).le)
    fun _ => villain_summable ha
  refine div_pos ?_ (gas_pos hB _ (fun _ m => (villain_pos a m).le) (fun _ => villain_pos a 0) sP)
  refine (summable_gas hB _ sP v).of_norm.tsum_pos
    (fun q => mul_nonneg (Finset.prod_nonneg fun x _ => (villain_pos _ _).le) (boltz_nonneg _)) (Pi.single 0 (-z)) ?_
  refine mul_pos (Finset.prod_pos fun x _ => villain_pos _ _) ?_
  have hmem : push id (Pi.single (0 : ZMod N) (-z)) + v ∈ neut (ZMod N) := by
    rw [mem_neut]
    simp only [Pi.add_apply, Finset.sum_add_distrib, hv]
    have : ∑ x, push id (Pi.single (0 : ZMod N) (-z)) x = -z := by
      change ∑ x, ∑ i, (if id i = x then ((Pi.single (0 : ZMod N) (-z) : ZMod N → ℤ) i : ℝ) else 0) = _
      rw [Finset.sum_comm]
      simp only [id, Finset.sum_ite_eq, mem_univ, ite_true]
      rw [Finset.sum_eq_single 0 (fun x _ hx => by simp [hx]) (by simp)]; simp
    rw [this]; ring
  unfold boltz; rw [ite_eq_left hmem]; exact Real.exp_pos _

/-- **Theorem 5.1.** -/
theorem limit_state (d : ℝ) (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ C : ℝ, 0 < a₀ ∧ 0 ≤ C ∧
    ∀ (K : ℝ → ℝ → ℝ) (aK : ℤ × ℤ → ℂ), IsSmooth K aK → kNorm aK ≤ 1 / 48 →
    ∀ (F : ℝ → ℝ) (W v₀ : ℝ), IsTest F W v₀ →
    (∃ Ψ, (∀ a, a₀ ≤ a → Tendsto (fun n : ℕ => ringAvg (n + 1) d K a (mass (n + 1) F)) atTop (𝓝 Ψ)) ∧
      (∀ a, a₀ ≤ a → ∀ (N : ℕ) [NeZero N], 4 ≤ N →
        Real.exp (-(C * W ^ 2 / N)) * ringAvg N d K a (mass N F) ≤ Ψ) ∧
      ((∃ z : ℤ, v₀ = z) → 0 < Ψ)) ∧
    (v₀ = 0 → ∃ V, (∀ a, a₀ ≤ a → Tendsto (fun n : ℕ => ringVar (n + 1) d K a (mass (n + 1) F)) atTop (𝓝 V)) ∧
      ∀ a, a₀ ≤ a → ∀ (N : ℕ) [NeZero N], 4 ≤ N → V ≤ ringVar N d K a (mass N F) + C * W ^ 2 / N) := by
  obtain ⟨a₀, C, ha₀, hC, H⟩ := transport d hd hd1
  refine ⟨a₀, C, ha₀, hC, fun K aK hK hk F W v₀ hF => ?_⟩
  have T := fun a ha => H id id _ 1 1 0 K K aK aK (corr_id K) hK hk hK hk F W v₀ hF a a₀ ha le_rfl
  constructor
  · obtain ⟨Ψ, h1, h2, h3⟩ := (T a₀ le_rfl).1
    have all : ∀ a, a₀ ≤ a → Tendsto (fun n : ℕ => ringAvg (n + 1) d K a (mass (n + 1) F)) atTop (𝓝 Ψ) ∧
        ∀ n : ℕ, 3 ≤ n → Real.exp (-(C * W ^ 2 / (n + 1 : ℕ))) * ringAvg (n + 1) d K a (mass (n + 1) F) ≤ Ψ := by
      intro a ha
      obtain ⟨Ψ', h1', h2', h3'⟩ := (T a ha).1
      obtain rfl := tendsto_nhds_unique h2' h2
      exact ⟨h1', h3'⟩
    have low : ∀ a, a₀ ≤ a → ∀ (N : ℕ) [NeZero N], 4 ≤ N →
        Real.exp (-(C * W ^ 2 / N)) * ringAvg N d K a (mass N F) ≤ Ψ := by
      intro a ha N _ hN
      obtain ⟨n, rfl⟩ : ∃ n, N = n + 1 := ⟨N - 1, by omega⟩
      exact (all a ha).2 n (by omega)
    refine ⟨Ψ, fun a ha => (all a ha).1, low, ?_⟩
    rintro ⟨z, hz⟩
    refine lt_of_lt_of_le (mul_pos (Real.exp_pos _) (ringAvg_pos hd.le hK hk ha₀ _ z ?_)) (low a₀ le_rfl 4 le_rfl)
    rw [mass_sum, ← hz]; have := hF.2 0; rw [zero_add] at this; linarith
  · intro hv
    obtain ⟨V, h1, h2, h3⟩ := (T a₀ le_rfl).2 hv
    have all : ∀ a, a₀ ≤ a → Tendsto (fun n : ℕ => ringVar (n + 1) d K a (mass (n + 1) F)) atTop (𝓝 V) ∧
        ∀ n : ℕ, 3 ≤ n → V ≤ ringVar (n + 1) d K a (mass (n + 1) F) + C * W ^ 2 / (n + 1 : ℕ) := by
      intro a ha
      obtain ⟨V', h1', h2', h3'⟩ := (T a ha).2 hv
      obtain rfl := tendsto_nhds_unique h2' h2
      exact ⟨h1', h3'⟩
    refine ⟨V, fun a ha => (all a ha).1, fun a ha N _ hN => ?_⟩
    obtain ⟨n, rfl⟩ : ∃ n, N = n + 1 := ⟨N - 1, by omega⟩
    exact (all a ha).2 n (by omega)

end Schmid.Scale
