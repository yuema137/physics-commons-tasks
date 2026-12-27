import Schmid.WardLimit

/-!
# Theorem 6.3 for real tests (the Ward identities before polarisation)
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

lemma cexp_second (t : ℝ) : ‖Complex.exp ((t:ℂ) * Complex.I) - 1 - t * Complex.I‖ ≤ 2 * t ^ 2 := by
  by_cases h : |t| ≤ 1
  · have := Complex.norm_exp_sub_one_sub_id_le (x := (t:ℂ) * Complex.I) (by rw [norm_mul, Complex.norm_I, mul_one, Complex.norm_real]; exact h)
    rw [norm_mul, Complex.norm_I, mul_one, Complex.norm_real, Real.norm_eq_abs, sq_abs] at this
    nlinarith [sq_nonneg t]
  · push Not at h
    have h1 : ‖Complex.exp ((t:ℂ) * Complex.I) - 1‖ ≤ |t| := by
      have := Real.norm_exp_I_mul_ofReal_sub_one_le (x := t)
      rw [mul_comm, Real.norm_eq_abs] at this; exact this
    refine (norm_sub_le _ _).trans ?_
    rw [norm_mul, Complex.norm_I, mul_one, Complex.norm_real, Real.norm_eq_abs, ← sq_abs]
    nlinarith

/-- The density. -/
noncomputable def dens (v₀ : ℝ) (J : ℕ) (c : ℤ → ℂ) (x : ℝ) : ℝ := v₀ + (∑ k ∈ md J, c k * e1 k x).re

lemma trigF_deriv (v₀ : ℝ) (J : ℕ) (c : ℤ → ℂ) (x : ℝ) : HasDerivAt (trigF v₀ J c) (dens v₀ J c x) x := by
  have h1 : HasDerivAt (fun x => ∑ k ∈ md J, c k * (e1 k x / (2 * Real.pi * Complex.I * k))) (∑ k ∈ md J, c k * e1 k x) x := by
    refine HasDerivAt.fun_sum fun k hk => ?_
    have := ((e1_deriv k x).div_const (2 * Real.pi * Complex.I * k)).const_mul (c k)
    refine this.congr_deriv ?_
    rw [mul_div_cancel_left₀ _ (two_pi_ne (mem_md.1 hk).1)]
  have h2 := Complex.reCLM.hasFDerivAt.comp_hasDerivAt x h1
  have := ((hasDerivAt_id x).const_mul v₀).add h2
  refine this.congr_deriv ?_
  simp [dens]

/-- The derivative of the density. -/
noncomputable def dens' (J : ℕ) (c : ℤ → ℂ) (x : ℝ) : ℝ := (∑ k ∈ md J, c k * (2 * Real.pi * Complex.I * k * e1 k x)).re

lemma dens_deriv (v₀ : ℝ) (J : ℕ) (c : ℤ → ℂ) (x : ℝ) : HasDerivAt (dens v₀ J c) (dens' J c x) x := by
  have h1 : HasDerivAt (fun x => ∑ k ∈ md J, c k * e1 k x) (∑ k ∈ md J, c k * (2 * Real.pi * Complex.I * k * e1 k x)) x :=
    HasDerivAt.fun_sum fun k hk => (e1_deriv k x).const_mul (c k)
  exact (Complex.reCLM.hasFDerivAt.comp_hasDerivAt x h1).const_add v₀

lemma dens_bounds (v₀ : ℝ) (J : ℕ) (c : ℤ → ℂ) : ∃ M : ℝ, 0 ≤ M ∧ ∀ x h : ℝ, |dens v₀ J c (x + h) - dens v₀ J c x| ≤ M * |h| ∧
    |dens v₀ J c (x + h) - dens v₀ J c x - h * dens' J c x| ≤ M * h ^ 2 := by
  obtain ⟨M1, hM1⟩ : ∃ M1, M1 = ∑ k ∈ md J, ‖c k‖ * (2 * Real.pi * |(k:ℝ)|) := ⟨_, rfl⟩
  obtain ⟨M2, hM2⟩ : ∃ M2, M2 = ∑ k ∈ md J, ‖c k‖ * (2 * (2 * Real.pi * |(k:ℝ)|) ^ 2) := ⟨_, rfl⟩
  have pi0 := Real.pi_pos
  have m1 : 0 ≤ M1 := by rw [hM1]; exact Finset.sum_nonneg fun k _ => by positivity
  have m2 : 0 ≤ M2 := by rw [hM2]; exact Finset.sum_nonneg fun k _ => by positivity
  refine ⟨max M1 M2, le_max_of_le_left m1, fun x h => ⟨?_, ?_⟩⟩
  · refine le_trans ?_ (mul_le_mul_of_nonneg_right (le_max_left M1 M2) (abs_nonneg _))
    unfold dens
    rw [add_sub_add_left_eq_sub, ← Complex.sub_re, ← Finset.sum_sub_distrib, hM1, Finset.sum_mul]
    refine (Complex.abs_re_le_norm _).trans ((norm_sum_le _ _).trans (Finset.sum_le_sum fun k _ => ?_))
    rw [← mul_sub, norm_mul, mul_assoc]
    refine mul_le_mul_of_nonneg_left ?_ (norm_nonneg _)
    have := e1_sub k (x + h) x; rwa [add_sub_cancel_left] at this
  · refine le_trans ?_ (mul_le_mul_of_nonneg_right (le_max_right M1 M2) (sq_nonneg _))
    unfold dens dens'
    rw [add_sub_add_left_eq_sub, ← Complex.re_ofReal_mul, ← Complex.sub_re, ← Complex.sub_re, Finset.mul_sum, ← Finset.sum_sub_distrib,
      ← Finset.sum_sub_distrib, hM2, Finset.sum_mul]
    refine (Complex.abs_re_le_norm _).trans ((norm_sum_le _ _).trans (Finset.sum_le_sum fun k _ => ?_))
    have e : c k * e1 k (x + h) - c k * e1 k x - h * (c k * (2 * Real.pi * Complex.I * k * e1 k x)) =
        c k * (e1 k x * (Complex.exp (((2 * Real.pi * (k * h) : ℝ) : ℂ) * Complex.I) - 1 - ((2 * Real.pi * (k * h) : ℝ) : ℂ) * Complex.I)) := by
      have : e1 k (x + h) = e1 k x * Complex.exp (((2 * Real.pi * (k * h) : ℝ) : ℂ) * Complex.I) := by
        unfold e1; rw [← Complex.exp_add]; congr 1; push_cast; ring
      rw [this]; push_cast; ring
    rw [e, norm_mul, norm_mul, norm_e1, one_mul]
    refine (mul_le_mul_of_nonneg_left (cexp_second _) (norm_nonneg (c k))).trans (le_of_eq ?_)
    rw [mul_pow (2 * Real.pi) |(k:ℝ)|, sq_abs]; ring

/-- All coefficients of the density, `v₀` included. -/
noncomputable def wt (v₀ : ℝ) (c : ℤ → ℂ) (k : ℤ) : ℂ := if k = 0 then (v₀ : ℂ) else c k

/-- Coefficients of `ξ w`. -/
noncomputable def hk (n : ℕ) (lam : ℂ) (v₀ : ℝ) (c : ℤ → ℂ) (k : ℤ) : ℂ :=
  lam / 2 * wt v₀ c (k - n) + (starRingEnd ℂ) lam / 2 * wt v₀ c (k + n)

/-- Coefficients of `(ξ w)'`. -/
noncomputable def ck (n : ℕ) (lam : ℂ) (v₀ : ℝ) (c : ℤ → ℂ) (k : ℤ) : ℂ := 2 * Real.pi * Complex.I * k * hk n lam v₀ c k

section
variable {n J : ℕ} {lam : ℂ} {v₀ : ℝ} {c : ℤ → ℂ}

lemma wt_rl (hc : Rl c) : Rl (wt v₀ c) := fun k => by
  unfold wt
  by_cases h : k = 0
  · subst h; simp
  · rw [ite_eq_right h, ite_eq_right (neg_ne_zero.2 h), hc k]

lemma hk_rl (hc : Rl c) : Rl (hk n lam v₀ c) := fun k => by
  unfold hk
  rw [show -k - (n:ℤ) = -(k + n) by ring, show -k + (n:ℤ) = -(k - n) by ring, wt_rl hc, wt_rl hc]
  simp only [map_add, map_mul, map_div₀, Complex.conj_conj, map_ofNat]; ring

lemma ck_rl (hc : Rl c) : Rl (ck n lam v₀ c) := fun k => by
  unfold ck
  rw [hk_rl hc k]; simp [map_ofNat]

lemma dens_wt (hc : Rl c) (x : ℝ) : (dens v₀ J c x : ℂ) = ∑ k ∈ Finset.Icc (-(J:ℤ)) J, wt v₀ c k * e1 k x := by
  have re : ((∑ k ∈ md J, c k * e1 k x).re : ℂ) = ∑ k ∈ md J, c k * e1 k x := by
    rw [← Complex.conj_eq_iff_re, map_sum, ← sum_md_neg]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [map_mul, e1_conj, neg_neg, hc k, Complex.conj_conj]
  rw [dens, Complex.ofReal_add, re, ← Finset.add_sum_erase _ _ (Finset.mem_Icc.2 ⟨by omega, by omega⟩ : (0:ℤ) ∈ Finset.Icc (-(J:ℤ)) J)]
  congr 1
  · simp [wt, e1]
  · refine Finset.sum_congr rfl fun k hk => ?_
    rw [wt, ite_eq_right (Finset.mem_erase.1 hk).1]

/-- `ξ w = ∑ h_k e_k`. -/
lemma xi_dens (hc : Rl c) (hs : ∀ k : ℤ, (J:ℤ) < |k| + n → c k = 0) (hnJ : n ≤ J) (x : ℝ) :
    ((xi n lam x * dens v₀ J c x : ℝ) : ℂ) = ∑ k ∈ Finset.Icc (-(J:ℤ)) J, hk n lam v₀ c k * e1 k x := by
  have wz : ∀ k : ℤ, (J:ℤ) < |k| + n → wt v₀ c k = 0 := fun k hk => by
    unfold wt; rw [ite_eq_right (fun h => by subst h; simp at hk; omega), hs k hk]
  have sh : ∀ m : ℤ, |m| ≤ n → ∑ k ∈ Finset.Icc (-(J:ℤ)) J, wt v₀ c (k - m) * e1 k x = e1 m x * ∑ k ∈ Finset.Icc (-(J:ℤ)) J, wt v₀ c k * e1 k x := by
    intro m hm
    have hm' := abs_le.1 hm
    rw [Finset.mul_sum]
    symm
    refine Finset.sum_bij_ne_zero (fun k _ _ => k + m) (fun k hk h => ?_) (fun a _ _ b _ _ h => by omega) (fun b hb h => ?_) (fun k _ _ => ?_)
    · have : |k| + n ≤ J := by
        by_contra hcon; push Not at hcon
        exact h (by rw [wz k hcon]; simp)
      rw [Finset.mem_Icc] at *; have := abs_le.1 (by omega : |k| ≤ J - n); omega
    · have : |b - m| + n ≤ J := by
        by_contra hcon; push Not at hcon
        exact h (by rw [wz _ hcon]; simp)
      refine ⟨b - m, ?_, ?_, by ring⟩
      · rw [Finset.mem_Icc]; have := abs_le.1 (by omega : |b - m| ≤ J); omega
      · intro h0
        apply h
        have e : e1 b x = e1 m x * e1 (b - m) x := by rw [← e1_add]; congr 1; ring
        rw [e]; rw [show wt v₀ c (b - m) * (e1 m x * e1 (b - m) x) = e1 m x * (wt v₀ c (b - m) * e1 (b - m) x) by ring]; exact h0
    · rw [add_sub_cancel_right, e1_add]; ring
  rw [Complex.ofReal_mul, dens_wt hc, xi_poly]
  have s1 := sh n (by simp)
  have s2 := sh (-n) (by simp)
  simp only [sub_neg_eq_add] at s2
  unfold hk
  simp only [add_mul, Finset.sum_add_distrib, mul_assoc, ← Finset.mul_sum]
  rw [s1, s2]

/-- The cumulative function of `v + s dv`. -/
lemma trigF_ck (hc : Rl c) (hs : ∀ k : ℤ, (J:ℤ) < |k| + n → c k = 0) (hnJ : n ≤ J) (s x : ℝ) :
    trigF v₀ J (fun k => c k + s * ck n lam v₀ c k) x = trigF v₀ J c x + s * (xi n lam x * dens v₀ J c x) - s * (hk n lam v₀ c 0).re := by
  have h := xi_dens (n := n) (J := J) (lam := lam) (v₀ := v₀) hc hs hnJ x
  rw [← Finset.add_sum_erase _ _ (Finset.mem_Icc.2 ⟨by omega, by omega⟩ : (0:ℤ) ∈ Finset.Icc (-(J:ℤ)) J)] at h
  have h2 := congrArg Complex.re h
  rw [Complex.ofReal_re, Complex.add_re, show e1 0 x = 1 by simp [e1], mul_one] at h2
  have h3 : ∑ k ∈ md J, (c k + s * ck n lam v₀ c k) * (e1 k x / (2 * Real.pi * Complex.I * k)) =
      ∑ k ∈ md J, c k * (e1 k x / (2 * Real.pi * Complex.I * k)) + s * ∑ k ∈ md J, hk n lam v₀ c k * e1 k x := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun k hk => ?_
    have hk0 : (k:ℂ) ≠ 0 := by exact_mod_cast (mem_md.1 hk).1
    have pi0 : (Real.pi : ℂ) ≠ 0 := by exact_mod_cast Real.pi_pos.ne'
    unfold ck; field_simp
  unfold trigF
  rw [h3, Complex.add_re, Complex.re_ofReal_mul, h2, md]
  ring

/-- `v ∘ f_s = v + s dv + O(s²)` as tests, with densities in the sup norm. -/
lemma second_test (hc : Rl c) (hs : ∀ k : ℤ, (J:ℤ) < |k| + n → c k = 0) (hnJ : n ≤ J) : ∃ C : ℝ, 0 ≤ C ∧ ∀ s : ℝ, |s| ≤ 1 →
    IsTest (fun x => trigF v₀ J c (x + s * xi n lam x) - trigF v₀ J (fun k => c k + s * ck n lam v₀ c k) x) (C * s ^ 2) 0 := by
  obtain ⟨M, M0, hM⟩ := dens_bounds v₀ J c
  obtain ⟨L, hL⟩ : ∃ L, L = ‖lam‖ := ⟨_, rfl⟩
  obtain ⟨L', hL'⟩ : ∃ L', L' = 2 * Real.pi * n * ‖lam‖ := ⟨_, rfl⟩
  have L0 : 0 ≤ L := hL ▸ norm_nonneg _
  have L0' : 0 ≤ L' := by rw [hL']; have := Real.pi_pos; positivity
  have b1 : ∀ x, |xi n lam x| ≤ L := fun x => by
    unfold xi; refine (Complex.abs_re_le_norm _).trans ?_; rw [norm_mul, norm_e1, mul_one, hL]
  have b2 : ∀ x, |xi' n lam x| ≤ L' := fun x => by
    unfold xi'; refine (Complex.abs_re_le_norm _).trans ?_
    rw [norm_mul, norm_e1, mul_one, hL']; simp [abs_of_pos Real.pi_pos]
  refine ⟨M * L ^ 2 + L' * (M * L), by positivity, fun s _ => ⟨?_, fun x => ?_⟩⟩
  · obtain ⟨D, hD⟩ : ∃ D : ℝ → ℝ, D = fun x => trigF v₀ J c (x + s * xi n lam x) - trigF v₀ J (fun k => c k + s * ck n lam v₀ c k) x := ⟨_, rfl⟩
    have d1 : ∀ x, HasDerivAt D (dens v₀ J c (x + s * xi n lam x) * (1 + s * xi' n lam x) -
        (dens v₀ J c x + s * (xi' n lam x * dens v₀ J c x + xi n lam x * dens' J c x))) x := fun x => by
      have e : D = fun x => trigF v₀ J c (x + s * xi n lam x) - (trigF v₀ J c x + s * (xi n lam x * dens v₀ J c x) - s * (hk n lam v₀ c 0).re) := by
        rw [hD]; funext x; rw [trigF_ck hc hs hnJ]
      rw [e]
      have h1 : HasDerivAt (fun x => x + s * xi n lam x) (1 + s * xi' n lam x) x := (hasDerivAt_id x).add ((xi_deriv n lam x).const_mul s)
      have h2 := (trigF_deriv v₀ J c (x + s * xi n lam x)).comp x h1
      have h3 := ((xi_deriv n lam x).mul (dens_deriv v₀ J c x)).const_mul s
      exact h2.sub (((trigF_deriv v₀ J c x).add h3).sub_const _)
    have bd : ∀ x, ‖dens v₀ J c (x + s * xi n lam x) * (1 + s * xi' n lam x) -
        (dens v₀ J c x + s * (xi' n lam x * dens v₀ J c x + xi n lam x * dens' J c x))‖ ≤ (M * L ^ 2 + L' * (M * L)) * s ^ 2 := fun x => by
      obtain ⟨h1, h2⟩ := hM x (s * xi n lam x)
      rw [Real.norm_eq_abs, show dens v₀ J c (x + s * xi n lam x) * (1 + s * xi' n lam x) -
        (dens v₀ J c x + s * (xi' n lam x * dens v₀ J c x + xi n lam x * dens' J c x)) =
        (dens v₀ J c (x + s * xi n lam x) - dens v₀ J c x - s * xi n lam x * dens' J c x) +
          s * xi' n lam x * (dens v₀ J c (x + s * xi n lam x) - dens v₀ J c x) by ring]
      refine (abs_add_le _ _).trans ?_
      rw [abs_mul (s * xi' n lam x), abs_mul s (xi' n lam x)]
      rw [abs_mul] at h1
      have s0 := abs_nonneg s
      have q1 : M * (s * xi n lam x) ^ 2 ≤ M * L ^ 2 * s ^ 2 := by
        rw [mul_pow, ← sq_abs (xi n lam x)]
        have := pow_le_pow_left₀ (abs_nonneg _) (b1 x) 2
        nlinarith [mul_le_mul_of_nonneg_left this (mul_nonneg M0 (sq_nonneg s))]
      have q2 : |s| * |xi' n lam x| * |dens v₀ J c (x + s * xi n lam x) - dens v₀ J c x| ≤ (|s| * L') * (M * (|s| * L)) :=
        mul_le_mul (mul_le_mul_of_nonneg_left (b2 x) s0) (h1.trans (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (b1 x) s0) M0))
          (abs_nonneg _) (by positivity)
      have q3 : (|s| * L') * (M * (|s| * L)) = L' * (M * L) * s ^ 2 := by rw [← sq_abs s]; ring
      linarith
    intro x y
    have := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le (s := Set.univ) (fun x _ => (d1 x).hasDerivWithinAt) (fun x _ => bd x)
      convex_univ (Set.mem_univ y) (Set.mem_univ x)
    rw [Real.norm_eq_abs, Real.norm_eq_abs, hD] at this
    exact this
  · have p : xi n lam (x + 1) = xi n lam x := by
      unfold xi; have := e1_int n 1 x; push_cast at this; rw [this]
    beta_reduce
    rw [p, show x + 1 + s * xi n lam x = x + s * xi n lam x + 1 by ring, (isTest_trigF v₀ J c).2, (isTest_trigF v₀ J _).2]; ring
end

/-! ### The identity -/

section
variable {d a : ℝ} {μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)} {l : Filter ℕ} {Q : ProbabilityMeasure Om}

/-- The right side of (6.3) before division, for `ξ = Re(λ e_n)`. -/
noncomputable def tau (d : ℝ) (n : ℕ) (lam : ℂ) (ω : Om) : ℂ := (Real.pi * Complex.I / d) *
  (lam * ∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (ω j * ω ((n - j : ℕ) : ℤ)) -
    (starRingEnd ℂ) lam * ∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (ω (-j) * ω (-((n - j : ℕ) : ℤ))))

lemma tau_gr (d : ℝ) (n : ℕ) (lam : ℂ) : Gr (tau d n lam) := by
  have g : ∀ f : ℕ → ℤ, ∀ g : ℕ → ℤ, Gr fun ω : Om => ∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (ω (f j) * ω (g j)) := fun f g =>
    Gr.sum _ fun j _ => (Gr.const _).mul ((Gr.coord _).mul (Gr.coord _))
  have := (Gr.const (Real.pi * Complex.I / d)).mul (((Gr.const lam).mul (g (fun j => j) fun j => ((n - j : ℕ) : ℤ))).add
    ((Gr.const (-1)).mul ((Gr.const ((starRingEnd ℂ) lam)).mul (g (fun j => -j) fun j => -((n - j : ℕ) : ℤ)))))
  have e : tau d n lam = fun ω => (Real.pi * Complex.I / d) * (lam * ∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (ω j * ω ((n - j : ℕ) : ℤ)) +
      -1 * ((starRingEnd ℂ) lam * ∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (ω (-j) * ω (-((n - j : ℕ) : ℤ))))) := by
    funext ω; unfold tau; ring
  rw [e]; exact this

/-- The first order term converges. -/
lemma lim_D1 (h : IsLim d a μ l Q) (hd : 0 < d) (ha : 0 < a) (v₀ J : ℕ) {c : ℤ → ℂ} (hc : Rl c) {n : ℕ} (hn : 1 ≤ n) {lam : ℂ}
    {aa : ℕ → ℤ × ℤ → ℂ} {s₀ : ℝ} (h₀ : 0 < s₀)
    (hK : ∀ s : ℝ, |s| ≤ s₀ → IsSmooth (reparamK (xi n lam) (xi' n lam) s) (fun p => ∑' m, aa m p * (s : ℂ) ^ m))
    (hR : ∀ (N : ℕ) [NeZero N] (u : ZMod N → ℝ), ∃ R : ℝ, ∀ t : ℝ, |t| ≤ s₀ →
        |Df N d (fun p => ∑' m, aa m p * (t : ℂ) ^ m) u - t * Df N d (aa 1) u| ≤ t ^ 2 * R) :
    Tendsto (fun m => ((D1 (m + 4) d a (aa 1) (mass (m + 4) (trigF v₀ J c)) : ℝ) : ℂ)) l (𝓝 (∫ ω, ev v₀ J c ω * tau d n lam ω ∂(Q : Measure Om))) ∧
    ∀ᶠ m in l, D1 (m + 4) d a (aa 1) 0 = 0 := by
  have form : ∀ (m : ℕ) (v : ZMod (m + 4) → ℝ),
      (∀ j ∈ Ico 1 n, Summable (UU (m + 4) d a v j ((n - j : ℕ) : ℤ))) → (∀ j ∈ Ico 1 n, Summable (UU (m + 4) d a v (-j) (-((n - j : ℕ) : ℤ)))) →
      ((D1 (m + 4) d a (aa 1) v : ℝ) : ℂ) = d * (-(Real.pi * Complex.I) * lam * ∑ j ∈ Ico 1 n, (∑' q, UU (m + 4) d a v j ((n - j : ℕ) : ℤ) q) / (Z0 (m + 4) d a : ℝ) +
        Real.pi * Complex.I * (starRingEnd ℂ) lam * ∑ j ∈ Ico 1 n, (∑' q, UU (m + 4) d a v (-j) (-((n - j : ℕ) : ℤ)) q) / (Z0 (m + 4) d a : ℝ)) := by
    intro m v S1 S2
    unfold D1
    rw [Complex.ofReal_div, Complex.ofReal_tsum]
    have e : ∀ q, ((wgt (rB (m + 4) d) a v q * Df (m + 4) d (aa 1) (push id q + v) : ℝ) : ℂ) =
        d * (-(Real.pi * Complex.I) * lam * ∑ j ∈ Ico 1 n, UU (m + 4) d a v j ((n - j : ℕ) : ℤ) q +
          Real.pi * Complex.I * (starRingEnd ℂ) lam * ∑ j ∈ Ico 1 n, UU (m + 4) d a v (-j) (-((n - j : ℕ) : ℤ)) q) := fun q => by
      by_cases hq : push id q + v ∈ neut (ZMod (m + 4))
      · rw [Complex.ofReal_mul, first_form n lam hn h₀ hK (hR (m + 4)) hq]
        unfold UU; simp only [← Finset.mul_sum]; ring
      · have w0 : wgt (rB (m + 4) d) a v q = 0 := by unfold wgt; rw [boltz, ite_eq_right hq, mul_zero]
        unfold UU; simp [w0]
    simp only [e]
    have T1 := (summable_sum S1).mul_left (-(Real.pi * Complex.I) * lam)
    have T2 := (summable_sum S2).mul_left (Real.pi * Complex.I * (starRingEnd ℂ) lam)
    rw [tsum_mul_left, T1.tsum_add T2, tsum_mul_left, tsum_mul_left, Summable.tsum_finsetSum S1, Summable.tsum_finsetSum S2]
    simp only [← Finset.sum_div]; ring
  have nz : ∀ j ∈ Ico 1 n, (j:ℤ) ≠ 0 ∧ (((n - j : ℕ) : ℤ)) ≠ 0 ∧ (j:ℤ) + ((n - j : ℕ) : ℤ) = n := fun j hj => by
    rw [Finset.mem_Ico] at hj; omega
  have lim := fun (v₀ J : ℕ) (c : ℤ → ℂ) (hc : Rl c) => fun (j : ℕ) (hj : j ∈ Ico 1 n) => lim_UU h hd ha v₀ J hc (j := (j:ℤ)) (k := ((n - j : ℕ) : ℤ)) (nz j hj).1 (nz j hj).2.1 (by rw [(nz j hj).2.2]; omega)
  have lim' := fun (v₀ J : ℕ) (c : ℤ → ℂ) (hc : Rl c) => fun (j : ℕ) (hj : j ∈ Ico 1 n) => lim_UU h hd ha v₀ J hc (j := -(j:ℤ)) (k := -((n - j : ℕ) : ℤ)) (neg_ne_zero.2 (nz j hj).1) (neg_ne_zero.2 (nz j hj).2.1)
    (by have := (nz j hj).2.2; omega)
  constructor
  · have T := (((tendsto_finsetSum (Ico 1 n) fun j hj => (lim v₀ J c hc j hj).2).const_mul (-(Real.pi * Complex.I) * lam)).add
      ((tendsto_finsetSum (Ico 1 n) fun j hj => (lim' v₀ J c hc j hj).2).const_mul (Real.pi * Complex.I * (starRingEnd ℂ) lam))).const_mul (d:ℂ)
    have val : ∫ ω, ev v₀ J c ω * tau d n lam ω ∂(Q : Measure Om) = d * (-(Real.pi * Complex.I) * lam * ∑ j ∈ Ico 1 n,
          -((|((j:ℤ):ℝ)| * |(((n - j : ℕ) : ℤ):ℝ)| / d ^ 2 : ℝ) : ℂ) * ∫ ω, ev v₀ J c ω * (ω (j:ℤ) * ω ((n - j : ℕ) : ℤ)) ∂(Q : Measure Om) +
        Real.pi * Complex.I * (starRingEnd ℂ) lam * ∑ j ∈ Ico 1 n,
          -((|((-(j:ℤ) : ℤ):ℝ)| * |((-((n - j : ℕ) : ℤ) : ℤ):ℝ)| / d ^ 2 : ℝ) : ℂ) * ∫ ω, ev v₀ J c ω * (ω (-(j:ℤ)) * ω (-((n - j : ℕ) : ℤ))) ∂(Q : Measure Om)) := by
      have i1 : ∀ p q : ℤ, Integrable (fun ω => ev v₀ J c ω * (ω p * ω q)) (Q : Measure Om) := fun p q =>
        lim_int h ((ev_gr v₀ J c).mul ((Gr.coord p).mul (Gr.coord q)))
      have dn : (d:ℂ) ≠ 0 := by exact_mod_cast hd.ne'
      have ab : ∀ j : ℕ, (|((j:ℤ):ℝ)| = j) := fun j => by push_cast; exact abs_of_nonneg (Nat.cast_nonneg j)
      have ab' : ∀ j : ℕ, (|((-(j:ℤ) : ℤ):ℝ)| = j) := fun j => by push_cast; rw [abs_neg]; exact abs_of_nonneg (Nat.cast_nonneg j)
      simp only [ab, ab']
      have e : ∀ ω, ev v₀ J c ω * tau d n lam ω = ∑ j ∈ Ico 1 n, (Real.pi * Complex.I / d * lam * ((j * (n - j : ℕ) : ℕ) : ℂ)) * (ev v₀ J c ω * (ω j * ω ((n - j : ℕ) : ℤ))) -
          ∑ j ∈ Ico 1 n, (Real.pi * Complex.I / d * (starRingEnd ℂ) lam * ((j * (n - j : ℕ) : ℕ) : ℂ)) * (ev v₀ J c ω * (ω (-j) * ω (-((n - j : ℕ) : ℤ)))) := fun ω => by
        unfold tau
        simp only [mul_sub, Finset.mul_sum]
        congr 1 <;> exact Finset.sum_congr rfl fun j _ => by ring
      simp only [e]
      rw [integral_sub (integrable_finsetSum _ fun j _ => (i1 _ _).const_mul _) (integrable_finsetSum _ fun j _ => (i1 _ _).const_mul _),
        integral_finsetSum _ fun j _ => (i1 _ _).const_mul _, integral_finsetSum _ fun j _ => (i1 _ _).const_mul _]
      simp only [integral_const_mul]
      rw [mul_add, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun j _ => ?_
      push_cast; field_simp; ring
    rw [val]
    refine T.congr' ?_
    have ev1 : ∀ᶠ m in l, ∀ j ∈ Ico 1 n, Summable (UU (m + 4) d a (mass (m + 4) (trigF v₀ J c)) j ((n - j : ℕ) : ℤ)) :=
      (Filter.eventually_all_finset _).2 fun j hj => (lim v₀ J c hc j hj).1
    have ev2 : ∀ᶠ m in l, ∀ j ∈ Ico 1 n, Summable (UU (m + 4) d a (mass (m + 4) (trigF v₀ J c)) (-j) (-((n - j : ℕ) : ℤ))) :=
      (Filter.eventually_all_finset _).2 fun j hj => (lim' v₀ J c hc j hj).1
    filter_upwards [ev1, ev2] with m h1 h2
    exact (form m _ h1 h2).symm
  · have r0 : Rl (fun _ => 0) := fun k => by simp
    have m0 : ∀ m : ℕ, mass (m + 4) (trigF ((0:ℕ):ℝ) 0 fun _ => 0) = 0 := fun m => by
      funext i; simp [mass, trigF]
    have ev1 : ∀ᶠ m in l, ∀ j ∈ Ico 1 n, Summable (UU (m + 4) d a 0 j ((n - j : ℕ) : ℤ)) :=
      (Filter.eventually_all_finset _).2 fun j hj => by have := (lim 0 0 _ r0 j hj).1; simp only [m0] at this; exact this
    have ev2 : ∀ᶠ m in l, ∀ j ∈ Ico 1 n, Summable (UU (m + 4) d a 0 (-j) (-((n - j : ℕ) : ℤ))) :=
      (Filter.eventually_all_finset _).2 fun j hj => by have := (lim' 0 0 _ r0 j hj).1; simp only [m0] at this; exact this
    have hle := h.2.1
    filter_upwards [ev1, ev2, hle (eventually_ge_atTop n)] with m h1 h2 h3
    have nd : ¬ (((m + 4 : ℕ) : ℤ) ∣ (n:ℤ)) := fun hd => by
      have := Nat.le_of_dvd (by omega) (Int.natCast_dvd_natCast.1 hd); omega
    have f := form m 0 h1 h2
    have z1 : ∀ j ∈ Ico 1 n, (∑' q, UU (m + 4) d a 0 j ((n - j : ℕ) : ℤ) q) / (Z0 (m + 4) d a : ℝ) = 0 := fun j hj => by
      rw [UU_zero d a (by rw [(nz j hj).2.2]; exact nd), zero_div]
    have z2 : ∀ j ∈ Ico 1 n, (∑' q, UU (m + 4) d a 0 (-j) (-((n - j : ℕ) : ℤ)) q) / (Z0 (m + 4) d a : ℝ) = 0 := fun j hj => by
      rw [UU_zero d a (by rw [show -(j:ℤ) + -((n - j : ℕ) : ℤ) = -((j:ℤ) + ((n - j : ℕ) : ℤ)) by ring, (nz j hj).2.2, dvd_neg]; exact nd), zero_div]
    rw [Finset.sum_congr rfl z1, Finset.sum_congr rfl z2] at f
    simp only [Finset.sum_const_zero, mul_zero, add_zero] at f
    exact_mod_cast f
end

end Schmid.Scale
