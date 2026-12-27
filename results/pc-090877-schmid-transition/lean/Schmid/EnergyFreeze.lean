import Schmid.TiltedGas
import Schmid.StateInterface
import Schmid.EnergyDef

/-!
# Theorem 8.2 from Lemma 8.1

`mode_freeze` : if the dichotomy holds at `d`, then for `d' < d` every mode of the ring at `d'` freezes:
`⟨|X(e_j)|²⟩_{N,d'} → 0` for `N → ∞`, every `j ≥ 1`.  The comparison (`TiltedGas.lean`) is made at fixed `N`; only the
limit state at `d` is used.  The factor in the exponent of the density is half of the one in the paper: then the
comparison holds for all large `N` with a density which does not depend on `N`.
-/

namespace Schmid.Scale

open Finset Filter Topology MeasureTheory Schmid.Kernel

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

section
variable {N : ℕ} [NeZero N]

/-- Modes of a real part of a character. -/
lemma Um_re (k l : ℤ) (c : ℂ) : Um N k (fun i => (c * e1 l ((i.val : ℝ) / N)).re) =
    (c * ∑ i : ZMod N, e1 (k + l) ((i.val : ℝ) / N) + (starRingEnd ℂ) c * ∑ i : ZMod N, e1 (k - l) ((i.val : ℝ) / N)) / 2 := by
  unfold Um
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, Finset.sum_div]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Complex.re_eq_add_conj, map_mul, e1_conj, sub_eq_add_neg, e1_add, e1_add]; ring

lemma im_eq_re (z : ℂ) : z.im = (-Complex.I * z).re := by simp

/-- `B(Re e_k, Re e_k) = B(Im e_k, Im e_k)` for the masses of `e_k`. -/
noncomputable def bet (N : ℕ) (d : ℝ) (k : ℤ) : ℝ := d * Ch N k * N * ‖kap N k‖ ^ 2

lemma sum_e1_zero : ∑ i : ZMod N, e1 0 ((i.val : ℝ) / N) = N := by simp [e1_zero]

lemma wv_orth (d : ℝ) {k l : ℤ} (h1 : ¬ (N:ℤ) ∣ k + l) (h2 : k = l ∨ ¬ (N:ℤ) ∣ k - l) :
    (rB N d (fun i => (wv N k i).re) (fun i => (wv N l i).re) = (if k = l then bet N d k else 0) ∧
      rB N d (fun i => (wv N k i).im) (fun i => (wv N l i).re) = 0) ∧
    (rB N d (fun i => (wv N k i).re) (fun i => (wv N l i).im) = 0 ∧
      rB N d (fun i => (wv N k i).im) (fun i => (wv N l i).im) = (if k = l then bet N d k else 0)) := by
  have ek : ∀ u, BC (rB N d) (wv N k) u = 2 * d * Ch N k * kap N k * Um N k u := fun u => BC_eigen d k (kap N k) u
  have uR : Um N k (fun i => (wv N l i).re) = (starRingEnd ℂ) (kap N l) * (if k = l then (N:ℂ) else 0) / 2 := by
    refine (Um_re k l (kap N l)).trans ?_
    rw [sum_e1 h1, mul_zero, zero_add]
    rcases h2 with h | h
    · subst h; rw [sub_self, sum_e1_zero]; simp
    · have : k ≠ l := fun e => h (by rw [e, sub_self]; exact dvd_zero _)
      rw [sum_e1 h]; simp [this]
  have uI : Um N k (fun i => (wv N l i).im) = Complex.I * ((starRingEnd ℂ) (kap N l) * (if k = l then (N:ℂ) else 0) / 2) := by
    have e : (fun i : ZMod N => (wv N l i).im) = fun i => ((-Complex.I * kap N l) * e1 l ((i.val : ℝ) / N)).re := by
      funext i; rw [im_eq_re, wv]; congr 1; ring
    rw [e, Um_re, sum_e1 h1, mul_zero, zero_add]
    rcases h2 with h | h
    · subst h; rw [sub_self, sum_e1_zero]; simp; ring
    · have : k ≠ l := fun e => h (by rw [e, sub_self]; exact dvd_zero _)
      rw [sum_e1 h]; simp [this]
  have key : 2 * (d:ℂ) * Ch N k * kap N k * ((starRingEnd ℂ) (kap N l) * (if k = l then (N:ℂ) else 0) / 2) =
      (((if k = l then bet N d k else 0) : ℝ) : ℂ) := by
    split_ifs with h
    · subst h
      have := Complex.mul_conj' (kap N k)
      unfold bet; push_cast
      linear_combination (d:ℂ) * Ch N k * N * this
    · simp
  constructor
  · have h := ek (fun i => (wv N l i).re)
    rw [uR, key] at h; unfold BC at h
    have a := congrArg Complex.re h; have b := congrArg Complex.im h
    simp at a b
    exact ⟨a, b⟩
  · have h := ek (fun i => (wv N l i).im)
    rw [uI, mul_left_comm, key] at h; unfold BC at h
    have a := congrArg Complex.re h; have b := congrArg Complex.im h
    simp at a b
    exact ⟨a, b⟩

/-- The real vectors `Re e_k`, `Im e_k`. -/
noncomputable def bb (N : ℕ) [NeZero N] (p : ℕ × Bool) (i : ZMod N) : ℝ := if p.2 then (wv N p.1 i).re else (wv N p.1 i).im

/-- The density `exp(-½ c ∑_{k<K} k |ω_k|²)`. -/
noncomputable def FK (c : ℝ) (K : ℕ) (ω : Om) : ℝ := Real.exp (-(∑ k ∈ range K, c * k * ‖ω (k:ℤ)‖ ^ 2) / 2)

/-- `⟨|X(e_j)|²⟩`. -/
noncomputable def Vj (N : ℕ) [NeZero N] (d a : ℝ) (j : ℕ) : ℝ :=
  ringVar N d (fun _ _ => 0) a (fun i => (wv N j i).re) + ringVar N d (fun _ _ => 0) a (fun i => (wv N j i).im)

lemma mode_sq (x : ZMod N → ℝ) (k : ℤ) : ‖modeX N k x‖ ^ 2 = (∑ i, (wv N k i).re * x i) ^ 2 + (∑ i, (wv N k i).im * x i) ^ 2 := by
  rw [modeX_split, ← Complex.normSq_eq_norm_sq, Complex.normSq_add_mul_I]

lemma nat_ndvd {k : ℕ} (h : 0 < k) (h2 : k < N) : ¬ (N:ℤ) ∣ k := fun hd => by
  have := Int.le_of_dvd (by exact_mod_cast h) hd; omega

lemma mode_compare {d' d θ a : ℝ} (hd' : 0 ≤ d') (hθ : 0 < θ) (e : (1 + θ) * d' = d) (ha : 0 < a) {μ : Measure (ZMod N → ℝ)}
    (h : IsPath (rB N d) a μ) {K : ℕ} (hK : 2 * K < N) {c : ℝ} (c0 : 0 ≤ c) (hc : ∀ k ∈ range K, k ≠ 0 → c * k * bet N d k ≤ θ)
    {j : ℕ} (j0 : 0 < j) (jN : j < N) :
    Vj N d' a j * ∫ x, FK c K (enc N x) ∂μ ≤ ∫ x, ‖enc N x j‖ ^ 2 * FK c K (enc N x) ∂μ := by
  have hd : 0 ≤ d := by rw [← e]; positivity
  have pr := h.1
  obtain ⟨s, hs⟩ : ∃ s : Finset (ℕ × Bool), s = ((range K).erase 0) ×ˢ (univ : Finset Bool) := ⟨_, rfl⟩
  have ms : ∀ p ∈ s, 0 < p.1 ∧ p.1 < K := fun p hp => by
    rw [hs, Finset.mem_product, Finset.mem_erase, Finset.mem_range] at hp; omega
  have neu : ∀ k : ℕ, 0 < k → k < N → ∑ i, (wv N k i).re = 0 ∧ ∑ i, (wv N k i).im = 0 := fun k h1 h2 => sum_re_im (sum_wv (nat_ndvd h1 h2))
  have sF : ∀ x : ZMod N → ℝ, Real.exp (-(∑ p ∈ s, c * p.1 * (∑ i, bb N p i * x i) ^ 2) / 2) = FK c K (enc N x) := fun x => by
    unfold FK; congr 3
    rw [hs, Finset.sum_product, ← Finset.sum_erase (range K) (a := 0) (by simp)]
    refine Finset.sum_congr rfl fun k hk => ?_
    rw [Fintype.sum_bool, enc_mode x (by exact_mod_cast (Finset.mem_erase.1 hk).1), mode_sq]
    simp only [bb, if_true, Bool.false_eq_true, if_false]; ring
  have orth : ∀ p ∈ s, ∀ q ∈ s, rB N d (bb N p) (bb N q) = if p = q then bet N d p.1 else 0 := by
    rintro ⟨k, x⟩ hp ⟨l, y⟩ hq
    obtain ⟨k0, kK⟩ := ms _ hp
    obtain ⟨l0, lK⟩ := ms _ hq
    simp only at k0 kK l0 lK
    obtain ⟨⟨o1, o2⟩, o3, o4⟩ := wv_orth (N := N) d (k := k) (l := l) (by exact_mod_cast nat_ndvd (N := N) (k := k + l) (by omega) (by omega))
      (by
        rcases eq_or_ne k l with h | h
        · left; exact_mod_cast h
        · right; intro hd
          have := Int.le_of_dvd (b := |(k:ℤ) - l|) (by rw [abs_pos]; omega) ((dvd_abs _ _).2 hd)
          have := abs_le.1 (le_refl |(k:ℤ) - l|)
          rcases abs_cases ((k:ℤ) - l) <;> omega)
    cases x <;> cases y <;> simp only [bb, if_true, Bool.false_eq_true, if_false, Prod.mk.injEq, and_true, and_false, reduceCtorEq]
    · refine o4.trans ?_; simp
    · exact o2
    · exact o3
    · refine o1.trans ?_; simp
  have T := fun (v : ZMod N → ℝ) (hv : ∑ i, v i = 0) => tilt_compare (rB_symm d) (rB_nonneg hd) ha h (b := bb N) s
    (fun p hp => by
      obtain ⟨k0, kK⟩ := ms p hp
      obtain ⟨n1, n2⟩ := neu p.1 k0 (by omega)
      unfold bb; split_ifs
      · exact n1
      · exact n2)
    (fun p hp q hq hpq => by rw [orth p hp q hq, ite_eq_right hpq])
    (t := fun p => c * p.1) (fun p _ => by positivity) hθ
    (fun p hp => by
      rw [orth p hp p hp, ite_eq_left rfl]
      obtain ⟨k0, kK⟩ := ms p hp
      exact hc p.1 (Finset.mem_range.2 kK) k0.ne')
    (rB_symm d') (rB_nonneg hd') (fun u _ => le_of_eq (by
      unfold rB; rw [ringB_form, ringB_form, ← e]; ring)) hv
  simp only [sF] at T
  obtain ⟨n1, n2⟩ := neu j j0 jN
  have t1 := T _ n1
  have t2 := T _ n2
  have cFK : Continuous fun x : ZMod N → ℝ => FK c K (enc N x) := by
    have := enc_cont (N := N); unfold FK; fun_prop
  have bFK : ∀ x : ZMod N → ℝ, 0 ≤ FK c K (enc N x) ∧ FK c K (enc N x) ≤ 1 := fun x => by
    refine ⟨(Real.exp_pos _).le, Real.exp_le_one_iff.2 ?_⟩
    have : 0 ≤ ∑ k ∈ range K, c * k * ‖enc N x (k:ℤ)‖ ^ 2 := Finset.sum_nonneg fun k _ => by positivity
    linarith
  have q : ∀ v : ZMod N → ℝ, ∑ i, v i = 0 → Integrable (fun x => (∑ i, v i * x i) ^ 2 * FK c K (enc N x)) μ := fun v hv =>
    (path_sq h hv).mono' (Continuous.aestronglyMeasurable (by fun_prop)) (Filter.Eventually.of_forall fun x => by
      rw [Real.norm_eq_abs, abs_of_nonneg (mul_nonneg (sq_nonneg _) (bFK x).1)]; exact mul_le_of_le_one_right (sq_nonneg _) (bFK x).2)
  have e3 : ∀ x : ZMod N → ℝ, ‖enc N x j‖ ^ 2 * FK c K (enc N x) = (∑ i, (wv N j i).re * x i) ^ 2 * FK c K (enc N x) +
      (∑ i, (wv N j i).im * x i) ^ 2 * FK c K (enc N x) := fun x => by
    rw [enc_mode x (by exact_mod_cast j0.ne'), mode_sq]; ring
  simp only [e3]
  rw [integral_add (q _ n1) (q _ n2)]
  unfold Vj ringVar
  rw [add_mul]
  exact add_le_add t1 t2
end

lemma bet_tendsto (d : ℝ) {k : ℕ} (hk : k ≠ 0) : Tendsto (fun n : ℕ => bet (n + 4) d k) atTop (𝓝 (d / (2 * k))) := by
  have hk' : (k:ℤ) ≠ 0 := by exact_mod_cast hk
  have h1 := (Ch_tendsto hk').comp (tendsto_add_atTop_nat 3)
  have h2 := ((kap_tendsto hk').comp (tendsto_add_atTop_nat 3)).norm.pow 2
  have h := (h1.mul h2).const_mul d
  rw [show d * (1 / (2 * |((k:ℤ):ℝ)|) * ‖(1:ℂ)‖ ^ 2) = d / (2 * k) by
    rw [Int.cast_natCast, abs_of_nonneg (Nat.cast_nonneg k)]; simp; ring] at h
  refine h.congr fun n => ?_
  simp only [Function.comp, norm_mul, Complex.norm_natCast]
  have : ((n + 3 + 1 : ℕ) : ℝ) ≠ 0 := by positivity
  change _ = d * Ch (n + 3 + 1) k * ((n + 3 + 1 : ℕ) : ℝ) * ‖kap (n + 3 + 1) k‖ ^ 2
  field_simp

/-- A limit state exists along every ultrafilter; same proof as `exists_limit`, which gives one filter only. -/
theorem exists_limit_along {d : ℝ} (hd : 0 ≤ d) {a : ℝ} (ha : 0 < a) (U : Ultrafilter ℕ) (hU : (U : Filter ℕ) ≤ atTop) :
    ∃ μ Q, IsLim d a μ (U : Filter ℕ) Q := by
  have hB : ∀ n : ℕ, ∃ μ : Measure (ZMod (n + 4) → ℝ), IsPath (rB (n + 4) d) a μ := fun n =>
    ring_measure (rB_symm d) (rB_nonneg hd) ha
  choose μ hμ using hB
  have pr := fun n => (hμ n).1
  obtain ⟨P, hP⟩ : ∃ P : ℕ → ProbabilityMeasure Om, ∀ n, (P n : Measure Om) = (μ n).map (enc (n + 4)) :=
    ⟨fun n => ⟨(μ n).map (enc (n + 4)), Measure.isProbabilityMeasure_map enc_cont.measurable.aemeasurable⟩, fun _ => rfl⟩
  have ue : UE P := fun J t ht => by
    obtain ⟨C, C0, hC⟩ := unif_exp hd J ht
    refine ⟨C, C0, fun n => ?_⟩
    have cG : Continuous fun ω => Real.exp (t * Gs J ω) := Real.continuous_exp.comp (continuous_const.mul (Gs_cont J))
    obtain ⟨h1, h2⟩ := hC (n + 4) (by omega) a (μ n) (hμ n)
    rw [hP n, integrable_map_measure cG.aestronglyMeasurable enc_cont.measurable.aemeasurable,
      integral_map enc_cont.measurable.aemeasurable cG.aestronglyMeasurable]
    exact ⟨h1, h2⟩
  have tight : IsTightMeasureSet {((ν : ProbabilityMeasure Om) : Measure Om) | ν ∈ Set.range P} := by
    rw [isTightMeasureSet_iff_exists_isCompact_measure_compl_le]
    intro ε hε
    obtain ⟨ε', h0, hsum⟩ := ENNReal.exists_pos_sum_of_countable' hε.ne' ℤ
    -- for each mode a radius
    have rad : ∀ k : ℤ, ∃ R : ℝ, ∀ n, (P n : Measure Om) {ω | R < ‖ω k‖} ≤ ε' k := by
      intro k
      obtain ⟨C, C0, hC⟩ := ue k.natAbs 1 zero_le_one
      obtain ⟨R, hR⟩ : ∃ R : ℝ, ENNReal.ofReal (C * Real.exp (-R)) ≤ ε' k := by
        have t1 : Tendsto (fun R : ℝ => ENNReal.ofReal (C * Real.exp (-R))) atTop (𝓝 0) := by
          have := (ENNReal.continuous_ofReal.tendsto _).comp ((Real.tendsto_exp_neg_atTop_nhds_zero).const_mul C)
          rw [mul_zero, ENNReal.ofReal_zero] at this; exact this
        exact ((ENNReal.tendsto_nhds_zero.1 t1) _ (h0 k)).exists
      refine ⟨R, fun n => le_trans ?_ hR⟩
      obtain ⟨i1, i2⟩ := hC n
      have g : ∀ ω : Om, ‖ω k‖ ≤ Gs k.natAbs ω := fun ω => by
        unfold Gs
        rcases eq_or_ne k 0 with h | h
        · subst h; exact le_add_of_nonneg_right (Finset.sum_nonneg fun _ _ => norm_nonneg _)
        · have := Finset.single_le_sum (f := fun k => ‖ω k‖) (fun _ _ => norm_nonneg _) (mem_md.2 ⟨h, by omega, by omega⟩ : k ∈ md k.natAbs)
          beta_reduce at this
          exact this.trans (le_add_of_nonneg_left (norm_nonneg _))
      have ms : MeasurableSet {ω : Om | R < ‖ω k‖} := (isOpen_lt continuous_const (by fun_prop)).measurableSet
      have := mul_meas_ge_le_integral_of_nonneg (μ := (P n : Measure Om)) (f := fun ω => Real.exp (1 * Gs k.natAbs ω))
        (Filter.Eventually.of_forall fun ω => (Real.exp_pos _).le) i1 (Real.exp R)
      have m2 : (P n : Measure Om).real {ω | Real.exp R ≤ Real.exp (1 * Gs k.natAbs ω)} ≤ C * Real.exp (-R) := by
        rw [Real.exp_neg, ← div_eq_mul_inv, le_div_iff₀ (Real.exp_pos _), mul_comm]; exact this.trans i2
      refine (measure_mono (t := {ω | Real.exp R ≤ Real.exp (1 * Gs k.natAbs ω)}) fun ω hω => ?_).trans ?_
      · change R < ‖ω k‖ at hω
        change Real.exp R ≤ _
        rw [Real.exp_le_exp, one_mul]; exact hω.le.trans (g ω)
      · rw [← ENNReal.ofReal_toReal (measure_ne_top (P n : Measure Om) _)]
        exact ENNReal.ofReal_le_ofReal m2
    choose R hR using rad
    refine ⟨Set.pi Set.univ fun k => Metric.closedBall (0:ℂ) (R k), isCompact_univ_pi fun k => isCompact_closedBall _ _, ?_⟩
    rintro _ ⟨ν, ⟨n, rfl⟩, rfl⟩
    have sub : (Set.pi Set.univ fun k => Metric.closedBall (0:ℂ) (R k))ᶜ ⊆ ⋃ k : ℤ, {ω : Om | R k < ‖ω k‖} := fun ω hω => by
      by_contra hcon
      apply hω
      intro k _
      rw [mem_closedBall_zero_iff]
      by_contra h2; push Not at h2
      exact hcon (Set.mem_iUnion.2 ⟨k, h2⟩)
    calc _ ≤ _ := measure_mono sub
      _ ≤ ∑' k, (P n : Measure Om) {ω | R k < ‖ω k‖} := measure_iUnion_le _
      _ ≤ ∑' k, ε' k := ENNReal.tsum_le_tsum fun k => hR k n
      _ ≤ ε := hsum.le
  have cpt := isCompact_closure_of_isTightMeasureSet tight
  obtain ⟨Q, _, hQ⟩ := cpt.ultrafilter_le_nhds (Ultrafilter.map P U) (by
    rw [Ultrafilter.coe_map, le_principal_iff, Filter.mem_map]
    exact Filter.univ_mem' fun n => subset_closure ⟨n, rfl⟩)
  exact ⟨μ, Q, U.neBot, hU, hμ, P, hP, ue, hQ⟩

section
variable {d a : ℝ} {μ : ∀ n : ℕ, Measure (ZMod (n + 4) → ℝ)} {l : Filter ℕ} {Q : ProbabilityMeasure Om}

lemma lim_real (h : IsLim d a μ l Q) {g : Om → ℝ} (hg : Gr fun ω => (g ω : ℂ)) : Integrable g (Q : Measure Om) ∧
    Tendsto (fun n => ∫ x, g (enc (n + 4) x) ∂(μ n)) l (𝓝 (∫ ω, g ω ∂(Q : Measure Om))) := by
  refine ⟨(lim_int h hg).re, ?_⟩
  have t := (Complex.continuous_re.tendsto _).comp (lim_tendsto h hg)
  rw [integral_complex_ofReal, Complex.ofReal_re] at t
  refine t.congr fun n => ?_
  simp only [Function.comp]
  rw [integral_complex_ofReal, Complex.ofReal_re]

lemma FK_bd {c : ℝ} (hc : 0 ≤ c) (K : ℕ) (ω : Om) : 0 ≤ FK c K ω ∧ FK c K ω ≤ 1 := by
  refine ⟨(Real.exp_pos _).le, Real.exp_le_one_iff.2 ?_⟩
  have : 0 ≤ ∑ k ∈ range K, c * k * ‖ω (k:ℤ)‖ ^ 2 := Finset.sum_nonneg fun k _ => by positivity
  linarith

lemma FK_cont (c : ℝ) (K : ℕ) : Continuous (FK c K) := by unfold FK; fun_prop

lemma FK_gr {c : ℝ} (hc : 0 ≤ c) (K : ℕ) : Gr fun ω => (FK c K ω : ℂ) := by
  refine ⟨Complex.continuous_ofReal.comp (FK_cont c K), 0, 0, 1, le_rfl, zero_le_one, fun ω => ?_⟩
  rw [Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (FK_bd hc K ω).1]; simpa using (FK_bd hc K ω).2

lemma sq_gr (k : ℤ) : Gr fun ω : Om => ((‖ω k‖ ^ 2 : ℝ) : ℂ) := by
  refine ⟨Complex.continuous_ofReal.comp (by fun_prop), k.natAbs, 1, 2, zero_le_one, zero_le_two, fun ω => ?_⟩
  rw [Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _), one_mul]
  have h := sq_le_exp ‖ω k‖
  rw [abs_of_nonneg (norm_nonneg _)] at h
  exact h.trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 (coord_le k ω)) zero_le_two)

/-- The inequality of Theorem 8.2 in the limit. -/
lemma limit_ineq (h : IsLim d a μ l Q) {d' θ : ℝ} (hd' : 0 < d') (hθ : 0 < θ) (e : (1 + θ) * d' = d) (ha : 0 < a) (K : ℕ) {j : ℕ}
    (j0 : 0 < j) {ε : ℝ} (hε : ∀ᶠ n in l, ε ≤ Vj (n + 4) d' a j) :
    ε * ∫ ω, FK (θ / d) K ω ∂(Q : Measure Om) ≤ ∫ ω, ‖ω j‖ ^ 2 * FK (θ / d) K ω ∂(Q : Measure Om) := by
  have nb := h.1
  have hd : 0 < d := by rw [← e]; positivity
  have c0 : 0 ≤ θ / d := by positivity
  have t1 := (lim_real h (FK_gr c0 K)).2
  have g2 : Gr fun ω : Om => ((‖ω j‖ ^ 2 * FK (θ / d) K ω : ℝ) : ℂ) := by
    have := (sq_gr j).mul (FK_gr c0 K)
    simpa only [Complex.ofReal_mul] using this
  have t2 := (lim_real h g2).2
  have ev : ∀ᶠ n : ℕ in atTop, ∀ k ∈ range K, k ≠ 0 → θ / d * k * bet (n + 4) d k ≤ θ := by
    rw [Filter.eventually_all_finset]
    intro k _
    rcases eq_or_ne k 0 with h0 | h0
    · exact Filter.Eventually.of_forall fun n h1 => absurd h0 h1
    · have k0 : (0:ℝ) < k := by exact_mod_cast Nat.pos_of_ne_zero h0
      have t := (bet_tendsto d h0).const_mul (θ / d * k)
      rw [show θ / d * k * (d / (2 * k)) = θ / 2 by field_simp] at t
      filter_upwards [t.eventually_lt_const (show θ / 2 < θ by linarith)] with n hn _ using hn.le
  refine le_of_tendsto_of_tendsto (t1.const_mul ε) t2 ?_
  filter_upwards [hε, h.2.1 ev, h.2.1 (eventually_ge_atTop (2 * K + j))] with n h1 h2 h3
  refine le_trans ?_ (mode_compare hd'.le hθ e ha (h.2.2.1 n) (by omega) c0 h2 j0 (by omega))
  exact mul_le_mul_of_nonneg_right h1 (integral_nonneg fun x => (FK_bd c0 K _).1)
end

/-- **Theorem 8.2**, as a limit of ring averages, from the dichotomy at `d > d'`. -/
theorem mode_freeze {d' d : ℝ} (hd' : 0 < d') (hdd : d' < d) (hd1 : d < 1) (H : EnergyDichotomy d) :
    ∃ a₁ : ℝ, 0 < a₁ ∧ ∀ a, a₁ ≤ a → ∀ j : ℕ, 0 < j → Tendsto (fun n : ℕ => Vj (n + 4) d' a j) atTop (𝓝 0) := by
  have hd : 0 < d := hd'.trans hdd
  obtain ⟨a₀, a00, HD⟩ := H
  obtain ⟨a₂, C, a20, C0, HC⟩ := constant_prob hd hd1
  refine ⟨max a₀ a₂, lt_max_of_lt_left a00, fun a ha j j0 => ?_⟩
  have a0 : 0 < a := a00.trans_le ((le_max_left _ _).trans ha)
  obtain ⟨θ, hθ⟩ : ∃ θ, θ = d / d' - 1 := ⟨_, rfl⟩
  have θ0 : 0 < θ := by rw [hθ, sub_pos, one_lt_div hd']; exact hdd
  have e : (1 + θ) * d' = d := by rw [hθ]; field_simp; ring
  have c0 : 0 < θ / d := by positivity
  have V0 : ∀ᶠ n : ℕ in atTop, 0 ≤ Vj (n + 4) d' a j := by
    filter_upwards [eventually_ge_atTop j] with n hn
    obtain ⟨n1, n2⟩ := sum_re_im (sum_wv (nat_ndvd (N := n + 4) j0 (by omega)))
    exact add_nonneg (ringVar_nonneg hd'.le smooth_zero.1 smooth_zero.2 a0 n1) (ringVar_nonneg hd'.le smooth_zero.1 smooth_zero.2 a0 n2)
  rw [Metric.tendsto_nhds]
  by_contra hcon
  push Not at hcon
  obtain ⟨ε, ε0, hε⟩ := hcon
  have fr : ∃ᶠ n : ℕ in atTop, ε ≤ Vj (n + 4) d' a j := by
    have := (Filter.not_eventually.1 hε).and_eventually V0
    refine this.mono fun n hn => ?_
    have h1 : ε ≤ dist (Vj (n + 4) d' a j) 0 := not_not.1 hn.1
    rw [dist_zero_right, Real.norm_eq_abs, abs_of_nonneg hn.2] at h1; exact h1
  have nb : (atTop ⊓ 𝓟 {n : ℕ | ε ≤ Vj (n + 4) d' a j}).NeBot := Filter.frequently_iff_neBot.1 fr
  obtain ⟨U, hU⟩ : ∃ U : Ultrafilter ℕ, (U : Filter ℕ) ≤ atTop ⊓ 𝓟 {n : ℕ | ε ≤ Vj (n + 4) d' a j} := Ultrafilter.exists_le _
  obtain ⟨μ, Q, h⟩ := exists_limit_along hd.le a0 U (hU.trans inf_le_left)
  have hev : ∀ᶠ n in (U : Filter ℕ), ε ≤ Vj (n + 4) d' a j := (hU.trans inf_le_right) (Filter.mem_principal_self _)
  have I := fun K : ℕ => limit_ineq h hd' θ0 e a0 K j0 hev
  have cst := HC a ((le_max_right _ _).trans ha) μ U Q h
  have dic := HD a ((le_max_left _ _).trans ha) μ U Q h
  -- the denominator
  have den : ∀ K : ℕ, C ≤ ∫ ω, FK (θ / d) K ω ∂(Q : Measure Om) := fun K => by
    have ms : MeasurableSet {ω : Om | ∀ k ≠ 0, ω k = 0} := by
      have : {ω : Om | ∀ k ≠ 0, ω k = 0} = ⋂ k : ℤ, {ω : Om | k ≠ 0 → ω k = 0} := by ext ω; simp
      rw [this]
      refine MeasurableSet.iInter fun k => ?_
      by_cases hk : k = 0
      · simp [hk]
      · simp only [ne_eq, hk, not_false_eq_true, true_imp_iff]
        exact (isClosed_eq (by fun_prop) continuous_const).measurableSet
    refine cst.trans ?_
    rw [← integral_indicator_one ms]
    refine integral_mono ((integrable_const (1:ℝ)).indicator ms) (lim_real h (FK_gr c0.le K)).1 fun ω => ?_
    by_cases hω : ω ∈ {ω : Om | ∀ k ≠ 0, ω k = 0}
    · rw [Set.indicator_of_mem hω]
      refine le_of_eq ?_
      unfold FK
      rw [Finset.sum_eq_zero, neg_zero, zero_div, Real.exp_zero]; · rfl
      intro k _
      rcases eq_or_ne k 0 with h0 | h0
      · subst h0; simp
      · rw [hω (k:ℤ) (by exact_mod_cast h0)]; simp
    · rw [Set.indicator_of_notMem hω]; exact (FK_bd c0.le K ω).1
  -- the numerator
  have num : Tendsto (fun K : ℕ => ∫ ω, ‖ω j‖ ^ 2 * FK (θ / d) K ω ∂(Q : Measure Om)) atTop (𝓝 0) := by
    rw [show (0:ℝ) = ∫ ω : Om, 0 ∂(Q : Measure Om) by simp]
    refine tendsto_integral_of_dominated_convergence (fun ω : Om => ‖ω j‖ ^ 2) (fun K => ?_) (lim_real h (sq_gr j)).1 (fun K => ?_) ?_
    · have := FK_cont (θ / d) K
      exact Continuous.aestronglyMeasurable (by fun_prop)
    · refine Filter.Eventually.of_forall fun ω => ?_
      rw [Real.norm_eq_abs, abs_of_nonneg (mul_nonneg (sq_nonneg _) (FK_bd c0.le K ω).1)]
      exact mul_le_of_le_one_right (sq_nonneg _) (FK_bd c0.le K ω).2
    · filter_upwards [dic] with ω hω
      rcases hω with h0 | h0
      · rw [h0 j (by exact_mod_cast j0.ne')]; simp
      · have t := (not_summable_iff_tendsto_nat_atTop_of_nonneg fun k : ℕ => by positivity).1 h0
        have t2 : Tendsto (fun K => FK (θ / d) K ω) atTop (𝓝 0) := by
          have := (t.const_mul_atTop (show 0 < θ / d / 2 by positivity))
          refine (Real.tendsto_exp_neg_atTop_nhds_zero.comp this).congr fun K => ?_
          unfold FK; simp only [Function.comp]; congr 1
          rw [Finset.mul_sum, neg_div, Finset.sum_div]; congr 1
          exact Finset.sum_congr rfl fun k _ => by ring
        simpa using t2.const_mul (‖ω j‖ ^ 2)
  have := ge_of_tendsto' num fun K => (mul_le_mul_of_nonneg_left (den K) ε0.le).trans (I K)
  nlinarith [mul_pos ε0 C0]

end Schmid.Scale
