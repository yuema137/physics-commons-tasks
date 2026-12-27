import Schmid.LevelUpper
import Schmid.Freeze
import Schmid.Density

/-!
# Theorem 9.4 (T1), the junction for `α > 1`, from Corollary 8.3

`superconducting` : if `RingFreeze (1/α)` holds (Corollary 8.3, a hypothesis here), then for every junction with this `α > 1` and
`g > 0` the ultraviolet limit `r(w)` tends to `0` as `w → 0`, uniformly in `L` and `k`.

Order of the constants: `c, a₀, K_b` (Proposition 4.1), `a`, `N` (`RingFreeze`), `K` (`cov_upper`), `K₀` (Lemma 9.2),
`n₀` (Proposition 4.1), `w₀`; then `L, k`, `n` with `N b^{n+1} ≤ ℓ = 1/w < N b^{n+2}`, and `p`, the number of points per cell.
-/

namespace Schmid.Disc

open Finset Real Junction Lat Schmid.Scale Schmid.Kernel Filter Topology

variable {α g M κ L : ℝ}

lemma lev_ge (c N : ℕ) [NeZero c] [NeZero N] : ∀ n, n ≤ lev c N n
  | 0 => Nat.zero_le _
  | n + 1 => by
    have h := lev_ge c N n
    have h1 := lev_pos (c := c) (N := N) n
    have c1 : 1 ≤ c := Nat.pos_of_ne_zero (NeZero.ne c)
    change n + 1 ≤ 4 * c * lev c N n
    nlinarith [Nat.mul_le_mul_right (lev c N n) c1]

/-- The scale `n` with `N b^{n+1} ≤ ℓ < N b^{n+2}`. -/
lemma scale (c N n₁ : ℕ) [NeZero c] [NeZero N] {ℓ : ℝ} (h : (lev c N (n₁ + 1) : ℝ) ≤ ℓ) :
    ∃ n, n₁ ≤ n ∧ (lev c N (n + 1) : ℝ) ≤ ℓ ∧ ℓ ≤ 4 * c * lev c N (n + 1) := by
  classical
  have ex : ∃ j, ℓ < lev c N (n₁ + 1 + j) := by
    obtain ⟨m, hm⟩ := exists_nat_gt ℓ
    exact ⟨m, hm.trans_le (by exact_mod_cast (by omega : m ≤ n₁ + 1 + m).trans (lev_ge c N _))⟩
  obtain ⟨i, hi⟩ : ∃ i, Nat.find ex = i + 1 := by
    refine Nat.exists_eq_succ_of_ne_zero fun h0 => ?_
    have := Nat.find_spec ex
    rw [h0] at this; exact absurd h (not_le.2 this)
  have a := Nat.find_min ex (m := i) (by omega)
  have b := Nat.find_spec ex
  rw [hi] at b
  refine ⟨n₁ + i, by omega, ?_, ?_⟩
  · rw [show n₁ + i + 1 = n₁ + 1 + i by ring]; exact not_lt.1 a
  · rw [show n₁ + 1 + (i + 1) = (n₁ + i + 1) + 1 by ring] at b
    refine b.le.trans (le_of_eq ?_)
    change ((4 * c * lev c N (n₁ + i + 1) : ℕ) : ℝ) = _
    push_cast; ring

/-- The upper bound: one test with a small variance. -/
theorem upper (hα : 1 < α) (hg : 0 < g) (hM : 0 < M) (hκ : 0 ≤ κ) (H : RingFreeze (1 / α)) {η : ℝ} (hη : 0 < η) :
    ∃ ℓ₀ > 0, ∀ L > 0, ∀ ℓ, ℓ₀ ≤ ℓ → 4 * ℓ ≤ L → ∀ P : ℕ → ℝ,
      (∀ k ≥ 1, Tendsto (fun K => PK α g M κ L K k) atTop (𝓝 (P k))) →
      ∃ (R q : ℕ) (_ : NeZero R), R = 4 * q ∧
        2 / L * ∑' m, ((ptTests L).co (tst L ℓ R q) (m + 1, false) ^ 2 + (ptTests L).co (tst L ℓ R q) (m + 1, true) ^ 2) * P (m + 1) ≤ 4 * η := by
  classical
  have α0 : 0 < α := by linarith
  have pi0 := pi_pos
  have d0 : 0 < 1 / α := by positivity
  obtain ⟨a₁, Ha⟩ := H
  obtain ⟨c, _, a₀, Kb, ha₀, hKb, PR⟩ := prop_4_1 (1 / α) d0 ((div_lt_one α0).2 hα)
  obtain ⟨N₀, HN⟩ := Ha (max a₀ a₁) (le_max_right _ _) η hη
  obtain ⟨N, hN0, hN4, hNη⟩ : ∃ N : ℕ, N₀ ≤ N ∧ 4 ≤ N ∧ 2 * (1 / α) * Kb / η ≤ N := by
    obtain ⟨m, hm⟩ := exists_nat_ge (2 * (1 / α) * Kb / η)
    exact ⟨max m (max N₀ 4), by omega, by omega, hm.trans (by exact_mod_cast le_max_left _ _)⟩
  have : NeZero N := ⟨by omega⟩
  have N0 : (0:ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  have N4 : (4:ℝ) ≤ N := by exact_mod_cast hN4
  obtain ⟨K, K0, HK⟩ := cov_upper (α := α) (M := M) (κ := κ) (c₁ := 1 / (4 * (N:ℝ) ^ 2)) (τ₁ := 1) (τ₂ := 4 * c)
    α0 hM hκ (by positivity) one_pos
  obtain ⟨n₀, Hn⟩ := PR (kH g K (16 * π * c * N ^ 2)) (le_max_left _ _)
  obtain ⟨n₂, hn₂⟩ := exists_nat_ge (3 * K / η)
  have l0 : (0:ℝ) < lev c N (max n₀ n₂ + 1) := by exact_mod_cast lev_pos _
  refine ⟨_, l0, fun L hL ℓ hℓ0 hLℓ P hP => ?_⟩
  have h : JP α g M κ L := ⟨α0, hg.le, hM, hκ, hL⟩
  have hℓ : 0 < ℓ := l0.trans_le hℓ0
  obtain ⟨n, hn, s1, s2⟩ := scale c N (max n₀ n₂) hℓ0
  have R0 : (0:ℝ) < lev c N (n + 1) := by exact_mod_cast lev_pos (c := c) (N := N) (n + 1)
  have hR : lev c N (n + 1) = 4 * (c * lev c N n) := mul_assoc _ _ _
  refine ⟨lev c N (n + 1), c * lev c N n, inferInstance, hR, ?_⟩
  set q := c * lev c N n
  have R2 : 2 ≤ lev c N (n + 1) := by
    have : lev c N (n + 1) ≠ 0 := NeZero.ne _
    omega
  have cb : CovB h ℓ (1 / (4 * (N:ℝ) ^ 2)) K (lev c N (n + 1)) := fun cc s a1 a2 u hu =>
    HK h hℓ hLℓ (lev c N (n + 1)) R2 (by rw [one_mul]; exact s1) s2 cc s a1 a2 u hu
  -- the test
  set v := tsS L ℓ (lev c N (n + 1)) q with hv
  have vn : v ∈ (ptTests L).neutral := by
    change (ptTests L).chg v = 0
    rw [hv, tsS, map_sum]
    refine (sum_congr rfl fun θ _ => ?_).trans (rho_sum hR)
    rw [map_smul, smul_eq_mul]
    have := (ptTests L).chg_pt (tth L ℓ θ + L / 2)
    change (ptTests L).chg (Finsupp.single _ 1) = 1 at this
    rw [this, mul_one]
  have vc : ∀ m b, (ptTests L).co v (m, b) ^ 2 = (ptTests L).co (tst L ℓ (lev c N (n + 1)) q) (m, b) ^ 2 := fun m b => by
    rw [hv, tsS, co_shift hL, mul_pow, sq ((-1:ℝ) ^ m), sq_sign, one_mul]; rfl
  -- the grid
  obtain ⟨δ, δ0, Hδ⟩ := (ptTests L).gas_limit h hP vn hη
  obtain ⟨p', hp'⟩ := exists_nat_ge (16 * π * c * N ^ 2 / δ)
  obtain ⟨p, hp⟩ : ∃ p, p = p' + 1 := ⟨_, rfl⟩
  have : NeZero p := ⟨by omega⟩
  have p0 : (0:ℝ) < p := by exact_mod_cast (by omega : 0 < p)
  obtain ⟨f1, f2, f3, f4, f5⟩ := len_facts (c := c) (N := N) (n := n) (p := p) hL hℓ hLℓ s1 s2
  have pδ : 16 * π * c * N ^ 2 / p ≤ δ := by
    rw [div_le_iff₀ p0]; rw [div_le_iff₀ δ0] at hp'
    refine hp'.trans ?_
    rw [hp]; push_cast; nlinarith
  obtain ⟨n', G, HG⟩ := exists_grid hL δ0 (lft L ℓ c N (n + 1) p) (rgt L ℓ c N (n + 1) p) (fun σ => (f3 σ).1)
    (fun σ => by linarith [f1 σ]) (fun σ => (f3 σ).2) (fun σ => (f2 σ).trans pδ) f4
  have A := (abs_le.1 (Hδ δ δ0 le_rfl _ G)).1
  have D := drop_rest (ptTests L) h hg G vn _ _ (fun σ => (HG σ).1) fun σ => (HG σ).2
  -- Proposition 4.1
  have rs := rr_sum (R := lev c N (n + 1)) (q := q) hR
  have ra := rr_abs (R := lev c N (n + 1)) (q := q)
  obtain ⟨g1, g2, g3⟩ := GG_facts (p := p) K0
  have rt := fun x => ratio (p := p) hg K0 (fun y => rgt L ℓ c N (n + 1) p (x, y) - lft L ℓ c N (n + 1) p (x, y))
    (fun y => f1 (x, y)) (f5 x).1 (f5 x).2
  have pos : ∀ σ, 0 < g * (rgt L ℓ c N (n + 1) p σ - lft L ℓ c N (n + 1) p σ) := fun σ => mul_pos hg (f1 σ)
  have B := (Hn N hN4 (n + 1) (by omega) (fun _ _ => 0) 0 smooth_zero.1 smooth_zero.2 (Fin p)
    (fun σ => bes (g * (rgt L ℓ c N (n + 1) p σ - lft L ℓ c N (n + 1) p σ)))
    (((ptTests L).form h).compl₁₂ (place (ptTests L) (lft L ℓ c N (n + 1) p) v) (place (ptTests L) (lft L ℓ c N (n + 1) p) v))
    (fun _ => GG K p) (rr (lev c N (n + 1)) q) (3 * K / lev c N (n + 1))
    (fun σ m => bes_neg _ m) (fun σ m => bes_pos (pos σ) m) (fun σ => bes_summable _) (fun σ => bes_dominates_self (pos σ).le)
    (fun u w => (ptTests L).form_symm h _ _) (fun _ => g1) (fun _ => g2)
    (fun Q t h0 => ⟨(ptTests L).form_nonneg h _, hypB h K0 (by
      rw [div_le_div_iff₀ (by positivity) (by norm_num)]; nlinarith) le_rfl hR cb Q t h0⟩)
    (fun x => (rt x).1) (fun x => (rt x).2) (max a₀ a₁) (le_max_left _ _)).2 rs
  rw [rs] at B
  -- the three errors
  have e1 := HN N hN0 (red c N (n + 1) (rr (lev c N (n + 1)) q)) ((red_sum _ _).trans rs) (red_abs _ ra)
  have e2 : 2 * (1 / α) * Kb * cost c N (n + 1) (rr (lev c N (n + 1)) q) ≤ η := by
    have c1 := cost_le (c := c) (N := N) (n + 1) _ ra
    have c0 : 0 ≤ 1 / (lev c N (n + 1) : ℝ) := by positivity
    have c2 : cost c N (n + 1) (rr (lev c N (n + 1)) q) ≤ 1 / N := c1.trans (sub_le_self _ c0)
    refine (mul_le_mul_of_nonneg_left c2 (by positivity)).trans ?_
    rw [mul_one_div, div_le_iff₀ N0]; rw [div_le_iff₀ hη] at hNη; linarith
  have e3 : 3 * K / lev c N (n + 1) ≤ η := by
    have : (n₂:ℝ) ≤ lev c N (n + 1) := by exact_mod_cast (by omega : n₂ ≤ n + 1).trans (lev_ge c N (n + 1))
    rw [div_le_iff₀ R0]; rw [div_le_iff₀ hη] at hn₂
    nlinarith
  simp only [vc] at A
  linarith

/-- **Theorem 9.4 (T1).**  Superconducting side, from Corollary 8.3 for `d = 1/α`: part 3 of `MainStatement`. -/
theorem superconducting (hα : 1 < α) (hg : 0 < g) (hM : 0 < M) (hκ : 0 ≤ κ) (H : RingFreeze (1 / α)) :
    ∀ ε > 0, ∃ w₀ > 0, ∀ L > 0, ∀ k ≥ 1, freq L k ≤ w₀ → ∀ r, Tendsto (fun K => rK α g M κ L K k) atTop (𝓝 r) → r ≤ ε := by
  intro ε hε
  have α0 : 0 < α := by linarith
  have pi0 := pi_pos
  obtain ⟨ℓ₀, l0, HU⟩ := upper hα hg hM hκ H (η := ε / (384 * α)) (by positivity)
  refine ⟨1 / ℓ₀, by positivity, fun L hL k hk hw r hr => ?_⟩
  have h : JP α g M κ L := ⟨α0, hg.le, hM, hκ, hL⟩
  have k0 : (1:ℝ) ≤ k := by exact_mod_cast hk
  have f0 : 0 < freq L k := by unfold freq; positivity
  obtain ⟨P, hP, P0, -⟩ := tendsto_PK α0 hg.le hM hκ hL
  have re : r = α / (2 * π) * freq L k * P k := by
    refine tendsto_nhds_unique hr ?_
    have := (hP k hk).const_mul (α / (2 * π) * |freq L k|)
    rw [show α / (2 * π) * freq L k * P k = α / (2 * π) * |freq L k| * P k by rw [abs_of_pos f0]]
    exact this
  have hLℓ : 4 * (1 / freq L k) ≤ L := by
    have : (4:ℝ) ≤ 2 * π * k := by nlinarith [Real.pi_gt_three]
    unfold freq; rw [one_div_div, mul_div_assoc', div_le_iff₀ (by positivity)]; nlinarith
  obtain ⟨R, q, _, hR, up⟩ := HU L hL (1 / freq L k) (by rwa [le_one_div l0 f0]) hLℓ P hP
  have lo := test_lower h hR hP P0 hk
  rw [re]
  refine lo.trans ((mul_le_mul_of_nonneg_left up (by positivity)).trans (le_of_eq ?_))
  field_simp; norm_num

end Schmid.Disc
