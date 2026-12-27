import Schmid.PinEnergy
import Schmid.Abel

/-!
# Charges inside the disc against the ring (item B2, main part)

Charges `u_j` sit at points `w_j = ζ_i ω_i(s_j)` of the open unit disc, `ζ_i = e^{2πi i/M}`, `i` the cell and `s_j` the
offset; `ω_i` is within `C/M` of `1`, Lipschitz with constant `C/M`, and `|ω_i|^M ≤ θ < 1`.  Then for neutral `u`
`∑_k |∑_j u_j w_j^k|²/k ≤ ū·C_M ū + K ∑_i |u_i|_*²`, `K = K(C, θ)` (`disc_ring`).
The left side is the quadratic form of `-log|1 - w w̄'|`.  Proof mode by mode: `ω^k = ∑_p binom(k,p) M^{-p} μ^p`,
`μ = M(ω - 1)`, and Parseval for each `p`.  No estimate of kernels, no distinction of near and far pairs.
-/

namespace Schmid.Disc

open Finset Real Kernel

lemma choose_le (k p : ℕ) {M : ℕ} (hM : 0 < M) (hk : k ≤ M) : (k.choose p : ℝ) * (1 / (M:ℝ)) ^ p ≤ 1 / p.factorial ∧
    (1 ≤ p → (k.choose p : ℝ) * (1 / (M:ℝ)) ^ p ≤ (k / M) * (1 / p.factorial)) := by
  have M0 : (0:ℝ) < M := by exact_mod_cast hM
  have f0 : (0:ℝ) < p.factorial := by exact_mod_cast p.factorial_pos
  have r0 : (0:ℝ) ≤ k / M := by positivity
  have r1 : (k:ℝ) / M ≤ 1 := by rw [div_le_one M0]; exact_mod_cast hk
  have a : (k.choose p : ℝ) * (1 / (M:ℝ)) ^ p ≤ (k / M : ℝ) ^ p * (1 / p.factorial) := by
    refine (mul_le_mul_of_nonneg_right (Nat.choose_le_pow_div (α := ℝ) p k) (by positivity)).trans (le_of_eq ?_)
    rw [div_pow, div_pow, one_pow]; field_simp
  refine ⟨a.trans ?_, fun hp => a.trans ?_⟩
  · exact mul_le_of_le_one_left (by positivity) (pow_le_one₀ r0 r1)
  · refine mul_le_mul_of_nonneg_right ?_ (by positivity)
    calc (k / M : ℝ) ^ p ≤ (k / M : ℝ) ^ 1 := pow_le_pow_of_le_one r0 r1 hp
      _ = _ := pow_one _

lemma sq_fact (x : ℕ → ℝ) (n : ℕ) : (∑ p ∈ range n, 1 / (p.factorial : ℝ) * x p) ^ 2 ≤
    3 * ∑ p ∈ range n, 1 / (p.factorial : ℝ) * x p ^ 2 := by
  have h := sum_sq_le_sum_mul_sum_of_sq_eq_mul (range n) (r := fun p => 1 / (p.factorial : ℝ) * x p)
    (f := fun p => 1 / (p.factorial : ℝ)) (g := fun p => 1 / (p.factorial : ℝ) * x p ^ 2)
    (fun p _ => by positivity) (fun p _ => by positivity) (fun p _ => by ring)
  refine h.trans (mul_le_mul_of_nonneg_right ?_ (sum_nonneg fun p _ => by positivity))
  have := Real.sum_le_exp_of_nonneg (x := 1) zero_le_one n
  simp only [one_pow] at this
  exact this.trans (Real.exp_one_lt_d9.le.trans (by norm_num))

lemma fact_sum {C : ℝ} (hC : 0 ≤ C) (n : ℕ) : ∑ p ∈ range n, 1 / (p.factorial : ℝ) * ((p + 1) * C ^ (p + 1)) ^ 2 ≤
    C ^ 2 * exp (4 * C ^ 2) := by
  refine le_trans ?_ (mul_le_mul_of_nonneg_left (Real.sum_le_exp_of_nonneg (x := 4 * C ^ 2) (by positivity) n) (sq_nonneg C))
  rw [mul_sum]
  refine sum_le_sum fun p _ => ?_
  have h2 : ((p:ℝ) + 1) ≤ 2 ^ p := by exact_mod_cast Nat.succ_le_of_lt p.lt_two_pow_self
  have h4 : ((p:ℝ) + 1) ^ 2 ≤ 4 ^ p := by
    refine (pow_le_pow_left₀ (by positivity) h2 2).trans (le_of_eq ?_)
    rw [← pow_mul, mul_comm, pow_mul]; norm_num
  have e1 : 1 / (p.factorial : ℝ) * ((p + 1) * C ^ (p + 1)) ^ 2 = ((p:ℝ) + 1) ^ 2 * (C ^ (2 * p + 2) / p.factorial) := by
    ring
  have e2 : C ^ 2 * ((4 * C ^ 2) ^ p / p.factorial) = 4 ^ p * (C ^ (2 * p + 2) / p.factorial) := by
    rw [mul_pow, ← pow_mul]; ring
  rw [e1, e2]
  exact mul_le_mul_of_nonneg_right h4 (by positivity)

lemma pow_lip {a b : ℂ} {r : ℝ} (ha : ‖a‖ ≤ r) (hb : ‖b‖ ≤ r) (n : ℕ) : ‖a ^ n - b ^ n‖ ≤ n * r ^ (n - 1) * ‖a - b‖ := by
  have r0 : 0 ≤ r := (norm_nonneg a).trans ha
  induction n with
  | zero => simp
  | succ n ih =>
    have e : a ^ (n + 1) - b ^ (n + 1) = a ^ n * (a - b) + (a ^ n - b ^ n) * b := by ring
    rw [e]
    refine (norm_add_le _ _).trans ?_
    rw [norm_mul, norm_mul, norm_pow]
    have h1 : ‖a‖ ^ n ≤ r ^ n := pow_le_pow_left₀ (norm_nonneg _) ha n
    have h2 : ‖a ^ n - b ^ n‖ * ‖b‖ ≤ n * r ^ (n - 1) * ‖a - b‖ * r := mul_le_mul ih hb (norm_nonneg _) (by positivity)
    have h3 : (n:ℝ) * r ^ (n - 1) * r = n * r ^ n := by
      rcases n with _ | n
      · simp
      · rw [Nat.add_sub_cancel, pow_succ]; ring
    have h4 := mul_le_mul_of_nonneg_right h1 (norm_nonneg (a - b))
    have : (n:ℝ) * r ^ (n - 1) * ‖a - b‖ * r = n * r ^ n * ‖a - b‖ := by rw [← h3]; ring
    rw [this] at h2
    rw [Nat.add_sub_cancel]; push_cast; linarith

lemma moment {ι : Type*} [DecidableEq ι] (S : Finset ι) (s q : ι → ℝ) (f : ℝ → ℂ) {A : ℝ} (hA : 0 ≤ A)
    (hs : ∀ k ∈ S, 0 ≤ s k ∧ s k ≤ 1) (h0 : ‖f 0‖ ≤ A)
    (hf : ∀ x y, 0 ≤ x → x ≤ 1 → 0 ≤ y → y ≤ 1 → ‖f x - f y‖ ≤ A * |x - y|) :
    (∑ k ∈ S, (q k : ℂ) * f (s k)).re ^ 2 ≤ 2 * A ^ 2 * noise S s q ∧
      (∑ k ∈ S, (q k : ℂ) * f (s k)).im ^ 2 ≤ 2 * A ^ 2 * noise S s q := by
  have F0 := form_nonneg S s q (a := 0) fun k hk => (hs k hk).1
  have N0 := sq_add_form_le S s q (a := 0) le_rfl
  have key : ∀ g : ℝ → ℝ, |g 0| ≤ A → (∀ x y, 0 ≤ x → x ≤ 1 → 0 ≤ y → y ≤ 1 → |g x - g y| ≤ A * |x - y|) →
      (∑ k ∈ S, q k * g (s k)) ^ 2 ≤ 2 * A ^ 2 * noise S s q := by
    intro g g0 g1
    have h := abel_one S s q g hA zero_le_one (by norm_num) hs g0 g1
    have h2 := pow_le_pow_left₀ (abs_nonneg _) h 2
    rw [sq_abs] at h2
    refine h2.trans ?_
    have q1 := sq_abs (∑ k ∈ S, q k)
    have q2 := Real.sq_sqrt F0
    have : (A * |∑ k ∈ S, q k| + A * √(form S s q 0)) ^ 2 ≤ 2 * A ^ 2 * (|∑ k ∈ S, q k| ^ 2 + √(form S s q 0) ^ 2) := by
      nlinarith [sq_nonneg (A * |∑ k ∈ S, q k| - A * √(form S s q 0))]
    refine this.trans ?_
    rw [q1, q2]
    exact mul_le_mul_of_nonneg_left N0 (by positivity)
  constructor
  · have := key (fun x => (f x).re) ((Complex.abs_re_le_norm _).trans h0) fun x y a b c d => by
      rw [← Complex.sub_re]; exact (Complex.abs_re_le_norm _).trans (hf x y a b c d)
    rw [Complex.re_sum]; simpa only [Complex.re_ofReal_mul] using this
  · have := key (fun x => (f x).im) ((Complex.abs_im_le_norm _).trans h0) fun x y a b c d => by
      rw [← Complex.sub_im]; exact (Complex.abs_im_le_norm _).trans (hf x y a b c d)
    rw [Complex.im_sum]; simpa only [Complex.im_ofReal_mul] using this

variable {M : ℕ} [NeZero M]

/-- Parseval for complex charges, with a factor `2`. -/
lemma parseval_two (W : ZMod M → ℂ) : ∑ k ∈ range M, ‖∑ i, W i * ee M (k * i.val)‖ ^ 2 ≤
    2 * M * ∑ i, ((W i).re ^ 2 + (W i).im ^ 2) := by
  have h : ∀ k ∈ range M, ‖∑ i, W i * ee M (k * i.val)‖ ^ 2 ≤ 2 * U2 M (fun i => (W i).re) k + 2 * U2 M (fun i => (W i).im) k := by
    intro k _
    have e : ∑ i, W i * ee M (k * i.val) = ∑ i, ((W i).re : ℂ) * ee M (k * i.val) +
        Complex.I * ∑ i, ((W i).im : ℂ) * ee M (k * i.val) := by
      rw [mul_sum, ← sum_add_distrib]
      refine sum_congr rfl fun i _ => ?_
      conv_lhs => rw [← Complex.re_add_im (W i)]
      ring
    have t := norm_add_le (∑ i, ((W i).re : ℂ) * ee M (k * i.val)) (Complex.I * ∑ i, ((W i).im : ℂ) * ee M (k * i.val))
    rw [← e, norm_mul, Complex.norm_I, one_mul] at t
    have := pow_le_pow_left₀ (norm_nonneg _) t 2
    unfold U2
    nlinarith [sq_nonneg (‖∑ i, ((W i).re : ℂ) * ee M (k * i.val)‖ - ‖∑ i, ((W i).im : ℂ) * ee M (k * i.val)‖)]
  refine (sum_le_sum h).trans (le_of_eq ?_)
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, Lat.U2_parseval, Lat.U2_parseval, sum_add_distrib]; ring

/-- The curves `ω_i` (needed only for occupied cells). -/
structure Near (M : ℕ) (C θ : ℝ) (f : ℝ → ℂ) : Prop where
  bd : ∀ x, 0 ≤ x → x ≤ 1 → M * ‖f x - 1‖ ≤ C
  lip : ∀ x y, 0 ≤ x → x ≤ 1 → 0 ≤ y → y ≤ 1 → M * ‖f x - f y‖ ≤ C * |x - y|
  dec : ∀ x, 0 ≤ x → x ≤ 1 → ‖f x‖ ^ M ≤ θ

/-- `ω^{mM} μ^p`. -/
noncomputable def G (M : ℕ) (f : ℝ → ℂ) (m p : ℕ) (x : ℝ) : ℂ := f x ^ (m * M) * (M * (f x - 1)) ^ p

/-- Size of `G`. -/
noncomputable def Am (C θ : ℝ) (m p : ℕ) : ℝ := (m + 1) * θ ^ (m - 1) * ((p + 1) * C ^ (p + 1))

lemma G_bd {C θ : ℝ} (hC : 1 ≤ C) (h0 : 0 ≤ θ) (h1 : θ < 1) {f : ℝ → ℂ} (hf : Near M C θ f) (m p : ℕ) :
    ‖G M f m p 0‖ ≤ Am C θ m p ∧
    ∀ x y, 0 ≤ x → x ≤ 1 → 0 ≤ y → y ≤ 1 → ‖G M f m p x - G M f m p y‖ ≤ Am C θ m p * |x - y| := by
  have hM := NeZero.pos M
  have M0 : (0:ℝ) < M := by exact_mod_cast hM
  have C0 : 0 ≤ C := by linarith
  have n1 : ∀ x, 0 ≤ x → x ≤ 1 → ‖f x‖ ≤ 1 := fun x a b => by
    by_contra hh
    have := one_lt_pow₀ (not_le.1 hh) hM.ne'
    linarith [hf.dec x a b]
  have mu : ∀ x, 0 ≤ x → x ≤ 1 → ‖(M:ℂ) * (f x - 1)‖ ≤ C := fun x a b => by
    rw [norm_mul, Complex.norm_natCast]; exact hf.bd x a b
  have p1 : ∀ x, 0 ≤ x → x ≤ 1 → ‖f x ^ (m * M)‖ ≤ θ ^ m := fun x a b => by
    rw [mul_comm, pow_mul, norm_pow, norm_pow]; exact pow_le_pow_left₀ (by positivity) (hf.dec x a b) m
  have p2 : ∀ x, 0 ≤ x → x ≤ 1 → ‖((M:ℂ) * (f x - 1)) ^ p‖ ≤ C ^ p := fun x a b => by
    rw [norm_pow]; exact pow_le_pow_left₀ (norm_nonneg _) (mu x a b) p
  have t1 : θ ^ m ≤ θ ^ (m - 1) := pow_le_pow_of_le_one h0 h1.le (Nat.sub_le _ _)
  have c1 : C ^ p ≤ C ^ (p + 1) := pow_le_pow_right₀ hC (Nat.le_succ p)
  have tp : 0 ≤ θ ^ (m - 1) := pow_nonneg h0 _
  have cp : 0 ≤ C ^ (p + 1) := pow_nonneg C0 _
  constructor
  · rw [G, norm_mul]
    refine (mul_le_mul (p1 0 le_rfl zero_le_one) (p2 0 le_rfl zero_le_one) (norm_nonneg _) (by positivity)).trans ?_
    unfold Am
    refine mul_le_mul (t1.trans ?_) (c1.trans ?_) (by positivity) (by positivity)
    · exact le_mul_of_one_le_left tp (by linarith [Nat.cast_nonneg (α := ℝ) m])
    · exact le_mul_of_one_le_left cp (by linarith [Nat.cast_nonneg (α := ℝ) p])
  · intro x y a b c d
    have l := hf.lip x y a b c d
    have e : G M f m p x - G M f m p y = (f x ^ (m * M) - f y ^ (m * M)) * ((M:ℂ) * (f x - 1)) ^ p +
        f y ^ (m * M) * (((M:ℂ) * (f x - 1)) ^ p - ((M:ℂ) * (f y - 1)) ^ p) := by unfold G; ring
    have q1 : ‖f x ^ (m * M) - f y ^ (m * M)‖ ≤ m * θ ^ (m - 1) * (C * |x - y|) := by
      rw [mul_comm m M, pow_mul, pow_mul]
      refine (pow_lip (r := θ) (by rw [norm_pow]; exact hf.dec x a b) (by rw [norm_pow]; exact hf.dec y c d) m).trans ?_
      refine mul_le_mul_of_nonneg_left ?_ (by positivity)
      refine le_trans ?_ l
      have := pow_lip (n1 x a b) (n1 y c d) M
      rwa [one_pow, mul_one] at this
    have q2 : ‖((M:ℂ) * (f x - 1)) ^ p - ((M:ℂ) * (f y - 1)) ^ p‖ ≤ p * C ^ p * |x - y| := by
      refine (pow_lip (mu x a b) (mu y c d) p).trans ?_
      have : ‖(M:ℂ) * (f x - 1) - M * (f y - 1)‖ ≤ C * |x - y| := by
        rw [show (M:ℂ) * (f x - 1) - M * (f y - 1) = M * (f x - f y) by ring, norm_mul, Complex.norm_natCast]; exact l
      refine (mul_le_mul_of_nonneg_left this (by positivity)).trans (le_of_eq ?_)
      rcases p with _ | p
      · simp
      · rw [Nat.add_sub_cancel, pow_succ]; ring
    rw [e]
    refine (norm_add_le _ _).trans ?_
    rw [norm_mul, norm_mul]
    have r1 := mul_le_mul q1 (p2 x a b) (norm_nonneg _) (by positivity)
    have r2 := mul_le_mul (p1 y c d) q2 (norm_nonneg _) (by positivity)
    refine (add_le_add r1 r2).trans ?_
    have z := abs_nonneg (x - y)
    have m0 := Nat.cast_nonneg (α := ℝ) m
    have pp := Nat.cast_nonneg (α := ℝ) p
    have s1 : m * θ ^ (m - 1) * (C * |x - y|) * C ^ p = m * (θ ^ (m - 1) * C ^ (p + 1) * |x - y|) := by rw [pow_succ]; ring
    have s2 : θ ^ m * (p * C ^ p * |x - y|) ≤ p * (θ ^ (m - 1) * C ^ (p + 1) * |x - y|) := by
      have := mul_le_mul t1 c1 (by positivity) tp
      calc _ = p * (θ ^ m * C ^ p * |x - y|) := by ring
        _ ≤ _ := by gcongr
    have X0 : 0 ≤ θ ^ (m - 1) * C ^ (p + 1) * |x - y| := by positivity
    have s3 : Am C θ m p * |x - y| = (m + 1) * (p + 1) * (θ ^ (m - 1) * C ^ (p + 1) * |x - y|) := by unfold Am; ring
    rw [s1, s3]
    nlinarith [mul_nonneg (mul_nonneg m0 pp) X0]

/-- A family of charges inside the disc. -/
structure Fam (M : ℕ) [NeZero M] (C θ : ℝ) {ι : Type*} [Fintype ι] (c : ι → ZMod M) (s : ι → ℝ) (ω : ZMod M → ℝ → ℂ)
    (w : ι → ℂ) : Prop where
  hs : ∀ j, 0 ≤ s j ∧ s j ≤ 1
  near : ∀ j, Near M C θ (ω (c j))
  hw : ∀ j, w j = ee M (c j).val * ω (c j) (s j)

section
variable {C θ : ℝ} {ι : Type*} [Fintype ι] [DecidableEq ι] {c : ι → ZMod M} {s : ι → ℝ} {ω : ZMod M → ℝ → ℂ} {w : ι → ℂ}

/-- Moments in the cells. -/
noncomputable def Wm (c : ι → ZMod M) (s u : ι → ℝ) (ω : ZMod M → ℝ → ℂ) (m p : ℕ) (i : ZMod M) : ℂ :=
  ∑ j ∈ cell c i, (u j : ℂ) * G M (ω i) m p (s j)

/-- Their Fourier sums. -/
noncomputable def Sm (c : ι → ZMod M) (s u : ι → ℝ) (ω : ZMod M → ℝ → ℂ) (m p k : ℕ) : ℂ :=
  ∑ i, Wm c s u ω m p i * ee M (k * i.val)

omit [DecidableEq ι] in
lemma Am_nonneg (hC : 1 ≤ C) (h0 : 0 ≤ θ) (m p : ℕ) : 0 ≤ Am C θ m p := by
  have : 0 ≤ C := by linarith
  unfold Am; positivity

lemma Sm_sum (hC : 1 ≤ C) (h0 : 0 ≤ θ) (h1 : θ < 1) (hF : Fam M C θ c s ω w) (u : ι → ℝ) (m p : ℕ) :
    ∑ k ∈ range M, ‖Sm c s u ω m p k‖ ^ 2 ≤ 8 * M * Am C θ m p ^ 2 * star c s u := by
  refine (parseval_two _).trans ?_
  have : ∀ i, (Wm c s u ω m p i).re ^ 2 + (Wm c s u ω m p i).im ^ 2 ≤ 4 * Am C θ m p ^ 2 * noise (cell c i) s u := by
    intro i
    by_cases h : ∃ j, c j = i
    · obtain ⟨j, rfl⟩ := h
      obtain ⟨a, b⟩ := G_bd hC h0 h1 (hF.near j) m p
      have := moment (cell c (c j)) s u _ (Am_nonneg hC h0 m p) (fun k _ => hF.hs k) a b
      unfold Wm; linarith [this.1, this.2]
    · have : cell c i = ∅ := by
        rw [eq_empty_iff_forall_notMem]; intro j hj; exact h ⟨j, (mem_cell).1 hj⟩
      simp [Wm, this, noise]
  rw [star_eq, mul_sum, mul_sum]
  refine sum_le_sum fun i _ => ?_
  have := mul_le_mul_of_nonneg_left (this i) (by positivity : (0:ℝ) ≤ 2 * M)
  linarith

/-- Size of the `m`-th block of modes. -/
lemma block_sum' (hC : 1 ≤ C) (h0 : 0 ≤ θ) (h1 : θ < 1) (hF : Fam M C θ c s ω w) (u : ι → ℝ) (m : ℕ) :
    ∑ k ∈ range M, (∑ p ∈ range M, 1 / (p.factorial : ℝ) * ‖Sm c s u ω m p k‖) ^ 2 ≤
      24 * (C ^ 2 * exp (4 * C ^ 2)) * ((m + 1) * θ ^ (m - 1)) ^ 2 * M * star c s u := by
  have N0 : 0 ≤ star c s u := by
    rw [star_eq]; exact sum_nonneg fun i _ => noise_nonneg _ _ _ fun k _ => (hF.hs k).1
  refine (sum_le_sum fun k _ => sq_fact _ M).trans ?_
  rw [← mul_sum, sum_comm]
  have : ∑ p ∈ range M, ∑ k ∈ range M, 1 / (p.factorial : ℝ) * ‖Sm c s u ω m p k‖ ^ 2 ≤
      ∑ p ∈ range M, (1 / (p.factorial : ℝ) * ((p + 1) * C ^ (p + 1)) ^ 2) * (8 * M * ((m + 1) * θ ^ (m - 1)) ^ 2 * star c s u) := by
    refine sum_le_sum fun p _ => ?_
    rw [← mul_sum]
    refine (mul_le_mul_of_nonneg_left (Sm_sum hC h0 h1 hF u m p) (by positivity)).trans (le_of_eq ?_)
    unfold Am; ring
  rw [← sum_mul] at this
  have t := this.trans (mul_le_mul_of_nonneg_right (fact_sum (by linarith : 0 ≤ C) M) (by positivity))
  refine (mul_le_mul_of_nonneg_left t (by norm_num)).trans (le_of_eq ?_)
  ring

/-- Expansion of the power sums. -/
lemma pow_expand (hF : Fam M C θ c s ω w) (u : ι → ℝ) (m : ℕ) {k : ℕ} (hk : k < M) :
    ∑ j, (u j : ℂ) * w j ^ (m * M + k) = ∑ p ∈ range M, ((k.choose p : ℝ) * (1 / (M:ℝ)) ^ p : ℝ) * Sm c s u ω m p k := by
  have hM := NeZero.pos M
  have M0 : (M:ℂ) ≠ 0 := by exact_mod_cast hM.ne'
  have one : ∀ i : ZMod M, ee M i.val ^ (m * M + k) = ee M (k * i.val) := fun i => by
    have p : ee M i.val ^ (m * M + k) = ee M (((m * M + k : ℕ) : ℤ) * i.val) := by
      unfold ee; rw [← Complex.exp_nat_mul]; congr 1; push_cast; ring
    have : ((m * M + k : ℕ) : ℤ) * (i.val : ℤ) = k * i.val + M * (m * i.val) := by push_cast; ring
    rw [p, this, ee_add, (ee_eq_one hM _).2 (Dvd.intro _ rfl), mul_one]
  have bin : ∀ z : ℂ, z ^ k = ∑ p ∈ range M, ((k.choose p : ℝ) * (1 / (M:ℝ)) ^ p : ℝ) * (M * (z - 1)) ^ p := fun z => by
    have e : z ^ k = ∑ p ∈ range (k + 1), ((k.choose p : ℝ) * (1 / (M:ℝ)) ^ p : ℝ) * (M * (z - 1)) ^ p := by
      conv_lhs => rw [show z = (z - 1) + 1 by ring, add_pow]
      refine sum_congr rfl fun p _ => ?_
      rw [one_pow, mul_one, mul_pow]; push_cast; rw [one_div, inv_pow]; field_simp
    rw [e]
    refine sum_subset (range_mono (by omega)) fun p _ hp => ?_
    rw [Nat.choose_eq_zero_of_lt (by simpa using hp)]; simp
  simp only [Sm, Wm]
  rw [← sum_fiberwise univ c]
  simp only [mul_sum, sum_mul]
  rw [sum_comm]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm]
  refine sum_congr rfl fun j hj => ?_
  have hj := (mem_cell).1 hj
  rw [hF.hw j, hj, mul_pow, one, pow_add, bin (ω i (s j)), mul_sum, mul_sum, mul_sum]
  refine sum_congr rfl fun p _ => ?_
  unfold G; ring

/-- **Disc against ring.** -/
theorem disc_ring {C θ : ℝ} (hC : 1 ≤ C) (h0 : 0 ≤ θ) (h1 : θ < 1) : ∃ K : ℝ, 0 ≤ K ∧ ∀ (M : ℕ) [NeZero M] {ι : Type} [Fintype ι]
    [DecidableEq ι] (c : ι → ZMod M) (s : ι → ℝ) (ω : ZMod M → ℝ → ℂ) (w : ι → ℂ), Fam M C θ c s ω w →
    ∀ u : ι → ℝ, ∑ j, u j = 0 → ∀ J : ℕ,
    ∑ k ∈ range J, 1 / ((k + 1 : ℕ) : ℝ) * ‖∑ j, (u j : ℂ) * w j ^ (k + 1)‖ ^ 2 ≤
      ∑ i, ∑ i', (∑ j ∈ cell c i, u j) * (∑ j ∈ cell c i', u j) * ringK M i i' + K * star c s u := by
  have θ2 : ‖θ ^ 2‖ < 1 := by rw [Real.norm_of_nonneg (by positivity)]; exact pow_lt_one₀ h0 h1 two_ne_zero
  have sF : Summable fun m : ℕ => ((((m:ℝ) + 1) + 1) * θ ^ m) ^ 2 := by
    have a := (summable_pow_mul_geometric_of_norm_lt_one 2 θ2).add
      (((summable_pow_mul_geometric_of_norm_lt_one 1 θ2).mul_left 4).add ((summable_geometric_of_norm_lt_one θ2).mul_left 4))
    refine a.congr fun m => ?_
    rw [mul_pow, ← pow_mul, ← pow_mul, mul_comm m 2]; ring
  set F := ∑' m : ℕ, ((((m:ℝ) + 1) + 1) * θ ^ m) ^ 2 with hF'
  have F0 : 0 ≤ F := tsum_nonneg fun _ => sq_nonneg _
  set E := 24 * (C ^ 2 * exp (4 * C ^ 2)) with hE
  have E0 : 0 ≤ E := by positivity
  refine ⟨3 + 2 * E + E * F, by positivity, ?_⟩
  intro M _ ι _ _ c s ω w hF u hu J
  have hM := NeZero.pos M
  have M0 : (0:ℝ) < M := by exact_mod_cast hM
  have N0 : 0 ≤ star c s u := by
    rw [star_eq]; exact sum_nonneg fun i _ => noise_nonneg _ _ _ fun k _ => (hF.hs k).1
  set v : ZMod M → ℝ := fun i => ∑ j ∈ cell c i, u j with hv
  have v0 : ∑ i, v i = 0 := by rw [← hu, sum_cell c]
  have v2 : ∑ i, v i ^ 2 ≤ star c s u := by
    rw [star_eq]
    refine sum_le_sum fun i _ => ?_
    have := sq_add_form_le (cell c i) s u (a := 0) le_rfl
    have := form_nonneg (cell c i) s u (a := 0) fun k _ => (hF.hs k).1
    linarith
  set T : ℕ → ℝ := fun k => 1 / (k:ℝ) * ‖∑ j, (u j : ℂ) * w j ^ k‖ ^ 2 with hT
  have T0 : ∀ k, 0 ≤ T k := fun k => by positivity
  have Tz : T 0 = 0 := by simp [hT]
  set e : ℕ → ℕ → ℝ := fun m k => ∑ p ∈ range M, 1 / (p.factorial : ℝ) * ‖Sm c s u ω m p k‖ with he
  have step1 : ∑ k ∈ range J, T (k + 1) ≤ ∑ k ∈ range ((J + 1) * M), T k := by
    have : ∑ k ∈ range J, T (k + 1) = ∑ k ∈ range (J + 1), T k := by rw [sum_range_succ', Tz, add_zero]
    rw [this]
    exact sum_le_sum_of_subset_of_nonneg (range_mono (Nat.le_mul_of_pos_right _ hM)) fun k _ _ => T0 k
  -- the blocks `m ≥ 1`
  have tail : ∀ m : ℕ, ∑ k ∈ range M, T ((m + 1) * M + k) ≤ E * ((((m:ℝ) + 1) + 1) * θ ^ m) ^ 2 * star c s u := by
    intro m
    have a : ∀ k ∈ range M, T ((m + 1) * M + k) ≤ 1 / M * e (m + 1) k ^ 2 := by
      intro k hk
      have hk := mem_range.1 hk
      have n : ‖∑ j, (u j : ℂ) * w j ^ ((m + 1) * M + k)‖ ≤ e (m + 1) k := by
        rw [pow_expand hF u (m + 1) hk]
        refine (norm_sum_le _ _).trans (sum_le_sum fun p _ => ?_)
        rw [norm_mul, Complex.norm_real, Real.norm_of_nonneg (by positivity)]
        exact mul_le_mul_of_nonneg_right (choose_le k p hM hk.le).1 (norm_nonneg _)
      have g : 1 / (((m + 1) * M + k : ℕ) : ℝ) ≤ 1 / M := by
        refine one_div_le_one_div_of_le M0 ?_
        exact_mod_cast (Nat.le_mul_of_pos_left M (Nat.succ_pos m)).trans (Nat.le_add_right _ _)
      exact mul_le_mul g (pow_le_pow_left₀ (norm_nonneg _) n 2) (by positivity) (by positivity)
    refine (sum_le_sum a).trans ?_
    rw [← mul_sum]
    refine (mul_le_mul_of_nonneg_left (block_sum' hC h0 h1 hF u (m + 1)) (by positivity)).trans (le_of_eq ?_)
    rw [Nat.add_sub_cancel, hE]; push_cast; field_simp
  -- the block `m = 0`
  have head : ∑ k ∈ range M, T (0 * M + k) ≤ ∑ i, ∑ i', v i * v i' * ringK M i i' + (3 + 2 * E) * star c s u := by
    have a : ∀ k ∈ Ico 1 M, T k ≤ 1 / (k:ℝ) * U2 M v k + 1 / M * (U2 M v k + 2 * e 0 k ^ 2) := by
      intro k hk
      have hk := mem_Ico.1 hk
      have k0 : (0:ℝ) < k := by exact_mod_cast hk.1
      have kM : (k:ℝ) / M ≤ 1 := by rw [div_le_one M0]; exact_mod_cast hk.2.le
      have e0 : 0 ≤ e 0 k := sum_nonneg fun p _ => by positivity
      have S0 : Sm c s u ω 0 0 k = ∑ i, (v i : ℂ) * ee M (k * i.val) := by
        unfold Sm
        refine sum_congr rfl fun i _ => ?_
        simp [Wm, G, hv]
      have n : ‖∑ j, (u j : ℂ) * w j ^ k‖ ≤ √(U2 M v k) + k / M * e 0 k := by
        have ex := pow_expand hF u 0 hk.2
        rw [zero_mul, zero_add] at ex
        rw [ex, range_eq_Ico, sum_eq_sum_Ico_succ_bot hM]
        refine (norm_add_le _ _).trans (add_le_add ?_ ?_)
        · rw [S0]; simp [U2]
        · refine (norm_sum_le _ _).trans ?_
          have : ∑ p ∈ Ico (0 + 1) M, ‖(((k.choose p : ℝ) * (1 / (M:ℝ)) ^ p : ℝ) : ℂ) * Sm c s u ω 0 p k‖ ≤
              ∑ p ∈ Ico (0 + 1) M, k / M * (1 / (p.factorial : ℝ) * ‖Sm c s u ω 0 p k‖) := by
            refine sum_le_sum fun p hp => ?_
            rw [norm_mul, Complex.norm_real, Real.norm_of_nonneg (by positivity), ← mul_assoc]
            exact mul_le_mul_of_nonneg_right ((choose_le k p hM hk.2.le).2 (mem_Ico.1 hp).1) (norm_nonneg _)
          refine this.trans ?_
          rw [← mul_sum]
          refine mul_le_mul_of_nonneg_left ?_ (by positivity)
          rw [he, range_eq_Ico]
          exact sum_le_sum_of_subset_of_nonneg (Ico_subset_Ico_left (by omega)) fun p _ _ => by positivity
      have U0 := U2_nonneg M v k
      have sq := Real.sq_sqrt U0
      set r := √(U2 M v k)
      have r0 : 0 ≤ r := Real.sqrt_nonneg _
      have n2 := pow_le_pow_left₀ (norm_nonneg _) n 2
      have x : (r + k / M * e 0 k) ^ 2 ≤ U2 M v k + k / M * (U2 M v k + 2 * e 0 k ^ 2) := by
        have p0 : (0:ℝ) ≤ k / M := by positivity
        have h2 : (k / M * e 0 k) ^ 2 ≤ k / M * e 0 k ^ 2 := by
          rw [mul_pow]; refine mul_le_mul_of_nonneg_right ?_ (sq_nonneg _); nlinarith
        have h3 : 2 * r * e 0 k ≤ r ^ 2 + e 0 k ^ 2 := by nlinarith [sq_nonneg (r - e 0 k)]
        have := mul_le_mul_of_nonneg_left h3 p0
        rw [sq] at this
        nlinarith
      refine (mul_le_mul_of_nonneg_left (n2.trans x) (by positivity : (0:ℝ) ≤ 1 / k)).trans (le_of_eq ?_)
      field_simp
    have b : ∑ k ∈ range M, T (0 * M + k) ≤ ∑ k ∈ Ico 1 M, 1 / (k:ℝ) * U2 M v k + ∑ k ∈ range M, 1 / M * (U2 M v k + 2 * e 0 k ^ 2) := by
      simp only [zero_mul, zero_add]
      rw [range_eq_Ico, sum_eq_sum_Ico_succ_bot hM, Tz, zero_add, zero_add]
      refine (sum_le_sum a).trans ?_
      rw [sum_add_distrib]
      refine add_le_add_right ?_ _
      exact sum_le_sum_of_subset_of_nonneg (Ico_subset_Ico_left (by omega)) fun k _ _ => by
        have := U2_nonneg M v k; positivity
    refine b.trans ?_
    have c1 := Lat.low_sum v v0
    have c2 := block_sum' hC h0 h1 hF u 0
    have c3 : ∑ k ∈ range M, 1 / (M:ℝ) * (U2 M v k + 2 * e 0 k ^ 2) ≤ star c s u + 2 * E * star c s u := by
      rw [← mul_sum, sum_add_distrib, Lat.U2_parseval, ← mul_sum]
      have : 1 / (M:ℝ) * (2 * ∑ k ∈ range M, e 0 k ^ 2) ≤ 2 * E * star c s u := by
        refine (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left c2 zero_le_two) (by positivity)).trans (le_of_eq ?_)
        rw [hE]; simp; field_simp
      have e1 : 1 / (M:ℝ) * (M * ∑ i, v i ^ 2) = ∑ i, v i ^ 2 := by field_simp
      rw [mul_add, e1]; linarith
    linarith
  refine step1.trans ?_
  rw [Lat.sum_blocks, sum_range_succ']
  have t : ∑ m ∈ range J, ∑ k ∈ range M, T ((m + 1) * M + k) ≤ E * F * star c s u := by
    refine (sum_le_sum fun m _ => tail m).trans ?_
    rw [← sum_mul, ← mul_sum]
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (sF.sum_le_tsum _ fun _ _ => sq_nonneg _) E0) N0
  refine (add_le_add t head).trans (le_of_eq ?_)
  ring

end

end Schmid.Disc
