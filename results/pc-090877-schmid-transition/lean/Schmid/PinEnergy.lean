import Schmid.JunctionPins
import Schmid.Smooth
import Mathlib.NumberTheory.ZetaValues

/-!
# The energy of piecewise linear paths (item B1, Lemma 9.1 (a) as used in Theorem 9.5)

The Fourier coefficients of a piecewise linear path with equidistant nodes are explicit: with `dy` the increments and
`D_k = ∑_i dy_i e^{2πik i/n}`, the energy in the mode `k` is at most
`(2M/L + α/(2π²k)) min(1, n²/(π²k²)) |D_k|²`.  As `D` is `n`-periodic, the modes `k ≥ n` cost only `∑ dy²`, and for `k < n`
the friction part is compared with the eigenvalue `Ĉ_n(k) ≥ (1/ν + 1/(1-ν))/2 - 2`, `ν = k/n`, of the ring kernel.
No passage to densities and no near-diagonal estimate is needed.

* `energy_bound` : `EnergyBound α M κ L n (6 M n/L + α) (2α C_n)`.
* `junction_lower'`, `var_lower'` : T2 without the hypothesis `EnergyBound`.
-/

namespace Schmid.Lat

open Finset Real Junction Filter Topology Matrix Wind Kernel

variable {α g M κ L : ℝ} {n : ℕ} [NeZero n]

/-! ### Fourier series of the interpolation -/

/-- `B₂`. -/
noncomputable def bq (s : ℝ) : ℝ := s ^ 2 - s + 1 / 6

lemma bern (x : ℝ) : HasSum (fun k : ℕ => cos (2 * π * ((k + 1 : ℕ) : ℝ) * x) / ((k + 1 : ℕ) : ℝ) ^ 2)
    (π ^ 2 * bq (Int.fract x)) := by
  have h := hasSum_one_div_nat_pow_mul_cos one_ne_zero (x := Int.fract x) ⟨Int.fract_nonneg _, (Int.fract_lt_one _).le⟩
  have h2 := (hasSum_nat_add_iff' 1).2 h
  have e : ((-1 : ℝ) ^ (1 + 1) * (2 * π) ^ (2 * 1) / 2 / (2 * 1).factorial *
      (Polynomial.map (algebraMap ℚ ℝ) (Polynomial.bernoulli (2 * 1))).eval (Int.fract x)) = π ^ 2 * bq (Int.fract x) := by
    have b : (Polynomial.map (algebraMap ℚ ℝ) (Polynomial.bernoulli (2 * 1))).eval (Int.fract x) = bq (Int.fract x) := by
      simp [Polynomial.bernoulli, sum_range_succ, bernoulli_eq_bernoulli'_of_ne_one, bernoulli_one, bernoulli'_two, bq,
        Polynomial.eval_add, Nat.choose]
      ring
    rw [b, show ((Nat.factorial (2 * 1) : ℕ) : ℝ) = 2 by norm_num [Nat.factorial]]; ring
  rw [e] at h2
  simp only [sum_range_one, Nat.cast_zero, mul_one, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, div_zero,
    zero_mul, sub_zero] at h2
  refine h2.congr_fun fun k => ?_
  have : cos (2 * π * ((k + 1 : ℕ) : ℝ) * Int.fract x) = cos (2 * π * ((k + 1 : ℕ) : ℝ) * x) := by
    rw [← cos_sub_int_mul_two_pi (2 * π * ((k + 1 : ℕ) : ℝ) * x) (((k + 1 : ℕ) : ℤ) * ⌊x⌋)]
    congr 1
    have := Int.self_sub_floor x
    rw [← this]; push_cast; ring
  rw [this]; ring

lemma fract_cell (m : ℤ) {σ : ℝ} (h0 : 0 ≤ σ) (h1 : σ < 1) :
    Int.fract ((m + σ) / n) = (((m : ZMod n).val : ℝ) + σ) / n := by
  have hn : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
  have lt : ((m : ZMod n).val : ℝ) + 1 ≤ n := by exact_mod_cast ZMod.val_lt (m : ZMod n)
  obtain ⟨z, hz⟩ : (n:ℤ) ∣ m - (m : ZMod n).val := by
    rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]; push_cast; simp
  rw [Int.fract_eq_iff]
  refine ⟨by positivity, by rw [div_lt_one hn]; linarith, z, ?_⟩
  have : (m:ℝ) - (m : ZMod n).val = n * z := by exact_mod_cast hz
  field_simp; linarith

lemma val_pred (j : ZMod n) : ((j - 1).val : ℝ) = j.val - 1 + if j = 0 then (n:ℝ) else 0 := by
  have hn := NeZero.pos n
  by_cases h : j = 0
  · subst h
    have : (0 - 1 : ZMod n) = ((n - 1 : ℕ) : ZMod n) := by rw [Nat.cast_sub hn]; simp
    rw [this, ZMod.val_natCast_of_lt (by omega), Nat.cast_sub hn]; simp; ring
  · have hj : 0 < j.val := Nat.pos_of_ne_zero fun hh => h ((ZMod.val_eq_zero j).1 hh)
    have : j - 1 = ((j.val - 1 : ℕ) : ZMod n) := by rw [Nat.cast_sub hj, ZMod.natCast_zmod_val]; simp
    rw [this, ZMod.val_natCast_of_lt (by have := ZMod.val_lt j; omega), Nat.cast_sub hj, ite_eq_right h]; simp

lemma sum_val (y : Fr n → ℝ) (p : ZMod n) :
    ∑ i, inc y i * ((p - i).val : ℝ) = ∑ i, ext y i - n * ext y (p + 1) := by
  have e1 : ∑ i, ext y (i + 1) * ((p - i).val : ℝ) = ∑ i, ext y i * ((p + 1 - i).val : ℝ) := by
    rw [← Equiv.sum_comp (Equiv.addRight (1 : ZMod n)) fun i => ext y i * ((p + 1 - i).val : ℝ)]
    refine sum_congr rfl fun i _ => ?_
    simp only [Equiv.coe_addRight]; congr 3; ring
  have e2 : ∀ i, ((p + 1 - i).val : ℝ) - (p - i).val = 1 - if p + 1 = i then (n:ℝ) else 0 := fun i => by
    have := val_pred (p + 1 - i)
    rw [show p + 1 - i - 1 = p - i by ring] at this
    rw [this]; simp only [sub_eq_zero]; ring
  unfold inc
  simp only [sub_mul, sum_sub_distrib]
  rw [e1, ← sum_sub_distrib]
  have : ∀ i, ext y i * ((p + 1 - i).val : ℝ) - ext y i * ((p - i).val : ℝ) = ext y i - if p + 1 = i then ext y i * n else 0 :=
    fun i => by rw [← mul_sub, e2]; split_ifs <;> ring
  simp only [this, sum_sub_distrib, sum_ite_eq, mem_univ, if_true]
  ring

/-- Mean of the interpolation. -/
noncomputable def mn (y : Fr n → ℝ) : ℝ := (∑ i, ext y i) / n

lemma interp_eq (hL : 0 < L) (y : Fr n → ℝ) (t : ℝ) : interp L y t - mn y =
    -(n / 2) * ∑ i, inc y i * (bq (Int.fract (t / L - (i.val : ℝ) / n)) - bq (Int.fract (t / L - ((i.val : ℝ) + 1) / n))) := by
  have hn : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
  set σ := frc L n t with hσ
  have s0 : 0 ≤ σ := Int.fract_nonneg _
  have s1 : σ < 1 := Int.fract_lt_one _
  set m : ℤ := ⌊t / (L / n)⌋ with hm
  have ht : t / L = (m + σ) / n := by
    have : (m:ℝ) + σ = t / (L / n) := Int.floor_add_fract _
    rw [this]; field_simp
  have hp : loc L n t = (m : ZMod n) := rfl
  set p := loc L n t with hpp
  have f1 : ∀ i : ZMod n, Int.fract (t / L - (i.val : ℝ) / n) = (((p - i).val : ℝ) + σ) / n := fun i => by
    have := fract_cell (n := n) (m - i.val) s0 s1
    push_cast at this
    rw [ht, hp, ← sub_div, show (m:ℝ) + σ - i.val = m - i.val + σ by ring, this]; simp
  have f2 : ∀ i : ZMod n, Int.fract (t / L - ((i.val : ℝ) + 1) / n) = (((p - i - 1).val : ℝ) + σ) / n := fun i => by
    have := fract_cell (n := n) (m - i.val - 1) s0 s1
    push_cast at this
    rw [ht, hp, ← sub_div, show (m:ℝ) + σ - (i.val + 1) = m - i.val - 1 + σ by ring, this]; simp
  have g : ∀ i : ZMod n, inc y i * (bq (Int.fract (t / L - (i.val : ℝ) / n)) - bq (Int.fract (t / L - ((i.val : ℝ) + 1) / n))) =
      2 / n ^ 2 * (inc y i * ((p - i).val : ℝ)) + ((2 * σ - 1) / n ^ 2 - 1 / n) * inc y i +
        if p = i then inc y i * ((2 - 2 * σ) / n) else 0 := fun i => by
    rw [f1, f2, val_pred]
    simp only [sub_eq_zero]
    by_cases h : p = i
    · subst h
      simp only [sub_self, ZMod.val_zero, if_true, Nat.cast_zero, bq]
      field_simp; ring
    · simp only [h, if_false, bq]
      field_simp; ring
  simp only [g, sum_add_distrib, ← mul_sum, sum_inc, sum_val, sum_ite_eq, mem_univ, if_true]
  unfold interp mn
  rw [← hσ, ← hpp]
  unfold inc
  field_simp; ring

/-- Fourier coefficients of the interpolation. -/
noncomputable def pc (y : Fr n → ℝ) (p : ℕ × Bool) : ℝ := -(n / (2 * π ^ 2 * (p.1 : ℝ) ^ 2)) *
  ∑ i, inc y i * (trig p.2 (2 * π * p.1 * ((i.val : ℝ) / n)) - trig p.2 (2 * π * p.1 * (((i.val : ℝ) + 1) / n)))

lemma interp_series (hL : 0 < L) (y : Fr n → ℝ) (t : ℝ) :
    HasSum (fun k : ℕ => pc y (k + 1, false) * trig false (freq L (k + 1 : ℕ) * t) +
      pc y (k + 1, true) * trig true (freq L (k + 1 : ℕ) * t)) (interp L y t - mn y) := by
  rw [interp_eq hL]
  have pi0 := pi_pos
  have h := (hasSum_sum (s := univ) fun i (_ : i ∈ univ) => ((bern (t / L - ((i : ZMod n).val : ℝ) / n)).sub
    (bern (t / L - (((i : ZMod n).val : ℝ) + 1) / n))).mul_left (inc y i)).mul_left (-(n / (2 * π ^ 2)))
  have e : -(n / (2 * π ^ 2)) * ∑ i, inc y i * (π ^ 2 * bq (Int.fract (t / L - (i.val : ℝ) / n)) -
      π ^ 2 * bq (Int.fract (t / L - ((i.val : ℝ) + 1) / n))) = -(n / 2) * ∑ i, inc y i *
        (bq (Int.fract (t / L - (i.val : ℝ) / n)) - bq (Int.fract (t / L - ((i.val : ℝ) + 1) / n))) := by
    rw [mul_sum, mul_sum]
    exact sum_congr rfl fun i _ => by field_simp
  rw [e] at h
  refine h.congr_fun fun k => ?_
  have k0 : ((k + 1 : ℕ) : ℝ) ≠ 0 := by positivity
  simp only [pc, trig, Bool.false_eq_true, if_false, if_true]
  rw [mul_sum, mul_sum, sum_mul, sum_mul, ← sum_add_distrib, mul_sum]
  refine sum_congr rfl fun i _ => ?_
  have c : ∀ x : ℝ, cos (2 * π * ((k + 1 : ℕ) : ℝ) * (t / L - x)) =
      cos (freq L (k + 1 : ℕ) * t) * cos (2 * π * ((k + 1 : ℕ) : ℝ) * x) + sin (freq L (k + 1 : ℕ) * t) * sin (2 * π * ((k + 1 : ℕ) : ℝ) * x) := by
    intro x
    rw [← cos_sub]; congr 1; unfold freq; field_simp
  rw [c, c]
  field_simp; ring

/-! ### Energy of one mode -/

lemma pc_sq (y : Fr n → ℝ) {k : ℕ} (hk : 0 < k) : pc y (k, false) ^ 2 + pc y (k, true) ^ 2 ≤
    min 1 ((n / (π * k)) ^ 2) * (1 / (π * k) ^ 2) * U2 n (inc y) k := by
  have pi0 := pi_pos
  have hn : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
  have k0 : (0:ℝ) < k := by exact_mod_cast hk
  set w : ℝ := 2 * π * k / n with hw
  have w0 : 0 < w := by positivity
  set z : ℂ := ∑ i, ((inc y i : ℝ) : ℂ) * ee n (k * i.val) with hz
  have eU : U2 n (inc y) k = ‖z‖ ^ 2 := by rw [hz]; rfl
  have ex : ∀ i : ZMod n, ((trig false (2 * π * k * ((i.val : ℝ) / n)) - trig false (2 * π * k * (((i.val : ℝ) + 1) / n)) : ℝ) : ℂ) +
      ((trig true (2 * π * k * ((i.val : ℝ) / n)) - trig true (2 * π * k * (((i.val : ℝ) + 1) / n)) : ℝ) : ℂ) * Complex.I =
      -(Complex.exp (Complex.I * w) - 1) * ee n (k * i.val) := fun i => by
    have a1 : ee n (k * i.val) = Complex.exp (((2 * π * k * ((i.val : ℝ) / n) : ℝ) : ℂ) * Complex.I) := by
      unfold ee; congr 1; push_cast; ring
    have a2 : Complex.exp (Complex.I * w) * ee n (k * i.val) =
        Complex.exp (((2 * π * k * (((i.val : ℝ) + 1) / n) : ℝ) : ℂ) * Complex.I) := by
      rw [a1, ← Complex.exp_add]; congr 1; rw [hw]; push_cast; ring
    rw [show -(Complex.exp (Complex.I * w) - 1) * ee n (k * i.val) = ee n (k * i.val) - Complex.exp (Complex.I * w) * ee n (k * i.val) by ring,
      a2, a1, Complex.exp_mul_I, Complex.exp_mul_I]
    simp only [trig, Bool.false_eq_true, if_false, if_true]
    push_cast; ring
  have es : ((∑ i, inc y i * (trig false (2 * π * k * ((i.val : ℝ) / n)) - trig false (2 * π * k * (((i.val : ℝ) + 1) / n))) : ℝ) : ℂ) +
      ((∑ i, inc y i * (trig true (2 * π * k * ((i.val : ℝ) / n)) - trig true (2 * π * k * (((i.val : ℝ) + 1) / n))) : ℝ) : ℂ) * Complex.I =
      -(Complex.exp (Complex.I * w) - 1) * z := by
    rw [hz, mul_sum, Complex.ofReal_sum, Complex.ofReal_sum, sum_mul, ← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    rw [Complex.ofReal_mul, Complex.ofReal_mul, show ∀ a b c : ℂ, a * b + a * c * Complex.I = a * (b + c * Complex.I) by
      intro a b c; ring, ex]; ring
  have nq := congrArg (fun z : ℂ => ‖z‖ ^ 2) es
  simp only [norm_mul, norm_neg, mul_pow] at nq
  rw [← Complex.normSq_eq_norm_sq, Complex.normSq_add_mul_I, ← eU] at nq
  have b1 : ‖Complex.exp (Complex.I * w) - 1‖ ≤ w := by
    have := Real.norm_exp_I_mul_ofReal_sub_one_le (x := w)
    rwa [Real.norm_of_nonneg w0.le] at this
  have b2 : ‖Complex.exp (Complex.I * w) - 1‖ ≤ 2 := by
    refine (norm_sub_le _ _).trans ?_
    rw [mul_comm, Complex.norm_exp_ofReal_mul_I, norm_one]; norm_num
  have U0 := U2_nonneg n (inc y) k
  have e0 : pc y (k, false) ^ 2 + pc y (k, true) ^ 2 =
      (n / (2 * π ^ 2 * (k : ℝ) ^ 2)) ^ 2 * (‖Complex.exp (Complex.I * w) - 1‖ ^ 2 * U2 n (inc y) k) := by
    rw [← nq]; simp only [pc]; ring
  rw [e0, ← mul_assoc]
  refine mul_le_mul_of_nonneg_right ?_ U0
  rw [min_mul_of_nonneg _ _ (by positivity)]
  refine le_min ?_ ?_
  · refine (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (norm_nonneg _) b1 2) (sq_nonneg _)).trans (le_of_eq ?_)
    rw [hw]; field_simp
  · refine (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (norm_nonneg _) b2 2) (sq_nonneg _)).trans (le_of_eq ?_)
    field_simp

/-- Energy of the mode `k`. -/
noncomputable def en (α M κ L : ℝ) (y : Fr n → ℝ) (k : ℕ) : ℝ :=
  L / 2 * A α M κ (freq L k) * (pc y (k, false) ^ 2 + pc y (k, true) ^ 2)

lemma en_le (h : JP α g M κ L) (y : Fr n → ℝ) {k : ℕ} (hk : 0 < k) : en α M κ L y k ≤
    (2 * M / L + α / (2 * π ^ 2 * k)) * min 1 ((n / (π * k)) ^ 2) * U2 n (inc y) k := by
  have pi0 := pi_pos
  have hα := h.hα; have hM := h.hM; have hκ := h.hκ; have hL := h.hL
  have k0 : (0:ℝ) < k := by exact_mod_cast hk
  have f0 : 0 < freq L k := by unfold freq; positivity
  have a1 : A α M κ (freq L k) ≤ α / (2 * π) * freq L k + M * freq L k ^ 2 := by
    unfold A
    rw [abs_of_pos f0]
    refine add_le_add_left (div_le_self (by positivity) ?_) _
    have : 0 ≤ κ * freq L k := by positivity
    linarith
  have a2 : L / 2 * A α M κ (freq L k) ≤ (2 * M / L + α / (2 * π ^ 2 * k)) * (π * k) ^ 2 := by
    refine (mul_le_mul_of_nonneg_left a1 (by positivity)).trans (le_of_eq ?_)
    unfold freq; field_simp; ring
  unfold en
  refine (mul_le_mul a2 (pc_sq y hk) (by positivity) (by positivity)).trans (le_of_eq ?_)
  field_simp

/-! ### Sum over the modes -/

lemma U2_zero (u : ZMod n → ℝ) (hu : ∑ i, u i = 0) : U2 n u ((0:ℕ):ℤ) = 0 := by
  have : ∑ i, (u i : ℂ) = 0 := by rw [← Complex.ofReal_sum, hu, Complex.ofReal_zero]
  simp [U2, ee, this]

lemma cc_per (a z : ℤ) : cc n (a + n * z) = cc n a := by
  unfold cc
  rw [ee_add, (ee_eq_one (NeZero.pos n) (n * z)).2 (Dvd.intro _ rfl), mul_one]

lemma U2_per (u : ZMod n → ℝ) (a z : ℤ) : U2 n u (a + n * z) = U2 n u a := by
  rw [U2_eq, U2_eq]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  rw [show (a + n * z) * ((i - j).val : ℤ) = a * (i - j).val + n * (z * (i - j).val) by ring, cc_per]

lemma U2_neg (u : ZMod n → ℝ) (a : ℤ) : U2 n u (-a) = U2 n u a := by
  rw [U2_eq, U2_eq]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  rw [cc_eq, cc_eq, ← cos_neg]; congr 2; push_cast; ring

lemma U2_parseval (u : ZMod n → ℝ) : ∑ k ∈ range n, U2 n u k = n * ∑ i, u i ^ 2 := by
  simp only [U2_eq]
  rw [sum_comm, mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm, sum_eq_single i]
  · rw [← mul_sum, sum_cc (NeZero.pos n)]; simp; ring
  · intro j _ hj
    rw [← mul_sum, sum_cc (NeZero.pos n), ite_eq_right, mul_zero]
    intro hd
    have := (ZMod.intCast_zmod_eq_zero_iff_dvd _ n).2 hd
    simp [sub_eq_zero] at this
    exact hj this.symm
  · exact fun hh => absurd (mem_univ _) hh

lemma ringChat_ge {k : ℕ} (hk : 0 < k) (hkn : k < n) :
    ((n:ℝ) / k + n / ((n - k : ℕ) : ℝ)) / 2 ≤ ringChat n k + 2 := by
  have hn : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
  have k0 : (0:ℝ) < k := by exact_mod_cast hk
  have ν0 : (0:ℝ) < k / n := by positivity
  have ν1 : (k:ℝ) / n < 1 := by rw [div_lt_one hn]; exact_mod_cast hkn
  have hd : (0:ℝ) < (n:ℝ) - k := by rw [sub_pos]; exact_mod_cast hkn
  have s := (hasSum_uu hk hkn).summable
  have := s.sum_le_tsum (range 1) fun j _ => uu_nonneg ν0 ν1 j
  rw [sum_range_one] at this
  have b0 : uu ((k:ℝ) / n) 0 = n / k + n / ((n - k : ℕ) : ℝ) - 2 := by
    rw [Nat.cast_sub hkn.le]
    have : 1 - (k:ℝ) / n = (n - k) / n := by field_simp
    simp only [uu, Nat.cast_zero, zero_add]
    rw [this]; field_simp; try ring
  have l2 : Real.log (2 * π) ≤ 2 := by
    rw [Real.log_le_iff_le_exp (by positivity), show (2:ℝ) = 1 + 1 by norm_num, exp_add]
    have := Real.exp_one_gt_d9; have := Real.pi_lt_d2
    nlinarith
  rw [ringC_hat_eq hk hkn]
  rw [b0] at this
  linarith

lemma low_sum (u : ZMod n → ℝ) (hu : ∑ i, u i = 0) : ∑ k ∈ Ico 1 n, 1 / (k:ℝ) * U2 n u k ≤
    ∑ i, ∑ j, u i * u j * ringK n i j + 2 * ∑ i, u i ^ 2 := by
  have hn0 := NeZero.pos n
  have hn : (0:ℝ) < n := by exact_mod_cast hn0
  have refl : ∑ k ∈ Ico 1 n, 1 / (k:ℝ) * U2 n u k = ∑ k ∈ Ico 1 n, 1 / ((n - k : ℕ) : ℝ) * U2 n u k := by
    refine sum_nbij' (fun k => n - k) (fun k => n - k) ?_ ?_ ?_ ?_ ?_
    · intro k hk; have := mem_Ico.1 hk; exact mem_Ico.2 (by omega)
    · intro k hk; have := mem_Ico.1 hk; exact mem_Ico.2 (by omega)
    · intro k hk; have := mem_Ico.1 hk; show n - (n - k) = k; omega
    · intro k hk; have := mem_Ico.1 hk; show n - (n - k) = k; omega
    · intro k hk
      have := mem_Ico.1 hk
      rw [show n - (n - k) = k by omega, ← U2_neg u k, Nat.cast_sub this.2.le, ← U2_per u (-(k:ℤ)) 1]
      congr 2; ring
  have b : ∀ k ∈ Ico 1 n, (1 / (k:ℝ) * U2 n u k + 1 / ((n - k : ℕ) : ℝ) * U2 n u k) / 2 ≤
      1 / n * ((ringChat n k + 2) * U2 n u k) := by
    intro k hk
    have hk := mem_Ico.1 hk
    have := mul_le_mul_of_nonneg_right (ringChat_ge hk.1 hk.2) (U2_nonneg n u k)
    refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_left this (by positivity : (0:ℝ) ≤ 1 / n))
    have : ((n - k : ℕ) : ℝ) ≠ 0 := by have : 0 < n - k := by omega
                                       positivity
    have : (k:ℝ) ≠ 0 := by have := hk.1; positivity
    field_simp
  have tot : ∑ k ∈ Ico 1 n, 1 / (k:ℝ) * U2 n u k ≤ ∑ k ∈ Ico 1 n, 1 / n * ((ringChat n k + 2) * U2 n u k) := by
    refine le_trans (le_of_eq ?_) (sum_le_sum b)
    rw [← sum_div, sum_add_distrib, ← refl]; ring
  refine tot.trans ?_
  have z0 : 1 / (n:ℝ) * ((ringChat n 0 + 2) * U2 n u ((0:ℕ):ℤ)) = 0 := by rw [U2_zero u hu]; ring
  have ext : ∑ k ∈ Ico 1 n, 1 / (n:ℝ) * ((ringChat n k + 2) * U2 n u k) ≤
      ∑ k ∈ range n, 1 / (n:ℝ) * ((ringChat n k + 2) * U2 n u k) := by
    rw [range_eq_Ico, sum_eq_sum_Ico_succ_bot hn0]; linarith
  refine ext.trans (le_of_eq ?_)
  rw [ring_form_eq, ← mul_sum]
  simp only [add_mul, sum_add_distrib]
  rw [← mul_sum, U2_parseval]; field_simp

lemma sum_sq_inv (K : ℕ) : ∑ m ∈ range K, 1 / ((m:ℝ) + 1) ^ 2 ≤ 2 := by
  have : ∀ K : ℕ, ∑ m ∈ range (K + 1), 1 / ((m:ℝ) + 1) ^ 2 ≤ 2 - 1 / ((K:ℝ) + 1) := by
    intro K
    induction K with
    | zero => norm_num
    | succ K ih =>
      rw [sum_range_succ]
      have k0 : (0:ℝ) ≤ K := Nat.cast_nonneg K
      have e : 1 / ((K:ℝ) + 1) - 1 / ((K:ℝ) + 1 + 1) - 1 / ((K:ℝ) + 1 + 1) ^ 2 = 1 / ((K + 1) * (K + 1 + 1) ^ 2) := by
        field_simp; ring
      have p : 0 ≤ 1 / (((K:ℝ) + 1) * (K + 1 + 1) ^ 2) := by positivity
      push_cast; linarith
  rcases K with _ | K
  · simp
  · have p : 0 ≤ 1 / ((K:ℝ) + 1) := by positivity
    linarith [this K]

lemma sum_blocks (f : ℕ → ℝ) (n K : ℕ) : ∑ k ∈ range (K * n), f k = ∑ m ∈ range K, ∑ j ∈ range n, f (m * n + j) := by
  induction K with
  | zero => simp
  | succ K ih => rw [Nat.succ_mul, sum_range_add, ih, sum_range_succ]

/-- **The energy of the interpolation**, any number of modes. -/
lemma en_sum (h : JP α g M κ L) (y : Fr n → ℝ) (K : ℕ) : ∑ k ∈ range K, en α M κ L y (k + 1) ≤
    (6 * M * n / L + α) * ∑ i, inc y i ^ 2 + α / (2 * π ^ 2) * ∑ i, ∑ j, inc y i * inc y j * ringK n i j := by
  have pi0 := pi_pos
  have hα := h.hα; have hM := h.hM; have hL := h.hL
  have hn0 := NeZero.pos n
  have hn : (0:ℝ) < n := by exact_mod_cast hn0
  have U0 := U2_nonneg n (inc y)
  have e0 : ∀ k, 0 ≤ en α M κ L y k := fun k => by
    have : 0 ≤ A α M κ (freq L k) := (mul_nonneg hM.le (sq_nonneg _)).trans (A_ge h _)
    unfold en; positivity
  have ez : en α M κ L y 0 = 0 := by simp [en, A, freq]
  set D : ℝ := 2 * M / L + α / (2 * π ^ 2 * n) with hD
  have D0 : 0 < D := by positivity
  set S : ℝ := ∑ i, inc y i ^ 2 with hS
  have S0 : 0 ≤ S := sum_nonneg fun _ _ => sq_nonneg _
  have step1 : ∑ k ∈ range K, en α M κ L y (k + 1) ≤ ∑ k ∈ range ((K + 1) * n), en α M κ L y k := by
    have : ∑ k ∈ range K, en α M κ L y (k + 1) = ∑ k ∈ range (K + 1), en α M κ L y k := by
      rw [sum_range_succ', ez, add_zero]
    rw [this]
    exact sum_le_sum_of_subset_of_nonneg (range_mono (Nat.le_mul_of_pos_right _ hn0)) fun k _ _ => e0 k
  have block0 : ∑ j ∈ range n, en α M κ L y (0 * n + j) ≤ 2 * M / L * (n * S) + α / (2 * π ^ 2) *
      (∑ i, ∑ j, inc y i * inc y j * ringK n i j + 2 * S) := by
    have a : ∑ j ∈ range n, en α M κ L y (0 * n + j) ≤ ∑ j ∈ Ico 1 n, (2 * M / L * U2 n (inc y) j +
        α / (2 * π ^ 2) * (1 / (j:ℝ) * U2 n (inc y) j)) := by
      simp only [zero_mul, zero_add]
      rw [range_eq_Ico, sum_eq_sum_Ico_succ_bot hn0, ez, zero_add]
      refine sum_le_sum fun j hj => ?_
      have hj := (mem_Ico.1 hj).1
      have j0 : (0:ℝ) < j := by exact_mod_cast hj
      refine (en_le h y hj).trans ?_
      have p : 0 ≤ 2 * M / L + α / (2 * π ^ 2 * j) := by positivity
      refine (mul_le_mul_of_nonneg_right (mul_le_of_le_one_right p (min_le_left _ _)) (U0 j)).trans (le_of_eq ?_)
      field_simp
    refine a.trans ?_
    rw [sum_add_distrib, ← mul_sum, ← mul_sum]
    refine add_le_add (mul_le_mul_of_nonneg_left ?_ (by positivity)) (mul_le_mul_of_nonneg_left (low_sum _ (sum_inc y)) (by positivity))
    rw [← U2_parseval, range_eq_Ico]
    exact sum_le_sum_of_subset_of_nonneg (Ico_subset_Ico_left (by omega)) fun k _ _ => U0 k
  have block : ∀ m : ℕ, ∑ j ∈ range n, en α M κ L y ((m + 1) * n + j) ≤ 1 / ((m:ℝ) + 1) ^ 2 * (D * (n * S)) := by
    intro m
    rw [← U2_parseval, mul_sum, mul_sum]
    refine sum_le_sum fun j _ => ?_
    have m0 : (0:ℝ) < (m:ℝ) + 1 := by positivity
    have kp : 0 < (m + 1) * n + j := by positivity
    have kr : ((m:ℝ) + 1) * n ≤ (((m + 1) * n + j : ℕ) : ℝ) := by push_cast; linarith [Nat.cast_nonneg (α := ℝ) j]
    have per : U2 n (inc y) (((m + 1) * n + j : ℕ) : ℤ) = U2 n (inc y) j := by
      rw [← U2_per (inc y) j (m + 1)]; congr 1; push_cast; ring
    refine (en_le h y kp).trans ?_
    rw [per, ← mul_assoc]
    refine mul_le_mul_of_nonneg_right ?_ (U0 j)
    set k : ℝ := (((m + 1) * n + j : ℕ) : ℝ) with hk
    have k0 : 0 < k := lt_of_lt_of_le (by positivity) kr
    have kn : (n:ℝ) ≤ k := le_trans (by nlinarith [Nat.cast_nonneg (α := ℝ) m]) kr
    have c1 : 2 * M / L + α / (2 * π ^ 2 * k) ≤ D := by rw [hD]; gcongr
    have c2 : min 1 ((n / (π * k)) ^ 2) ≤ 1 / ((m:ℝ) + 1) ^ 2 := by
      refine (min_le_right _ _).trans ?_
      rw [← _root_.one_div_pow]
      refine pow_le_pow_left₀ (by positivity) ?_ 2
      rw [div_le_div_iff₀ (by positivity) m0]
      nlinarith [Real.pi_gt_three]
    rw [mul_comm (1 / ((m:ℝ) + 1) ^ 2)]
    exact mul_le_mul c1 c2 (by positivity) D0.le
  have tail : ∑ m ∈ range K, ∑ j ∈ range n, en α M κ L y ((m + 1) * n + j) ≤ 2 * (D * (n * S)) := by
    refine (sum_le_sum fun m _ => block m).trans ?_
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (sum_sq_inv K) (by positivity)
  refine step1.trans ?_
  rw [sum_blocks, sum_range_succ']
  refine (add_le_add tail block0).trans ?_
  have e : 2 * (D * (n * S)) + (2 * M / L * (n * S) + α / (2 * π ^ 2) * (∑ i, ∑ j, inc y i * inc y j * ringK n i j + 2 * S)) =
      (6 * M * n / L + 2 * (α / π ^ 2)) * S + α / (2 * π ^ 2) * ∑ i, ∑ j, inc y i * inc y j * ringK n i j := by
    rw [hD]; field_simp; ring
  rw [e]
  have : 2 * (α / π ^ 2) ≤ α := by
    rw [← mul_div_assoc, div_le_iff₀ (by positivity)]
    nlinarith [Real.pi_gt_three, mul_pos hα (by nlinarith [Real.pi_gt_three] : (0:ℝ) < π ^ 2 - 2)]
  gcongr

/-! ### T2 without hypothesis -/

/-- `2α C_n`. -/
noncomputable def Qr (α : ℝ) (n : ℕ) : Matrix (ZMod n) (ZMod n) ℝ := fun i j => 2 * α * ringK n i j

lemma Qr_quad (u : ZMod n → ℝ) : u ⬝ᵥ Qr α n *ᵥ u = 2 * α * ∑ i, ∑ j, u i * u j * ringK n i j := by
  simp only [dotProduct, mulVec, Qr, mul_sum]
  exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring

lemma Qr_symm : (Qr α n)ᵀ = Qr α n := by
  funext i j
  simp only [transpose_apply, Qr, ringK]
  by_cases h : i = j
  · subst h; rfl
  · rw [ite_eq_right h, ite_eq_right (Ne.symm h), LamP, LamP,
      show π * ((j.val:ℝ) - i.val) / n = -(π * ((i.val:ℝ) - j.val) / n) by ring, sin_neg, mul_neg (n / π : ℝ), Real.log_neg_eq_log]

lemma Qr_psd (hα : 0 < α) : NeutralPSD (Qr α n) := fun u hu => by
  rw [Qr_quad, ring_form_eq]
  refine mul_nonneg (by positivity) (mul_nonneg (by positivity) (sum_nonneg fun k hk => ?_))
  rcases Nat.eq_zero_or_pos k with h | h
  · subst h; rw [U2_zero u hu, mul_zero]
  · have := half_lt_ringC_bound.trans_le (ringC_hat_lower h (mem_range.1 hk))
    exact mul_nonneg (by linarith) (U2_nonneg _ _ _)

/-- **B1.**  Lemma 9.1 (a) for piecewise linear paths. -/
theorem energy_bound (h : JP α g M κ L) (n : ℕ) [NeZero n] : EnergyBound α M κ L n (6 * M * n / L + α) (Qr α n) := by
  intro y
  refine ⟨mn y, pc y, interp_series h.hL y, fun K => ?_⟩
  refine (en_sum h y K).trans (le_of_eq ?_)
  rw [Hm_quad, Qr_quad]
  have := pi_pos
  congr 1
  field_simp

/-- The constant of the site functions; at most `6 + α` when the cells are at least `M` long. -/
lemma pinC_pos (h : JP α g M κ L) (n : ℕ) : 0 < 6 * M * n / L + α := by
  have := h.hα; have := h.hM; have := h.hL
  positivity

/-- **T2 for the junction, on a grid,** without hypothesis. -/
theorem junction_lower' (h : JP α g M κ L) {δ : ℝ} {S : Type} [Fintype S] (G : Grid L δ S) (v' : ZMod n → ℝ) :
    4 * π ^ 2 * (ringQ (Qr α n) v' v' - gas2 (ringN n) (ringQ (Qr α n)) (ringJ n) (dualF L g n G (6 * M * n / L + α)) v' /
      gas (ringN n) (ringQ (Qr α n)) (ringJ n) (dualF L g n G (6 * M * n / L + α)) 0) ≤
      (ptTests L).gasV G h (pinTest L (Qr α n) v') / (ptTests L).gasN G h 0 :=
  junction_lower h G (pinC_pos h n) Qr_symm (Qr_psd h.hα) (energy_bound h n) v'

/-- **T2 for the junction,** without the hypothesis `EnergyBound`. -/
theorem var_lower' (h : JP α g M κ L) {P : ℕ → ℝ} (hP : ∀ k ≥ 1, Tendsto (fun K => PK α g M κ L K k) atTop (𝓝 (P k)))
    (v' : ZMod n → ℝ) {b : ℝ}
    (hb : ∀ δ₀ > 0, ∃ δ, 0 < δ ∧ δ ≤ δ₀ ∧ ∃ (S : Type) (_ : Fintype S) (G : Grid L δ S),
      gas2 (ringN n) (ringQ (Qr α n)) (ringJ n) (dualF L g n G (6 * M * n / L + α)) v' /
        gas (ringN n) (ringQ (Qr α n)) (ringJ n) (dualF L g n G (6 * M * n / L + α)) 0 ≤ b) :
    4 * π ^ 2 * (ringQ (Qr α n) v' v' - b) ≤ 2 / L * ∑' k, ((ptTests L).co (pinTest L (Qr α n) v') (k + 1, false) ^ 2 +
      (ptTests L).co (pinTest L (Qr α n) v') (k + 1, true) ^ 2) * P (k + 1) :=
  var_lower h hP (pinC_pos h n) Qr_symm (Qr_psd h.hα) (energy_bound h n) v' hb

end Schmid.Lat
