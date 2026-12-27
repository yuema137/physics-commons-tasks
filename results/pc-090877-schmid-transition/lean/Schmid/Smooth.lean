import Schmid.FarCells
import Schmid.LogKernel
import Mathlib.Analysis.Complex.Trigonometric

/-!
# Smooth kernels (R5): the estimate (3.3) and domination by the ring kernel
-/

namespace Schmid.Kernel

open Finset

lemma one_le_kw (p : ℤ × ℤ) : 1 ≤ kw p := by
  unfold kw
  have h1 : (1:ℝ) ≤ (1 + |(p.1 : ℝ)|) ^ 4 := one_le_pow₀ (by linarith [abs_nonneg (p.1 : ℝ)])
  have h2 : (1:ℝ) ≤ (1 + |(p.2 : ℝ)|) ^ 4 := one_le_pow₀ (by linarith [abs_nonneg (p.2 : ℝ)])
  nlinarith

lemma kw_ge (p : ℤ × ℤ) : (1 + |(p.1 : ℝ)|) * (1 + |(p.2 : ℝ)|) ≤ kw p := by
  unfold kw
  have h1 : 1 + |(p.1 : ℝ)| ≤ (1 + |(p.1 : ℝ)|) ^ 4 :=
    le_self_pow₀ (by linarith [abs_nonneg (p.1 : ℝ)]) (by norm_num)
  have h2 : 1 + |(p.2 : ℝ)| ≤ (1 + |(p.2 : ℝ)|) ^ 4 :=
    le_self_pow₀ (by linarith [abs_nonneg (p.2 : ℝ)]) (by norm_num)
  exact mul_le_mul h1 h2 (by positivity) (by positivity)

lemma kNorm_nonneg (a : ℤ × ℤ → ℂ) : 0 ≤ kNorm a :=
  tsum_nonneg fun p => mul_nonneg (norm_nonneg _) (by linarith [one_le_kw p])

lemma summable_of_kw {a φ : ℤ × ℤ → ℂ} (ha : Summable fun p => ‖a p‖ * kw p) {C : ℝ}
    (h : ∀ p, ‖φ p‖ ≤ C * kw p) : Summable fun p => a p * φ p := by
  refine Summable.of_norm_bounded (g := fun p => C * (‖a p‖ * kw p)) (ha.mul_left C) fun p => ?_
  rw [norm_mul]
  calc _ ≤ ‖a p‖ * (C * kw p) := mul_le_mul_of_nonneg_left (h p) (norm_nonneg _)
    _ = _ := by ring

lemma tsum_kw_le {a φ : ℤ × ℤ → ℂ} (ha : Summable fun p => ‖a p‖ * kw p) {C : ℝ}
    (h : ∀ p, ‖φ p‖ ≤ C * kw p) : ‖∑' p, a p * φ p‖ ≤ C * kNorm a := by
  unfold kNorm
  rw [← tsum_mul_left]
  refine tsum_of_norm_bounded (ha.mul_left C).hasSum fun p => ?_
  rw [norm_mul]
  calc _ ≤ ‖a p‖ * (C * kw p) := mul_le_mul_of_nonneg_left (h p) (norm_nonneg _)
    _ = _ := by ring

/-- `e^{2πi m x}`. -/
noncomputable def e1 (m : ℤ) (x : ℝ) : ℂ := Complex.exp (((2 * Real.pi * (m * x) : ℝ) : ℂ) * Complex.I)

lemma ch_eq (p : ℤ × ℤ) (x y : ℝ) : ch p x y = e1 p.1 x * e1 p.2 y := by
  rw [ch, e1, e1, ← Complex.exp_add]; congr 1; push_cast; ring

lemma norm_e1 (m : ℤ) (x : ℝ) : ‖e1 m x‖ = 1 := Complex.norm_exp_ofReal_mul_I _

lemma e1_sub (m : ℤ) (x y : ℝ) : ‖e1 m x - e1 m y‖ ≤ 2 * Real.pi * |(m:ℝ)| * |x - y| := by
  have h : e1 m x - e1 m y = e1 m y * (Complex.exp (Complex.I * ((2 * Real.pi * (m * (x - y)) : ℝ) : ℂ)) - 1) := by
    rw [mul_sub, mul_one, e1, e1, ← Complex.exp_add]; congr 2; push_cast; ring
  rw [h, norm_mul, norm_e1, one_mul]
  refine (Real.norm_exp_I_mul_ofReal_sub_one_le).trans ?_
  rw [Real.norm_eq_abs, abs_mul, abs_mul, abs_mul, abs_of_pos Real.pi_pos]
  simp [mul_assoc]

lemma norm_ch (p : ℤ × ℤ) (x y : ℝ) : ‖ch p x y‖ = 1 := by
  rw [ch_eq, norm_mul, norm_e1, norm_e1, one_mul]

section bounds
variable {K : ℝ → ℝ → ℝ} {a : ℤ × ℤ → ℂ}

lemma summable_ch (hK : IsSmooth K a) (x y : ℝ) : Summable fun p => a p * ch p x y :=
  summable_of_kw hK.1 (C := 1) fun p => by rw [norm_ch, one_mul]; exact one_le_kw p

lemma smooth_abs (hK : IsSmooth K a) (x y : ℝ) : |K x y| ≤ kNorm a := by
  rw [hK.2]
  refine (Complex.abs_re_le_norm _).trans ?_
  have := tsum_kw_le hK.1 (φ := fun p => ch p x y) (C := 1)
    fun p => by rw [norm_ch, one_mul]; exact one_le_kw p
  rwa [one_mul] at this

lemma smooth_lip1 (hK : IsSmooth K a) (x x' y : ℝ) :
    |K x y - K x' y| ≤ 2 * Real.pi * |x - x'| * kNorm a := by
  rw [hK.2, hK.2, ← Complex.sub_re, ← (summable_ch hK x y).tsum_sub (summable_ch hK x' y)]
  refine (Complex.abs_re_le_norm _).trans ?_
  simp only [← mul_sub]
  refine tsum_kw_le hK.1 fun p => ?_
  rw [ch_eq, ch_eq, ← sub_mul, norm_mul, norm_e1, mul_one]
  refine (e1_sub _ _ _).trans ?_
  have h1 := kw_ge p
  have h2 : |(p.1:ℝ)| ≤ kw p := by nlinarith [abs_nonneg (p.1:ℝ), abs_nonneg (p.2:ℝ)]
  calc _ = 2 * Real.pi * |x - x'| * |(p.1:ℝ)| := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left h2 (by have := Real.pi_pos; positivity)

lemma smooth_lip2 (hK : IsSmooth K a) (x y y' : ℝ) :
    |K x y - K x y'| ≤ 2 * Real.pi * |y - y'| * kNorm a := by
  rw [hK.2, hK.2, ← Complex.sub_re, ← (summable_ch hK x y).tsum_sub (summable_ch hK x y')]
  refine (Complex.abs_re_le_norm _).trans ?_
  simp only [← mul_sub]
  refine tsum_kw_le hK.1 fun p => ?_
  rw [ch_eq, ch_eq, ← mul_sub, norm_mul, norm_e1, one_mul]
  refine (e1_sub _ _ _).trans ?_
  have h1 := kw_ge p
  have h2 : |(p.2:ℝ)| ≤ kw p := by nlinarith [abs_nonneg (p.1:ℝ), abs_nonneg (p.2:ℝ)]
  calc _ = 2 * Real.pi * |y - y'| * |(p.2:ℝ)| := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left h2 (by have := Real.pi_pos; positivity)

lemma smooth_mixed (hK : IsSmooth K a) (x y z w : ℝ) :
    |(K x z - K y z) - (K x w - K y w)| ≤ 4 * Real.pi ^ 2 * |x - y| * |z - w| * kNorm a := by
  have s1 := (summable_ch hK x z).sub (summable_ch hK y z)
  have s2 := (summable_ch hK x w).sub (summable_ch hK y w)
  rw [hK.2, hK.2, hK.2, hK.2, ← Complex.sub_re, ← Complex.sub_re, ← Complex.sub_re,
    ← (summable_ch hK x z).tsum_sub (summable_ch hK y z),
    ← (summable_ch hK x w).tsum_sub (summable_ch hK y w), ← s1.tsum_sub s2]
  refine (Complex.abs_re_le_norm _).trans ?_
  simp only [← mul_sub]
  refine tsum_kw_le hK.1 fun p => ?_
  rw [show ch p x z - ch p y z - (ch p x w - ch p y w) =
    (e1 p.1 x - e1 p.1 y) * (e1 p.2 z - e1 p.2 w) by simp only [ch_eq]; ring, norm_mul]
  have hpi := Real.pi_pos
  have h1 := kw_ge p
  have h2 : |(p.1:ℝ)| * |(p.2:ℝ)| ≤ kw p := by nlinarith [abs_nonneg (p.1:ℝ), abs_nonneg (p.2:ℝ)]
  calc _ ≤ (2 * Real.pi * |(p.1:ℝ)| * |x - y|) * (2 * Real.pi * |(p.2:ℝ)| * |z - w|) :=
        mul_le_mul (e1_sub _ _ _) (e1_sub _ _ _) (norm_nonneg _) (by positivity)
    _ = 4 * Real.pi ^ 2 * |x - y| * |z - w| * (|(p.1:ℝ)| * |(p.2:ℝ)|) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left h2 (by positivity)

end bounds

/-- One pair of cells, positions `x₀ + s/M` and `y₀ + s'/M`. -/
lemma smooth_pair {ι : Type*} [DecidableEq ι] {K : ℝ → ℝ → ℝ} {a : ℤ × ℤ → ℂ} (hK : IsSmooth K a)
    {M : ℝ} (hM' : 4 ≤ M) (S S' : Finset ι) (s u : ι → ℝ) (hs : ∀ k, 0 ≤ s k ∧ s k ≤ 1) (i j : ℝ) :
    |∑ k ∈ S, ∑ l ∈ S', u k * u l * (K ((i + s k) / M) ((j + s l) / M) - K (i / M) (j / M))| ≤
      Real.pi ^ 2 * kNorm a / M * (noise S s u + noise S' s u) := by
  have hM0 : (0:ℝ) < M := by linarith
  have hk := kNorm_nonneg a
  have hpi := Real.pi_pos
  have hpi3 := Real.pi_gt_three
  obtain ⟨A, hA⟩ : ∃ A : ℝ, A = Real.pi ^ 2 * kNorm a / M := ⟨_, rfl⟩
  have hA0 : 0 ≤ A := by rw [hA]; positivity
  have g1 : ∀ t : ℝ, 0 ≤ t → 2 * Real.pi * (t / M) * kNorm a ≤ A * t := by
    intro t ht
    rw [hA, show 2 * Real.pi * (t / M) * kNorm a = (2 * Real.pi) * (kNorm a / M * t) by ring,
      show Real.pi ^ 2 * kNorm a / M * t = Real.pi ^ 2 * (kNorm a / M * t) by ring]
    exact mul_le_mul_of_nonneg_right (by nlinarith) (by positivity)
  have hdiv : ∀ i x y : ℝ, |(i + x) / M - (i + y) / M| = |x - y| / M := by
    intro i x y
    rw [← sub_div, abs_div, abs_of_pos hM0]; congr 2; ring
  rw [← hA]
  obtain ⟨R, hR⟩ : ∃ R : ℝ → ℝ → ℝ, ∀ x z, R x z = K ((i + x) / M) ((j + z) / M) - K (i / M) (j / M) :=
    ⟨_, fun _ _ => rfl⟩
  simp only [← hR]
  refine abel_two S S' s u s u R (a := 0) (a' := 1) hA0 le_rfl zero_le_one
    (by norm_num) (fun k _ => hs k) (fun k _ => hs k) (by simpa [hR] using hA0) ?_ ?_ ?_
  · intro x y _ _ _ _
    have := smooth_lip1 hK ((i + x) / M) ((i + y) / M) ((j + 0) / M)
    rw [hdiv] at this
    rw [hR, hR, sub_sub_sub_cancel_right]
    exact this.trans (g1 _ (abs_nonneg _))
  · intro x y _ _ _ _
    have := smooth_lip2 hK ((i + 0) / M) ((j + x) / M) ((j + y) / M)
    rw [hdiv] at this
    rw [hR, hR, sub_sub_sub_cancel_right]
    exact this.trans (g1 _ (abs_nonneg _))
  · intro x y z w _ _ _ _ _ _ _ _
    have := smooth_mixed hK ((i + x) / M) ((i + y) / M) ((j + z) / M) ((j + w) / M)
    rw [hdiv, hdiv] at this
    rw [hR, hR, hR, hR, sub_sub_sub_cancel_right, sub_sub_sub_cancel_right]
    refine this.trans ?_
    rw [hA, show 4 * Real.pi ^ 2 * (|x - y| / M) * (|z - w| / M) * kNorm a =
      (4 / M) * (Real.pi ^ 2 * kNorm a / M * |x - y| * |z - w|) by field_simp]
    refine mul_le_of_le_one_left (by positivity) ?_
    rw [div_le_one hM0]; exact hM'

/-- **(3.3).** -/
theorem smooth_cell_bound' (M : ℕ) [NeZero M] (hM : 4 ≤ M) {ι : Type*} [Fintype ι]
    (c : ι → ZMod M) (s u : ι → ℝ) (hs : ∀ k, 0 ≤ s k ∧ s k ≤ 1)
    (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ) (hK : IsSmooth K a) :
    |∑ k, ∑ l, u k * u l * (K (((c k).val + s k) / M) (((c l).val + s l) / M)
        - K ((c k).val / M) ((c l).val / M))| ≤ 20 * kNorm a * star c s u := by
  classical
  have hM' : (4:ℝ) ≤ M := by exact_mod_cast hM
  have hM0 : (0:ℝ) < M := by linarith
  have hk := kNorm_nonneg a
  have hpi := Real.pi_pos
  have hpi4 := Real.pi_lt_d2
  obtain ⟨A, hA⟩ : ∃ A : ℝ, A = Real.pi ^ 2 * kNorm a / M := ⟨_, rfl⟩
  have pair : ∀ i j : ZMod M, |∑ k ∈ cell c i, ∑ l ∈ cell c j, u k * u l *
      (K (((c k).val + s k) / M) (((c l).val + s l) / M) - K ((c k).val / M) ((c l).val / M))| ≤
      A * (noise (cell c i) s u + noise (cell c j) s u) := by
    intro i j
    have h := smooth_pair hK hM' (cell c i) (cell c j) s u hs i.val j.val
    rw [← hA] at h
    refine le_of_eq_of_le (congrArg _ ?_) h
    refine Finset.sum_congr rfl fun k hk => Finset.sum_congr rfl fun l hl => ?_
    rw [mem_cell] at hk hl; rw [hk, hl]
  rw [sum_cells c, star_eq]
  calc _ ≤ ∑ i, ∑ j, A * (noise (cell c i) s u + noise (cell c j) s u) :=
        (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun i _ =>
          (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun j _ => pair i j))
    _ = 2 * (∑ _r : ZMod M, A) * ∑ i, noise (cell c i) s u := schur_cells M (fun _ => A) _
    _ = 2 * Real.pi ^ 2 * (kNorm a * ∑ i, noise (cell c i) s u) := by
        rw [Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul, hA]; field_simp
    _ ≤ 20 * (kNorm a * ∑ i, noise (cell c i) s u) := by
        refine mul_le_mul_of_nonneg_right (by nlinarith) (mul_nonneg hk ?_)
        exact Finset.sum_nonneg fun i _ => noise_nonneg _ _ _ fun k _ => (hs k).1
    _ = _ := by ring

/-! ### Fourier representation of the ring kernel -/

lemma ringK_eq (M : ℕ) [NeZero M] (i j : ZMod M) : ringK M i j = ringC M (i - j).val := by
  unfold ringK ringC
  by_cases h : i = j
  · simp [h]
  · have h1 : (i - j).val ≠ 0 := by rw [Ne, ZMod.val_eq_zero]; exact sub_ne_zero.2 h
    rw [ite_eq_right h, ite_eq_right h1]
    have := LamP_cells M i j 0
    rw [add_zero, add_zero] at this
    rw [← this, LamP]

lemma ringC_symm {M r : ℕ} (hr : 0 < r) (hrM : r < M) : ringC M (M - r) = ringC M r := by
  have hM : (0:ℝ) < M := by exact_mod_cast (by omega : 0 < M)
  unfold ringC
  rw [ite_eq_right (by omega), ite_eq_right (by omega), Nat.cast_sub hrM.le,
    show Real.pi * ((M:ℝ) - r) / M = Real.pi - Real.pi * r / M by field_simp, Real.sin_pi_sub]

lemma ringChat_cc (M n : ℕ) : ringChat M n = ∑ r ∈ range M, ringC M r * cc M (r * n) := by
  unfold ringChat
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [cc_eq]; congr 2; push_cast; ring

lemma ringC_inv {M : ℕ} (hM : 0 < M) {r : ℕ} (hr : r < M) :
    ∑ n ∈ range M, ringChat M n * cc M (n * r) = M * ringC M r := by
  have e1 : ∑ n ∈ range M, ringChat M n * cc M (n * r) =
      ∑ r' ∈ range M, ringC M r' * (((if (M:ℤ) ∣ (r' + r : ℤ) then (M:ℝ) else 0)
        + (if (M:ℤ) ∣ (r' - r : ℤ) then (M:ℝ) else 0)) / 2) := by
    simp only [ringChat_cc, Finset.sum_mul]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun r' _ => ?_
    rw [← sum_cc hM, ← sum_cc hM, ← Finset.sum_add_distrib, Finset.sum_div, Finset.mul_sum]
    refine Finset.sum_congr rfl fun n _ => ?_
    rw [mul_assoc, cc_mul]; congr 3
    · congr 1; ring
    · congr 1; ring
  have e2 : ∑ r' ∈ range M, ringC M r' * (if (M:ℤ) ∣ (r' - r : ℤ) then (M:ℝ) else 0) = ringC M r * M := by
    rw [Finset.sum_eq_single r]
    · simp
    · intro b hb hbr
      have hb := Finset.mem_range.1 hb
      rw [ite_eq_right, mul_zero]
      rintro ⟨k, hk⟩
      rcases lt_trichotomy k 0 with h | h | h
      · nlinarith [mul_le_mul_of_nonneg_left (by omega : k ≤ -1) (by omega : (0:ℤ) ≤ M)]
      · subst h; omega
      · nlinarith [mul_le_mul_of_nonneg_left (by omega : 1 ≤ k) (by omega : (0:ℤ) ≤ M)]
    · intro h; exact absurd (Finset.mem_range.2 hr) h
  have e3 : ∑ r' ∈ range M, ringC M r' * (if (M:ℤ) ∣ (r' + r : ℤ) then (M:ℝ) else 0) = ringC M r * M := by
    rcases Nat.eq_zero_or_pos r with h0 | h0
    · subst h0; simpa using e2
    · rw [Finset.sum_eq_single (M - r)]
      · rw [ringC_symm h0 hr, ite_eq_left]
        push_cast [Nat.cast_sub hr.le]; simp
      · intro b hb hbr
        have hb := Finset.mem_range.1 hb
        rw [ite_eq_right, mul_zero]
        rintro ⟨k, hk⟩
        rcases lt_trichotomy k 1 with h | h | h
        · nlinarith [mul_le_mul_of_nonneg_left (by omega : k ≤ 0) (by omega : (0:ℤ) ≤ M)]
        · subst h; omega
        · nlinarith [mul_le_mul_of_nonneg_left (by omega : 2 ≤ k) (by omega : (0:ℤ) ≤ M)]
      · intro h; exact absurd (Finset.mem_range.2 (by omega)) h
  rw [e1]
  have : ∀ r' ∈ range M, ringC M r' * (((if (M:ℤ) ∣ (r' + r : ℤ) then (M:ℝ) else 0)
        + (if (M:ℤ) ∣ (r' - r : ℤ) then (M:ℝ) else 0)) / 2) =
      (ringC M r' * (if (M:ℤ) ∣ (r' + r : ℤ) then (M:ℝ) else 0)
        + ringC M r' * (if (M:ℤ) ∣ (r' - r : ℤ) then (M:ℝ) else 0)) / 2 := fun r' _ => by ring
  rw [Finset.sum_congr rfl this, ← Finset.sum_div, Finset.sum_add_distrib, e2, e3]; ring

/-- `|U_m|²`, `U_m = ∑ u_i e^{2πi m i/M}`. -/
noncomputable def U2 (M : ℕ) (u : ZMod M → ℝ) [NeZero M] (m : ℤ) : ℝ :=
  ‖∑ i, (u i : ℂ) * ee M (m * i.val)‖ ^ 2

lemma U2_eq (M : ℕ) [NeZero M] (u : ZMod M → ℝ) (m : ℤ) :
    U2 M u m = ∑ i, ∑ j, u i * u j * cc M (m * (i - j).val) := by
  have conj : ∀ a, (starRingEnd ℂ) (ee M a) = ee M (-a) := by
    intro a
    rw [ee, ee, ← Complex.exp_conj]; congr 1
    simp [map_ofNat]
  have hM : 0 < M := NeZero.pos M
  have key : ∀ i j : ZMod M, ee M (m * i.val) * ee M (-(m * j.val)) = ee M (m * (i - j).val) := by
    intro i j
    have h : ((((i - j).val : ℤ) - (i.val - j.val) : ℤ) : ZMod M) = 0 := by push_cast; simp
    obtain ⟨z, hz⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd _ M).1 h
    rw [← ee_add, show m * ((i - j).val : ℤ) = (m * i.val + -(m * j.val)) + M * (m * z) by
      linear_combination m * hz, ee_add _ _ (M * (m * z)),
      (ee_eq_one hM _).2 (Dvd.intro _ rfl), mul_one]
  have e : ((U2 M u m : ℝ) : ℂ) = ∑ i, ∑ j, ((u i * u j : ℝ) : ℂ) * ee M (m * (i - j).val) := by
    unfold U2
    rw [← Complex.normSq_eq_norm_sq, ← Complex.mul_conj, map_sum, Finset.sum_mul_sum]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [map_mul, conj, Complex.conj_ofReal, ← key i j]; push_cast; ring
  have := congrArg Complex.re e
  rw [Complex.ofReal_re, Complex.re_sum] at this
  rw [this]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Complex.re_sum]
  exact Finset.sum_congr rfl fun j _ => by rw [Complex.re_ofReal_mul, cc]

lemma ring_form_eq (M : ℕ) [NeZero M] (u : ZMod M → ℝ) :
    ∑ i, ∑ j, u i * u j * ringK M i j = 1 / M * ∑ n ∈ range M, ringChat M n * U2 M u n := by
  have hM : 0 < M := NeZero.pos M
  have hM' : (M:ℝ) ≠ 0 := by exact_mod_cast hM.ne'
  simp only [U2_eq, Finset.mul_sum]
  rw [Finset.sum_comm (s := range M)]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_comm (s := range M)]
  refine Finset.sum_congr rfl fun j _ => ?_
  have := ringC_inv hM (ZMod.val_lt (i - j))
  rw [ringK_eq, show ringC M (i - j).val = 1 / M * (M * ringC M (i - j).val) by field_simp, ← this,
    Finset.mul_sum, Finset.mul_sum]
  exact Finset.sum_congr rfl fun n _ => by ring

lemma ringChat_bound {M n : ℕ} (hn : 0 < n) (h2 : 2 * n ≤ M) : (M:ℝ) / (24 * n) ≤ ringChat M n := by
  have h1 := (half_lt_ringC_bound.trans_le (ringC_hat_lower hn (by omega : n < M)))
  have h3 := (abs_le.1 (ringC_hat_near hn h2)).1
  have hn' : (0:ℝ) < n := by exact_mod_cast hn
  have hM' : (0:ℝ) < M := by exact_mod_cast (by omega : 0 < M)
  have e : 1 / (2 * ((n:ℝ) / M)) = (M:ℝ) / n / 2 := by field_simp
  have e2 : (M:ℝ) / (24 * n) = (M:ℝ) / n / 24 := by field_simp
  rw [e] at h3; rw [e2]
  rcases le_total ((M:ℝ) / n) 12 with h | h <;> linarith

lemma U2_nonneg (M : ℕ) [NeZero M] (u : ZMod M → ℝ) (m : ℤ) : 0 ≤ U2 M u m := sq_nonneg _

lemma ring_form_ge (M : ℕ) [NeZero M] (u : ZMod M → ℝ) (hu : ∑ i, u i = 0) {n : ℕ} (hn : 0 < n)
    (h2 : 2 * n ≤ M) : U2 M u n ≤ 24 * n * ∑ i, ∑ j, u i * u j * ringK M i j := by
  have hM : 0 < M := NeZero.pos M
  have hM' : (0:ℝ) < M := by exact_mod_cast hM
  have hn' : (0:ℝ) < n := by exact_mod_cast hn
  have h0 : ∀ k ∈ range M, 0 ≤ ringChat M k * U2 M u k := by
    intro k hk
    rcases Nat.eq_zero_or_pos k with h | h
    · subst h
      have : U2 M u ((0:ℕ):ℤ) = 0 := by
        have : ∑ i, (u i : ℂ) = 0 := by rw [← Complex.ofReal_sum, hu, Complex.ofReal_zero]
        simp [U2, ee, this]
      rw [this, mul_zero]
    · refine mul_nonneg ?_ (U2_nonneg _ _ _)
      have := half_lt_ringC_bound.trans_le (ringC_hat_lower h (Finset.mem_range.1 hk))
      linarith
  have h3 := Finset.single_le_sum h0 (Finset.mem_range.2 (by omega : n < M))
  have h4 := mul_le_mul_of_nonneg_right (ringChat_bound hn h2) (U2_nonneg M u n)
  have h5 := mul_le_mul_of_nonneg_left (h4.trans h3) (by positivity : 0 ≤ 24 * (n:ℝ) / M)
  rw [ring_form_eq]
  calc U2 M u n = 24 * (n:ℝ) / M * (M / (24 * n) * U2 M u n) := by field_simp
    _ ≤ _ := h5
    _ = _ := by ring

lemma U2_mode (M : ℕ) [NeZero M] (u : ZMod M → ℝ) (hu : ∑ i, u i = 0) (m : ℤ) :
    U2 M u m ≤ 24 * (1 + |(m:ℝ)|) ^ 2 * ∑ i, ∑ j, u i * u j * ringK M i j := by
  have hM : 0 < M := NeZero.pos M
  have hE : 0 ≤ ∑ i, ∑ j, u i * u j * ringK M i j := by
    by_cases h : 2 ≤ M
    · have := ring_form_ge M u hu one_pos (by omega)
      have := U2_nonneg M u (1:ℕ)
      push_cast at *; linarith
    · obtain rfl : M = 1 := by omega
      have : ∀ i, u i = 0 := fun i => by
        have h1 : ∑ i, u i = u i := Fintype.sum_subsingleton _ i
        rw [← h1, hu]
      simp [this]
  have hper : ∀ m m' : ℤ, (M:ℤ) ∣ m - m' → U2 M u m = U2 M u m' := by
    rintro m m' ⟨z, hz⟩
    unfold U2; congr 2
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [show m * (i.val:ℤ) = m' * i.val + M * (z * i.val) by linear_combination (i.val : ℤ) * hz,
      ee_add, (ee_eq_one hM _).2 (Dvd.intro _ rfl), mul_one]
  have heven : ∀ m, U2 M u (-m) = U2 M u m := by
    intro m
    rw [U2_eq, U2_eq]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [cc_eq, cc_eq, ← Real.cos_neg]; congr 2; push_cast; ring
  have main : ∀ n : ℕ, 2 * n ≤ M → (n:ℝ) ≤ |(m:ℝ)| → U2 M u m = U2 M u n →
      U2 M u m ≤ 24 * (1 + |(m:ℝ)|) ^ 2 * ∑ i, ∑ j, u i * u j * ringK M i j := by
    intro n h2 h3 h4
    rw [h4]
    rcases Nat.eq_zero_or_pos n with h | h
    · subst h
      have : U2 M u ((0:ℕ):ℤ) = 0 := by
        have : ∑ i, (u i : ℂ) = 0 := by rw [← Complex.ofReal_sum, hu, Complex.ofReal_zero]
        simp [U2, ee, this]
      rw [this]; positivity
    · refine (ring_form_ge M u hu h h2).trans (mul_le_mul_of_nonneg_right ?_ hE)
      nlinarith [abs_nonneg (m:ℝ)]
  have hMz : (0:ℤ) < M := by exact_mod_cast hM
  have r0 := Int.emod_nonneg m hMz.ne'
  have r1 := Int.emod_lt_of_pos m hMz
  have r2 := Int.emod_add_mul_ediv m M
  obtain ⟨n, hn⟩ := Int.eq_ofNat_of_zero_le r0
  have cast_abs : ∀ k : ℕ, (k:ℤ) ≤ |m| → (k:ℝ) ≤ |(m:ℝ)| := fun k hk => by exact_mod_cast hk
  have hq : m = n + M * (m / M) := by omega
  generalize m / M = q at *
  by_cases h : 2 * n ≤ M
  · refine main n h (cast_abs n ?_) (hper _ _ ⟨q, by omega⟩)
    rcases lt_or_ge q 0 with hq0 | hq0
    · have := mul_le_mul_of_nonneg_left (by omega : q ≤ -1) hMz.le
      have := neg_le_abs m; omega
    · have := mul_nonneg hMz.le hq0
      have := le_abs_self m; omega
  · refine main (M - n) (by omega) (cast_abs _ ?_) ?_
    · rw [Nat.cast_sub (by omega)]
      rcases lt_or_ge q 0 with hq0 | hq0
      · have := mul_le_mul_of_nonneg_left (by omega : q ≤ -1) hMz.le
        have := neg_le_abs m; omega
      · have := mul_nonneg hMz.le hq0
        have := le_abs_self m; omega
    · rw [← heven ((M - n : ℕ) : ℤ)]
      refine hper _ _ ⟨q + 1, ?_⟩
      rw [Nat.cast_sub (by omega)]; linarith

theorem smooth_ring_bound' (M : ℕ) [NeZero M] (u : ZMod M → ℝ) (hu : ∑ i, u i = 0)
    (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ) (hK : IsSmooth K a) :
    |∑ i, ∑ j, u i * u j * K (i.val / M) (j.val / M)| ≤
      24 * kNorm a * ∑ i, ∑ j, u i * u j * ringK M i j := by
  obtain ⟨E, hE⟩ : ∃ E, E = ∑ i, ∑ j, u i * u j * ringK M i j := ⟨_, rfl⟩
  have hE0 : 0 ≤ E := by
    have := (U2_nonneg M u 0).trans (U2_mode M u hu 0)
    rw [← hE] at this; push_cast at this; simp at this; linarith
  have hee : ∀ (m : ℤ) (i : ZMod M), e1 m (i.val / M) = ee M (m * i.val) := by
    intro m i; rw [e1, ee]; congr 1; push_cast; ring
  have hS : ∀ i j : ZMod M, Summable fun p : ℤ × ℤ =>
      ((u i * u j : ℝ) : ℂ) * (a p * ch p (i.val / M) (j.val / M)) := fun i j =>
    (summable_ch hK _ _).mul_left _
  have e : ((∑ i, ∑ j, u i * u j * K (i.val / M) (j.val / M) : ℝ)) =
      (∑' p : ℤ × ℤ, a p * ((∑ i, (u i : ℂ) * ee M (p.1 * i.val)) *
        ∑ j, (u j : ℂ) * ee M (p.2 * j.val))).re := by
    have e2 : ∀ p : ℤ × ℤ, a p * ((∑ i, (u i : ℂ) * ee M (p.1 * i.val)) *
        ∑ j, (u j : ℂ) * ee M (p.2 * j.val)) = ∑ i, ∑ j,
          ((u i * u j : ℝ) : ℂ) * (a p * ch p ((i.val : ℝ) / M) ((j.val : ℝ) / M)) := by
      intro p
      rw [Finset.sum_mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [ch_eq, hee, hee]; push_cast; ring
    rw [tsum_congr e2, Summable.tsum_finsetSum fun i _ => summable_sum fun j _ => hS i j,
      Complex.re_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Summable.tsum_finsetSum fun j _ => hS i j, Complex.re_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [tsum_mul_left, Complex.re_ofReal_mul, ← hK.2]
  rw [e, ← hE]
  refine (Complex.abs_re_le_norm _).trans ?_
  have hb : ∀ m : ℤ, ‖∑ i, (u i : ℂ) * ee M (m * i.val)‖ ≤ (1 + |(m:ℝ)|) * √(24 * E) := by
    intro m
    apply le_of_sq_le_sq' _ (by positivity)
    rw [mul_pow, Real.sq_sqrt (by positivity)]
    have := U2_mode M u hu m
    rw [← hE] at this
    calc _ ≤ _ := this
      _ = _ := by ring
  have := tsum_kw_le hK.1 (φ := fun p : ℤ × ℤ => (∑ i, (u i : ℂ) * ee M (p.1 * i.val)) *
        ∑ j, (u j : ℂ) * ee M (p.2 * j.val)) (C := 24 * E) fun p => by
    rw [norm_mul]
    calc _ ≤ ((1 + |(p.1:ℝ)|) * √(24 * E)) * ((1 + |(p.2:ℝ)|) * √(24 * E)) :=
          mul_le_mul (hb _) (hb _) (norm_nonneg _) (by positivity)
      _ = (√(24 * E)) ^ 2 * ((1 + |(p.1:ℝ)|) * (1 + |(p.2:ℝ)|)) := by ring
      _ ≤ _ := by
          rw [Real.sq_sqrt (by positivity)]
          exact mul_le_mul_of_nonneg_left (kw_ge p) (by positivity)
  refine this.trans (le_of_eq (by ring))
where
  le_of_sq_le_sq' {x y : ℝ} (h : x ^ 2 ≤ y ^ 2) (hy : 0 ≤ y) : x ≤ y := (abs_le_of_sq_le_sq' h hy).2

end Schmid.Kernel
