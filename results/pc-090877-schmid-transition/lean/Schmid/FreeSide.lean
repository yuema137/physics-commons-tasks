import Schmid.PinEnergy
import Schmid.RingModes

/-!
# Theorem 9.5, step 3: the free side

`v` is the pin test of `v'` with `Q = 2α C_n`.
`pin_modes`  : `|v̂(w_k)|² = 4 sin²(πk/n) (2α Ĉ_n(k))² |v̂'(k)|²`.
`free_side`  : `(1/L) ∑_{w≠0} |v̂(w)|²/A(w) ≤ 4π² v'·Qv' + C |v'|²` if `M ≤ L/n ≤ 2M`, with `C` depending on `α, M, κ` only.
Finite `κ` is treated directly; the reduction to `κ = 0` in the paper is not needed.
-/

namespace Schmid.Lat

open Finset Real Junction Schmid.Kernel Schmid.Scale Wind Matrix

variable {α g M κ L : ℝ} {n : ℕ} [NeZero n]

/-- `|v̂(w_k)|²`. -/
noncomputable def Sm (L : ℝ) (v : ℝ →₀ ℝ) (k : ℕ) : ℝ := (ptTests L).co v (k, false) ^ 2 + (ptTests L).co v (k, true) ^ 2

lemma Sm_nonneg (v : ℝ →₀ ℝ) (k : ℕ) : 0 ≤ Sm L v k := add_nonneg (sq_nonneg _) (sq_nonneg _)

theorem pin_modes (hL : 0 < L) (hn : 2 ≤ n) (v' : ZMod n → ℝ) (k : ℕ) :
    Sm L (pinTest L (Qr α n) v') k = 4 * α ^ 2 * (4 * sin (π * k / n) ^ 2 * ringChat n k ^ 2) * U2 n v' k := by
  have n0 : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
  set U := Qr α n *ᵥ v' with hU
  set e : ZMod n → ℂ := fun i => e1 k ((i.val : ℝ) / n) with he
  set Zt : ℂ := ∑ i, (U i : ℂ) * e i with hZ
  have e1' : ∀ i, e (i + 1) = e i * ee n k := fun i => by
    simp only [he]
    have : Fact (1 < n) := ⟨by omega⟩
    rw [e1_shift, ZMod.val_one, e1_ee n k 1]; simp
  have tr : ∀ i b, trig b (freq L k * pin L n i) = if b then (e i).im else (e i).re := fun i b => by
    have : freq L k * pin L n i = 2 * π * ((k:ℤ) * ((i.val:ℝ) / n)) := by unfold freq pin; push_cast; field_simp
    rw [this]
    simp only [he, e1]
    unfold trig
    cases b
    · simp only [Bool.false_eq_true, if_false]; rw [Complex.exp_ofReal_mul_I_re]
    · simp only [if_true]; rw [Complex.exp_ofReal_mul_I_im]
  have co : ∀ b, (ptTests L).co (pinTest L (Qr α n) v') (k, b) = if b then (-(ee n k - 1) * Zt).im else (-(ee n k - 1) * Zt).re := by
    intro b
    have pt : ∀ t, (ptTests L).co (Finsupp.single t 1) (k, b) = trig b (freq L k * t) := fun t => (ptTests L).co_pt t (k, b)
    have e2 : -(ee n k - 1) * Zt = -∑ i, (U i : ℂ) * (e (i + 1) - e i) := by
      rw [hZ, mul_sum, ← sum_neg_distrib]
      exact sum_congr rfl fun i _ => by rw [e1']; ring
    rw [e2, pinTest, map_neg, map_sum, Pi.neg_apply, Finset.sum_apply]
    have : ∀ i, ((ptTests L).co ((Qr α n *ᵥ v') i • (Finsupp.single (pin L n (i + 1)) 1 - Finsupp.single (pin L n i) 1))) (k, b) =
        U i * ((if b then (e (i + 1)).im else (e (i + 1)).re) - if b then (e i).im else (e i).re) := fun i => by
      rw [map_smul, map_sub, Pi.smul_apply, Pi.sub_apply, pt, pt, tr, tr, smul_eq_mul]
    simp only [this]
    cases b
    · simp only [Bool.false_eq_true, if_false, Complex.neg_re, Complex.re_sum, Complex.re_ofReal_mul, Complex.sub_re]
    · simp only [if_true, Complex.neg_im, Complex.im_sum, Complex.im_ofReal_mul, Complex.sub_im]
  have s1 : Sm L (pinTest L (Qr α n) v') k = ‖ee n k - 1‖ ^ 2 * ‖Zt‖ ^ 2 := by
    unfold Sm
    rw [co, co, ← mul_pow, ← norm_mul, ← norm_neg, ← neg_mul, Complex.sq_norm, Complex.normSq_apply]
    simp only [Bool.false_eq_true, if_false, if_true]; ring
  have s2 : ‖ee n k - 1‖ ^ 2 = 4 * sin (π * k / n) ^ 2 := by
    have c1 := cc_eq n k
    unfold cc at c1
    have nn := Complex.sq_norm (ee n k)
    rw [ee_norm, Complex.normSq_apply] at nn
    rw [Complex.sq_norm, Complex.normSq_apply, Complex.sub_re, Complex.sub_im, Complex.one_re, Complex.one_im, sub_zero]
    have c2 : cos (2 * π * ((k:ℤ):ℝ) / n) = 1 - 2 * sin (π * k / n) ^ 2 := by
      rw [show 2 * π * ((k:ℤ):ℝ) / n = 2 * (π * k / n) by push_cast; ring, cos_two_mul]
      linarith [sin_sq_add_cos_sq (π * k / n)]
    rw [c2] at c1
    nlinarith
  have s3 : Zt = (2 * α * ringChat n k : ℝ) * ∑ j, (v' j : ℂ) * ee n (k * j.val) := by
    have u1 : ∀ i, (U i : ℂ) = ∑ j, 2 * α * (ringK n i j : ℂ) * v' j := fun i => by
      rw [hU, mulVec, dotProduct]; push_cast
      exact sum_congr rfl fun j _ => by unfold Qr; push_cast; ring
    have u2 : ∀ j, ∑ i, e i * (ringK n i j : ℂ) = (ringChat n k : ℂ) * ee n (k * j.val) := fun j => by
      have := eigen (N := n) k j
      rw [e1_ee] at this
      exact this
    rw [hZ]
    simp only [u1, sum_mul]
    rw [sum_comm, mul_sum]
    refine sum_congr rfl fun j _ => ?_
    push_cast
    linear_combination (2 * (α:ℂ) * v' j) * u2 j - (by
      rw [mul_sum]; exact sum_congr rfl fun i _ => by ring :
        (2 * (α:ℂ) * v' j) * ∑ i, e i * (ringK n i j : ℂ) = ∑ i, 2 * (α:ℂ) * (ringK n i j : ℂ) * v' j * e i)
  rw [s1, s2, s3, norm_mul, mul_pow, Complex.norm_real, Real.norm_eq_abs, sq_abs]
  unfold U2; ring

omit [NeZero n] in
/-- `4 sin²(πj/n) Ĉ²`. -/
noncomputable def sc (n j : ℕ) : ℝ := 4 * sin (π * j / n) ^ 2 * ringChat n j ^ 2

lemma ringChat_per (j m : ℕ) : ringChat n (m * n + j) = ringChat n j := by
  rw [ringChat_cc, ringChat_cc]
  refine sum_congr rfl fun r _ => ?_
  rw [show ((r:ℤ) * ((m * n + j : ℕ):ℤ)) = r * j + n * (r * m) by push_cast; ring, cc_per]

lemma sc_per (j m : ℕ) : sc n (m * n + j) = sc n j := by
  have n0 : (n:ℝ) ≠ 0 := Nat.cast_ne_zero.2 (NeZero.ne n)
  unfold sc
  rw [ringChat_per, show π * ((m * n + j : ℕ):ℝ) / n = π * j / n + m * π by push_cast; field_simp; ring, sin_add_nat_mul_pi, mul_pow, ← pow_mul,
    mul_comm m 2, pow_mul]
  norm_num

lemma ringChat_refl {j : ℕ} (hj : j ≤ n) : ringChat n (n - j) = ringChat n j := by
  rw [ringChat_cc, ringChat_cc]
  refine sum_congr rfl fun r _ => ?_
  rw [Nat.cast_sub hj, show ((r:ℤ) * ((n:ℤ) - j)) = -(r * j) + n * r by ring, cc_per]
  rw [cc_eq, cc_eq, ← cos_neg]; congr 2; push_cast; ring

lemma sc_refl {j : ℕ} (hj : j ≤ n) : sc n (n - j) = sc n j := by
  have n0 : (n:ℝ) ≠ 0 := Nat.cast_ne_zero.2 (NeZero.ne n)
  unfold sc
  rw [ringChat_refl hj, Nat.cast_sub hj, show π * ((n:ℝ) - j) / n = π - π * j / n by field_simp, sin_pi_sub]

lemma U2_refl (u : ZMod n → ℝ) {j : ℕ} (hj : j ≤ n) : U2 n u ((n - j : ℕ) : ℤ) = U2 n u j := by
  rw [← U2_neg u j, Nat.cast_sub hj, ← U2_per u (-(j:ℤ)) 1]; congr 1; ring

omit [NeZero n] in
/-- Bounds of `Ĉ` for `2j ≤ n`. -/
lemma chat_half {j : ℕ} (hj : 0 < j) (h2 : 2 * j ≤ n) : 0 < ringChat n j ∧ (j:ℝ) / n * ringChat n j ≤ 2 ∧
    2 * ((j:ℝ) / n) * ringChat n j ^ 2 ≤ ringChat n j + 12 := by
  have j0 : (0:ℝ) < j := by exact_mod_cast hj
  have n0 : (0:ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  have x0 : 0 < (j:ℝ) / n := by positivity
  have x1 : (j:ℝ) / n ≤ 1 / 2 := by rw [div_le_iff₀ n0]; have : (2:ℝ) * j ≤ n := by exact_mod_cast h2
                                    linarith
  have lo := ringC_hat_lower hj (by omega : j < n)
  have h := half_lt_ringC_bound
  have near := abs_le.1 (ringC_hat_near hj h2)
  generalize (j:ℝ) / n = x at *
  generalize ringChat n j = C at *
  have C0 : 0 < C := by linarith
  have e : x * (1 / (2 * x)) = 1 / 2 := by field_simp
  have b1 : x * C ≤ 1 / 2 + 3 * x := by nlinarith [mul_le_mul_of_nonneg_left near.2 x0.le]
  refine ⟨C0, by linarith, ?_⟩
  have b2 : 2 * x * C ^ 2 ≤ (1 + 6 * x) * C := by nlinarith
  have b3 : x * C ≤ 2 := by linarith
  nlinarith

lemma sc_bd (j : ℕ) : 0 ≤ sc n j ∧ sc n j ≤ 16 * π ^ 2 := by
  have pi0 := pi_pos
  refine ⟨by unfold sc; positivity, ?_⟩
  have half : ∀ j : ℕ, 2 * j ≤ n → sc n j ≤ 16 * π ^ 2 := fun j h2 => by
    rcases Nat.eq_zero_or_pos j with rfl | hj
    · unfold sc; simp; positivity
    obtain ⟨c0, c1, -⟩ := chat_half hj h2
    have n0 : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
    have y0 : 0 ≤ π * j / n := by positivity
    have s1 : sin (π * j / n) ≤ π * j / n := sin_le y0
    have s0 : 0 ≤ sin (π * j / n) := sin_nonneg_of_nonneg_of_le_pi y0 (by
      rw [div_le_iff₀ n0]; have : (2:ℝ) * j ≤ n := by exact_mod_cast h2
      nlinarith)
    have p : sin (π * j / n) * ringChat n j ≤ 2 * π := by
      refine (mul_le_mul_of_nonneg_right s1 c0.le).trans ?_
      calc π * j / n * ringChat n j = π * (j / n * ringChat n j) := by ring
        _ ≤ π * 2 := mul_le_mul_of_nonneg_left c1 pi0.le
        _ = _ := by ring
    have := pow_le_pow_left₀ (mul_nonneg s0 c0.le) p 2
    unfold sc; nlinarith
  have e : sc n j = sc n (j % n) := by
    conv_lhs => rw [← Nat.div_add_mod' j n]
    exact sc_per _ _
  have hj : j % n < n := Nat.mod_lt _ (NeZero.pos n)
  rw [e]
  rcases le_total (2 * (j % n)) n with h | h
  · exact half _ h
  · rw [← sc_refl hj.le]; exact half _ (by omega)

/-- **Step 3.** -/
theorem free_side (hα : 0 < α) (hM : 0 < M) (hκ : 0 ≤ κ) : ∃ C : ℝ, 0 ≤ C ∧ ∀ (g L : ℝ), JP α g M κ L → ∀ (n : ℕ) [NeZero n], 2 ≤ n →
    M * n ≤ L → L ≤ 2 * M * n → ∀ v' : ZMod n → ℝ, ∑ i, v' i = 0 → ∀ K : ℕ,
    ∑ k ∈ range K, 2 / L * (Sm L (pinTest L (Qr α n) v') k * (1 / A α M κ (freq L k))) ≤
      4 * π ^ 2 * ringQ (Qr α n) v' v' + C * ∑ i, v' i ^ 2 := by
  have pi0 := pi_pos
  set C₁ := 192 * π ^ 2 * α + 256 * π ^ 3 * κ * α / M + 256 * α ^ 2 with hC₁
  have C10 : 0 ≤ C₁ := by positivity
  refine ⟨C₁ / 2 + 128 * α ^ 2, by positivity, fun g L h n _ hn h1 h2 v' hv K => ?_⟩
  have L0 := h.hL
  have n0 : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
  set G : ℕ → ℝ := fun k => 2 / L * (Sm L (pinTest L (Qr α n) v') k * (1 / A α M κ (freq L k))) with hG
  set U : ℕ → ℝ := fun k => U2 n v' k with hU
  have U0 : ∀ k, 0 ≤ U k := fun k => U2_nonneg n v' k
  have Ge : ∀ k, G k = 8 * α ^ 2 / L * (sc n k * U k) * (1 / A α M κ (freq L k)) := fun k => by
    simp only [hG, hU]; rw [pin_modes L0 hn]; unfold sc; ring
  have A0 : ∀ k, 0 ≤ A α M κ (freq L k) := fun k => by unfold A; positivity
  have G0 : ∀ k, 0 ≤ G k := fun k => by
    rw [Ge]; have := (sc_bd (n := n) k).1; have := U0 k; have := A0 k; positivity
  have fp : ∀ k : ℕ, 0 < k → 0 < freq L k := fun k hk => by
    have : (0:ℝ) < k := by exact_mod_cast hk
    unfold freq; positivity
  -- high modes
  have high : ∀ k : ℕ, 0 < k → G k ≤ 64 * α ^ 2 * n / (k:ℝ) ^ 2 * U k := fun k hk => by
    have k0 : (0:ℝ) < k := by exact_mod_cast hk
    have a1 : 1 / A α M κ (freq L k) ≤ 1 / (M * freq L k ^ 2) := by
      refine one_div_le_one_div_of_le (by have := fp k hk; positivity) ?_
      unfold A; have := fp k hk
      have : 0 ≤ α / (2 * π) * |freq L k| / (1 + κ * |freq L k|) := by positivity
      linarith
    rw [Ge]
    calc _ ≤ 8 * α ^ 2 / L * (16 * π ^ 2 * U k) * (1 / (M * freq L k ^ 2)) := by
          have sb := (sc_bd (n := n) k).2; have := U0 k; have := A0 k
          gcongr
      _ = 32 * α ^ 2 * L / (M * (k:ℝ) ^ 2) * U k := by unfold freq; field_simp; ring
      _ ≤ 64 * α ^ 2 * n / (k:ℝ) ^ 2 * U k := by
          refine mul_le_mul_of_nonneg_right ?_ (U0 k)
          rw [div_le_div_iff₀ (by positivity) (by positivity)]
          have := mul_le_mul_of_nonneg_left h2 (by positivity : 0 ≤ 32 * α ^ 2 * (k:ℝ) ^ 2)
          linarith
  have high' : ∀ k : ℕ, 0 < k → n ≤ 2 * k → G k ≤ 256 * α ^ 2 / n * U k := fun k hk hk2 => by
    have k0 : (0:ℝ) < k := by exact_mod_cast hk
    refine (high k hk).trans (mul_le_mul_of_nonneg_right ?_ (U0 k))
    have : (n:ℝ) ≤ 2 * k := by exact_mod_cast hk2
    rw [div_le_div_iff₀ (by positivity) n0]
    have := mul_le_mul this this n0.le (by positivity)
    nlinarith [sq_nonneg α]
  -- low modes
  have low : ∀ j : ℕ, 0 < j → 2 * j ≤ n → G j ≤ (16 * π ^ 2 * α * ringChat n j + 192 * π ^ 2 * α + 256 * π ^ 3 * κ * α / M) / n * U j := fun j hj hj2 => by
    have j0 : (0:ℝ) < j := by exact_mod_cast hj
    have f0 := fp j hj
    obtain ⟨c0, c1, c2⟩ := chat_half hj hj2
    have a1 : 1 / A α M κ (freq L j) ≤ L / (α * j) + 2 * π * κ / α := by
      have : α / (2 * π) * freq L j / (1 + κ * freq L j) ≤ A α M κ (freq L j) := by
        unfold A; rw [abs_of_pos f0]; have : 0 ≤ M * freq L j ^ 2 := by positivity
        linarith
      refine (one_div_le_one_div_of_le (by positivity) this).trans (le_of_eq ?_)
      unfold freq; field_simp
    have s1 : sc n j ≤ 4 * π ^ 2 * ((j:ℝ) / n) ^ 2 * ringChat n j ^ 2 := by
      have y0 : 0 ≤ π * j / n := by positivity
      have : sin (π * j / n) ^ 2 ≤ (π * j / n) ^ 2 := by
        rw [← sq_abs (sin _)]
        exact pow_le_pow_left₀ (abs_nonneg _) ((abs_sin_le_abs (x := π * j / n)).trans_eq (abs_of_nonneg y0)) 2
      unfold sc
      calc _ ≤ 4 * (π * j / n) ^ 2 * ringChat n j ^ 2 := by gcongr
        _ = _ := by ring
    have s2 := (sc_bd (n := n) j).2
    have s0 := (sc_bd (n := n) j).1
    rw [Ge]
    have p1 : 8 * α ^ 2 / L * (sc n j * U j) * (1 / A α M κ (freq L j)) ≤ 8 * α ^ 2 / L * (sc n j * U j) * (L / (α * j) + 2 * π * κ / α) :=
      mul_le_mul_of_nonneg_left a1 (by have := U0 j; positivity)
    refine p1.trans ?_
    have e1 : 8 * α ^ 2 / L * (sc n j * U j) * (L / (α * j) + 2 * π * κ / α) = (8 * α / j * sc n j + 16 * π * κ * α / L * sc n j) * U j := by
      field_simp; ring
    rw [e1]
    refine mul_le_mul_of_nonneg_right ?_ (U0 j)
    have q1 : 8 * α / j * sc n j ≤ (16 * π ^ 2 * α * ringChat n j + 192 * π ^ 2 * α) / n := by
      calc _ ≤ 8 * α / j * (4 * π ^ 2 * ((j:ℝ) / n) ^ 2 * ringChat n j ^ 2) := mul_le_mul_of_nonneg_left s1 (by positivity)
        _ = 16 * π ^ 2 * α / n * (2 * ((j:ℝ) / n) * ringChat n j ^ 2) := by field_simp; ring
        _ ≤ 16 * π ^ 2 * α / n * (ringChat n j + 12) := mul_le_mul_of_nonneg_left c2 (by positivity)
        _ = _ := by ring
    have q2 : 16 * π * κ * α / L * sc n j ≤ 256 * π ^ 3 * κ * α / M / n := by
      calc _ ≤ 16 * π * κ * α / (M * n) * (16 * π ^ 2) := by gcongr
        _ = _ := by field_simp; ring
    calc _ ≤ (16 * π ^ 2 * α * ringChat n j + 192 * π ^ 2 * α) / n + 256 * π ^ 3 * κ * α / M / n := add_le_add q1 q2
      _ = _ := by ring
  -- pairs
  have pair : ∀ j ∈ Ico 1 n, G j + G (n - j) ≤ (16 * π ^ 2 * α * ringChat n j + C₁) / n * U j := by
    have half : ∀ j : ℕ, 0 < j → 2 * j ≤ n → G j + G (n - j) ≤ (16 * π ^ 2 * α * ringChat n j + C₁) / n * U j := fun j hj hj2 => by
      have a := low j hj hj2
      have b := high' (n - j) (by omega) (by omega)
      have : U (n - j) = U j := U2_refl v' (by omega)
      rw [this] at b
      refine (add_le_add a b).trans (le_of_eq ?_)
      rw [hC₁]; ring
    intro j hj
    rw [mem_Ico] at hj
    rcases le_total (2 * j) n with h' | h'
    · exact half j hj.1 h'
    · have := half (n - j) (by omega) (by omega)
      rw [Nat.sub_sub_self hj.2.le, ringChat_refl hj.2.le, show U (n - j) = U j from U2_refl v' hj.2.le] at this
      linarith
  have refl : ∑ j ∈ Ico 1 n, G (n - j) = ∑ j ∈ Ico 1 n, G j := by
    refine sum_nbij' (fun k => n - k) (fun k => n - k) ?_ ?_ ?_ ?_ fun _ _ => rfl
    · intro k hk; have := mem_Ico.1 hk; exact mem_Ico.2 (by omega)
    · intro k hk; have := mem_Ico.1 hk; exact mem_Ico.2 (by omega)
    · intro k hk; have := mem_Ico.1 hk; change n - (n - k) = k; omega
    · intro k hk; have := mem_Ico.1 hk; change n - (n - k) = k; omega
  have Gz : ∀ m, G (m * n) = 0 := fun m => by
    have : sc n (m * n) = 0 := by
      have := sc_per (n := n) 0 m
      rw [add_zero] at this
      rw [this]; unfold sc; simp
    rw [Ge, this]; ring
  have Uz : U 0 = 0 := U2_zero v' hv
  have pars : ∑ j ∈ range n, U j = n * ∑ i, v' i ^ 2 := U2_parseval v'
  have first : ∑ j ∈ range n, G j ≤ 4 * π ^ 2 * ringQ (Qr α n) v' v' + C₁ / 2 * ∑ i, v' i ^ 2 := by
    rw [range_eq_Ico, sum_eq_sum_Ico_succ_bot (NeZero.pos n), show G 0 = 0 by simpa using Gz 0, zero_add, zero_add]
    have t := sum_le_sum pair
    rw [sum_add_distrib, refl] at t
    have t2 : ∑ j ∈ Ico 1 n, (16 * π ^ 2 * α * ringChat n j + C₁) / n * U j = ∑ j ∈ range n, (16 * π ^ 2 * α * ringChat n j + C₁) / n * U j := by
      rw [range_eq_Ico, sum_eq_sum_Ico_succ_bot (NeZero.pos n), Uz, mul_zero, zero_add, zero_add]
    have t3 : ∑ j ∈ range n, (16 * π ^ 2 * α * ringChat n j + C₁) / n * U j =
        2 * (4 * π ^ 2 * ringQ (Qr α n) v' v') + C₁ * ∑ i, v' i ^ 2 := by
      rw [ringQ_apply, Qr_quad, ring_form_eq]
      have : ∑ i, v' i ^ 2 = 1 / n * ∑ j ∈ range n, U j := by rw [pars]; field_simp
      rw [this]
      simp only [mul_sum, ← sum_add_distrib]
      exact sum_congr rfl fun j _ => by simp only [hU]; ring
    linarith
  -- all blocks
  have blocks : ∀ m, ∑ j ∈ range n, G ((m + 1) * n + j) ≤ 64 * α ^ 2 * (1 / ((m:ℝ) + 1) ^ 2) * ∑ i, v' i ^ 2 := fun m => by
    have : ∀ j ∈ range n, G ((m + 1) * n + j) ≤ 64 * α ^ 2 * (1 / ((m:ℝ) + 1) ^ 2) / n * U j := fun j _ => by
      have kp : 0 < (m + 1) * n + j := by have := NeZero.pos n; positivity
      have u : U ((m + 1) * n + j) = U j := by
        have := U2_per v' (j:ℤ) ((m:ℤ) + 1)
        simp only [hU]; rw [← this]; congr 1; push_cast; ring
      have a := high _ kp
      rw [u] at a
      refine a.trans (mul_le_mul_of_nonneg_right ?_ (U0 j))
      have ge : ((m:ℝ) + 1) * n ≤ (((m + 1) * n + j : ℕ):ℝ) := by push_cast; linarith [(Nat.cast_nonneg j : (0:ℝ) ≤ j)]
      calc 64 * α ^ 2 * n / ((((m + 1) * n + j : ℕ):ℝ)) ^ 2 ≤ 64 * α ^ 2 * n / (((m:ℝ) + 1) * n) ^ 2 := by gcongr
        _ = _ := by field_simp
    refine (sum_le_sum this).trans (le_of_eq ?_)
    rw [← mul_sum, pars]; field_simp
  have V0 : 0 ≤ ∑ i, v' i ^ 2 := sum_nonneg fun i _ => sq_nonneg _
  have sub : ∑ k ∈ range K, G k ≤ ∑ k ∈ range ((K + 1) * n), G k := by
    refine sum_le_sum_of_subset_of_nonneg (range_mono ?_) fun k _ _ => G0 k
    exact (Nat.le_succ K).trans (Nat.le_mul_of_pos_right _ (NeZero.pos n))
  refine sub.trans ?_
  rw [sum_blocks, sum_range_succ', Nat.zero_mul]
  simp only [zero_add]
  have b2 : ∑ m ∈ range K, ∑ j ∈ range n, G ((m + 1) * n + j) ≤ 128 * α ^ 2 * ∑ i, v' i ^ 2 := by
    refine (sum_le_sum fun m _ => blocks m).trans ?_
    rw [← sum_mul, ← mul_sum]
    refine mul_le_mul_of_nonneg_right ?_ V0
    nlinarith [sum_sq_inv K, sq_nonneg α]
  linarith

end Schmid.Lat
