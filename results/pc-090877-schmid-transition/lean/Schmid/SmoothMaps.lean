import Schmid.LimitState
import Schmid.Kernels
import Mathlib.Topology.Order.Compact

/-!
# Theorem 6.1 for circle maps with a derivative; trigonometric maps; Moebius maps
-/

namespace Schmid.Scale

open Finset Schmid.Kernel Filter Topology

/-- `K` is the kernel `K_f` of Section 6, off the diagonal; `f'` is the derivative of the lift `f`. -/
def IsKf (f f' : ℝ → ℝ) (K : ℝ → ℝ → ℝ) : Prop :=
  ∀ x y : ℝ, (∀ z : ℤ, x - y ≠ z) → K x y =
    -Real.log |Real.sin (Real.pi * (f x - f y))| + Real.log |Real.sin (Real.pi * (x - y))|
      + Real.log (f' x) / 2 + Real.log (f' y) / 2

section
variable {f f' : ℝ → ℝ} (h1 : ∀ x, f (x + 1) = f x + 1) (hd : ∀ x, HasDerivAt f (f' x) x)
  (hc : Continuous f') (hp : ∀ x, 0 < f' x)
include h1 hd hc hp

lemma deriv_bounds : ∃ m m' : ℝ, 0 < m ∧ 0 < m' ∧ ∀ x, m ≤ f' x ∧ f' x ≤ m' := by
  have per : Function.Periodic f' 1 := fun x => by
    have e1 : HasDerivAt (fun y => f (y + 1)) (f' (x + 1)) x := (hd (x + 1)).comp_add_const x 1
    have e2 : HasDerivAt (fun y => f (y + 1)) (f' x) x := by
      have : (fun y => f (y + 1)) = fun y => f y + 1 := funext h1
      rw [this]; exact (hd x).add_const 1
    exact e1.unique e2
  obtain ⟨p, _, hpm⟩ := isCompact_Icc.exists_isMinOn (s := Set.Icc (0:ℝ) 1) ⟨0, by simp⟩ hc.continuousOn
  obtain ⟨q, _, hqm⟩ := isCompact_Icc.exists_isMaxOn (s := Set.Icc (0:ℝ) 1) ⟨0, by simp⟩ hc.continuousOn
  refine ⟨f' p, f' q, hp p, hp q, fun x => ?_⟩
  have e : f' x = f' (Int.fract x) := by
    have := per.sub_int_mul_eq (x := x) ⌊x⌋
    rw [mul_one, Int.self_sub_floor] at this; exact this.symm
  have hx : Int.fract x ∈ Set.Icc (0:ℝ) 1 := ⟨Int.fract_nonneg x, (Int.fract_lt_one x).le⟩
  rw [e]; exact ⟨hpm hx, hqm hx⟩

lemma exists_inverse : ∃ g : ℝ → ℝ, (∀ x, g (f x) = x) ∧ ∀ x, f (g x) = x := by
  have mono : StrictMono f := strictMono_of_hasDerivAt_pos hd hp
  have cont : Continuous f := continuous_iff_continuousAt.2 fun x => (hd x).continuousAt
  have shift : ∀ n : ℕ, f n = f 0 + n ∧ f (-n) = f 0 - n := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      constructor
      · push_cast; rw [h1, ih.1]; ring
      · have := h1 (-((n + 1 : ℕ) : ℝ))
        rw [show -((n + 1 : ℕ) : ℝ) + 1 = -(n:ℝ) by push_cast; ring, ih.2] at this
        push_cast at this ⊢; linarith
  have surj : Function.Surjective f := fun y => by
    obtain ⟨n, hn⟩ := exists_nat_ge |y - f 0|
    obtain ⟨a1, a2⟩ := abs_le.1 hn
    have n0 : (0:ℝ) ≤ n := Nat.cast_nonneg n
    obtain ⟨x, _, hx⟩ := intermediate_value_Icc (a := -(n:ℝ)) (b := n) (by linarith) cont.continuousOn
      (show y ∈ Set.Icc _ _ from ⟨by rw [(shift n).2]; linarith, by rw [(shift n).1]; linarith⟩)
    exact ⟨x, hx⟩
  choose g hg using surj
  exact ⟨g, fun x => mono.injective (hg _), hg⟩

lemma corr_of_deriv {K : ℝ → ℝ → ℝ} (hK : IsKf f f' K) {g : ℝ → ℝ} (gf : ∀ x, g (f x) = x)
    (fg : ∀ x, f (g x) = x) :
    ∃ m m' s : ℝ, Corr f g (fun x => Real.log (f' x)) m m' s K fun _ _ => 0 := by
  obtain ⟨m, m', m0, m0', hb⟩ := deriv_bounds h1 hd hc hp
  have df : Differentiable ℝ f := fun x => (hd x).differentiableAt
  have dd : ∀ x, deriv f x = f' x := fun x => (hd x).deriv
  refine ⟨m, m', |Real.log m| + |Real.log m'|, m0, m0', h1, gf, fg, fun x y hxy => ⟨?_, ?_⟩, fun x => ?_,
    fun x y hz => ?_⟩
  · exact mul_sub_le_image_sub_of_le_deriv df (fun x => by rw [dd]; exact (hb x).1) hxy
  · exact image_sub_le_mul_sub_of_deriv_le df (fun x => by rw [dd]; exact (hb x).2) hxy
  · have l1 := Real.log_le_log m0 (hb x).1
    have l2 := Real.log_le_log (hp x) (hb x).2
    have := neg_abs_le (Real.log m); have := le_abs_self (Real.log m')
    have := abs_nonneg (Real.log m); have := abs_nonneg (Real.log m')
    rw [abs_le]; constructor <;> linarith
  · rw [hK x y hz]; ring
end

/-- **Theorem 6.1.**  `f` is the lift of an orientation preserving `C¹` diffeomorphism of the circle, and
`K_f` has norm at most `1/48` (for Moebius maps `K = 0`).  Then `Ψ(f_* v) = Ψ^{K_f}(v)`, and the
same for the variances.  The cumulative function of `f_* v` is `F ∘ f⁻¹`. -/
theorem smooth_maps (d : ℝ) (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ : ℝ, 0 < a₀ ∧
    ∀ (f f' g : ℝ → ℝ), (∀ x, f (x + 1) = f x + 1) → (∀ x, HasDerivAt f (f' x) x) → Continuous f' →
      (∀ x, 0 < f' x) → (∀ x, g (f x) = x) → (∀ x, f (g x) = x) →
    ∀ (K : ℝ → ℝ → ℝ) (aK : ℤ × ℤ → ℂ), IsSmooth K aK → kNorm aK ≤ 1 / 48 → IsKf f f' K →
    ∀ (F : ℝ → ℝ) (W v₀ : ℝ), IsTest F W v₀ → ∀ a a' : ℝ, a₀ ≤ a → a₀ ≤ a' →
    (∃ Ψ, Tendsto (fun n : ℕ => ringAvg (n + 1) d K a (mass (n + 1) F)) atTop (𝓝 Ψ) ∧
      Tendsto (fun n : ℕ => ringAvg (n + 1) d (fun _ _ => 0) a' (mass (n + 1) fun x => F (g x))) atTop (𝓝 Ψ)) ∧
    (v₀ = 0 → ∃ V, Tendsto (fun n : ℕ => ringVar (n + 1) d K a (mass (n + 1) F)) atTop (𝓝 V) ∧
      Tendsto (fun n : ℕ => ringVar (n + 1) d (fun _ _ => 0) a' (mass (n + 1) fun x => F (g x))) atTop (𝓝 V)) := by
  obtain ⟨a₀, C, ha₀, hC, H⟩ := transport d hd hd1
  refine ⟨a₀, ha₀, fun f f' g h1 hf hc hp gf fg K aK hK hk hKf F W v₀ hF a a' ha ha' => ?_⟩
  obtain ⟨m, m', s, hcor⟩ := corr_of_deriv h1 hf hc hp hKf gf fg
  obtain ⟨T1, T2⟩ := H f g _ m m' s K _ aK 0 hcor hK hk smooth_zero.1 smooth_zero.2 F W v₀ hF a a' ha ha'
  exact ⟨T1.imp fun _ h => ⟨h.1, h.2.1⟩, fun hv => (T2 hv).imp fun _ h => ⟨h.1, h.2.1⟩⟩

/-- `reparamK` is the kernel `K_f` of `f = x + s ξ`. -/
lemma isKf_reparam {ξ ξ' : ℝ → ℝ} {s : ℝ}
    (hne : ∀ x y : ℝ, (∀ z : ℤ, x - y ≠ z) → ∀ z : ℤ, (x + s * ξ x) - (y + s * ξ y) ≠ z) :
    IsKf (fun x => x + s * ξ x) (fun x => 1 + s * ξ' x) (reparamK ξ ξ' s) := by
  intro x y hz
  have h1 := sin_ne hz
  have h2 := sin_ne (hne x y hz)
  unfold reparamK
  rw [ite_eq_right (by push Not; exact hz), abs_div,
    Real.log_div (abs_ne_zero.2 h2) (abs_ne_zero.2 h1)]
  ring

/-- For an increasing lift, points which differ on the circle have different images. -/
lemma image_ne_int {f : ℝ → ℝ} (h1 : ∀ x, f (x + 1) = f x + 1) (hm : StrictMono f) {x y : ℝ}
    (h : ∀ z : ℤ, x - y ≠ z) (z : ℤ) : f x - f y ≠ z := by
  have hz : ∀ z : ℤ, f (y + z) = f y + z := by
    intro z
    induction z using Int.induction_on with
    | zero => simp
    | succ n ih => push_cast at ih ⊢; rw [← add_assoc, h1, ih]; ring
    | pred n ih =>
      push_cast at ih ⊢
      have := h1 (y + (-n - 1)); rw [show y + (-(n:ℝ) - 1) + 1 = y + -n by ring, ih] at this
      linarith
  intro he
  exact h z (by have := hm.injective (show f x = f (y + z) by rw [hz]; linarith); linarith)

/-- **Theorem 6.1 for `f = x + s ξ`**, `ξ` a real trigonometric polynomial and `|s|` small: the case
which the Ward identities (6.3) use. All hypotheses on `f` and `K_f` are discharged. -/
theorem smooth_maps_trig (d : ℝ) (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ : ℝ, 0 < a₀ ∧
    ∀ (S : Finset ℤ) (w : ℤ → ℂ) (ξ ξ' : ℝ → ℝ),
    (∀ x, (ξ x : ℂ) = ∑ m ∈ S, w m * Complex.exp (((2 * Real.pi * (m * x) : ℝ) : ℂ) * Complex.I)) →
    (∀ x, HasDerivAt ξ (ξ' x) x) → Continuous ξ' →
    ∃ s₀ : ℝ, 0 < s₀ ∧ ∀ s : ℝ, |s| ≤ s₀ →
    ∃ g : ℝ → ℝ, (∀ x, g (x + s * ξ x) = x) ∧ (∀ x, g x + s * ξ (g x) = x) ∧
    ∀ (F : ℝ → ℝ) (W v₀ : ℝ), IsTest F W v₀ → ∀ a a' : ℝ, a₀ ≤ a → a₀ ≤ a' →
    (∃ Ψ, Tendsto (fun n : ℕ => ringAvg (n + 1) d (reparamK ξ ξ' s) a (mass (n + 1) F)) atTop (𝓝 Ψ) ∧
      Tendsto (fun n : ℕ => ringAvg (n + 1) d (fun _ _ => 0) a' (mass (n + 1) fun x => F (g x))) atTop (𝓝 Ψ)) ∧
    (v₀ = 0 → ∃ V, Tendsto (fun n : ℕ => ringVar (n + 1) d (reparamK ξ ξ' s) a (mass (n + 1) F)) atTop (𝓝 V) ∧
      Tendsto (fun n : ℕ => ringVar (n + 1) d (fun _ _ => 0) a' (mass (n + 1) fun x => F (g x))) atTop (𝓝 V)) := by
  obtain ⟨a₀, ha₀, H⟩ := smooth_maps d hd hd1
  refine ⟨a₀, ha₀, fun S w ξ ξ' hξ hξ' hc => ?_⟩
  obtain ⟨s₁, a, hs₁, ha0, aS, sN, R⟩ := reparam_series S w ξ ξ' hξ hξ'
  obtain ⟨T, hT⟩ : ∃ T, T = (∑' n, kNorm (a n) * s₁ ^ n) / s₁ := ⟨_, rfl⟩
  have T0 : 0 ≤ T := by
    rw [hT]; exact div_nonneg (tsum_nonneg fun n => mul_nonneg (kNorm_nonneg _) (by positivity)) hs₁.le
  refine ⟨min s₁ (1 / (48 * (T + 1))), lt_min hs₁ (by positivity), fun s hs => ?_⟩
  have hs1 := hs.trans (min_le_left _ _)
  have hs2 := hs.trans (min_le_right _ _)
  obtain ⟨pos', sm⟩ := R s hs1
  have hk : kNorm (fun p => ∑' n, a n p * (s : ℂ) ^ n) ≤ 1 / 48 := by
    refine (series_norm_le hs₁ ha0 aS sN hs1).trans ?_
    rw [← hT]
    calc |s| * T ≤ 1 / (48 * (T + 1)) * (T + 1) := mul_le_mul hs2 (by linarith) T0 (by positivity)
      _ = 1 / 48 := by field_simp
  have per : ∀ x, ξ (x + 1) = ξ x := fun x => by
    have : (ξ (x + 1) : ℂ) = ξ x := by
      rw [hξ, hξ]
      refine Finset.sum_congr rfl fun m _ => ?_
      congr 1
      rw [Complex.exp_eq_exp_iff_exists_int]
      exact ⟨m, by push_cast; ring⟩
    exact_mod_cast this
  have h1 : ∀ x, (fun x => x + s * ξ x) (x + 1) = (fun x => x + s * ξ x) x + 1 := fun x => by
    beta_reduce; rw [per]; ring
  have hder : ∀ x, HasDerivAt (fun x => x + s * ξ x) ((fun x => 1 + s * ξ' x) x) x := fun x =>
    (hasDerivAt_id x).add ((hξ' x).const_mul s)
  have hcont : Continuous fun x => 1 + s * ξ' x := by fun_prop
  obtain ⟨g, gf, fg⟩ := exists_inverse h1 hder hcont pos'
  refine ⟨g, gf, fg, fun F W v₀ hF a₁ a₂ h₁ h₂ => ?_⟩
  exact H _ _ g h1 hder hcont pos' gf fg _ _ sm hk
    (isKf_reparam fun x y hz z => image_ne_int h1 (strictMono_of_hasDerivAt_pos hder pos') hz z) F W v₀ hF a₁ a₂ h₁ h₂

/-- The point `e^{2πi x}`. -/
noncomputable def circ (x : ℝ) : ℂ := Complex.exp (((2 * Real.pi * x : ℝ) : ℂ) * Complex.I)

lemma circ_chord (x y : ℝ) : ‖circ x - circ y‖ = 2 * |Real.sin (Real.pi * (x - y))| := by
  have e : circ x - circ y = Complex.exp (((Real.pi * (x + y) : ℝ) : ℂ) * Complex.I) *
      (2 * Complex.I * ((Real.sin (Real.pi * (x - y)) : ℝ) : ℂ)) := by
    have h := Complex.two_sin (((Real.pi * (x - y) : ℝ) : ℂ))
    have e2 : 2 * Complex.I * ((Real.sin (Real.pi * (x - y)) : ℝ) : ℂ) =
        Complex.exp (((Real.pi * (x - y) : ℝ) : ℂ) * Complex.I) - Complex.exp (-((Real.pi * (x - y) : ℝ) : ℂ) * Complex.I) := by
      rw [Complex.ofReal_sin, show (2:ℂ) * Complex.I * Complex.sin ((Real.pi * (x - y) : ℝ) : ℂ) =
        Complex.I * (2 * Complex.sin ((Real.pi * (x - y) : ℝ) : ℂ)) by ring, h]
      linear_combination (Complex.exp (-((Real.pi * (x - y) : ℝ) : ℂ) * Complex.I) -
        Complex.exp (((Real.pi * (x - y) : ℝ) : ℂ) * Complex.I)) * Complex.I_mul_I
    rw [e2, mul_sub, ← Complex.exp_add, ← Complex.exp_add]
    unfold circ
    congr 2 <;> (push_cast; ring)
  rw [e, norm_mul, Complex.norm_exp_ofReal_mul_I, one_mul, norm_mul, norm_mul, Complex.norm_I,
    Complex.norm_real, Real.norm_eq_abs]
  norm_num

/-- **Moebius maps**: `K_f = 0`. `f` is any lift of `z ↦ ρ (z - w)/(1 - w̄ z)`, `|ρ| = 1`, `|w| < 1`, with the
derivative `(1-|w|²)/|1 - w̄ z|²`. -/
lemma isKf_moebius {f : ℝ → ℝ} {ρ w : ℂ} (hρ : ‖ρ‖ = 1) (hw : ‖w‖ < 1)
    (hf : ∀ x, circ (f x) = ρ * ((circ x - w) / (1 - (starRingEnd ℂ) w * circ x))) :
    IsKf f (fun x => (1 - ‖w‖ ^ 2) / ‖1 - (starRingEnd ℂ) w * circ x‖ ^ 2) fun _ _ => 0 := by
  have nz : ∀ x, 1 - (starRingEnd ℂ) w * circ x ≠ 0 := fun x h => by
    have h1 : (starRingEnd ℂ) w * circ x = 1 := (sub_eq_zero.1 h).symm
    have h2 := congrArg norm h1
    rw [norm_mul, RCLike.norm_conj, circ, Complex.norm_exp_ofReal_mul_I, mul_one, norm_one] at h2
    linarith
  intro x y hz
  have s1 := sin_ne hz
  have c1 := circ_chord x y
  have ne : circ x ≠ circ y := fun h => by
    rw [h, sub_self, norm_zero] at c1
    exact s1 (abs_eq_zero.1 (by linarith))
  have m := moebius_log hw ne (nz x) (nz y)
  have c2 := circ_chord (f x) (f y)
  rw [hf, hf, ← mul_sub, norm_mul, hρ, one_mul] at c2
  have ne2 : Real.sin (Real.pi * (f x - f y)) ≠ 0 := fun h => by
    rw [h, abs_zero, mul_zero, moebius_chord hw (nz x) (nz y)] at c2
    have hp : 0 < 1 - ‖w‖ ^ 2 := by nlinarith [norm_nonneg w]
    have := mul_pos (norm_pos_iff.2 (sub_ne_zero.2 ne)) (div_pos hp (mul_pos (norm_pos_iff.2 (nz x)) (norm_pos_iff.2 (nz y))))
    linarith
  rw [c2, c1, Real.log_mul two_ne_zero (abs_ne_zero.2 ne2), Real.log_mul two_ne_zero (abs_ne_zero.2 s1)] at m
  beta_reduce
  linarith

end Schmid.Scale
