import Schmid.ScaleInterface
import Schmid.TestCells
import Schmid.Winding
import Schmid.PinEnergy

/-!
# Theorem 9.5, step 4: the dual ring in the coordinate `x`

`n` pins at the times `t_j = j - n/2` of a circle of length `n`; `x = Xc n ℓ t` is the inverse of the coordinate `tm`.
`ring_chain` : for `j ≠ 0` the kernel `C_n` is the kernel of a chain on `R` cells, up to functions of one variable.
`chain_form` : on neutral charges the form of `C_n` is that of `chainK R` with diagonal `Dk`; no smooth part.
`Dk_abs`     : `|D_k| ≤ 1 + log(16 π c N²)` on the window `1/(4N) ≤ x ≤ 1 - 1/(4N)`.
-/

namespace Schmid.Disc

open Finset Real Schmid.Kernel Schmid.Scale

/-- Inverse of `tm L (L/(πℓ))`, `L = n`. -/
noncomputable def Xc (n ℓ t : ℝ) : ℝ := 1 / 2 + arctan (n / (π * ℓ) * tan (π * t / n)) / π

section coord
variable {n ℓ t t' : ℝ}

lemma phi_mem (hn : 0 < n) (h : |t| < n / 2) : -(π / 2) < π * t / n ∧ π * t / n < π / 2 := by
  have pi0 := pi_pos
  obtain ⟨a, b⟩ := abs_lt.1 h
  constructor
  · rw [lt_div_iff₀ hn]; nlinarith
  · rw [div_lt_iff₀ hn]; nlinarith

lemma Xc_mem (n ℓ t : ℝ) : 0 < Xc n ℓ t ∧ Xc n ℓ t < 1 := by
  have pi0 := pi_pos
  have a := arctan_lt_pi_div_two (n / (π * ℓ) * tan (π * t / n))
  have b := neg_pi_div_two_lt_arctan (n / (π * ℓ) * tan (π * t / n))
  have a' : arctan (n / (π * ℓ) * tan (π * t / n)) / π < 1 / 2 := by rw [div_lt_iff₀ pi0]; linarith
  have b' : -(1 / 2) < arctan (n / (π * ℓ) * tan (π * t / n)) / π := by rw [lt_div_iff₀ pi0]; linarith
  unfold Xc; constructor <;> linarith

lemma pi_Xc (n ℓ t : ℝ) : π * Xc n ℓ t = π / 2 + arctan (n / (π * ℓ) * tan (π * t / n)) := by
  have pi0 := pi_pos
  unfold Xc; field_simp

lemma sin_Xc (n ℓ t : ℝ) : sin (π * Xc n ℓ t) = cos (arctan (n / (π * ℓ) * tan (π * t / n))) := by
  rw [pi_Xc, add_comm, sin_add_pi_div_two]

lemma tm_Xc (hn : 0 < n) (hℓ : 0 < ℓ) (h : |t| < n / 2) : tm n (n / (π * ℓ)) (Xc n ℓ t) = t := by
  have pi0 := pi_pos
  have B0 : 0 < n / (π * ℓ) := by positivity
  obtain ⟨a, b⟩ := phi_mem hn h
  unfold tm
  rw [sin_Xc, pi_Xc, add_comm, cos_add_pi_div_two]
  have c0 := cos_arctan_pos (n / (π * ℓ) * tan (π * t / n))
  have e : -sin (arctan (n / (π * ℓ) * tan (π * t / n))) / (n / (π * ℓ) * cos (arctan (n / (π * ℓ) * tan (π * t / n)))) = -tan (π * t / n) := by
    have := tan_arctan (n / (π * ℓ) * tan (π * t / n))
    rw [tan_eq_sin_div_cos, div_eq_iff c0.ne'] at this
    rw [this]; field_simp
  rw [e, arctan_neg, arctan_tan a b]; field_simp

lemma B_ge (hℓ : 0 < ℓ) (h4 : 4 * ℓ ≤ n) : 1 ≤ n / (π * ℓ) := by
  have := pi_pos
  rw [le_div_iff₀ (by positivity)]; nlinarith [Real.pi_le_four]

/-- Time differences from `x`-differences. -/
lemma t_ge (hℓ : 0 < ℓ) (h4 : 4 * ℓ ≤ n) (h : |t| < n / 2) {x : ℝ} (hx : 0 < x) (hxt : x ≤ Xc n ℓ t) :
    π * ℓ * (Xc n ℓ t - x) ≤ t - tm n (n / (π * ℓ)) x := by
  have hn : 0 < n := by linarith
  have := tm_ge hn (B_ge hℓ h4) hx hxt (Xc_mem n ℓ t).2
  rwa [tm_Xc hn hℓ h, show n / (n / (π * ℓ)) = π * ℓ by field_simp] at this

lemma t_ge' (hℓ : 0 < ℓ) (h4 : 4 * ℓ ≤ n) (h : |t| < n / 2) {x : ℝ} (hx : x < 1) (hxt : Xc n ℓ t ≤ x) :
    π * ℓ * (x - Xc n ℓ t) ≤ tm n (n / (π * ℓ)) x - t := by
  have hn : 0 < n := by linarith
  have := tm_ge hn (B_ge hℓ h4) (Xc_mem n ℓ t).1 hxt hx
  rwa [tm_Xc hn hℓ h, show n / (n / (π * ℓ)) = π * ℓ by field_simp] at this

lemma Xc_mono (hℓ : 0 < ℓ) (h4 : 4 * ℓ ≤ n) (h : |t| < n / 2) (h' : |t'| < n / 2) (htt : t < t') : Xc n ℓ t < Xc n ℓ t' := by
  by_contra hc
  push Not at hc
  have := t_ge hℓ h4 h (Xc_mem n ℓ t').1 hc
  rw [tm_Xc (by linarith) hℓ h'] at this
  have : 0 ≤ π * ℓ * (Xc n ℓ t - Xc n ℓ t') := mul_nonneg (by positivity) (by linarith)
  linarith

lemma t_le (hℓ : 0 < ℓ) (h4 : 4 * ℓ ≤ n) (h : |t| < n / 2) (h' : |t'| < n / 2) (htt : t ≤ t') {δ : ℝ} (hδ : 0 < δ)
    (hs : ∀ z, Xc n ℓ t ≤ z → z ≤ Xc n ℓ t' → δ ≤ sin (π * z) ^ 2) : t' - t ≤ π * ℓ / δ * (Xc n ℓ t' - Xc n ℓ t) := by
  have hn : 0 < n := by linarith
  have m : Xc n ℓ t ≤ Xc n ℓ t' := by
    rcases htt.eq_or_lt with e | e
    · rw [e]
    · exact (Xc_mono hℓ h4 h h' e).le
  have := tm_le hn (B_ge hℓ h4) hδ (Xc_mem n ℓ t).1 m (Xc_mem n ℓ t').2 hs
  rwa [tm_Xc hn hℓ h, tm_Xc hn hℓ h', show n / (n / (π * ℓ)) = π * ℓ by field_simp] at this

/-- `cos φ / cos θ`. -/
noncomputable def Pq (n ℓ t : ℝ) : ℝ := cos (π * t / n) / sin (π * Xc n ℓ t)

lemma Pq_pos (hn : 0 < n) (h : |t| < n / 2) : 0 < Pq n ℓ t := by
  obtain ⟨a, b⟩ := phi_mem hn h
  unfold Pq; rw [sin_Xc]
  exact div_pos (cos_pos_of_mem_Ioo ⟨a, b⟩) (cos_arctan_pos _)

/-- Chords in the two coordinates. -/
lemma chord (hn : 0 < n) (hℓ : 0 < ℓ) (h : |t| < n / 2) (h' : |t'| < n / 2) :
    n * sin (π * (t - t') / n) = Pq n ℓ t * Pq n ℓ t' * (π * ℓ) * sin (π * (Xc n ℓ t - Xc n ℓ t')) := by
  have pi0 := pi_pos
  obtain ⟨a, b⟩ := phi_mem hn h
  obtain ⟨a', b'⟩ := phi_mem hn h'
  have c0 := (cos_pos_of_mem_Ioo ⟨a, b⟩).ne'
  have c0' := (cos_pos_of_mem_Ioo ⟨a', b'⟩).ne'
  have d0 := (cos_arctan_pos (n / (π * ℓ) * tan (π * t / n))).ne'
  have d0' := (cos_arctan_pos (n / (π * ℓ) * tan (π * t' / n))).ne'
  have T := tan_arctan (n / (π * ℓ) * tan (π * t / n))
  have T' := tan_arctan (n / (π * ℓ) * tan (π * t' / n))
  unfold Pq
  rw [sin_Xc, sin_Xc, show π * (Xc n ℓ t - Xc n ℓ t') = π * Xc n ℓ t - π * Xc n ℓ t' by ring, pi_Xc, pi_Xc,
    add_sub_add_left_eq_sub, show π * (t - t') / n = π * t / n - π * t' / n by ring, sin_sub, sin_sub]
  rw [tan_eq_sin_div_cos (arctan _), div_eq_iff d0] at T
  rw [tan_eq_sin_div_cos (arctan _), div_eq_iff d0'] at T'
  generalize arctan (n / (π * ℓ) * tan (π * t / n)) = θ at *
  generalize arctan (n / (π * ℓ) * tan (π * t' / n)) = θ' at *
  rw [T, T', tan_eq_sin_div_cos (π * t / n), tan_eq_sin_div_cos (π * t' / n)]; field_simp

lemma Pq_bounds (hℓ : 0 < ℓ) (h4 : 4 * ℓ ≤ n) (h : |t| < n / 2) {δ : ℝ} (hδ : 0 < δ) (hs : δ ≤ sin (π * Xc n ℓ t) ^ 2) :
    1 ≤ Pq n ℓ t ^ 2 ∧ Pq n ℓ t ^ 2 ≤ 1 / δ := by
  have hn : 0 < n := by linarith
  have B1 := B_ge hℓ h4
  obtain ⟨a, b⟩ := phi_mem hn h
  have c0 := cos_pos_of_mem_Ioo ⟨a, b⟩
  have s0 : 0 < sin (π * Xc n ℓ t) := sin_pos' (Xc_mem n ℓ t)
  unfold Pq
  rw [div_pow]
  constructor
  · rw [one_le_div (by positivity), sin_Xc, cos_sq_arctan, ← inv_one_add_tan_sq c0.ne', ← one_div]
    refine one_div_le_one_div_of_le (by positivity) ?_
    rw [mul_pow]
    nlinarith [mul_le_mul_of_nonneg_right (one_le_pow₀ B1 (n := 2)) (sq_nonneg (tan (π * t / n)))]
  · refine div_le_div₀ zero_le_one ?_ hδ hs
    nlinarith [cos_sq_le_one (π * t / n)]

end coord

/-! ### The ring of pins -/

section ring
variable {n : ℕ} [NeZero n] {ℓ : ℝ}

/-- Time of the pin `j`. -/
noncomputable def tj (j : ZMod n) : ℝ := j.val - (n:ℝ) / 2

lemma tj_abs {j : ZMod n} (h : j ≠ 0) : |tj j| < (n:ℝ) / 2 := by
  have h1 : (j.val:ℝ) < n := by exact_mod_cast ZMod.val_lt j
  have h2 : (0:ℝ) < j.val := by exact_mod_cast Nat.pos_of_ne_zero fun hh => h ((ZMod.val_eq_zero j).1 hh)
  unfold tj; rw [abs_lt]; constructor <;> linarith

/-- Diagonal of the chain. -/
noncomputable def Dk (n : ℕ) [NeZero n] (ℓ : ℝ) (R : ℕ) (j : ZMod n) : ℝ := 1 + log (Pq n ℓ (tj j) ^ 2 * (π * ℓ / R))

lemma ring_chain (hℓ : 0 < ℓ) (h4 : 4 * ℓ ≤ n) {R : ℕ} (hR : 0 < R) {j k : ZMod n} (hj : j ≠ 0) (hk : k ≠ 0) (hjk : j ≠ k) :
    ringK n j k = LamP R (R * Xc n ℓ (tj j) - R * Xc n ℓ (tj k)) - (Dk n ℓ R j - 1) / 2 - (Dk n ℓ R k - 1) / 2 := by
  have pi0 := pi_pos
  have n0 : (0:ℝ) < n := by exact_mod_cast NeZero.pos n
  have R0 : (0:ℝ) < R := by exact_mod_cast hR
  have hj' := tj_abs hj
  have hk' := tj_abs hk
  have P1 := Pq_pos (ℓ := ℓ) n0 hj'
  have P2 := Pq_pos (ℓ := ℓ) n0 hk'
  have tne : tj j ≠ tj k := fun h => hjk (ZMod.val_injective n (by unfold tj at h; exact_mod_cast (sub_left_inj.1 h)))
  have xne : Xc n ℓ (tj j) ≠ Xc n ℓ (tj k) := by
    rcases lt_or_gt_of_ne tne with h | h
    · exact (Xc_mono hℓ h4 hj' hk' h).ne
    · exact (Xc_mono hℓ h4 hk' hj' h).ne'
  have s0 : sin (π * (Xc n ℓ (tj j) - Xc n ℓ (tj k))) ≠ 0 := by
    have m1 := Xc_mem n ℓ (tj j); have m2 := Xc_mem n ℓ (tj k)
    refine fun h => ?_
    rcases lt_or_gt_of_ne xne with h' | h'
    · have := sin_pos_of_pos_of_lt_pi (x := π * (Xc n ℓ (tj k) - Xc n ℓ (tj j))) (mul_pos pi0 (by linarith)) (by nlinarith)
      rw [show π * (Xc n ℓ (tj k) - Xc n ℓ (tj j)) = -(π * (Xc n ℓ (tj j) - Xc n ℓ (tj k))) by ring, sin_neg, h] at this
      simp at this
    · have := sin_pos_of_pos_of_lt_pi (x := π * (Xc n ℓ (tj j) - Xc n ℓ (tj k))) (mul_pos pi0 (by linarith)) (by nlinarith)
      exact this.ne' h
  have ch := chord n0 hℓ hj' hk'
  have dt : tj j - tj k = (j.val:ℝ) - k.val := by unfold tj; ring
  rw [dt] at ch
  unfold ringK
  rw [ite_eq_right hjk]
  unfold LamP
  rw [show (n:ℝ) / π * sin (π * ((j.val:ℝ) - k.val) / n) = (n * sin (π * ((j.val:ℝ) - k.val) / n)) / π by ring, ch,
    show π * (R * Xc n ℓ (tj j) - R * Xc n ℓ (tj k)) / R = π * (Xc n ℓ (tj j) - Xc n ℓ (tj k)) by field_simp,
    show Pq n ℓ (tj j) * Pq n ℓ (tj k) * (π * ℓ) * sin (π * (Xc n ℓ (tj j) - Xc n ℓ (tj k))) / π =
      Pq n ℓ (tj j) * Pq n ℓ (tj k) * (π * ℓ / R) * (R / π * sin (π * (Xc n ℓ (tj j) - Xc n ℓ (tj k)))) by field_simp]
  have q0 : R / π * sin (π * (Xc n ℓ (tj j) - Xc n ℓ (tj k))) ≠ 0 := mul_ne_zero (by positivity) s0
  have r0 : π * ℓ / R ≠ 0 := by positivity
  unfold Dk
  rw [log_mul (by positivity) q0, log_mul (by positivity) r0, log_mul P1.ne' P2.ne', log_mul (by positivity) r0, log_mul (by positivity) r0,
    log_pow, log_pow]
  push_cast; ring

/-- **The form of the pins outside the far point is that of a chain.** -/
theorem chain_form (hℓ : 0 < ℓ) (h4 : 4 * ℓ ≤ n) {R : ℕ} (hR : 0 < R) {ι : Type} [Fintype ι] [DecidableEq ι] (e : ι → ZMod n)
    (he : Function.Injective e) (h0 : ∀ k, e k ≠ 0) (cc : ι → ZMod R) (s : ι → ℝ)
    (hs : ∀ k, ((cc k).val:ℝ) + s k = R * Xc n ℓ (tj (e k))) (u : ι → ℝ) (hu : ∑ k, u k = 0) :
    ∑ k, ∑ l, u k * u l * ringK n (e k) (e l) =
      ∑ k, ∑ l, u k * u l * chainK R cc s (fun k => Dk n ℓ R (e k)) (fun _ _ => 0) k l := by
  set E : ι → ℝ := fun k => (Dk n ℓ R (e k) - 1) / 2 with hE
  have pt : ∀ k l, u k * u l * ringK n (e k) (e l) = u k * u l * chainK R cc s (fun k => Dk n ℓ R (e k)) (fun _ _ => 0) k l
      - u k * E k * u l - u k * (u l * E l) := by
    intro k l
    unfold chainK
    by_cases hkl : k = l
    · subst hkl
      rw [ite_eq_left rfl, ringK, ite_eq_left rfl]; simp only [E]; ring
    · rw [ite_eq_right hkl, hs, hs, ring_chain hℓ h4 hR (h0 k) (h0 l) (he.ne hkl)]; simp only [E]; ring
  simp only [pt, sum_sub_distrib, ← mul_sum, hu, mul_zero, sum_const_zero, sub_zero]
  rw [← sum_mul, hu, zero_mul, sub_zero]

lemma Dk_abs (hℓ : 0 < ℓ) (h4 : 4 * ℓ ≤ n) {R : ℕ} (hR : 0 < R) {δ C : ℝ} (hδ : 0 < δ) (h1 : (R:ℝ) ≤ ℓ) (h2 : ℓ ≤ C * R)
    {j : ZMod n} (hj : j ≠ 0) (hs : δ ≤ sin (π * Xc n ℓ (tj j)) ^ 2) : |Dk n ℓ R j| ≤ 1 + log (π * C / δ) := by
  have pi0 := pi_pos
  have pi1 : 1 ≤ π := by linarith [Real.pi_gt_three]
  have R0 : (0:ℝ) < R := by exact_mod_cast hR
  obtain ⟨p1, p2⟩ := Pq_bounds hℓ h4 (tj_abs hj) hδ hs
  have r1 : 1 ≤ π * ℓ / R := by rw [one_le_div R0]; nlinarith
  have r2 : π * ℓ / R ≤ π * C := by rw [div_le_iff₀ R0]; nlinarith
  have q1 : 1 ≤ Pq n ℓ (tj j) ^ 2 * (π * ℓ / R) := one_le_mul_of_one_le_of_one_le p1 r1
  have l0 := log_nonneg q1
  have l1 : log (Pq n ℓ (tj j) ^ 2 * (π * ℓ / R)) ≤ log (π * C / δ) := by
    refine log_le_log (by positivity) ((mul_le_mul p2 r2 (by positivity) (by positivity)).trans (le_of_eq (by ring)))
  unfold Dk; rw [abs_of_nonneg (by linarith)]; linarith

end ring

end Schmid.Disc
