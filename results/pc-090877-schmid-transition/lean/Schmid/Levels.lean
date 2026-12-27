import Schmid.RowEq
import Schmid.ScaleDefs

/-!
# Lemma 3.1 over `n` levels
-/

namespace Schmid.Scale

open Finset Schmid.Kernel

section push
variable {P κ : Type*} [Fintype P] [DecidableEq κ]

lemma pushR_inj {e : P → κ} (he : Function.Injective e) (q : P → ℝ) (p : P) :
    pushR e q (e p) = q p := by
  classical
  unfold pushR
  rw [Finset.sum_eq_single p (fun p' _ h => ite_eq_right (fun h' => h (he h'))) (by simp), ite_eq_left rfl]

lemma pushR_out {e : P → κ} (q : P → ℝ) (x : κ) (hx : ∀ p, e p ≠ x) : pushR e q x = 0 :=
  Finset.sum_eq_zero fun p _ => ite_eq_right (hx p)

lemma sum_inj [Fintype κ] {e : P → κ} (he : Function.Injective e) (g : κ → ℝ)
    (hg : ∀ x, (∀ p, e p ≠ x) → g x = 0) : ∑ x, g x = ∑ p, g (e p) := by
  classical
  rw [← Finset.sum_image (f := g) (s := univ) (g := e) fun y _ y' _ h => he h]
  refine (Finset.sum_subset (subset_univ _) fun x _ hx => hg x fun p hp => hx ?_).symm
  exact mem_image.2 ⟨p, mem_univ _, hp⟩
end push

lemma bil_apply {ι : Type*} [Fintype ι] (k : ι → ι → ℝ) (u w : ι → ℝ) :
    bil k u w = ∑ i, ∑ j, u i * w j * k i j := rfl

lemma ringB_form (M : ℕ) [NeZero M] (d : ℝ) (K : ℝ → ℝ → ℝ) (u : ZMod M → ℝ) :
    ringB M d K u u = 2 * d * ∑ i, ∑ j, u i * u j * (ringK M i j + K (i.val / M) (j.val / M)) := by
  have h : ∑ i : ZMod M, ∑ j : ZMod M, u i * u j * K (j.val / M) (i.val / M) =
      ∑ i : ZMod M, ∑ j : ZMod M, u i * u j * K (i.val / M) (j.val / M) := by
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  have e : ringB M d K u u = 2 * d * ∑ i, ∑ j, u i * u j * ringK M i j +
      d * (∑ i : ZMod M, ∑ j : ZMod M, u i * u j * K (i.val / M) (j.val / M)) +
      d * ∑ i : ZMod M, ∑ j : ZMod M, u i * u j * K (j.val / M) (i.val / M) := by
    unfold ringB
    rw [bil_apply]
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  rw [e, h]
  simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

lemma ringB_nonneg (M : ℕ) [NeZero M] {d : ℝ} (hd : 0 ≤ d) (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ)
    (hK : IsSmooth K a) (hk : kNorm a ≤ 1 / 48) (u : ZMod M → ℝ) (hu : ∑ i, u i = 0) :
    0 ≤ ringB M d K u u := by
  have h1 := ring_add_smooth_ge M u hu K a hK hk
  have h2 := (U2_nonneg M u 0).trans (U2_mode M u hu 0)
  have h3 : 0 ≤ ∑ i, ∑ j, u i * u j * ringK M i j := by
    have e : 24 * (1 + |((0:ℤ):ℝ)|) ^ 2 = 24 := by norm_num
    rw [e] at h2; linarith
  rw [ringB_form]
  exact mul_nonneg (by linarith) (by linarith)

lemma ringB_symm (M : ℕ) [NeZero M] (d : ℝ) (K : ℝ → ℝ → ℝ) (u w : ZMod M → ℝ) :
    ringB M d K u w = ringB M d K w u := by
  unfold ringB
  rw [bil_apply, bil_apply, Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  have : ringK M i j = ringK M j i := by
    unfold ringK LamP
    simp only [eq_comm (a := i)]
    congr 1
    rw [show Real.pi * ((i.val:ℝ) - j.val) / M = -(Real.pi * ((j.val:ℝ) - i.val) / M) by ring,
      Real.sin_neg, mul_neg, Real.log_neg_eq_log]
  rw [this]; ring

/-- The points of level `n+1` over the points `e` of level `n`. -/
def up {P : Type*} {M : ℕ} (c : ℕ) (e : P → ZMod M) (p : P × Fin (2 * c)) : ZMod (4 * c * M) :=
  site (e p.1) (c + p.2)

lemma siteEquiv' (M b : ℕ) [NeZero M] [NeZero b] : ∃ e : ZMod M × Fin b ≃ ZMod (b * M),
    (∀ i (y : Fin b), e (i, y) = site i y) ∧
      (∀ p, ((e p).val : ℝ) / ((b * M : ℕ) : ℝ) = pos p / M) ∧
      ∀ p p', ringK (b * M) (e p) (e p') = siteK M b p p' := by
  obtain ⟨e, h1, h2, h3⟩ := exists_siteEquiv M b
  have : NeZero (b * M) := ⟨Nat.mul_ne_zero (NeZero.ne b) (NeZero.ne M)⟩
  refine ⟨e, fun i y => ?_, h2, h3⟩
  rw [site, ← h1 (i, y), ZMod.natCast_zmod_val]

lemma up_inj {P : Type*} {M : ℕ} [NeZero M] (c : ℕ) [NeZero c] {e : P → ZMod M}
    (he : Function.Injective e) : Function.Injective (up c e) := by
  have : NeZero (4 * c) := ⟨Nat.mul_ne_zero (by norm_num) (NeZero.ne c)⟩
  obtain ⟨E, h1, _, _⟩ := siteEquiv' M (4 * c)
  have h : ∀ p, up c e p = E (e p.1, inn p.2) := fun p => by rw [h1]; rfl
  intro p p' hp
  rw [h, h] at hp
  have := E.injective hp
  obtain ⟨h2, h3⟩ := Prod.mk.inj this
  refine Prod.ext (he h2) (Fin.ext ?_)
  unfold inn at h3; simpa using h3

lemma emb_inj (c N : ℕ) [NeZero c] [NeZero N] : ∀ n, Function.Injective (emb c N n)
  | 0 => fun _ _ h => h
  | n + 1 => up_inj c (emb_inj c N n)

lemma coarse_sum {M : ℕ} [NeZero M] (b : ℕ) [NeZero b] [NeZero (b * M)] (r : ZMod (b * M) → ℝ) :
    ∑ i, coarse b r i = ∑ x, r x := by
  obtain ⟨E, h1, _, _⟩ := siteEquiv' M b
  rw [← E.sum_comp, Fintype.sum_prod_type]
  simp only [h1]; rfl

lemma coarse_add {M : ℕ} (b : ℕ) (r r' : ZMod (b * M) → ℝ) :
    coarse b (r + r') = coarse b r + coarse b r' := by
  funext i; simp only [coarse, Pi.add_apply, Finset.sum_add_distrib]

lemma coarse_smul {M : ℕ} (b : ℕ) (t : ℝ) (r : ZMod (b * M) → ℝ) :
    coarse b (t • r) = t • coarse b r := by
  funext i; simp only [coarse, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]

lemma coarse_up {P : Type*} [Fintype P] {M : ℕ} [NeZero M] (c : ℕ) [NeZero c] (e : P → ZMod M)
    (q : P × Fin (2 * c) → ℝ) :
    coarse (4 * c) (pushR (up c e) q) = pushR e fun p => ∑ y, q (p, y) := by
  have : NeZero (4 * c) := ⟨Nat.mul_ne_zero (by norm_num) (NeZero.ne c)⟩
  obtain ⟨E, h1, _, _⟩ := siteEquiv' M (4 * c)
  have h : ∀ p, up c e p = E (e p.1, inn p.2) := fun p => by rw [h1]; rfl
  funext i
  unfold coarse pushR
  simp only [← h1, h, EmbeddingLike.apply_eq_iff_eq, Prod.mk.injEq]
  rw [Finset.sum_comm, Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun p _ => ?_
  by_cases hp : e p = i
  · rw [ite_eq_left hp]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [Finset.sum_eq_single (inn k) (fun y _ h => ite_eq_right fun h' => h h'.2.symm) (by simp),
      ite_eq_left ⟨hp, rfl⟩]
  · rw [ite_eq_right hp]
    exact Finset.sum_eq_zero fun k _ => Finset.sum_eq_zero fun y _ => ite_eq_right fun h => hp h.1

theorem one_level (c : ℕ) [NeZero c] : ∃ Kb : ℝ, 0 ≤ Kb ∧
    ∀ (M : ℕ) [NeZero M] [NeZero (4 * c * M)], 4 ≤ M → ∀ (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ),
    IsSmooth K a → kNorm a ≤ 1 → ∀ (P : Type) [Fintype P] (e : P → ZMod M), Function.Injective e →
    ∀ (q : P × Fin (2 * c) → ℝ) (r : ZMod (4 * c * M) → ℝ),
      ∑ x, (pushR (up c e) q x + r x) = 0 →
      ringB (4 * c * M) 1 K (pushR (up c e) q + r) (pushR (up c e) q + r) ≤
        ringB M 1 K (coarse (4 * c) (pushR (up c e) q + r)) (coarse (4 * c) (pushR (up c e) q + r))
          + 2 * (∑ i, ∑ y, ∑ y', q (i, y) * q (i, y') * Gam c y y') + 2 * Kb * ∑ x, r x ^ 2 := by
  have hc := NeZero.pos c
  have : NeZero (4 * c) := ⟨by omega⟩
  obtain ⟨Kb, hKb, H⟩ := one_step_kernel (4 * c) (by omega)
  refine ⟨Kb, hKb, fun M _ _ hM K a hK hk P _ e he q r hs => ?_⟩
  obtain ⟨E, h1, h2, h3⟩ := siteEquiv' M (4 * c)
  have hup : ∀ p, up c e p = E (e p.1, inn p.2) := fun p => by rw [h1]; rfl
  have inj := up_inj c he
  obtain ⟨Q, hQ⟩ : ∃ Q, Q = fun p => pushR (up c e) q (E p) := ⟨_, rfl⟩
  obtain ⟨R, hR⟩ : ∃ R, R = fun p => r (E p) := ⟨_, rfl⟩
  have Qin : ∀ p k, Q (e p, inn k) = q (p, k) := fun p k => by
    rw [hQ]; beta_reduce; rw [← hup (p, k), pushR_inj inj]
  have Qout : ∀ z : ZMod M × Fin (4 * c), (∀ p : P × Fin (2 * c), (e p.1, inn p.2) ≠ z) → Q z = 0 := fun z hz => by
    rw [hQ]; exact pushR_out q _ fun p hp => hz p (E.injective (by rw [← hup]; exact hp))
  have h := H M hM K a hK hk Q R (fun z hz => by
      by_contra hcon
      apply hz; apply Qout; rintro ⟨p, k⟩ rfl
      apply hcon
      have := k.2
      unfold inn; simp only; omega)
    (by rw [hQ, hR, ← hs, ← E.sum_comp])
  have e1 : ringB (4 * c * M) 1 K (pushR (up c e) q + r) (pushR (up c e) q + r) =
      2 * ∑ p, ∑ p', (Q p + R p) * (Q p' + R p') * (siteK M (4 * c) p p' + K (pos p / M) (pos p' / M)) := by
    rw [ringB_form, mul_one, ← E.sum_comp]
    congr 1; refine Finset.sum_congr rfl fun p _ => ?_
    rw [← E.sum_comp]
    refine Finset.sum_congr rfl fun p' _ => ?_
    rw [h3, h2, h2, hQ, hR]; rfl
  have e2 : ringB M 1 K (coarse (4 * c) (pushR (up c e) q + r)) (coarse (4 * c) (pushR (up c e) q + r)) =
      2 * ∑ i, ∑ j, (∑ y, (Q (i, y) + R (i, y))) * (∑ y, (Q (j, y) + R (j, y))) *
            (ringK M i j + K (i.val / M) (j.val / M)) := by
    have : ∀ i, coarse (4 * c) (pushR (up c e) q + r) i = ∑ y, (Q (i, y) + R (i, y)) := fun i => by
      rw [hQ, hR]; simp only [h1]; rfl
    rw [ringB_form, mul_one]; simp only [this]
  have innj : Function.Injective (inn : Fin (2 * c) → Fin (4 * c)) := fun y y' h => by
    unfold inn at h; exact Fin.ext (by simpa using h)
  have e3 : ∑ i, ∑ y, ∑ y', Q (i, y) * Q (i, y') *
        (logT (4 * c) y y' + 200 * (1 + min ((y : ℝ) / (4 * c : ℕ)) ((y' : ℝ) / (4 * c : ℕ)))) =
      ∑ i, ∑ y, ∑ y', q (i, y) * q (i, y') * Gam0 c y y' := by
    rw [sum_inj he _ fun i hi => Finset.sum_eq_zero fun y _ => Finset.sum_eq_zero fun y' _ => by
      rw [Qout (i, y) fun p hp => hi p.1 (Prod.mk.inj hp).1]; ring]
    refine Finset.sum_congr rfl fun p _ => ?_
    rw [sum_inj innj _ fun y hy => Finset.sum_eq_zero fun y' _ => by
      rw [Qout (e p, y) fun p' hp => hy p'.2 (Prod.mk.inj hp).2]; ring]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [sum_inj innj _ fun y hy => by
      rw [Qout (e p, y) fun p' hp => hy p'.2 (Prod.mk.inj hp).2]; ring]
    refine Finset.sum_congr rfl fun k' _ => ?_
    rw [Qin, Qin]; rfl
  have e4 : ∑ p, R p ^ 2 = ∑ x, r x ^ 2 := by rw [hR, ← E.sum_comp]
  have e5 : ∑ i, ∑ y, ∑ y', q (i, y) * q (i, y') * Gam0 c y y' ≤
      ∑ i, ∑ y, ∑ y', q (i, y) * q (i, y') * Gam c y y' :=
    Finset.sum_le_sum fun i _ => Gam_ge c fun y => q (i, y)
  rw [e3, e4] at h
  rw [e1, e2]
  linarith

theorem levels' (c : ℕ) [NeZero c] : ∃ Kb : ℝ, 0 ≤ Kb ∧
    ∀ (N : ℕ) [NeZero N], 4 ≤ N → ∀ (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ), IsSmooth K a → kNorm a ≤ 1 →
    ∀ (n : ℕ) (q : Idx c N n → ℝ) (r : ZMod (lev c N n) → ℝ),
      ∑ x, (pushR (emb c N n) q x + r x) = 0 →
      ringB (lev c N n) 1 K (pushR (emb c N n) q + r) (pushR (emb c N n) q + r) ≤
        ringB N 1 K (red c N n (pushR (emb c N n) q + r)) (red c N n (pushR (emb c N n) q + r))
          + 2 * levelNoise N (Gam c) n q + 2 * Kb * cost c N n r := by
  obtain ⟨Kb, hKb, H⟩ := one_level c
  refine ⟨Kb, hKb, fun N _ hN K a hK hk n => ?_⟩
  have hl : ∀ n, 4 ≤ lev c N n := by
    intro n
    induction n with
    | zero => exact hN
    | succ n ih => have := NeZero.pos c; unfold lev; nlinarith
  induction n with
  | zero =>
    intro q r _
    change ringB N 1 K (pushR (emb c N 0) q + r) (pushR (emb c N 0) q + r) ≤
      ringB N 1 K (pushR (emb c N 0) q + r) (pushR (emb c N 0) q + r) + 2 * 0 + 2 * Kb * 0
    linarith
  | succ n ih =>
    intro (q : Idx c N n × Fin (2 * c) → ℝ) (r : ZMod (4 * c * lev c N n) → ℝ) hs
    have : NeZero (4 * c) := ⟨Nat.mul_ne_zero (by norm_num) (NeZero.ne c)⟩
    have : NeZero (4 * c * lev c N n) := instNeZeroNatLev c N (n + 1)
    have h1 := H (lev c N n) (hl n) K a hK hk (Idx c N n) (emb c N n) (emb_inj c N n) q r hs
    have ec : coarse (4 * c) (pushR (up c (emb c N n)) q + r) =
        pushR (emb c N n) (fun i => ∑ y, q (i, y)) + coarse (4 * c) r := by
      rw [coarse_add, coarse_up]
    have h2 := ih (fun i => ∑ y, q (i, y)) (coarse (4 * c) r) (by
      have := coarse_sum (4 * c) (pushR (up c (emb c N n)) q + r)
      rw [ec] at this
      exact this.trans hs)
    rw [← ec] at h2
    change ringB (4 * c * lev c N n) 1 K (pushR (up c (emb c N n)) q + r) (pushR (up c (emb c N n)) q + r) ≤
      ringB N 1 K (red c N n (coarse (4 * c) (pushR (up c (emb c N n)) q + r)))
        (red c N n (coarse (4 * c) (pushR (up c (emb c N n)) q + r)))
      + 2 * (∑ i : Idx c N n, ∑ y, ∑ y', q (i, y) * q (i, y') * Gam c y y'
          + levelNoise N (Gam c) n fun i => ∑ y, q (i, y))
      + 2 * Kb * (∑ x : ZMod (4 * c * lev c N n), r x ^ 2 + cost c N n (coarse (4 * c) r))
    linarith

end Schmid.Scale
