import Schmid.StateProps
import Schmid.WardKernel

/-!
# Limits of the first order term, and derivatives of `E_*[e^{iφ(v)} g]` in the test
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

section
variable {N : ℕ} [NeZero N]

/-- Translation by one site. -/
lemma Um_shift (k : ℤ) (u : ZMod N → ℝ) :
    Um N k u = e1 k (((1 : ZMod N).val : ℝ) / N) * Um N k (fun i => u (i + 1)) := by
  unfold Um
  rw [← Equiv.sum_comp (Equiv.addRight (1 : ZMod N)), Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by rw [Equiv.coe_addRight, e1_shift]; ring

lemma wgt_shift (d a : ℝ) (q : ZMod N → ℤ) : wgt (rB N d) a 0 (fun i => q (i + 1)) = wgt (rB N d) a 0 q := by
  unfold wgt
  have e : push id (fun i => q (i + 1)) + 0 = fun i => (push id q + 0 : ZMod N → ℝ) (i + 1) := by funext i; simp [push]
  rw [e]
  generalize (push id q + 0 : ZMod N → ℝ) = u
  have h1 : ∑ i, u (i + 1) = ∑ i, u i := Equiv.sum_comp (Equiv.addRight (1 : ZMod N)) u
  have h2 : rB N d (fun i => u (i + 1)) (fun i => u (i + 1)) = rB N d u u := by
    rw [ringB_form, ringB_form]
    congr 1
    rw [← Equiv.sum_comp (Equiv.addRight (1 : ZMod N)) fun i => ∑ j, u i * u j * (ringK N i j + 0)]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Equiv.sum_comp (Equiv.addRight (1 : ZMod N)) fun j => u ((Equiv.addRight 1) i) * u j * (ringK N ((Equiv.addRight 1) i) j + 0)]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp only [Equiv.coe_addRight, ringK_eq, add_sub_add_right_eq_sub]
  have h3 : (fun i => u (i + 1)) ∈ neut (ZMod N) ↔ u ∈ neut (ZMod N) := by
    change ∑ i, u (i + 1) = 0 ↔ ∑ i, u i = 0; rw [h1]
  have h4 : ∏ i, villain a (q (i + 1)) = ∏ i, villain a (q i) := Equiv.prod_comp (Equiv.addRight (1 : ZMod N)) fun i => villain a (q i)
  rw [h4]; congr 1
  unfold boltz
  by_cases hu : u ∈ neut (ZMod N)
  · rw [ite_eq_left hu, ite_eq_left (h3.2 hu), h2]
  · rw [ite_eq_right hu, ite_eq_right (h3.not.2 hu)]

/-- Momentum conservation: the average without test vanishes. -/
lemma UU_zero (d a : ℝ) {k l : ℤ} (hkl : ¬ (N:ℤ) ∣ k + l) : ∑' q, UU N d a 0 k l q = 0 := by
  obtain ⟨z, hz⟩ : ∃ z, z = e1 (k + l) (((1 : ZMod N).val : ℝ) / N) := ⟨_, rfl⟩
  have z1 : z ≠ 1 := by
    rw [hz, e1_ee, Ne, ee_eq_one (NeZero.pos N)]
    rintro ⟨w, hw⟩
    apply hkl
    rcases eq_or_ne N 1 with h | h
    · subst h; exact one_dvd _
    · have : Fact (1 < N) := ⟨by have := NeZero.pos N; omega⟩
      rw [ZMod.val_one] at hw; exact ⟨w, by simpa using hw⟩
  let E : (ZMod N → ℤ) ≃ (ZMod N → ℤ) := (Equiv.addRight (1 : ZMod N)).symm.arrowCongr (Equiv.refl ℤ)
  have hE : ∀ q, E q = fun i => q (i + 1) := fun q => rfl
  have h : ∑' q, UU N d a 0 k l q = z * ∑' q, UU N d a 0 k l q := by
    conv_rhs => rw [← E.tsum_eq]
    rw [← tsum_mul_left]
    refine tsum_congr fun q => ?_
    rw [hE]; unfold UU
    rw [wgt_shift, Um_shift k (push id q + 0), Um_shift l (push id q + 0), hz, e1_add]
    have e : push id (fun i => q (i + 1)) + 0 = fun i => (push id q + 0 : ZMod N → ℝ) (i + 1) := by funext i; simp [push]
    rw [e]; ring
  have h2 : (1 - z) * ∑' q, UU N d a 0 k l q = 0 := by linear_combination h
  exact (mul_eq_zero.1 h2).resolve_left (sub_ne_zero.2 (Ne.symm z1))
end

section
variable {d a : ℝ} {μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)} {l : Filter ℕ} {Q : ProbabilityMeasure Om}

/-- The averages `N(0)^{-1} ∑ ω(q+v) U_j U_k`. -/
lemma lim_UU (h : IsLim d a μ l Q) (hd : 0 < d) (ha : 0 < a) (v₀ J : ℕ) {c : ℤ → ℂ} (hc : Rl c) {j k : ℤ} (hj : j ≠ 0) (hk : k ≠ 0)
    (hjk : j + k ≠ 0) :
    (∀ᶠ n in l, Summable (UU (n + 4) d a (mass (n + 4) (trigF v₀ J c)) j k)) ∧
    Tendsto (fun n => (∑' q, UU (n + 4) d a (mass (n + 4) (trigF v₀ J c)) j k q) / (Z0 (n + 4) d a : ℝ)) l
      (𝓝 (-((|(j:ℝ)| * |(k:ℝ)| / d ^ 2 : ℝ) : ℂ) * ∫ ω, ev v₀ J c ω * (ω j * ω k) ∂(Q : Measure Om))) := by
  have hle := h.2.1
  have hP := h.2.2.1
  have nd : ∀ m : ℤ, m ≠ 0 → ∀ᶠ n : ℕ in l, ¬ (((n + 4 : ℕ) : ℤ) ∣ m) := fun m hm => hle (by
    filter_upwards [eventually_ge_atTop m.natAbs] with n hn hdvd
    have := Int.natAbs_dvd_natAbs.2 hdvd
    have := Nat.le_of_dvd (Int.natAbs_pos.2 hm) this
    simp at this; omega)
  have shift3 : Tendsto (fun n : ℕ => n + 3) l atTop := (tendsto_add_atTop_nat 3).mono_left hle
  have gl : ∀ m : ℤ, m ≠ 0 → Tendsto (fun n : ℕ => gk (n + 4) d m) l (𝓝 ((d / |(m:ℝ)| : ℝ) : ℂ)) := fun m hm =>
    (gk_tendsto d hm).comp shift3
  have g0 : ∀ m : ℤ, m ≠ 0 → ((d / |(m:ℝ)| : ℝ) : ℂ) ≠ 0 := fun m hm => by
    have : 0 < |(m:ℝ)| := abs_pos.2 (by exact_mod_cast hm)
    exact_mod_cast (by positivity : d / |(m:ℝ)| ≠ 0)
  have gne : ∀ m : ℤ, m ≠ 0 → ∀ᶠ n : ℕ in l, gk (n + 4) d m ≠ 0 := fun m hm => (gl m hm).eventually_ne (g0 m hm)
  have ch : ∀ n : ℕ, ∑ i, mass (n + 4) (trigF v₀ J c) i = ((v₀ : ℤ) : ℝ) := fun n => by rw [mass_trig_sum]; push_cast; rfl
  have main := fun (n : ℕ) (h1) (h2) (h3) => modes_moment (N := n + 4) hd.le ha (hP n) (mass (n + 4) (trigF v₀ J c)) (ch n) (k := j) (l := k) h1 h2 h3
  constructor
  · filter_upwards [nd j hj, nd k hk, nd _ hjk, gne j hj, gne k hk] with n h1 h2 h3 h4 h5
    have := (main n h1 h2 h3).2.1.mul_left (gk (n + 4) d j * gk (n + 4) d k)⁻¹
    refine this.congr fun q => ?_
    rw [inv_mul_cancel_left₀ (mul_ne_zero h4 h5)]
  · have I := lim_expo h v₀ J hc ((Gr.coord j).mul (Gr.coord k))
    have T := (((gl j hj).mul (gl k hk)).inv₀ (mul_ne_zero (g0 j hj) (g0 k hk))).mul I
    have e : -((|(j:ℝ)| * |(k:ℝ)| / d ^ 2 : ℝ) : ℂ) * ∫ ω, ev v₀ J c ω * (ω j * ω k) ∂(Q : Measure Om) =
        -((((d / |(j:ℝ)| : ℝ) : ℂ) * ((d / |(k:ℝ)| : ℝ) : ℂ))⁻¹ * ∫ ω, ev v₀ J c ω * (ω j * ω k) ∂(Q : Measure Om)) := by
      push_cast; rw [mul_inv, inv_div, inv_div]; ring
    rw [e]
    refine T.neg.congr' ?_
    filter_upwards [nd j hj, nd k hk, nd _ hjk, gne j hj, gne k hk] with n h1 h2 h3 h4 h5
    have m := (main n h1 h2 h3).2.2
    rw [tsum_mul_left] at m
    simp only [enc_mode _ hj, enc_mode _ hk]
    rw [m, mul_neg, neg_neg, mul_div_assoc, inv_mul_cancel_left₀ (mul_ne_zero h4 h5)]

lemma Rl.add_smul {c c' : ℤ → ℂ} (h : Rl c) (h' : Rl c') (s : ℝ) : Rl fun k => c k + s * c' k := fun k => by
  beta_reduce; rw [h k, h' k, map_add, map_mul, Complex.conj_ofReal]

lemma ph_add_smul (J : ℕ) (c c' : ℤ → ℂ) (s : ℝ) (ω : Om) : ph J (fun k => c k + s * c' k) ω = ph J c ω + s * ph J c' ω := by
  unfold ph; rw [Finset.mul_sum, ← Finset.sum_add_distrib]; exact Finset.sum_congr rfl fun k _ => by ring

/-- Differentiation in the direction of a real neutral test. -/
theorem deriv_state (h : IsLim d a μ l Q) (v₀ J : ℕ) {c c' : ℤ → ℂ} (hc : Rl c) (hc' : Rl c') {g : Om → ℂ} (hg : Gr g) :
    HasDerivAt (fun s : ℝ => ∫ ω, ev v₀ J (fun k => c k + s * c' k) ω * g ω ∂(Q : Measure Om))
      (∫ ω, ev v₀ J c ω * (Complex.I * ph J c' ω * g ω) ∂(Q : Measure Om)) 0 := by
  have sup := support h
  have gb : Gr fun ω => ph J c' ω * g ω := (ph_gr J c').mul hg
  have key := hasDerivAt_integral_of_dominated_loc_of_deriv_le (μ := (Q : Measure Om)) (𝕜 := ℝ) (s := Set.univ) (x₀ := (0:ℝ))
    (F := fun s ω => ev v₀ J (fun k => c k + s * c' k) ω * g ω)
    (F' := fun s ω => ev v₀ J (fun k => c k + s * c' k) ω * (Complex.I * ph J c' ω * g ω))
    (bound := fun ω => ‖ph J c' ω * g ω‖) Filter.univ_mem
    (Filter.Eventually.of_forall fun s => ((ev_gr v₀ J _).mul hg).1.aestronglyMeasurable)
    (lim_int h ((ev_gr v₀ J _).mul hg))
    (((ev_gr v₀ J _).mul (((Gr.const Complex.I).mul (ph_gr J c')).mul hg)).1.aestronglyMeasurable)
    (by
      filter_upwards [sup] with ω hω s _
      rw [norm_mul, ev_norm (hc.add_smul hc' s) hω.1 hω.2, one_mul, mul_assoc, norm_mul, Complex.norm_I, one_mul])
    (lim_int h gb).norm
    (Filter.Eventually.of_forall fun ω s _ => by
      have e : ∀ s : ℝ, ev v₀ J (fun k => c k + s * c' k) ω * g ω = ω 0 ^ v₀ * Complex.exp (Complex.I * (ph J c ω + (s:ℂ) * ph J c' ω)) * g ω :=
        fun s => by rw [ev, ph_add_smul]
      simp only [e]
      have h1 : HasDerivAt (fun s : ℝ => Complex.I * (ph J c ω + (s:ℂ) * ph J c' ω)) (Complex.I * ph J c' ω) s := by
        have := (((Complex.ofRealCLM.hasDerivAt (x := s)).mul_const (ph J c' ω)).const_add (ph J c ω)).const_mul Complex.I
        simpa using this
      have := (h1.cexp.const_mul (ω 0 ^ v₀)).mul_const (g ω)
      refine this.congr_deriv ?_
      unfold ev; rw [ph_add_smul]; ring)
  refine key.2.congr_deriv ?_
  simp
end

end Schmid.Scale
