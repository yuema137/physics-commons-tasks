import Schmid.GaussianRP
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Periodic
import Mathlib.Tactic

/-!
# Two comparison estimates for the ultraviolet limit

* `cos_compare` : for two linear Gaussian processes with coefficients `c`, `c'` (possibly
  discontinuous in time) and `∑_p (c t p - c' t p)² ≤ δ` for `t ∈ [0,L]`, the weighted expectations
  `E[ρ exp(g ∫₀ᴸ cos(θ + ∑ c t p ξ_p) dt)]` differ by at most `g e^{gL} L √δ (E ρ² + 1)/2`,
  uniformly in `θ`.
* `wrap` : for a bounded `2π`-periodic `H` and `s → ∞`, `E H(s ξ)` approaches the mean of `H`
  over a period, with an explicit rate that depends only on `sup |H|`.
-/

namespace Schmid

open MeasureTheory ProbabilityTheory Finset Real

section cmp
variable {Ω κ : Type*} [MeasurableSpace Ω]

/-- `∫₀ᴸ cos(θ + ∑_p c t p ξ_p) dt`. -/
noncomputable def cosInt (L : ℝ) (S : Finset κ) (c : ℝ → κ → ℝ) (ξ : κ → Ω → ℝ) (θ : ℝ) (ω : Ω) : ℝ :=
  ∫ t in (0:ℝ)..L, cos (θ + ∑ p ∈ S, c t p * ξ p ω)

lemma exp_lip {x y m : ℝ} (hx : x ≤ m) (hy : y ≤ m) : |exp x - exp y| ≤ exp m * |x - y| := by
  have key : ∀ {a b : ℝ}, a ≤ m → b ≤ a → exp a - exp b ≤ exp m * (a - b) := by
    intro a b ha hab
    have h1 := add_one_le_exp (b - a)
    have h2 : exp b = exp a * exp (b - a) := by rw [← exp_add]; congr 1; ring
    have h3 := exp_le_exp.2 ha
    have h4 := exp_pos a
    rw [h2]; nlinarith
  rcases le_total y x with h | h
  · rw [abs_of_nonneg (sub_nonneg.2 (exp_le_exp.2 h)), abs_of_nonneg (sub_nonneg.2 h)]
    exact key hx h
  · rw [abs_sub_comm, abs_sub_comm x, abs_of_nonneg (sub_nonneg.2 (exp_le_exp.2 h)),
      abs_of_nonneg (sub_nonneg.2 h)]
    exact key hy h

variable {L : ℝ} {S : Finset κ} {c c' : ℝ → κ → ℝ} {ξ : κ → Ω → ℝ} {P : Measure Ω}

lemma ii_of_bdd {f : ℝ → ℝ} (hf : Measurable f) {B : ℝ} (hB : ∀ t, |f t| ≤ B) (a b : ℝ) :
    IntervalIntegrable f volume a b := by
  refine (intervalIntegrable_const (c := B)).mono_fun hf.aestronglyMeasurable
    (Filter.Eventually.of_forall fun t => ?_)
  exact (hB t).trans (le_abs_self B)

lemma ii_sum {ι : Type*} (s : Finset ι) {f : ι → ℝ → ℝ} {a b : ℝ}
    (h : ∀ i ∈ s, IntervalIntegrable (f i) volume a b) :
    IntervalIntegrable (fun t => ∑ i ∈ s, f i t) volume a b := by
  have := IntervalIntegrable.sum s h
  have e : (∑ i ∈ s, f i) = fun t => ∑ i ∈ s, f i t := by funext t; simp [Finset.sum_apply]
  rwa [e] at this

lemma cosInt_le (hL : 0 < L) (hc : ∀ p, Measurable fun t => c t p) (θ : ℝ) (ω : Ω) :
    |cosInt L S c ξ θ ω| ≤ L := by
  have := intervalIntegral.norm_integral_le_of_norm_le_const (a := 0) (b := L) (C := 1)
    (f := fun t => cos (θ + ∑ p ∈ S, c t p * ξ p ω)) fun t _ => abs_cos_le_one _
  simpa [abs_of_pos hL, cosInt] using this

lemma cosInt_meas (hL : 0 < L) (hc : ∀ p, Measurable fun t => c t p) (hξ : ∀ p, Measurable (ξ p)) :
    Measurable fun x : ℝ × Ω => cosInt L S c ξ x.1 x.2 := by
  unfold cosInt
  simp only [intervalIntegral.integral_of_le hL.le]
  have : StronglyMeasurable fun y : (ℝ × Ω) × ℝ =>
      cos (y.1.1 + ∑ p ∈ S, c y.2 p * ξ p y.1.2) := by
    refine Measurable.stronglyMeasurable (measurable_cos.comp ((measurable_fst.comp measurable_fst).add
      (Finset.measurable_sum _ fun p _ => ((hc p).comp measurable_snd).mul
        ((hξ p).comp (measurable_snd.comp measurable_fst)))))
  exact (this.integral_prod_right' (ν := volume.restrict (Set.Ioc 0 L))).measurable

/-- Pathwise estimate. -/
lemma cos_pathwise (hL : 0 < L) {u v : ℝ → ℝ} (hu : Measurable u) (hv : Measurable v)
    (hD : IntervalIntegrable (fun t => (u t - v t) ^ 2) volume 0 L) {r q : ℝ} (hr : 0 ≤ r)
    (q0 : 0 < q) :
    |(∫ t in (0:ℝ)..L, cos (u t)) - ∫ t in (0:ℝ)..L, cos (v t)| * r ≤
      (L * q * r ^ 2 + (∫ t in (0:ℝ)..L, (u t - v t) ^ 2) / q) / 2 := by
  have i1 := ii_of_bdd (measurable_cos.comp hu) (fun t => abs_cos_le_one _) 0 L
  have i2 := ii_of_bdd (measurable_cos.comp hv) (fun t => abs_cos_le_one _) 0 L
  have i1' : IntervalIntegrable (fun t => cos (u t)) volume 0 L := i1
  have i2' : IntervalIntegrable (fun t => cos (v t)) volume 0 L := i2
  rw [← intervalIntegral.integral_sub i1' i2']
  have e2 : |∫ t in (0:ℝ)..L, (cos (u t) - cos (v t))| ≤ ∫ t in (0:ℝ)..L, |cos (u t) - cos (v t)| :=
    intervalIntegral.abs_integral_le_integral_abs hL.le
  have i3 : IntervalIntegrable (fun t => |cos (u t) - cos (v t)|) volume 0 L := (i1'.sub i2').abs
  have e3 : ∫ t in (0:ℝ)..L, |cos (u t) - cos (v t)| * r ≤
      ∫ t in (0:ℝ)..L, (q * r ^ 2 / 2 + (u t - v t) ^ 2 * (1 / (2 * q))) := by
    refine intervalIntegral.integral_mono_on hL.le (i3.mul_const _)
      (intervalIntegrable_const.add (hD.mul_const _)) fun t _ => ?_
    refine (mul_le_mul_of_nonneg_right (abs_cos_sub_cos_le (u t) (v t)) hr).trans ?_
    have e : q * r ^ 2 / 2 + (u t - v t) ^ 2 * (1 / (2 * q)) - |u t - v t| * r =
        (q * r - |u t - v t|) ^ 2 / (2 * q) := by
      rw [← sq_abs (u t - v t)]; field_simp; ring
    have : 0 ≤ (q * r - |u t - v t|) ^ 2 / (2 * q) := by positivity
    linarith
  rw [intervalIntegral.integral_mul_const, intervalIntegral.integral_add intervalIntegrable_const
    (hD.mul_const _), intervalIntegral.integral_mul_const, intervalIntegral.integral_const] at e3
  refine (mul_le_mul_of_nonneg_right e2 hr).trans (e3.trans_eq ?_)
  simp only [sub_zero, smul_eq_mul]; field_simp

/-- The time integral of the square of a linear Gaussian process. -/
lemma quad_process (hξ : IIDStd ξ P) (hL : 0 < L) {d : ℝ → κ → ℝ} (dm : ∀ p, Measurable fun t => d t p)
    {B : ℝ} (dB : ∀ t p, |d t p| ≤ B) {δ : ℝ} (h : ∀ t ∈ Set.Icc 0 L, ∑ p ∈ S, d t p ^ 2 ≤ δ) :
    (∀ ω, IntervalIntegrable (fun t => (∑ p ∈ S, d t p * ξ p ω) ^ 2) volume 0 L) ∧
    Integrable (fun ω => ∫ t in (0:ℝ)..L, (∑ p ∈ S, d t p * ξ p ω) ^ 2) P ∧
    ∫ ω, (∫ t in (0:ℝ)..L, (∑ p ∈ S, d t p * ξ p ω) ^ 2) ∂P ≤ L * δ := by
  classical
  have ddi : ∀ p r, IntervalIntegrable (fun t => d t p * d t r) volume 0 L := fun p r =>
    ii_of_bdd ((dm p).mul (dm r)) (B := B * B) (fun t => by
      change |d t p * d t r| ≤ _
      rw [abs_mul]; exact mul_le_mul (dB t p) (dB t r) (abs_nonneg _) ((abs_nonneg _).trans (dB t p))) _ _
  have DD : ∀ t ω, (∑ p ∈ S, d t p * ξ p ω) ^ 2 =
      ∑ p ∈ S, ∑ r ∈ S, d t p * d t r * (ξ p ω * ξ r ω) := fun t ω => by
    rw [sq, sum_mul_sum]
    exact sum_congr rfl fun p _ => sum_congr rfl fun r _ => by ring
  have ξξ : ∀ p r, Integrable (fun ω => ξ p ω * ξ r ω) P := fun p r =>
    (hξ.memLp p (p := 2) (by norm_num)).integrable_mul (hξ.memLp r (p := 2) (by norm_num))
  have VD : ∀ ω, ∫ t in (0:ℝ)..L, ∑ p ∈ S, ∑ r ∈ S, d t p * d t r * (ξ p ω * ξ r ω) =
      ∑ p ∈ S, ∑ r ∈ S, (∫ t in (0:ℝ)..L, d t p * d t r) * (ξ p ω * ξ r ω) := fun ω => by
    rw [intervalIntegral.integral_finsetSum fun p _ =>
      ii_sum _ fun r _ => (ddi p r).mul_const _]
    refine sum_congr rfl fun p _ => ?_
    rw [intervalIntegral.integral_finsetSum fun r _ => (ddi p r).mul_const _]
    exact sum_congr rfl fun r _ => intervalIntegral.integral_mul_const _ _
  simp only [DD]
  refine ⟨fun ω => ii_sum _ fun p _ => ii_sum _ fun r _ => (ddi p r).mul_const _, ?_, ?_⟩
  · simp only [VD]
    exact integrable_finsetSum _ fun p _ => integrable_finsetSum _ fun r _ => (ξξ p r).const_mul _
  · simp only [VD]
    have : ∫ ω, ∑ p ∈ S, ∑ r ∈ S, (∫ t in (0:ℝ)..L, d t p * d t r) * (ξ p ω * ξ r ω) ∂P =
        ∫ t in (0:ℝ)..L, ∑ p ∈ S, d t p * d t p := by
      rw [intervalIntegral.integral_finsetSum fun p _ => ddi p p,
        integral_finsetSum _ fun p _ => integrable_finsetSum _ fun r _ => (ξξ p r).const_mul _]
      refine sum_congr rfl fun p hp => ?_
      rw [integral_finsetSum _ fun r _ => (ξξ p r).const_mul _]
      simp only [integral_const_mul, hξ.cov, mul_ite, mul_one, mul_zero]
      rw [sum_ite_eq, ite_eq_left hp]
    rw [this]
    have := intervalIntegral.integral_mono_on hL.le
      (ii_sum S fun p _ => ddi p p) (intervalIntegrable_const (c := δ))
      fun t ht => by simpa only [sq] using h t ht
    simpa using this

lemma weighted_integrable (hξ : IIDStd ξ P) (hL : 0 < L) {g : ℝ} (hg : 0 ≤ g)
    (hc : ∀ p, Measurable fun t => c t p) {ρ : Ω → ℝ} (ρi : Integrable ρ P) (θ : ℝ) :
    Integrable (fun ω => ρ ω * exp (g * cosInt L S c ξ θ ω)) P := by
  have J0 := cosInt_meas (S := S) hL hc hξ.meas
  have J1 : Measurable (cosInt L S c ξ θ) := Measurable.of_uncurry_left (f := cosInt L S c ξ) J0
  have bd : ∀ ω, g * cosInt L S c ξ θ ω ≤ g * L := fun ω =>
    mul_le_mul_of_nonneg_left ((le_abs_self _).trans (cosInt_le hL hc θ ω)) hg
  generalize cosInt L S c ξ θ = J at J1 bd
  have hm : Measurable fun ω => exp (g * J ω) := (J1.const_mul g).exp
  have hb : ∀ ω, ‖exp (g * J ω)‖ ≤ exp (g * L) := fun ω => by
    rw [Real.norm_of_nonneg (exp_pos _).le]; exact exp_le_exp.2 (bd ω)
  exact ρi.mul_bdd hm.aestronglyMeasurable (Filter.Eventually.of_forall hb)

/-- The estimate. -/
theorem cos_compare (hξ : IIDStd ξ P) (hL : 0 < L) {g : ℝ} (hg : 0 ≤ g)
    (hc : ∀ p, Measurable fun t => c t p) (hc' : ∀ p, Measurable fun t => c' t p) {B : ℝ}
    (hB : ∀ t p, |c t p| ≤ B) (hB' : ∀ t p, |c' t p| ≤ B) {δ : ℝ} (hδ : 0 < δ)
    (h : ∀ t ∈ Set.Icc 0 L, ∑ p ∈ S, (c t p - c' t p) ^ 2 ≤ δ) {ρ : Ω → ℝ} (hρ : ∀ ω, 0 ≤ ρ ω)
    (hρ2 : MemLp ρ 2 P) (θ : ℝ) :
    |∫ ω, ρ ω * exp (g * cosInt L S c ξ θ ω) ∂P - ∫ ω, ρ ω * exp (g * cosInt L S c' ξ θ ω) ∂P| ≤
      g * exp (g * L) * (L * √δ * (∫ ω, ρ ω ^ 2 ∂P + 1) / 2) := by
  have hP := hξ.prob
  obtain ⟨q, hq⟩ : ∃ q, q = √δ := ⟨_, rfl⟩
  have q0 : 0 < q := hq ▸ sqrt_pos.2 hδ
  have q2 : q * q = δ := hq ▸ mul_self_sqrt hδ.le
  rw [← hq]
  obtain ⟨Q1, Q2, Q3⟩ := quad_process (S := S) (d := fun t p => c t p - c' t p) (δ := δ) (B := 2 * B)
    hξ hL (fun p => (hc p).sub (hc' p)) (fun t p => by
      have h1 := abs_sub (c t p) (c' t p); have h2 := hB t p; have h3 := hB' t p
      linarith) h
  obtain ⟨V, hV⟩ : ∃ V : Ω → ℝ, ∀ ω, V ω =
    ∫ t in (0:ℝ)..L, (∑ p ∈ S, (c t p - c' t p) * ξ p ω) ^ 2 := ⟨_, fun _ => rfl⟩
  simp only [← hV] at Q2 Q3
  have um : ∀ {c : ℝ → κ → ℝ}, (∀ p, Measurable fun t => c t p) → ∀ ω,
      Measurable fun t => θ + ∑ p ∈ S, c t p * ξ p ω := fun hc ω =>
    measurable_const.add (Finset.measurable_sum _ fun p _ => (hc p).mul_const _)
  have pt : ∀ ω, |cosInt L S c ξ θ ω - cosInt L S c' ξ θ ω| * ρ ω ≤ (L * q * ρ ω ^ 2 + V ω / q) / 2 := by
    intro ω
    have e : ∀ t, (θ + ∑ p ∈ S, c t p * ξ p ω) - (θ + ∑ p ∈ S, c' t p * ξ p ω) =
        ∑ p ∈ S, (c t p - c' t p) * ξ p ω := fun t => by
      simp only [sub_mul, sum_sub_distrib]; ring
    have := cos_pathwise hL (um hc ω) (um hc' ω) (by simp only [e]; exact Q1 ω) (hρ ω) q0
    simp only [e, ← hV] at this
    exact this
  have up : ∀ {c : ℝ → κ → ℝ}, (∀ p, Measurable fun t => c t p) → ∀ ω,
      g * cosInt L S c ξ θ ω ≤ g * L := fun hc ω =>
    mul_le_mul_of_nonneg_left ((le_abs_self _).trans (cosInt_le hL hc θ ω)) hg
  have ρi : Integrable ρ P := hρ2.integrable (by norm_num)
  have ρ2i : Integrable (fun ω => ρ ω ^ 2) P := hρ2.integrable_sq
  rw [← integral_sub (weighted_integrable hξ hL hg hc ρi θ) (weighted_integrable hξ hL hg hc' ρi θ)]
  have K0 : 0 ≤ g * exp (g * L) := by positivity
  have Bi0 : Integrable (fun ω => L * q * ρ ω ^ 2 + V ω / q) P := (ρ2i.const_mul _).add (Q2.div_const _)
  have Bi : Integrable (fun ω => g * exp (g * L) * ((L * q * ρ ω ^ 2 + V ω / q) / 2)) P :=
    (Bi0.div_const _).const_mul _
  have s1 := norm_integral_le_of_norm_le (f := fun ω => ρ ω * exp (g * cosInt L S c ξ θ ω) -
    ρ ω * exp (g * cosInt L S c' ξ θ ω)) Bi (Filter.Eventually.of_forall fun ω => by
      rw [Real.norm_eq_abs, ← mul_sub, abs_mul, abs_of_nonneg (hρ ω)]
      have l := exp_lip (up hc ω) (up hc' ω)
      rw [← mul_sub, abs_mul, abs_of_nonneg hg] at l
      calc _ ≤ ρ ω * (exp (g * L) * (g * |cosInt L S c ξ θ ω - cosInt L S c' ξ θ ω|)) :=
            mul_le_mul_of_nonneg_left l (hρ ω)
        _ = g * exp (g * L) * (|cosInt L S c ξ θ ω - cosInt L S c' ξ θ ω| * ρ ω) := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_left (pt ω) K0)
  rw [Real.norm_eq_abs] at s1
  refine s1.trans ?_
  rw [integral_const_mul, integral_div, integral_add (ρ2i.const_mul _) (Q2.div_const _),
    integral_const_mul, integral_div]
  refine mul_le_mul_of_nonneg_left ?_ K0
  have : (∫ ω, V ω ∂P) / q ≤ L * q := by
    rw [div_le_iff₀ q0, mul_assoc, q2]; exact Q3
  generalize (∫ ω, V ω ∂P) / q = a at this
  generalize ∫ ω, ρ ω ^ 2 ∂P = b
  linarith

end cmp

section wrap

/-- Density of the shifted Gaussian. -/
lemma gaussian_shift {H : ℝ → ℝ} (h : ℝ) :
    ∫ x, H (x + h) ∂(gaussianReal 0 1) = ∫ x, H x * exp (h * x - h ^ 2 / 2) ∂(gaussianReal 0 1) := by
  rw [integral_gaussianReal_eq_integral_smul one_ne_zero, integral_gaussianReal_eq_integral_smul one_ne_zero,
    ← integral_add_right_eq_self (fun x => gaussianPDFReal 0 1 x • (H x * exp (h * x - h ^ 2 / 2))) h]
  refine integral_congr_ae (Filter.Eventually.of_forall fun x => ?_)
  simp only [gaussianPDFReal, smul_eq_mul]
  have : exp (-(x - 0) ^ 2 / (2 * (1 : NNReal))) =
      exp (-(x + h - 0) ^ 2 / (2 * (1 : NNReal))) * exp (h * (x + h) - h ^ 2 / 2) := by
    rw [← exp_add]; congr 1; push_cast; ring
  rw [this]; ring

lemma ratio_sq (h : ℝ) :
    Integrable (fun x => (exp (h * x - h ^ 2 / 2) - 1) ^ 2) (gaussianReal 0 1) ∧
    ∫ x, (exp (h * x - h ^ 2 / 2) - 1) ^ 2 ∂(gaussianReal 0 1) = exp (h ^ 2) - 1 := by
  have e : ∀ x : ℝ, (exp (h * x - h ^ 2 / 2) - 1) ^ 2 =
      exp (-h ^ 2) * exp (2 * h * x) - 2 * exp (-h ^ 2 / 2) * exp (h * x) + 1 := by
    intro x
    have a1 : exp (h * x - h ^ 2 / 2) = exp (-h ^ 2 / 2) * exp (h * x) := by
      rw [← exp_add]; congr 1; ring
    have a2 : exp (-h ^ 2) * exp (2 * h * x) = (exp (h * x - h ^ 2 / 2)) ^ 2 := by
      rw [← exp_add, ← exp_nat_mul]; congr 1; push_cast; ring
    rw [a2, mul_assoc, ← a1]; ring
  have i1 := integrable_exp_mul_gaussianReal (μ := 0) (v := 1) (2 * h)
  have i2 := integrable_exp_mul_gaussianReal (μ := 0) (v := 1) h
  have m : ∀ t : ℝ, ∫ x, exp (t * x) ∂(gaussianReal 0 1) = exp (t ^ 2 / 2) := fun t => by
    have := congrFun (mgf_id_gaussianReal (μ := 0) (v := 1)) t
    simpa [mgf] using this
  have i3 := (i1.const_mul (exp (-h ^ 2))).sub (i2.const_mul (2 * exp (-h ^ 2 / 2)))
  simp only [e]
  refine ⟨i3.add (integrable_const 1), ?_⟩
  have i3' : Integrable (fun x => exp (-h ^ 2) * exp (2 * h * x) - 2 * exp (-h ^ 2 / 2) * exp (h * x))
    (gaussianReal 0 1) := i3
  rw [integral_add i3' (integrable_const 1), integral_sub (i1.const_mul _) (i2.const_mul _),
    integral_const_mul, integral_const_mul, m, m]
  have a1 : exp (-h ^ 2) * exp ((2 * h) ^ 2 / 2) = exp (h ^ 2) := by rw [← exp_add]; congr 1; ring
  have a2 : exp (-h ^ 2 / 2) * exp (h ^ 2 / 2) = 1 := by rw [← exp_add, ← exp_zero]; congr 1; ring
  rw [a1, mul_assoc, a2]; simp; ring

/-- Mean of a function over one period. -/
noncomputable def mean (H : ℝ → ℝ) : ℝ := (2 * π)⁻¹ * ∫ θ in Set.Icc 0 (2 * π), H θ

/-- A broad Gaussian on the circle is nearly uniform. -/
theorem wrap {H : ℝ → ℝ} (hm : Measurable H) (hp : Function.Periodic H (2 * π)) {C : ℝ}
    (hC : ∀ x, |H x| ≤ C) {s q : ℝ} (hs : 0 < s) (hq : 0 < q)
    (hsq : exp ((2 * π / s) ^ 2) - 1 ≤ q ^ 2) :
    |∫ x, H (s * x) ∂(gaussianReal 0 1) - mean H| ≤ C * q := by
  have C0 : 0 ≤ C := (abs_nonneg _).trans (hC 0)
  have hi : ∀ {f : ℝ → ℝ}, Measurable f → (∀ x, |f x| ≤ C) → Integrable f (gaussianReal 0 1) :=
    fun hf hb => Integrable.of_bound hf.aestronglyMeasurable C (Filter.Eventually.of_forall hb)
  set m : ℝ → ℝ := fun u => ∫ x, H (s * x + u) ∂(gaussianReal 0 1) with hmdef
  -- shifting changes little
  have sh : ∀ u ∈ Set.Icc 0 (2 * π), |m 0 - m u| ≤ C * q := by
    intro u hu
    have e1 : m u = ∫ x, H (s * x) * exp (u / s * x - (u / s) ^ 2 / 2) ∂(gaussianReal 0 1) := by
      rw [← gaussian_shift (H := fun x => H (s * x)) (u / s)]
      refine integral_congr_ae (Filter.Eventually.of_forall fun x => ?_)
      simp only []; congr 1; field_simp
    obtain ⟨j1, j2⟩ := ratio_sq (u / s)
    set Z : ℝ → ℝ := fun x => exp (u / s * x - (u / s) ^ 2 / 2) with hZ
    have hsm : Measurable fun x => H (s * x) := hm.comp (measurable_const_mul s)
    have Zi : Integrable Z (gaussianReal 0 1) := by
      have := (integrable_exp_mul_gaussianReal (μ := 0) (v := 1) (u / s)).mul_const
        (exp (-((u / s) ^ 2 / 2)))
      refine this.congr (Filter.Eventually.of_forall fun x => ?_)
      simp only [hZ]; rw [← exp_add]; congr 1
    have i1 : Integrable (fun x => H (s * x) * Z x) (gaussianReal 0 1) :=
      Zi.bdd_mul (c := C) hsm.aestronglyMeasurable (Filter.Eventually.of_forall fun x => hC _)
    have e0 : m 0 = ∫ x, H (s * x) ∂(gaussianReal 0 1) := by simp [hmdef]
    rw [e0, e1, ← integral_sub (hi hsm fun x => hC _) i1]
    have bi : Integrable (fun x => C * ((q + (Z x - 1) ^ 2 / q) / 2)) (gaussianReal 0 1) :=
      (((integrable_const q).add (j1.div_const q)).div_const 2).const_mul C
    have s1 := norm_integral_le_of_norm_le (f := fun x => H (s * x) - H (s * x) * Z x) bi
      (Filter.Eventually.of_forall fun x => by
        have : H (s * x) - H (s * x) * Z x = H (s * x) * (1 - Z x) := by ring
        rw [this, norm_mul, Real.norm_eq_abs, Real.norm_eq_abs]
        refine mul_le_mul (hC _) ?_ (abs_nonneg _) C0
        have e : (q + (Z x - 1) ^ 2 / q) / 2 - |1 - Z x| = (q - |1 - Z x|) ^ 2 / (2 * q) := by
          rw [show (Z x - 1) ^ 2 = |1 - Z x| ^ 2 by rw [sq_abs]; ring]; field_simp; ring
        have : 0 ≤ (q - |1 - Z x|) ^ 2 / (2 * q) := by positivity
        linarith)
    rw [Real.norm_eq_abs] at s1
    refine s1.trans ?_
    rw [integral_const_mul, integral_div, integral_add (integrable_const q) (j1.div_const q),
      integral_div, j2]
    refine mul_le_mul_of_nonneg_left ?_ C0
    have : (exp ((u / s) ^ 2) - 1) / q ≤ q := by
      rw [div_le_iff₀ hq]
      have h1 : (u / s) ^ 2 ≤ (2 * π / s) ^ 2 := by
        have := hu.1; have := hu.2; gcongr
      have := exp_le_exp.2 h1
      nlinarith
    simp; linarith
  -- averaging over the shift
  have per : ∀ y, ∫ u in Set.Icc 0 (2 * π), H (y + u) = ∫ θ in Set.Icc 0 (2 * π), H θ := by
    intro y
    have h2 : (0:ℝ) ≤ 2 * π := by positivity
    rw [integral_Icc_eq_integral_Ioc, integral_Icc_eq_integral_Ioc,
      ← intervalIntegral.integral_of_le h2, ← intervalIntegral.integral_of_le h2,
      intervalIntegral.integral_comp_add_left (fun u => H u) y, add_zero,
      hp.intervalIntegral_add_eq y 0, zero_add]
  have fin : IsFiniteMeasure (volume.restrict (Set.Icc 0 (2 * π))) := by infer_instance
  have jm : Measurable fun z : ℝ × ℝ => H (s * z.2 + z.1) :=
    hm.comp ((measurable_snd.const_mul s).add measurable_fst)
  have ji : Integrable (fun z : ℝ × ℝ => H (s * z.2 + z.1))
      ((volume.restrict (Set.Icc 0 (2 * π))).prod (gaussianReal 0 1)) :=
    Integrable.of_bound jm.aestronglyMeasurable C (Filter.Eventually.of_forall fun z => hC _)
  have av : ∫ u in Set.Icc 0 (2 * π), m u = ∫ θ in Set.Icc 0 (2 * π), H θ := by
    have := integral_integral_swap (f := fun u x => H (s * x + u)) ji
    simp only [hmdef]; rw [this]; simp only [per]; simp
  have mi : Integrable m (volume.restrict (Set.Icc 0 (2 * π))) := ji.integral_prod_left
  have pi0 := pi_pos
  have vol : ∫ _ in Set.Icc 0 (2 * π), (1:ℝ) = 2 * π := by simp [pi0.le]
  have e0 : m 0 = ∫ x, H (s * x) ∂(gaussianReal 0 1) := by simp [hmdef]
  have e3 : m 0 - mean H = (2 * π)⁻¹ * ∫ u in Set.Icc 0 (2 * π), (m 0 - m u) := by
    rw [integral_sub (integrable_const _) mi, av, mean]
    have : ∫ _ in Set.Icc 0 (2 * π), m 0 = 2 * π * m 0 := by simp [pi0.le]
    rw [this]; field_simp
  rw [← e0, e3, abs_mul, abs_of_pos (by positivity)]
  have s2 := norm_setIntegral_le_of_norm_le_const (μ := volume) (s := Set.Icc 0 (2 * π))
    (f := fun u => m 0 - m u) (C := C * q) (by rw [Real.volume_Icc]; exact ENNReal.ofReal_lt_top) fun u hu => sh u hu
  rw [Real.norm_eq_abs] at s2
  have : (volume : Measure ℝ).real (Set.Icc 0 (2 * π)) = 2 * π := by simp [pi0.le]
  rw [this] at s2
  calc _ ≤ (2 * π)⁻¹ * (C * q * (2 * π)) := mul_le_mul_of_nonneg_left s2 (by positivity)
    _ = _ := by field_simp

end wrap
end Schmid
