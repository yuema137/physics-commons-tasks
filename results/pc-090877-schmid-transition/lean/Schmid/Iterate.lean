import Schmid.LevelStep

/-!
# Lemma 3.4: the iteration over the scales
-/

namespace Schmid.Scale

open Finset Schmid.Kernel

/-- The parameters after one change of scale. -/
noncomputable def nxt (As zs : ℝ) (p : ℝ × ℝ) : ℝ × ℝ :=
  (min (min (2 * p.1) zs) (Real.exp (-(max (p.2 - 1) As) / 2) / 6), max (p.2 - 1) As)

/-- Admissible parameters. -/
def Adm (As zs : ℝ) (p : ℝ × ℝ) : Prop :=
  0 < p.1 ∧ As ≤ p.2 ∧ p.1 ≤ zs ∧ 6 * p.1 * Real.exp (p.2 / 2) ≤ 1

lemma exp_half (A : ℝ) : Real.exp (-A / 2) * Real.exp (A / 2) = 1 := by
  rw [← Real.exp_add, ← Real.exp_zero]; ring_nf

lemma nxt_adm {As zs : ℝ} (h0 : 0 < zs) {p : ℝ × ℝ} (h : Adm As zs p) : Adm As zs (nxt As zs p) := by
  obtain ⟨h1, _, _, _⟩ := h
  refine ⟨lt_min (lt_min (by linarith) h0) (by positivity), le_max_right _ _,
    (min_le_left _ _).trans (min_le_right _ _), ?_⟩
  have h3 := min_le_right (min (2 * p.1) zs) (Real.exp (-(max (p.2 - 1) As) / 2) / 6)
  have h4 := mul_le_mul_of_nonneg_right h3 (Real.exp_pos (max (p.2 - 1) As / 2)).le
  have h5 := exp_half (max (p.2 - 1) As)
  change 6 * min (min (2 * p.1) zs) (Real.exp (-(max (p.2 - 1) As) / 2) / 6) * Real.exp (max (p.2 - 1) As / 2) ≤ 1
  linarith

lemma nxt_iter_adm {As zs : ℝ} (h0 : 0 < zs) {p : ℝ × ℝ} (h : Adm As zs p) (n : ℕ) :
    Adm As zs ((nxt As zs)^[n] p) := by
  induction n with
  | zero => exact h
  | succ n ih => rw [Function.iterate_succ_apply']; exact nxt_adm h0 ih

lemma nxt_snd (As zs : ℝ) (p : ℝ × ℝ) (hp : As ≤ p.2) (n : ℕ) :
    ((nxt As zs)^[n] p).2 = max (p.2 - n) As := by
  induction n with
  | zero => simp [hp]
  | succ n ih =>
    rw [Function.iterate_succ_apply', nxt]; simp only [ih]
    push_cast
    rcases le_total (p.2 - n) As with h | h
    · rw [max_eq_right h, max_eq_right (by linarith), max_eq_right (by linarith)]
    · rw [max_eq_left h]; congr 1; ring

/-- The parameters reach the fixed point. -/
lemma nxt_fix {As zs : ℝ} (h0 : 0 < zs) (hs : 6 * zs * Real.exp (As / 2) ≤ 1) {p : ℝ × ℝ}
    (h : Adm As zs p) : ∃ n₀, ∀ n, n₀ ≤ n → (nxt As zs)^[n] p = (zs, As) := by
  obtain ⟨n₁, h1⟩ := exists_nat_ge (p.2 - As)
  have hA : ∀ n, n₁ ≤ n → ((nxt As zs)^[n] p).2 = As := fun n hn => by
    have : (n₁:ℝ) ≤ n := by exact_mod_cast hn
    rw [nxt_snd As zs p h.2.1, max_eq_right (by linarith)]
  obtain ⟨w, hw⟩ : ∃ w, w = ((nxt As zs)^[n₁] p).1 := ⟨_, rfl⟩
  have w0 : 0 < w := by rw [hw]; exact (nxt_iter_adm h0 h n₁).1
  have hz : ∀ j : ℕ, min (2 ^ j * w) zs ≤ ((nxt As zs)^[n₁ + j] p).1 := by
    intro j
    induction j with
    | zero => rw [add_zero, ← hw, pow_zero, one_mul]; exact min_le_left _ _
    | succ j ih =>
      rw [← add_assoc, Function.iterate_succ_apply', nxt]
      have h2 := hA (n₁ + j) (by omega)
      have hzs : zs ≤ Real.exp (-As / 2) / 6 := by
        have h4 := mul_le_mul_of_nonneg_right hs (Real.exp_pos (-As / 2)).le
        rw [mul_assoc, mul_comm (Real.exp (As / 2)), exp_half] at h4; linarith
      have h3 : max (((nxt As zs)^[n₁ + j] p).2 - 1) As = As := by rw [h2]; exact max_eq_right (by linarith)
      simp only [h3]
      refine le_min (le_min ?_ (min_le_right _ _)) ((min_le_right _ _).trans hzs)
      rcases min_choice (2 ^ j * w) zs with h5 | h5
      · rw [h5] at ih; refine (min_le_left _ _).trans ?_; rw [pow_succ]; linarith
      · rw [h5] at ih; refine (min_le_right _ _).trans ?_; linarith
  obtain ⟨j₀, hj⟩ := pow_unbounded_of_one_lt (zs / w) (one_lt_two : (1:ℝ) < 2)
  refine ⟨n₁ + j₀, fun n hn => Prod.ext (le_antisymm (nxt_iter_adm h0 h n).2.2.1 ?_) (hA n (by omega))⟩
  obtain ⟨j, rfl⟩ : ∃ j, n = n₁ + j := ⟨n - n₁, by omega⟩
  refine le_trans (le_min ?_ le_rfl) (hz j)
  rw [div_lt_iff₀ w0] at hj
  exact hj.le.trans (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ one_le_two (by omega)) w0.le)

lemma ringB_scale (M : ℕ) [NeZero M] (d : ℝ) (K : ℝ → ℝ → ℝ) (u : ZMod M → ℝ) :
    ringB M d K u u = d * ringB M 1 K u u := by
  rw [ringB_form, ringB_form]; ring

lemma lev_ge (c N : ℕ) [NeZero c] (hN : 4 ≤ N) (n : ℕ) : 4 ≤ lev c N n := by
  induction n with
  | zero => exact hN
  | succ n ih => have := NeZero.pos c; unfold lev; nlinarith

/-- One change of scale for the gas with potentials `h_{z,A}`. -/
theorem rg_step (c : ℕ) [NeZero c] {d Kb As zs : ℝ} (hd : 0 < d) (hAs : 0 < As) (hzs : 0 < zs)
    (hz8 : zs ≤ 1 / (8 * c))
    (LS : ∀ z A : ℝ, 0 < z → As ≤ A → z ≤ 1 / (8 * c) → 6 * z * Real.exp (A / 2) ≤ 1 →
      6 * z * cellF (fun y y' => 2 * d * Gam c y y') (fun _ => hfam z A) 0 ≤
        cellF (fun y y' => 2 * d * Gam c y y') (fun _ => hfam z A) 1 ∧
      ∀ m : ℤ, 1 ≤ m → cellF (fun y y' => 2 * d * Gam c y y') (fun _ => hfam z A) m ^ 2 ≤
        Real.exp (max (A - 1) As) *
          (cellF (fun y y' => 2 * d * Gam c y y') (fun _ => hfam z A) (m - 1) *
            cellF (fun y y' => 2 * d * Gam c y y') (fun _ => hfam z A) (m + 1)))
    (M : ℕ) [NeZero M] [NeZero (4 * c * M)] (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ) (hK : IsSmooth K a)
    (hk : kNorm a ≤ 1 / 48) (P : Type) [Fintype P] [DecidableEq P] (e : P → ZMod M)
    (OL : ∀ (q : P × Fin (2 * c) → ℝ) (r : ZMod (4 * c * M) → ℝ),
      ∑ x, (pushR (up c e) q x + r x) = 0 →
      ringB (4 * c * M) 1 K (pushR (up c e) q + r) (pushR (up c e) q + r) ≤
        ringB M 1 K (coarse (4 * c) (pushR (up c e) q + r)) (coarse (4 * c) (pushR (up c e) q + r))
          + 2 * (∑ i, ∑ y, ∑ y', q (i, y) * q (i, y') * Gam c y y') + 2 * Kb * ∑ x, r x ^ 2)
    {p : ℝ × ℝ} (hp : Adm As zs p) (r : ZMod (4 * c * M) → ℝ) :
    Real.exp (-(d * Kb * ∑ x, r x ^ 2)) *
        avg (neut _) (ringB M d K) (push e) (fun _ => hfam (nxt As zs p).1 (nxt As zs p).2) (coarse (4 * c) r) ≤
      avg (neut _) (ringB (4 * c * M) d K) (push (up c e)) (fun _ => hfam p.1 p.2) r ∧
    (∑ x, r x = 0 → var (neut _) (ringB (4 * c * M) d K) (push (up c e)) (fun _ => hfam p.1 p.2) r ≤
      var (neut _) (ringB M d K) (push e) (fun _ => hfam (nxt As zs p).1 (nxt As zs p).2) (coarse (4 * c) r)
        + 2 * d * Kb * ∑ x, r x ^ 2) := by
  have : NeZero (4 * c) := ⟨Nat.mul_ne_zero (by norm_num) (NeZero.ne c)⟩
  have c1 : (1:ℝ) ≤ c := by exact_mod_cast NeZero.pos c
  have hz14 : zs < 1 := hz8.trans_lt (by rw [div_lt_iff₀ (by positivity)]; linarith)
  obtain ⟨hp', q1, q2, q3⟩ := nxt_adm hzs hp
  obtain ⟨p1, p2, p3, p4⟩ := hp
  have A0 : 0 ≤ p.2 := by linarith
  have A0' : 0 ≤ (nxt As zs p).2 := by linarith
  obtain ⟨L1, L2⟩ := LS p.1 p.2 p1 p2 (p3.trans hz8) p4
  obtain ⟨ε, hε⟩ : ∃ ε, ε = 2 * d * Kb * ∑ x, r x ^ 2 := ⟨_, rfl⟩
  obtain ⟨G, hG⟩ : ∃ G : P → Fin (2 * c) → Fin (2 * c) → ℝ, G = fun _ y y' => 2 * d * Gam c y y' := ⟨_, rfl⟩
  have pG : ∀ x (u : Fin (2 * c) → ℝ), 0 ≤ ∑ y, ∑ y', u y * u y' * G x y y' := fun x u => by
    have h := mul_nonneg (by linarith : 0 ≤ 2 * d) (Gam_nonneg u)
    simp only [Finset.mul_sum] at h
    exact h.trans_eq (Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by rw [hG]; ring)
  have sh := hfam_summable p1 (p3.trans_lt hz14) A0
  have sh' := hfam_summable hp' (q2.trans_lt hz14) A0'
  have hp0 : ∀ m, 0 < hfam p.1 p.2 m := hfam_pos p1 _
  have ne : Nonempty (Fin (2 * c)) := ⟨⟨0, by have := NeZero.pos c; omega⟩⟩
  have BM : ∀ u ∈ neut (ZMod M), 0 ≤ ringB M d K u u := fun u hu => ringB_nonneg M hd.le K a hK hk u hu
  have BbM : ∀ u ∈ neut (ZMod (4 * c * M)), 0 ≤ ringB (4 * c * M) d K u u := fun u hu =>
    ringB_nonneg _ hd.le K a hK hk u hu
  have Fp : ∀ x m, 0 < cellF (G x) (fun _ => hfam p.1 p.2) m := fun x m =>
    cellF_pos (fun _ => hp0) (fun _ => sh) (pG x) m
  have Fs : ∀ x, Summable (cellF (G x) fun _ => hfam p.1 p.2) := fun x =>
    cellF_summable (fun _ m => (hp0 m).le) (fun _ => sh) (pG x)
  -- sites
  obtain ⟨f1, f2⟩ := fam_eq (up c e) r (ringB (4 * c * M) d K) (fun _ => hfam p.1 p.2)
  -- cells
  have hpos : 0 < gas (neut (ZMod M)) (ringB M d K) (push e) (fun x => cellF (G x) fun _ => hfam p.1 p.2) 0 :=
    gas_pos BM _ (fun x m => (Fp x m).le) (fun x => Fp x 0) (summable_prod_sites (fun x m => (Fp x m).le) Fs)
  have g := cmp_eq (P := P) (B := Fin (2 * c)) (e := e) (r := coarse (4 * c) r) (G := G) (ε := ε)
    (f := fun _ => hfam p.1 p.2) (ringB_symm M d K) BM (fun _ m => (hp0 m).le) (fun _ => sh) pG hpos
  rw [coarse_sum] at g
  -- comparison of the covariances
  have hD : ∀ u ∈ famN (P × Fin (2 * c)) (∑ x, r x),
      ((ringB (4 * c * M) d K).compl₁₂ (pull (up c e) r) (pull (up c e) r)) u u ≤
        cmpB (ringB M d K) e (coarse (4 * c) r) G ε u u := by
    intro u hu
    have hu' := (pull_mem (up c e) r u).2 hu
    rw [cmpB_apply, hG]
    change ringB (4 * c * M) d K (pull (up c e) r u) (pull (up c e) r u) ≤ _
    rw [mem_neut] at hu'
    simp only [pull_apply] at hu' ⊢
    have h := OL u.1 (u.2 • r) hu'
    rw [coarse_add, coarse_up, coarse_smul] at h
    rw [ringB_scale, ringB_scale M d, pushR_cells]
    have h2 := mul_le_mul_of_nonneg_left h hd.le
    refine h2.trans (le_of_eq ?_)
    rw [hε]
    have e1 : ∑ x, (u.2 • r) x ^ 2 = u.2 ^ 2 * ∑ x, r x ^ 2 := by
      rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun x _ => by simp [mul_pow]
    have e2 : ∑ x, ∑ y, ∑ y', u.1 (x, y) * u.1 (x, y') * (2 * d * Gam c y y') =
        2 * d * ∑ x, ∑ y, ∑ y', u.1 (x, y) * u.1 (x, y') * Gam c y y' := by
      simp only [Finset.mul_sum]
      exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring
    rw [e1, e2]; ring
  have sC : ∀ u w, cmpB (ringB M d K) e (coarse (4 * c) r) G ε u w =
      cmpB (ringB M d K) e (coarse (4 * c) r) G ε w u := fun u w => by
    rw [cmpB_apply, cmpB_apply, ringB_symm]
    congr 1
    · congr 1
      refine Finset.sum_congr rfl fun x _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun y _ => Finset.sum_congr rfl fun y' _ => ?_
      rw [hG]; beta_reduce; rw [Gam_symm]; ring
    · ring
  have cmp := avg_compare (famN (P × Fin (2 * c)) (∑ x, r x))
    (B := (ringB (4 * c * M) d K).compl₁₂ (pull (up c e) r) (pull (up c e) r))
    (B' := cmpB (ringB M d K) e (coarse (4 * c) r) G ε)
    (fun u w => ringB_symm _ _ _ _ _) sC (fun u hu => BbM _ ((pull_mem _ _ _).2 hu)) hD (famJ _)
    (f := fun _ => hfam p.1 p.2) (h := fun _ => hfam p.1 p.2) (fun _ m => (hp0 m).le) (fun _ => hp0 0)
    (fun _ m => (hp0 m).le) (fun _ => hp0 0) (fun _ m => hfam_neg _ _ m) (fun _ m => hfam_neg _ _ m)
    (fun _ => sh) (fun _ => sh) (fun _ => hfam_self p1 (by nlinarith [Real.exp_pos (p.2 / 2)])) (0, 1)
  -- the cell functions dominate the next member of the family
  have dom : ∀ x, Dominates (cellF (G x) fun _ => hfam p.1 p.2) (hfam (nxt As zs p).1 (nxt As zs p).2) := by
    intro x
    refine dom_hfam (Fp x) (cellF_even fun _ => hfam_neg _ _) A0' hp' ?_ (fun m hm => ?_) ?_
    · rw [hG]
      refine le_trans (mul_le_mul_of_nonneg_right ?_ ?_) L1
      · have : (nxt As zs p).1 ≤ 2 * p.1 := (min_le_left _ _).trans (min_le_left _ _)
        linarith
      · exact cellF_nonneg (fun _ m => (hp0 m).le) 0
    · rw [hG]; exact L2 m hm
    · have := mul_pos hp' (Real.exp_pos ((nxt As zs p).2 / 2)); linarith
  have cmp2 := avg_compare (neut (ZMod M)) (ringB_symm M d K) (ringB_symm M d K) BM (fun u _ => le_rfl) (push e)
    (f := fun x => cellF (G x) fun _ => hfam p.1 p.2)
    (h := fun _ => hfam (nxt As zs p).1 (nxt As zs p).2) (fun x m => (Fp x m).le) (fun x => Fp x 0)
    (fun _ m => (hfam_pos hp' _ m).le) (fun _ => hfam_pos hp' _ 0)
    (fun x => cellF_even fun _ => hfam_neg _ _) (fun _ m => hfam_neg _ _ m) Fs (fun _ => sh') dom (coarse (4 * c) r)
  have hexp : Real.exp (-ε / 2) = Real.exp (-(d * Kb * ∑ x, r x ^ 2)) := by rw [hε]; congr 1; ring
  constructor
  · rw [← f1, ← hexp]
    refine le_trans (mul_le_mul_of_nonneg_left cmp2.1 (Real.exp_pos _).le) ?_
    rw [← g.1]; exact cmp.1
  · intro hr
    have h1 := cmp.2 (by rw [mem_famN]; simp [hr])
    have h2 := cmp2.2 (mem_neut.2 (by rw [coarse_sum]; exact hr))
    rw [← f2]
    refine h1.trans ?_
    have h3 := g.2 hr
    unfold famVar at h3
    rw [h3, ← hε]; linarith

/-- **Lemma 3.4 / Proposition 4.1 for the ring**: `n` changes of scale. -/
theorem rg_iter (c : ℕ) [NeZero c] {d : ℝ} (hd : 0 < d)
    (hc : 6 * Real.exp (d * (Real.log (4 * c) + 170000)) ≤ c) : ∃ Kb As zs : ℝ, 0 ≤ Kb ∧ 0 < As ∧ 0 < zs ∧
    zs < 1 ∧ 6 * zs * Real.exp (As / 2) ≤ 1 ∧
    ∀ (N : ℕ) [NeZero N], 4 ≤ N → ∀ (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ), IsSmooth K a → kNorm a ≤ 1 / 48 →
    ∀ (n : ℕ) (p : ℝ × ℝ), Adm As zs p → ∀ r : ZMod (lev c N n) → ℝ,
      Real.exp (-(d * Kb * cost c N n r)) * avg (neut _) (ringB N d K) (push id)
          (fun _ => hfam ((nxt As zs)^[n] p).1 ((nxt As zs)^[n] p).2) (red c N n r) ≤
        avg (neut _) (ringB (lev c N n) d K) (push (emb c N n)) (fun _ => hfam p.1 p.2) r ∧
      (∑ x, r x = 0 →
        var (neut _) (ringB (lev c N n) d K) (push (emb c N n)) (fun _ => hfam p.1 p.2) r ≤
          var (neut _) (ringB N d K) (push id)
            (fun _ => hfam ((nxt As zs)^[n] p).1 ((nxt As zs)^[n] p).2) (red c N n r)
            + 2 * d * Kb * cost c N n r) := by
  obtain ⟨Kb, hKb, OL⟩ := one_level c
  obtain ⟨As, hAs, LS⟩ := level_step c hd hc
  have c1 : (1:ℝ) ≤ c := by exact_mod_cast NeZero.pos c
  obtain ⟨zs, hzs⟩ : ∃ zs, zs = min (1 / (8 * (c:ℝ))) (Real.exp (-As / 2) / 6) := ⟨_, rfl⟩
  have z0 : 0 < zs := by rw [hzs]; exact lt_min (by positivity) (by positivity)
  have z8 : zs ≤ 1 / (8 * c) := by rw [hzs]; exact min_le_left _ _
  have z6 : 6 * zs * Real.exp (As / 2) ≤ 1 := by
    have h1 : zs ≤ Real.exp (-As / 2) / 6 := by rw [hzs]; exact min_le_right _ _
    have h2 := mul_le_mul_of_nonneg_right h1 (Real.exp_pos (As / 2)).le
    have := exp_half As; linarith
  refine ⟨Kb, As, zs, hKb, hAs, z0, z8.trans_lt (by rw [div_lt_iff₀ (by positivity)]; linarith), z6,
    fun N _ hN K a hK hk n => ?_⟩
  induction n with
  | zero =>
    intro p _ r
    have h0 : cost c N 0 r = 0 := rfl
    rw [h0, mul_zero, neg_zero, Real.exp_zero, one_mul, mul_zero, add_zero]
    exact ⟨le_rfl, fun _ => le_rfl⟩
  | succ n ih =>
    intro p hp (r : ZMod (4 * c * lev c N n) → ℝ)
    have : NeZero (4 * c) := ⟨Nat.mul_ne_zero (by norm_num) (NeZero.ne c)⟩
    have : NeZero (4 * c * lev c N n) := instNeZeroNatLev c N (n + 1)
    have s := rg_step c hd hAs z0 z8 LS (lev c N n) K a hK hk (Idx c N n) (emb c N n)
      (OL (lev c N n) (lev_ge c N hN n) K a hK (hk.trans (by norm_num)) (Idx c N n) (emb c N n) (emb_inj c N n)) hp r
    have t := ih (nxt As zs p) (nxt_adm z0 hp) (coarse (4 * c) r)
    rw [← Function.iterate_succ_apply] at t
    have hcost : cost c N (n + 1) r = ∑ x, r x ^ 2 + cost c N n (coarse (4 * c) r) := rfl
    rw [hcost]
    constructor
    · refine le_trans (le_of_eq ?_) ((mul_le_mul_of_nonneg_left t.1 (Real.exp_pos _).le).trans s.1)
      rw [← mul_assoc, ← Real.exp_add]; congr 2; ring
    · intro hr
      have h1 := s.2 hr
      have h2 := t.2 (by rw [coarse_sum]; exact hr)
      refine h1.trans ?_
      refine (add_le_add_left h2 _).trans (le_of_eq ?_)
      change _ = var (neut _) (ringB N d K) (push id) _ (red c N n (coarse (4 * c) r)) + _
      ring

end Schmid.Scale
