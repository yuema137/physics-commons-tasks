import Schmid.WardBase

/-!
# Theorem 6.3, real tests: the two Ward identities
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

lemma ev_congr (v₀ J : ℕ) {c c' : ℤ → ℂ} (h : ∀ k, c k = c' k) : ev v₀ J c = ev v₀ J c' := by rw [funext h]

/-- (6.3) with its mirror image, for `ξ = Re(λ e^{2πinx})` and a real test of charge `v₀`. -/
theorem ward_lam {d : ℝ} (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ : ℝ, 0 < a₀ ∧ ∀ a, a₀ ≤ a →
    ∀ (μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)) (l : Filter ℕ) (Q : ProbabilityMeasure Om), IsLim d a μ l Q →
    ∀ (v₀ J n : ℕ) (c : ℤ → ℂ), Rl c → 1 ≤ n → n ≤ J → (∀ k : ℤ, (J:ℤ) < |k| + n → c k = 0) → ∀ lam : ℂ,
      ∫ ω, ev v₀ J c ω * (Complex.I * ph J (ck n lam v₀ c) ω) ∂(Q : Measure Om) = ∫ ω, ev v₀ J c ω * tau d n lam ω ∂(Q : Measure Om) := by
  obtain ⟨a₀, ha₀, H⟩ := smooth_maps_trig d hd hd1
  refine ⟨a₀, ha₀, fun a ha μ l Q h v₀ J n c hc hn hnJ hs lam => ?_⟩
  have a0 : 0 < a := ha₀.trans_le ha
  have nb := h.1
  have hle := h.2.1
  obtain ⟨S, hS⟩ : ∃ S : Finset ℤ, S = {(n:ℤ), -(n:ℤ)} := ⟨_, rfl⟩
  obtain ⟨w, hw⟩ : ∃ w : ℤ → ℂ, w = fun m : ℤ => if m = n then lam / 2 else (starRingEnd ℂ) lam / 2 := ⟨_, rfl⟩
  have hξ : ∀ x, (xi n lam x : ℂ) = ∑ m ∈ S, w m * Complex.exp (((2 * Real.pi * (m * x) : ℝ) : ℂ) * Complex.I) := fun x => by
    rw [xi_poly, hS, Finset.sum_pair (by omega), hw]; beta_reduce
    rw [ite_eq_left rfl, ite_eq_right (by omega)]; rfl
  have cont : Continuous (xi' n lam) := by
    have : Continuous (e1 n) := continuous_iff_continuousAt.2 fun x => (e1_deriv n x).continuousAt
    unfold xi'; exact Complex.continuous_re.comp (continuous_const.mul this)
  obtain ⟨s₂, hs₂, H⟩ := H S w (xi n lam) (xi' n lam) hξ (xi_deriv n lam) cont
  obtain ⟨s₀, aa, h₀, ha0, aS, sN, hK⟩ := reparam_series S w (xi n lam) (xi' n lam) hξ (xi_deriv n lam)
  obtain ⟨C₁, s₁, C₁0, hs₁, hs₁0, E1⟩ := expand hd a0 h₀ ha0 aS sN fun s hs => (hK s hs).2
  obtain ⟨C₂, C₂0, E2⟩ := second_test (n := n) (J := J) (lam := lam) (v₀ := (v₀:ℝ)) hc hs hnJ
  obtain ⟨M, hM⟩ : ∃ M, M = (∑' n, kNorm (aa n) * s₀ ^ n) / s₀ := ⟨_, rfl⟩
  have M0 : 0 ≤ M := by rw [hM]; exact div_nonneg (tsum_nonneg fun n => mul_nonneg (kNorm_nonneg _) (by positivity)) h₀.le
  obtain ⟨c', hc'⟩ : ∃ c', c' = ck n lam v₀ c := ⟨_, rfl⟩
  have rc' : Rl c' := hc' ▸ ck_rl hc
  rw [← hc']
  obtain ⟨E, hE⟩ : ∃ E : ℝ → ℂ, E = fun s : ℝ => ∫ ω, ev v₀ J (fun k => c k + s * c' k) ω * 1 ∂(Q : Measure Om) := ⟨_, rfl⟩
  obtain ⟨τ, hτ⟩ : ∃ τ : ℝ → ℂ, τ = fun s : ℝ => ∫ ω, ev v₀ J (fun k => c k + s * c' k) ω * tau d n lam ω ∂(Q : Measure Om) := ⟨_, rfl⟩
  obtain ⟨C, hC⟩ : ∃ C, C = C₁ + √(20 * d) * C₂ := ⟨_, rfl⟩
  obtain ⟨r, hr⟩ : ∃ r, r = min (min s₁ s₂) (min 1 (1 / (48 * (M + 1)))) := ⟨_, rfl⟩
  have r0 : 0 < r := by rw [hr]; positivity
  have c00 : (fun k => c k + ((0:ℝ):ℂ) * c' k) = c := by funext k; simp
  -- the main estimate
  have main : ∀ s : ℝ, |s| ≤ r → ‖E s - E 0 - s * τ s‖ ≤ C * s ^ 2 := by
    intro s hsr
    rw [hr] at hsr
    have b1 : |s| ≤ s₁ := hsr.trans ((min_le_left _ _).trans (min_le_left _ _))
    have b2 : |s| ≤ s₂ := hsr.trans ((min_le_left _ _).trans (min_le_right _ _))
    have b3 : |s| ≤ 1 := hsr.trans ((min_le_right _ _).trans (min_le_left _ _))
    have b4 : |s| * (48 * (M + 1)) ≤ 1 := by
      have := hsr.trans ((min_le_right _ _).trans (min_le_right _ _)); rwa [le_div_iff₀ (by positivity)] at this
    have b0 := b1.trans hs₁0
    have nK : kNorm (fun p => ∑' n, aa n p * (s : ℂ) ^ n) ≤ 1 / 48 := by
      refine (series_norm_le h₀ ha0 aS sN b0).trans ?_
      rw [← hM]; nlinarith [abs_nonneg s]
    have rs : Rl fun k => c k + s * c' k := hc.add_smul rc' s
    obtain ⟨g, hg1, hg2, H⟩ := H s b2
    have T2 := E2 s b3
    rw [← hc'] at T2
    obtain ⟨G, hG⟩ : ∃ G : ℝ → ℝ, G = fun x => trigF v₀ J c (x + s * xi n lam x) := ⟨_, rfl⟩
    have tG : IsTest G (C₂ * s ^ 2 + (|(v₀:ℝ)| + cn J fun k => c k + s * c' k)) v₀ := by
      have t1 := isTest_trigF v₀ J fun k => c k + s * c' k
      have e : ∀ x, G x = (trigF v₀ J c (x + s * xi n lam x) - trigF v₀ J (fun k => c k + s * c' k) x) + trigF v₀ J (fun k => c k + s * c' k) x := fun x => by
        rw [hG]; ring
      refine ⟨fun x y => ?_, fun x => ?_⟩
      · rw [e, e, add_sub_add_comm, add_mul]; exact (abs_add_le _ _).trans (add_le_add (T2.1 x y) (t1.1 x y))
      · have := T2.2 x; beta_reduce at this
        rw [e, e, this, t1.2]; ring
    obtain ⟨⟨Ψ, P1, P2⟩, -⟩ := H G _ v₀ tG a a ha ha
    have eG : (fun x => G (g x)) = trigF v₀ J c := by funext x; rw [hG]; beta_reduce; rw [hg2]
    rw [eG] at P2
    have shift3 : Tendsto (fun n : ℕ => n + 3) l atTop := (tendsto_add_atTop_nat 3).mono_left hle
    have L1 := (P1.comp shift3).sub (P2.comp shift3)
    rw [sub_self] at L1
    have L2 := lim_avg h v₀ J rs
    have L3 := lim_avg h v₀ J hc
    obtain ⟨L4, L5⟩ := lim_D1 h hd a0 v₀ J rs hn (lam := lam) h₀ (fun s hs => (hK s hs).2) fun N _ u => (E1 0 (by simpa using hs₁.le) N 0).2 u
    have e1 : E s = ∫ ω, ev v₀ J (fun k => c k + s * c' k) ω ∂(Q : Measure Om) := by rw [hE]; simp only [mul_one]
    have e2 : E 0 = ∫ ω, ev v₀ J c ω ∂(Q : Measure Om) := by rw [hE]; simp only [mul_one, c00]
    have LL := ((L2.sub L3).sub (L4.const_mul (s:ℂ))).norm
    rw [← e1, ← e2] at LL
    have eτ : τ s = ∫ ω, ev v₀ J (fun k => c k + s * c' k) ω * tau d n lam ω ∂(Q : Measure Om) := by rw [hτ]
    rw [← eτ] at LL
    have RR : Tendsto (fun m : ℕ => C * s ^ 2 + |ringAvg (m + 3 + 1) d (reparamK (xi n lam) (xi' n lam) s) a (mass (m + 3 + 1) G) -
        ringAvg (m + 3 + 1) d (fun _ _ => 0) a (mass (m + 3 + 1) (trigF v₀ J c))|) l (𝓝 (C * s ^ 2 + |(0:ℝ)|)) := (L1.abs).const_add _
    rw [abs_zero, add_zero] at RR
    refine le_of_tendsto_of_tendsto LL RR ?_
    filter_upwards [L5] with m hm
    have i1 := (E1 s b1 (m + 4) (mass (m + 4) (trigF v₀ J fun k => c k + s * c' k))).1
    rw [hm, mul_zero, sub_zero] at i1
    have i2 := avg_continuity (m + 4) (by omega) hd.le (hK s b0).2 nK a0 (F := G) (F' := trigF v₀ J fun k => c k + s * c' k) (D := C₂ * s ^ 2) (by
      rw [hG]; exact T2)
    have i3 : |ringAvg (m + 4) d (reparamK (xi n lam) (xi' n lam) s) a (mass (m + 4) G) -
        ringAvg (m + 4) d (reparamK (xi n lam) (xi' n lam) s) a (mass (m + 4) (trigF v₀ J fun k => c k + s * c' k))| ≤ √(20 * d) * C₂ * s ^ 2 := by
      refine abs_le_of_sq_le_sq ?_ (by positivity)
      refine i2.trans (le_of_eq ?_)
      have q := Real.sq_sqrt (by positivity : 0 ≤ 20 * d)
      linear_combination -(C₂ ^ 2 * (s ^ 2) ^ 2) * q
    rw [← Complex.ofReal_sub, ← Complex.ofReal_mul, ← Complex.ofReal_sub, Complex.norm_real, Real.norm_eq_abs, hC]
    change _ ≤ _ + |ringAvg (m + 4) d (reparamK (xi n lam) (xi' n lam) s) a (mass (m + 4) G) - ringAvg (m + 4) d (fun _ _ => 0) a (mass (m + 4) (trigF v₀ J c))|
    generalize ringAvg (m + 4) d (reparamK (xi n lam) (xi' n lam) s) a (mass (m + 4) G) = x1 at *
    generalize ringAvg (m + 4) d (reparamK (xi n lam) (xi' n lam) s) a (mass (m + 4) (trigF v₀ J fun k => c k + s * c' k)) = x2 at *
    generalize ringAvg (m + 4) d (fun _ _ => 0) a (mass (m + 4) (trigF v₀ J c)) = x3 at *
    generalize ringAvg (m + 4) d (fun _ _ => 0) a (mass (m + 4) (trigF v₀ J fun k => c k + s * c' k)) = x4 at *
    generalize s * D1 (m + 4) d a (aa 1) (mass (m + 4) (trigF v₀ J fun k => c k + s * c' k)) = x5 at *
    have h1 := abs_le.1 i1; have h2 := abs_le.1 i3
    have h3 := le_abs_self (x1 - x3); have h4 := neg_abs_le (x1 - x3)
    rw [abs_le]; constructor <;> nlinarith
  -- divide by `s`
  have dE := deriv_state h v₀ J hc rc' (Gr.const 1)
  have dτ := deriv_state h v₀ J hc rc' (tau_gr d n lam)
  rw [show (fun s : ℝ => ∫ ω, ev v₀ J (fun k => c k + s * c' k) ω * 1 ∂(Q : Measure Om)) = E from hE.symm] at dE
  rw [show (fun s : ℝ => ∫ ω, ev v₀ J (fun k => c k + s * c' k) ω * tau d n lam ω ∂(Q : Measure Om)) = τ from hτ.symm] at dτ
  have t1 := dE.tendsto_slope_zero
  have t2 : Tendsto τ (𝓝[≠] 0) (𝓝 (τ 0)) := dτ.continuousAt.tendsto.mono_left nhdsWithin_le_nhds
  have t3 := (t1.sub t2).norm
  have t4 : Tendsto (fun s : ℝ => C * |s|) (𝓝[≠] 0) (𝓝 0) := by
    have : Continuous fun s : ℝ => C * |s| := by fun_prop
    have := this.tendsto 0
    rw [abs_zero, mul_zero] at this; exact this.mono_left nhdsWithin_le_nhds
  have z := le_of_tendsto_of_tendsto t3 t4 (by
    have ev : ∀ᶠ t : ℝ in 𝓝[≠] 0, |t| ≤ r := nhdsWithin_le_nhds (by
      filter_upwards [Metric.ball_mem_nhds (0:ℝ) r0] with t h
      rw [Metric.mem_ball, dist_zero_right, Real.norm_eq_abs] at h; exact h.le)
    filter_upwards [ev, self_mem_nhdsWithin] with s hsr hs0
    have s0 : s ≠ 0 := hs0
    have sc : (s:ℂ) ≠ 0 := by exact_mod_cast s0
    have p := abs_pos.2 s0
    have m := main s hsr
    rw [zero_add, Complex.real_smul, show ((s⁻¹ : ℝ) : ℂ) * (E s - E 0) - τ s = (E s - E 0 - s * τ s) / s by push_cast; field_simp,
      norm_div, Complex.norm_real, Real.norm_eq_abs, div_le_iff₀ p]
    refine m.trans (le_of_eq ?_)
    rw [mul_assoc, ← sq, sq_abs])
  have z2 := sub_eq_zero.1 (norm_le_zero_iff.1 z)
  simp only [mul_one] at z2
  rw [z2, hτ]; beta_reduce; rw [c00]

/-- `Y_k = iφ(e_k)`: the derivative in the coefficient of `e_k`. -/
noncomputable def Yk (k : ℤ) (ω : Om) : ℂ := Complex.I * ω k

lemma Yk_gr (k : ℤ) : Gr (Yk k) := (Gr.const _).mul (Gr.coord k)

/-- **Theorem 6.3 for real tests**, right and left movers separated. -/
theorem ward_real {d : ℝ} (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ : ℝ, 0 < a₀ ∧ ∀ a, a₀ ≤ a →
    ∀ (μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)) (l : Filter ℕ) (Q : ProbabilityMeasure Om), IsLim d a μ l Q →
    ∀ (v₀ J n : ℕ) (c : ℤ → ℂ), Rl c → 1 ≤ n → n ≤ J → (∀ k : ℤ, (J:ℤ) < |k| + n → c k = 0) →
      ∫ ω, ev v₀ J c ω * (∑ m ∈ md J, m * wt v₀ c (m - n) * Yk m ω + (d:ℂ)⁻¹ * ∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (Yk j ω * Yk ((n - j : ℕ) : ℤ) ω))
        ∂(Q : Measure Om) = 0 ∧
      ∫ ω, ev v₀ J c ω * (∑ m ∈ md J, m * wt v₀ c (m + n) * Yk m ω - (d:ℂ)⁻¹ * ∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (Yk (-j) ω * Yk (-((n - j : ℕ) : ℤ)) ω))
        ∂(Q : Measure Om) = 0 := by
  obtain ⟨a₀, ha₀, H⟩ := ward_lam hd hd1
  refine ⟨a₀, ha₀, fun a ha μ l Q h v₀ J n c hc hn hnJ hs => ?_⟩
  obtain ⟨A, hA⟩ : ∃ A : Om → ℂ, A = fun ω => ∑ m ∈ md J, m * wt v₀ c (m - n) * Yk m ω + (d:ℂ)⁻¹ * ∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (Yk j ω * Yk ((n - j : ℕ) : ℤ) ω) := ⟨_, rfl⟩
  obtain ⟨B, hB⟩ : ∃ B : Om → ℂ, B = fun ω => ∑ m ∈ md J, m * wt v₀ c (m + n) * Yk m ω - (d:ℂ)⁻¹ * ∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (Yk (-j) ω * Yk (-((n - j : ℕ) : ℤ)) ω) := ⟨_, rfl⟩
  have gS : ∀ f : ℤ → ℂ, Gr fun ω => ∑ m ∈ md J, f m * Yk m ω := fun f => Gr.sum _ fun m _ => (Gr.const _).mul (Yk_gr m)
  have gT : ∀ f g : ℕ → ℤ, Gr fun ω => ∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (Yk (f j) ω * Yk (g j) ω) := fun f g =>
    Gr.sum _ fun j _ => (Gr.const _).mul ((Yk_gr _).mul (Yk_gr _))
  have gA : Gr A := by
    rw [hA]; exact (gS fun m => m * wt v₀ c (m - n)).add ((Gr.const _).mul (gT (fun j => j) fun j => ((n - j : ℕ) : ℤ)))
  have gB : Gr B := by
    have e : B = fun ω => ∑ m ∈ md J, m * wt v₀ c (m + n) * Yk m ω + (-(d:ℂ)⁻¹) * ∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (Yk (-j) ω * Yk (-((n - j : ℕ) : ℤ)) ω) := by
      rw [hB]; funext ω; ring
    rw [e]; exact (gS fun m => m * wt v₀ c (m + n)).add ((Gr.const _).mul (gT (fun j => -j) fun j => -((n - j : ℕ) : ℤ)))
  have iA := lim_int h ((ev_gr v₀ J c).mul gA)
  have iB := lim_int h ((ev_gr v₀ J c).mul gB)
  have key : ∀ lam : ℂ, lam * ∫ ω, ev v₀ J c ω * A ω ∂(Q : Measure Om) + (starRingEnd ℂ) lam * ∫ ω, ev v₀ J c ω * B ω ∂(Q : Measure Om) = 0 := by
    intro lam
    have k := H a ha μ l Q h v₀ J n c hc hn hnJ hs lam
    have i1 := lim_int h ((ev_gr v₀ J c).mul ((Gr.const Complex.I).mul (ph_gr J (ck n lam v₀ c))))
    have i2 := lim_int h ((ev_gr v₀ J c).mul (tau_gr d n lam))
    rw [← sub_eq_zero, ← integral_sub i1 i2] at k
    have pt : ∀ ω, ev v₀ J c ω * (Complex.I * ph J (ck n lam v₀ c) ω) - ev v₀ J c ω * tau d n lam ω =
        (Real.pi * Complex.I) * (lam * (ev v₀ J c ω * A ω) + (starRingEnd ℂ) lam * (ev v₀ J c ω * B ω)) := fun ω => by
      have p1 : Complex.I * ph J (ck n lam v₀ c) ω = (Real.pi * Complex.I) * (lam * ∑ m ∈ md J, m * wt v₀ c (m - n) * Yk m ω +
          (starRingEnd ℂ) lam * ∑ m ∈ md J, m * wt v₀ c (m + n) * Yk m ω) := by
        unfold ph ck hk Yk
        rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, Finset.mul_sum]
        exact Finset.sum_congr rfl fun m _ => by ring
      have p2 : ∀ f g : ℕ → ℤ, ∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (Yk (f j) ω * Yk (g j) ω) =
          -∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (ω (f j) * ω (g j)) := fun f g => by
        rw [← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl fun j _ => ?_
        unfold Yk; linear_combination ((j * (n - j : ℕ) : ℕ) : ℂ) * (ω (f j) * ω (g j)) * Complex.I_sq
      rw [p1, hA, hB]; beta_reduce
      rw [p2 (fun j => j) fun j => ((n - j : ℕ) : ℤ), p2 (fun j => -j) fun j => -((n - j : ℕ) : ℤ)]
      unfold tau; ring
    simp only [pt] at k
    rw [integral_const_mul, integral_add (iA.const_mul _) (iB.const_mul _), integral_const_mul, integral_const_mul] at k
    have pn : (Real.pi * Complex.I : ℂ) ≠ 0 := mul_ne_zero (by exact_mod_cast Real.pi_pos.ne') Complex.I_ne_zero
    exact (mul_eq_zero.1 k).resolve_left pn
  have k1 := key 1
  have k2 := key Complex.I
  rw [map_one, one_mul, one_mul] at k1
  rw [Complex.conj_I] at k2
  have k3 : ∫ ω, ev v₀ J c ω * A ω ∂(Q : Measure Om) - ∫ ω, ev v₀ J c ω * B ω ∂(Q : Measure Om) = 0 := by
    have : Complex.I * (∫ ω, ev v₀ J c ω * A ω ∂(Q : Measure Om) - ∫ ω, ev v₀ J c ω * B ω ∂(Q : Measure Om)) = 0 := by linear_combination k2
    exact (mul_eq_zero.1 this).resolve_left Complex.I_ne_zero
  rw [hA] at k1 k3; rw [hB] at k1 k3
  exact ⟨by linear_combination (k1 + k3) / 2, by linear_combination (k1 - k3) / 2⟩

end Schmid.Scale
