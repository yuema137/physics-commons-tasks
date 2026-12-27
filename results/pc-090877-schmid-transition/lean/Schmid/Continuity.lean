import Schmid.SmoothMaps

/-!
# (5.1), uniformly in `N`, with the sup norm of the density

The paper has the `L²` norm of `w - w'` on the right; here it is the sup norm (`D` below).
-/

namespace Schmid.Scale

open Finset Schmid.Kernel Filter Topology

/-- The ring kernel without its constant. -/
noncomputable def ringP (N : ℕ) (i j : ZMod N) : ℝ := ringK N i j + Real.log (N / Real.pi)

lemma ringP_off {N : ℕ} [NeZero N] {i j : ZMod N} (h : i ≠ j) {r : ℕ} (hr : 0 < r) (hrN : r < N)
    (e : |(i.val : ℝ) - j.val| = r) :
    0 ≤ ringP N i j ∧ ringP N i j ≤ Real.log (N / r) + Real.log (N / (N - r : ℕ)) := by
  have hN := P_pos N
  have r0 : (0:ℝ) < r := by exact_mod_cast hr
  have c : ((N - r : ℕ) : ℝ) = N - r := by rw [Nat.cast_sub hrN.le]
  have q0 : (0:ℝ) < N - r := by rw [← c]; exact_mod_cast (by omega : 0 < N - r)
  have hsin : |Real.sin (Real.pi * ((i.val : ℝ) - j.val) / N)| = Real.sin (Real.pi * r / N) := by
    have hp : 0 ≤ Real.sin (Real.pi * r / N) := by
      refine Real.sin_nonneg_of_nonneg_of_le_pi (by positivity) ?_
      rw [div_le_iff₀ hN]; exact mul_le_mul_of_nonneg_left (by linarith) Real.pi_pos.le
    rcases abs_cases ((i.val : ℝ) - j.val) with ⟨h1, _⟩ | ⟨h1, _⟩
    · rw [h1] at e; rw [e, abs_of_nonneg hp]
    · rw [h1] at e
      rw [show Real.pi * ((i.val : ℝ) - j.val) / N = -(Real.pi * r / N) by rw [← e]; ring, Real.sin_neg,
        abs_neg, abs_of_nonneg hp]
  -- sin(πr/N) ≥ r(N-r)/N²
  have low : (r:ℝ) / N * ((N - r) / N) ≤ Real.sin (Real.pi * r / N) := by
    have x1 : (r:ℝ) / N ≤ 1 := (div_le_one hN).2 (by linarith)
    have x2 : ((N:ℝ) - r) / N ≤ 1 := (div_le_one hN).2 (by linarith)
    rcases le_total ((r:ℝ) / N) (1 / 2) with hh | hh
    · have := Real.mul_le_sin (x := Real.pi * r / N) (by positivity) (by
        rw [mul_div_assoc]; have := mul_le_mul_of_nonneg_left hh Real.pi_pos.le; linarith)
      have e1 : 2 / Real.pi * (Real.pi * r / N) = 2 * (r / N) := by field_simp
      rw [e1] at this
      have p : 0 ≤ (r:ℝ) / N := by positivity
      nlinarith
    · have e0 : ((N:ℝ) - r) / N = 1 - r / N := by field_simp
      have := Real.mul_le_sin (x := Real.pi * ((N - r) / N)) (by positivity) (by
        have := mul_le_mul_of_nonneg_left (show ((N:ℝ) - r) / N ≤ 1 / 2 by rw [e0]; linarith) Real.pi_pos.le
        linarith)
      have e1 : 2 / Real.pi * (Real.pi * ((N - r) / N)) = 2 * ((N - r) / N) := by field_simp
      have e2 : Real.sin (Real.pi * ((N - r) / N)) = Real.sin (Real.pi * r / N) := by
        rw [← Real.sin_pi_sub (Real.pi * r / N)]; congr 1; field_simp
      rw [e1, e2] at this
      have p : 0 ≤ ((N:ℝ) - r) / N := by positivity
      nlinarith
  have s0 : 0 < Real.sin (Real.pi * r / N) := lt_of_lt_of_le (by positivity) low
  have val : ringP N i j = -Real.log (Real.sin (Real.pi * r / N)) := by
    have hne : Real.sin (Real.pi * ((i.val : ℝ) - j.val) / N) ≠ 0 := fun h0 => by
      rw [h0, abs_zero] at hsin; linarith
    rw [ringP, ringK, ite_eq_right h, LamP, Real.log_mul (by positivity) hne, ← Real.log_abs (Real.sin _), hsin]
    ring
  rw [val]
  constructor
  · have := Real.log_nonpos s0.le (Real.sin_le_one _); linarith
  · have h1 := Real.log_le_log (by positivity) low
    rw [Real.log_mul (by positivity) (by positivity), Real.log_div r0.ne' hN.ne', Real.log_div q0.ne' hN.ne'] at h1
    rw [c, Real.log_div hN.ne' r0.ne', Real.log_div hN.ne' q0.ne']; linarith

lemma ringP_row (N : ℕ) [NeZero N] (hN4 : 4 ≤ N) (i : ZMod N) :
    (∀ j, 0 ≤ ringP N i j) ∧ ∑ j, ringP N i j ≤ 9 * N := by
  have hN := P_pos N
  have hN4' : (4:ℝ) ≤ N := by exact_mod_cast hN4
  have hpi := Real.pi_gt_three
  have hpi4 := Real.pi_le_four
  have d0 : ringP N i i = 1 + Real.log (N / Real.pi) := by rw [ringP, ringK, ite_eq_left rfl]
  have d1 : 0 ≤ Real.log (N / Real.pi) := Real.log_nonneg (by rw [le_div_iff₀ Real.pi_pos]; linarith)
  have d2 : Real.log (N / Real.pi) ≤ N := by
    refine (Real.log_le_sub_one_of_pos (by positivity)).trans ?_
    have : (N:ℝ) / Real.pi ≤ N := div_le_self hN.le (by linarith)
    linarith
  have dist : ∀ j : ZMod N, j ≠ i → ∃ r : ℕ, 0 < r ∧ r < N ∧ |(i.val : ℝ) - j.val| = r ∧
      (r = i.val - j.val ∧ j.val < i.val ∨ r = j.val - i.val ∧ i.val < j.val) := fun j hj => by
    have a1 := ZMod.val_lt i; have a2 := ZMod.val_lt j
    have hv : i.val ≠ j.val := fun h => hj (ZMod.val_injective N h).symm
    rcases lt_or_gt_of_ne hv with h | h
    · refine ⟨j.val - i.val, by omega, by omega, ?_, Or.inr ⟨rfl, h⟩⟩
      have : (i.val : ℝ) < j.val := by exact_mod_cast h
      rw [Nat.cast_sub h.le, abs_of_neg (by linarith)]; ring
    · refine ⟨i.val - j.val, by omega, by omega, ?_, Or.inl ⟨rfl, h⟩⟩
      have : (j.val : ℝ) < i.val := by exact_mod_cast h
      rw [Nat.cast_sub h.le, abs_of_pos (by linarith)]
  have nn : ∀ j, 0 ≤ ringP N i j := fun j => by
    by_cases hj : j = i
    · subst hj; rw [d0]; linarith
    · obtain ⟨r, r1, r2, r3, _⟩ := dist j hj; exact (ringP_off (Ne.symm hj) r1 r2 r3).1
  refine ⟨nn, ?_⟩
  -- the four half rows, as sums of `log (N/(n+1))` over injective images
  have half : ∀ (s : Finset (ZMod N)) (q : ZMod N → ℕ), (∀ y ∈ s, q y < N) →
      (∀ y ∈ s, ∀ y' ∈ s, q y = q y' → y = y') → ∑ y ∈ s, Real.log (N / ((q y : ℝ) + 1)) ≤ N := by
    intro s q hq hi
    refine le_trans ?_ (sum_log_le N (NeZero.pos N))
    rw [← Finset.sum_image (f := fun j : ℕ => Real.log (N / ((j:ℝ) + 1))) (s := s) (g := q) hi]
    refine Finset.sum_le_sum_of_subset_of_nonneg ?_ ?_
    · intro j hj; obtain ⟨y, hy, rfl⟩ := mem_image.1 hj; exact mem_range.2 (hq y hy)
    · intro j hj _
      apply Real.log_nonneg
      have : (j:ℝ) + 1 ≤ N := by exact_mod_cast mem_range.1 hj
      rw [le_div_iff₀ (by positivity)]; linarith
  have vi : ∀ y y' : ZMod N, y.val = y'.val → y = y' := fun y y' h => ZMod.val_injective N h
  have ai := ZMod.val_lt i
  have A1 := half (univ.filter fun j => j.val < i.val) (fun j => i.val - j.val - 1) (fun y _ => by omega)
    (fun y hy y' hy' h => vi _ _ (by simp only [mem_filter, mem_univ, true_and] at hy hy'; omega))
  have A2 := half (univ.filter fun j => j.val < i.val) (fun j => N - (i.val - j.val) - 1) (fun y _ => by omega)
    (fun y hy y' hy' h => vi _ _ (by simp only [mem_filter, mem_univ, true_and] at hy hy'; omega))
  have A3 := half (univ.filter fun j => i.val < j.val) (fun j => j.val - i.val - 1)
    (fun y _ => by have := ZMod.val_lt y; omega)
    (fun y hy y' hy' h => vi _ _ (by simp only [mem_filter, mem_univ, true_and] at hy hy'; omega))
  have A4 := half (univ.filter fun j => i.val < j.val) (fun j => N - (j.val - i.val) - 1) (fun y _ => by omega)
    (fun y hy y' hy' h => vi _ _ (by
      have := ZMod.val_lt y; have := ZMod.val_lt y'
      simp only [mem_filter, mem_univ, true_and] at hy hy'; omega))
  have split : ∑ j, ringP N i j = ringP N i i + (∑ j ∈ univ.filter (fun j : ZMod N => j.val < i.val), ringP N i j +
      ∑ j ∈ univ.filter (fun j : ZMod N => i.val < j.val), ringP N i j) := by
    rw [← Finset.add_sum_erase univ _ (mem_univ i)]
    congr 1
    rw [← Finset.sum_union (Finset.disjoint_filter.2 fun _ _ h h' => by omega)]
    refine Finset.sum_congr ?_ fun _ _ => rfl
    ext j
    simp only [mem_erase, mem_univ, and_true, mem_union, mem_filter, true_and]
    constructor
    · intro h; have : j.val ≠ i.val := fun h' => h (vi _ _ h'); omega
    · rintro h rfl; omega
  have c1 : ∀ n : ℕ, 0 < n → (n:ℝ) = ((n - 1 : ℕ) : ℝ) + 1 := fun n hn => by
    rw [Nat.cast_sub hn]; push_cast; ring
  have B1 : ∑ j ∈ univ.filter (fun j : ZMod N => j.val < i.val), ringP N i j ≤ N + N := by
    refine le_trans (Finset.sum_le_sum fun j hj => ?_) ((Finset.sum_add_distrib).le.trans (add_le_add A1 A2))
    simp only [mem_filter, mem_univ, true_and] at hj
    obtain ⟨r, r1, r2, r3, r4⟩ := dist j fun h => by rw [h] at hj; omega
    have hr : r = i.val - j.val := by omega
    have h := (ringP_off (fun h => by rw [h] at hj; omega) r1 r2 r3).2
    rw [c1 r r1, c1 (N - r) (by omega)] at h
    rw [hr] at h; exact h
  have B2 : ∑ j ∈ univ.filter (fun j : ZMod N => i.val < j.val), ringP N i j ≤ N + N := by
    refine le_trans (Finset.sum_le_sum fun j hj => ?_) ((Finset.sum_add_distrib).le.trans (add_le_add A3 A4))
    simp only [mem_filter, mem_univ, true_and] at hj
    obtain ⟨r, r1, r2, r3, r4⟩ := dist j fun h => by rw [h] at hj; omega
    have hr : r = j.val - i.val := by omega
    have h := (ringP_off (fun h => by rw [h] at hj; omega) r1 r2 r3).2
    rw [c1 r r1, c1 (N - r) (by omega)] at h
    rw [hr] at h; exact h
  rw [split, d0]; linarith

/-- The free variance of a neutral test with density at most `D`, uniformly in `N`. -/
theorem free_var_le (N : ℕ) [NeZero N] (hN4 : 4 ≤ N) {d : ℝ} (hd : 0 ≤ d) {K : ℝ → ℝ → ℝ} {aK : ℤ × ℤ → ℂ}
    (hK : IsSmooth K aK) (hk : kNorm aK ≤ 1 / 48) {F : ℝ → ℝ} {D : ℝ} (hF : IsTest F D 0) :
    ringB N d K (mass N F) (mass N F) ≤ 20 * d * D ^ 2 := by
  have hN := P_pos N
  have D0 := hF.nonneg
  have s0 : ∑ i, mass N F i = 0 := by rw [mass_sum]; have := hF.2 0; rw [zero_add] at this; linarith
  have hm : ∀ i, |mass N F i| ≤ D / N := fun i => by
    refine (hF.1 _ _).trans (le_of_eq ?_)
    rw [show ((i.val : ℝ) + 1) / N - (i.val : ℝ) / N = 1 / N by ring, abs_of_pos (by positivity)]; ring
  rw [ringB_form, cov_shift s0 (A' := fun i j => ringP N i j + K (i.val / N) (j.val / N))
    (fun _ => -Real.log (N / Real.pi) / 2) fun i j => by unfold ringP; ring]
  have h1 : ∑ i, ∑ j, mass N F i * mass N F j * (ringP N i j + K (i.val / N) (j.val / N)) ≤
      ∑ _i : ZMod N, (D / N) ^ 2 * (9 * N + N) := by
    refine Finset.sum_le_sum fun i _ => ?_
    obtain ⟨p0, p1⟩ := ringP_row N hN4 i
    have h2 : ∑ j, mass N F i * mass N F j * (ringP N i j + K (i.val / N) (j.val / N)) ≤
        ∑ j, (D / N) ^ 2 * (ringP N i j + 1) := by
      refine Finset.sum_le_sum fun j _ => (le_abs_self _).trans ?_
      rw [abs_mul, abs_mul, pow_two]
      refine mul_le_mul (mul_le_mul (hm i) (hm j) (abs_nonneg _) (by positivity)) ((abs_add_le _ _).trans ?_)
        (abs_nonneg _) (by positivity)
      have := smooth_bound hK ((i.val : ℝ) / N) ((j.val : ℝ) / N)
      rw [abs_of_nonneg (p0 j)]; linarith
    refine h2.trans ?_
    rw [← Finset.mul_sum, Finset.sum_add_distrib]
    refine mul_le_mul_of_nonneg_left ?_ (sq_nonneg _)
    rw [Finset.sum_const, card_univ, ZMod.card, nsmul_eq_mul, mul_one]; linarith
  rw [Finset.sum_const, card_univ, ZMod.card, nsmul_eq_mul] at h1
  have e : (N:ℝ) * ((D / N) ^ 2 * (9 * N + N)) = 10 * D ^ 2 := by field_simp; ring
  rw [e] at h1
  have := mul_le_mul_of_nonneg_left h1 (by linarith : 0 ≤ 2 * d)
  linarith

/-- **(5.1)**, uniformly in `N`: `F`, `F'` have the same charge and densities at distance at most `D`. -/
theorem avg_continuity (N : ℕ) [NeZero N] (hN4 : 4 ≤ N) {d : ℝ} (hd : 0 ≤ d) {K : ℝ → ℝ → ℝ} {aK : ℤ × ℤ → ℂ}
    (hK : IsSmooth K aK) (hk : kNorm aK ≤ 1 / 48) {a : ℝ} (ha : 0 < a) {F F' : ℝ → ℝ} {D : ℝ}
    (hF : IsTest (fun x => F x - F' x) D 0) :
    (ringAvg N d K a (mass N F) - ringAvg N d K a (mass N F')) ^ 2 ≤ 20 * d * D ^ 2 := by
  have e : mass N F - mass N F' = mass N fun x => F x - F' x := by
    funext i; simp only [Pi.sub_apply, mass]; ring
  have s : ∑ i, mass N F i = ∑ i, mass N F' i := by
    rw [mass_sum, mass_sum]; have := hF.2 0; beta_reduce at this; rw [zero_add] at this; linarith
  refine (ringAvg_lip hd hK hk ha s).trans ?_
  rw [e]; exact free_var_le N hN4 hd hK hk hF

/-- (5.1) for the limits. -/
theorem limit_continuity {d : ℝ} (hd : 0 ≤ d) {K : ℝ → ℝ → ℝ} {aK : ℤ × ℤ → ℂ} (hK : IsSmooth K aK)
    (hk : kNorm aK ≤ 1 / 48) {a : ℝ} (ha : 0 < a) {F F' : ℝ → ℝ} {D : ℝ}
    (hF : IsTest (fun x => F x - F' x) D 0) {Ψ Ψ' : ℝ}
    (h : Tendsto (fun n : ℕ => ringAvg (n + 1) d K a (mass (n + 1) F)) atTop (𝓝 Ψ))
    (h' : Tendsto (fun n : ℕ => ringAvg (n + 1) d K a (mass (n + 1) F')) atTop (𝓝 Ψ')) :
    (Ψ - Ψ') ^ 2 ≤ 20 * d * D ^ 2 :=
  le_of_tendsto ((h.sub h').pow 2) (by
    filter_upwards [eventually_ge_atTop 3] with n hn
    exact avg_continuity (n + 1) (by omega) hd hK hk ha hF)

end Schmid.Scale
