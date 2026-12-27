import Schmid.PSD
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Complex.Norm

/-!
# Finite identities for the logarithmic kernel

* `reparam_identity` : the exact identity (6.1), including the diagonal term `∑ u_k² a(x_k)`;
* `moebius_chord`, `moebius_log` : `K_f = 0` for Moebius maps of the circle;
* `tent_psd`, `logT_lower` : the matrix `T` of Lemma 3.1 satisfies `T ≥ (1 - log 2) 1`.
-/

namespace Schmid
open Finset

/-- **Identity (6.1).**  For neutral `u`, any symmetric kernel `Λ` off the diagonal, and
`K_{kl} = Λ'_{kl} - Λ_{kl} + a_k/2 + a_l/2` (all `k ≠ l`):
`∑_{k≠l} u_k u_l Λ'_{kl} = ∑_{k≠l} u_k u_l (Λ_{kl} + K_{kl}) + ∑_k u_k² a_k`. -/
theorem reparam_identity {ι : Type*} [Fintype ι] [DecidableEq ι] (u a : ι → ℝ)
    (hu : ∑ k, u k = 0) (Λ Λ' K : ι → ι → ℝ)
    (hK : ∀ k l, k ≠ l → K k l = Λ' k l - Λ k l + a k / 2 + a l / 2) :
    ∑ k, ∑ l ∈ univ.erase k, u k * u l * Λ' k l =
      ∑ k, ∑ l ∈ univ.erase k, u k * u l * (Λ k l + K k l) + ∑ k, u k ^ 2 * a k := by
  have rest : ∀ k, ∑ l ∈ univ.erase k, u l = -u k := fun k => by
    have := Finset.add_sum_erase univ u (mem_univ k); linarith
  have h1 : ∑ k, ∑ l ∈ univ.erase k, u k * u l * (Λ k l + K k l) =
      ∑ k, ∑ l ∈ univ.erase k, u k * u l * Λ' k l
      + (∑ k, ∑ l ∈ univ.erase k, u k * u l * (a k / 2)
        + ∑ k, ∑ l ∈ univ.erase k, u k * u l * (a l / 2)) := by
    simp only [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l hl => ?_
    rw [hK k l (Finset.ne_of_mem_erase hl).symm]; ring
  have h2 : ∑ k, ∑ l ∈ univ.erase k, u k * u l * (a k / 2) = -(1/2) * ∑ k, u k ^ 2 * a k := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [show ∑ l ∈ univ.erase k, u k * u l * (a k / 2)
        = (u k * (a k / 2)) * ∑ l ∈ univ.erase k, u l by
      rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun _ _ => by ring, rest]; ring
  have h3 : ∑ k, ∑ l ∈ univ.erase k, u k * u l * (a l / 2) =
      ∑ k, ∑ l ∈ univ.erase k, u k * u l * (a k / 2) := by
    have : ∀ k (F : ι → ℝ), ∑ l ∈ univ.erase k, F l = ∑ l, if l ≠ k then F l else 0 := fun k F => by
      rw [← Finset.sum_filter]; congr 1; ext; simp
    simp only [this]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => ?_
    by_cases h : k = l
    · simp [h]
    · simp only [ne_eq, h, Ne.symm h, not_false_eq_true, ite_true]; ring
  rw [h1, h3, h2]; ring

/-- Chord lengths under the disc automorphism `z ↦ (z - w)/(1 - w̄ z)`:
`|f z - f z'| = |z - z'| (1 - |w|²)/(|1 - w̄z| |1 - w̄z'|)`. -/
theorem moebius_chord {w z z' : ℂ} (hw : ‖w‖ < 1)
    (hz : 1 - (starRingEnd ℂ) w * z ≠ 0) (hz' : 1 - (starRingEnd ℂ) w * z' ≠ 0) :
    ‖(z - w) / (1 - (starRingEnd ℂ) w * z) - (z' - w) / (1 - (starRingEnd ℂ) w * z')‖ =
      ‖z - z'‖ * ((1 - ‖w‖ ^ 2) /
        (‖1 - (starRingEnd ℂ) w * z‖ * ‖1 - (starRingEnd ℂ) w * z'‖)) := by
  have e : (z - w) / (1 - (starRingEnd ℂ) w * z) - (z' - w) / (1 - (starRingEnd ℂ) w * z') =
      (z - z') * ((1 - w * (starRingEnd ℂ) w) /
        ((1 - (starRingEnd ℂ) w * z) * (1 - (starRingEnd ℂ) w * z'))) := by
    rw [div_sub_div _ _ hz hz', mul_div_assoc', div_left_inj' (mul_ne_zero hz hz')]; ring
  have h : (1 - w * (starRingEnd ℂ) w) = ((1 - ‖w‖ ^ 2 : ℝ) : ℂ) := by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq]; push_cast; ring
  have hp : 0 ≤ 1 - ‖w‖ ^ 2 := by nlinarith [norm_nonneg w]
  rw [e, norm_mul, norm_div, norm_mul, h, Complex.norm_real, Real.norm_of_nonneg hp]

/-- `K_f = 0` for Moebius maps: with `a(z) = log((1-|w|²)/|1-w̄z|²)` (`= log f'` on the circle)
one has `-log|f z - f z'| = -log|z - z'| - a(z)/2 - a(z')/2`. -/
theorem moebius_log {w z z' : ℂ} (hw : ‖w‖ < 1) (hne : z ≠ z')
    (hz : 1 - (starRingEnd ℂ) w * z ≠ 0) (hz' : 1 - (starRingEnd ℂ) w * z' ≠ 0) :
    -Real.log ‖(z - w) / (1 - (starRingEnd ℂ) w * z) - (z' - w) / (1 - (starRingEnd ℂ) w * z')‖ =
      -Real.log ‖z - z'‖
        - Real.log ((1 - ‖w‖ ^ 2) / ‖1 - (starRingEnd ℂ) w * z‖ ^ 2) / 2
        - Real.log ((1 - ‖w‖ ^ 2) / ‖1 - (starRingEnd ℂ) w * z'‖ ^ 2) / 2 := by
  have hp : (1 - ‖w‖ ^ 2) ≠ 0 := by nlinarith [norm_nonneg w]
  have n1 := norm_ne_zero_iff.2 hz
  have n2 := norm_ne_zero_iff.2 hz'
  have n3 := norm_ne_zero_iff.2 (sub_ne_zero.2 hne)
  rw [moebius_chord hw hz hz', Real.log_mul n3 (div_ne_zero hp (mul_ne_zero n1 n2)),
    Real.log_div hp (mul_ne_zero n1 n2), Real.log_mul n1 n2,
    Real.log_div hp (pow_ne_zero _ n1), Real.log_div hp (pow_ne_zero _ n2),
    Real.log_pow, Real.log_pow]
  push_cast; ring

/-! ### The matrix `T` of Lemma 3.1 -/

/-- Tent functions are Gram kernels. -/
lemma tent_psd (n : ℕ) : PSD fun x y : ℤ => max ((n:ℝ) - |((x - y : ℤ) : ℝ)|) 0 := by
  refine PSD.hasSum (σ := ℤ) (L := fun k x y =>
    (if x ∈ Ico k (k + n) then (1:ℝ) else 0) * (if y ∈ Ico k (k + n) then (1:ℝ) else 0))
    (fun k => PSD.rankOne _) fun x y => ?_
  have h : ∀ k : ℤ, (if x ∈ Ico k (k + n) then (1:ℝ) else 0) *
      (if y ∈ Ico k (k + n) then (1:ℝ) else 0) =
      if k ∈ Ioc (max x y - n) (min x y) then 1 else 0 := fun k => by
    simp only [mem_Ico, mem_Ioc]; split_ifs <;> first | omega | simp
  simp only [h]
  have : HasSum (fun k : ℤ => if k ∈ Ioc (max x y - n) (min x y) then (1:ℝ) else 0) _ :=
    hasSum_sum_of_ne_finset_zero (f := fun k : ℤ =>
    if k ∈ Ioc (max x y - n) (min x y) then (1:ℝ) else 0) (s := Ioc (max x y - n) (min x y))
    fun k hk => by simp [hk]
  convert this using 1
  rw [Finset.sum_ite_mem, Finset.inter_self, Finset.sum_const, Int.card_Ioc, nsmul_eq_mul, mul_one]
  rcases le_total x y with hxy | hxy
  · rw [max_eq_right hxy, min_eq_left hxy, abs_of_nonpos (by exact_mod_cast (by omega : x - y ≤ 0))]
    rcases le_total 0 ((n:ℤ) - (y - x)) with hn | hn
    · rw [max_eq_left (by have : (0:ℝ) ≤ ((n:ℤ) - (y - x) : ℤ) := by exact_mod_cast hn
                          push_cast at this ⊢; linarith)]
      have : ((x - (y - n)).toNat : ℤ) = n - (y - x) := by omega
      have : ((x - (y - n)).toNat : ℝ) = ((n - (y - x) : ℤ) : ℝ) := by exact_mod_cast this
      rw [this]; push_cast; ring
    · rw [max_eq_right (by have : (((n:ℤ) - (y - x) : ℤ) : ℝ) ≤ 0 := by exact_mod_cast hn
                           push_cast at this ⊢; linarith)]
      have : (x - (y - n)).toNat = 0 := by omega
      rw [this]; simp
  · rw [max_eq_left hxy, min_eq_right hxy, abs_of_nonneg (by exact_mod_cast (by omega : 0 ≤ x - y))]
    rcases le_total 0 ((n:ℤ) - (x - y)) with hn | hn
    · rw [max_eq_left (by have : (0:ℝ) ≤ ((n:ℤ) - (x - y) : ℤ) := by exact_mod_cast hn
                          push_cast at this ⊢; linarith)]
      have : ((y - (x - n)).toNat : ℤ) = n - (x - y) := by omega
      have : ((y - (x - n)).toNat : ℝ) = ((n - (x - y) : ℤ) : ℝ) := by exact_mod_cast this
      rw [this]; push_cast; ring
    · rw [max_eq_right (by have : (((n:ℤ) - (x - y) : ℤ) : ℝ) ≤ 0 := by exact_mod_cast hn
                           push_cast at this ⊢; linarith)]
      have : (y - (x - n)).toNat = 0 := by omega
      rw [this]; simp

/-- Discrete Taylor formula: a sequence vanishing from `b` on is a combination of tents. -/
lemma tent_expansion (f : ℕ → ℝ) (b : ℕ) (h0 : ∀ j, b ≤ j → f j = 0) (j : ℕ) :
    f j = ∑ n ∈ range b, (f n - 2 * f (n + 1) + f (n + 2)) * max ((n:ℝ) + 1 - j) 0 := by
  induction b generalizing f j with
  | zero => simp [h0 j (Nat.zero_le _)]
  | succ b ih =>
    -- subtract the last tent
    have hb1 := h0 (b + 1) le_rfl
    have hb2 := h0 (b + 2) (by omega)
    let g : ℕ → ℝ := fun i => f i - f b * max ((b:ℝ) + 1 - i) 0
    have hg : ∀ i, b ≤ i → g i = 0 := by
      intro i hi
      rcases Nat.eq_or_lt_of_le hi with rfl | hi
      · simp [g]
      · have : (b:ℝ) + 1 ≤ i := by exact_mod_cast hi
        simp only [g]; rw [h0 i hi, max_eq_right (by linarith)]; ring
    have := ih g hg j
    have hd : ∀ n ∈ range b, g n - 2 * g (n + 1) + g (n + 2) = f n - 2 * f (n + 1) + f (n + 2) := by
      intro n hn
      have hn := mem_range.1 hn
      have h1 : (n:ℝ) + 1 ≤ b := by exact_mod_cast hn
      simp only [g]; push_cast
      rw [max_eq_left (by linarith), max_eq_left (by linarith), max_eq_left (by linarith)]; ring
    rw [Finset.sum_range_succ, hb1, hb2]
    rw [Finset.sum_congr rfl fun n hn => by rw [hd n hn]] at this
    simp only [g] at this
    linarith

/-- The sequence `t_0 = 1 + log b`, `t_j = log (b/j)` for `1 ≤ j ≤ b`, `t_j = 0` beyond. -/
noncomputable def tT (b j : ℕ) : ℝ :=
  if j = 0 then 1 + Real.log b else if j ≤ b then Real.log (b / j) else 0

lemma tT_succ {b j : ℕ} (hj : j + 1 ≤ b) : tT b (j + 1) = Real.log b - Real.log (j + 1) := by
  have h1 : ((j + 1 : ℕ) : ℝ) ≠ 0 := by positivity
  have h2 : (b:ℝ) ≠ 0 := by have : 0 < b := by omega
                            positivity
  rw [tT, ite_eq_right (by omega), ite_eq_left hj, Real.log_div h2 h1]; push_cast; ring

/-- **`T ≥ (1 - log 2) 1`** on `ℤ` (so on every finite set of positions), for `b ≥ 2`. -/
theorem logT_lower {b : ℕ} (hb : 2 ≤ b) :
    PSD fun x y : ℤ => tT b (x - y).natAbs - (1 - Real.log 2) * (if x = y then 1 else 0) := by
  have hz : ∀ j, b ≤ j → tT b j = 0 := by
    intro j hj
    rcases Nat.eq_or_lt_of_le hj with rfl | hj
    · have : (b:ℝ) ≠ 0 := by positivity
      rw [tT, ite_eq_right (by omega), ite_eq_left le_rfl, div_self this, Real.log_one]
    · rw [tT, ite_eq_right (by omega), ite_eq_right (by omega)]
  let c : ℕ → ℝ := fun n => tT b n - 2 * tT b (n + 1) + tT b (n + 2)
  have c0 : c 0 = 1 - Real.log 2 := by
    simp only [c]
    rw [tT_succ (j := 0) (by omega), tT_succ (j := 1) (by omega), tT, ite_eq_left rfl]
    norm_num; ring
  have cpos : ∀ n ∈ range b, 1 ≤ n → 0 ≤ c n := by
    intro n hn hn1
    have hn := mem_range.1 hn
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    have p1 : (0:ℝ) < m + 1 := by positivity
    simp only [c]
    rw [tT_succ (by omega), tT_succ (j := m + 1) (by omega)]
    have main : Real.log (m + 1) + Real.log (m + 3) ≤ 2 * Real.log (m + 2) := by
      rw [← Real.log_mul (by positivity) (by positivity),
        show (2:ℝ) * Real.log (m + 2) = Real.log ((m + 2) ^ 2) by rw [Real.log_pow]; norm_num]
      exact Real.log_le_log (by positivity) (by nlinarith)
    by_cases hb' : m + 3 ≤ b
    · rw [tT_succ (j := m + 2) (by omega)]; push_cast
      rw [show (m:ℝ) + 1 + 1 = m + 2 by ring, show (m:ℝ) + 2 + 1 = m + 3 by ring]; linarith
    · obtain rfl : b = m + 2 := by omega
      rw [hz (m + 1 + 2) (by omega)]; push_cast
      rw [show (m:ℝ) + 1 + 1 = m + 2 by ring]
      have : Real.log (m + 1) ≤ Real.log (m + 2) := Real.log_le_log p1 (by linarith)
      linarith
  have key : PSD fun x y : ℤ => ∑ n ∈ range b, (if n = 0 then 0 else c n) *
      max (((n + 1 : ℕ):ℝ) - |((x - y : ℤ) : ℝ)|) 0 := by
    refine PSD.hasSum (σ := range b) (L := fun n x y => (if (n:ℕ) = 0 then 0 else c n) *
      max ((((n:ℕ) + 1 : ℕ):ℝ) - |((x - y : ℤ) : ℝ)|) 0) (fun n => (tent_psd _).smul ?_)
      fun x y => ?_
    · split_ifs with h
      · exact le_rfl
      · exact cpos n n.2 (by omega)
    · rw [← Finset.sum_coe_sort (range b)]; exact hasSum_fintype _
  convert key using 3 with x y
  have e := tent_expansion (tT b) b hz (x - y).natAbs
  have cast : (((x - y).natAbs : ℕ) : ℝ) = |((x - y : ℤ) : ℝ)| := by
    rw [Nat.cast_natAbs, Int.cast_abs]
  rw [cast] at e
  have h0 : (0:ℕ) ∈ range b := mem_range.2 (by omega)
  rw [e, ← Finset.add_sum_erase _ _ h0, ← Finset.add_sum_erase (range b) (fun n =>
    (if n = 0 then 0 else c n) * max (((n + 1 : ℕ):ℝ) - |((x - y : ℤ) : ℝ)|) 0) h0]
  have h1 : max (((0:ℕ):ℝ) + 1 - |((x - y : ℤ) : ℝ)|) 0 = if x = y then 1 else 0 := by
    split_ifs with h
    · subst h; simp
    · have : (1:ℝ) ≤ |((x - y : ℤ) : ℝ)| := by
        rw [← Int.cast_abs]; exact_mod_cast Int.one_le_abs (sub_ne_zero.2 h)
      exact max_eq_right (by push_cast at this ⊢; linarith)
  have h2 : ∑ n ∈ (range b).erase 0, (if n = 0 then 0 else c n) *
        max (((n + 1 : ℕ):ℝ) - |((x - y : ℤ) : ℝ)|) 0 =
      ∑ n ∈ (range b).erase 0, (tT b n - 2 * tT b (n + 1) + tT b (n + 2)) *
        max ((n:ℝ) + 1 - |((x - y : ℤ) : ℝ)|) 0 :=
    Finset.sum_congr rfl fun n hn => by
      rw [ite_eq_right (Finset.ne_of_mem_erase hn)]; push_cast; rfl
  have h3 : tT b 0 - 2 * tT b (0 + 1) + tT b (0 + 2) = 1 - Real.log 2 := c0
  rw [h1, h2, h3, ite_eq_left (rfl : (0:ℕ) = 0)]; ring

end Schmid

