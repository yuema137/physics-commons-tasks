import Schmid.NearCells

/-!
# One change of scale for the ring kernel (R4)
-/

namespace Schmid.Kernel

set_option linter.unusedSectionVars false

open Finset

section inner
variable {ι : Type*} [Fintype ι] [DecidableEq ι] {M : ℕ} [NeZero M]

/-- Points outside a set where the charge vanishes do not matter. -/
lemma sum_inner (S : Finset ι) (P : ι → Prop) [DecidablePred P] (q : ι → ℝ) (hq : ∀ k, q k ≠ 0 → P k)
    (F : ι → ℝ) : ∑ k ∈ S, q k * F k = ∑ k ∈ S.filter P, q k * F k := by
  rw [Finset.sum_filter_of_ne]
  intro k _ h
  exact hq k (left_ne_zero_of_mul h)

lemma noise_inner (S : Finset ι) (P : ι → Prop) [DecidablePred P] (s q : ι → ℝ)
    (hq : ∀ k, q k ≠ 0 → P k) : noise (S.filter P) s q = noise S s q := by
  have e : ∀ S : Finset ι, noise S s q = ∑ k ∈ S, q k * ∑ l ∈ S, q l * (1 + min (s k) (s l)) := by
    intro S; unfold noise
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun l _ => by ring
  rw [e, e, sum_inner S P q hq]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [sum_inner S P q hq]

/-- `diff_kernel` for charges supported in `[1/4, 3/4]`. -/
lemma diff_kernel_inner (S S' : Finset ι) (s q : ι → ℝ) (hq : ∀ k, q k ≠ 0 → 1/4 ≤ s k ∧ s k ≤ 3/4)
    (H H' : ℝ → ℝ) {A : ℝ} (hA : 0 ≤ A) (H0 : H 0 = 0)
    (Hd : ∀ h ∈ Set.Icc (-(1/2):ℝ) (1/2), HasDerivAt H (H' h) h)
    (Hb : ∀ h ∈ Set.Icc (-(1/2):ℝ) (1/2), |H' h| ≤ A)
    (Hl : ∀ x ∈ Set.Icc (-(1/2):ℝ) (1/2), ∀ y ∈ Set.Icc (-(1/2):ℝ) (1/2),
      |H' x - H' y| ≤ A * |x - y|) :
    |∑ k ∈ S, ∑ l ∈ S', q k * q l * H (s k - s l)| ≤ A * (noise S s q + noise S' s q) := by
  classical
  have e : ∑ k ∈ S, ∑ l ∈ S', q k * q l * H (s k - s l) =
      ∑ k ∈ S.filter (fun k => 1/4 ≤ s k ∧ s k ≤ 3/4), ∑ l ∈ S'.filter (fun k => 1/4 ≤ s k ∧ s k ≤ 3/4),
        q k * q l * H (s k - s l) := by
    have : ∀ (S S' : Finset ι), ∑ k ∈ S, ∑ l ∈ S', q k * q l * H (s k - s l) =
        ∑ k ∈ S, q k * ∑ l ∈ S', q l * H (s k - s l) := fun S S' =>
      Finset.sum_congr rfl fun k _ => by
        rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun l _ => by ring
    rw [this, this, sum_inner S _ q hq]
    exact Finset.sum_congr rfl fun k _ => by rw [sum_inner S' _ q hq]
  rw [e, ← noise_inner S _ s q hq, ← noise_inner S' _ s q hq]
  refine diff_kernel _ _ s q s q H H' (a := 1/4) (L := 1/2) hA (by norm_num) (by norm_num) (by norm_num)
    ?_ ?_ H0 Hd Hb Hl
  · intro k hk; have := (Finset.mem_filter.1 hk).2; exact ⟨this.1, by linarith [this.2]⟩
  · intro k hk; have := (Finset.mem_filter.1 hk).2; exact ⟨this.1, by linarith [this.2]⟩

/-- One pair of neighbouring cells, inner points: `LamP(ρ + s - s') - LamP(ρ)`, `1 ≤ ρ ≤ M-1`. -/
lemma adjacent_pair {P : ℝ} (S S' : Finset ι) (s q : ι → ℝ)
    (hq : ∀ k, q k ≠ 0 → 1/4 ≤ s k ∧ s k ≤ 3/4) {ρ : ℝ} (h1 : 1 ≤ ρ) (h2 : ρ ≤ P - 1) :
    |∑ k ∈ S, ∑ l ∈ S', q k * q l * (LamP P (ρ + (s k - s l)) - LamP P ρ)| ≤
      Real.pi ^ 2 * (noise S s q + noise S' s q) := by
  have hpi := Real.pi_gt_three
  have hI : ∀ h ∈ Set.Icc (-(1/2):ℝ) (1/2), ρ + h ∈ Set.Icc (1/2 : ℝ) (P - 1/2) := fun h hh =>
    ⟨by linarith [hh.1], by linarith [hh.2]⟩
  refine diff_kernel_inner S S' s q hq (fun h => LamP P (ρ + h) - LamP P ρ)
    (fun h => dLam P (ρ + h)) (sq_nonneg Real.pi) (by simp) ?_ ?_ ?_
  · intro h hh
    have hp := hI h hh
    have d1 := (hasDerivAt_LamP (P := P) (t := ρ + h) (by linarith [hp.1])
      (by linarith [hp.2])).comp h ((hasDerivAt_id h).const_add ρ)
    exact (d1.sub_const (LamP P ρ)).congr_deriv (by simp)
  · intro h hh
    have hp := hI h hh
    refine (dLam_abs (d := 1/2) (by norm_num) hp.1 hp.2).trans ?_
    rw [show Real.pi / (2 * (1/2)) = Real.pi by ring]; nlinarith
  · intro x hx y hy
    have := dLam_lip (P := P) (d := 1/2) (by norm_num) (hI x hx) (hI y hy)
    rw [show ρ + x - (ρ + y) = x - y by ring,
      show Real.pi ^ 2 / (4 * (1/2 : ℝ) ^ 2) = Real.pi ^ 2 by ring] at this
    exact this

/-- The weight of neighbouring cells. -/
noncomputable def adjW (r : ZMod M) : ℝ := if r = 1 ∨ r = -1 then Real.pi ^ 2 else 0

lemma sum_adjW (hM : 4 ≤ M) : ∑ r : ZMod M, adjW r = 2 * Real.pi ^ 2 := by
  obtain ⟨_, _, o3⟩ := one_facts (M := M) hM
  have : ∀ r : ZMod M, adjW r =
      (if r = 1 then Real.pi ^ 2 else 0) + (if r = -1 then Real.pi ^ 2 else 0) := by
    intro r
    unfold adjW
    by_cases h1 : r = 1
    · subst h1; simp [o3]
    · simp [h1]
  rw [Finset.sum_congr rfl fun r _ => this r, Finset.sum_add_distrib, Finset.sum_ite_eq',
    Finset.sum_ite_eq']
  simp only [Finset.mem_univ, ite_true]; ring

lemma adjacent_cells (hM : 4 ≤ M) (c : ι → ZMod M) (s q : ι → ℝ)
    (hq : ∀ k, q k ≠ 0 → 1/4 ≤ s k ∧ s k ≤ 3/4) (i j : ZMod M) :
    |∑ k ∈ cell c i, ∑ l ∈ cell c j, (if c k - c l = 1 ∨ c k - c l = -1 then q k * q l *
      (LamP M (((c k).val + s k) - ((c l).val + s l)) - ringK M (c k) (c l)) else 0)| ≤
      adjW (i - j) * (noise (cell c i) s q + noise (cell c j) s q) := by
  have hM' : (4:ℝ) ≤ M := by exact_mod_cast hM
  obtain ⟨o1, o2, _⟩ := one_facts (M := M) hM
  unfold adjW
  by_cases hr : i - j = 1 ∨ i - j = -1
  · rw [ite_eq_left hr]
    have hr0 : i ≠ j := by
      intro h
      rw [h, sub_self] at hr
      rcases hr with h | h
      · exact o2 h.symm
      · exact o2 (neg_eq_zero.1 h.symm)
    have hρ : (1:ℝ) ≤ (i - j).val ∧ ((i - j).val : ℝ) ≤ M - 1 := by
      rcases hr with h | h <;> rw [h]
      · rw [o1]; push_cast; constructor <;> linarith
      · rw [val_neg' o2, o1]; push_cast; constructor <;> linarith
    refine le_of_eq_of_le (congrArg _ ?_)
      (adjacent_pair (P := M) (cell c i) (cell c j) s q hq hρ.1 hρ.2)
    refine Finset.sum_congr rfl fun k hk => Finset.sum_congr rfl fun l hl => ?_
    rw [mem_cell] at hk hl
    have p1 := LamP_cells M i j (s k - s l)
    have p2 := LamP_cells M i j 0
    rw [add_zero, add_zero] at p2
    rw [hk, hl, ite_eq_left hr, ringK, ite_eq_right hr0, p1, p2,
      show (i.val : ℝ) + s k - (j.val + s l) = (i.val : ℝ) - j.val + (s k - s l) by ring]
  · rw [ite_eq_right hr, zero_mul]
    refine le_of_eq (abs_eq_zero.2 (Finset.sum_eq_zero fun k hk => Finset.sum_eq_zero fun l hl => ?_))
    rw [mem_cell] at hk hl; rw [hk, hl, ite_eq_right hr]

/-- Neighbouring cells, inner points. -/
lemma adjacent_inner (hM : 4 ≤ M) (c : ι → ZMod M) (s q : ι → ℝ)
    (hq : ∀ k, q k ≠ 0 → 1/4 ≤ s k ∧ s k ≤ 3/4) :
    |∑ k, ∑ l, (if c k - c l = 1 ∨ c k - c l = -1 then q k * q l *
      (LamP M (((c k).val + s k) - ((c l).val + s l)) - ringK M (c k) (c l)) else 0)| ≤
      40 * star c s q := by
  classical
  have hpi4 := Real.pi_lt_d2
  have hpi := Real.pi_pos
  obtain ⟨N, hN⟩ : ∃ N : ZMod M → ℝ, ∀ i, N i = noise (cell c i) s q := ⟨_, fun _ => rfl⟩
  have hN0 : 0 ≤ ∑ i, N i := by
    refine Finset.sum_nonneg fun i _ => ?_
    rw [hN, ← noise_inner (cell c i) _ s q hq]
    exact noise_nonneg _ _ _ fun k hk => by linarith [(Finset.mem_filter.1 hk).2.1]
  have h1 := fun i j => adjacent_cells hM c s q hq i j
  have h2 : ∑ i, ∑ j, adjW (i - j) * (N i + N j) = 4 * Real.pi ^ 2 * ∑ i, N i := by
    rw [schur_cells M adjW N, sum_adjW hM]; ring
  rw [sum_cells c, star_eq]
  simp only [← hN] at h1 ⊢
  refine ((Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun i _ =>
    (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun j _ => h1 i j))).trans ?_
  rw [h2]
  exact mul_le_mul_of_nonneg_right (by nlinarith) hN0

/-- The same cell, inner points: the smooth part `-log sinc(πh/M)`. -/
lemma same_inner (hM : 4 ≤ M) (c : ι → ZMod M) (s q : ι → ℝ)
    (hq : ∀ k, q k ≠ 0 → 1/4 ≤ s k ∧ s k ≤ 3/4) :
    |∑ k, ∑ l, (if c k = c l then q k * q l *
      (-Real.log (Real.sinc (Real.pi * (s k - s l) / M))) else 0)| ≤ 4 * star c s q := by
  have hM' : (4:ℝ) ≤ M := by exact_mod_cast hM
  have hpi := Real.pi_gt_three
  have hpi4 := Real.pi_lt_d2
  obtain ⟨g, hg⟩ : ∃ g : ℝ, g = Real.pi / M := ⟨_, rfl⟩
  have g0 : 0 ≤ g := by rw [hg]; positivity
  have g1 : g ≤ 1 := by rw [hg, div_le_one (by linarith)]; linarith
  have hI : ∀ h ∈ Set.Icc (-(1/2):ℝ) (1/2), g * h ∈ Set.Icc (-1:ℝ) 1 := fun h hh =>
    ⟨by nlinarith [hh.1, hh.2], by nlinarith [hh.1, hh.2]⟩
  have hl : ∀ x ∈ Set.Icc (-(1/2):ℝ) (1/2), ∀ y ∈ Set.Icc (-(1/2):ℝ) (1/2),
      |dSinc (g * x) * g - dSinc (g * y) * g| ≤ 2 * |x - y| := by
    intro x hx y hy
    have := dSinc_lip (hI x hx) (hI y hy)
    rw [← mul_sub, abs_mul, abs_of_nonneg g0] at this
    rw [← sub_mul, abs_mul, abs_of_nonneg g0]
    have a := abs_nonneg (x - y)
    calc _ ≤ 2 * (g * |x - y|) * g := mul_le_mul_of_nonneg_right this g0
      _ = 2 * |x - y| * (g * g) := by ring
      _ ≤ 2 * |x - y| * 1 := mul_le_mul_of_nonneg_left (by nlinarith) (by positivity)
      _ = _ := mul_one _
  have pair : ∀ i : ZMod M, |∑ k ∈ cell c i, ∑ l ∈ cell c i, q k * q l *
      (-Real.log (Real.sinc (Real.pi * (s k - s l) / M)))| ≤ 4 * noise (cell c i) s q := by
    intro i
    have h := diff_kernel_inner (cell c i) (cell c i) s q hq
      (fun h => -Real.log (Real.sinc (g * h))) (fun h => dSinc (g * h) * g) (A := 2) (by norm_num)
      (by simp)
      (fun h hh => by
        have := (hasDerivAt_logSinc (hI h hh)).comp h ((hasDerivAt_id h).const_mul g)
        exact this.congr_deriv (by simp))
      (fun h hh => by
        have := hl h hh 0 (by constructor <;> norm_num)
        rw [mul_zero, dSinc_zero, zero_mul, sub_zero, sub_zero] at this
        have h2 : |h| ≤ 1/2 := abs_le.2 hh
        linarith) hl
    refine (le_of_eq_of_le (congrArg _ ?_) h).trans (le_of_eq (by ring))
    refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => ?_
    rw [hg]; congr 5; ring
  have e : ∑ k, ∑ l, (if c k = c l then q k * q l *
      (-Real.log (Real.sinc (Real.pi * (s k - s l) / M))) else 0) =
      ∑ i, ∑ k ∈ cell c i, ∑ l ∈ cell c i, q k * q l *
      (-Real.log (Real.sinc (Real.pi * (s k - s l) / M))) := by
    rw [sum_cell c]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun k hk => ?_
    rw [mem_cell] at hk
    rw [cell, Finset.sum_filter]
    exact Finset.sum_congr rfl fun l _ => by rw [hk]; simp only [eq_comm]
  rw [e, star_eq, Finset.mul_sum]
  exact (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun i _ => pair i)

end inner

/-! ### Sites (cell, position) -/

section sites
variable {M b : ℕ} [NeZero M]

/-- The offset `y/b`. -/
noncomputable def off (p : ZMod M × Fin b) : ℝ := (p.2 : ℝ) / b

lemma off_mem (p : ZMod M × Fin b) : 0 ≤ off p ∧ off p ≤ 1 := by
  have h : ((p.2 : ℕ) : ℝ) ≤ b := by exact_mod_cast p.2.2.le
  refine ⟨by unfold off; positivity, ?_⟩
  exact div_le_one_of_le₀ h (by positivity)

lemma pos_eq (p : ZMod M × Fin b) : pos p = (p.1.val : ℝ) + off p := rfl

lemma sum_cell_fst (i : ZMod M) (F : ZMod M × Fin b → ℝ) :
    ∑ p ∈ cell Prod.fst i, F p = ∑ y, F (i, y) := by
  rw [cell, Finset.sum_filter, Fintype.sum_prod_type, Finset.sum_eq_single i]
  · simp
  · intro j _ hj; exact Finset.sum_eq_zero fun y _ => ite_eq_right hj
  · simp

lemma card_cell_fst (i : ZMod M) : (cell (Prod.fst : ZMod M × Fin b → ZMod M) i).card ≤ b := by
  have h : (cell (Prod.fst : ZMod M × Fin b → ZMod M) i) = univ.image fun y : Fin b => (i, y) := by
    ext ⟨j, y⟩; simp [cell, eq_comm]
  rw [h]; exact Finset.card_image_le.trans (by simp)

/-- Different sites have distance at least `1/b`. -/
lemma site_sep (hb : 0 < b) {p p' : ZMod M × Fin b} (h : p ≠ p') (z : ℤ) :
    1 / (b : ℝ) ≤ |(((p.1).val : ℝ) + off p) - ((p'.1).val + off p') - z * M| := by
  have hb' : (0:ℝ) < b := by exact_mod_cast hb
  have hM : 0 < M := NeZero.pos M
  obtain ⟨n, hn⟩ : ∃ n : ℤ, n = (b * p.1.val + p.2.val : ℤ) - (b * p'.1.val + p'.2.val) - z * (b * M) :=
    ⟨_, rfl⟩
  have e : (((p.1).val : ℝ) + off p) - ((p'.1).val + off p') - z * M = (n : ℝ) / b := by
    rw [hn, off, off]; push_cast; field_simp
  have hn0 : n ≠ 0 := by
    intro h0
    rw [h0] at hn
    apply h
    have a1 : (b * p.1.val + p.2.val : ℕ) < b * M := by
      have := ZMod.val_lt p.1; have := p.2.2
      calc _ < b * p.1.val + b := by omega
        _ = b * (p.1.val + 1) := by ring
        _ ≤ b * M := Nat.mul_le_mul_left _ (by omega)
    have a2 : (b * p'.1.val + p'.2.val : ℕ) < b * M := by
      have := ZMod.val_lt p'.1; have := p'.2.2
      calc _ < b * p'.1.val + b := by omega
        _ = b * (p'.1.val + 1) := by ring
        _ ≤ b * M := Nat.mul_le_mul_left _ (by omega)
    have a3 : ((b * p.1.val + p.2.val : ℕ) : ℤ) - ((b * p'.1.val + p'.2.val : ℕ) : ℤ) =
        ((b * M : ℕ) : ℤ) * z := by push_cast; linarith
    have a4 : b * p.1.val + p.2.val = b * p'.1.val + p'.2.val := by
      have hp : (0:ℤ) < ((b * M : ℕ) : ℤ) := by exact_mod_cast Nat.mul_pos hb hM
      rcases lt_trichotomy z 0 with hz | hz | hz
      · have := mul_le_mul_of_nonneg_left (by omega : z ≤ -1) hp.le; omega
      · subst hz; omega
      · have := mul_le_mul_of_nonneg_left (by omega : 1 ≤ z) hp.le; omega
    have a5 : p.1.val = p'.1.val := by
      have h1 := congrArg (· / b) a4
      simpa [Nat.mul_add_div hb, Nat.div_eq_of_lt p.2.2, Nat.div_eq_of_lt p'.2.2] using h1
    have a6 : p.2.val = p'.2.val := by rw [a5] at a4; omega
    exact Prod.ext (ZMod.val_injective M a5) (Fin.ext a6)
  rw [e, abs_div, abs_of_pos hb']
  have : (1:ℝ) ≤ |(n:ℝ)| := by exact_mod_cast Int.one_le_abs hn0
  gcongr

/-- The fine kernel with the constant `-log b` removed. -/
lemma siteK_eq (hb : 0 < b) (p p' : ZMod M × Fin b) :
    siteK M b p p' = (if p = p' then 1 + Real.log b else
      LamP M (((p.1).val + off p) - ((p'.1).val + off p'))) - Real.log b := by
  unfold siteK
  by_cases h : p = p'
  · rw [ite_eq_left h, ite_eq_left h]; ring
  · rw [ite_eq_right h, ite_eq_right h, pos_eq, pos_eq]
    have hb' : (0:ℝ) < b := by exact_mod_cast hb
    have hM : (0:ℝ) < M := by exact_mod_cast NeZero.pos M
    have sep := site_sep hb h
    generalize ((p.1).val : ℝ) + off p = x at *
    generalize ((p'.1).val : ℝ) + off p' = y at *
    have hs : Real.sin (Real.pi * (x - y) / M) ≠ 0 := by
      intro h0
      obtain ⟨z, hz⟩ := Real.sin_eq_zero_iff.1 h0
      have h1 : x - y = z * M := by
        have := Real.pi_pos; field_simp at hz; linarith
      have := sep z
      rw [h1, sub_self, abs_zero] at this
      have : 0 < 1 / (b:ℝ) := by positivity
      linarith
    unfold LamP
    have hpi := Real.pi_pos
    rw [show Real.pi * (b * x - b * y) / (b * M) = Real.pi * (x - y) / M by field_simp,
      show (b:ℝ) * M / Real.pi * Real.sin (Real.pi * (x - y) / M) =
        b * (M / Real.pi * Real.sin (Real.pi * (x - y) / M)) by ring,
      Real.log_mul hb'.ne' (mul_ne_zero (by positivity) hs)]
    ring

/-- Inside one cell the kernel is `T` plus a smooth part. -/
lemma same_cell_kernel (hM : 4 ≤ M) (hb : 0 < b) (i : ZMod M) (y y' : Fin b) :
    (if ((i, y) : ZMod M × Fin b) = (i, y') then 1 + Real.log b else
      LamP M (((i.val : ℝ) + off (i, y)) - (i.val + off (i, y')))) =
      logT b y y' + -Real.log (Real.sinc (Real.pi * (off (i, y) - off (i, y')) / M)) := by
  have hb' : (0:ℝ) < b := by exact_mod_cast hb
  have hM' : (4:ℝ) ≤ M := by exact_mod_cast hM
  have hM0 : (0:ℝ) < M := by linarith
  have hpi := Real.pi_pos
  unfold logT
  by_cases h : y = y'
  · subst h; simp
  · rw [ite_eq_right (fun e => h (Prod.mk.inj e).2), ite_eq_right h, off, off]
    have hy : ((y:ℕ) : ℝ) - (y':ℕ) ≠ 0 := by
      rw [sub_ne_zero]; exact_mod_cast fun e => h (Fin.ext e)
    obtain ⟨d, hd⟩ : ∃ d : ℝ, d = ((y:ℕ) : ℝ) - (y':ℕ) := ⟨_, rfl⟩
    simp only
    rw [show (i.val : ℝ) + ((y:ℕ) : ℝ) / b - (i.val + ((y':ℕ):ℝ) / b) = d / b by rw [hd]; ring,
      show Real.pi * (((y:ℕ) : ℝ) / b - ((y':ℕ) : ℝ) / b) / M = Real.pi * (d / b) / M by
        rw [hd]; ring, ← hd]
    rw [← hd] at hy
    have hd1 : |d / b| ≤ 1 := by
      rw [abs_div, abs_of_pos hb', div_le_one hb', hd, abs_le]
      have h1 : ((y:ℕ) : ℝ) < b := by exact_mod_cast y.2
      have h2 : ((y':ℕ) : ℝ) < b := by exact_mod_cast y'.2
      have h3 : (0:ℝ) ≤ ((y:ℕ) : ℝ) := by positivity
      have h4 : (0:ℝ) ≤ ((y':ℕ) : ℝ) := by positivity
      constructor <;> linarith
    have hθ : Real.pi * (d / b) / M ∈ Set.Icc (-1:ℝ) 1 := by
      have : |Real.pi * (d / b) / M| ≤ 1 := by
        rw [abs_div, abs_mul, abs_of_pos hpi, abs_of_pos hM0, div_le_one hM0]
        have := Real.pi_lt_d2
        nlinarith [abs_nonneg (d / b)]
      exact abs_le.1 this
    have hs := sinc_pos hθ
    have hne : Real.pi * (d / b) / M ≠ 0 := by positivity
    have e : M / Real.pi * Real.sin (Real.pi * (d / b) / M) =
        d / b * Real.sinc (Real.pi * (d / b) / M) := by
      rw [Real.sinc_of_ne_zero hne]; field_simp
    rw [LamP, e, Real.log_mul (by positivity) hs.ne', ← Real.log_abs (d / b), abs_div,
      abs_of_pos hb', show (b:ℝ) / |d| = (|d| / b)⁻¹ by rw [inv_div], Real.log_inv]
    ring

/-- On finitely many positions the square of the charges is controlled by the noise. -/
lemma sq_le_noise (hb : 0 < b) (i : ZMod M) (q : ZMod M × Fin b → ℝ) (y : Fin b) :
    q (i, y) ^ 2 ≤ (1 + (b:ℝ) ^ 2) * noise (cell Prod.fst i) off q := by
  have hb' : (0:ℝ) < b := by exact_mod_cast hb
  obtain ⟨f, hf⟩ : ∃ f : ℝ → ℝ, ∀ x, f x = max 0 (1 - |b * x - (y:ℕ)|) := ⟨_, fun _ => rfl⟩
  have hsum : ∑ p ∈ cell Prod.fst i, q p * f (off p) = q (i, y) := by
    rw [sum_cell_fst, Finset.sum_eq_single y]
    · rw [hf, off]; simp only
      rw [mul_div_cancel₀ _ hb'.ne']; simp
    · intro y' _ hy
      have h1 : (1:ℝ) ≤ |((y':ℕ):ℝ) - (y:ℕ)| := by
        have : ((y':ℕ):ℤ) - (y:ℕ) ≠ 0 := by
          rw [sub_ne_zero]; exact_mod_cast fun e => hy (Fin.ext e)
        exact_mod_cast Int.one_le_abs this
      rw [hf, off]; simp only
      rw [mul_div_cancel₀ _ hb'.ne', max_eq_left (by linarith), mul_zero]
    · simp
  have h := abel_one (cell Prod.fst i) off q f (ℓ := b) (α := 1) (a := 0) (a' := 1) hb'.le zero_le_one
    (by norm_num) (fun k _ => off_mem k)
    (by
      rw [hf, abs_of_nonneg (le_max_left _ _)]
      exact max_le zero_le_one (by linarith [abs_nonneg ((b:ℝ) * 0 - (y:ℕ))]))
    (by
      intro x z _ _ _ _
      rw [hf, hf]
      refine (abs_max_sub_max_le_max _ _ _ _).trans (max_le (by simp; positivity) ?_)
      rw [show 1 - |b * x - (y:ℕ)| - (1 - |b * z - (y:ℕ)|) = |b * z - (y:ℕ)| - |b * x - (y:ℕ)| by ring]
      refine (abs_abs_sub_abs_le _ _).trans (le_of_eq ?_)
      rw [show b * z - (y:ℕ) - (b * x - (y:ℕ)) = b * (z - x) by ring, abs_mul, abs_of_pos hb',
        abs_sub_comm])
  rw [hsum, one_mul] at h
  have h1 := sq_add_form_le (cell Prod.fst i) off q (le_refl (0:ℝ))
  have h2 := form_nonneg (cell Prod.fst i) off q (a := 0) fun k _ => (off_mem k).1
  have h3 := Real.sq_sqrt h2
  rw [← sq_abs (∑ k ∈ _, q k)] at h1
  generalize |∑ k ∈ cell Prod.fst i, q k| = Q at *
  generalize √(form (cell Prod.fst i) off q 0) = W at *
  have h4 : q (i, y) ^ 2 ≤ (Q + b * W) ^ 2 := by
    rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) h 2
  calc _ ≤ _ := h4
    _ ≤ (1 + (b:ℝ) ^ 2) * (Q ^ 2 + W ^ 2) := by nlinarith [sq_nonneg (b * Q - W)]
    _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith) (by positivity)

lemma sum_sq_le_star (hb : 0 < b) (q : ZMod M × Fin b → ℝ) :
    ∑ p, q p ^ 2 ≤ b * (1 + (b:ℝ) ^ 2) * star Prod.fst off q := by
  rw [star_eq, Fintype.sum_prod_type, Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => ?_
  calc _ ≤ ∑ _y : Fin b, (1 + (b:ℝ) ^ 2) * noise (cell Prod.fst i) off q :=
        Finset.sum_le_sum fun y _ => sq_le_noise hb i q y
    _ = _ := by rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring

lemma sum_same (F : ZMod M × Fin b → ZMod M × Fin b → ℝ) :
    ∑ p, ∑ p', (if p.1 = p'.1 then F p p' else 0) = ∑ i, ∑ y, ∑ y', F (i, y) (i, y') := by
  rw [Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun y _ => ?_
  rw [← sum_cell_fst i (fun p' => F (i, y) p'), cell, Finset.sum_filter]
  exact Finset.sum_congr rfl fun p _ => by simp only [eq_comm]

/-- The `q`-`q` part of the near pairs. -/
lemma near_qq (hM : 4 ≤ M) (hb : 0 < b) (q : ZMod M × Fin b → ℝ)
    (hq : ∀ p, q p ≠ 0 → b ≤ 4 * (p.2 : ℕ) ∧ 4 * (p.2 : ℕ) < 3 * b) :
    ∑ p, ∑ p', (if Near (p.1 - p'.1) then q p * q p' *
        ((if p = p' then 1 + Real.log b else LamP M (((p.1).val + off p) - ((p'.1).val + off p')))
          - ringK M p.1 p'.1) else 0) ≤
      ∑ i, ∑ y, ∑ y', q (i, y) * q (i, y') * logT b y y' + 44 * star Prod.fst off q := by
  have hb' : (0:ℝ) < b := by exact_mod_cast hb
  obtain ⟨o1, o2, o3⟩ := one_facts (M := M) hM
  have hq' : ∀ p, q p ≠ 0 → 1/4 ≤ off p ∧ off p ≤ 3/4 := by
    intro p hp
    obtain ⟨h1, h2⟩ := hq p hp
    have h1 : (b:ℝ) ≤ 4 * (p.2 : ℕ) := by exact_mod_cast h1
    have h2 : 4 * ((p.2 : ℕ):ℝ) ≤ 3 * b := by exact_mod_cast h2.le
    unfold off
    rw [le_div_iff₀ hb', div_le_iff₀ hb']; constructor <;> linarith
  have a1 := (abs_le.1 (adjacent_inner hM Prod.fst off q hq')).2
  have a2 := (abs_le.1 (same_inner hM Prod.fst off q hq')).2
  have a3 : 0 ≤ ∑ i, (∑ y, q (i, y)) ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have e : ∑ p, ∑ p', (if Near (p.1 - p'.1) then q p * q p' *
        ((if p = p' then 1 + Real.log b else LamP M (((p.1).val + off p) - ((p'.1).val + off p')))
          - ringK M p.1 p'.1) else 0) =
      (∑ p, ∑ p', (if p.1 - p'.1 = 1 ∨ p.1 - p'.1 = -1 then q p * q p' *
        (LamP M (((p.1).val + off p) - ((p'.1).val + off p')) - ringK M p.1 p'.1) else 0))
      + (∑ p, ∑ p', (if p.1 = p'.1 then q p * q p' *
          (-Real.log (Real.sinc (Real.pi * (off p - off p') / M))) else 0))
      + (∑ i, ∑ y, ∑ y', q (i, y) * q (i, y') * logT b y y' - ∑ i, (∑ y, q (i, y)) ^ 2) := by
    have e1 : ∑ i, ∑ y, ∑ y', q (i, y) * q (i, y') * logT b y y' - ∑ i, (∑ y, q (i, y)) ^ 2 =
        ∑ p : ZMod M × Fin b, ∑ p' : ZMod M × Fin b,
          (if p.1 = p'.1 then q p * q p' * (logT b p.2 p'.2 - 1) else 0) := by
      rw [sum_same (fun p p' => q p * q p' * (logT b p.2 p'.2 - 1)), ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [pow_two, Finset.sum_mul_sum, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun y _ => ?_
      rw [← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun y' _ => by ring
    rw [e1, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun p _ => ?_
    rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun p' _ => ?_
    by_cases h : p.1 = p'.1
    · obtain ⟨i, y⟩ := p
      obtain ⟨i', y'⟩ := p'
      simp only at h
      subst h
      have hno : ¬(i - i = 1 ∨ i - i = -1) := by
        rw [sub_self]; push Not; exact ⟨o2.symm, (neg_ne_zero.2 o2).symm⟩
      simp only
      rw [ite_eq_left (show Near (i - i) by rw [sub_self]; exact Or.inl rfl),
        ite_eq_right hno,
        same_cell_kernel hM hb]
      simp only [ringK, ite_true]; ring
    · have h0 : p.1 - p'.1 ≠ 0 := sub_ne_zero.2 h
      rw [ite_eq_right h, ite_eq_right h, ite_eq_right (fun e => h (congrArg Prod.fst e))]
      have : Near (p.1 - p'.1) ↔ (p.1 - p'.1 = 1 ∨ p.1 - p'.1 = -1) := by unfold Near; tauto
      simp only [this, add_zero]
  rw [e]
  linarith

end sites

/-- **One change of scale** (Lemma 3.1 for one level). -/
theorem one_step_kernel' (b : ℕ) (hb : 4 ≤ b) : ∃ Kb : ℝ, 0 ≤ Kb ∧
    ∀ (M : ℕ) [NeZero M], 4 ≤ M → ∀ (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ), IsSmooth K a → kNorm a ≤ 1 →
    ∀ q r : ZMod M × Fin b → ℝ,
      (∀ p, q p ≠ 0 → b ≤ 4 * (p.2 : ℕ) ∧ 4 * (p.2 : ℕ) < 3 * b) →
      ∑ p, (q p + r p) = 0 →
      ∑ p, ∑ p', (q p + r p) * (q p' + r p') * (siteK M b p p' + K (pos p / M) (pos p' / M)) ≤
        ∑ i, ∑ j, (∑ y, (q (i, y) + r (i, y))) * (∑ y, (q (j, y) + r (j, y))) *
            (ringK M i j + K (i.val / M) (j.val / M))
        + ∑ i, ∑ y, ∑ y', q (i, y) * q (i, y') *
            (logT b y y' + 200 * (1 + min ((y : ℝ) / b) ((y' : ℝ) / b)))
        + Kb * ∑ p, r p ^ 2 := by
  have hb0 : 0 < b := by omega
  have hb' : (0:ℝ) < b := by exact_mod_cast hb0
  obtain ⟨B, hB⟩ : ∃ B : ℝ, B = |1 + Real.log b| + (1 + |Real.log (2 * (1 / (b:ℝ)) / Real.pi)|) + 2 :=
    ⟨_, rfl⟩
  have hB0 : 0 < B := by rw [hB]; positivity
  obtain ⟨ε, hε⟩ : ∃ ε : ℝ, ε = 1 / (6 * b * (b * (1 + (b:ℝ) ^ 2))) := ⟨_, rfl⟩
  have hε0 : 0 < ε := by rw [hε]; positivity
  refine ⟨280 * b + 3 * b * (2 * (B ^ 2 / ε) + (1 + B ^ 2)), by positivity, ?_⟩
  intro M _ hM K a hK hk q r hq hneu
  obtain ⟨u, hu⟩ : ∃ u : ZMod M × Fin b → ℝ, u = fun p => q p + r p := ⟨_, rfl⟩
  obtain ⟨G, hG⟩ : ∃ G : ZMod M × Fin b → ZMod M × Fin b → ℝ, G = fun p p' =>
      (if p = p' then 1 + Real.log b else LamP M (((p.1).val + off p) - ((p'.1).val + off p')))
        - ringK M p.1 p'.1 := ⟨_, rfl⟩
  have hGB : ∀ p p' : ZMod M × Fin b, Near (p.1 - p'.1) → |G p p'| ≤ B := by
    intro p p' hn
    have a1 := ringK_near hM hn
    have a2 : |if p = p' then 1 + Real.log b else LamP M (((p.1).val + off p) - ((p'.1).val + off p'))| ≤
        |1 + Real.log b| + (1 + |Real.log (2 * (1 / (b:ℝ)) / Real.pi)|) := by
      split_ifs with e
      · exact le_add_of_nonneg_right (by positivity)
      · obtain ⟨z, hz⟩ := pos_near hM hn (off_mem p) (off_mem p')
        exact (LamP_near hM (by positivity) z (site_sep hb0 e z) hz).trans
          (le_add_of_nonneg_left (abs_nonneg _))
    rw [hB, hG]; exact (abs_sub _ _).trans (add_le_add a2 a1)
  -- the fine form without the constant
  have h1 := (abs_le.1 (split_near hM Prod.fst off (fun _ => 1 + Real.log b) u off_mem K a hK hk)).2
  have eF : ∑ p, ∑ p', (q p + r p) * (q p' + r p') * (siteK M b p p' + K (pos p / M) (pos p' / M)) =
      ∑ p, ∑ p', u p * u p' * ((if p = p' then 1 + Real.log b else
        LamP M (((p.1).val + off p) - ((p'.1).val + off p')))
          + K (((p.1).val + off p) / M) (((p'.1).val + off p') / M)) := by
    have z : ∑ p, ∑ p', u p * u p' * Real.log b = 0 := by
      simp only [← Finset.sum_mul, ← Finset.mul_sum]
      rw [hu]; simp only; rw [hneu]; ring
    rw [← sub_zero (∑ p, ∑ p', u p * u p' * _), ← z, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun p _ => ?_
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun p' _ => ?_
    rw [siteK_eq hb0, hu, pos_eq, pos_eq]; ring
  have eC : ∑ p : ZMod M × Fin b, ∑ p' : ZMod M × Fin b, u p * u p' *
      (ringK M p.1 p'.1 + K (p.1.val / M) (p'.1.val / M)) =
      ∑ i, ∑ j, (∑ y, (q (i, y) + r (i, y))) * (∑ y, (q (j, y) + r (j, y))) *
            (ringK M i j + K (i.val / M) (j.val / M)) := by
    rw [Fintype.sum_prod_type]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [Fintype.sum_prod_type]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.sum_mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun y _ => ?_
    rw [Finset.sum_mul]
    exact Finset.sum_congr rfl fun y' _ => by rw [hu]
  -- near pairs
  have eN : ∑ p : ZMod M × Fin b, ∑ p' : ZMod M × Fin b,
      (if Near (p.1 - p'.1) then u p * u p' * G p p' else 0) =
      ∑ p, ∑ p', (if Near (p.1 - p'.1) then q p * q p' * G p p' else 0)
      + (∑ p, ∑ p', (if Near (p.1 - p'.1) then q p * r p' * G p p' else 0)
      + (∑ p, ∑ p', (if Near (p.1 - p'.1) then r p * q p' * G p p' else 0)
      + ∑ p, ∑ p', (if Near (p.1 - p'.1) then r p * r p' * G p p' else 0))) := by
    simp only [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun p _ => Finset.sum_congr rfl fun p' _ => ?_
    rw [hu]; split_ifs <;> ring
  have n1 := near_qq hM hb0 q hq
  have n2 := (abs_le.1 (near_form Prod.fst b card_cell_fst G hGB q r hε0)).2
  have n3 := (abs_le.1 (near_form Prod.fst b card_cell_fst G hGB r q
    (show 0 < B ^ 2 / ε by positivity))).2
  have n4 := (abs_le.1 (near_form Prod.fst b card_cell_fst G hGB r r one_pos)).2
  rw [show B ^ 2 / (B ^ 2 / ε) = ε by field_simp] at n3
  have s1 := star_add (Prod.fst : ZMod M × Fin b → ZMod M) off q r fun k => (off_mem k).1
  have s2 := star_le_sq (Prod.fst : ZMod M × Fin b → ZMod M) b card_cell_fst off r off_mem
  have s3 := sum_sq_le_star hb0 q
  have s4 : 6 * b * (ε * ∑ p, q p ^ 2) ≤ star Prod.fst off q := by
    calc _ ≤ 6 * b * (ε * (b * (1 + (b:ℝ) ^ 2) * star Prod.fst off q)) := by gcongr
      _ = _ := by rw [hε]; field_simp
  have s0 : 0 ≤ star (Prod.fst : ZMod M × Fin b → ZMod M) off q := by
    rw [star_eq]; exact Finset.sum_nonneg fun i _ => noise_nonneg _ _ _ fun k _ => (off_mem k).1
  have eT : ∑ i, ∑ y, ∑ y', q (i, y) * q (i, y') *
            (logT b y y' + 200 * (1 + min ((y : ℝ) / b) ((y' : ℝ) / b))) =
      ∑ i, ∑ y, ∑ y', q (i, y) * q (i, y') * logT b y y' + 200 * star Prod.fst off q := by
    have : star Prod.fst off q = ∑ i, ∑ y, ∑ y' : Fin b,
        (1 + min (off (i, y)) (off (i, y'))) * (q (i, y) * q (i, y')) :=
      sum_same (M := M) (fun p p' => (1 + min (off p) (off p')) * (q p * q p'))
    rw [this]
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun y _ =>
      Finset.sum_congr rfl fun y' _ => ?_
    unfold off; ring
  rw [eF, ← eC, eT]
  have hG' : ∀ p p' : ZMod M × Fin b, (if p = p' then 1 + Real.log b else
      LamP M (((p.1).val + off p) - ((p'.1).val + off p'))) - ringK M p.1 p'.1 = G p p' := by
    intro p p'; rw [hG]
  simp only [hG'] at h1 n1
  rw [eN] at h1
  have huS : star Prod.fst off u = star Prod.fst off (fun p => q p + r p) := by rw [hu]
  rw [huS] at h1
  nlinarith [h1, n1, n2, n3, n4, s1, s2, s4, s0]

end Schmid.Kernel
