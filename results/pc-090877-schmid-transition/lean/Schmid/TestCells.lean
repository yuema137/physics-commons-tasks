import Schmid.ScaleInterface
import Schmid.CovUpper
import Schmid.MonotoneLimit

/-!
# The cells of `S₀` and the test of Theorem 9.4

`emb_range`  : for `n ≥ 1` the cells of `S₀` lie in `1/(4N) ≤ x ≤ 1 - 1/(4N)`.
`red_abs`, `red_sum`, `cost_le` : coarse masses and cost of a test with `|r_i| ≤ 1/M_*`.
`Mid`, `rho` : the test, `±1/M_*` on the cells of `1/2 ≤ x < 3/4` and `1/4 ≤ x < 1/2`.
`test_lower` : `r(w) ≤ 96 α Var_J(v)`, `v` this test in the time variable, `ℓ = 1/w`.
-/

namespace Schmid.Scale

open Finset

variable {c N : ℕ} [NeZero c] [NeZero N]

lemma lev_pos (n : ℕ) : 0 < lev c N n := Nat.pos_of_ne_zero (NeZero.ne _)

lemma emb_val (n : ℕ) (x : Idx c N n) (y : Fin (2 * c)) :
    (emb c N (n + 1) (x, y)).val = 4 * c * (emb c N n x).val + (c + y) := by
  change ZMod.val (((4 * c * (emb c N n x).val + (c + y) : ℕ)) : ZMod (4 * c * lev c N n)) = _
  rw [ZMod.val_natCast, Nat.mod_eq_of_lt]
  have h1 : (emb c N n x).val + 1 ≤ lev c N n := ZMod.val_lt _
  have h2 := Nat.mul_le_mul_left (4 * c) h1
  have := y.2
  rw [mul_add] at h2; omega

lemma emb_range : ∀ (n : ℕ) (x : Idx c N (n + 1)), lev c N (n + 1) ≤ 4 * N * (emb c N (n + 1) x).val ∧
    4 * N * ((emb c N (n + 1) x).val + 1) + lev c N (n + 1) ≤ 4 * N * lev c N (n + 1)
  | 0 => fun ⟨x, y⟩ => by
    have y2 := y.2
    have h1 : (emb c N 0 x).val + 1 ≤ N := ZMod.val_lt (n := N) (emb c N 0 x)
    have h2 := Nat.mul_le_mul_left (4 * N * (4 * c)) h1
    have h3 : 4 * N * (c + y + 1) ≤ 4 * N * (3 * c) := Nat.mul_le_mul_left _ (by omega)
    have h4 : 4 * N * c ≤ 4 * N * (4 * c * (emb c N 0 x).val + (c + y)) := Nat.mul_le_mul_left _ (by omega)
    rw [emb_val]
    change 4 * c * N ≤ _ ∧ _ + 4 * c * N ≤ 4 * N * (4 * c * N)
    constructor
    · linarith
    · nlinarith
  | n + 1 => fun ⟨x, y⟩ => by
    obtain ⟨a, b⟩ := emb_range n x
    have y2 := y.2
    rw [emb_val]
    change 4 * c * lev c N (n + 1) ≤ _ ∧ _ + 4 * c * lev c N (n + 1) ≤ 4 * N * (4 * c * lev c N (n + 1))
    have a' := Nat.mul_le_mul_left (4 * c) a
    have b' := Nat.mul_le_mul_left (4 * c) b
    have h3 : 4 * N * (c + y + 1) ≤ 4 * N * (4 * c) := Nat.mul_le_mul_left _ (by omega)
    constructor
    · nlinarith
    · nlinarith

/-- `sin²(πx) ≥ 1/(4N²)` for `1/(4N) ≤ x ≤ 1 - 1/(4N)`. -/
lemma sin_ge {δ x : ℝ} (hδ : 0 ≤ δ) (h1 : δ ≤ x) (h2 : x ≤ 1 - δ) : 4 * δ ^ 2 ≤ Real.sin (Real.pi * x) ^ 2 := by
  have pi0 := Real.pi_pos
  have key : ∀ y, δ ≤ y → y ≤ 1 / 2 → 4 * δ ^ 2 ≤ Real.sin (Real.pi * y) ^ 2 := fun y h1 h2 => by
    have := Real.mul_le_sin (x := Real.pi * y) (by have : 0 ≤ y := hδ.trans h1; positivity) (by nlinarith)
    rw [← mul_assoc, div_mul_cancel₀ _ pi0.ne'] at this
    nlinarith
  rcases le_total x (1 / 2) with h | h
  · exact key x h1 h
  · have := key (1 - x) (by linarith) (by linarith)
    rwa [show Real.pi * (1 - x) = Real.pi - Real.pi * x by ring, Real.sin_pi_sub] at this

lemma coarse_abs {M b : ℕ} [NeZero M] [NeZero b] {r : ZMod (b * M) → ℝ} (h : ∀ i, |r i| ≤ 1 / ((b * M : ℕ) : ℝ)) (i : ZMod M) :
    |coarse b r i| ≤ 1 / M := by
  have b0 : (b:ℝ) ≠ 0 := Nat.cast_ne_zero.2 (NeZero.ne b)
  have M0 : (M:ℝ) ≠ 0 := Nat.cast_ne_zero.2 (NeZero.ne M)
  refine (Finset.abs_sum_le_sum_abs _ _).trans ((Finset.sum_le_sum fun y _ => h _).trans (le_of_eq ?_))
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; push_cast; field_simp

lemma red_abs : ∀ (n : ℕ) {r : ZMod (lev c N n) → ℝ}, (∀ i, |r i| ≤ 1 / (lev c N n : ℝ)) → ∀ i, |red c N n r i| ≤ 1 / N
  | 0 => fun h => h
  | n + 1 => fun h => by
    have : NeZero (4 * c) := ⟨Nat.mul_ne_zero (by norm_num) (NeZero.ne c)⟩
    exact red_abs n fun i => coarse_abs (b := 4 * c) h i

lemma red_sum : ∀ (n : ℕ) (r : ZMod (lev c N n) → ℝ), ∑ i, red c N n r i = ∑ i, r i
  | 0 => fun _ => rfl
  | n + 1 => fun r => by
    have : NeZero (4 * c) := ⟨Nat.mul_ne_zero (by norm_num) (NeZero.ne c)⟩
    have : NeZero (4 * c * lev c N n) := inferInstanceAs (NeZero (lev c N (n + 1)))
    exact (red_sum n _).trans (coarse_sum (4 * c) r)

lemma sum_sq_le {M : ℕ} [NeZero M] {r : ZMod M → ℝ} (h : ∀ i, |r i| ≤ 1 / (M : ℝ)) : ∑ i, r i ^ 2 ≤ 1 / M := by
  have M0 : (M:ℝ) ≠ 0 := Nat.cast_ne_zero.2 (NeZero.ne M)
  have : ∀ i, r i ^ 2 ≤ (1 / (M:ℝ)) ^ 2 := fun i => by
    rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) (h i) 2
  refine (Finset.sum_le_sum fun i _ => this i).trans (le_of_eq ?_)
  rw [Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul]; field_simp

lemma cost_le : ∀ (n : ℕ) (r : ZMod (lev c N n) → ℝ), (∀ i, |r i| ≤ 1 / (lev c N n : ℝ)) →
    cost c N n r ≤ 1 / N - 1 / lev c N n
  | 0 => fun _ _ => by change (0:ℝ) ≤ 1 / N - 1 / N; simp
  | n + 1 => fun r h => by
    have : NeZero (4 * c) := ⟨Nat.mul_ne_zero (by norm_num) (NeZero.ne c)⟩
    have i1 := cost_le n (coarse (4 * c) r) fun i => coarse_abs (b := 4 * c) h i
    have i2 := sum_sq_le h
    change ∑ x, r x ^ 2 + cost c N n (coarse (4 * c) r) ≤ _
    have l0 : (0:ℝ) < lev c N n := by exact_mod_cast lev_pos n
    have c1 : (1:ℝ) ≤ c := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne c)
    have e : 2 * (1 / (lev c N (n + 1) : ℝ)) ≤ 1 / lev c N n := by
      change 2 * (1 / ((4 * c * lev c N n : ℕ) : ℝ)) ≤ _
      push_cast
      rw [mul_one_div, div_le_div_iff₀ (by positivity) l0]; nlinarith
    linarith

end Schmid.Scale

namespace Schmid.Disc

open Finset Real Junction Lat Filter Topology

section test
variable {R q : ℕ} [NeZero R]

/-- The cells of `[1/4, 3/4)`. -/
abbrev Mid (R q : ℕ) := {i : ZMod R // q ≤ i.val ∧ i.val < 3 * q}

/-- Mass `1/R` in the cells of `[1/2,3/4)`, `-1/R` in those of `[1/4,1/2)`. -/
noncomputable def rho (R q : ℕ) (θ : Mid R q) : ℝ := if θ.1.val < 2 * q then -(1 / R) else 1 / R

lemma mid_sum (hR : R = 4 * q) (F : ℕ → ℝ) : ∑ θ : Mid R q, F θ.1.val = ∑ j ∈ range q, (F (q + j) + F (2 * q + j)) := by
  have h1 : ∑ θ : Mid R q, F θ.1.val = ∑ k ∈ Ico q (3 * q), F k := by
    refine Finset.sum_bij (fun θ _ => θ.1.val) (fun θ _ => mem_Ico.2 θ.2) (fun θ _ θ' _ h => Subtype.ext (ZMod.val_injective R h))
      (fun k hk => ?_) fun _ _ => rfl
    rw [mem_Ico] at hk
    have : (k : ZMod R).val = k := ZMod.val_cast_of_lt (by omega)
    exact ⟨⟨k, by rw [this]; exact hk⟩, mem_univ _, this⟩
  rw [h1, ← Finset.sum_Ico_consecutive F (show q ≤ 2 * q by omega) (show 2 * q ≤ 3 * q by omega), sum_Ico_eq_sum_range,
    sum_Ico_eq_sum_range, show 2 * q - q = q by omega, show 3 * q - 2 * q = q by omega, sum_add_distrib]

lemma rho_sum (hR : R = 4 * q) : ∑ θ, rho R q θ = 0 := by
  have := mid_sum hR fun k => if k < 2 * q then -(1 / (R:ℝ)) else 1 / R
  refine Eq.trans ?_ (this.trans (Finset.sum_eq_zero fun j hj => ?_))
  · rfl
  · rw [mem_range] at hj
    rw [ite_eq_left (by omega), ite_eq_right (by omega)]; ring

lemma rho_abs (θ : Mid R q) : |rho R q θ| = 1 / R := by
  unfold rho; split_ifs
  · rw [abs_neg, abs_of_nonneg (by positivity)]
  · rw [abs_of_nonneg (by positivity)]

/-- Time of the test point `θ`. -/
noncomputable def tth (L ℓ : ℝ) (θ : Mid R q) : ℝ := tm L (L / (π * ℓ)) ((θ.1.val + 1 / 2) / R)

/-- The test. -/
noncomputable def tst (L ℓ : ℝ) (R q : ℕ) [NeZero R] : ℝ →₀ ℝ := ∑ θ : Mid R q, rho R q θ • Finsupp.single (tth L ℓ θ) 1

lemma tm_half (L B : ℝ) : tm L B (1 / 2) = 0 := by
  unfold tm; rw [show π * (1 / 2) = π / 2 by ring, cos_pi_div_two]; simp

lemma sin_mid {x : ℝ} (h1 : 1 / 4 ≤ x) (h2 : x ≤ 3 / 4) : 1 / 2 ≤ sin (π * x) ^ 2 := by
  have pi0 := pi_pos
  have : cos (2 * (π * x)) ≤ 0 := by
    refine cos_nonpos_of_pi_div_two_le_of_le ?_ ?_ <;> nlinarith
  rw [cos_two_mul] at this
  linarith [sin_sq_add_cos_sq (π * x)]

/-- The sine coefficients of the test, for `w ℓ = μ ≤ 1`. -/
lemma sine_coeff (hR : R = 4 * q) {L ℓ w μ : ℝ} (hL : 0 < L) (hℓ : 0 < ℓ) (hLℓ : 4 * ℓ ≤ L) (hw : w * ℓ = μ) (m0 : 0 ≤ μ) (m1 : μ ≤ 1) :
    μ / 8 ≤ ∑ θ : Mid R q, rho R q θ * sin (w * tth L ℓ θ) := by
  have pi0 := pi_pos
  have w0 : 0 ≤ w := by by_contra h; push Not at h; nlinarith
  have R0 : (0:ℝ) < R := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne R)
  have q0 : (0:ℝ) < q := by
    have : q ≠ 0 := by rintro rfl; exact NeZero.ne R (by omega)
    exact_mod_cast Nat.pos_of_ne_zero this
  have Rq : (R:ℝ) = 4 * q := by exact_mod_cast hR
  set B := L / (π * ℓ) with hB
  have B1 : 1 ≤ B := by rw [hB, le_div_iff₀ (by positivity)]; nlinarith [Real.pi_le_four]
  have LB : L / B = π * ℓ := by rw [hB]; field_simp
  -- Jordan's inequality
  have J : ∀ t z, 0 ≤ z → π * ℓ * z ≤ t → t ≤ π * ℓ / 2 → 2 * μ * z ≤ sin (w * t) := by
    intro t z hz h1 h2
    have t0 : 0 ≤ t := le_trans (by positivity) h1
    have := Real.mul_le_sin (x := w * t) (by positivity) (by
      calc w * t ≤ w * (π * ℓ / 2) := mul_le_mul_of_nonneg_left h2 w0
        _ = μ * (π / 2) := by rw [← hw]; ring
        _ ≤ 1 * (π / 2) := mul_le_mul_of_nonneg_right m1 (by positivity)
        _ = π / 2 := one_mul _)
    refine le_trans ?_ this
    calc 2 * μ * z = 2 / π * (w * (π * ℓ * z)) := by rw [← hw]; field_simp
      _ ≤ _ := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h1 w0) (by positivity)
  let F : ℕ → ℝ := fun k => 1 / R * (2 * μ * if k < 2 * q then (1 / 2 - ((k:ℝ) + 1 / 2) / R : ℝ) else ((k:ℝ) + 1 / 2) / R - 1 / 2)
  have T : ∀ θ : Mid R q, F θ.1.val ≤ rho R q θ * sin (w * tth L ℓ θ) := by
    intro θ
    obtain ⟨h1, h2⟩ := θ.2
    have h1' : (q:ℝ) ≤ θ.1.val := by exact_mod_cast h1
    have h2' : (θ.1.val:ℝ) + 1 ≤ 3 * q := by exact_mod_cast h2
    have x1 : 1 / 4 ≤ ((θ.1.val:ℝ) + 1 / 2) / R := by rw [Rq, le_div_iff₀ (by positivity)]; linarith
    have x2 : ((θ.1.val:ℝ) + 1 / 2) / R ≤ 3 / 4 := by rw [Rq, div_le_iff₀ (by positivity)]; linarith
    simp only [F, rho, tth]
    rw [← hB]
    generalize hx : ((θ.1.val:ℝ) + 1 / 2) / R = x at x1 x2
    split_ifs with hh
    · have h3 : (θ.1.val:ℝ) + 1 ≤ 2 * q := by exact_mod_cast hh
      have x3 : x ≤ 1 / 2 := by rw [← hx, Rq, div_le_iff₀ (by positivity)]; linarith
      have g1 := tm_ge hL B1 (by linarith) x3 (by norm_num)
      have g2 := tm_le hL B1 (c₁ := 1 / 2) (by norm_num) (by linarith) x3 (by norm_num) fun z a b => sin_mid (by linarith) (by linarith)
      rw [tm_half, LB] at g1 g2
      have := J (-tm L B x) (1 / 2 - x) (by linarith) (by linarith) (by
        refine le_trans (by linarith [g2]) (?_ : π * ℓ / (1 / 2) * (1 / 2 - x) ≤ _)
        have : 0 < π * ℓ := by positivity
        rw [div_div_eq_mul_div, div_one]; nlinarith)
      rw [mul_neg, sin_neg] at this
      have r0 : (0:ℝ) ≤ 1 / R := by positivity
      nlinarith [mul_le_mul_of_nonneg_left this r0]
    · have h3 : (2:ℝ) * q ≤ θ.1.val := by exact_mod_cast not_lt.1 hh
      have x3 : 1 / 2 ≤ x := by rw [← hx, Rq, le_div_iff₀ (by positivity)]; linarith
      have g1 := tm_ge hL B1 (by norm_num) x3 (by linarith)
      have g2 := tm_le hL B1 (c₁ := 1 / 2) (by norm_num) (by norm_num) x3 (by linarith) fun z a b => sin_mid (by linarith) (by linarith)
      rw [tm_half, LB] at g1 g2
      have := J (tm L B x) (x - 1 / 2) (by linarith) (by linarith) (by
        refine le_trans (by linarith [g2]) (?_ : π * ℓ / (1 / 2) * (x - 1 / 2) ≤ _)
        have : 0 < π * ℓ := by positivity
        rw [div_div_eq_mul_div, div_one]; nlinarith)
      exact mul_le_mul_of_nonneg_left this (by positivity)
  refine le_trans (le_of_eq ?_) (sum_le_sum fun θ _ => T θ)
  rw [mid_sum hR F]
  have e : ∀ j ∈ range q, F (q + j) + F (2 * q + j) = 1 / R * (2 * μ * (1 / 4)) := fun j hj => by
    rw [mem_range] at hj
    simp only [F]
    rw [ite_eq_left (by omega), ite_eq_right (by omega)]
    push_cast; rw [Rq]; field_simp; ring
  rw [sum_congr rfl e, sum_const, card_range, nsmul_eq_mul, Rq]; field_simp; ring

/-- `∑_{m ≤ k} m² ≥ k³/3`. -/
lemma sum_sq_ge (k : ℕ) : (k:ℝ) ^ 3 / 3 ≤ ∑ m ∈ range k, ((m:ℝ) + 1) ^ 2 := by
  induction k with
  | zero => simp
  | succ k ih => rw [sum_range_succ]; push_cast; nlinarith [(Nat.cast_nonneg k : (0:ℝ) ≤ k)]

/-- **Lower bound of Theorem 9.4.** -/
theorem test_lower {α g M κ L : ℝ} (h : JP α g M κ L) (hR : R = 4 * q) {P : ℕ → ℝ}
    (hP : ∀ k ≥ 1, Tendsto (fun K => PK α g M κ L K k) atTop (𝓝 (P k))) (P0 : ∀ k ≥ 1, 0 ≤ P k) {k : ℕ} (hk : 1 ≤ k) :
    α / (2 * π) * freq L k * P k ≤ 96 * α * (2 / L * ∑' m, ((ptTests L).co (tst L (1 / freq L k) R q) (m + 1, false) ^ 2 +
      (ptTests L).co (tst L (1 / freq L k) R q) (m + 1, true) ^ 2) * P (m + 1)) := by
  have pi0 := pi_pos
  have L0 := h.hL
  have k0 : (1:ℝ) ≤ k := by exact_mod_cast hk
  have f0 : 0 < freq L k := by unfold freq; positivity
  set v := tst L (1 / freq L k) R q with hv
  have mono := lemma_9_3 h.hα h.hg h.hM h.hκ h.hL hP
  set s : ℕ → ℝ := fun m => ((ptTests L).co v (m + 1, false) ^ 2 + (ptTests L).co v (m + 1, true) ^ 2) * P (m + 1) with hs
  have s0 : ∀ m, 0 ≤ s m := fun m => mul_nonneg (by positivity) (P0 _ (by omega))
  have hLℓ : 4 * (1 / freq L k) ≤ L := by
    have : (4:ℝ) ≤ 2 * π * k := by nlinarith [Real.pi_gt_three]
    unfold freq; rw [one_div_div, mul_div_assoc', div_le_iff₀ (by positivity)]; nlinarith
  have low : ∀ m ∈ range k, 1 / (64 * (k:ℝ) ^ 2) * P k * ((m:ℝ) + 1) ^ 2 ≤ s m := by
    intro m hm
    rw [mem_range] at hm
    have m1 : ((m:ℝ) + 1) / k ≤ 1 := by rw [div_le_one (by positivity)]; exact_mod_cast hm
    have sc := sine_coeff (R := R) (q := q) hR (w := freq L (m + 1)) (μ := ((m:ℝ) + 1) / k) L0 (one_div_pos.2 f0) hLℓ
      (by unfold freq; push_cast; field_simp) (by positivity) m1
    have e : (ptTests L).co v (m + 1, true) = ∑ θ : Mid R q, rho R q θ * sin (freq L (m + 1) * tth L (1 / freq L k) θ) := by
      rw [hv, tst, map_sum, Finset.sum_apply]
      refine sum_congr rfl fun θ _ => ?_
      rw [map_smul, Pi.smul_apply, smul_eq_mul]; congr 1
      exact (ptTests L).co_pt _ _
    rw [← e] at sc
    have p1 : P k ≤ P (m + 1) := mono (Set.mem_Ici.2 (by omega)) (Set.mem_Ici.2 hk) hm
    have p0 := P0 k hk
    have sq : (((m:ℝ) + 1) / k / 8) ^ 2 ≤ (ptTests L).co v (m + 1, true) ^ 2 := pow_le_pow_left₀ (by positivity) sc 2
    calc _ = (((m:ℝ) + 1) / k / 8) ^ 2 * P k := by field_simp; ring
      _ ≤ (ptTests L).co v (m + 1, true) ^ 2 * P (m + 1) := mul_le_mul sq p1 p0 (sq_nonneg _)
      _ ≤ s m := mul_le_mul_of_nonneg_right (le_add_of_nonneg_left (sq_nonneg _)) (p0.trans p1)
  have ss : Summable s := by
    refine Summable.of_nonneg_of_le s0 (g := s) (f := fun m => (L / 2) * (ptTests L).pr α M κ v v (m + 1)) (fun m => ?_)
      (((summable_nat_add_iff 1).2 ((ptTests L).pr_summable h v v)).mul_left _)
    have := P_le h hP (k := m + 1) (by omega)
    have e : (L / 2) * (ptTests L).pr α M κ v v (m + 1) = ((ptTests L).co v (m + 1, false) ^ 2 + (ptTests L).co v (m + 1, true) ^ 2) *
        (1 / A α M κ (freq L (m + 1))) := by
      have A0 : 0 ≤ A α M κ (freq L (m + 1)) := by
        have := h.hα; have := h.hM; have := h.hκ; unfold A; positivity
      unfold Tests.pr sig
      rw [sq_sqrt (by positivity)]
      rcases A0.eq_or_lt with z | z
      · rw [← z]; simp
      · field_simp
    rw [e]
    exact mul_le_mul_of_nonneg_left this (by positivity)
  have tot := (sum_le_sum low).trans (ss.sum_le_tsum _ fun m _ => s0 m)
  rw [← mul_sum] at tot
  have p0 := P0 k hk
  have c0 : 0 ≤ 1 / (64 * (k:ℝ) ^ 2) * P k := by positivity
  have t2 := (mul_le_mul_of_nonneg_left (sum_sq_ge k) c0).trans tot
  have a0 := h.hα
  calc α / (2 * π) * freq L k * P k = 96 * α * (2 / L * (1 / (64 * (k:ℝ) ^ 2) * P k * ((k:ℝ) ^ 3 / 3))) := by
        unfold freq; field_simp; ring
    _ ≤ _ := by gcongr

end test

end Schmid.Disc
