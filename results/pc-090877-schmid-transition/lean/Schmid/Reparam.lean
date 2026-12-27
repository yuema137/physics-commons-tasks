import Schmid.Smooth
import Schmid.LogSeries

/-!
# The reparametrisation kernels as a power series (G3)

`K_s = -log|D_s| + ½ log|D_s(x,x)| + ½ log|D_s(y,y)|` with the divided difference
`D_s = (e(f_s x) - e(f_s y)) / (e x - e y)`, `e t = e^{2πit}`, `f_s = x + s ξ`.
-/

namespace Schmid.Kernel

open Finset

/-! ### Finite trigonometric sums of two variables -/

/-- `F` is a finite trigonometric sum with weighted norm at most `c` (repetitions allowed). -/
def TP (F : ℝ × ℝ → ℂ) (c : ℝ) : Prop :=
  ∃ (J : Type) (_ : Fintype J) (a : J → ℂ) (k : J → ℤ × ℤ),
    (∀ x, F x = ∑ j, a j * ch (k j) x.1 x.2) ∧ ∑ j, ‖a j‖ * kw (k j) ≤ c

lemma kw_nonneg (p : ℤ × ℤ) : 0 ≤ kw p := zero_le_one.trans (one_le_kw p)

lemma kw_add (p q : ℤ × ℤ) : kw (p + q) ≤ kw p * kw q := by
  have h : ∀ m n : ℤ, (1 + |((m + n : ℤ) : ℝ)|) ^ 4 ≤ (1 + |(m:ℝ)|) ^ 4 * (1 + |(n:ℝ)|) ^ 4 := by
    intro m n
    rw [← mul_pow]
    refine pow_le_pow_left₀ (by positivity) ?_ 4
    push_cast
    nlinarith [abs_add_le (m:ℝ) n, abs_nonneg (m:ℝ), abs_nonneg (n:ℝ),
      mul_nonneg (abs_nonneg (m:ℝ)) (abs_nonneg (n:ℝ))]
  unfold kw
  calc _ ≤ ((1 + |(p.1:ℝ)|) ^ 4 * (1 + |(q.1:ℝ)|) ^ 4) * ((1 + |(p.2:ℝ)|) ^ 4 * (1 + |(q.2:ℝ)|) ^ 4) :=
        mul_le_mul (h _ _) (h _ _) (by positivity) (by positivity)
    _ = _ := by ring

lemma ch_add (p q : ℤ × ℤ) (x y : ℝ) : ch (p + q) x y = ch p x y * ch q x y := by
  rw [ch, ch, ch, ← Complex.exp_add]; congr 1
  simp only [Prod.fst_add, Prod.snd_add]; push_cast; ring

lemma TP.mono {F : ℝ × ℝ → ℂ} {c c' : ℝ} (h : TP F c) (hc : c ≤ c') : TP F c' := by
  obtain ⟨J, i, a, k, h1, h2⟩ := h
  exact ⟨J, i, a, k, h1, h2.trans hc⟩

lemma TP.add {F G : ℝ × ℝ → ℂ} {c d : ℝ} (h : TP F c) (h' : TP G d) : TP (fun x => F x + G x) (c + d) := by
  obtain ⟨J, i, a, k, h1, h2⟩ := h
  obtain ⟨J', i', a', k', h1', h2'⟩ := h'
  refine ⟨J ⊕ J', inferInstance, Sum.elim a a', Sum.elim k k', fun x => ?_, ?_⟩
  · beta_reduce; rw [Fintype.sum_sum_type, h1, h1']; rfl
  · rw [Fintype.sum_sum_type]; exact add_le_add h2 h2'

lemma TP.mul {F G : ℝ × ℝ → ℂ} {c d : ℝ} (h : TP F c) (h' : TP G d) : TP (fun x => F x * G x) (c * d) := by
  obtain ⟨J, i, a, k, h1, h2⟩ := h
  obtain ⟨J', i', a', k', h1', h2'⟩ := h'
  refine ⟨J × J', inferInstance, fun j => a j.1 * a' j.2, fun j => k j.1 + k' j.2, fun x => ?_, ?_⟩
  · beta_reduce; rw [Fintype.sum_prod_type, h1, h1', Finset.sum_mul_sum]
    exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun j' _ => by rw [ch_add]; ring
  · have n1 : 0 ≤ ∑ j, ‖a j‖ * kw (k j) :=
      Finset.sum_nonneg fun j _ => mul_nonneg (norm_nonneg _) (kw_nonneg _)
    have n2 : 0 ≤ ∑ j, ‖a' j‖ * kw (k' j) :=
      Finset.sum_nonneg fun j _ => mul_nonneg (norm_nonneg _) (kw_nonneg _)
    refine le_trans ?_ (mul_le_mul h2 h2' n2 (n1.trans h2))
    rw [Fintype.sum_prod_type, Finset.sum_mul_sum]
    refine Finset.sum_le_sum fun j _ => Finset.sum_le_sum fun j' _ => ?_
    rw [norm_mul]
    calc _ ≤ ‖a j‖ * ‖a' j'‖ * (kw (k j) * kw (k' j')) :=
          mul_le_mul_of_nonneg_left (kw_add _ _) (by positivity)
      _ = _ := by ring

lemma TP.const (z : ℂ) : TP (fun _ => z) ‖z‖ :=
  ⟨Unit, inferInstance, fun _ => z, fun _ => 0, fun x => by simp [ch], by simp [kw]⟩

lemma TP.smul (z : ℂ) {F : ℝ × ℝ → ℂ} {c : ℝ} (h : TP F c) : TP (fun x => z * F x) (‖z‖ * c) :=
  (TP.const z).mul h

lemma TP.ch (p : ℤ × ℤ) : TP (fun x => ch p x.1 x.2) (kw p) :=
  ⟨Unit, inferInstance, fun _ => 1, fun _ => p, fun x => by simp, by simp⟩

lemma TP.norm_le {F : ℝ × ℝ → ℂ} {c : ℝ} (h : TP F c) (x : ℝ × ℝ) : ‖F x‖ ≤ c := by
  obtain ⟨J, i, a, k, h1, h2⟩ := h
  rw [h1]
  refine (norm_sum_le _ _).trans (le_trans (Finset.sum_le_sum fun j _ => ?_) h2)
  rw [norm_mul, norm_ch]
  exact mul_le_mul_of_nonneg_left (one_le_kw _) (norm_nonneg _)

lemma TP.continuous {F : ℝ × ℝ → ℂ} {c : ℝ} (h : TP F c) : Continuous F := by
  obtain ⟨J, i, a, k, h1, h2⟩ := h
  rw [funext h1]
  refine continuous_finsetSum _ fun j _ => continuous_const.mul ?_
  unfold Schmid.Kernel.ch
  fun_prop

lemma ch_int (p : ℤ × ℤ) (x y : ℝ) (z : ℤ) : Kernel.ch p (x + z) y = Kernel.ch p x y := by
  unfold Kernel.ch
  rw [Complex.exp_eq_exp_iff_exists_int]
  exact ⟨p.1 * z, by push_cast; ring⟩

lemma ch_int' (p : ℤ × ℤ) (x y : ℝ) (z : ℤ) : Kernel.ch p x (y + z) = Kernel.ch p x y := by
  unfold Kernel.ch
  rw [Complex.exp_eq_exp_iff_exists_int]
  exact ⟨p.2 * z, by push_cast; ring⟩

lemma TP.per {F : ℝ × ℝ → ℂ} {c : ℝ} (h : TP F c) (x y : ℝ) (z w : ℤ) : F (x + z, y + w) = F (x, y) := by
  obtain ⟨J, i, a, k, h1, h2⟩ := h
  rw [h1, h1]
  exact Finset.sum_congr rfl fun j _ => by simp only [ch_int, ch_int']

lemma kw_diag (p : ℤ × ℤ) : kw (p.1 + p.2, 0) ≤ kw p := by
  have := kw_add (p.1, 0) (p.2, 0)
  refine le_trans (le_of_eq ?_) (this.trans (le_of_eq ?_))
  · simp
  · simp [kw]

lemma TP.diag1 {F : ℝ × ℝ → ℂ} {c : ℝ} (h : TP F c) : TP (fun x => F (x.1, x.1)) c := by
  obtain ⟨J, i, a, k, h1, h2⟩ := h
  refine ⟨J, i, a, fun j => ((k j).1 + (k j).2, 0), fun x => ?_, le_trans (Finset.sum_le_sum fun j _ =>
    mul_le_mul_of_nonneg_left (kw_diag _) (norm_nonneg _)) h2⟩
  beta_reduce; rw [h1]
  refine Finset.sum_congr rfl fun j _ => ?_
  unfold Kernel.ch; congr 3; push_cast; ring

lemma TP.diag2 {F : ℝ × ℝ → ℂ} {c : ℝ} (h : TP F c) : TP (fun x => F (x.2, x.2)) c := by
  obtain ⟨J, i, a, k, h1, h2⟩ := h
  refine ⟨J, i, a, fun j => (0, (k j).1 + (k j).2), fun x => ?_, le_trans (Finset.sum_le_sum fun j _ =>
    mul_le_mul_of_nonneg_left ?_ (norm_nonneg _)) h2⟩
  · beta_reduce; rw [h1]
    refine Finset.sum_congr rfl fun j _ => ?_
    unfold Kernel.ch; congr 3; push_cast; ring
  · refine le_trans (le_of_eq ?_) (kw_diag (k j))
    simp [kw]

/-- Collecting coefficients. -/
lemma TP.coeff {F : ℝ × ℝ → ℂ} {c : ℝ} (h : TP F c) : ∃ a : ℤ × ℤ → ℂ,
    Summable (fun p => ‖a p‖ * kw p) ∧ kNorm a ≤ c ∧
      ∀ x : ℝ × ℝ, ∑' p, a p * Kernel.ch p x.1 x.2 = F x := by
  classical
  obtain ⟨J, i, a, k, h1, h2⟩ := h
  have g1 : ∀ j, HasSum (fun p => if p = k j then ‖a j‖ * kw p else 0) (‖a j‖ * kw (k j)) := fun j => by
    have := hasSum_ite_eq (k j) (‖a j‖ * kw (k j))
    refine this.congr_fun fun p => ?_
    split_ifs with e
    · rw [e]
    · rfl
  have g := hasSum_sum fun j (_ : j ∈ (univ : Finset J)) => g1 j
  have le1 : ∀ p, ‖∑ j, if p = k j then a j else 0‖ * kw p ≤ ∑ j, if p = k j then ‖a j‖ * kw p else 0 := by
    intro p
    refine (mul_le_mul_of_nonneg_right (norm_sum_le _ _) (kw_nonneg p)).trans (le_of_eq ?_)
    rw [Finset.sum_mul]
    exact Finset.sum_congr rfl fun j _ => by split_ifs <;> simp
  have s1 := Summable.of_nonneg_of_le (fun p => mul_nonneg (norm_nonneg _) (kw_nonneg p)) le1 g.summable
  refine ⟨fun p => ∑ j, if p = k j then a j else 0, s1, ?_, fun x => ?_⟩
  · unfold kNorm
    refine le_trans (s1.tsum_le_tsum le1 g.summable) ?_
    rw [g.tsum_eq]; exact h2
  · have f1 : ∀ j, HasSum (fun p => if p = k j then a j * Kernel.ch p x.1 x.2 else 0)
        (a j * Kernel.ch (k j) x.1 x.2) := fun j => by
      refine (hasSum_ite_eq (k j) (a j * Kernel.ch (k j) x.1 x.2)).congr_fun fun p => ?_
      split_ifs with e
      · rw [e]
      · rfl
    have f := hasSum_sum fun j (_ : j ∈ (univ : Finset J)) => f1 j
    rw [h1, ← f.tsum_eq]
    refine tsum_congr fun p => ?_
    rw [Finset.sum_mul]
    exact Finset.sum_congr rfl fun j _ => by split_ifs <;> simp

/-! ### Divided differences -/

/-- `G(x)`, `G(y)` have norm at most `c`, the divided difference `(G x - G y)/(e x - e y)` at most `d`. -/
def QP (G : ℝ → ℂ) (c d : ℝ) : Prop :=
  TP (fun x => G x.1) c ∧ TP (fun x => G x.2) c ∧
    ∃ F, TP F d ∧ ∀ x : ℝ × ℝ, F x * (e1 1 x.1 - e1 1 x.2) = G x.1 - G x.2

lemma QP.mono {G : ℝ → ℂ} {c d c' d' : ℝ} (h : QP G c d) (h1 : c ≤ c') (h2 : d ≤ d') : QP G c' d' :=
  ⟨h.1.mono h1, h.2.1.mono h1, let ⟨F, a, b⟩ := h.2.2; ⟨F, a.mono h2, b⟩⟩

lemma QP.add {G H : ℝ → ℂ} {c d c' d' : ℝ} (h : QP G c d) (h' : QP H c' d') :
    QP (fun t => G t + H t) (c + c') (d + d') := by
  obtain ⟨a, b, F, f1, f2⟩ := h
  obtain ⟨a', b', F', f1', f2'⟩ := h'
  exact ⟨a.add a', b.add b', _, f1.add f1', fun x => by rw [add_mul, f2, f2']; ring⟩

lemma QP.mul {G H : ℝ → ℂ} {c d c' d' : ℝ} (h : QP G c d) (h' : QP H c' d') :
    QP (fun t => G t * H t) (c * c') (d * c' + c * d') := by
  obtain ⟨a, b, F, f1, f2⟩ := h
  obtain ⟨a', b', F', f1', f2'⟩ := h'
  exact ⟨a.mul a', b.mul b', _, (f1.mul a').add (b.mul f1'), fun x => by
    linear_combination H x.1 * f2 x + G x.2 * f2' x⟩

lemma QP.const (z : ℂ) : QP (fun _ => z) ‖z‖ 0 :=
  ⟨TP.const z, TP.const z, fun _ => 0, by simpa using TP.const 0, fun x => by simp⟩

lemma ch_e1 (m n : ℤ) (x y : ℝ) : Kernel.ch (m, n) x y = e1 m x * e1 n y := ch_eq (m, n) x y

lemma e1_zero (x : ℝ) : e1 0 x = 1 := by simp [e1]

lemma e1_add (m n : ℤ) (x : ℝ) : e1 (m + n) x = e1 m x * e1 n x := by
  rw [e1, e1, e1, ← Complex.exp_add]; congr 1; push_cast; ring

lemma QP.z : QP (e1 1) 16 1 := by
  refine ⟨?_, ?_, fun _ => 1, by simpa using TP.const 1, fun x => by simp⟩
  · have := TP.ch (1, 0)
    simp only [ch_e1, e1_zero, mul_one] at this
    exact this.mono (by norm_num [kw])
  · have := TP.ch (0, 1)
    simp only [ch_e1, e1_zero, one_mul] at this
    exact this.mono (by norm_num [kw])

lemma QP.zinv : QP (e1 (-1)) 16 256 := by
  refine ⟨?_, ?_, fun x => -1 * Kernel.ch (-1, -1) x.1 x.2, ((TP.ch (-1, -1)).smul (-1)).mono
    (by norm_num [kw]), fun x => ?_⟩
  · have := TP.ch (-1, 0)
    simp only [ch_e1, e1_zero, mul_one] at this
    exact this.mono (by norm_num [kw])
  · have := TP.ch (0, -1)
    simp only [ch_e1, e1_zero, one_mul] at this
    exact this.mono (by norm_num [kw])
  · have h : ∀ t, e1 (-1) t * e1 1 t = 1 := fun t => by rw [← e1_add]; exact e1_zero t
    beta_reduce; rw [ch_e1]
    linear_combination -e1 (-1) x.2 * h x.1 + e1 (-1) x.1 * h x.2

lemma QP.e (m : ℤ) : ∃ c d, QP (e1 m) c d := by
  induction m using Int.induction_on with
  | zero => exact ⟨_, _, by rw [funext e1_zero]; exact QP.const 1⟩
  | succ n ih =>
    obtain ⟨c, d, h⟩ := ih
    exact ⟨_, _, by rw [funext (e1_add _ 1)]; exact h.mul QP.z⟩
  | pred n ih =>
    obtain ⟨c, d, h⟩ := ih
    have e : e1 (-(n:ℤ) - 1) = fun x => e1 (-(n:ℤ)) x * e1 (-1) x :=
      funext fun x => by rw [sub_eq_add_neg, e1_add]
    exact ⟨_, _, by rw [e]; exact h.mul QP.zinv⟩

lemma QP.poly (S : Finset ℤ) (w : ℤ → ℂ) : ∃ c d, QP (fun x => ∑ m ∈ S, w m * e1 m x) c d := by
  classical
  induction S using Finset.induction_on with
  | empty => exact ⟨_, _, by simp only [Finset.sum_empty]; exact QP.const 0⟩
  | insert m S hm ih =>
    obtain ⟨c, d, h⟩ := ih
    obtain ⟨c', d', h'⟩ := QP.e m
    exact ⟨_, _, by simp only [Finset.sum_insert hm]; exact ((QP.const (w m)).mul h').add h⟩

lemma QP.pow {G : ℝ → ℂ} {C : ℝ} (h : QP G C C) (n : ℕ) :
    QP (fun t => G t ^ n) (C ^ n) (n * C ^ n) := by
  induction n with
  | zero => simpa using QP.const 1
  | succ n ih =>
    simp only [pow_succ]
    exact (ih.mul h).mono le_rfl (le_of_eq (by push_cast; ring))

/-- The coefficients of the divided difference `D_s`. -/
lemma divided_coeff (X : ℝ → ℂ) {c d : ℝ} (hX : QP X c d) : ∃ (A : ℝ) (p : ℕ → ℝ × ℝ → ℂ), 1 ≤ A ∧
    (∀ x, p 0 x = 1) ∧ (∀ n, TP (p n) (A ^ n)) ∧
    ∀ n x, p n x * (e1 1 x.1 - e1 1 x.2) =
      e1 1 x.1 * X x.1 ^ n / n.factorial - e1 1 x.2 * X x.2 ^ n / n.factorial := by
  obtain ⟨C, hC⟩ : ∃ C, C = max 1 (max c d) := ⟨_, rfl⟩
  have C1 : 1 ≤ C := hC ▸ le_max_left _ _
  have hX := hX.mono (c' := C) (d' := C) (hC ▸ (le_max_left _ _).trans (le_max_right _ _))
    (hC ▸ (le_max_right _ _).trans (le_max_right _ _))
  have key : ∀ n : ℕ, ∃ F, TP F ((17 * C) ^ n) ∧ (n = 0 → ∀ x, F x = 1) ∧
      ∀ x : ℝ × ℝ, F x * (e1 1 x.1 - e1 1 x.2) =
      e1 1 x.1 * X x.1 ^ n / n.factorial - e1 1 x.2 * X x.2 ^ n / n.factorial := by
    intro n
    rcases Nat.eq_zero_or_pos n with h | h
    · subst h
      exact ⟨fun _ => 1, by simpa using TP.const 1, fun _ _ => rfl, fun x => by simp⟩
    · obtain ⟨_, _, F, f1, f2⟩ := QP.z.mul (hX.pow n)
      refine ⟨fun x => (1 / (n.factorial : ℂ)) * F x, (f1.smul _).mono ?_, fun h0 => by omega,
        fun x => ?_⟩
      · have hf : ‖(1 / (n.factorial : ℂ))‖ ≤ 1 := by
          rw [norm_div, norm_one, Complex.norm_natCast]
          exact div_le_one_of_le₀ (by exact_mod_cast Nat.succ_le_of_lt n.factorial_pos) (by positivity)
        have h17 : 1 + 16 * (n:ℝ) ≤ 17 ^ n := by
          have := one_add_mul_le_pow (a := (16:ℝ)) (by norm_num) n
          norm_num at this; linarith
        have hCn : 0 ≤ C ^ n := by positivity
        calc _ ≤ 1 * (1 * C ^ n + 16 * (n * C ^ n)) := mul_le_mul_of_nonneg_right hf (by positivity)
          _ = (1 + 16 * (n:ℝ)) * C ^ n := by ring
          _ ≤ 17 ^ n * C ^ n := mul_le_mul_of_nonneg_right h17 hCn
          _ = _ := (mul_pow _ _ _).symm
      · rw [mul_assoc, f2]; ring
  choose p hp using key
  exact ⟨17 * C, p, by linarith, fun x => (hp 0).2.1 rfl x, fun n => (hp n).1, fun n => (hp n).2.2⟩

/-! ### The kernel -/

lemma norm_e1_sub (a b : ℝ) : ‖e1 1 a - e1 1 b‖ = 2 * |Real.sin (Real.pi * (a - b))| := by
  have h : e1 1 a - e1 1 b = Complex.exp (((Real.pi * (a + b) : ℝ) : ℂ) * Complex.I) *
      (2 * Complex.I * ((Real.sin (Real.pi * (a - b)) : ℝ) : ℂ)) := by
    have h1 : e1 1 a = Complex.exp (((Real.pi * (a + b) : ℝ) : ℂ) * Complex.I) *
        Complex.exp (((Real.pi * (a - b) : ℝ) : ℂ) * Complex.I) := by
      rw [e1, ← Complex.exp_add]; congr 1; push_cast; ring
    have h2 : e1 1 b = Complex.exp (((Real.pi * (a + b) : ℝ) : ℂ) * Complex.I) *
        Complex.exp (-((Real.pi * (a - b) : ℝ) : ℂ) * Complex.I) := by
      rw [e1, ← Complex.exp_add]; congr 1; push_cast; ring
    rw [h1, h2, ← mul_sub, Complex.ofReal_sin, Complex.sin]
    congr 1
    linear_combination (Complex.exp (((Real.pi * (a - b) : ℝ) : ℂ) * Complex.I) -
      Complex.exp (-((Real.pi * (a - b) : ℝ) : ℂ) * Complex.I)) * Complex.I_sq
  rw [h, norm_mul, Complex.norm_exp_ofReal_mul_I, one_mul, norm_mul, norm_mul, Complex.norm_I,
    Complex.norm_real, Real.norm_eq_abs]
  norm_num

lemma hasDerivAt_e1 (x : ℝ) : HasDerivAt (e1 1) (2 * Real.pi * Complex.I * e1 1 x) x := by
  have h : HasDerivAt (fun x : ℝ => ((2 * Real.pi * (((1:ℤ):ℝ) * x) : ℝ) : ℂ) * Complex.I)
      (((2 * Real.pi : ℝ) : ℂ) * Complex.I) x := by
    have h1 : HasDerivAt (fun x : ℝ => 2 * Real.pi * (((1:ℤ):ℝ) * x)) (2 * Real.pi) x := by
      have := ((hasDerivAt_id x).const_mul ((1:ℤ):ℝ)).const_mul (2 * Real.pi)
      exact this.congr_deriv (by simp)
    exact h1.ofReal_comp.mul_const _
  refine h.cexp.congr_deriv ?_
  rw [e1]; push_cast; ring

theorem reparam_series' (S : Finset ℤ) (w : ℤ → ℂ) (ξ ξ' : ℝ → ℝ)
    (hξ : ∀ x, (ξ x : ℂ) = ∑ m ∈ S, w m * Complex.exp (((2 * Real.pi * (m * x) : ℝ) : ℂ) * Complex.I))
    (hξ' : ∀ x, HasDerivAt ξ (ξ' x) x) :
    ∃ (s₀ : ℝ) (a : ℕ → ℤ × ℤ → ℂ), 0 < s₀ ∧ a 0 = 0 ∧
      (∀ n, Summable fun p => ‖a n p‖ * kw p) ∧ (Summable fun n => kNorm (a n) * s₀ ^ n) ∧
      ∀ s : ℝ, |s| ≤ s₀ → (∀ x, 0 < 1 + s * ξ' x) ∧
        IsSmooth (reparamK ξ ξ' s) (fun p => ∑' n, a n p * (s : ℂ) ^ n) := by
  classical
  obtain ⟨X, hX⟩ : ∃ X : ℝ → ℂ, ∀ t, X t = 2 * Real.pi * Complex.I * ξ t := ⟨_, fun _ => rfl⟩
  obtain ⟨c, d, hQ⟩ : ∃ c d, QP X c d := by
    obtain ⟨c, d, h⟩ := QP.poly S w
    have e : X = fun t => (2 * Real.pi * Complex.I) * ∑ m ∈ S, w m * e1 m t :=
      funext fun t => by rw [hX, hξ]; rfl
    rw [e]
    exact ⟨_, _, (QP.const (2 * Real.pi * Complex.I)).mul h⟩
  obtain ⟨A, p, A1, p0, pT, pD⟩ := divided_coeff X hQ
  have A0 : 0 < A := by linarith
  -- the coefficients of the logarithm
  obtain ⟨L, hL⟩ : ∃ L : ℕ → ℝ × ℝ → ℂ, ∀ n x, L n x = logC (fun k => p k x) n := ⟨_, fun _ _ => rfl⟩
  have LT : ∀ n, TP (L n) ((4 * A) ^ n) := by
    intro n
    rw [show L n = fun x => logC (fun k => p k x) n from funext (hL n)]
    cases n with
    | zero => simp only [logC]; simpa using (TP.const 0).mono (by simp : ‖(0:ℂ)‖ ≤ 1)
    | succ n =>
      have h := logD_bound (T := TP) (fun F c c' h h' => h.mono h') (fun F G c d h h' => h.add h')
        (fun F G c d h h' => h.mul h') (fun a F c h => h.smul a) (p := p) A0.le (fun n _ => pT n) n
      have h2 := h.smul (1 / ((n:ℂ) + 1))
      refine (cast (congrArg₂ TP (funext fun x => ?_) rfl) h2 : TP _ _).mono (?_ : _ * _ ≤ _)
      · simp only [logC]; ring
      · refine mul_le_of_le_one_left (by positivity) ?_
        rw [norm_div, norm_one, show ((n:ℂ) + 1) = ((n + 1 : ℕ) : ℂ) by push_cast; ring,
          Complex.norm_natCast]
        exact div_le_one_of_le₀ (by push_cast; linarith [(Nat.cast_nonneg n : (0:ℝ) ≤ n)]) (by positivity)
  obtain ⟨k, hk⟩ : ∃ k : ℕ → ℝ × ℝ → ℂ, ∀ n x, k n x =
      -1 * L n x + (1/2 * L n (x.1, x.1) + 1/2 * L n (x.2, x.2)) := ⟨_, fun _ _ => rfl⟩
  have kT : ∀ n, TP (k n) (2 * (4 * A) ^ n) := by
    intro n
    rw [funext (hk n)]
    refine (((LT n).smul (-1)).add (((LT n).diag1.smul (1/2)).add ((LT n).diag2.smul (1/2)))).mono ?_
    rw [norm_neg, norm_one, norm_div, norm_one, Complex.norm_ofNat]
    linarith
  have k0 : ∀ x, k 0 x = 0 := fun x => by rw [hk, hL, hL, hL]; simp [logC]
  choose a₁ ha₁ using fun n => (kT n).coeff
  obtain ⟨a, ha⟩ : ∃ a : ℕ → ℤ × ℤ → ℂ, a = fun n => if n = 0 then 0 else a₁ n := ⟨_, rfl⟩
  have aS : ∀ n, Summable (fun q => ‖a n q‖ * kw q) := by
    intro n; rw [ha]; by_cases h : n = 0
    · simp [h, summable_zero]
    · simp only [h, ite_false]; exact (ha₁ n).1
  have aN : ∀ n, kNorm (a n) ≤ 2 * (4 * A) ^ n := by
    intro n; rw [ha]; by_cases h : n = 0
    · simp [h, kNorm]
    · simp only [h, ite_false]; exact (ha₁ n).2.1
  have aE : ∀ n (x : ℝ × ℝ), ∑' q, a n q * Kernel.ch q x.1 x.2 = k n x := by
    intro n x; rw [ha]; by_cases h : n = 0
    · subst h; simp [k0]
    · simp only [h, ite_false]; exact (ha₁ n).2.2 x
  obtain ⟨s₀, hs₀⟩ : ∃ s₀ : ℝ, s₀ = 1 / (16 * A) := ⟨_, rfl⟩
  have s0 : 0 < s₀ := by rw [hs₀]; positivity
  have sN : Summable fun n => kNorm (a n) * s₀ ^ n := by
    refine Summable.of_nonneg_of_le (fun n => mul_nonneg (kNorm_nonneg _) (by positivity)) (fun n => ?_)
      ((summable_geometric_of_lt_one (r := (1/4 : ℝ)) (by norm_num) (by norm_num)).mul_left 2)
    calc _ ≤ 2 * (4 * A) ^ n * s₀ ^ n := mul_le_mul_of_nonneg_right (aN n) (by positivity)
      _ = 2 * (4 * A * s₀) ^ n := by rw [mul_pow (4 * A)]; ring
      _ = _ := by rw [hs₀]; congr 2; field_simp; norm_num
  -- the function `D_s` for one value of `s`
  have main : ∀ s : ℝ, |s| ≤ s₀ → ∃ D : ℝ × ℝ → ℂ,
      (∀ x, D x = Complex.exp (∑' n, L n x * (s:ℂ) ^ n)) ∧ (∀ x, Summable fun n => L n x * (s:ℂ) ^ n) ∧
      (∀ x : ℝ × ℝ, D x * (e1 1 x.1 - e1 1 x.2) = e1 1 (x.1 + s * ξ x.1) - e1 1 (x.2 + s * ξ x.2)) ∧
      ∀ x, ‖D (x, x)‖ = |1 + s * ξ' x| := by
    intro s hs
    have hsn : ‖(s:ℂ)‖ ≤ s₀ := by rwa [Complex.norm_real, Real.norm_eq_abs]
    have hsA : ‖(s:ℂ)‖ < 1 / (8 * A) := by
      refine hsn.trans_lt ?_
      rw [hs₀]; exact one_div_lt_one_div_of_lt (by positivity) (by linarith)
    have hsA2 : A * ‖(s:ℂ)‖ ≤ 1/2 := by
      calc _ ≤ A * s₀ := by gcongr
        _ = 1/16 := by rw [hs₀]; field_simp
        _ ≤ _ := by norm_num
    have hsA4 : 4 * A * ‖(s:ℂ)‖ ≤ 1/2 := by
      calc _ ≤ 4 * A * s₀ := by gcongr
        _ = 1/4 := by rw [hs₀]; field_simp; norm_num
        _ ≤ _ := by norm_num
    have geo : Summable fun n : ℕ => (1/2 : ℝ) ^ n := summable_geometric_of_lt_one (by norm_num) (by norm_num)
    have pb : ∀ n x, ‖p n x * (s:ℂ) ^ n‖ ≤ (1/2 : ℝ) ^ n := by
      intro n x
      rw [norm_mul, norm_pow]
      calc _ ≤ A ^ n * ‖(s:ℂ)‖ ^ n := by gcongr; exact (pT n).norm_le x
        _ = (A * ‖(s:ℂ)‖) ^ n := (mul_pow _ _ _).symm
        _ ≤ _ := by gcongr
    have Lb : ∀ n x, ‖L n x * (s:ℂ) ^ n‖ ≤ (1/2 : ℝ) ^ n := by
      intro n x
      rw [norm_mul, norm_pow]
      calc _ ≤ (4 * A) ^ n * ‖(s:ℂ)‖ ^ n := by gcongr; exact (LT n).norm_le x
        _ = (4 * A * ‖(s:ℂ)‖) ^ n := (mul_pow _ _ _).symm
        _ ≤ _ := by gcongr
    have ps : ∀ x, Summable fun n => p n x * (s:ℂ) ^ n := fun x => Summable.of_norm_bounded geo (pb · x)
    obtain ⟨D, hD⟩ : ∃ D : ℝ × ℝ → ℂ, D = fun x => ∑' n, p n x * (s:ℂ) ^ n := ⟨_, rfl⟩
    have hG : ∀ t, HasSum (fun n : ℕ => e1 1 t * X t ^ n / n.factorial * (s:ℂ) ^ n)
        (e1 1 (t + s * ξ t)) := by
      intro t
      have h := (NormedSpace.expSeries_div_hasSum_exp ((s:ℂ) * X t)).mul_left (e1 1 t)
      rw [← Complex.exp_eq_exp_ℂ] at h
      have e : e1 1 t * Complex.exp ((s:ℂ) * X t) = e1 1 (t + s * ξ t) := by
        rw [e1, e1, ← Complex.exp_add, hX]; congr 1; push_cast; ring
      rw [e] at h
      refine h.congr_fun fun n => ?_
      rw [mul_pow]; ring
    have Deq : ∀ x : ℝ × ℝ, D x * (e1 1 x.1 - e1 1 x.2) =
        e1 1 (x.1 + s * ξ x.1) - e1 1 (x.2 + s * ξ x.2) := by
      intro x
      rw [hD]; simp only
      rw [← tsum_mul_right, ← ((hG x.1).sub (hG x.2)).tsum_eq]
      refine tsum_congr fun n => ?_
      linear_combination (s:ℂ) ^ n * pD n x
    refine ⟨D, fun x => ?_, fun x => Summable.of_norm_bounded geo (Lb · x), Deq, fun x => ?_⟩
    · have := exp_logC (p := fun n => p n x) A0 (p0 x) (fun n => (pT n).norm_le x) hsA
      rw [hD]; simp only [hL]; exact this.symm
    · have Dc : Continuous D := by
        rw [hD]
        exact continuous_tsum (fun n => (pT n).continuous.mul continuous_const) geo pb
      have l1 : Filter.Tendsto (fun y => D (x, y)) (nhdsWithin x {x}ᶜ) (nhds (D (x, x))) :=
        ((Dc.comp (by fun_prop : Continuous fun y : ℝ => (x, y))).tendsto x).mono_left nhdsWithin_le_nhds
      have l2 := hasDerivAt_iff_tendsto_slope.1 (hasDerivAt_e1 x)
      have hf : HasDerivAt (fun t => t + s * ξ t) (1 + s * ξ' x) x :=
        (hasDerivAt_id x).add ((hξ' x).const_mul s)
      have l3 := hasDerivAt_iff_tendsto_slope.1 ((hasDerivAt_e1 (x + s * ξ x)).scomp x hf)
      have l4 := tendsto_nhds_unique (l3.congr fun y => ?_) (l1.mul l2)
      · have h2 := congrArg norm l4
        have h3 : ‖(2 * Real.pi * Complex.I : ℂ)‖ ≠ 0 := by
          rw [norm_ne_zero_iff]; simp [Real.pi_ne_zero]
        rw [norm_smul] at h2
        generalize (2 * Real.pi * Complex.I : ℂ) = Z at h2 h3
        simp only [norm_mul, norm_e1, mul_one, Real.norm_eq_abs] at h2
        exact (mul_right_cancel₀ h3 h2).symm
      · have := Deq (x, y)
        simp only at this
        simp only [slope, Function.comp, vsub_eq_sub]
        rw [mul_smul_comm]; congr 1
        linear_combination this
  have logD' : ∀ s : ℝ, |s| ≤ s₀ → ∀ D : ℝ × ℝ → ℂ,
      (∀ x, D x = Complex.exp (∑' n, L n x * (s:ℂ) ^ n)) → ∀ x,
      Real.log ‖D x‖ = (∑' n, L n x * (s:ℂ) ^ n).re := by
    intro s _ D h x; rw [h, Complex.norm_exp, Real.log_exp]
  have hpos : ∀ s : ℝ, |s| ≤ s₀ → ∀ x, 1 + s * ξ' x ≠ 0 := by
    intro s hs x h
    obtain ⟨D, h1, _, _, h4⟩ := main s hs
    have := h4 x
    rw [h, abs_zero, norm_eq_zero, h1] at this
    exact Complex.exp_ne_zero _ this
  refine ⟨s₀, a, s0, by rw [ha]; simp, aS, sN, fun s hs => ?_⟩
  have pos : ∀ x, 0 < 1 + s * ξ' x := by
    intro x
    by_contra hneg
    push Not at hneg
    have h1 : 1 ≤ |s| * |ξ' x| := by rw [← abs_mul]; linarith [neg_abs_le (s * ξ' x)]
    have h2 : ξ' x ≠ 0 := fun h => by rw [h, abs_zero, mul_zero] at h1; linarith
    refine hpos (-1 / ξ' x) ?_ x (by field_simp; ring)
    rw [abs_div, abs_neg, abs_one]
    refine le_trans ?_ hs
    rw [div_le_iff₀ (abs_pos.2 h2)]; exact h1
  refine ⟨pos, ?_, ?_⟩
  · -- norm of the coefficients
    have hd : Summable fun q : ℕ × (ℤ × ℤ) => ‖a q.1 q.2 * (s:ℂ) ^ q.1‖ * kw q.2 := by
      rw [summable_prod_of_nonneg fun q => mul_nonneg (norm_nonneg _) (kw_nonneg _)]
      have e : ∀ n, (fun q => ‖a n q * (s:ℂ) ^ n‖ * kw q) = fun q => ‖a n q‖ * kw q * |s| ^ n := by
        intro n; funext q; rw [norm_mul, norm_pow, Complex.norm_real, Real.norm_eq_abs]; ring
      refine ⟨fun n => by simp only [e n]; exact (aS n).mul_right _, ?_⟩
      simp only [e, tsum_mul_right]
      refine Summable.of_nonneg_of_le (fun n => mul_nonneg (kNorm_nonneg (a n)) (by positivity))
        (fun n => ?_) sN
      exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (abs_nonneg _) hs n) (kNorm_nonneg (a n))
    have hd2 := hd.prod_symm
    have h3 : Summable fun q : ℤ × ℤ => ∑' n, ‖a n q * (s:ℂ) ^ n‖ * kw q := hd2.prod
    refine Summable.of_nonneg_of_le (fun q => mul_nonneg (norm_nonneg _) (kw_nonneg q)) (fun q => ?_) h3
    rw [tsum_mul_right]
    refine mul_le_mul_of_nonneg_right (norm_tsum_le_tsum_norm ?_) (kw_nonneg q)
    refine Summable.of_nonneg_of_le (fun _ => norm_nonneg _) (fun n => ?_) (hd2.prod_factor q)
    exact le_mul_of_one_le_right (norm_nonneg _) (one_le_kw q)
  · intro x y
    have hd : Summable fun q : ℕ × (ℤ × ℤ) => a q.1 q.2 * (s:ℂ) ^ q.1 * Kernel.ch q.2 x y := by
      refine Summable.of_norm ?_
      rw [summable_prod_of_nonneg fun q => norm_nonneg _]
      have e : ∀ n, (fun q => ‖a n q * (s:ℂ) ^ n * Kernel.ch q x y‖) = fun q => ‖a n q‖ * |s| ^ n := by
        intro n; funext q
        rw [norm_mul, norm_mul, norm_pow, Complex.norm_real, Real.norm_eq_abs, norm_ch, mul_one]
      have s1 : ∀ n, Summable fun q => ‖a n q‖ := fun n =>
        Summable.of_nonneg_of_le (fun _ => norm_nonneg _)
          (fun q => le_mul_of_one_le_right (norm_nonneg _) (one_le_kw q)) (aS n)
      refine ⟨fun n => by simp only [e n]; exact (s1 n).mul_right _, ?_⟩
      simp only [e, tsum_mul_right]
      refine Summable.of_nonneg_of_le (fun n => mul_nonneg (tsum_nonneg fun _ => norm_nonneg _) (by positivity))
        (fun n => ?_) sN
      refine mul_le_mul ((s1 n).tsum_le_tsum
        (fun q => le_mul_of_one_le_right (norm_nonneg _) (one_le_kw q)) (aS n))
        (pow_le_pow_left₀ (abs_nonneg _) hs n) (by positivity) (kNorm_nonneg (a n))
    have swap : ∑' q : ℤ × ℤ, (∑' n, a n q * (s:ℂ) ^ n) * Kernel.ch q x y =
        ∑' n, k n (x, y) * (s:ℂ) ^ n := by
      simp only [← tsum_mul_right]
      rw [Summable.tsum_comm (f := fun (n : ℕ) (q : ℤ × ℤ) => a n q * (s:ℂ) ^ n * Kernel.ch q x y)
        hd]
      refine tsum_congr fun n => ?_
      rw [← aE n (x, y), ← tsum_mul_right]
      exact tsum_congr fun q => by ring
    obtain ⟨D, h1, h2, h3, h4⟩ := main s hs
    have hl := logD' s hs D h1
    have ek : (∑' n, k n (x, y) * (s:ℂ) ^ n).re =
        -Real.log ‖D (x, y)‖ + Real.log ‖D (x, x)‖ / 2 + Real.log ‖D (y, y)‖ / 2 := by
      have : ∀ n, k n (x, y) * (s:ℂ) ^ n = -1 * (L n (x, y) * (s:ℂ) ^ n)
          + (1/2 * (L n (x, x) * (s:ℂ) ^ n) + 1/2 * (L n (y, y) * (s:ℂ) ^ n)) := fun n => by
        rw [hk]; ring
      have half : ∀ z : ℂ, (1/2 * z).re = z.re / 2 := fun z => by
        rw [show (1/2 : ℂ) = ((1/2 : ℝ) : ℂ) by push_cast; ring, Complex.re_ofReal_mul]; ring
      rw [tsum_congr this, ((h2 _).mul_left _).tsum_add (((h2 _).mul_left _).add ((h2 _).mul_left _)),
        ((h2 _).mul_left _).tsum_add ((h2 _).mul_left _), tsum_mul_left, tsum_mul_left, tsum_mul_left,
        Complex.add_re, Complex.add_re, half, half, hl, hl, hl, neg_one_mul, Complex.neg_re]
      ring
    rw [swap]
    unfold reparamK
    split_ifs with hz
    · obtain ⟨z, hz⟩ := hz
      have hx : x = y + z := by linarith
      have per : ∀ n, L n (x, y) = L n (y, y) ∧ L n (x, x) = L n (y, y) := by
        intro n; subst hx
        exact ⟨by simpa using (LT n).per y y z 0, (LT n).per y y z z⟩
      have : ∀ n, k n (x, y) * (s:ℂ) ^ n = 0 := by
        intro n; rw [hk, (per n).1, (per n).2]; ring
      simp [this]
    · rw [ek, h4, h4, abs_of_pos (pos x), abs_of_pos (pos y)]
      have hs : Real.sin (Real.pi * (x - y)) ≠ 0 := by
        intro h0
        obtain ⟨z, h0⟩ := Real.sin_eq_zero_iff.1 h0
        exact hz ⟨z, by have := Real.pi_pos; field_simp at h0; linarith⟩
      have h5 := congrArg norm (h3 (x, y))
      rw [norm_mul, norm_e1_sub, norm_e1_sub] at h5
      have h6 : ‖D (x, y)‖ = |Real.sin (Real.pi * ((x + s * ξ x) - (y + s * ξ y))) /
          Real.sin (Real.pi * (x - y))| := by
        rw [abs_div, eq_div_iff (abs_ne_zero.2 hs)]
        linarith
      rw [h6]

end Schmid.Kernel
