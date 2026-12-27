import Schmid.Chain
import Schmid.ScaleInterface

/-!
# Corollary 4.3 with (4.1): long chains against a fixed small ring
-/

namespace Schmid.Scale

open Finset Schmid.Kernel

lemma villain_toep {S : Type*} {a : ℝ} (ha : 0 < a) : ∀ _x : S, PSD fun m m' : ℤ => villain a (m - m') :=
  fun _ => villain_toeplitz a ha.le

section ring
variable {N : ℕ} [NeZero N] {d : ℝ} (hd : 0 ≤ d) {K : ℝ → ℝ → ℝ} {aK : ℤ × ℤ → ℂ} (hK : IsSmooth K aK)
  (hk : kNorm aK ≤ 1 / 48) {a : ℝ} (ha : 0 < a)
include hd hK hk ha

lemma ringAvg_le_one (v : ZMod N → ℝ) : ringAvg N d K a v ≤ 1 :=
  avg_le_one (ringB_symm N d K) (fun u hu => ringB_nonneg N hd K aK hK hk u hu) _
    (fun _ m => (villain_pos a m).le) (fun _ => villain_pos a 0) (fun _ => villain_even a)
    (fun _ => villain_summable ha) (villain_toep ha) v

lemma ringAvg_nonneg (v : ZMod N → ℝ) : 0 ≤ ringAvg N d K a v :=
  avg_nonneg (fun u hu => ringB_nonneg N hd K aK hK hk u hu) _
    (fun _ m => (villain_pos a m).le) (fun _ => villain_summable ha) v

/-- **(5.1)** on the ring. -/
lemma ringAvg_lip {v v' : ZMod N → ℝ} (h : ∑ i, v i = ∑ i, v' i) :
    (ringAvg N d K a v - ringAvg N d K a v') ^ 2 ≤ ringB N d K (v - v') (v - v') :=
  avg_lip (ringB_symm N d K) (fun u hu => ringB_nonneg N hd K aK hK hk u hu) _
    (fun _ m => (villain_pos a m).le) (fun _ => villain_pos a 0) (fun _ => villain_even a)
    (fun _ => villain_summable ha) (villain_toep ha)
    (mem_neut.2 (by simp only [Pi.sub_apply, Finset.sum_sub_distrib, h, sub_self]))

lemma ringVar_nonneg {v : ZMod N → ℝ} (h : ∑ i, v i = 0) : 0 ≤ ringVar N d K a v :=
  var_nonneg (ringB_symm N d K) (fun u hu => ringB_nonneg N hd K aK hK hk u hu) _
    (fun _ m => (villain_pos a m).le) (fun _ => villain_pos a 0) (fun _ => villain_even a)
    (fun _ => villain_summable ha) (villain_toep ha) (mem_neut.2 h)

lemma ringVar_le {v : ZMod N → ℝ} (h : ∑ i, v i = 0) : ringVar N d K a v ≤ ringB N d K v v :=
  var_le (ringB_symm N d K) (fun u hu => ringB_nonneg N hd K aK hK hk u hu) _
    (fun _ m => (villain_pos a m).le) (fun _ => villain_even a) (fun _ => villain_summable ha)
    (gas_pos (fun u hu => ringB_nonneg N hd K aK hK hk u hu) _ (fun _ m => (villain_pos a m).le)
      (fun _ => villain_pos a 0) (summable_prod_sites (fun _ m => (villain_pos a m).le) fun _ => villain_summable ha))
    (mem_neut.2 h)

lemma ringVar_young {v v' : ZMod N → ℝ} (h : ∑ i, v i = 0) (h' : ∑ i, v' i = 0) {η : ℝ} (hη : 0 < η) :
    ringVar N d K a v ≤ (1 + η) * ringVar N d K a v' + (1 + η⁻¹) * ringB N d K (v - v') (v - v') :=
  var_young (ringB_symm N d K) (fun u hu => ringB_nonneg N hd K aK hK hk u hu) _
    (fun _ m => (villain_pos a m).le) (fun _ => villain_pos a 0) (fun _ => villain_even a)
    (fun _ => villain_summable ha) (villain_toep ha) (mem_neut.2 h) (mem_neut.2 h') hη
end ring

/-- The number of levels which fits a chain of `P` points. -/
lemma exists_level (c N : ℕ) [NeZero c] [NeZero N] {C₂ : ℝ} (hC : 0 < C₂) (n₀ P : ℕ)
    (hP : C₂ * (lev c N n₀ : ℕ) ≤ P) : ∃ n, n₀ ≤ n ∧ C₂ * (lev c N n : ℕ) ≤ P ∧ (P:ℝ) < C₂ * (lev c N (n + 1) : ℕ) := by
  classical
  have grow : ∀ n, n ≤ lev c N n := by
    intro n
    induction n with
    | zero => exact Nat.zero_le _
    | succ n ih => 
      have h1 := NeZero.pos c
      have h2 := NeZero.pos (lev c N n)
      unfold lev; nlinarith
  have ex : ∃ m, (P:ℝ) < C₂ * (lev c N (n₀ + m + 1) : ℕ) := by
    obtain ⟨m, hm⟩ := exists_nat_gt ((P:ℝ) / C₂)
    refine ⟨m, ?_⟩
    rw [div_lt_iff₀ hC] at hm
    have : (m:ℝ) ≤ (lev c N (n₀ + m + 1) : ℕ) := by exact_mod_cast (show m ≤ n₀ + m + 1 by omega).trans (grow _)
    nlinarith
  refine ⟨n₀ + Nat.find ex, by omega, ?_, Nat.find_spec ex⟩
  rcases Nat.eq_zero_or_pos (Nat.find ex) with h | h
  · rw [h]; exact hP
  · have := Nat.find_min ex (m := Nat.find ex - 1) (by omega)
    rw [show n₀ + (Nat.find ex - 1) + 1 = n₀ + Nat.find ex by omega] at this
    exact not_lt.1 this

lemma combine_avg {A σ y y' δ : ℝ} (A0 : 0 < A) (A1 : A ≤ 1) (h0 : 0 ≤ σ) (h1 : σ ≤ δ / 6) (y0 : 0 ≤ y)
    (y1 : y ≤ 1) (h : y' - δ / 2 ≤ y) (hδ : 0 < δ) : A * y' - δ ≤ A * Real.exp (-σ) * y := by
  have x1 := Real.add_one_le_exp (-σ)
  have z1 : y' - δ / 2 - δ / 6 ≤ Real.exp (-σ) * y := by
    have := mul_le_mul_of_nonneg_right x1 y0
    have := mul_le_of_le_one_right h0 y1
    linarith
  have z2 := mul_le_mul_of_nonneg_left z1 A0.le
  rw [← mul_assoc] at z2
  have := mul_le_mul_of_nonneg_right A1 hδ.le
  linarith

set_option maxHeartbeats 1000000 in
/-- **Long chains against `Ring(N)`**: Corollary 4.3, the bound on the cost, and (4.1). The point `k`
sits at `X k`; its self-energy is `log P` up to `s₀`; `δ` is arbitrary and `P₀` is uniform in `K`, `X`, `F`. -/
theorem chain_limit (d : ℝ) (hd : 0 < d) (hd1 : d < 1) : ∃ a₀ C : ℝ, 0 < a₀ ∧ 0 ≤ C ∧
    ∀ c₂ C₂ s₀ a' : ℝ, 0 < c₂ → 0 < C₂ → 0 < a' → ∀ (N : ℕ) [NeZero N], 4 ≤ N → ∀ W δ : ℝ, 0 < δ →
    ∃ P₀ : ℕ, ∀ (P : ℕ) [NeZero P], P₀ ≤ P →
    ∀ (K : ℝ → ℝ → ℝ) (aK : ℤ × ℤ → ℂ), IsSmooth K aK → kNorm aK ≤ 1 / 48 →
    ∀ (F : ℝ → ℝ) (v₀ : ℝ), IsTest F W v₀ → ∀ X, IsChain P c₂ C₂ X →
    ∀ E : ZMod P → ℝ, (∀ k, |E k - Real.log P| ≤ s₀) →
    ∀ BS : (ZMod P → ℝ) →ₗ[ℝ] (ZMod P → ℝ) →ₗ[ℝ] ℝ, (∀ u w, BS u w = BS w u) →
      (∀ u ∈ neut (ZMod P), 0 ≤ BS u u ∧ BS u u = 2 * d * ∑ k, ∑ l, u k * u l *
        ((if k = l then E k else -Real.log |Real.sin (Real.pi * (X (k.val : ℤ) - X (l.val : ℤ)))|)
          + K (X (k.val : ℤ)) (X (l.val : ℤ)))) →
      ∀ a, a₀ ≤ a →
        Real.exp (-(C * W ^ 2 / N)) * ringAvg N d K a (mass N F) - δ ≤
          avg (neut _) BS (push id) (fun _ => villain a') (chainTest P F X) ∧
        (v₀ = 0 → var (neut _) BS (push id) (fun _ => villain a') (chainTest P F X) ≤
          ringVar N d K a (mass N F) + C * W ^ 2 / N + δ) := by
  obtain ⟨c, hcn, a₀, Kb, ha₀, hKb, H⟩ := cor_4_3 d hd hd1
  refine ⟨a₀, 18 * d * Kb, ha₀, by positivity, fun c₂ C₂ s₀ a' hc₂ hC₂ ha' N _ hN W δ hδ => ?_⟩
  have c1 : (1:ℝ) ≤ c := by exact_mod_cast NeZero.pos c
  have b0 : (0:ℝ) < 4 * c * C₂ := by positivity
  obtain ⟨n₀, κ, hκ0, H⟩ := H (c₂ / (4 * c * C₂)) (s₀ + |Real.log C₂| + |Real.log (4 * c * C₂)| + Real.log Real.pi) a'
    (div_pos hc₂ b0) ha'
  obtain ⟨R, hR, RB⟩ := ringB_le N
  obtain ⟨V, hV⟩ : ∃ V, V = d * R * W ^ 2 := ⟨_, rfl⟩
  have V0 : 0 ≤ V := by rw [hV]; positivity
  obtain ⟨η, hη⟩ : ∃ η, η = δ / (3 * (V + 1)) := ⟨_, rfl⟩
  have η0 : 0 < η := by rw [hη]; positivity
  have ηV : η * V ≤ δ / 3 := by
    rw [hη, div_mul_eq_mul_div, div_le_iff₀ (by positivity)]; nlinarith
  obtain ⟨D, hD⟩ : ∃ D, D = d * R * (2 * W * C₂) ^ 2 := ⟨_, rfl⟩
  have D0 : 0 ≤ D := by rw [hD]; positivity
  obtain ⟨σ, hσ⟩ : ∃ σ, σ = κ * (W * C₂) ^ 2 := ⟨_, rfl⟩
  have σ0 : 0 ≤ σ := by rw [hσ]; positivity
  have η1 : 0 < η⁻¹ := inv_pos.2 η0
  obtain ⟨P₀, hP₀⟩ := exists_nat_ge (1 + C₂ * (lev c N n₀ : ℕ) + σ * (6 / δ) + D * (4 / δ ^ 2) + (1 + η⁻¹) * D * (3 / δ))
  refine ⟨P₀, fun P _ hP K aK hK hk F v₀ hF X hX E hE BS sBS hBS a ha => ?_⟩
  have hPP : (1 + C₂ * (lev c N n₀ : ℕ) + σ * (6 / δ) + D * (4 / δ ^ 2) + (1 + η⁻¹) * D * (3 / δ)) ≤ P :=
    hP₀.trans (by exact_mod_cast hP)
  have q1 : 0 ≤ C₂ * (lev c N n₀ : ℕ) := by positivity
  have q2 : 0 ≤ σ * (6 / δ) := by positivity
  have q3 : 0 ≤ D * (4 / δ ^ 2) := by positivity
  have q4 : 0 ≤ (1 + η⁻¹) * D * (3 / δ) := by positivity
  have P0 := P_pos P
  have P1 : (1:ℝ) ≤ P := by linarith
  have W0 := hF.nonneg
  have a0 : 0 < a := ha₀.trans_le ha
  obtain ⟨n, hn, hn1, hn2⟩ := exists_level c N hC₂ n₀ P (by linarith)
  obtain ⟨L, hL⟩ : ∃ L : ℝ, L = (lev c N n : ℕ) := ⟨_, rfl⟩
  have L0 : 0 < L := by rw [hL]; exact P_pos _
  have hn2' : (P:ℝ) < 4 * c * C₂ * L := by
    refine hn2.trans_eq ?_
    change C₂ * ((4 * c * lev c N n : ℕ) : ℝ) = _; rw [hL]; push_cast; ring
  have hgap : C₂ / P ≤ 1 / (lev c N n : ℕ) := by
    rw [div_le_div_iff₀ P0 (P_pos _)]; linarith
  obtain ⟨fst, hfst⟩ := exists_first hX hc₂
  obtain ⟨cc, hcc⟩ : ∃ cc : ZMod P → ZMod (lev c N n), cc = fun k => cel (lev c N n) (X (k.val : ℤ)) := ⟨_, rfl⟩
  obtain ⟨s, hs⟩ : ∃ s : ZMod P → ℝ, s = fun k => cof (lev c N n) (X (k.val : ℤ)) := ⟨_, rfl⟩
  obtain ⟨Hh, hHh⟩ : ∃ Hh : ℝ → ℝ, Hh = fun y => F (X (fst y)) := ⟨_, rfl⟩
  have epush : pushR cc (chainTest P F X) = mass (lev c N n) Hh := by
    rw [hcc, hHh]; exact push_chain hX hc₂ hfst hF (lev c N n)
  have posn : ∀ k, ((cc k).val : ℝ) + s k = (lev c N n : ℕ) * Int.fract (X (k.val : ℤ)) := fun k => by
    rw [hcc, hs]; exact cel_add_cof _
  have nint : ∀ k l : ZMod P, k ≠ l → ∀ z : ℤ, X (k.val : ℤ) - X (l.val : ℤ) ≠ z := fun k l hkl z hz => by
    have := chain_far hX hc₂ hkl z
    rw [hz, sub_self, abs_zero] at this
    exact absurd this (not_le.2 (div_pos hc₂ P0))
  have main := H N hN n hn K aK hK hk (ZMod P) cc s (fun k => E k - Real.log (L / Real.pi)) (chainTest P F X) BS
    (fun k => by rw [hs]; exact cof_mem _)
    (fun k => by
      have e : E k - Real.log (L / Real.pi) = (E k - Real.log P) + Real.log (P / L) + Real.log Real.pi := by
        rw [Real.log_div L0.ne' Real.pi_pos.ne', Real.log_div P0.ne' L0.ne']; ring
      have h1 := hE k
      have h2 : |Real.log (P / L)| ≤ |Real.log C₂| + |Real.log (4 * c * C₂)| := by
        have l1 : Real.log C₂ ≤ Real.log (P / L) := Real.log_le_log hC₂ (by rw [le_div_iff₀ L0, hL]; exact hn1)
        have l2 : Real.log (P / L) ≤ Real.log (4 * c * C₂) :=
          Real.log_le_log (by positivity) (by rw [div_le_iff₀ L0]; exact hn2'.le)
        have := neg_abs_le (Real.log C₂); have := le_abs_self (Real.log (4 * c * C₂))
        have := abs_nonneg (Real.log C₂); have := abs_nonneg (Real.log (4 * c * C₂))
        rw [abs_le]; constructor <;> linarith
      have h3 : 0 ≤ Real.log Real.pi := Real.log_nonneg (by linarith [Real.pi_gt_three])
      beta_reduce
      rw [e]
      refine (abs_add_le _ _).trans ?_
      rw [abs_of_nonneg h3]
      have := abs_add_le (E k - Real.log P) (Real.log (P / L))
      linarith)
    (fun k l hkl z => by
      have h1 := chain_far hX hc₂ hkl (z + ⌊X (k.val : ℤ)⌋ - ⌊X (l.val : ℤ)⌋)
      rw [posn, posn, ← Int.self_sub_floor, ← Int.self_sub_floor, ← hL]
      rw [show L * (X (k.val : ℤ) - ⌊X (k.val : ℤ)⌋) - L * (X (l.val : ℤ) - ⌊X (l.val : ℤ)⌋) - z * L =
        L * (X (k.val : ℤ) - X (l.val : ℤ) - ((z + ⌊X (k.val : ℤ)⌋ - ⌊X (l.val : ℤ)⌋ : ℤ) : ℝ)) by push_cast; ring,
        abs_mul, abs_of_pos L0]
      refine le_trans ?_ (mul_le_mul_of_nonneg_left h1 L0.le)
      rw [div_le_iff₀ b0]
      have : c₂ = c₂ / P * P := by field_simp
      calc c₂ = c₂ / P * P := this
        _ ≤ c₂ / P * (4 * c * C₂ * L) := mul_le_mul_of_nonneg_left hn2'.le (by positivity)
        _ = _ := by ring)
    (fun x => by rw [hcc]; exact every_cell hX hfst _ hgap _) sBS
    (fun u hu => by
      obtain ⟨h1, h2⟩ := hBS u hu
      refine ⟨h1, ?_⟩
      rw [h2]; congr 1
      have e : ∀ k l, u k * u l * chainK (lev c N n) cc s (fun k => E k - Real.log (L / Real.pi)) K k l =
          u k * u l * ((if k = l then E k else -Real.log |Real.sin (Real.pi * (X (k.val : ℤ) - X (l.val : ℤ)))|)
          + K (X (k.val : ℤ)) (X (l.val : ℤ))) - Real.log (L / Real.pi) * (u k * u l) := by
        intro k l
        have hKK : K (((cc k).val + s k) / (lev c N n : ℕ)) (((cc l).val + s l) / (lev c N n : ℕ)) =
            K (X (k.val : ℤ)) (X (l.val : ℤ)) := by
          rw [posn, posn, mul_div_cancel_left₀ _ (P_pos _).ne', mul_div_cancel_left₀ _ (P_pos _).ne']
          have := smooth_periodic hK (Int.fract (X (k.val : ℤ))) (Int.fract (X (l.val : ℤ)))
            ⌊X (k.val : ℤ)⌋ ⌊X (l.val : ℤ)⌋
          rw [Int.fract_add_floor, Int.fract_add_floor] at this
          exact this.symm
        unfold chainK
        rw [hKK]
        by_cases hkl : k = l
        · rw [ite_eq_left hkl, ite_eq_left hkl]; ring
        · rw [ite_eq_right hkl, ite_eq_right hkl]
          have := LamP_cell (lev c N n) _ _ (nint k l hkl)
          rw [hcc, hs]; beta_reduce
          rw [this, ← hL]; ring
      have hu0 : ∑ k, u k = 0 := mem_neut.1 hu
      simp only [e, Finset.sum_sub_distrib, ← Finset.mul_sum, hu0, mul_zero, Finset.sum_const_zero,
        sub_zero]) a ha
  rw [epush, red_mass] at main
  -- the cost
  have hHlip : ∀ x y, |Hh x - Hh y| ≤ W * |x - y| + 2 * (W * (C₂ / P)) := fun x y => by
    have h1 := step_test hX hfst hF x
    have h2 := step_test hX hfst hF y
    have h3 := hF.1 x y
    rw [hHh]
    have e : F (X (fst x)) - F (X (fst y)) = (F (X (fst x)) - F x) + (F x - F y) - (F (X (fst y)) - F y) := by ring
    beta_reduce
    rw [e]
    have := abs_sub (F (X (fst x)) - F x + (F x - F y)) (F (X (fst y)) - F y)
    have := abs_add_le (F (X (fst x)) - F x) (F x - F y)
    linarith
  have hcost : cost c N n (mass (lev c N n) Hh) ≤ 9 * W ^ 2 / N := by
    have h1 := cost_mass c N W0 hHlip n (by
      have := mul_le_mul_of_nonneg_left hgap W0
      calc _ ≤ 2 * (W * (1 / (lev c N n : ℕ))) := by linarith
        _ = _ := by ring)
    have h2 : 0 ≤ 1 / ((lev c N n : ℕ) : ℝ) := one_div_nonneg.2 (Nat.cast_nonneg _)
    have h3 : 0 ≤ 9 * W ^ 2 := by positivity
    calc _ ≤ _ := h1
      _ ≤ 9 * W ^ 2 * (1 / N) := mul_le_mul_of_nonneg_left (by linarith) h3
      _ = _ := by ring
  -- the masses of the points
  have hrt : κ * ∑ k, chainTest P F X k ^ 2 ≤ σ / P := by
    have h1 : ∀ k, chainTest P F X k ^ 2 ≤ (W * (C₂ / P)) ^ 2 := fun k => by
      rw [← sq_abs]
      refine pow_le_pow_left₀ (abs_nonneg _) ((hF.1 _ _).trans (mul_le_mul_of_nonneg_left ?_ W0)) 2
      have h1 := hX.2 (k.val : ℤ)
      have : 0 < c₂ / P := div_pos hc₂ P0
      rw [abs_of_nonneg (by linarith)]; exact h1.2
    have h2 : ∑ k, chainTest P F X k ^ 2 ≤ (W * C₂) ^ 2 / P := by
      refine (Finset.sum_le_sum fun k _ => h1 k).trans (le_of_eq ?_)
      rw [Finset.sum_const, card_univ, ZMod.card, nsmul_eq_mul]; field_simp
    calc _ ≤ κ * ((W * C₂) ^ 2 / P) := mul_le_mul_of_nonneg_left h2 hκ0
      _ = _ := by rw [hσ]; ring
  have hσP : σ / P ≤ δ / 6 := by
    rw [div_le_iff₀ P0]
    have : σ * (6 / δ) ≤ P := by linarith
    calc σ = σ * (6 / δ) * (δ / 6) := by field_simp
      _ ≤ P * (δ / 6) := mul_le_mul_of_nonneg_right this (by positivity)
      _ = _ := by ring
  -- the change of the test on the small ring
  have hF1 : ∑ i, mass N F i = v₀ := by
    rw [mass_sum]; have := hF.2 0; rw [zero_add] at this; linarith
  have hH1 : ∑ i, mass N Hh i = v₀ := by
    rw [mass_sum, hHh]; beta_reduce
    have := first_add_one hX hfst 0
    rw [zero_add] at this
    rw [this, hX.1, hF.2]; ring
  have hB : ringB N d K (mass N Hh - mass N F) (mass N Hh - mass N F) ≤ D / P := by
    have h1 := RB hd.le K aK hK hk (mass N Hh - mass N F) (2 * (W * (C₂ / P))) (fun i => by
      have h1 := step_test hX hfst hF (((i.val : ℝ) + 1) / N)
      have h2 := step_test hX hfst hF ((i.val : ℝ) / N)
      have e : (mass N Hh - mass N F) i = (F (X (fst (((i.val : ℝ) + 1) / N))) - F (((i.val : ℝ) + 1) / N))
          - (F (X (fst ((i.val : ℝ) / N))) - F ((i.val : ℝ) / N)) := by
        rw [Pi.sub_apply, hHh]; unfold mass; ring
      rw [e]
      have := abs_sub (F (X (fst (((i.val : ℝ) + 1) / N))) - F (((i.val : ℝ) + 1) / N))
        (F (X (fst ((i.val : ℝ) / N))) - F ((i.val : ℝ) / N))
      linarith)
    refine h1.trans ?_
    calc d * R * (2 * (W * (C₂ / P))) ^ 2 = D / P * (1 / P) := by rw [hD]; field_simp
      _ ≤ D / P * 1 := mul_le_mul_of_nonneg_left ((div_le_one P0).2 P1) (by positivity)
      _ = _ := mul_one _
  constructor
  · have m1 := main.1
    have y1 := ringAvg_le_one hd.le hK hk a0 (mass N Hh)
    have y0 := ringAvg_nonneg hd.le hK hk a0 (mass N Hh)
    have lip := ringAvg_lip hd.le hK hk a0 (hH1.trans hF1.symm)
    have hD2 : D / P ≤ (δ / 2) ^ 2 := by
      rw [div_le_iff₀ P0]
      have : D * (4 / δ ^ 2) ≤ P := by linarith
      calc D = D * (4 / δ ^ 2) * (δ / 2) ^ 2 := by field_simp; norm_num
        _ ≤ P * (δ / 2) ^ 2 := mul_le_mul_of_nonneg_right this (by positivity)
        _ = _ := by ring
    have hdiff := abs_le.1 (abs_le_of_sq_le_sq (lip.trans (hB.trans hD2)) (by positivity))
    refine le_trans ?_ m1
    have e1 : Real.exp (-(18 * d * Kb * W ^ 2 / N) + -(σ / P)) ≤
        Real.exp (-(d * Kb * cost c N n (mass (lev c N n) Hh) + κ * ∑ k, chainTest P F X k ^ 2)) := by
      apply Real.exp_le_exp.2
      have := mul_le_mul_of_nonneg_left hcost (mul_nonneg hd.le hKb)
      have h9 : 0 ≤ d * Kb * (9 * W ^ 2 / N) := by positivity
      have e : 18 * d * Kb * W ^ 2 / N = 2 * (d * Kb * (9 * W ^ 2 / N)) := by ring
      rw [e]; linarith
    refine le_trans ?_ (mul_le_mul_of_nonneg_right e1 y0)
    rw [Real.exp_add]
    obtain ⟨A, hA⟩ : ∃ A, A = Real.exp (-(18 * d * Kb * W ^ 2 / N)) := ⟨_, rfl⟩
    have A0 : 0 < A := by rw [hA]; exact Real.exp_pos _
    have A1 : A ≤ 1 := by rw [hA]; exact Real.exp_le_one_iff.2 (neg_nonpos.2 (by positivity))
    rw [← hA]
    exact combine_avg A0 A1 (by positivity) hσP y0 y1 (by linarith) hδ
  · intro hv
    rw [hv] at hF1 hH1
    have m2 := main.2 (by rw [← sum_pushR cc, epush, mass_sum, hHh]; beta_reduce
                          have := first_add_one hX hfst 0
                          rw [zero_add] at this
                          rw [this, hX.1, hF.2, hv]; ring)
    have yg := ringVar_young hd.le hK hk a0 hH1 hF1 η0
    have vF : ringVar N d K a (mass N F) ≤ V := by
      refine (ringVar_le hd.le hK hk a0 hF1).trans ?_
      rw [hV]
      refine RB hd.le K aK hK hk _ W fun i => ?_
      refine (hF.1 _ _).trans (mul_le_of_le_one_right W0 ?_)
      have N1 : (1:ℝ) ≤ N := by exact_mod_cast NeZero.pos N
      rw [show ((i.val : ℝ) + 1) / N - (i.val : ℝ) / N = 1 / N by ring, abs_of_pos (by positivity)]
      exact (div_le_one (by linarith)).2 N1
    have h1 : (1 + η⁻¹) * (D / P) ≤ δ / 3 := by
      rw [← mul_div_assoc, div_le_iff₀ P0]
      have : (1 + η⁻¹) * D * (3 / δ) ≤ P := by linarith
      calc _ = (1 + η⁻¹) * D * (3 / δ) * (δ / 3) := by field_simp
        _ ≤ P * (δ / 3) := mul_le_mul_of_nonneg_right this (by positivity)
        _ = _ := by ring
    have h2 := mul_le_mul_of_nonneg_left hB (by linarith : 0 ≤ 1 + η⁻¹)
    have h3 := mul_le_mul_of_nonneg_left vF η0.le
    have h4 := mul_le_mul_of_nonneg_left hcost (by positivity : 0 ≤ 2 * d * Kb)
    have e : 18 * d * Kb * W ^ 2 / N = 2 * d * Kb * (9 * W ^ 2 / N) := by ring
    rw [e]
    have h5 : 2 * κ * ∑ k, chainTest P F X k ^ 2 ≤ δ / 3 := by linarith
    refine m2.trans ?_
    linarith

end Schmid.Scale
