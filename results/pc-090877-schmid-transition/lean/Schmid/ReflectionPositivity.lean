import Schmid.LatticeKernel
import Schmid.GaussianRP
import Schmid.Monotone

/-!
# Reflection positivity of the junction on a time lattice (item M1), and its consequence

Lattice: `2n` times `m L/(2n)`, `m ∈ ZMod (2n)`.  Free measure: the centred Gaussian vector with
covariance `C(m) = L⁻¹ ∑_{k ∈ ZMod (2n)} cos(2πkm/2n)/(A(ŵ_k) + ε)`; `ε > 0` regularises the zero
mode.  The vector is realised by independent standard Gaussians `ξ (k,b)`, `0 ≤ k ≤ n`:
`X_m = ∑_k τ_k (ξ (k,false) cos θ_k m + ξ (k,true) sin θ_k m)`.  Interaction: `exp(h ∑_m cos X_m)`.

* `lattice_rp` : `E[f(X₀..X_{n-1}) f(X_{-1}..X_{-n}) exp(h ∑ cos X_m)] ≥ 0` (M1).
* `lattice_antitone` : the lattice version of `P(w_k)` is nonincreasing, `1 ≤ k ≤ n-1` (via
  `fourier_antitone`).
-/

namespace Schmid.Lat

open MeasureTheory ProbabilityTheory Finset Matrix

section
variable {n : ℕ} [NeZero n]

/-- Multiplicity of the mode `k` in `ZMod (2n)`: 1 for `k = 0, n` and 2 in between. -/
def mult (n k : ℕ) : ℝ := (if k < n then 1 else 0) + (if k = 0 then 0 else 1)

lemma mult_nonneg (n k : ℕ) : 0 ≤ mult n k := by unfold mult; split_ifs <;> norm_num
lemma mult_le (n k : ℕ) : mult n k ≤ 2 := by unfold mult; split_ifs <;> norm_num
lemma mult_mid {k : ℕ} (h1 : 1 ≤ k) (h2 : k < n) : mult n k = 2 := by
  unfold mult; rw [ite_eq_left h2, ite_eq_right (by omega)]; norm_num

lemma sum_fold {f : ZMod (2 * n) → ℝ} (hf : ∀ k, f (-k) = f k) :
    ∑ k, f k = ∑ k ∈ range (n + 1), mult n k * f (k : ZMod (2 * n)) := by
  rw [sum_halves]
  simp only [mult, add_mul, sum_add_distrib]
  congr 1
  · rw [sum_range_succ, Finset.sum_range]; simp
  · rw [sum_range_succ', Finset.sum_range]
    simp only [Nat.succ_ne_zero, ite_true, ite_false, zero_mul, add_zero, one_mul]
    refine sum_congr rfl fun i _ => ?_
    rw [← hf]; congr 1; push_cast; ring

lemma sum_range_zmod {N : ℕ} [NeZero N] (h : ZMod N → ℝ) :
    ∑ t ∈ range N, h (t : ZMod N) = ∑ x : ZMod N, h x := by
  refine Finset.sum_nbij' (fun t => (t : ZMod N)) ZMod.val (by simp) (fun x _ => ?_)
    (fun t ht => ?_) (fun x _ => ?_) (fun _ _ => rfl)
  · exact mem_range.2 (ZMod.val_lt x)
  · exact ZMod.val_natCast_of_lt (mem_range.1 ht)
  · simp

/-- Amplitude of the mode `k` on the lattice. -/
noncomputable def tau (n : ℕ) [NeZero n] (α M κ L ε : ℝ) (k : ℕ) : ℝ :=
  √(mult n k / (L * sym α M κ L ε (k : ZMod (2 * n))))

/-- Mode labels. -/
def modes (n : ℕ) : Finset (ℕ × Bool) := range (n + 1) ×ˢ univ

/-- Coefficients of the lattice process. -/
noncomputable def coef (n : ℕ) [NeZero n] (α M κ L ε : ℝ) (m : ZMod (2 * n)) (p : ℕ × Bool) : ℝ :=
  tau n α M κ L ε p.1 * (if p.2 then sn (p.1 : ZMod (2 * n)) m else cs (p.1 : ZMod (2 * n)) m)

variable {Ω : Type*} [MeasurableSpace Ω]

/-- The lattice process. -/
noncomputable def proc (n : ℕ) [NeZero n] (α M κ L ε : ℝ) (ξ : ℕ × Bool → Ω → ℝ) (ω : Ω)
    (m : ZMod (2 * n)) : ℝ := ∑ p ∈ modes n, coef n α M κ L ε m p * ξ p ω

lemma sum_modes (n : ℕ) (f : ℕ × Bool → ℝ) :
    ∑ p ∈ modes n, f p = ∑ k ∈ range (n + 1), (f (k, false) + f (k, true)) := by
  rw [modes, sum_product]
  exact sum_congr rfl fun k _ => by rw [Fintype.sum_bool, add_comm]

variable {α M κ L ε : ℝ} {ξ : ℕ × Bool → Ω → ℝ} {P : Measure Ω}

lemma tau_sq (hα : 0 ≤ α) (hM : 0 ≤ M) (hκ : 0 ≤ κ) (hL : 0 < L) (hε : 0 < ε) (k : ℕ) :
    tau n α M κ L ε k ^ 2 = mult n k / (L * sym α M κ L ε (k : ZMod (2 * n))) :=
  Real.sq_sqrt (div_nonneg (mult_nonneg _ _) (mul_pos hL (sym_pos hα hM hκ hL hε _)).le)

/-- The covariance of the lattice process. -/
noncomputable def covL (n : ℕ) [NeZero n] (α M κ L ε : ℝ) (m : ZMod (2 * n)) : ℝ :=
  2 * n / L * ft (fun k => (sym α M κ L ε k)⁻¹) m

lemma cov_eq (hα : 0 ≤ α) (hM : 0 ≤ M) (hκ : 0 ≤ κ) (hL : 0 < L) (hε : 0 < ε) (a b : ZMod (2 * n)) :
    ∑ p ∈ modes n, coef n α M κ L ε a p * coef n α M κ L ε b p = covL n α M κ L ε (a - b) := by
  have hn : (n : ℝ) ≠ 0 := by exact_mod_cast NeZero.ne n
  rw [covL, ft, sum_fold (f := fun k => (sym α M κ L ε k)⁻¹ * cs k (a - b))
    (fun k => by rw [sym_neg, cs_neg']), sum_modes, mul_sum, mul_sum]
  refine sum_congr rfl fun k _ => ?_
  have h1 := tau_sq (n := n) hα hM hκ hL hε k
  have h2 := (sym_pos (n := n) hα hM hκ hL hε k).ne'
  simp only [coef, Bool.false_eq_true, ite_true, ite_false]
  rw [cs_sub]
  calc _ = tau n α M κ L ε k ^ 2 * (cs (k : ZMod (2 * n)) a * cs (k : ZMod (2 * n)) b +
        sn (k : ZMod (2 * n)) a * sn (k : ZMod (2 * n)) b) := by ring
    _ = _ := by rw [h1]; push_cast; field_simp

lemma proc_cgauss (hξ : IIDStd ξ P) (hα : 0 ≤ α) (hM : 0 ≤ M) (hκ : 0 ≤ κ) (hL : 0 < L) (hε : 0 < ε) :
    CGauss (proc n α M κ L ε ξ) (fun a b => covL n α M κ L ε (a - b)) P := by
  have := hξ.cgauss (modes n) (coef n α M κ L ε)
  simp only [cov_eq hα hM hκ hL hε] at this
  exact this

lemma proc_meas (hξ : IIDStd ξ P) : Measurable (proc n α M κ L ε ξ) :=
  measurable_pi_lambda _ fun _ => Finset.measurable_sum _ fun p _ => (hξ.meas p).const_mul _

/-- The interaction. -/
noncomputable def pot {ι : Type*} [Fintype ι] (h : ℝ) (x : ι → ℝ) : ℝ :=
  Real.exp (h * ∑ m, Real.cos (x m))

lemma pot_meas {ι : Type*} [Fintype ι] (h : ℝ) : Measurable (pot (ι := ι) h) := by
  unfold pot; fun_prop
lemma pot_pos {ι : Type*} [Fintype ι] (h : ℝ) (x : ι → ℝ) : 0 < pot h x := Real.exp_pos _
lemma pot_le {ι : Type*} [Fintype ι] {h : ℝ} (hh : 0 ≤ h) (x : ι → ℝ) :
    pot h x ≤ Real.exp (h * Fintype.card ι) := by
  refine Real.exp_le_exp.2 (mul_le_mul_of_nonneg_left ?_ hh)
  refine (sum_le_sum fun m _ => Real.cos_le_one (x m)).trans ?_
  simp

/-- **M1: reflection positivity of the interacting lattice measure** about the bond `{-1,0}`. -/
theorem lattice_rp (hξ : IIDStd ξ P) (hα : 0 ≤ α) (hM : 0 ≤ M) (hκ : 0 ≤ κ) (hL : 0 < L) (hε : 0 < ε)
    {h : ℝ} (hh : 0 ≤ h) {f : (Fin n → ℝ) → ℝ} (hf : Measurable f)
    (h2 : MemLp (fun ω => f fun i => proc n α M κ L ε ξ ω (i : ℕ)) 2 P) :
    0 ≤ ∫ ω, f (fun i => proc n α M κ L ε ξ ω (i : ℕ)) *
      f (fun i => proc n α M κ L ε ξ ω (-1 - (i : ℕ))) * pot h (proc n α M κ L ε ξ ω) ∂P := by
  have hc : (0:ℝ) ≤ 2 * n / L := by positivity
  have hX := (proc_cgauss (n := n) hξ hα hM hκ hL hε).reindex (halves (n := n))
  set v : ZMod (2 * n) → ℝ := fun k => (sym α M κ L ε k)⁻¹ with hv
  have hQ : ((2 * n / L : ℝ) • crossM v).PosSemidef := (crossM_cov hα hM hκ hL hε).smul hc
  have hD : ((2 * n / L : ℝ) • (diagM v - crossM v)).PosSemidef :=
    (sub_psd fun k => (inv_pos.2 (sym_pos hα hM hκ hL hε k)).le).smul hc
  have hC : (fun a b => covL n α M κ L ε (halves (n := n) a - halves b)) = fun a b =>
      Matrix.fromBlocks ((2 * n / L : ℝ) • crossM v + (2 * n / L : ℝ) • (diagM v - crossM v))
        ((2 * n / L : ℝ) • crossM v) ((2 * n / L : ℝ) • crossM v)
        ((2 * n / L : ℝ) • crossM v + (2 * n / L : ℝ) • (diagM v - crossM v)) a b := by
    have e : (2 * n / L : ℝ) • crossM v + (2 * n / L : ℝ) • (diagM v - crossM v) =
        (2 * n / L : ℝ) • diagM v := by rw [← smul_add]; congr 1; abel
    rw [e]
    funext a b
    have g : ∀ s t : ZMod (2 * n), s = t ∨ s = -t →
        2 * n / L * ft v s = 2 * n / L * ft v t := by
      rintro s t (rfl | rfl)
      · rfl
      · rw [ft_neg]
    rcases a with i | i <;> rcases b with j | j
    · exact g _ _ (Or.inl rfl)
    · exact g _ _ (Or.inl (by rw [halves_inl, halves_inr]; ring))
    · exact g _ _ (Or.inr (by rw [halves_inl, halves_inr]; ring))
    · exact g _ _ (Or.inr (by rw [halves_inr, halves_inr]; ring))
  rw [hC] at hX
  have hF : Measurable fun y : Fin n → ℝ => f y * pot h y := hf.mul (pot_meas h)
  have hF2 : MemLp (fun ω => f (fun i => proc n α M κ L ε ξ ω (i : ℕ)) *
      pot h fun i : Fin n => proc n α M κ L ε ξ ω (i : ℕ)) 2 P := by
    refine MemLp.of_le_mul (c := Real.exp (h * Fintype.card (Fin n))) h2 ?_
      (Filter.Eventually.of_forall fun ω => ?_)
    · refine (hF.comp (measurable_pi_lambda _ fun i => ?_)).aestronglyMeasurable
      exact (measurable_pi_apply _).comp (proc_meas hξ)
    · rw [norm_mul, mul_comm, Real.norm_of_nonneg (pot_pos h _).le]
      exact mul_le_mul_of_nonneg_right (pot_le hh _) (norm_nonneg _)
  have := gaussian_rp hQ hD hX hF hF2
  refine this.trans_eq (integral_congr_ae (Filter.Eventually.of_forall fun ω => ?_))
  have e : pot h (proc n α M κ L ε ξ ω) = pot h (fun i : Fin n => proc n α M κ L ε ξ ω (i : ℕ)) *
      pot h (fun i : Fin n => proc n α M κ L ε ξ ω (-1 - (i : ℕ))) := by
    simp only [pot]; rw [← Real.exp_add, ← mul_add, sum_halves]
  simp only [halves_inl, halves_inr, e]; ring

/-! ### Translation invariance and the two-point function -/

/-- Unnormalised two-point function `E[X_0 X_t exp(h ∑ cos X)]`. -/
noncomputable def twoPt (n : ℕ) [NeZero n] (α M κ L ε h : ℝ) (ξ : ℕ × Bool → Ω → ℝ) (P : Measure Ω)
    (t : ZMod (2 * n)) : ℝ :=
  ∫ ω, proc n α M κ L ε ξ ω 0 * proc n α M κ L ε ξ ω t * pot h (proc n α M κ L ε ξ ω) ∂P

lemma twoPt_shift (hξ : IIDStd ξ P) (hα : 0 ≤ α) (hM : 0 ≤ M) (hκ : 0 ≤ κ) (hL : 0 < L) (hε : 0 < ε)
    (h : ℝ) (a b : ZMod (2 * n)) :
    ∫ ω, proc n α M κ L ε ξ ω a * proc n α M κ L ε ξ ω b * pot h (proc n α M κ L ε ξ ω) ∂P =
      twoPt n α M κ L ε h ξ P (b - a) := by
  have hX := proc_cgauss (n := n) hξ hα hM hκ hL hε
  have hY := hX.reindex (fun m => m + a)
  simp only [add_sub_add_right_eq_sub] at hY
  have hF : Measurable fun x : ZMod (2 * n) → ℝ => x 0 * x (b - a) * pot h x :=
    ((measurable_pi_apply (0 : ZMod (2 * n))).mul (measurable_pi_apply (b - a))).mul (pot_meas h)
  have := hY.integral_eq hX hF
  rw [twoPt, ← this]
  refine integral_congr_ae (Filter.Eventually.of_forall fun ω => ?_)
  have e : pot h (fun i => proc n α M κ L ε ξ ω (i + a)) = pot h (proc n α M κ L ε ξ ω) := by
    simp only [pot]
    exact congrArg (fun s => Real.exp (h * s))
      (Equiv.sum_comp (Equiv.addRight a) fun m => Real.cos (proc n α M κ L ε ξ ω m))
  simp only [e, zero_add, sub_add_cancel]

lemma integrable_two (hξ : IIDStd ξ P) (hα : 0 ≤ α) (hM : 0 ≤ M) (hκ : 0 ≤ κ) (hL : 0 < L)
    (hε : 0 < ε) {h : ℝ} (hh : 0 ≤ h) (a b : ZMod (2 * n)) :
    Integrable (fun ω => proc n α M κ L ε ξ ω a * proc n α M κ L ε ξ ω b *
      pot h (proc n α M κ L ε ξ ω)) P := by
  have hX := proc_cgauss (n := n) hξ hα hM hκ hL hε
  refine (hX.integrable_mul a b).mul_bdd (c := Real.exp (h * Fintype.card (ZMod (2 * n))))
    ((pot_meas h).comp (proc_meas hξ)).aestronglyMeasurable (Filter.Eventually.of_forall fun ω => ?_)
  rw [Real.norm_of_nonneg (pot_pos h _).le]; exact pot_le hh _

/-- Two-point form of M1. -/
lemma twoPt_rp (hξ : IIDStd ξ P) (hα : 0 ≤ α) (hM : 0 ≤ M) (hκ : 0 ≤ κ) (hL : 0 < L) (hε : 0 < ε)
    {h : ℝ} (hh : 0 ≤ h) (x : Fin n → ℝ) :
    0 ≤ ∑ i, ∑ j, x i * x j * twoPt n α M κ L ε h ξ P ((i : ℕ) + (j : ℕ) + 1) := by
  have hX := proc_cgauss (n := n) hξ hα hM hκ hL hε
  have hf : Measurable fun y : Fin n → ℝ => ∑ i, x i * y i := by fun_prop
  have := lattice_rp (n := n) hξ hα hM hκ hL hε hh hf
    (memLp_finsetSum _ fun i _ => (hX.memLp _ (p := 2) (by norm_num)).const_mul _)
  refine this.trans_eq ?_
  have e : ∀ ω, (∑ i : Fin n, x i * proc n α M κ L ε ξ ω (i : ℕ)) *
      (∑ i : Fin n, x i * proc n α M κ L ε ξ ω (-1 - (i : ℕ))) * pot h (proc n α M κ L ε ξ ω) =
      ∑ i : Fin n, ∑ j : Fin n, x i * x j * (proc n α M κ L ε ξ ω (-1 - (j : ℕ)) *
        proc n α M κ L ε ξ ω (i : ℕ) * pot h (proc n α M κ L ε ξ ω)) := fun ω => by
    rw [sum_mul_sum, sum_mul]
    refine sum_congr rfl fun i _ => ?_
    rw [sum_mul]
    exact sum_congr rfl fun j _ => by ring
  simp only [e]
  rw [integral_finsetSum _ fun i _ => integrable_finsetSum _ fun j _ =>
    (integrable_two hξ hα hM hκ hL hε hh _ _).const_mul _]
  refine sum_congr rfl fun i _ => ?_
  rw [integral_finsetSum _ fun j _ => (integrable_two hξ hα hM hκ hL hε hh _ _).const_mul _]
  refine sum_congr rfl fun j _ => ?_
  rw [integral_const_mul, twoPt_shift hξ hα hM hκ hL hε]
  congr 2; ring

/-- Orthogonality of the modes. -/
lemma orth {k k' : ℕ} (h1 : 1 ≤ k) (h2 : k < n) (hk' : k' ≤ n) :
    (∑ a : ZMod (2 * n), cs (k' : ZMod (2 * n)) a * cs (k : ZMod (2 * n)) a = if k' = k then (n:ℝ) else 0) ∧
    (∑ a : ZMod (2 * n), sn (k' : ZMod (2 * n)) a * sn (k : ZMod (2 * n)) a = if k' = k then (n:ℝ) else 0) ∧
    (∑ a : ZMod (2 * n), sn (k' : ZMod (2 * n)) a * cs (k : ZMod (2 * n)) a = 0) ∧
    (∑ a : ZMod (2 * n), cs (k' : ZMod (2 * n)) a * sn (k : ZMod (2 * n)) a = 0) := by
  have hp : (k' : ZMod (2 * n)) + k ≠ 0 := by
    intro h
    have : ((k' + k : ℕ) : ZMod (2 * n)) = 0 := by push_cast; exact h
    rw [ZMod.natCast_eq_zero_iff] at this
    exact absurd (Nat.le_of_dvd (by omega) this) (by omega)
  have hm : (k' : ZMod (2 * n)) - k = 0 ↔ k' = k := by
    rw [sub_eq_zero, ZMod.natCast_eq_natCast_iff]
    exact ⟨fun h => Nat.ModEq.eq_of_lt_of_lt h (by omega) (by omega), fun h => by rw [h]⟩
  have c1 : ∑ a : ZMod (2 * n), cs ((k' : ZMod (2 * n)) + (k : ZMod (2 * n))) a = 0 := by rw [sum_congr rfl fun a _ => cs_comm _ a, sum_cs, ite_eq_right hp]
  have c2 : ∑ a : ZMod (2 * n), cs ((k' : ZMod (2 * n)) - (k : ZMod (2 * n))) a = if k' = k then (2 * n : ℝ) else 0 := by
    rw [sum_congr rfl fun a _ => cs_comm _ a, sum_cs]; simp only [hm]; push_cast; rfl
  have s1 : ∑ a : ZMod (2 * n), sn ((k' : ZMod (2 * n)) + (k : ZMod (2 * n))) a = 0 := by
    rw [sum_congr rfl fun a _ => sn_comm _ a, sum_sn]
  have s2 : ∑ a : ZMod (2 * n), sn ((k' : ZMod (2 * n)) - (k : ZMod (2 * n))) a = 0 := by
    rw [sum_congr rfl fun a _ => sn_comm _ a, sum_sn]
  simp only [fun a : ZMod (2 * n) => cs_comm ((k' : ZMod (2 * n)) + (k : ZMod (2 * n))) a,
    fun a : ZMod (2 * n) => cs_comm ((k' : ZMod (2 * n)) - (k : ZMod (2 * n))) a,
    fun a : ZMod (2 * n) => sn_comm ((k' : ZMod (2 * n)) + (k : ZMod (2 * n))) a,
    fun a : ZMod (2 * n) => sn_comm ((k' : ZMod (2 * n)) - (k : ZMod (2 * n))) a, cs_add, cs_sub, sn_add, sn_sub,
    sum_add_distrib, sum_sub_distrib] at c1 c2 s1 s2
  simp only [fun a : ZMod (2 * n) => cs_comm (k' : ZMod (2 * n)) a,
    fun a : ZMod (2 * n) => cs_comm (k : ZMod (2 * n)) a,
    fun a : ZMod (2 * n) => sn_comm (k' : ZMod (2 * n)) a,
    fun a : ZMod (2 * n) => sn_comm (k : ZMod (2 * n)) a]
  split_ifs at c2 ⊢ <;> refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

lemma proc_fourier {k : ℕ} (h1 : 1 ≤ k) (h2 : k < n) (ω : Ω) :
    (∑ a, proc n α M κ L ε ξ ω a * cs (k : ZMod (2 * n)) a =
      n * tau n α M κ L ε k * ξ (k, false) ω) ∧
    (∑ a, proc n α M κ L ε ξ ω a * sn (k : ZMod (2 * n)) a =
      n * tau n α M κ L ε k * ξ (k, true) ω) := by
  have gen : ∀ u : ZMod (2 * n) → ℝ, ∑ a, proc n α M κ L ε ξ ω a * u a =
      ∑ k' ∈ range (n + 1), tau n α M κ L ε k' * (ξ (k', false) ω * (∑ a, cs (k' : ZMod (2 * n)) a * u a) +
        ξ (k', true) ω * ∑ a, sn (k' : ZMod (2 * n)) a * u a) := by
    intro u
    simp only [proc, sum_modes, coef, Bool.false_eq_true, ite_true, ite_false, sum_mul]
    rw [sum_comm]
    refine sum_congr rfl fun k' _ => ?_
    simp only [mul_sum, ← sum_add_distrib]
    exact sum_congr rfl fun a _ => by ring
  have hk : k ∈ range (n + 1) := mem_range.2 (by omega)
  constructor
  · rw [gen, sum_eq_single k]
    · rw [(orth h1 h2 h2.le).1, (orth h1 h2 h2.le).2.2.1, ite_eq_left rfl]; ring
    · intro k' hk' hne
      have hk' : k' ≤ n := by have := mem_range.1 hk'; omega
      rw [(orth h1 h2 hk').1, (orth h1 h2 hk').2.2.1, ite_eq_right hne]; ring
    · exact fun h => absurd hk h
  · rw [gen, sum_eq_single k]
    · rw [(orth h1 h2 h2.le).2.1, (orth h1 h2 h2.le).2.2.2, ite_eq_left rfl]; ring
    · intro k' hk' hne
      have hk' : k' ≤ n := by have := mem_range.1 hk'; omega
      rw [(orth h1 h2 hk').2.1, (orth h1 h2 hk').2.2.2, ite_eq_right hne]; ring
    · exact fun h => absurd hk h

/-- Second moment of the mode `k` in the interacting lattice measure (unnormalised). -/
noncomputable def modeMom (n : ℕ) [NeZero n] (α M κ L ε h : ℝ) (ξ : ℕ × Bool → Ω → ℝ) (P : Measure Ω)
    (k : ℕ) : ℝ :=
  tau n α M κ L ε k ^ 2 * ∫ ω, (ξ (k, false) ω ^ 2 + ξ (k, true) ω ^ 2) *
    pot h (proc n α M κ L ε ξ ω) ∂P

lemma twoPt_fourier (hξ : IIDStd ξ P) (hα : 0 ≤ α) (hM : 0 ≤ M) (hκ : 0 ≤ κ) (hL : 0 < L)
    (hε : 0 < ε) {h : ℝ} (hh : 0 ≤ h) {k : ℕ} (h1 : 1 ≤ k) (h2 : k < n) :
    2 * ∑ t, twoPt n α M κ L ε h ξ P t * cs (k : ZMod (2 * n)) t =
      n * modeMom n α M κ L ε h ξ P k := by
  have hn : (n : ℝ) ≠ 0 := by exact_mod_cast NeZero.ne n
  have key : (∑ a : ZMod (2 * n), ∑ b : ZMod (2 * n), twoPt n α M κ L ε h ξ P (b - a) *
      cs (k : ZMod (2 * n)) (b - a)) = n ^ 2 * modeMom n α M κ L ε h ξ P k := by
    calc _ = ∑ a : ZMod (2 * n), ∑ b : ZMod (2 * n), ∫ ω, (proc n α M κ L ε ξ ω a *
          proc n α M κ L ε ξ ω b * pot h (proc n α M κ L ε ξ ω)) * cs (k : ZMod (2 * n)) (b - a) ∂P := by
          refine sum_congr rfl fun a _ => sum_congr rfl fun b _ => ?_
          rw [integral_mul_const, twoPt_shift hξ hα hM hκ hL hε]
      _ = ∫ ω, ∑ a : ZMod (2 * n), ∑ b : ZMod (2 * n), (proc n α M κ L ε ξ ω a *
          proc n α M κ L ε ξ ω b * pot h (proc n α M κ L ε ξ ω)) * cs (k : ZMod (2 * n)) (b - a) ∂P := by
          rw [integral_finsetSum _ fun a _ => integrable_finsetSum _ fun b _ =>
            (integrable_two hξ hα hM hκ hL hε hh _ _).mul_const _]
          refine sum_congr rfl fun a _ => ?_
          rw [integral_finsetSum _ fun b _ => (integrable_two hξ hα hM hκ hL hε hh _ _).mul_const _]
      _ = _ := by
          rw [modeMom, ← integral_const_mul, ← integral_const_mul]
          refine integral_congr_ae (Filter.Eventually.of_forall fun ω => ?_)
          have e : ∑ a : ZMod (2 * n), ∑ b : ZMod (2 * n), (proc n α M κ L ε ξ ω a *
              proc n α M κ L ε ξ ω b * pot h (proc n α M κ L ε ξ ω)) * cs (k : ZMod (2 * n)) (b - a) =
              ((∑ a, proc n α M κ L ε ξ ω a * cs (k : ZMod (2 * n)) a) ^ 2 +
               (∑ a, proc n α M κ L ε ξ ω a * sn (k : ZMod (2 * n)) a) ^ 2) *
                pot h (proc n α M κ L ε ξ ω) := by
            rw [sq, sq, sum_mul_sum, sum_mul_sum, ← sum_add_distrib, sum_mul]
            refine sum_congr rfl fun a _ => ?_
            rw [← sum_add_distrib, sum_mul]
            refine sum_congr rfl fun b _ => ?_
            rw [cs_sub]; ring
          simp only [e]
          rw [(proc_fourier h1 h2 ω).1, (proc_fourier h1 h2 ω).2]; ring
  have : ∀ a : ZMod (2 * n), ∑ b : ZMod (2 * n), twoPt n α M κ L ε h ξ P (b - a) *
      cs (k : ZMod (2 * n)) (b - a) = ∑ t, twoPt n α M κ L ε h ξ P t * cs (k : ZMod (2 * n)) t := fun a =>
    Equiv.sum_comp (Equiv.subRight a) fun t => twoPt n α M κ L ε h ξ P t * cs (k : ZMod (2 * n)) t
  simp only [this, sum_const, card_univ, ZMod.card, nsmul_eq_mul] at key
  push_cast at key
  apply mul_left_cancel₀ hn
  linear_combination key

/-- **Lattice form of Lemma 9.3.** -/
theorem lattice_antitone (hξ : IIDStd ξ P) (hα : 0 ≤ α) (hM : 0 ≤ M) (hκ : 0 ≤ κ) (hL : 0 < L)
    (hε : 0 < ε) {h : ℝ} (hh : 0 ≤ h) {k : ℕ} (h1 : 1 ≤ k) (h2 : k + 1 < n) :
    modeMom n α M κ L ε h ξ P (k + 1) ≤ modeMom n α M κ L ε h ξ P k := by
  have hn : (0:ℝ) < n := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne n)
  obtain ⟨G, hG⟩ : ∃ G : ℕ → ℝ, ∀ t, G t = twoPt n α M κ L ε h ξ P (t : ZMod (2 * n)) :=
    ⟨_, fun _ => rfl⟩
  have RP : ∀ x : ℕ → ℝ, 0 ≤ ∑ i ∈ range n, ∑ j ∈ range n, x i * x j * G (i + j + 1) := by
    intro x
    have := twoPt_rp (n := n) hξ hα hM hκ hL hε hh fun i => x i
    simp only [Finset.sum_range, hG]; push_cast; exact this
  have := fourier_antitone G RP (k := k) (by omega)
  simp only [hG] at this
  have e : ∀ k : ℕ, ∑ t ∈ range (2 * n), twoPt n α M κ L ε h ξ P (t : ZMod (2 * n)) *
      Real.cos (Real.pi * k / n * t) = ∑ t, twoPt n α M κ L ε h ξ P t * cs (k : ZMod (2 * n)) t := by
    intro k
    rw [← sum_range_zmod]
    refine sum_congr rfl fun t _ => ?_
    have := cs_int (N := 2 * n) k t
    push_cast at this
    rw [this]; congr 2; field_simp
  rw [e, e] at this
  have a1 := twoPt_fourier (n := n) hξ hα hM hκ hL hε hh h1 (by omega)
  have a2 := twoPt_fourier (n := n) hξ hα hM hκ hL hε hh (k := k + 1) (by omega) h2
  have : (n:ℝ) * modeMom n α M κ L ε h ξ P (k + 1) ≤ n * modeMom n α M κ L ε h ξ P k := by
    rw [← a1, ← a2]; linarith
  exact le_of_mul_le_mul_left this hn

end
end Schmid.Lat
