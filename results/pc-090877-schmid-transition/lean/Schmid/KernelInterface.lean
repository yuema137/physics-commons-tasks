import Schmid.OneStepKernel
import Schmid.Reparam

/-!
# The frozen interface of package 3

The exact statements which packages 4, 5, 6, 9 and 10 use.  All of them are proved; the proofs are
in `FarCells`, `Smooth`, `NearCells`, `OneStepKernel` and `Reparam`.
-/

namespace Schmid.Kernel

open Finset

/-- **Far cells.**  For any finite family of points (cell `c k`, offset `s k ∈ [0,1]`, charge `u k`)
the ring kernel may be replaced by its value at the cells, for all pairs in cells which are neither
equal nor neighbours. Used in R4, P2, Lemma 9.1. -/
theorem far_bound (M : ℕ) [NeZero M] (hM : 4 ≤ M) {ι : Type*} [Fintype ι]
    (c : ι → ZMod M) (s u : ι → ℝ) (hs : ∀ k, 0 ≤ s k ∧ s k ≤ 1) :
    |∑ k, ∑ l, if c k = c l ∨ c k = c l + 1 ∨ c l = c k + 1 then 0 else
        u k * u l * (LamP M (((c k).val + s k) - ((c l).val + s l)) - LamP M ((c k).val - (c l).val))|
      ≤ 50 * star c s u := by
  simp only [← near_iff]
  exact far_bound' M hM c s u hs

/-- **Smooth kernels, (3.3).** -/
theorem smooth_cell_bound (M : ℕ) [NeZero M] (hM : 4 ≤ M) {ι : Type*} [Fintype ι]
    (c : ι → ZMod M) (s u : ι → ℝ) (hs : ∀ k, 0 ≤ s k ∧ s k ≤ 1)
    (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ) (hK : IsSmooth K a) :
    |∑ k, ∑ l, u k * u l * (K (((c k).val + s k) / M) (((c l).val + s l) / M)
        - K ((c k).val / M) ((c l).val / M))| ≤ 20 * kNorm a * star c s u := by
  exact smooth_cell_bound' M hM c s u hs K a hK

/-- **Smooth kernels are dominated by the ring kernel** (Section 3, "Smooth kernels"). -/
theorem smooth_ring_bound (M : ℕ) [NeZero M] (u : ZMod M → ℝ) (hu : ∑ i, u i = 0)
    (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ) (hK : IsSmooth K a) :
    |∑ i, ∑ j, u i * u j * K (i.val / M) (j.val / M)| ≤
      24 * kNorm a * ∑ i, ∑ j, u i * u j * ringK M i j := by
  exact smooth_ring_bound' M u hu K a hK

/-- **One change of scale** (Lemma 3.1 for one level). `200` is universal; `Kb` depends on `b`. -/
theorem one_step_kernel (b : ℕ) (hb : 4 ≤ b) : ∃ Kb : ℝ, 0 ≤ Kb ∧
    ∀ (M : ℕ) [NeZero M], 4 ≤ M → ∀ (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ), IsSmooth K a → kNorm a ≤ 1 →
    ∀ q r : ZMod M × Fin b → ℝ,
      (∀ p, q p ≠ 0 → b ≤ 4 * (p.2 : ℕ) ∧ 4 * (p.2 : ℕ) < 3 * b) →
      ∑ p, (q p + r p) = 0 →
      ∑ p, ∑ p', (q p + r p) * (q p' + r p') * (siteK M b p p' + K (pos p / M) (pos p' / M)) ≤
        ∑ i, ∑ j, (∑ y, (q (i, y) + r (i, y))) * (∑ y, (q (j, y) + r (j, y))) *
            (ringK M i j + K (i.val / M) (j.val / M))
        + ∑ i, ∑ y, ∑ y', q (i, y) * q (i, y') *
            (logT b y y' + 200 * (1 + min ((y : ℝ) / b) ((y' : ℝ) / b)))
        + Kb * ∑ p, r p ^ 2 := by
  exact one_step_kernel' b hb

/-- **Sites to cells** (Lemma 4.2). The constant `log(2π/M)` of the paper is already dropped, which
neutrality allows: the diagonal `log M + s_k` of the paper becomes `D k = s_k + log 2π`. -/
theorem sites_to_cells (c₁ D₀ : ℝ) (hc : 0 < c₁) : ∃ C : ℝ, 0 ≤ C ∧
    ∀ (M : ℕ) [NeZero M], 4 ≤ M → ∀ (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ), IsSmooth K a → kNorm a ≤ 1 →
    ∀ (ι : Type) [Fintype ι] [DecidableEq ι] (c : ι → ZMod M) (s D u : ι → ℝ),
      (∀ k, 0 ≤ s k ∧ s k < 1) → (∀ k, |D k| ≤ D₀) →
      (∀ k l, k ≠ l → ∀ z : ℤ, c₁ ≤ |((c k).val + s k) - ((c l).val + s l) - z * M|) →
      |∑ k, ∑ l, u k * u l * ((if k = l then D k else LamP M (((c k).val + s k) - ((c l).val + s l)))
            + K (((c k).val + s k) / M) (((c l).val + s l) / M))
        - ∑ k, ∑ l, u k * u l * (ringK M (c k) (c l) + K ((c k).val / M) ((c l).val / M))|
        ≤ C * ∑ k, u k ^ 2 := by
  exact sites_to_cells' c₁ D₀ hc

/-- **The reparametrisation kernels** `K_s` of `f_s = x + s ξ(x)`, `ξ` a real trigonometric
polynomial: a power series in `s`, without constant term, with finite total norm. This contains
`|K_s| → 0` and bounds for all `s`-derivatives. -/
theorem reparam_series (S : Finset ℤ) (w : ℤ → ℂ) (ξ ξ' : ℝ → ℝ)
    (hξ : ∀ x, (ξ x : ℂ) = ∑ m ∈ S, w m * Complex.exp (((2 * Real.pi * (m * x) : ℝ) : ℂ) * Complex.I))
    (hξ' : ∀ x, HasDerivAt ξ (ξ' x) x) :
    ∃ (s₀ : ℝ) (a : ℕ → ℤ × ℤ → ℂ), 0 < s₀ ∧ a 0 = 0 ∧
      (∀ n, Summable fun p => ‖a n p‖ * kw p) ∧ (Summable fun n => kNorm (a n) * s₀ ^ n) ∧
      ∀ s : ℝ, |s| ≤ s₀ → (∀ x, 0 < 1 + s * ξ' x) ∧
        IsSmooth (reparamK ξ ξ' s) (fun p => ∑' n, a n p * (s : ℂ) ^ n) := by
  exact reparam_series' S w ξ ξ' hξ hξ'

/-- The norm of the kernels in `reparam_series` is at most `|s|` times a constant. -/
theorem series_norm_le {a : ℕ → ℤ × ℤ → ℂ} {s₀ : ℝ} (h₀ : 0 < s₀) (ha0 : a 0 = 0)
    (aS : ∀ n, Summable fun p => ‖a n p‖ * kw p) (sN : Summable fun n => kNorm (a n) * s₀ ^ n)
    {s : ℝ} (hs : |s| ≤ s₀) :
    kNorm (fun p => ∑' n, a n p * (s : ℂ) ^ n) ≤ |s| * ((∑' n, kNorm (a n) * s₀ ^ n) / s₀) := by
  have e : ∀ n, (fun q => ‖a n q * (s:ℂ) ^ n‖ * kw q) = fun q => ‖a n q‖ * kw q * |s| ^ n := by
    intro n; funext q; rw [norm_mul, norm_pow, Complex.norm_real, Real.norm_eq_abs]; ring
  have sN' : Summable fun n => kNorm (a n) * |s| ^ n :=
    Summable.of_nonneg_of_le (fun n => mul_nonneg (kNorm_nonneg (a n)) (by positivity))
      (fun n => mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (abs_nonneg _) hs n) (kNorm_nonneg (a n))) sN
  have hd : Summable fun q : ℕ × (ℤ × ℤ) => ‖a q.1 q.2 * (s:ℂ) ^ q.1‖ * kw q.2 := by
    rw [summable_prod_of_nonneg fun q => mul_nonneg (norm_nonneg _) (kw_nonneg _)]
    refine ⟨fun n => by simp only [e n]; exact (aS n).mul_right _, ?_⟩
    simp only [e, tsum_mul_right]; exact sN'
  have hd2 := hd.prod_symm
  have h3 : Summable fun q : ℤ × ℤ => ∑' n, ‖a n q * (s:ℂ) ^ n‖ * kw q := hd2.prod
  have h4 : ∀ q : ℤ × ℤ, ‖∑' n, a n q * (s:ℂ) ^ n‖ * kw q ≤ ∑' n, ‖a n q * (s:ℂ) ^ n‖ * kw q := by
    intro q
    rw [tsum_mul_right]
    refine mul_le_mul_of_nonneg_right (norm_tsum_le_tsum_norm ?_) (kw_nonneg q)
    refine Summable.of_nonneg_of_le (fun _ => norm_nonneg _) (fun n => ?_) (hd2.prod_factor q)
    exact le_mul_of_one_le_right (norm_nonneg _) (one_le_kw q)
  have h5 : ∑' q : ℤ × ℤ, ∑' n, ‖a n q * (s:ℂ) ^ n‖ * kw q = ∑' n, kNorm (a n) * |s| ^ n := by
    rw [Summable.tsum_comm (f := fun (n : ℕ) (q : ℤ × ℤ) => ‖a n q * (s:ℂ) ^ n‖ * kw q) hd]
    refine tsum_congr fun n => ?_
    rw [e n, tsum_mul_right]; rfl
  calc _ ≤ ∑' q : ℤ × ℤ, ∑' n, ‖a n q * (s:ℂ) ^ n‖ * kw q :=
        (Summable.of_nonneg_of_le (fun q => mul_nonneg (norm_nonneg _) (kw_nonneg q)) h4 h3).tsum_le_tsum
          h4 h3
    _ = ∑' n, kNorm (a n) * |s| ^ n := h5
    _ ≤ ∑' n, |s| / s₀ * (kNorm (a n) * s₀ ^ n) := by
        refine sN'.tsum_le_tsum (fun n => ?_) (sN.mul_left _)
        cases n with
        | zero => rw [ha0]; simp [kNorm]
        | succ n =>
          have h6 : |s| ^ (n + 1) ≤ |s| / s₀ * s₀ ^ (n + 1) := by
            rw [pow_succ, pow_succ, show |s| / s₀ * (s₀ ^ n * s₀) = s₀ ^ n * |s| by field_simp]
            exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (abs_nonneg _) hs n) (abs_nonneg _)
          calc _ ≤ kNorm (a (n + 1)) * (|s| / s₀ * s₀ ^ (n + 1)) :=
                mul_le_mul_of_nonneg_left h6 (kNorm_nonneg _)
            _ = _ := by ring
    _ = _ := by rw [tsum_mul_left]; ring

/-- `C_M + K_M ≥ C_M / 2` on neutral vectors if `|K| ≤ 1/48` (the paper's `ε₀`). -/
theorem ring_add_smooth_ge (M : ℕ) [NeZero M] (u : ZMod M → ℝ) (hu : ∑ i, u i = 0)
    (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ) (hK : IsSmooth K a) (hk : kNorm a ≤ 1 / 48) :
    1 / 2 * ∑ i, ∑ j, u i * u j * ringK M i j ≤
      ∑ i, ∑ j, u i * u j * (ringK M i j + K (i.val / M) (j.val / M)) := by
  have h1 := (abs_le.1 (smooth_ring_bound' M u hu K a hK)).1
  have h2 := (U2_nonneg M u 0).trans (U2_mode M u hu 0)
  have h3 : 0 ≤ ∑ i, ∑ j, u i * u j * ringK M i j := by
    have e : 24 * (1 + |((0:ℤ):ℝ)|) ^ 2 = 24 := by norm_num
    rw [e] at h2; linarith
  simp only [mul_add, Finset.sum_add_distrib]
  nlinarith

/-- The sites of the ring `ℤ/(bM)` are the pairs (cell, position in the cell). -/
theorem exists_siteEquiv (M b : ℕ) [NeZero M] [NeZero b] :
    ∃ e : ZMod M × Fin b ≃ ZMod (b * M), (∀ p, (e p).val = b * p.1.val + p.2.val) ∧
      (∀ p, ((e p).val : ℝ) / ((b * M : ℕ) : ℝ) = pos p / M) ∧
      ∀ p p', ringK (b * M) (e p) (e p') = siteK M b p p' := by
  have hb : 0 < b := NeZero.pos b
  have hb' : (b:ℝ) ≠ 0 := by exact_mod_cast hb.ne'
  have hM' : (M:ℝ) ≠ 0 := by exact_mod_cast (NeZero.ne M)
  have : NeZero (b * M) := ⟨Nat.mul_ne_zero hb.ne' (NeZero.ne M)⟩
  obtain ⟨f, hf⟩ : ∃ f : ZMod M × Fin b → ZMod (b * M),
      ∀ p, f p = ((b * p.1.val + p.2.val : ℕ) : ZMod (b * M)) := ⟨_, fun _ => rfl⟩
  have hv : ∀ p, (f p).val = b * p.1.val + p.2.val := by
    intro p
    rw [hf]
    apply ZMod.val_natCast_of_lt
    have h1 := ZMod.val_lt p.1
    have h2 := p.2.2
    calc _ < b * p.1.val + b := by omega
      _ = b * (p.1.val + 1) := by ring
      _ ≤ b * M := Nat.mul_le_mul_left _ (by omega)
  have hinj : Function.Injective f := by
    intro p p' h
    by_contra hne
    have h1 := site_sep hb hne 0
    have h2 : (b:ℝ) * p.1.val + (p.2 : ℕ) = b * p'.1.val + (p'.2 : ℕ) := by
      have := congrArg ZMod.val h
      rw [hv, hv] at this; exact_mod_cast this
    have h3 : (((p.1).val : ℝ) + off p) - ((p'.1).val + off p') - (0:ℤ) * M = 0 := by
      unfold off; push_cast; field_simp; linarith
    rw [h3, abs_zero] at h1
    have : (0:ℝ) < 1 / b := by positivity
    linarith
  have hbij : Function.Bijective f := by
    rw [Fintype.bijective_iff_injective_and_card]
    refine ⟨hinj, ?_⟩
    rw [Fintype.card_prod, ZMod.card, ZMod.card, Fintype.card_fin, mul_comm]
  have hpos : ∀ p, ((f p).val : ℝ) = b * pos p := by
    intro p; rw [hv, pos]; push_cast; field_simp
  refine ⟨Equiv.ofBijective f hbij, hv, fun p => ?_, fun p p' => ?_⟩
  · rw [Equiv.ofBijective_apply, hpos]; push_cast; field_simp
  · rw [Equiv.ofBijective_apply, Equiv.ofBijective_apply, ringK, siteK, hpos, hpos]
    by_cases h : p = p'
    · rw [ite_eq_left h, ite_eq_left (congrArg f h)]
    · rw [ite_eq_right h, ite_eq_right (hinj.ne h)]; push_cast; rfl

end Schmid.Kernel
