import Schmid.WardIdentity
import Schmid.WardCheck

/-!
# Theorem 6.3 as an identity for all moments

`th ω` evaluates the dual variable `mode g` of `v_g` at `i φ_g`, that is `Yk (-g) ω`.  The Ward
identities of real tests are differentiated in the test; this gives them for every polynomial.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel MvPolynomial

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

/-- Evaluation of a polynomial in the modes on a path. -/
noncomputable def th (ω : Om) : Modes ℂ →ₐ[ℂ] ℂ :=
  aeval (Sum.elim (fun i : ℕ => Yk (-((i + 1 : ℕ) : ℤ)) ω) (fun i : ℕ => Yk ((i + 1 : ℕ) : ℤ) ω))

lemma th_mode (ω : Om) {g : ℤ} (hg : g ≠ 0) : th ω (mode g) = Yk (-g) ω := by
  unfold mode
  split_ifs with h h'
  · rw [th, aeval_X, Sum.elim_inl]; congr 1; omega
  · rw [th, aeval_X, Sum.elim_inr]; congr 1; omega
  · omega

lemma th_mR (ω : Om) (k : ℕ) : th ω (mR k) = k * Yk k ω := by
  rcases Nat.eq_zero_or_pos k with h | h
  · subst h; simp [mR]
  · rw [mR_mode, map_mul, map_natCast, th_mode ω (by omega), neg_neg]

lemma th_mL (ω : Om) (k : ℕ) : th ω (mL k) = k * Yk (-k) ω := by
  rcases Nat.eq_zero_or_pos k with h | h
  · subst h; simp [mL]
  · rw [mL_mode, map_mul, map_natCast, th_mode ω (by omega)]

lemma th_gr (p : Modes ℂ) : Gr fun ω => th ω p := by
  induction p using MvPolynomial.induction_on with
  | C a => simpa only [th, aeval_C, Algebra.algebraMap_self, RingHom.id_apply] using Gr.const a
  | add p q hp hq => simpa only [map_add] using hp.add hq
  | mul_X p i hp =>
    simp only [map_mul]
    refine hp.mul ?_
    rcases i with i | i
    · simpa only [th, aeval_X, Sum.elim_inl] using Yk_gr _
    · simpa only [th, aeval_X, Sum.elim_inr] using Yk_gr _

/-- The linear form `i φ(v - v₀)`. -/
noncomputable def lf (J : ℕ) (c : ℤ → ℂ) : Modes ℂ := ∑ k ∈ md J, C (c k) * mode (-k)

lemma th_lf (J : ℕ) (c : ℤ → ℂ) (ω : Om) : th ω (lf J c) = Complex.I * ph J c ω := by
  unfold lf ph
  rw [map_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun k hk => ?_
  rw [map_mul, th_mode ω (by have := (mem_md.1 hk).1; omega), neg_neg, th, aeval_C, Yk]
  simp only [Algebra.algebraMap_self, RingHom.id_apply]; ring

lemma sum_ext {M : Type*} [AddCommMonoid M] {J J' : ℕ} (hJ : J ≤ J') {f : ℤ → M} (hf : ∀ k : ℤ, (J:ℤ) < |k| → f k = 0) :
    ∑ k ∈ md J, f k = ∑ k ∈ md J', f k := by
  refine Finset.sum_subset (fun k hk => ?_) fun k hk hk' => hf k ?_
  · rw [mem_md] at *; omega
  · rw [mem_md] at *; by_contra hc; rw [not_lt, abs_le] at hc; exact hk' ⟨hk.1, hc.1, hc.2⟩

lemma lf_ext {J J' : ℕ} (hJ : J ≤ J') {c : ℤ → ℂ} (hc : ∀ k : ℤ, (J:ℤ) < |k| → c k = 0) : lf J c = lf J' c :=
  sum_ext hJ fun k hk => by rw [hc k hk]; simp

lemma ev_ext (v₀ : ℕ) {J J' : ℕ} (hJ : J ≤ J') {c : ℤ → ℂ} (hc : ∀ k : ℤ, (J:ℤ) < |k| → c k = 0) (ω : Om) :
    ev v₀ J c ω = ev v₀ J' c ω := by
  unfold ev ph; rw [sum_ext hJ fun k hk => by rw [hc k hk, zero_mul]]

lemma lf_add (J : ℕ) (c c' : ℤ → ℂ) (s : ℂ) : lf J (fun k => c k + s * c' k) = lf J c + C s * lf J c' := by
  unfold lf; rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun k _ => by rw [C_add, C_mul]; ring

section
variable {d a : ℝ} {μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)} {l : Filter ℕ} {Q : ProbabilityMeasure Om}

lemma th_C (ω : Om) (z : ℂ) : th ω (C z) = z := by rw [th, aeval_C]; rfl

/-- Differentiating in the test turns the identity for real tests into one for all polynomials. -/
theorem all_moments (h : IsLim d a μ l Q) (v₀ n : ℕ) (D : Derivation ℂ (Modes ℂ) (Modes ℂ)) (V : Modes ℂ)
    (H : ∀ (J : ℕ) (c : ℤ → ℂ), Rl c → n ≤ J → (∀ k : ℤ, (J:ℤ) < |k| + n → c k = 0) →
      ∫ ω, ev v₀ J c ω * th ω (D (lf J c) + V) ∂(Q : Measure Om) = 0) (p : Modes ℂ) :
    ∫ ω, ω 0 ^ v₀ * th ω (D p + V * p) ∂(Q : Measure Om) = 0 := by
  obtain ⟨S, hS⟩ : ∃ S : Modes ℂ → Prop, S = fun p => ∀ (J : ℕ) (c : ℤ → ℂ), Rl c → n ≤ J → (∀ k : ℤ, (J:ℤ) < |k| + n → c k = 0) →
      ∫ ω, ev v₀ J c ω * th ω (D (lf J c) * p + D p + V * p) ∂(Q : Measure Om) = 0 := ⟨_, rfl⟩
  have int : ∀ (J : ℕ) (c : ℤ → ℂ) (q : Modes ℂ), Integrable (fun ω => ev v₀ J c ω * th ω q) (Q : Measure Om) :=
    fun J c q => lim_int h ((ev_gr v₀ J c).mul (th_gr q))
  have Sadd : ∀ p q, S p → S q → S (p + q) := by
    rw [hS]; intro p q hp hq J c hc hn hs
    have e : (fun ω => ev v₀ J c ω * th ω (D (lf J c) * (p + q) + D (p + q) + V * (p + q))) = fun ω =>
        ev v₀ J c ω * th ω (D (lf J c) * p + D p + V * p) + ev v₀ J c ω * th ω (D (lf J c) * q + D q + V * q) := by
      funext ω; rw [← mul_add, ← map_add, map_add D]; congr 2; ring
    rw [e, integral_add (int _ _ _) (int _ _ _), hp J c hc hn hs, hq J c hc hn hs, add_zero]
  have Ssm : ∀ (z : ℂ) p, S p → S (C z * p) := by
    rw [hS]; intro z p hp J c hc hn hs
    have e : (fun ω => ev v₀ J c ω * th ω (D (lf J c) * (C z * p) + D (C z * p) + V * (C z * p))) = fun ω =>
        z * (ev v₀ J c ω * th ω (D (lf J c) * p + D p + V * p)) := by
      funext ω
      have : D (C z * p) = C z * D p := by rw [← smul_eq_C_mul, D.map_smul, smul_eq_C_mul]
      rw [this, show D (lf J c) * (C z * p) + C z * D p + V * (C z * p) = C z * (D (lf J c) * p + D p + V * p) by ring, map_mul (th ω), th_C]
      ring
    rw [e, integral_const_mul, hp J c hc hn hs, mul_zero]
  have S1 : S 1 := by
    rw [hS]; intro J c hc hn hs
    have := H J c hc hn hs
    simpa only [mul_one, Derivation.map_one_eq_zero, add_zero] using this
  have Smul : ∀ p, S p → ∀ (J' : ℕ) (c' : ℤ → ℂ), Rl c' → (∀ k : ℤ, (J':ℤ) < |k| → c' k = 0) → S (p * lf J' c') := by
    intro p hp J' c' hc' hs'
    rw [hS] at hp ⊢
    intro J c hc hn hs
    obtain ⟨K, hK⟩ : ∃ K, K = max J (J' + n) := ⟨_, rfl⟩
    have J1 : J ≤ K := by omega
    have J2 : J' ≤ K := by omega
    have sJ : ∀ k : ℤ, (J:ℤ) < |k| → c k = 0 := fun k hk => hs k (by omega)
    have sK : ∀ k : ℤ, (K:ℤ) < |k| + n → c k = 0 := fun k hk => hs k (by omega)
    have sK' : ∀ k : ℤ, (K:ℤ) < |k| + n → c' k = 0 := fun k hk => hs' k (by omega)
    rw [lf_ext J1 sJ, lf_ext J2 hs']
    simp only [ev_ext v₀ J1 sJ]
    obtain ⟨A, hA⟩ : ∃ A, A = D (lf K c) * p + D p + V * p := ⟨_, rfl⟩
    have d1 := deriv_state h v₀ K hc hc' (th_gr A)
    have d2 := deriv_state h v₀ K hc hc' (th_gr (D (lf K c') * p))
    have d3 := (hasDerivAt_id' (0:ℝ)).ofReal_comp.mul d2
    have d4 := d1.add d3
    have z : (fun s : ℝ => ∫ ω, ev v₀ K (fun k => c k + s * c' k) ω * th ω A ∂(Q : Measure Om)) +
        (fun s : ℝ => (s : ℂ)) * (fun s : ℝ => ∫ ω, ev v₀ K (fun k => c k + s * c' k) ω * th ω (D (lf K c') * p) ∂(Q : Measure Om)) = fun _ => 0 := by
      funext s
      rw [Pi.add_apply, Pi.mul_apply, ← integral_const_mul, ← integral_add (int _ _ _) ((int _ _ _).const_mul _)]
      have := hp K (fun k => c k + s * c' k) (hc.add_smul hc' s) (hn.trans J1) (fun k hk => by rw [sK k hk, sK' k hk]; ring)
      rw [← this]
      refine integral_congr_ae (Eventually.of_forall fun ω => ?_)
      beta_reduce
      have e1 : D (lf K fun k => c k + s * c' k) = D (lf K c) + C (s:ℂ) * D (lf K c') := by
        rw [lf_add, map_add, ← smul_eq_C_mul, D.map_smul, smul_eq_C_mul]
      rw [e1, hA, show (D (lf K c) + C (s:ℂ) * D (lf K c')) * p + D p + V * p = (D (lf K c) * p + D p + V * p) + C (s:ℂ) * (D (lf K c') * p) by ring,
        map_add (th ω) (D (lf K c) * p + D p + V * p), map_mul (th ω) (C (s:ℂ)), th_C]
      ring
    have d5 := d4.congr_of_eventuallyEq (Eventually.of_forall fun s => (congrFun z s).symm)
    have d6 := d5.unique (hasDerivAt_const (0:ℝ) (0:ℂ))
    have e0 : ∀ ω, ev v₀ K (fun k => c k + ((0:ℝ):ℂ) * c' k) ω = ev v₀ K c ω := fun ω => by simp
    simp only [e0] at d6
    rw [Complex.ofReal_zero, zero_mul, add_zero, Complex.ofReal_one, one_mul] at d6
    rw [← d6, ← integral_add (lim_int h ((ev_gr v₀ K c).mul (((Gr.const _).mul (ph_gr K c')).mul (th_gr A)))) (int _ _ _)]
    refine integral_congr_ae (Eventually.of_forall fun ω => ?_)
    beta_reduce
    rw [← th_lf, hA, Derivation.leibniz, ← mul_add, ← map_mul, ← map_add]
    congr 2; simp only [smul_eq_mul]; ring
  have Sall : S p := by
    induction p using MvPolynomial.induction_on with
    | C z => simpa using Ssm z 1 S1
    | add p q hp hq => exact Sadd _ _ hp hq
    | mul_X p i hp =>
      have key : ∀ g : ℕ, 1 ≤ g → S (p * mode g) ∧ S (p * mode (-g)) := by
        intro g hg
        have gz : (g:ℤ) ≠ 0 := by omega
        obtain ⟨c1, h1⟩ : ∃ c1 : ℤ → ℂ, c1 = fun k : ℤ => if k = (g:ℤ) then 1 else if k = -(g:ℤ) then 1 else 0 := ⟨_, rfl⟩
        obtain ⟨c2, h2⟩ : ∃ c2 : ℤ → ℂ, c2 = fun k : ℤ => if k = (g:ℤ) then Complex.I else if k = -(g:ℤ) then -Complex.I else 0 := ⟨_, rfl⟩
        have r1 : Rl c1 := fun k => by
          rw [h1]; beta_reduce
          split_ifs <;> first | omega | simp
        have r2 : Rl c2 := fun k => by
          rw [h2]; beta_reduce
          split_ifs <;> first | omega | simp
        have s1 : ∀ k : ℤ, (g:ℤ) < |k| → c1 k = 0 := fun k hk => by
          have a1 : k ≠ g := by rintro rfl; rw [abs_of_pos (by omega)] at hk; omega
          have a2 : k ≠ -g := by rintro rfl; rw [abs_neg, abs_of_pos (by omega)] at hk; omega
          rw [h1]; simp [a1, a2]
        have s2 : ∀ k : ℤ, (g:ℤ) < |k| → c2 k = 0 := fun k hk => by
          have a1 : k ≠ g := by rintro rfl; rw [abs_of_pos (by omega)] at hk; omega
          have a2 : k ≠ -g := by rintro rfl; rw [abs_neg, abs_of_pos (by omega)] at hk; omega
          rw [h2]; simp [a1, a2]
        have two : ∀ c : ℤ → ℂ, (∀ k : ℤ, k ≠ g → k ≠ -g → c k = 0) → lf g c = C (c g) * mode (-g) + C (c (-g)) * mode g := by
          intro c hc
          unfold lf
          rw [← Finset.sum_subset (s₁ := {(g:ℤ), -(g:ℤ)}) (fun k hk => ?_) (fun k _ hk => ?_), Finset.sum_pair (by omega), neg_neg]
          · rw [mem_md]; simp only [Finset.mem_insert, Finset.mem_singleton] at hk; omega
          · simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hk
            rw [hc k hk.1 hk.2]; simp
        have q1 := Smul p hp g c1 r1 s1
        have q2 := Smul p hp g c2 r2 s2
        rw [two c1 (fun k a1 a2 => by rw [h1]; simp [a1, a2])] at q1
        rw [two c2 (fun k a1 a2 => by rw [h2]; simp [a1, a2])] at q2
        have ng : -(g:ℤ) ≠ g := by omega
        have v1 : c1 g = 1 := by rw [h1]; simp
        have v2 : c1 (-g) = 1 := by rw [h1]; simp
        have v3 : c2 g = Complex.I := by rw [h2]; simp
        have v4 : c2 (-g) = -Complex.I := by rw [h2]; simp [ng]
        rw [v1, v2] at q1
        rw [v3, v4] at q2
        have I2 : (C Complex.I : Modes ℂ) * C Complex.I = -1 := by rw [← C_mul, Complex.I_mul_I]; simp
        have H2 : (C (1/2) : Modes ℂ) * 2 = 1 := by
          rw [show (2 : Modes ℂ) = C 2 from (map_ofNat C 2).symm, ← C_mul]; norm_num
        constructor
        · have := Sadd _ _ (Ssm (1/2) _ q1) (Ssm (1/2 * Complex.I) _ q2)
          convert this using 1
          rw [C_mul, C_1, C_neg]
          linear_combination (-(p * mode g)) * H2 + (C (1/2) * p * mode g - C (1/2) * p * mode (-g)) * I2
        · have := Sadd _ _ (Ssm (1/2) _ q1) (Ssm (-(1/2 * Complex.I)) _ q2)
          convert this using 1
          rw [C_neg, C_mul, C_1, C_neg]
          linear_combination (-(p * mode (-g))) * H2 + (C (1/2) * p * mode (-g) - C (1/2) * p * mode g) * I2
      rcases i with i | i
      · have := (key (i + 1) (by omega)).1
        rwa [show (mode ((i + 1 : ℕ) : ℤ) : Modes ℂ) = X (Sum.inl i) by
          rw [mode, ite_eq_left (by omega)]; congr 2] at this
      · have := (key (i + 1) (by omega)).2
        rwa [show (mode (-((i + 1 : ℕ) : ℤ)) : Modes ℂ) = X (Sum.inr i) by
          rw [mode, ite_eq_right (by omega), ite_eq_left (by omega)]; congr 2] at this
  rw [hS] at Sall
  have := Sall n (fun _ => 0) (fun k => by simp) le_rfl (fun _ _ => rfl)
  have l0 : lf n (fun _ => 0) = 0 := by unfold lf; simp
  have e0 : ∀ ω, ev v₀ n (fun _ => 0) ω = ω 0 ^ v₀ := fun ω => by unfold ev ph; simp
  simpa only [l0, e0, map_zero, zero_mul, zero_add] using this

lemma sum_shift {J : ℕ} (n : ℤ) {f : ℤ → ℂ} (h1 : ∀ k, k ∉ md J → f k = 0) (h2 : ∀ k, k ∉ md J → f (k + n) = 0) :
    ∑ k ∈ md J, f k = ∑ k ∈ md J, f (k + n) := by
  rw [← tsum_eq_sum (L := SummationFilter.unconditional ℤ) h1, ← tsum_eq_sum (L := SummationFilter.unconditional ℤ) h2, ← Equiv.tsum_eq (Equiv.addRight n)]; rfl

lemma quad_sum (n : ℕ) (Y : ℕ → ℂ) : ∑ x ∈ antidiagonal n, ((x.1:ℂ) * Y x.1) * ((x.2:ℂ) * Y x.2) =
    ∑ j ∈ Ico 1 n, ((j * (n - j : ℕ) : ℕ) : ℂ) * (Y j * Y (n - j)) := by
  rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun i j => ((i:ℂ) * Y i) * ((j:ℂ) * Y j)) n]
  symm
  refine (Finset.sum_congr rfl fun j _ => ?_).trans (Finset.sum_subset (fun j hj => ?_) fun j hj hj' => ?_)
  · push_cast; ring
  · rw [Finset.mem_Ico] at hj; rw [Finset.mem_range]; omega
  · rw [Finset.mem_Ico] at hj'; rw [Finset.mem_range] at hj
    have : j = 0 ∨ n - j = 0 := by omega
    rcases this with h | h <;> rw [h] <;> simp

/-- The linear part. -/
lemma lin_sum {J n : ℕ} (hn1 : 1 ≤ n) (hn : n ≤ J) {c : ℤ → ℂ} (hs : ∀ k : ℤ, (J:ℤ) < |k| + n → c k = 0) (v₀ : ℕ) (Y : ℤ → ℂ)
    {s : ℤ} (hsn : s = n ∨ s = -n) :
    ∑ m ∈ md J, m * wt v₀ c (m - s) * Y m = s * v₀ * Y s + ∑ k ∈ md J, c k * ((k + s : ℤ) * Y (k + s)) := by
  obtain ⟨c', hc'⟩ : ∃ c' : ℤ → ℂ, c' = fun k => if k = 0 then 0 else c k := ⟨_, rfl⟩
  have e1 : ∀ m : ℤ, (m:ℂ) * wt v₀ c (m - s) * Y m = (if m = s then (s * v₀ * Y s : ℂ) else 0) + m * c' (m - s) * Y m := by
    intro m
    unfold wt; rw [hc']; beta_reduce
    by_cases hm : m = s
    · subst hm; simp
    · have : m - s ≠ 0 := by omega
      simp [hm, this]
  have hsm : s ∈ md J := by rw [mem_md]; omega
  simp only [e1]
  rw [Finset.sum_add_distrib, Finset.sum_ite_eq' (md J) s, ite_eq_left hsm]
  congr 1
  rw [sum_shift s]
  · refine Finset.sum_congr rfl fun k hk => ?_
    rw [add_sub_cancel_right, hc']; beta_reduce; rw [ite_eq_right (mem_md.1 hk).1]; ring
  · intro k hk
    by_cases k0 : k = 0
    · subst k0; simp
    have : c' (k - s) = 0 := by
      rw [hc']; beta_reduce; split_ifs with h
      · rfl
      · refine hs _ ?_
        rw [mem_md] at hk
        have : (J:ℤ) < |k| := by by_contra hh; rw [not_lt, abs_le] at hh; exact hk ⟨k0, hh.1, hh.2⟩
        have t := abs_add_le (k - s) s
        have t' : |s| = n := by rcases hsn with r | r <;> rw [r] <;> simp
        rw [sub_add_cancel] at t; omega
    rw [this]; simp
  · intro k hk
    have : c' (k + s - s) = 0 := by
      rw [add_sub_cancel_right, hc']; beta_reduce; split_ifs with h
      · rfl
      · refine hs _ ?_
        rw [mem_md] at hk
        have : (J:ℤ) < |k| := by by_contra hh; rw [not_lt, abs_le] at hh; exact hk ⟨h, hh.1, hh.2⟩
        omega
    rw [this]; simp

/-- **Theorem 6.3**, transposed form: the moments of `P_*` are killed by all Ward operators. -/
theorem ward_poly {d : ℝ} (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ : ℝ, 0 < a₀ ∧ ∀ a, a₀ ≤ a →
    ∀ (μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)) (l : Filter ℕ) (Q : ProbabilityMeasure Om), IsLim d a μ l Q →
    ∀ (v₀ n : ℕ), 1 ≤ n → ∀ p : Modes ℂ,
      ∫ ω, ω 0 ^ v₀ * th ω (wardR (v₀:ℂ) (d:ℂ) n p) ∂(Q : Measure Om) = 0 ∧
      ∫ ω, ω 0 ^ v₀ * th ω (wardL (v₀:ℂ) (d:ℂ) n p) ∂(Q : Measure Om) = 0 := by
  obtain ⟨a₀, ha₀, H⟩ := ward_real hd hd1
  refine ⟨a₀, ha₀, fun a ha μ l Q h v₀ n hn p => ⟨?_, ?_⟩⟩
  · unfold wardR
    refine all_moments h v₀ n (sR n) _ (fun J c hc hnJ hs => ?_) p
    rw [← (H a ha μ l Q h v₀ J n c hc hn hnJ hs).1]
    refine integral_congr_ae (Eventually.of_forall fun ω => ?_)
    beta_reduce; congr 1
    have L := lin_sum hn hnJ hs v₀ (fun m => Yk m ω) (Or.inl rfl)
    have q := quad_sum n (fun j => Yk j ω)
    beta_reduce at L q
    rw [show (((v₀:ℕ):ℝ)) = (v₀:ℝ) from rfl] at L
    rw [L, ← q]
    have s1 : th ω (sR n (lf J c)) = ∑ k ∈ md J, c k * ((k + n : ℤ) * Yk (k + n) ω) := by
      unfold lf; rw [map_sum, map_sum]
      refine Finset.sum_congr rfl fun k hk => ?_
      rw [← smul_eq_C_mul, Derivation.map_smul, smul_eq_C_mul, map_mul, th_C, sR_mode n (by have := (mem_md.1 hk).1; omega), map_mul, map_intCast]
      by_cases hz : k + n = 0
      · rw [show (n:ℤ) - -k = 0 by omega, hz]; simp
      · rw [th_mode ω (by omega), show (n:ℤ) - -k = k + n by ring, show -(-k - (n:ℤ)) = k + n by ring]
    rw [map_add, s1, map_add, map_mul, map_mul, map_sum, th_C, th_C, th_mR]
    simp only [map_mul, th_mR]; push_cast; ring
  · unfold wardL
    refine all_moments h v₀ n (sL n) _ (fun J c hc hnJ hs => ?_) p
    rw [← neg_eq_zero, ← integral_neg, ← (H a ha μ l Q h v₀ J n c hc hn hnJ hs).2]
    refine integral_congr_ae (Eventually.of_forall fun ω => ?_)
    beta_reduce; rw [← mul_neg]; congr 1
    have L := lin_sum hn hnJ hs v₀ (fun m => Yk m ω) (Or.inr rfl)
    have q := quad_sum n (fun j => Yk (-j) ω)
    beta_reduce at L q
    simp only [sub_neg_eq_add] at L
    rw [L, ← q]
    have s1 : th ω (sL n (lf J c)) = -∑ k ∈ md J, c k * ((k + -n : ℤ) * Yk (k + -n) ω) := by
      unfold lf; rw [map_sum, map_sum, ← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun k hk => ?_
      rw [← smul_eq_C_mul, Derivation.map_smul, smul_eq_C_mul, map_mul, th_C, sL_mode n (by have := (mem_md.1 hk).1; omega), map_mul, map_intCast]
      by_cases hz : k + -n = 0
      · rw [show (n:ℤ) + -k = 0 by omega, hz]; simp
      · rw [th_mode ω (by omega), show (n:ℤ) + -k = -(k + -n) by ring, show -(-k + (n:ℤ)) = k + -n by ring]; push_cast; ring
    rw [map_add, s1, map_add, map_mul, map_mul, map_sum, th_C, th_C, th_mL]
    simp only [map_mul, th_mL]; push_cast; ring
end

end Schmid.Scale
