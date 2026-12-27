import Schmid.MonotoneLimit

/-!
# Different modes are uncorrelated in the interacting model

`expD_diag` : by invariance under time translations, for `d` vanishing on the zero mode,
`⟨(∑_p d_p ξ_p)²⟩_K = ∑_{k ≤ K} (d(k,0)² + d(k,1)²)/2 · ⟨ξ(k,0)² + ξ(k,1)²⟩_K` (unnormalised).
This turns the finite `P_K(w_k)` into the variance of any test.
-/

namespace Schmid.Lat

open MeasureTheory ProbabilityTheory Finset Real Junction Filter Topology

variable {α g M κ L : ℝ}

/-- Rotation of the pair `k` by the angle `x`. -/
noncomputable def rot2 (x : ℝ) (b b' : Bool) : ℝ :=
  if b = b' then cos x else if b then -sin x else sin x

/-- Coefficients of the translated variables. -/
noncomputable def rotc (L s : ℝ) (p p' : ℕ × Bool) : ℝ :=
  if p.1 = p'.1 then rot2 (freq L p.1 * s) p.2 p'.2 else 0

lemma sum_rotc (K : ℕ) (s : ℝ) {p : ℕ × Bool} (hp : p ∈ modes K) (x : ℕ × Bool → ℝ) :
    ∑ p' ∈ modes K, rotc L s p p' * x p' = rot2 (freq L p.1 * s) p.2 false * x (p.1, false) +
      rot2 (freq L p.1 * s) p.2 true * x (p.1, true) := by
  have hk : p.1 ∈ range (K + 1) := (mem_product.1 hp).1
  rw [sum_modes, sum_eq_single p.1]
  · simp [rotc]
  · intro k _ hne
    simp [rotc, hne.symm]
  · exact fun h => absurd hk h

lemma rotc_cov (K : ℕ) (s : ℝ) {p q : ℕ × Bool} (hp : p ∈ modes K) :
    ∑ p' ∈ modes K, rotc L s p p' * rotc L s q p' = if p = q then 1 else 0 := by
  rw [sum_rotc K s hp fun p' => rotc L s q p']
  obtain ⟨k, b⟩ := p
  obtain ⟨l, c⟩ := q
  by_cases h : k = l
  · subst h
    have e := sin_sq_add_cos_sq (freq L k * s)
    cases b <;> cases c <;> simp [rotc, rot2] <;> nlinarith
  · have h' : ¬ l = k := fun e => h e.symm
    simp [rotc, h, h']

lemma trig_shift (K : ℕ) (t s : ℝ) (x : ℕ × Bool → ℝ) :
    ∑ p ∈ modes K, cC α M κ L K t p * ∑ p' ∈ modes K, rotc L s p p' * x p' =
      ∑ p ∈ modes K, cC α M κ L K (t + s) p * x p := by
  rw [sum_congr rfl fun p hp => by rw [sum_rotc K s hp x], sum_modes, sum_modes]
  refine sum_congr rfl fun k hk => ?_
  by_cases hkK : k ≤ K
  · simp only [cC, trig, rot2, hkK, Bool.false_eq_true, ite_false, ite_true, reduceCtorEq]
    rw [mul_add (freq L k) t s, cos_add, sin_add]; ring
  · simp only [cC, hkK, ite_false, zero_mul]

lemma cC_per (hL : 0 < L) (K : ℕ) (t : ℝ) (p : ℕ × Bool) :
    cC α M κ L K (t + L) p = cC α M κ L K t p := by
  have e : freq L p.1 * (t + L) = freq L p.1 * t + (p.1 : ℕ) * (2 * π) := by
    unfold freq; field_simp
  unfold cC trig
  rw [e, cos_add_nat_mul_two_pi, sin_add_nat_mul_two_pi]

lemma cosInt_shift (hL : 0 < L) (K : ℕ) (s θ : ℝ) (x : ℕ × Bool → ℝ) :
    ∫ t in (0:ℝ)..L, cos (θ + ∑ p ∈ modes K, cC α M κ L K t p * ∑ p' ∈ modes K, rotc L s p p' * x p') =
      ∫ t in (0:ℝ)..L, cos (θ + ∑ p ∈ modes K, cC α M κ L K t p * x p) := by
  simp only [trig_shift]
  have per : Function.Periodic (fun t => cos (θ + ∑ p ∈ modes K, cC α M κ L K t p * x p)) L := fun t => by
    simp only [cC_per hL]
  rw [intervalIntegral.integral_comp_add_right
    (fun t => cos (θ + ∑ p ∈ modes K, cC α M κ L K t p * x p)) s, zero_add, add_comm L s]
  have := per.intervalIntegral_add_eq s 0
  rwa [zero_add] at this

/-- The integrand as a function of the finite vector of variables. -/
noncomputable def shF (α g M κ L : ℝ) (K : ℕ) (θ : ℝ) (d : ℕ × Bool → ℝ) (x : modes K → ℝ) : ℝ :=
  (∑ p : modes K, d p * x p) ^ 2 *
    exp (g * cosInt L (univ : Finset (modes K)) (fun t p => cC α M κ L K t p) (fun p u => u p) θ x)

lemma shF_meas (h : JP α g M κ L) (K : ℕ) (θ : ℝ) (d : ℕ × Bool → ℝ) :
    Measurable (shF α g M κ L K θ d) := by
  have h1 := cosInt_meas (S := (univ : Finset (modes K))) (c := fun t p => cC α M κ L K t p)
    (ξ := fun p (u : modes K → ℝ) => u p) h.hL (fun p => cC_meas K p) (fun p => measurable_pi_apply p)
  have h2 := Measurable.of_uncurry_left (f := cosInt L (univ : Finset (modes K))
    (fun t p => cC α M κ L K t p) (fun p (u : modes K → ℝ) => u p)) h1 (x := θ)
  have h3 : Measurable fun x : modes K → ℝ => (∑ p : modes K, d p * x p) ^ 2 := by fun_prop
  exact h3.mul (h2.const_mul g).exp

lemma shF_eq (K : ℕ) (θ : ℝ) (d y : ℕ × Bool → ℝ) :
    shF α g M κ L K θ d (fun p => y p) = (∑ p ∈ modes K, d p * y p) ^ 2 *
      exp (g * ∫ t in (0:ℝ)..L, cos (θ + ∑ p ∈ modes K, cC α M κ L K t p * y p)) := by
  unfold shF cosInt
  rw [Finset.sum_coe_sort (modes K) fun p => d p * y p]
  congr 3
  refine intervalIntegral.integral_congr fun t _ => ?_
  beta_reduce
  rw [Finset.sum_coe_sort (modes K) fun p => cC α M κ L K t p * y p]

/-- Second moments do not change under translations. -/
lemma expT_shift (h : JP α g M κ L) (K : ℕ) (s θ : ℝ) (d : ℕ × Bool → ℝ) :
    expT g L (modes K) (cC α M κ L K) x0 P0 (fun ω => (∑ p ∈ modes K, d p * x0 p ω) ^ 2) θ =
      expT g L (modes K) (cC α M κ L K) x0 P0
        (fun ω => (∑ p ∈ modes K, d p * ∑ p' ∈ modes K, rotc L s p p' * x0 p' ω) ^ 2) θ := by
  classical
  obtain ⟨F, hF⟩ : ∃ F, F = shF α g M κ L K θ d := ⟨_, rfl⟩
  have Fm : Measurable F := hF ▸ shF_meas h K θ d
  have key : ∀ y : ℕ × Bool → ℝ, F (fun p => y p) = (∑ p ∈ modes K, d p * y p) ^ 2 *
      exp (g * ∫ t in (0:ℝ)..L, cos (θ + ∑ p ∈ modes K, cC α M κ L K t p * y p)) := fun y => by
    rw [hF, shF_eq]
  have g1 := (x0_iid.cgauss (ι := modes K) (modes K) fun p p' => if (p : ℕ × Bool) = p' then 1 else 0)
  have g2 := (x0_iid.cgauss (ι := modes K) (modes K) fun p p' => rotc L s p p')
  have cv : (fun p q : modes K => ∑ p' ∈ modes K, rotc L s p p' * rotc L s q p') =
      fun p q : modes K => ∑ p' ∈ modes K, (if (p : ℕ × Bool) = p' then (1:ℝ) else 0) *
        if (q : ℕ × Bool) = p' then 1 else 0 := by
    funext p q
    rw [rotc_cov K s p.2]
    simp only [ite_mul, one_mul, zero_mul]
    rw [sum_ite_eq, ite_eq_left p.2]
    simp only [eq_comm]
  rw [cv] at g2
  have e := g1.integral_eq g2 Fm
  have k1 : ∀ ω, F (fun p : modes K => ∑ p' ∈ modes K, (if (p : ℕ × Bool) = p' then (1:ℝ) else 0) * x0 p' ω) =
      (∑ p ∈ modes K, d p * x0 p ω) ^ 2 * exp (g * cosInt L (modes K) (cC α M κ L K) x0 θ ω) := fun ω => by
    have : (fun p : modes K => ∑ p' ∈ modes K, (if (p : ℕ × Bool) = p' then (1:ℝ) else 0) * x0 p' ω) =
        fun p : modes K => x0 p ω := by
      funext p; simp only [ite_mul, one_mul, zero_mul]; rw [sum_ite_eq, ite_eq_left p.2]
    rw [this, key fun p => x0 p ω]; rfl
  have k2 : ∀ ω, F (fun p : modes K => ∑ p' ∈ modes K, rotc L s p p' * x0 p' ω) =
      (∑ p ∈ modes K, d p * ∑ p' ∈ modes K, rotc L s p p' * x0 p' ω) ^ 2 *
        exp (g * cosInt L (modes K) (cC α M κ L K) x0 θ ω) := fun ω => by
    rw [key fun p => ∑ p' ∈ modes K, rotc L s p p' * x0 p' ω, cosInt_shift h.hL K s θ fun p => x0 p ω]; rfl
  simp only [k1, k2] at e
  exact e

/-- Parseval on the lattice. -/
lemma sq_orth (n : ℕ) [NeZero n] (U W : ℕ → ℝ) (hU : U 0 = 0) (hW : W 0 = 0) :
    ∑ a : ZMod (2 * n), (∑ k ∈ range n, (cs (k : ZMod (2 * n)) a * U k + sn (k : ZMod (2 * n)) a * W k)) ^ 2 =
      n * ∑ k ∈ range n, (U k ^ 2 + W k ^ 2) := by
  have e : ∀ a : ZMod (2 * n), (∑ k ∈ range n, (cs (k : ZMod (2 * n)) a * U k + sn (k : ZMod (2 * n)) a * W k)) ^ 2 =
      ∑ k ∈ range n, ∑ l ∈ range n, (U k * U l * (cs (l : ZMod (2 * n)) a * cs (k : ZMod (2 * n)) a) +
        W k * W l * (sn (l : ZMod (2 * n)) a * sn (k : ZMod (2 * n)) a) +
        U k * W l * (sn (l : ZMod (2 * n)) a * cs (k : ZMod (2 * n)) a) +
        W k * U l * (cs (l : ZMod (2 * n)) a * sn (k : ZMod (2 * n)) a)) := fun a => by
    rw [sq, sum_mul_sum]
    exact sum_congr rfl fun k _ => sum_congr rfl fun l _ => by ring
  simp only [e]
  rw [sum_comm, mul_sum]
  refine sum_congr rfl fun k hk => ?_
  rw [sum_comm]
  rcases Nat.eq_zero_or_pos k with rfl | k0
  · simp only [hU, hW]; simp
  have hkn := mem_range.1 hk
  rw [sum_eq_single k]
  · obtain ⟨a1, a2, a3, a4⟩ := orth (n := n) k0 hkn hkn.le
    rw [ite_eq_left rfl] at a1 a2
    simp only [sum_add_distrib, ← mul_sum]
    rw [a1, a2, a3, a4]; ring
  · intro l hl hne
    obtain ⟨a1, a2, a3, a4⟩ := orth (n := n) k0 hkn (mem_range.1 hl).le
    rw [ite_eq_right hne] at a1 a2
    simp only [sum_add_distrib, ← mul_sum]
    rw [a1, a2, a3, a4]; ring
  · exact fun hh => absurd hk hh

lemma lin_memLp (S : Finset (ℕ × Bool)) (d : ℕ × Bool → ℝ) :
    MemLp (fun ω => (∑ p ∈ S, d p * x0 p ω) ^ 2) 2 P0 := by
  have h4 : MemLp (fun ω => ∑ p ∈ S, d p * x0 p ω) 4 P0 :=
    memLp_finsetSum _ fun p _ => (x0_iid.memLp p (p := 4) (by norm_num)).const_mul _
  have : ENNReal.HolderTriple 4 4 2 := ⟨by
    rw [← two_mul, show (4 : ENNReal) = 2 * 2 by norm_num,
      ENNReal.mul_inv (Or.inl (by norm_num)) (Or.inl (by norm_num)), ← mul_assoc,
      ENNReal.mul_inv_cancel (by norm_num) (by norm_num), one_mul]⟩
  have := h4.mul (r := 2) h4
  refine this.ae_eq (Eventually.of_forall fun ω => ?_)
  simp [sq]

theorem expT_diag (h : JP α g M κ L) (K : ℕ) (θ : ℝ) {d : ℕ × Bool → ℝ} (hd : ∀ b, d (0, b) = 0) :
    expT g L (modes K) (cC α M κ L K) x0 P0 (fun ω => (∑ p ∈ modes K, d p * x0 p ω) ^ 2) θ =
      ∑ k ∈ range (K + 1), (d (k, false) ^ 2 + d (k, true) ^ 2) / 2 *
        expT g L (modes K) (cC α M κ L K) x0 P0 (rho k) θ := by
  let n := K + 1
  have wi : ∀ {ρ : (ℕ → Bool → ℝ) → ℝ}, Integrable ρ P0 → Integrable (fun ω => ρ ω *
      exp (g * cosInt L (modes K) (cC α M κ L K) x0 θ ω)) P0 := fun hρ =>
    weighted_integrable x0_iid h.hL h.hg (cC_meas K) hρ θ
  let sa : ZMod (2 * n) → ℝ := fun a => L * a.val / (2 * n : ℕ)
  -- the translated test
  have ro : ∀ (a : ZMod (2 * n)) ω, ∑ p ∈ modes K, d p * ∑ p' ∈ modes K, rotc L (sa a) p p' * x0 p' ω =
      ∑ k ∈ range n, (cs (k : ZMod (2 * n)) a * (d (k, false) * x0 (k, false) ω + d (k, true) * x0 (k, true) ω) +
        sn (k : ZMod (2 * n)) a * (d (k, false) * x0 (k, true) ω - d (k, true) * x0 (k, false) ω)) := by
    intro a ω
    rw [sum_congr rfl fun p hp => by rw [sum_rotc K (sa a) hp fun p' => x0 p' ω], sum_modes]
    refine sum_congr rfl fun k _ => ?_
    have a1 := cs_int (N := 2 * n) k a.val
    have a2 := sn_int (N := 2 * n) k a.val
    have hL := h.hL.ne'
    have hn : ((2 * n : ℕ) : ℝ) ≠ 0 := by positivity
    have ang : freq L k * sa a = 2 * π * k * a.val / (2 * n : ℕ) := by
      simp only [freq, sa]; field_simp
    simp only [Int.cast_natCast, ZMod.natCast_zmod_val] at a1 a2
    rw [← ang] at a1 a2
    simp only [rot2, Bool.false_eq_true, ite_false, ite_true, reduceCtorEq]
    rw [a1, a2]; ring
  have i1 : ∀ a : ZMod (2 * n), Integrable (fun ω => (∑ p ∈ modes K, d p *
      ∑ p' ∈ modes K, rotc L (sa a) p p' * x0 p' ω) ^ 2) P0 := by
    intro a
    have e : ∀ ω, ∑ p ∈ modes K, d p * ∑ p' ∈ modes K, rotc L (sa a) p p' * x0 p' ω =
        ∑ p' ∈ modes K, (∑ p ∈ modes K, d p * rotc L (sa a) p p') * x0 p' ω := fun ω => by
      simp only [mul_sum, sum_mul]; rw [sum_comm]; simp only [mul_assoc]
    simp only [e]
    exact (lin_memLp (modes K) _).integrable (by norm_num)
  have tot : (2 * n : ℝ) * expT g L (modes K) (cC α M κ L K) x0 P0
      (fun ω => (∑ p ∈ modes K, d p * x0 p ω) ^ 2) θ =
      n * ∑ k ∈ range n, (d (k, false) ^ 2 + d (k, true) ^ 2) *
        expT g L (modes K) (cC α M κ L K) x0 P0 (rho k) θ := by
    have c : (2 * n : ℝ) * expT g L (modes K) (cC α M κ L K) x0 P0
        (fun ω => (∑ p ∈ modes K, d p * x0 p ω) ^ 2) θ = ∑ a : ZMod (2 * n),
        expT g L (modes K) (cC α M κ L K) x0 P0 (fun ω => (∑ p ∈ modes K, d p *
          ∑ p' ∈ modes K, rotc L (sa a) p p' * x0 p' ω) ^ 2) θ := by
      rw [← sum_congr rfl fun a _ => expT_shift h K (sa a) θ d]
      simp [ZMod.card]
    rw [c]
    unfold expT
    rw [← integral_finsetSum _ fun a _ => wi (i1 a)]
    simp only [← integral_const_mul]
    rw [← integral_finsetSum _ fun k _ => (wi ((rho_memLp k).integrable (by norm_num))).const_mul _,
      ← integral_const_mul]
    refine integral_congr_ae (Eventually.of_forall fun ω => ?_)
    beta_reduce
    simp only [ro]
    rw [← sum_mul, sq_orth n _ _ (by simp [hd]) (by simp [hd]), mul_assoc, sum_mul]
    congr 1
    refine sum_congr rfl fun k _ => ?_
    unfold rho; ring
  have hn : (0:ℝ) < n := by positivity
  have := mul_left_cancel₀ hn.ne' (show (n:ℝ) * (2 * expT g L (modes K) (cC α M κ L K) x0 P0
      (fun ω => (∑ p ∈ modes K, d p * x0 p ω) ^ 2) θ) = _ by rw [← tot]; ring)
  rw [← sum_congr rfl fun k _ => show (1/2 : ℝ) * ((d (k, false) ^ 2 + d (k, true) ^ 2) *
    expT g L (modes K) (cC α M κ L K) x0 P0 (rho k) θ) = _ by ring, ← mul_sum]
  linarith

/-- **Modes are uncorrelated.** -/
theorem expD_diag (h : JP α g M κ L) (K : ℕ) {d : ℕ × Bool → ℝ} (hd : ∀ b, d (0, b) = 0) :
    expD α g M κ L x0 P0 K (fun ω => (∑ p ∈ modes K, d p * x0 p ω) ^ 2) =
      ∑ k ∈ range (K + 1), (d (k, false) ^ 2 + d (k, true) ^ 2) / 2 * expD α g M κ L x0 P0 K (rho k) := by
  have io : ∀ k, IntegrableOn (expT g L (modes K) (cC α M κ L K) x0 P0 (rho k)) (Set.Icc 0 (2 * π)) := fun k =>
    Integrable.of_bound (expT_meas x0_iid h.hL (cC_meas K) (rho_meas k)).aestronglyMeasurable _
      (Eventually.of_forall (expT_abs x0_iid h.hL h.hg (cC_meas K) (rho_nonneg k)
        ((rho_memLp k).integrable (by norm_num))))
  unfold expD mean
  rw [show expT g L (modes K) (cC α M κ L K) x0 P0 (fun ω => (∑ p ∈ modes K, d p * x0 p ω) ^ 2) = _ from
    funext fun θ => expT_diag h K θ hd, integral_finsetSum _ fun k _ => (io k).const_mul _, mul_sum]
  refine sum_congr rfl fun k _ => ?_
  rw [integral_const_mul]; ring

end Schmid.Lat
