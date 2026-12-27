import Schmid.DiscMoebius
import Schmid.Sobolev

/-!
# Lemma 9.1 (b): the junction covariance against the ring (item B2)

`cov_upper` : let the time circle of length `L ≥ 4ℓ` carry the coordinate `x ∈ (0,1)`, `t = tm L (L/(πℓ)) x`
(`tan(πt/L) = (πℓ/L) tan(π(x-1/2))`), divided into `N` cells of length `1/N`, `τ₁ N ≤ ℓ ≤ τ₂ N`.  For neutral finite
charges in cells on which `sin²(πx) ≥ c₁`,
`Var_{g=0}(u) ≤ 2α⁻¹ ū·C_N ū + K ∑_i |u_i|_*²`, with `K` depending on `α, M, κ, c₁, τ₁, τ₂` only.

Route: `1/A(w) ≤ (2π/α) e^{-εw}/w + D/(1+w²)`; the first term is `damped_form`, the second `h1_form`.
-/

namespace Schmid.Disc

open Finset Real Kernel Junction Lat

/-! ### The time as a function of `x` -/

/-- Time of the point `x ∈ (0,1)`. -/
noncomputable def tm (L B x : ℝ) : ℝ := -(L / π) * arctan (cos (π * x) / (B * sin (π * x)))

section time
variable {L B : ℝ}

lemma sin_pos' {x : ℝ} (h : 0 < x ∧ x < 1) : 0 < sin (π * x) :=
  sin_pos_of_pos_of_lt_pi (mul_pos pi_pos h.1) (by nlinarith [pi_pos])

lemma tm_deriv (hB : 0 < B) {x : ℝ} (h : 0 < x ∧ x < 1) :
    HasDerivAt (tm L B) (L / B / (sin (π * x) ^ 2 + cos (π * x) ^ 2 / B ^ 2)) x := by
  have s0 := sin_pos' h
  have pi0 := pi_pos
  have d : HasDerivAt (fun x => π * x) π x := by simpa using (hasDerivAt_id x).const_mul π
  have h1 := ((d.cos.div (d.sin.const_mul B) (mul_pos hB s0).ne').arctan).const_mul (-(L / π))
  refine h1.congr_deriv ?_
  have sc := sin_sq_add_cos_sq (π * x)
  have p1 : 0 < B ^ 2 * sin (π * x) ^ 2 + cos (π * x) ^ 2 := by positivity
  have num : -sin (π * x) * π * (B * sin (π * x)) - cos (π * x) * (B * (cos (π * x) * π)) = -(B * π) := by
    linear_combination (-(B * π)) * sc
  rw [num]
  have e1 : 1 + (cos (π * x) / (B * sin (π * x))) ^ 2 = (B ^ 2 * sin (π * x) ^ 2 + cos (π * x) ^ 2) / (B * sin (π * x)) ^ 2 := by
    field_simp
  have e2 : sin (π * x) ^ 2 + cos (π * x) ^ 2 / B ^ 2 = (B ^ 2 * sin (π * x) ^ 2 + cos (π * x) ^ 2) / B ^ 2 := by field_simp
  simp only [Pi.div_apply] at *
  rw [e1, e2]; field_simp

lemma tm_slope (hB : 1 ≤ B) {x y : ℝ} (hx : 0 < x) (hxy : x < y) (hy : y < 1) :
    ∃ z, x < z ∧ z < y ∧ tm L B y - tm L B x = L / B / (sin (π * z) ^ 2 + cos (π * z) ^ 2 / B ^ 2) * (y - x) := by
  have B0 : 0 < B := by linarith
  have d : ∀ z ∈ Set.Icc x y, HasDerivAt (tm L B) (L / B / (sin (π * z) ^ 2 + cos (π * z) ^ 2 / B ^ 2)) z := fun z hz =>
    tm_deriv B0 ⟨hx.trans_le hz.1, hz.2.trans_lt hy⟩
  obtain ⟨z, hz, e⟩ := exists_hasDerivAt_eq_slope (tm L B) _ hxy (fun z hz => (d z hz).continuousAt.continuousWithinAt)
    fun z hz => d z ⟨hz.1.le, hz.2.le⟩
  refine ⟨z, hz.1, hz.2, ?_⟩
  rw [e, div_mul_cancel₀ _ (sub_pos.2 hxy).ne']

lemma tm_ge (hL : 0 < L) (hB : 1 ≤ B) {x y : ℝ} (hx : 0 < x) (hxy : x ≤ y) (hy : y < 1) : L / B * (y - x) ≤ tm L B y - tm L B x := by
  rcases hxy.eq_or_lt with h | h
  · subst h; simp
  obtain ⟨z, a, b, e⟩ := tm_slope (L := L) hB hx h hy
  have B0 : 0 < B := by linarith
  rw [e]
  refine mul_le_mul_of_nonneg_right ?_ (by linarith)
  have s0 := sin_pos' ⟨hx.trans a, b.trans hy⟩
  rw [le_div_iff₀ (by positivity)]
  refine mul_le_of_le_one_right (by positivity) ?_
  have : cos (π * z) ^ 2 / B ^ 2 ≤ cos (π * z) ^ 2 := div_le_self (sq_nonneg _) (by nlinarith)
  linarith [sin_sq_add_cos_sq (π * z)]

lemma tm_le (hL : 0 < L) (hB : 1 ≤ B) {x y c₁ : ℝ} (hc : 0 < c₁) (hx : 0 < x) (hxy : x ≤ y) (hy : y < 1)
    (h1 : ∀ z, x ≤ z → z ≤ y → c₁ ≤ sin (π * z) ^ 2) : tm L B y - tm L B x ≤ L / B / c₁ * (y - x) := by
  rcases hxy.eq_or_lt with h | h
  · subst h; simp
  obtain ⟨z, a, b, e⟩ := tm_slope (L := L) hB hx h hy
  have B0 : 0 < B := by linarith
  rw [e]
  refine mul_le_mul_of_nonneg_right ?_ (by linarith)
  refine div_le_div_of_nonneg_left (by positivity) hc ?_
  have : 0 ≤ cos (π * z) ^ 2 / B ^ 2 := by positivity
  linarith [h1 z a.le b.le]

lemma tm_range (hL : 0 < L) (x : ℝ) : -(L / 2) < tm L B x ∧ tm L B x < L / 2 := by
  have pi0 := pi_pos
  have a := arctan_lt_pi_div_two (cos (π * x) / (B * sin (π * x)))
  have b := neg_pi_div_two_lt_arctan (cos (π * x) / (B * sin (π * x)))
  unfold tm
  have k : L / 2 = L / π * (π / 2) := by field_simp
  have p : 0 < L / π := by positivity
  rw [k]
  constructor <;> nlinarith

/-- In the variable `e^{2πit/L}` the coordinate is a Moebius map. -/
lemma tm_moebius (hL : 0 < L) (hB : 0 < B) {x : ℝ} (h : 0 < x ∧ x < 1) :
    ex (tm L B x / L) * (1 - ((B - 1) / (B + 1) : ℝ) * ex x) = ((B - 1) / (B + 1) : ℝ) - ex x := by
  have pi0 := pi_pos
  have s0 := sin_pos' h
  set θ := arctan (cos (π * x) / (B * sin (π * x))) with hθ
  have c0 : 0 < cos θ := cos_arctan_pos _
  have t : sin θ * (B * sin (π * x)) = cos (π * x) * cos θ := by
    have : tan θ = cos (π * x) / (B * sin (π * x)) := tan_arctan _
    rw [tan_eq_sin_div_cos, div_eq_div_iff c0.ne' (by positivity)] at this
    exact this
  have hsq : ∀ y : ℝ, Complex.exp (((2 * y : ℝ) : ℂ) * Complex.I) = ((cos y : ℂ) + sin y * Complex.I) ^ 2 := fun y => by
    rw [Complex.ofReal_cos, Complex.ofReal_sin, ← Complex.exp_mul_I, ← Complex.exp_nat_mul]; congr 1; push_cast; ring
  have e1 : ex (tm L B x / L) = ((cos θ : ℂ) - sin θ * Complex.I) ^ 2 := by
    unfold ex
    rw [show 2 * π * (tm L B x / L) = 2 * (-θ) by unfold tm; rw [← hθ]; field_simp, hsq, cos_neg, sin_neg]
    push_cast; ring
  have e2 : ex x = ((cos (π * x) : ℂ) + sin (π * x) * Complex.I) ^ 2 := by
    unfold ex; rw [show 2 * π * x = 2 * (π * x) by ring, hsq]
  have u1 : (cos θ : ℂ) ^ 2 + (sin θ : ℂ) ^ 2 = 1 := by exact_mod_cast cos_sq_add_sin_sq θ
  have u2 : (cos (π * x) : ℂ) ^ 2 + (sin (π * x) : ℂ) ^ 2 = 1 := by exact_mod_cast cos_sq_add_sin_sq (π * x)
  have t' : (sin θ : ℂ) * (B * sin (π * x)) = cos (π * x) * cos θ := by exact_mod_cast t
  have B1 : (B:ℂ) + 1 ≠ 0 := by exact_mod_cast (by positivity : B + 1 ≠ 0)
  have c0' : (cos θ : ℂ) ≠ 0 := by exact_mod_cast c0.ne'
  rw [e1, e2]
  generalize (cos θ : ℂ) = p at *
  generalize (sin θ : ℂ) = q at *
  generalize (cos (π * x) : ℂ) = C at *
  generalize (sin (π * x) : ℂ) = S at *
  have I2 : Complex.I ^ 2 = -1 := Complex.I_sq
  -- `z (BS + iC) = BS - iC`
  have z1 : (p - q * Complex.I) ^ 2 * (B * S + Complex.I * C) = B * S - Complex.I * C := by
    refine mul_left_cancel₀ c0' ?_
    have a1 : p * (B * S + Complex.I * C) = B * S * (p + q * Complex.I) := by linear_combination (-Complex.I) * t'
    have a2 : p * (B * S - Complex.I * C) = B * S * (p - q * Complex.I) := by linear_combination Complex.I * t'
    have a3 : (p - q * Complex.I) * (p + q * Complex.I) = 1 := by linear_combination u1 - q ^ 2 * I2
    calc p * ((p - q * Complex.I) ^ 2 * (B * S + Complex.I * C)) = (p - q * Complex.I) ^ 2 * (p * (B * S + Complex.I * C)) := by ring
      _ = B * S * (p - q * Complex.I) * ((p - q * Complex.I) * (p + q * Complex.I)) := by rw [a1]; ring
      _ = _ := by rw [a3, a2, mul_one]
  have m1 : (B + 1) - (B - 1) * (C + S * Complex.I) ^ 2 = -2 * Complex.I * (C + S * Complex.I) * (B * S + Complex.I * C) := by
    linear_combination (-((B:ℂ) + 1)) * u2 + (2 * C ^ 2 + (1 + B) * S ^ 2 + 2 * C * S * Complex.I) * I2
  have m2 : (B - 1) - (B + 1) * (C + S * Complex.I) ^ 2 = -2 * Complex.I * (C + S * Complex.I) * (B * S - Complex.I * C) := by
    linear_combination (-((B:ℂ) - 1)) * u2 + (-2 * C ^ 2 + (B - 1) * S ^ 2 - 2 * C * S * Complex.I) * I2
  push_cast
  refine mul_right_cancel₀ B1 ?_
  have l1 : ((p - q * Complex.I) ^ 2 * (1 - (B - 1) / (B + 1) * (C + S * Complex.I) ^ 2)) * ((B:ℂ) + 1) =
      (p - q * Complex.I) ^ 2 * ((B + 1) - (B - 1) * (C + S * Complex.I) ^ 2) := by field_simp
  have l2 : (((B:ℂ) - 1) / (B + 1) - (C + S * Complex.I) ^ 2) * (B + 1) = (B - 1) - (B + 1) * (C + S * Complex.I) ^ 2 := by field_simp
  rw [l1, l2, m1, m2]
  linear_combination (-2 * Complex.I * (C + S * Complex.I)) * z1

end time

/-! ### The symbol -/

lemma symbol_le {α M κ ε w : ℝ} (hα : 0 < α) (hM : 0 < M) (hκ : 0 ≤ κ) (hε : 0 ≤ ε) (hw : 0 < w) :
    1 / A α M κ w ≤ 2 * π / α * (exp (-(ε * w)) / w) + (2 * π / α * (κ + ε) + 1 / M) / (1 + w ^ 2) := by
  have pi0 := pi_pos
  have A0 := A_pos hα hM hκ hw.ne'
  have x1 : 1 / A α M κ w ≤ 2 * π / α * (1 / w + κ) := by
    have : α / (2 * π) * w / (1 + κ * w) ≤ A α M κ w := by
      unfold A; rw [abs_of_pos hw]; have : 0 ≤ M * w ^ 2 := by positivity
      linarith
    have p : 0 < α / (2 * π) * w / (1 + κ * w) := by positivity
    refine (one_div_le_one_div_of_le p this).trans (le_of_eq ?_)
    field_simp
  have x2 : 1 / A α M κ w ≤ 1 / (M * w ^ 2) := by
    refine one_div_le_one_div_of_le (by positivity) ?_
    unfold A; have : 0 ≤ α / (2 * π) * |w| / (1 + κ * |w|) := by positivity
    linarith
  have x3 : 1 / w - ε ≤ exp (-(ε * w)) / w := by
    rw [le_div_iff₀ hw, sub_mul, one_div_mul_cancel hw.ne']
    linarith [Real.add_one_le_exp (-(ε * w))]
  have c0 : 0 ≤ 2 * π / α := by positivity
  have x4 := mul_le_mul_of_nonneg_left x3 c0
  have x5 : 0 ≤ 2 * π / α * (exp (-(ε * w)) / w) := by positivity
  set X := 1 / A α M κ w - 2 * π / α * (exp (-(ε * w)) / w) with hX
  have y1 : X ≤ 2 * π / α * (κ + ε) := by rw [hX]; nlinarith
  have y2 : X * w ^ 2 ≤ 1 / M := by
    have : X ≤ 1 / (M * w ^ 2) := by linarith
    refine (mul_le_mul_of_nonneg_right this (sq_nonneg w)).trans (le_of_eq ?_)
    field_simp
  have : X ≤ (2 * π / α * (κ + ε) + 1 / M) / (1 + w ^ 2) := by
    rw [le_div_iff₀ (by positivity)]; linarith
  linarith

/-! ### Lemma 9.1 (b) -/

set_option maxHeartbeats 1600000 in
/-- **Lemma 9.1 (b).** -/
theorem cov_upper {α M κ c₁ τ₁ τ₂ : ℝ} (hα : 0 < α) (hM : 0 < M) (hκ : 0 ≤ κ) (hc : 0 < c₁) (h1 : 0 < τ₁) :
    ∃ K : ℝ, 0 ≤ K ∧ ∀ {g L ℓ : ℝ} (h : JP α g M κ L), 0 < ℓ → 4 * ℓ ≤ L → ∀ (N : ℕ) [NeZero N], 2 ≤ N → τ₁ * N ≤ ℓ → ℓ ≤ τ₂ * N →
    ∀ {ι : Type} [Fintype ι] (c : ι → ZMod N) (s : ι → ℝ), (∀ j, 0 ≤ s j ∧ s j ≤ 1) →
    (∀ j s, 0 ≤ s → s ≤ 1 → c₁ ≤ sin (π * (((c j).val + s) / N)) ^ 2) → ∀ u : ι → ℝ, ∑ j, u j = 0 →
    (ptTests L).form h (∑ j, u j • Finsupp.single (tm L (L / (π * ℓ)) (((c j).val + s j) / N)) 1)
        (∑ j, u j • Finsupp.single (tm L (L / (π * ℓ)) (((c j).val + s j) / N)) 1) ≤
      2 / α * ∑ i, ∑ i', (∑ j ∈ cell c i, u j) * (∑ j ∈ cell c i', u j) * ringK N i i' + K * star c s u := by
  classical
  have pi0 := pi_pos
  obtain ⟨K₀, K0, H⟩ := damped_form hc
  set ε := 8 * |τ₂| with hε
  have ε0 : 0 ≤ ε := by positivity
  set D := 2 * π / α * (κ + ε) + 1 / M with hD
  have D0 : 0 ≤ D := by positivity
  refine ⟨2 / α * K₀ + D * (4 / (π * τ₁) + 6 * (π * |τ₂| / c₁)), by positivity, ?_⟩
  intro g L ℓ h hℓ hLℓ N _ hN hN1 hN2 ι _ c s hs hx u hu
  have hL := h.hL
  have N0 : (0:ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  have N2 : (2:ℝ) ≤ N := by exact_mod_cast hN
  have τ20 : ℓ ≤ |τ₂| * N := hN2.trans (mul_le_mul_of_nonneg_right (le_abs_self _) N0.le)
  set B := L / (π * ℓ) with hB
  have B1 : 1 ≤ B := by rw [hB, le_div_iff₀ (by positivity)]; nlinarith [Real.pi_le_four]
  have LB : L / B = π * ℓ := by rw [hB]; field_simp
  set a : ℝ := (B - 1) / (B + 1) with ha
  have a0 : 0 ≤ a := div_nonneg (by linarith) (by linarith)
  have a1 : a < 1 := by rw [ha, div_lt_one (by linarith)]; linarith
  -- positions
  have pos : ∀ j s, 0 ≤ s → s ≤ 1 → 0 < ((c j).val + s) / (N:ℝ) ∧ ((c j).val + s) / (N:ℝ) < 1 := by
    intro j s s0 s1
    have hh := hx j s s0 s1
    have vl : ((c j).val : ℝ) + 1 ≤ N := by exact_mod_cast ZMod.val_lt (c j)
    have x0 : 0 ≤ ((c j).val + s) / (N:ℝ) := by positivity
    have x1 : ((c j).val + s) / (N:ℝ) ≤ 1 := by rw [div_le_one N0]; linarith
    constructor
    · refine lt_of_le_of_ne x0 fun e => ?_
      rw [← e] at hh; simp at hh; linarith
    · refine lt_of_le_of_ne x1 fun e => ?_
      rw [e] at hh; simp at hh; linarith
  set X : ι → ℝ := fun j => ((c j).val + s j) / N with hX
  set T : ι → ℝ := fun j => tm L B (X j) with hT
  -- differences inside a cell
  have df : ∀ j s s', 0 ≤ s → s ≤ s' → s' ≤ 1 → π * τ₁ * (s' - s) ≤ tm L B (((c j).val + s') / N) - tm L B (((c j).val + s) / N) ∧
      tm L B (((c j).val + s') / N) - tm L B (((c j).val + s) / N) ≤ π * |τ₂| / c₁ * (s' - s) := by
    intro j s s' s0 ss s1
    have p1 := (pos j s s0 (ss.trans s1)).1
    have p2 := (pos j s' (s0.trans ss) s1).2
    have le : ((c j).val + s) / (N:ℝ) ≤ ((c j).val + s') / N := by gcongr
    have d : ((c j).val + s') / (N:ℝ) - ((c j).val + s) / N = (s' - s) / N := by ring
    have ds : 0 ≤ s' - s := by linarith
    have g1 := tm_ge hL B1 p1 le p2
    have g2 := tm_le hL B1 hc p1 le p2 fun z z1 z2 => by
      have e : z = ((c j).val + (N * z - (c j).val)) / N := by field_simp; ring
      rw [e]
      rw [div_le_iff₀ N0] at z1; rw [le_div_iff₀ N0] at z2
      exact hx j _ (by linarith) (by linarith)
    rw [d, LB] at g1 g2
    constructor
    · refine le_trans ?_ g1
      calc π * τ₁ * (s' - s) = π * (τ₁ * N) * ((s' - s) / N) := by field_simp
        _ ≤ _ := by gcongr
    · refine g2.trans ?_
      calc π * ℓ / c₁ * ((s' - s) / N) ≤ π * (|τ₂| * N) / c₁ * ((s' - s) / N) := by gcongr
        _ = _ := by field_simp
  set p : ZMod N → ℝ := fun i => tm L B (((i.val : ℝ) + 0) / N) with hp
  set l : ZMod N → ℝ := fun i => tm L B (((i.val : ℝ) + 1) / N) - tm L B (((i.val : ℝ) + 0) / N) with hl
  have pl : ∀ i, p i + l i = tm L B (((i.val : ℝ) + 1) / N) := fun i => by simp only [hp, hl]; ring
  have a12 : π * τ₁ ≤ π * |τ₂| / c₁ ∨ IsEmpty ι := by
    rcases isEmpty_or_nonempty ι with e | ⟨⟨j⟩⟩
    · exact Or.inr e
    · left; have := df j 0 1 le_rfl zero_le_one le_rfl; linarith [this.1, this.2]
  rcases a12 with a12 | hemp
  swap
  · simp [Kernel.star, cell]
  have co : ∀ k b, (ptTests L).co (∑ j, u j • Finsupp.single (T j) 1) (k, b) = ∑ j, u j * trig b (freq L k * T j) := fun k b => by
    rw [map_sum, Finset.sum_apply]
    refine sum_congr rfl fun j _ => ?_
    rw [map_smul, Pi.smul_apply, smul_eq_mul]
    congr 1
    exact (ptTests L).co_pt (T j) (k, b)
  set P : ℕ → ℝ := fun k => (∑ j, u j * cos (freq L k * T j)) ^ 2 + (∑ j, u j * sin (freq L k * T j)) ^ 2 with hP
  have P0 : ∀ k, 0 ≤ P k := fun k => by positivity
  -- the two estimates
  set r : ℝ := 1 - (1 - a ^ 2) / N with hr
  have E1 : ∀ J, ∑ k ∈ range J, r ^ (2 * (k + 1)) / ((k + 1 : ℕ) : ℝ) * P (k + 1) ≤
      ∑ i, ∑ i', (∑ j ∈ cell c i, u j) * (∑ j ∈ cell c i', u j) * ringK N i i' + K₀ * star c s u := by
    intro J
    refine le_trans (le_of_eq (sum_congr rfl fun k _ => ?_)) (H N a a0 a1 c s hs hx (fun j => ex (T j / L))
      (fun j => tm_moebius hL (by linarith) (pos j (s j) (hs j).1 (hs j).2)) u hu J)
    congr 1
    have e : ∑ j, (u j : ℂ) * ex (T j / L) ^ (k + 1) = ((∑ j, u j * cos (freq L (k + 1 : ℕ) * T j) : ℝ) : ℂ) +
        ((∑ j, u j * sin (freq L (k + 1 : ℕ) * T j) : ℝ) : ℂ) * Complex.I := by
      rw [Complex.ofReal_sum, Complex.ofReal_sum, sum_mul, ← sum_add_distrib]
      refine sum_congr rfl fun j _ => ?_
      have : ex (T j / L) ^ (k + 1) = Complex.exp (((freq L (k + 1 : ℕ) * T j : ℝ) : ℂ) * Complex.I) := by
        unfold ex freq; rw [← Complex.exp_nat_mul]; congr 1; push_cast; ring
      rw [this, Complex.exp_mul_I]; push_cast; ring
    rw [e, ← Complex.normSq_eq_norm_sq, Complex.normSq_add_mul_I]
  have E2 : ∀ J, 2 / L * ∑ k ∈ range J, 1 / (1 + freq L (k + 1 : ℕ) ^ 2) * P (k + 1) ≤
      (4 / (π * τ₁) + 6 * (π * |τ₂| / c₁)) * star c s u := by
    intro J
    refine h1_form hL (by positivity) a12 c s T u p l (fun j => ?_) (fun j => (hs j).1) (fun j => ?_) (fun j => ?_) (fun j k hjk hkj => ?_)
      (fun j => ?_) (fun j k hjk => ?_) J
    · have := df j 0 1 le_rfl zero_le_one le_rfl
      simp only [sub_zero, mul_one] at this
      exact this
    · rw [pl]
      have x1 := (df j 0 (s j) le_rfl (hs j).1 (hs j).2).1
      have x2 := (df j (s j) 1 (hs j).1 (hs j).2 le_rfl).1
      have y1 : 0 ≤ π * τ₁ * (s j - 0) := mul_nonneg (by positivity) (by linarith [(hs j).1])
      have y2 : 0 ≤ π * τ₁ * (1 - s j) := mul_nonneg (by positivity) (by linarith [(hs j).2])
      exact ⟨by linarith, by linarith⟩
    · have := (df j 0 (s j) le_rfl (hs j).1 (hs j).2).2
      rwa [sub_zero] at this
    · have := df j (s k) (s j) (hs k).1 hkj (hs j).2
      have y1 : 0 ≤ π * τ₁ * (s j - s k) := mul_nonneg (by positivity) (by linarith)
      have e : T k = tm L B (((c j).val + s k) / N) := by simp only [hT, hX]; rw [hjk]
      rw [e]
      exact ⟨by linarith [this.1], this.2⟩
    · rw [pl]; exact Set.Ioc_subset_Ioc (tm_range hL _).1.le (tm_range hL _).2.le
    · rw [pl, pl]
      have key : ∀ j k, (c j).val < (c k).val → tm L B (((c j).val + 1) / N) ≤ p (c k) := fun j k hlt => by
        have q1 := (pos j 1 zero_le_one le_rfl).1
        have q2 := (pos k 0 le_rfl zero_le_one).2
        have q3 : (((c j).val : ℝ) + 1) / N ≤ ((c k).val + 0) / N := by
          rw [add_zero]; gcongr; exact_mod_cast hlt
        have := tm_ge hL B1 q1 q3 q2
        have y : 0 ≤ L / B * (((c k).val + 0) / N - ((c j).val + 1) / N) := mul_nonneg (by positivity) (by linarith)
        simp only [hp]; linarith
      rw [Set.Ioc_disjoint_Ioc]
      rcases lt_trichotomy (c j).val (c k).val with hh | hh | hh
      · exact (min_le_left _ _).trans ((key j k hh).trans (le_max_right _ _))
      · exact absurd (ZMod.val_injective N hh) hjk
      · exact (min_le_right _ _).trans ((key k j hh).trans (le_max_left _ _))
  -- damping
  have rd : ∀ k : ℕ, exp (-(ε * freq L (k + 1 : ℕ))) ≤ r ^ (2 * (k + 1)) := by
    intro k
    set y := (1 - a ^ 2) / N with hy
    have an : 1 - a ^ 2 = 4 * B / (B + 1) ^ 2 := by rw [ha]; field_simp; ring
    have y0 : 0 ≤ y := div_nonneg (by nlinarith) N0.le
    have y2 : y ≤ 1 / 2 := by rw [hy, div_le_iff₀ N0]; nlinarith [sq_nonneg a]
    have r1 : exp (-(2 * y)) ≤ r := by
      have g1 := Real.add_one_le_exp (2 * y)
      have r0 : 0 < 1 - y := by linarith
      rw [Real.exp_neg, inv_le_comm₀ (exp_pos _) (by rw [hr]; exact r0)]
      refine le_trans ?_ g1
      rw [hr, inv_le_iff_one_le_mul₀ r0]; nlinarith
    have yb : 2 * y ≤ ε * π / L := by
      have b1 : 4 * B / (B + 1) ^ 2 ≤ 4 / B := by
        rw [div_le_div_iff₀ (by positivity) (by linarith)]; nlinarith
      have b2 : 4 / B = 4 * (π * ℓ) / L := by rw [hB]; field_simp
      have b3 : y ≤ 4 * π * |τ₂| / L := by
        rw [hy, div_le_iff₀ N0, an]
        refine b1.trans ?_
        rw [b2, div_mul_eq_mul_div]
        refine div_le_div_of_nonneg_right ?_ hL.le
        calc 4 * (π * ℓ) ≤ 4 * (π * (|τ₂| * N)) := by gcongr
          _ = 4 * π * |τ₂| * N := by ring
      have : ε * π / L = 2 * (4 * π * |τ₂| / L) := by rw [hε]; ring
      linarith
    calc exp (-(ε * freq L (k + 1 : ℕ))) ≤ exp (-(2 * y)) ^ (2 * (k + 1)) := by
          rw [← Real.exp_nat_mul, Real.exp_le_exp]
          have : ε * freq L (k + 1 : ℕ) = 2 * ((k:ℝ) + 1) * (ε * π / L) := by unfold freq; push_cast; ring
          rw [this]; push_cast
          have k0 : (0:ℝ) ≤ 2 * ((k:ℝ) + 1) := by positivity
          nlinarith [mul_le_mul_of_nonneg_left yb k0]
      _ ≤ _ := pow_le_pow_left₀ (exp_pos _).le r1 _
  -- termwise
  have term : ∀ k : ℕ, (ptTests L).pr α M κ (∑ j, u j • Finsupp.single (T j) 1) (∑ j, u j • Finsupp.single (T j) 1) (k + 1) ≤
      2 / α * (r ^ (2 * (k + 1)) / ((k + 1 : ℕ) : ℝ) * P (k + 1)) + D * (2 / L * (1 / (1 + freq L (k + 1 : ℕ) ^ 2) * P (k + 1))) := by
    intro k
    have w0 : 0 < freq L (k + 1 : ℕ) := freq_pos hL (by omega)
    have k0 : (0:ℝ) < ((k + 1 : ℕ) : ℝ) := by positivity
    have e : (ptTests L).pr α M κ (∑ j, u j • Finsupp.single (T j) 1) (∑ j, u j • Finsupp.single (T j) 1) (k + 1) =
        2 / L * (1 / A α M κ (freq L (k + 1 : ℕ))) * P (k + 1) := by
      rw [Tests.pr, co, co, sig_sq_eq h]
      simp only [trig, hP, Bool.false_eq_true, if_false, if_true]
      have := (A_pos hα hM hκ w0.ne').ne'
      field_simp
    rw [e]
    have sy := symbol_le hα hM hκ ε0 w0
    have sy2 : 1 / A α M κ (freq L (k + 1 : ℕ)) ≤ 2 * π / α * (r ^ (2 * (k + 1)) / freq L (k + 1 : ℕ)) + D / (1 + freq L (k + 1 : ℕ) ^ 2) := by
      refine sy.trans (add_le_add_left (mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right (rd k) w0.le) (by positivity)) _)
    refine (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left sy2 (by positivity)) (P0 _)).trans (le_of_eq ?_)
    have f : 2 / L * (2 * π / α * (r ^ (2 * (k + 1)) / freq L (k + 1 : ℕ))) = 2 / α * (r ^ (2 * (k + 1)) / ((k + 1 : ℕ) : ℝ)) := by
      unfold freq; field_simp
    generalize P (k + 1) = Q
    linear_combination Q * f
  rw [Tests.form_apply, ((ptTests L).pr_summable h _ _).tsum_eq_zero_add]
  have z : (ptTests L).pr α M κ (∑ j, u j • Finsupp.single (T j) 1) (∑ j, u j • Finsupp.single (T j) 1) 0 = 0 := by
    simp [Tests.pr, sig_zero]
  rw [z, zero_add]
  refine Real.tsum_le_of_sum_range_le (fun k => (ptTests L).pr_self_nonneg _ _) fun J => ?_
  refine (sum_le_sum fun k _ => term k).trans ?_
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum]
  have f1 := mul_le_mul_of_nonneg_left (E1 J) (by positivity : 0 ≤ 2 / α)
  have f2 := mul_le_mul_of_nonneg_left (E2 J) D0
  refine (add_le_add f1 f2).trans (le_of_eq ?_)
  ring

end Schmid.Disc
