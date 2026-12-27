import Schmid.Reduce

/-!
# The family `h_{z,A}`: it dominates itself, and it dominates Villain functions

Self-domination makes it possible to raise the covariance level by level; the paper raises it once,
while the potentials are still cosines or Villain functions.
-/

namespace Schmid.Scale

open Finset Schmid.Kernel

lemma min_psd {ι : Type*} {g : ι → ℝ} (hg : ∀ x, 0 ≤ g x) : PSD fun x y => min (g x) (g y) :=
  PSD.of_sum_nonneg (fun i j => min_comm _ _) fun n φ c => by
    have := form_nonneg (univ : Finset (Fin n)) (fun i => g (φ i)) c (a := 0) fun k _ => hg _
    refine this.trans_eq ?_
    unfold form
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

lemma hfam_eq {z A : ℝ} (m : ℤ) :
    hfam z A m = (z * Real.exp (A / 2)) ^ m.natAbs * Real.exp (-A * (m:ℝ) ^ 2 / 2) := by
  have h : ((m.natAbs : ℕ) : ℝ) = |(m:ℝ)| := by rw [Nat.cast_natAbs]; push_cast; rfl
  rw [hfam, mul_pow, ← Real.exp_nat_mul, h, mul_assoc, ← Real.exp_add]; congr 2; ring

lemma hfam_pos {z : ℝ} (hz : 0 < z) (A : ℝ) (m : ℤ) : 0 < hfam z A m :=
  mul_pos (pow_pos hz _) (Real.exp_pos _)

/-- **`h_{z,A}` dominates itself** if `z ≤ e^{-A/2}`. -/
theorem hfam_self {z A : ℝ} (hz : 0 < z) (ht : z * Real.exp (A / 2) ≤ 1) :
    Dominates (hfam z A) (hfam z A) := by
  obtain ⟨t, htd⟩ : ∃ t, t = z * Real.exp (A / 2) := ⟨_, rfl⟩
  have t0 : 0 < t := by rw [htd]; exact mul_pos hz (Real.exp_pos _)
  rw [← htd] at ht
  have h := (parity_psd.mul (min_psd (g := fun p : ℤ => t ^ p.natAbs) fun p => (pow_pos t0 _).le)).mul
    (PSD.rankOne fun p : ℤ => Real.exp (-A * (p:ℝ) ^ 2 / 4))
  have e : (fun p r : ℤ => (if Even (p + r) then (1:ℝ) else 0) * min (t ^ p.natAbs) (t ^ r.natAbs) *
      (Real.exp (-A * (p:ℝ) ^ 2 / 4) * Real.exp (-A * (r:ℝ) ^ 2 / 4))) = dup (hfam z A) (hfam z A) := by
    funext p r
    unfold dup
    split_ifs with hp
    · obtain ⟨m, hm⟩ := hp
      obtain ⟨l, hl⟩ : ∃ l, l = m - r := ⟨_, rfl⟩
      have hp' : p = m + l := by omega
      have hr' : r = m - l := by omega
      subst hp'; subst hr'
      rw [show (m + l + (m - l)) / 2 = m by omega, show (m + l - (m - l)) / 2 = l by omega, one_mul,
        hfam_eq, hfam_eq, ← htd, ← Real.exp_add]
      have h1 : min (t ^ (m + l).natAbs) (t ^ (m - l).natAbs) = t ^ (m.natAbs + l.natAbs) := by
        rcases le_total (m + l).natAbs (m - l).natAbs with h | h
        · rw [min_eq_right (pow_le_pow_of_le_one t0.le ht h)]; congr 1; omega
        · rw [min_eq_left (pow_le_pow_of_le_one t0.le ht h)]; congr 1; omega
      rw [h1, pow_add, mul_mul_mul_comm, ← Real.exp_add]
      congr 2; push_cast; ring
    · simp
  rw [e] at h; exact h

lemma villain_eq_hfam (a : ℝ) : villain a = hfam (Real.exp (-a)) (2 * a) := by
  funext m
  rw [hfam_eq, ← Real.exp_add, show -a + 2 * a / 2 = 0 by ring, Real.exp_zero, one_pow, one_mul, villain]
  congr 1; ring

lemma villain_self (a : ℝ) : Dominates (villain a) (villain a) := villain_dominates le_rfl

lemma villain_pos (a : ℝ) (m : ℤ) : 0 < villain a m := Real.exp_pos _
lemma villain_even (a : ℝ) (m : ℤ) : villain a (-m) = villain a m := by simp [villain]

/-- Log-concavity. -/
lemma hfam_conc {z A : ℝ} (hz : 0 < z) (hA : 0 ≤ A) (ht : z * Real.exp (A / 2) ≤ 1) (k k' : ℤ)
    (h : k' + 1 ≤ k) : hfam z A k * hfam z A k' ≤ hfam z A (k - 1) * hfam z A (k' + 1) := by
  simp only [hfam_eq]
  have t0 : 0 < z * Real.exp (A / 2) := mul_pos hz (Real.exp_pos _)
  generalize z * Real.exp (A / 2) = t at *
  rw [mul_mul_mul_comm, mul_mul_mul_comm (t ^ (k - 1).natAbs), ← pow_add, ← pow_add, ← Real.exp_add,
    ← Real.exp_add]
  refine mul_le_mul (pow_le_pow_of_le_one t0.le ht (by omega)) (Real.exp_le_exp.2 ?_)
    (Real.exp_pos _).le (pow_pos t0 _).le
  have h' : ((k':ℝ)) + 1 ≤ k := by exact_mod_cast h
  push_cast; nlinarith

lemma hfam_curv {z A : ℝ} (hz : 0 < z) (ν : ℤ) (h : 1 ≤ ν) :
    hfam z A ν * hfam z A ν ≤ Real.exp A * (hfam z A (ν - 1) * hfam z A (ν + 1)) := by
  simp only [hfam_eq]
  have t0 : 0 < z * Real.exp (A / 2) := mul_pos hz (Real.exp_pos _)
  generalize z * Real.exp (A / 2) = t at *
  rw [mul_mul_mul_comm, mul_mul_mul_comm (t ^ (ν - 1).natAbs), ← pow_add, ← pow_add, ← Real.exp_add,
    ← Real.exp_add, mul_left_comm, ← Real.exp_add,
    show ν.natAbs + ν.natAbs = (ν - 1).natAbs + (ν + 1).natAbs by omega]
  apply le_of_eq; congr 2; push_cast; ring

lemma hasSum_geom {z : ℝ} (h0 : 0 ≤ z) (h1 : z < 1) :
    HasSum (fun m : ℤ => z ^ m.natAbs) ((1 + z) / (1 - z)) := by
  have g := hasSum_geometric_of_lt_one h0 h1
  have h2 : HasSum (fun n : ℕ => z ^ (-((n:ℤ) + 1)).natAbs) (z * (1 - z)⁻¹) := by
    refine (g.mul_left z).congr_fun fun n => ?_
    rw [show (-((n:ℤ) + 1)).natAbs = n + 1 by omega, pow_succ]; ring
  have h3 := HasSum.of_nat_of_neg_add_one (f := fun m : ℤ => z ^ m.natAbs) (by simpa using g) h2
  have : (1 - z) ≠ 0 := by linarith
  convert h3 using 1; field_simp

lemma hfam_le_geom {z A : ℝ} (hz : 0 < z) (hA : 0 ≤ A) (m : ℤ) : hfam z A m ≤ z ^ m.natAbs := by
  refine mul_le_of_le_one_right (pow_pos hz _).le (Real.exp_le_one_iff.2 ?_)
  have h : |(m:ℝ)| ≤ (m:ℝ) ^ 2 := by
    have : |m| ≤ m ^ 2 := by rw [← sq_abs]; nlinarith [abs_nonneg m, Int.one_le_abs (z := m), abs_eq_zero (a := m), sq_nonneg (|m| - 1), (le_or_gt |m| 0).imp id (fun h : 0 < |m| => (by omega : 1 ≤ |m|))]
    exact_mod_cast this
  nlinarith

lemma hfam_summable {z A : ℝ} (hz : 0 < z) (h1 : z < 1) (hA : 0 ≤ A) : Summable (hfam z A) :=
  Summable.of_nonneg_of_le (fun m => (hfam_pos hz A m).le) (hfam_le_geom hz hA)
    (hasSum_geom hz.le h1).summable

lemma hfam_tsum_le {z A : ℝ} (hz : 0 < z) (h1 : z ≤ 1 / 4) (hA : 0 ≤ A) :
    ∑' m, hfam z A m ≤ 1 + 8 / 3 * z := by
  have h1' : z < 1 := by linarith
  refine ((hfam_summable hz h1' hA).tsum_le_tsum (hfam_le_geom hz hA) (hasSum_geom hz.le h1').summable).trans ?_
  rw [(hasSum_geom hz.le h1').tsum_eq, div_le_iff₀ (by linarith)]
  nlinarith

lemma villain_summable {a : ℝ} (ha : 0 < a) : Summable (villain a) := by
  rw [villain_eq_hfam]
  exact hfam_summable (Real.exp_pos _) (Real.exp_lt_one_iff.2 (by linarith)) (by linarith)

/-- **(2.1)** and the order: under (H) with constant `K`, `f` dominates `e^{-a m²}` if
`3 √K e^{-a} ≤ 1`. -/
theorem dominates_villain {f : ℤ → ℝ} {k a : ℝ} (fpos : ∀ m, 0 < f m) (ef : ∀ m, f (-m) = f m)
    (hk : 0 ≤ k) (hf : ∀ m : ℤ, 1 ≤ m → f m ^ 2 ≤ Real.exp (2 * k) * (f (m - 1) * f (m + 1)))
    (hf0 : f 0 ^ 2 ≤ Real.exp (2 * k) * f 1 ^ 2) (ha : 3 * Real.exp (k - a) ≤ 1) :
    Dominates f (villain a) := by
  have hall : ∀ m : ℤ, f m ^ 2 ≤ Real.exp (2 * k) * (f (m - 1) * f (m + 1)) := by
    intro m
    rcases lt_trichotomy m 0 with h | h | h
    · have := hf (-m) (by omega)
      rw [ef, show -m - 1 = -(m + 1) by ring, show -m + 1 = -(m - 1) by ring, ef, ef] at this
      linarith
    · subst h
      rw [show (0:ℤ) - 1 = -1 by norm_num, ef, zero_add]; rw [pow_two (f 1)] at hf0; exact hf0
    · exact hf m (by omega)
  have hlog : ∀ m : ℤ, -(2 * k) ≤ Real.log (f (m + 1)) + Real.log (f (m - 1)) - 2 * Real.log (f m) := by
    intro m
    have := Real.log_le_log (pow_pos (fpos m) 2) (hall m)
    rw [Real.log_mul (Real.exp_pos _).ne' (mul_pos (fpos _) (fpos _)).ne', Real.log_exp,
      Real.log_mul (fpos _).ne' (fpos _).ne', Real.log_pow] at this
    push_cast at this; linarith
  have hρ : ∀ (l : ℕ) (m : ℤ), 1 ≤ l →
      f m ^ 2 ≤ Real.exp (k * (l:ℝ) ^ 2) ^ 2 * (f (m - l) * f (m + l)) := by
    intro l m _
    have h := symm_diff_bound (φ := fun m => Real.log (f m)) (A := 2 * k) (ℓ := k) (by linarith) le_rfl
      (hlog 0) (fun m _ => hlog m) m l
    rw [← Real.exp_nat_mul]
    have h2 : Real.log (f m ^ 2) ≤ Real.log (Real.exp (((2:ℕ):ℝ) * (k * (l:ℝ) ^ 2)) * (f (m - l) * f (m + l))) := by
      rw [Real.log_mul (Real.exp_pos _).ne' (mul_pos (fpos _) (fpos _)).ne', Real.log_exp,
        Real.log_mul (fpos _).ne' (fpos _).ne', Real.log_pow]
      push_cast; linarith
    exact (Real.log_le_log_iff (pow_pos (fpos m) 2)
      (mul_pos (Real.exp_pos _) (mul_pos (fpos _) (fpos _)))).1 h2
  have term : ∀ l : ℕ, villain a ((l:ℤ) + 1) * Real.exp (k * ((l + 1 : ℕ):ℝ) ^ 2) ≤ (1/3 : ℝ) * (1/3) ^ l := by
    intro l
    have hl : (0:ℝ) ≤ l := Nat.cast_nonneg l
    have hka : k - a ≤ 0 := by
      by_contra h; push Not at h
      have := Real.add_one_le_exp (k - a); linarith
    rw [villain, ← Real.exp_add]
    calc _ ≤ Real.exp ((l + 1 : ℕ) * (k - a)) := by
          apply Real.exp_le_exp.2; push_cast
          nlinarith [mul_nonneg (mul_nonneg (by linarith : (0:ℝ) ≤ l + 1) hl) (sub_nonneg.2 hka)]
      _ = Real.exp (k - a) ^ (l + 1) := by rw [Real.exp_nat_mul]
      _ ≤ (1/3) ^ (l + 1) := pow_le_pow_left₀ (Real.exp_pos _).le (by linarith) _
      _ = _ := by rw [pow_succ]; ring
  have gs : HasSum (fun l : ℕ => (1/3 : ℝ) * (1/3) ^ l) (1/2) := by
    have h := (hasSum_geometric_of_lt_one (r := (1/3 : ℝ)) (by norm_num) (by norm_num)).mul_left (1/3)
    rwa [show (1/3 : ℝ) * (1 - 1/3)⁻¹ = 1/2 by norm_num] at h
  have hs : Summable fun l : ℕ => villain a ((l:ℤ) + 1) * Real.exp (k * ((l + 1 : ℕ):ℝ) ^ 2) :=
    Summable.of_nonneg_of_le (fun l => (mul_pos (villain_pos _ _) (Real.exp_pos _)).le) term gs.summable
  refine dominates_of_order (fun l => Real.exp (k * (l:ℝ) ^ 2)) fpos (fun m => (villain_pos a m).le)
    (villain_even a) (fun l => Real.exp_pos _) hρ hs ?_
  have := hs.tsum_le_tsum term gs.summable
  rw [gs.tsum_eq] at this
  rw [show villain a 0 = 1 by simp [villain]]
  linarith

end Schmid.Scale
