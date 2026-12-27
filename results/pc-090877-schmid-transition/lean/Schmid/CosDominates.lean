import Schmid.ChargeSeries
import Schmid.Dominance

/-!
# Cosine potentials dominate weaker cosine potentials (item D3)

`bes_dominates` : `bes l` dominates `bes l'` for `0 ≤ l' ≤ l`; `bes 0` is the site without potential.
-/

namespace Schmid

open MeasureTheory Finset Real

/-- Average over a period. -/
noncomputable def avgC (F : ℝ → ℂ) : ℂ := (2 * π : ℂ)⁻¹ * ∫ θ in Set.Icc 0 (2 * π), F θ

lemma avgC_int {F : ℝ → ℂ} (hF : Continuous F) : IntegrableOn F (Set.Icc 0 (2 * π)) :=
  hF.continuousOn.integrableOn_compact isCompact_Icc

lemma avgC_mul (c : ℂ) (F : ℝ → ℂ) : avgC (fun θ => c * F θ) = c * avgC F := by
  unfold avgC; rw [integral_const_mul]; ring

lemma avgC_add {F G : ℝ → ℂ} (hF : Continuous F) (hG : Continuous G) :
    avgC (fun θ => F θ + G θ) = avgC F + avgC G := by
  unfold avgC; rw [integral_add (avgC_int hF) (avgC_int hG)]; ring

lemma avgC_tsum {ι : Type*} [Countable ι] {G : ι → ℝ → ℂ} (hG : ∀ i, Continuous (G i)) {B : ι → ℝ}
    (hB : Summable B) (h : ∀ i θ, ‖G i θ‖ ≤ B i) :
    HasSum (fun i => avgC (G i)) (avgC fun θ => ∑' i, G i θ) := by
  have pi0 := pi_pos
  refine (hasSum_integral_of_summable_integral_norm (fun i => avgC_int (hG i)) ?_).mul_left _
  refine Summable.of_nonneg_of_le (fun i => integral_nonneg fun _ => norm_nonneg _) (fun i => ?_)
    (hB.mul_left (2 * π))
  have := setIntegral_mono (μ := volume) (s := Set.Icc 0 (2 * π)) (avgC_int (hG i)).norm
    (integrableOn_const (by rw [Real.volume_Icc]; exact ENNReal.ofReal_ne_top)) (h i)
  simpa [pi0.le] using this

/-- The character `e^{inθ}`. -/
noncomputable def ch (n : ℤ) (θ : ℝ) : ℂ := Complex.exp ((n * θ : ℝ) * Complex.I)

lemma ch_cont (n : ℤ) : Continuous (ch n) := by unfold ch; fun_prop
lemma ch_norm (n : ℤ) (θ : ℝ) : ‖ch n θ‖ = 1 := Complex.norm_exp_ofReal_mul_I _
lemma ch_add (m n : ℤ) (θ : ℝ) : ch (m + n) θ = ch m θ * ch n θ := by
  unfold ch; rw [← Complex.exp_add]; congr 1; push_cast; ring
lemma avgC_ch (n : ℤ) : avgC (ch n) = if n = 0 then 1 else 0 := char_mean n

/-- `⟨cos^k θ e^{-ipθ}⟩` is real. -/
lemma cosPow_real : ∀ (k : ℕ) (p : ℤ), ∃ x : ℝ, avgC (fun θ => (cos θ : ℂ) ^ k * ch p θ) = x
  | 0, p => ⟨if p = 0 then 1 else 0, by simp only [pow_zero, one_mul]; rw [avgC_ch]; split_ifs <;> simp⟩
  | k + 1, p => by
      obtain ⟨x, hx⟩ := cosPow_real k (p + 1)
      obtain ⟨y, hy⟩ := cosPow_real k (p + -1)
      have cc : ∀ n, Continuous fun θ : ℝ => (cos θ : ℂ) ^ k * ch n θ := fun n =>
        ((Complex.continuous_ofReal.comp continuous_cos).pow k).mul (ch_cont n)
      have e : (fun θ : ℝ => (cos θ : ℂ) ^ (k + 1) * ch p θ) = fun θ => (1 / 2 : ℂ) *
          ((cos θ : ℂ) ^ k * ch (p + 1) θ + (cos θ : ℂ) ^ k * ch (p + -1) θ) := by
        funext θ
        have : (cos θ : ℂ) = (ch 1 θ + ch (-1) θ) / 2 := by
          unfold ch; push_cast; rw [Complex.cos]; congr 3 <;> ring
        rw [ch_add, ch_add, pow_succ]
        have g : ∀ C c1 c2 c3 z : ℂ, z = (c1 + c2) / 2 → C * z * c3 = 1 / 2 * (C * (c3 * c1) + C * (c3 * c2)) :=
          fun C c1 c2 c3 z h => by rw [h]; ring
        exact g _ _ _ _ _ this
      refine ⟨1 / 2 * (x + y), ?_⟩
      rw [e, avgC_mul, avgC_add (cc _) (cc _), hx, hy]; push_cast; ring

noncomputable def cPow (k : ℕ) (p : ℤ) : ℝ := (cosPow_real k p).choose
lemma cPow_spec (k : ℕ) (p : ℤ) : avgC (fun θ => (cos θ : ℂ) ^ k * ch p θ) = cPow k p :=
  (cosPow_real k p).choose_spec

/-- Both sides of the double Fourier expansion of `e^{l cos(a+b) + l cos(a-b)}`. -/
lemma dup_bes_hasSum {l : ℝ} (p r : ℤ) :
    HasSum (fun k : ℕ => (2 * l) ^ k / k.factorial * (cPow k (-p) * cPow k (-r))) (dup (bes l) (bes l) p r) := by
  let E : ℝ → ℝ → ℂ := fun a b => ((exp (2 * l * cos a * cos b) : ℝ) : ℂ) * ch (-p) a * ch (-r) b
  have sb := (bes_summable l).norm
  have sb2 : Summable fun x : ℤ × ℤ => ‖bes l x.1‖ * ‖bes l x.2‖ :=
    sb.mul_of_nonneg sb (fun _ => norm_nonneg _) fun _ => norm_nonneg _
  -- first expansion
  have e1 : ∀ a b, E a b = ∑' x : ℤ × ℤ, ((bes l x.1 * bes l x.2 : ℝ) : ℂ) *
      (ch (x.1 + x.2 - p) a * ch (x.1 - x.2 - r) b) := by
    intro a b
    have t : ∀ x : ℝ, Summable fun m : ℤ => ‖(bes l m : ℂ) * Complex.exp ((m * x : ℝ) * Complex.I)‖ := fun x =>
      sb.congr fun m => by rw [norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, Complex.norm_real]
    have h1 : ((exp (2 * l * cos a * cos b) : ℝ) : ℂ) = ((exp (l * cos (a + b)) : ℝ) : ℂ) * ((exp (l * cos (a - b)) : ℝ) : ℂ) := by
      rw [← Complex.ofReal_mul, ← exp_add, cos_add, cos_sub]; congr 2; ring
    simp only [E]
    rw [h1, bes_series, bes_series, tsum_mul_tsum_of_summable_norm (t _) (t _), ← tsum_mul_right, ← tsum_mul_right]
    refine tsum_congr fun x => ?_
    simp only [ch]
    push_cast
    have : ∀ A B C D F G : ℂ, Complex.exp C * Complex.exp D * Complex.exp F * Complex.exp G = Complex.exp A * Complex.exp B →
      ((bes l x.1 : ℂ) * Complex.exp C) * ((bes l x.2 : ℂ) * Complex.exp D) * Complex.exp F * Complex.exp G =
        (bes l x.1 : ℂ) * (bes l x.2 : ℂ) * (Complex.exp A * Complex.exp B) := fun A B C D F G h => by
      rw [← h]; ring
    apply this
    simp only [← Complex.exp_add]; congr 1; ring
  have A1 : ∀ b, avgC (fun a => E a b) = ∑' x : ℤ × ℤ, (if x.1 + x.2 - p = 0 then ((bes l x.1 * bes l x.2 : ℝ) : ℂ) else 0) *
      ch (x.1 - x.2 - r) b := fun b => by
    simp only [e1]
    rw [← (avgC_tsum (B := fun x : ℤ × ℤ => ‖bes l x.1‖ * ‖bes l x.2‖) (fun x => ?_) sb2 fun x a => ?_).tsum_eq]
    · refine tsum_congr fun x => ?_
      rw [avgC_mul, show (fun a => ch (x.1 + x.2 - p) a * ch (x.1 - x.2 - r) b) =
        fun a => ch (x.1 - x.2 - r) b * ch (x.1 + x.2 - p) a from funext fun a => mul_comm _ _, avgC_mul, avgC_ch]
      split_ifs <;> simp
    · exact continuous_const.mul ((ch_cont _).mul continuous_const)
    · rw [norm_mul, norm_mul, ch_norm, ch_norm, mul_one, mul_one, Complex.norm_real, norm_mul]
  have A2 : avgC (fun b => avgC fun a => E a b) = dup (bes l) (bes l) p r := by
    simp only [A1]
    rw [← (avgC_tsum (B := fun x : ℤ × ℤ => ‖bes l x.1‖ * ‖bes l x.2‖) (fun x => ?_) sb2 fun x a => ?_).tsum_eq]
    · simp only [avgC_mul, avgC_ch]
      unfold dup
      split_ifs with hp
      · obtain ⟨m, hm⟩ := hp
        rw [tsum_eq_single ((p + r) / 2, (p - r) / 2)]
        · rw [ite_eq_left (by omega), ite_eq_left (by omega), mul_one]
        · rintro ⟨u, w⟩ hne
          by_cases h1 : u + w - p = 0
          · have h2 : ¬ u - w - r = 0 := fun h2 => hne (by rw [Prod.mk.injEq]; omega)
            simp [h2]
          · simp [h1]
      · rw [show ((0:ℝ) : ℂ) = ∑' _ : ℤ × ℤ, 0 by simp]
        refine tsum_congr fun x => ?_
        by_cases h1 : x.1 + x.2 - p = 0
        · have h2 : ¬ x.1 - x.2 - r = 0 := fun h2 => hp ⟨x.1, by omega⟩
          simp [h2]
        · simp [h1]
    · exact continuous_const.mul (ch_cont _)
    · rw [norm_mul, ch_norm, mul_one]
      split_ifs
      · rw [Complex.norm_real, norm_mul]
      · rw [norm_zero]; positivity
  -- second expansion
  let L2 : ℕ → ℝ := fun k => |2 * l| ^ k / k.factorial
  have sL : Summable L2 := Real.summable_pow_div_factorial _
  have e2 : ∀ a b, E a b = ∑' k : ℕ, ((2 * l) ^ k / k.factorial * (cos b : ℂ) ^ k * ch (-r) b) *
      ((cos a : ℂ) ^ k * ch (-p) a) := by
    intro a b
    have h1 : ((exp (2 * l * cos a * cos b) : ℝ) : ℂ) = ∑' k : ℕ, (2 * l * cos a * cos b : ℂ) ^ k / k.factorial := by
      rw [Complex.ofReal_exp, Complex.exp_eq_exp_ℂ]
      push_cast
      exact (NormedSpace.expSeries_div_hasSum_exp _).tsum_eq.symm
    simp only [E]
    rw [h1, ← tsum_mul_right, ← tsum_mul_right]
    exact tsum_congr fun k => by rw [mul_pow, mul_pow]; ring
  have cb : ∀ (x : ℝ) (k : ℕ), ‖(cos x : ℂ) ^ k‖ ≤ 1 := fun x k => by
    rw [norm_pow, Complex.norm_real]; exact pow_le_one₀ (norm_nonneg _) (abs_cos_le_one x)
  have cf : ∀ k : ℕ, ‖(2 * l : ℂ) ^ k / k.factorial‖ = L2 k := fun k => by
    rw [norm_div, norm_pow, Complex.norm_natCast, show (2 * l : ℂ) = ((2 * l : ℝ) : ℂ) by push_cast; rfl,
      Complex.norm_real]; rfl
  have L0 : ∀ k, 0 ≤ L2 k := fun k => by positivity
  have cc : ∀ (k : ℕ) n, Continuous fun θ : ℝ => (cos θ : ℂ) ^ k * ch n θ := fun k n =>
    ((Complex.continuous_ofReal.comp continuous_cos).pow k).mul (ch_cont n)
  have B1 : ∀ b, avgC (fun a => E a b) = ∑' k : ℕ, ((2 * l) ^ k / k.factorial * cPow k (-p) : ℂ) *
      ((cos b : ℂ) ^ k * ch (-r) b) := fun b => by
    simp only [e2]
    rw [← (avgC_tsum (G := fun (k : ℕ) a => ((2 * l) ^ k / k.factorial * (cos b : ℂ) ^ k * ch (-r) b) *
      ((cos a : ℂ) ^ k * ch (-p) a)) (B := L2) (fun k => continuous_const.mul (cc k _)) sL fun k a => ?_).tsum_eq]
    · refine tsum_congr fun k => ?_
      rw [avgC_mul, cPow_spec]; ring
    · rw [norm_mul, norm_mul, norm_mul, norm_mul, ch_norm, ch_norm, cf, mul_one, mul_one]
      calc _ ≤ L2 k * 1 * 1 := mul_le_mul (mul_le_mul_of_nonneg_left (cb b k) (L0 k)) (cb a k) (norm_nonneg _)
            (by have := L0 k; positivity)
        _ = _ := by ring
  have cp1 : ∀ k n, ‖(cPow k n : ℂ)‖ ≤ 1 := fun k n => by
    have pi0 := pi_pos
    rw [← cPow_spec]
    unfold avgC
    have := norm_setIntegral_le_of_norm_le_const (μ := volume) (s := Set.Icc 0 (2 * π)) (C := 1)
      (f := fun θ : ℝ => (cos θ : ℂ) ^ k * ch n θ) (by rw [Real.volume_Icc]; exact ENNReal.ofReal_lt_top)
      fun θ _ => by rw [norm_mul, ch_norm, mul_one]; exact cb θ k
    have v : (volume : Measure ℝ).real (Set.Icc 0 (2 * π)) = 2 * π := by simp [pi0.le]
    rw [v, one_mul] at this
    rw [norm_mul, norm_inv, show (2 * π : ℂ) = ((2 * π : ℝ) : ℂ) by push_cast; rfl, Complex.norm_real,
      Real.norm_of_nonneg (by positivity)]
    calc _ ≤ (2 * π)⁻¹ * (2 * π) := mul_le_mul_of_nonneg_left this (by positivity)
      _ = 1 := by field_simp
  have B2 : HasSum (fun k : ℕ => (((2 * l) ^ k / k.factorial * (cPow k (-p) * cPow k (-r)) : ℝ) : ℂ))
      (avgC fun b => avgC fun a => E a b) := by
    simp only [B1]
    refine (avgC_tsum (G := fun (k : ℕ) b => ((2 * l) ^ k / k.factorial * cPow k (-p) : ℂ) *
      ((cos b : ℂ) ^ k * ch (-r) b)) (B := L2) (fun k => continuous_const.mul (cc k _)) sL fun k b => ?_).congr_fun fun k => ?_
    · rw [norm_mul, norm_mul, norm_mul, ch_norm, cf, mul_one]
      calc _ ≤ L2 k * 1 * 1 := mul_le_mul (mul_le_mul_of_nonneg_left (cp1 k _) (L0 k)) (cb b k) (norm_nonneg _)
            (by have := L0 k; positivity)
        _ = _ := by ring
    · rw [avgC_mul, cPow_spec]; push_cast; ring
  rw [A2] at B2
  exact Complex.hasSum_ofReal.1 B2

/-- A cosine potential dominates itself. -/
lemma bes_dominates_self {l : ℝ} (hl : 0 ≤ l) : Dominates (bes l) (bes l) :=
  PSD.hasSum (fun k : ℕ => (PSD.rankOne fun p : ℤ => cPow k (-p)).smul
    (a := (2 * l) ^ k / k.factorial) (by positivity)) fun p r => dup_bes_hasSum p r

/-- `e^{(l+s) cos} = e^{l cos} e^{s cos}` for the coefficients. -/
lemma bes_add (l s : ℝ) (m : ℤ) : HasSum (fun j : ℤ => bes s j * bes l (m - j)) (bes (l + s) m) := by
  have s1 := (bes_summable l).norm
  have s2 := (bes_summable s).norm
  have sb : Summable fun x : ℤ × ℤ => ‖bes s x.1‖ * ‖bes l x.2‖ :=
    s2.mul_of_nonneg s1 (fun _ => norm_nonneg _) fun _ => norm_nonneg _
  -- coefficient extraction
  have ext : ∀ {c : ℤ → ℝ}, Summable (fun j => ‖c j‖) →
      avgC (fun x => (∑' j : ℤ, (c j : ℂ) * ch j x) * ch (-m) x) = c m := by
    intro c hc
    simp only [← tsum_mul_right]
    rw [← (avgC_tsum (G := fun (j : ℤ) x => (c j : ℂ) * ch j x * ch (-m) x) (B := fun j => ‖c j‖) (fun j => (continuous_const.mul (ch_cont j)).mul (ch_cont _)) hc
      fun j x => ?_).tsum_eq, tsum_eq_single m]
    · simp only [mul_assoc, ← ch_add]; rw [avgC_mul, avgC_ch]; simp
    · intro j hj
      simp only [mul_assoc, ← ch_add]; rw [avgC_mul, avgC_ch, ite_eq_right (by omega), mul_zero]
    · rw [norm_mul, norm_mul, ch_norm, ch_norm, mul_one, mul_one, Complex.norm_real]
  have t : ∀ (a x : ℝ), Summable fun m : ℤ => ‖(bes a m : ℂ) * ch m x‖ := fun a x =>
    (bes_summable a).norm.congr fun m => by rw [norm_mul, ch_norm, mul_one, Complex.norm_real]
  have h1 : bes (l + s) m = avgC (fun x => ∑' y : ℤ × ℤ, ((bes s y.1 * bes l y.2 : ℝ) : ℂ) * ch (y.1 + y.2 - m) x) := by
    rw [← ext (bes_summable (l + s)).norm]
    congr 1
    funext x
    have := bes_series (l + s) x
    change _ = ∑' j : ℤ, (bes (l + s) j : ℂ) * ch j x at this
    rw [← this, show (l + s) * cos x = s * cos x + l * cos x by ring, exp_add, Complex.ofReal_mul, bes_series, bes_series]
    change (∑' j : ℤ, (bes s j : ℂ) * ch j x) * (∑' j : ℤ, (bes l j : ℂ) * ch j x) * _ = _
    rw [tsum_mul_tsum_of_summable_norm (t _ _) (t _ _), ← tsum_mul_right]
    refine tsum_congr fun y => ?_
    rw [show y.1 + y.2 - m = y.1 + y.2 + -m by ring, ch_add, ch_add]; push_cast; ring
  have h2 := avgC_tsum (G := fun (y : ℤ × ℤ) x => ((bes s y.1 * bes l y.2 : ℝ) : ℂ) * ch (y.1 + y.2 - m) x)
    (fun y => continuous_const.mul (ch_cont _)) sb fun y x => by
      rw [norm_mul, ch_norm, mul_one, Complex.norm_real, norm_mul]
  rw [← h1] at h2
  simp only [avgC_mul, avgC_ch] at h2
  have h3 : HasSum (fun y : ℤ × ℤ => if y.1 + y.2 - m = 0 then bes s y.1 * bes l y.2 else 0) (bes (l + s) m) := by
    refine Complex.hasSum_ofReal.1 (h2.congr_fun fun y => ?_)
    split_ifs <;> simp
  have inj : Function.Injective fun j : ℤ => (j, m - j) := fun i j h => (Prod.mk.inj h).1
  rw [← inj.hasSum_iff] at h3
  · refine h3.congr_fun fun j => ?_
    simp
  · rintro ⟨u, w⟩ hx
    refine ite_eq_right fun h => hx ⟨u, ?_⟩
    rw [Prod.mk.injEq]; exact ⟨rfl, by omega⟩

/-- **D3.** -/
theorem bes_dominates {l l' : ℝ} (h0 : 0 ≤ l') (h : l' ≤ l) : Dominates (bes l) (bes l') := by
  obtain ⟨s, rfl⟩ : ∃ s, l = l' + s := ⟨l - l', by ring⟩
  have hs : 0 ≤ s := by linarith
  refine PSD.hasSum (σ := ℤ) (L := fun j p r => bes s j * dup (bes l') (bes l') (p - j) (r - j)) (fun j =>
    ((bes_dominates_self h0).comp fun p : ℤ => p - j).smul (bes_nonneg hs j)) fun p r => ?_
  unfold dup
  by_cases e : Even (p + r)
  · obtain ⟨m, hm⟩ := e
    rw [ite_eq_left ⟨m, hm⟩]
    refine ((bes_add l' s ((p + r) / 2)).mul_right (bes l' ((p - r) / 2))).congr_fun fun j => ?_
    rw [ite_eq_left ⟨m - j, by omega⟩, show (p - j + (r - j)) / 2 = (p + r) / 2 - j by omega,
      show (p - j - (r - j)) / 2 = (p - r) / 2 by omega]; ring
  · rw [ite_eq_right e]
    refine hasSum_zero.congr_fun fun j => ?_
    rw [ite_eq_right fun ⟨m, hm⟩ => e ⟨m + j, by omega⟩, mul_zero]

/-- The site without potential. -/
lemma bes_zero (m : ℤ) : bes 0 m = if m = 0 then 1 else 0 := by
  unfold bes
  split_ifs with hm
  · subst hm
    rw [tsum_eq_single ⟨(0, 0), by simp [chg2]⟩]
    · simp [wt]
    · rintro ⟨⟨a, b⟩, hab⟩ hne
      have : a ≠ 0 := fun h => hne (by
        have : (a:ℤ) - b = 0 := hab
        simp only [Subtype.mk.injEq, Prod.mk.injEq]; omega)
      simp [wt, this]
  · refine (tsum_congr fun p => ?_).trans tsum_zero
    obtain ⟨⟨a, b⟩, hab⟩ := p
    have : (a:ℤ) - b = m := hab
    by_cases ha : a = 0
    · have : b ≠ 0 := by omega
      simp [wt, this]
    · simp [wt, ha]

/-- Every nonnegative site function dominates the site without potential. -/
lemma dominates_none {f : ℤ → ℝ} (hf : ∀ m, 0 ≤ f m) : Dominates f (bes 0) := by
  refine PSD.of_sum_nonneg (fun p r => ?_) fun n φ c => ?_
  · unfold dup
    simp only [bes_zero]
    by_cases h : p = r
    · subst h; rfl
    · by_cases e : Even (p + r)
      · obtain ⟨m, hm⟩ := e
        have h1 : ¬ (p - r) / 2 = 0 := by omega
        have h2 : ¬ (r - p) / 2 = 0 := by omega
        simp [h1, h2]
      · rw [ite_eq_right e, ite_eq_right (by rwa [add_comm])]
  · have k : ∀ p r, dup f (bes 0) p r = if p = r then f p else 0 := fun p r => by
      unfold dup
      simp only [bes_zero]
      by_cases h : p = r
      · subst h
        have h1 : (p + p) / 2 = p := by omega
        simp [h1]
      · rw [ite_eq_right h]
        split_ifs with e h2
        · obtain ⟨m, hm⟩ := e; omega
        · simp
        · rfl
    simp only [k]
    classical
    have e : ∑ i, ∑ j, c i * c j * (if φ i = φ j then f (φ i) else 0) =
        ∑ z ∈ univ.image φ, f z * (∑ i, if φ i = z then c i else 0) ^ 2 := by
      have : ∀ z, f z * (∑ i, if φ i = z then c i else 0) ^ 2 =
          ∑ i, ∑ j, (if φ i = z then (if φ j = z then c i * c j * f z else 0) else 0) := fun z => by
        rw [sq, sum_mul_sum, mul_sum]
        refine sum_congr rfl fun i _ => ?_
        rw [mul_sum]
        refine sum_congr rfl fun j _ => ?_
        split_ifs <;> ring
      simp only [this]
      rw [sum_comm (s := univ.image φ)]
      refine sum_congr rfl fun i _ => ?_
      rw [sum_comm (s := univ.image φ)]
      refine sum_congr rfl fun j _ => ?_
      rw [sum_ite_eq, ite_eq_left (mem_image_of_mem φ (mem_univ i))]
      by_cases h : φ i = φ j
      · rw [ite_eq_left h, ite_eq_left h.symm]
      · rw [ite_eq_right h, ite_eq_right fun hh => h hh.symm, mul_zero]
    rw [e]
    exact sum_nonneg fun z _ => mul_nonneg (hf z) (sq_nonneg _)

end Schmid
