import Schmid.Iterate

/-!
# Proposition 4.1 and Corollary 4.3: proofs
-/

namespace Schmid.Scale

open Finset Schmid.Kernel

theorem levels_pf (c : ℕ) [NeZero c] : ∃ (Kb : ℝ) (Γ : Fin (2 * c) → Fin (2 * c) → ℝ), 0 ≤ Kb ∧
    (∀ x y, Γ x y = Γ y x) ∧ (∀ u : Fin (2 * c) → ℝ, 0 ≤ ∑ x, ∑ y, u x * u y * Γ x y) ∧
    (∃ s, ∀ x, ∑ y, Γ x y = s) ∧ (∀ x, Γ x x ≤ Real.log (4 * c) + 170000) ∧
    ∀ (N : ℕ) [NeZero N], 4 ≤ N → ∀ (K : ℝ → ℝ → ℝ) (a : ℤ × ℤ → ℂ), IsSmooth K a → kNorm a ≤ 1 →
    ∀ (n : ℕ) (q : Idx c N n → ℝ) (r : ZMod (lev c N n) → ℝ),
      ∑ x, (pushR (emb c N n) q x + r x) = 0 →
      ringB (lev c N n) 1 K (pushR (emb c N n) q + r) (pushR (emb c N n) q + r) ≤
        ringB N 1 K (red c N n (pushR (emb c N n) q + r)) (red c N n (pushR (emb c N n) q + r))
          + 2 * levelNoise N Γ n q + 2 * Kb * cost c N n r := by
  obtain ⟨Kb, h1, h2⟩ := levels' c
  exact ⟨Kb, Gam c, h1, Gam_symm c, Gam_nonneg, ⟨_, Gam_row c⟩, Gam_diag, fun N _ => h2 N⟩

/-- The fixed point of the iteration dominates Villain functions. -/
lemma fix_villain {As zs : ℝ} (hAs : 0 < As) (h0 : 0 < zs) : ∃ a₀, 0 < a₀ ∧ ∀ a, a₀ ≤ a →
    Dominates (hfam zs As) (villain a) := by
  obtain ⟨k, hk⟩ : ∃ k, k = max (As / 2) (-Real.log zs) := ⟨_, rfl⟩
  have k1 : As / 2 ≤ k := by rw [hk]; exact le_max_left _ _
  have k2 : -Real.log zs ≤ k := by rw [hk]; exact le_max_right _ _
  have k0 : 0 < k := by linarith
  refine ⟨k + 2, by linarith, fun a ha => ?_⟩
  have hc : Real.exp As ≤ Real.exp (2 * k) := Real.exp_le_exp.2 (by linarith)
  refine dominates_villain (k := k) (hfam_pos h0 As) (hfam_neg _ _) k0.le (fun m hm => ?_) ?_ ?_
  · rw [pow_two]
    exact (hfam_curv h0 m hm).trans (mul_le_mul_of_nonneg_right hc
      (mul_pos (hfam_pos h0 _ _) (hfam_pos h0 _ _)).le)
  · have e0 : hfam zs As 0 = 1 := by simp [hfam]
    have e1 : hfam zs As 1 = zs := by simp [hfam]
    rw [e0, e1]
    have h1 : 1 ≤ Real.exp k * zs := by
      have h2 := Real.exp_le_exp.2 k2
      rw [Real.exp_neg, Real.exp_log h0] at h2
      have := mul_le_mul_of_nonneg_right h2 h0.le
      rwa [inv_mul_cancel₀ h0.ne'] at this
    have h3 : Real.exp (2 * k) = Real.exp k ^ 2 := by rw [← Real.exp_nat_mul]; norm_num
    rw [h3, ← mul_pow, one_pow]; exact one_le_pow₀ h1
  · have h1 := Real.exp_le_exp.2 (by linarith : k - a ≤ -2)
    have h2 := exp_two
    rw [Real.exp_neg] at h1
    have h3 : (Real.exp 2)⁻¹ ≤ 7⁻¹ := inv_anti₀ (by norm_num) h2
    linarith

theorem prop_4_1_pf (d : ℝ) (hd : 0 < d) (hd1 : d < 1) : ∃ (c : ℕ) (_ : NeZero c) (a₀ Kb : ℝ),
    0 < a₀ ∧ 0 ≤ Kb ∧ ∀ K₀ : ℝ, 1 ≤ K₀ → ∃ n₀ : ℕ, ∀ (N : ℕ) [NeZero N], 4 ≤ N → ∀ n, n₀ ≤ n →
    ∀ (K : ℝ → ℝ → ℝ) (aK : ℤ × ℤ → ℂ), IsSmooth K aK → kNorm aK ≤ 1 / 48 →
    ∀ (B : Type) [Fintype B] [DecidableEq B] (f : Idx c N n × B → ℤ → ℝ)
      (BS : (Idx c N n × B → ℝ) × ℝ →ₗ[ℝ] (Idx c N n × B → ℝ) × ℝ →ₗ[ℝ] ℝ)
      (G : Idx c N n → B → B → ℝ) (r : ZMod (lev c N n) → ℝ) (ε : ℝ),
      (∀ p m, f p (-m) = f p m) → (∀ p m, 0 < f p m) → (∀ p, Summable (f p)) →
      (∀ p, Dominates (f p) (f p)) → (∀ u w, BS u w = BS w u) →
      (∀ x y y', G x y y' = G x y' y) →
      (∀ x (u : B → ℝ), 0 ≤ ∑ y, ∑ y', u y * u y' * G x y y') →
      (∀ (q : Idx c N n × B → ℝ) (t : ℝ), ∑ p, q p + t * ∑ x, r x = 0 → 0 ≤ BS (q, t) (q, t) ∧
        BS (q, t) (q, t) ≤
          ringB (lev c N n) d K (pushR (emb c N n) (fun x => ∑ y, q (x, y)) + t • r)
            (pushR (emb c N n) (fun x => ∑ y, q (x, y)) + t • r)
          + ∑ x, ∑ y, ∑ y', q (x, y) * q (x, y') * G x y y' + t ^ 2 * ε) →
      (∀ x m, 1 ≤ m → cellF (G x) (fun y => f (x, y)) m ^ 2 ≤
        K₀ * (cellF (G x) (fun y => f (x, y)) (m - 1) * cellF (G x) (fun y => f (x, y)) (m + 1))) →
      (∀ x, cellF (G x) (fun y => f (x, y)) 0 ^ 2 ≤ K₀ * cellF (G x) (fun y => f (x, y)) 1 ^ 2) →
      ∀ a, a₀ ≤ a →
        Real.exp (-(d * Kb * cost c N n r + ε / 2)) * ringAvg N d K a (red c N n r) ≤
            famAvg (∑ x, r x) BS f ∧
        (∑ x, r x = 0 → famVar (∑ x, r x) BS f ≤
            ringVar N d K a (red c N n r) + 2 * d * Kb * cost c N n r + ε) := by
  obtain ⟨c, hc0, hc⟩ := exists_block d hd hd1
  have : NeZero c := ⟨hc0.ne'⟩
  obtain ⟨Kb, As, zs, hKb, hAs, z0, zlt, z6, IT⟩ := rg_iter c hd hc
  obtain ⟨a₀, ha₀, FV⟩ := fix_villain hAs z0
  refine ⟨c, this, a₀, Kb, ha₀, hKb, fun K₀ hK₀ => ?_⟩
  have K0 : 0 < K₀ := by linarith
  obtain ⟨A₁, hA₁⟩ : ∃ A₁, A₁ = max As (Real.log K₀) := ⟨_, rfl⟩
  obtain ⟨z₁, hz₁⟩ : ∃ z₁, z₁ = min (min zs (Real.exp (-A₁ / 2) / 6)) (1 / (3 * K₀)) := ⟨_, rfl⟩
  have A1 : As ≤ A₁ := by rw [hA₁]; exact le_max_left _ _
  have A2 : K₀ ≤ Real.exp A₁ := by
    rw [← Real.log_le_iff_le_exp K0, hA₁]; exact le_max_right _ _
  have w0 : 0 < z₁ := by rw [hz₁]; exact lt_min (lt_min z0 (by positivity)) (by positivity)
  have w1 : z₁ ≤ zs := by rw [hz₁]; exact (min_le_left _ _).trans (min_le_left _ _)
  have w2 : 6 * z₁ * Real.exp (A₁ / 2) ≤ 1 := by
    have h1 : z₁ ≤ Real.exp (-A₁ / 2) / 6 := by rw [hz₁]; exact (min_le_left _ _).trans (min_le_right _ _)
    have h2 := mul_le_mul_of_nonneg_right h1 (Real.exp_pos (A₁ / 2)).le
    have := exp_half A₁; linarith
  have w3 : 3 * z₁ * K₀ ≤ 1 := by
    have h1 : z₁ ≤ 1 / (3 * K₀) := by rw [hz₁]; exact min_le_right _ _
    rw [le_div_iff₀ (by positivity)] at h1; linarith
  have adm : Adm As zs (z₁, A₁) := ⟨w0, A1, w1, w2⟩
  obtain ⟨n₀, hn₀⟩ := nxt_fix z0 z6 adm
  refine ⟨n₀, fun N _ hN n hn K aK hK hk B _ _ f BS G r ε ef fpos sf df sBS sG pG hBS H1 H2 a ha => ?_⟩
  have it := IT N hN K aK hK hk n (z₁, A₁) adm r
  rw [hn₀ n hn] at it
  have BM : ∀ u ∈ neut (ZMod (lev c N n)), 0 ≤ ringB (lev c N n) d K u u := fun u hu =>
    ringB_nonneg _ hd.le K aK hK hk u hu
  have BN : ∀ u ∈ neut (ZMod N), 0 ≤ ringB N d K u u := fun u hu =>
    ringB_nonneg _ hd.le K aK hK hk u hu
  have f0 : ∀ p m, 0 ≤ f p m := fun p m => (fpos p m).le
  have ne : ∀ _x : Idx c N n, Nonempty B := by
    intro x
    by_contra hB
    rw [not_nonempty_iff] at hB
    have h := H2 x
    simp [cellF] at h
    linarith
  have Fp : ∀ x m, 0 < cellF (G x) (fun y => f (x, y)) m := fun x m => by
    have := ne x; exact cellF_pos (fun y => fpos _) (fun y => sf _) (pG x) m
  have Fs : ∀ x, Summable (cellF (G x) fun y => f (x, y)) := fun x =>
    cellF_summable (fun y m => f0 _ _) (fun y => sf _) (pG x)
  -- the system against the comparison system
  have sC : ∀ u w, cmpB (ringB (lev c N n) d K) (emb c N n) r G ε u w =
      cmpB (ringB (lev c N n) d K) (emb c N n) r G ε w u := fun u w => by
    rw [cmpB_apply, cmpB_apply, ringB_symm]
    congr 1
    · congr 1
      refine Finset.sum_congr rfl fun x _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun y _ => Finset.sum_congr rfl fun y' _ => ?_
      rw [sG]; ring
    · ring
  have c1 := avg_compare (famN (Idx c N n × B) (∑ x, r x)) (B := BS)
    (B' := cmpB (ringB (lev c N n) d K) (emb c N n) r G ε) sBS sC
    (fun u hu => (hBS u.1 u.2 hu).1)
    (fun u hu => by
      refine (hBS u.1 u.2 hu).2.trans (le_of_eq ?_)
      rw [cmpB_apply]; simp only [pull_apply]; rw [pushR_cells]; ring)
    (famJ _) (f := f) (h := f) f0 (fun p => fpos p 0) f0 (fun p => fpos p 0) ef ef sf sf df (0, 1)
  have hpos : 0 < gas (neut (ZMod (lev c N n))) (ringB (lev c N n) d K) (push (emb c N n))
      (fun x => cellF (G x) fun y => f (x, y)) 0 :=
    gas_pos BM _ (fun x m => (Fp x m).le) (fun x => Fp x 0) (summable_prod_sites (fun x m => (Fp x m).le) Fs)
  have g := cmp_eq (e := emb c N n) (r := r) (G := G) (ε := ε) (f := f) (ringB_symm _ d K) BM f0 sf pG hpos
  -- the cell functions against the family
  have dom : ∀ x, Dominates (cellF (G x) fun y => f (x, y)) (hfam z₁ A₁) := by
    intro x
    refine dom_hfam (Fp x) (cellF_even fun y => ef _) (hAs.le.trans A1) w0 ?_ (fun m hm => ?_) ?_
    · have h1 := H2 x
      have p0 := Fp x 0
      have p1 := Fp x 1
      have h2 : cellF (G x) (fun y => f (x, y)) 0 ≤ K₀ * cellF (G x) (fun y => f (x, y)) 1 := by
        refine le_of_sq_le_sq ?_ (mul_pos K0 p1).le
        refine h1.trans ?_
        rw [mul_pow]; exact mul_le_mul_of_nonneg_right (by nlinarith) (sq_nonneg _)
      calc _ ≤ 3 * z₁ * (K₀ * cellF (G x) (fun y => f (x, y)) 1) :=
            mul_le_mul_of_nonneg_left h2 (by linarith)
        _ = 3 * z₁ * K₀ * cellF (G x) (fun y => f (x, y)) 1 := by ring
        _ ≤ 1 * cellF (G x) (fun y => f (x, y)) 1 := mul_le_mul_of_nonneg_right w3 p1.le
        _ = _ := one_mul _
    · exact (H1 x m hm).trans (mul_le_mul_of_nonneg_right A2 (mul_pos (Fp x _) (Fp x _)).le)
    · have := mul_pos w0 (Real.exp_pos (A₁ / 2)); linarith
  have c2 := avg_compare (neut (ZMod (lev c N n))) (ringB_symm _ d K) (ringB_symm _ d K) BM
    (fun u _ => le_rfl) (push (emb c N n))
    (f := fun x => cellF (G x) fun y => f (x, y)) (h := fun _ => hfam z₁ A₁) (fun x m => (Fp x m).le)
    (fun x => Fp x 0) (fun _ m => (hfam_pos w0 _ m).le) (fun _ => hfam_pos w0 _ 0)
    (fun x => cellF_even fun y => ef _) (fun _ m => hfam_neg _ _ m) Fs
    (fun _ => hfam_summable w0 (w1.trans_lt zlt) (hAs.le.trans A1)) dom r
  -- the end of the iteration against the Villain gas
  have c3 := avg_compare (neut (ZMod N)) (ringB_symm _ d K) (ringB_symm _ d K) BN
    (fun u _ => le_rfl) (push id)
    (f := fun _ => hfam zs As) (h := fun _ => villain a) (fun _ m => (hfam_pos z0 _ m).le)
    (fun _ => hfam_pos z0 _ 0) (fun _ m => (villain_pos a m).le) (fun _ => villain_pos a 0)
    (fun _ m => hfam_neg _ _ m) (fun _ m => villain_even a m)
    (fun _ => hfam_summable z0 zlt hAs.le) (fun _ => villain_summable (ha₀.trans_le ha))
    (fun _ => FV a ha) (red c N n r)
  constructor
  · refine le_trans ?_ c1.1
    have g1 := g.1
    unfold famAvg at g1
    rw [g1]
    refine le_trans ?_ (mul_le_mul_of_nonneg_left c2.1 (Real.exp_pos _).le)
    refine le_trans ?_ (mul_le_mul_of_nonneg_left it.1 (Real.exp_pos _).le)
    rw [← mul_assoc, ← Real.exp_add,
      show -(d * Kb * cost c N n r + ε / 2) = -ε / 2 + -(d * Kb * cost c N n r) by ring]
    exact mul_le_mul_of_nonneg_left c3.1 (Real.exp_pos _).le
  · intro hr
    have h1 := c1.2 (by rw [mem_famN]; simp [hr])
    have g1 := g.2 hr
    unfold famVar at g1
    rw [g1] at h1
    have h2 := c2.2 (mem_neut.2 hr)
    have h3 := it.2 hr
    have hred : ∀ (n : ℕ) (r : ZMod (lev c N n) → ℝ), ∑ x, red c N n r x = ∑ x, r x := by
      intro n
      induction n with
      | zero => intro r; rfl
      | succ n ih =>
        intro (r : ZMod (4 * c * lev c N n) → ℝ)
        have : NeZero (4 * c) := ⟨Nat.mul_ne_zero (by norm_num) (NeZero.ne c)⟩
        have : NeZero (4 * c * lev c N n) := instNeZeroNatLev c N (n + 1)
        exact (ih _).trans (coarse_sum (4 * c) r)
    have h4 := c3.2 (mem_neut.2 (by rw [hred]; exact hr))
    unfold famVar ringVar
    refine h1.trans ?_
    linarith

lemma sum_push_form {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq κ] (e : ι → κ) (u : ι → ℝ)
    (F : κ → κ → ℝ) : ∑ i, ∑ j, pushR e u i * pushR e u j * F i j = ∑ k, ∑ l, u k * u l * F (e k) (e l) := by
  have h : ∀ g : κ → ℝ, ∑ i, pushR e u i * g i = ∑ k, u k * g (e k) := by
    intro g
    unfold pushR
    simp only [Finset.sum_mul]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun k _ => ?_
    simp [ite_mul]
  have e1 : ∀ i, ∑ j, pushR e u i * pushR e u j * F i j = pushR e u i * ∑ l, u l * F i (e l) := by
    intro i; rw [← h, Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => by ring
  simp only [e1]
  rw [h]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun l _ => by ring

lemma villain_curv (b : ℝ) (m : ℤ) :
    villain b m ^ 2 = Real.exp (2 * b) * (villain b (m - 1) * villain b (m + 1)) := by
  unfold villain
  rw [← Real.exp_nat_mul, ← Real.exp_add, ← Real.exp_add]; congr 1; push_cast; ring

theorem cor_4_3_pf (d : ℝ) (hd : 0 < d) (hd1 : d < 1) : ∃ (c : ℕ) (_ : NeZero c) (a₀ Kb : ℝ),
    0 < a₀ ∧ 0 ≤ Kb ∧ ∀ c₁ D₀ a' : ℝ, 0 < c₁ → 0 < a' → ∃ (n₀ : ℕ) (κ : ℝ), 0 ≤ κ ∧
    ∀ (N : ℕ) [NeZero N], 4 ≤ N → ∀ n, n₀ ≤ n →
    ∀ (K : ℝ → ℝ → ℝ) (aK : ℤ × ℤ → ℂ), IsSmooth K aK → kNorm aK ≤ 1 / 48 →
    ∀ (ι : Type) [Fintype ι] [DecidableEq ι] (cc : ι → ZMod (lev c N n)) (s D rt : ι → ℝ)
      (BS : (ι → ℝ) →ₗ[ℝ] (ι → ℝ) →ₗ[ℝ] ℝ),
      (∀ k, 0 ≤ s k ∧ s k < 1) → (∀ k, |D k| ≤ D₀) →
      (∀ k l, k ≠ l → ∀ z : ℤ, c₁ ≤ |((cc k).val + s k) - ((cc l).val + s l) - z * (lev c N n : ℕ)|) →
      (∀ x : Idx c N n, ∃ k, cc k = emb c N n x) →
      (∀ u w, BS u w = BS w u) →
      (∀ u ∈ neut ι, 0 ≤ BS u u ∧
        BS u u = 2 * d * ∑ k, ∑ l, u k * u l * chainK (lev c N n) cc s D K k l) →
      ∀ a, a₀ ≤ a →
        Real.exp (-(d * Kb * cost c N n (pushR cc rt) + κ * ∑ k, rt k ^ 2)) *
            ringAvg N d K a (red c N n (pushR cc rt)) ≤
          avg (neut ι) BS (push id) (fun _ => villain a') rt ∧
        (∑ k, rt k = 0 → var (neut ι) BS (push id) (fun _ => villain a') rt ≤
          ringVar N d K a (red c N n (pushR cc rt)) + 2 * d * Kb * cost c N n (pushR cc rt)
            + 2 * κ * ∑ k, rt k ^ 2) := by
  obtain ⟨c, hcn, a₀, Kb, ha₀, hKb, P⟩ := prop_4_1_pf d hd hd1
  refine ⟨c, hcn, a₀, Kb, ha₀, hKb, fun c₁ D₀ a' hc₁ ha' => ?_⟩
  obtain ⟨C, hC, SC⟩ := sites_to_cells c₁ D₀ hc₁
  obtain ⟨b, hb⟩ : ∃ b, b = a' + 2 * d * C := ⟨_, rfl⟩
  have hdC : 0 ≤ d * C := mul_nonneg hd.le hC
  have b0 : 0 < b := by rw [hb]; linarith
  obtain ⟨n₀, H⟩ := P (Real.exp (2 * b)) (Real.one_le_exp (by linarith))
  refine ⟨n₀, 2 * d * C, by linarith, fun N _ hN n hn K aK hK hk ι _ _ cc s D rt BS hs hD hsep hcc sBS hBS a ha => ?_⟩
  choose σ hσ using hcc
  obtain ⟨e, he⟩ : ∃ e : Idx c N n × Unit → ι, e = fun p => σ p.1 := ⟨_, rfl⟩
  have einj : Function.Injective e := by
    rintro ⟨x, _⟩ ⟨x', _⟩ h
    rw [he] at h
    have : x = x' := emb_inj c N n (by rw [← hσ x, ← hσ x']; exact congrArg cc h)
    rw [this]
  have hpush : (push id).comp (ext0 e) = push e := by
    refine AddMonoidHom.ext fun q => funext fun x => ?_
    change ∑ i, (if id i = x then ((∑ p, if e p = i then q p else 0 : ℤ) : ℝ) else 0) = ∑ p, if e p = x then (q p : ℝ) else 0
    simp [Int.cast_sum]
  have dr := avg_drop (N := neut ι) sBS (fun u hu => (hBS u hu).1) (push id) (f := fun _ => villain a')
    (fun _ m => (villain_pos a' m).le) (fun _ => villain_pos a' 0) (fun _ => villain_even a')
    (fun _ => villain_summable ha') (fun _ => villain_self a') einj rt
  rw [hpush] at dr
  obtain ⟨f1, f2⟩ := fam_eq e rt BS (fun _ => villain a')
  have hsum : ∑ x, pushR cc rt x = ∑ k, rt k := sum_pushR cc rt
  obtain ⟨S2, hS2⟩ : ∃ S2, S2 = ∑ k, rt k ^ 2 := ⟨_, rfl⟩
  have cF : ∀ m, cellF (fun _ _ : Unit => 4 * d * C) (fun _ => villain a') m = villain b m := by
    intro m
    rw [cellF_eq, tsum_eq_single (fun _ => m)]
    · rw [ite_eq_left (by simp)]
      simp only [cellT, Finset.univ_unique, Finset.prod_singleton, Finset.sum_singleton]
      unfold villain; rw [← Real.exp_add, hb]; congr 1; ring
    · intro q hq
      refine ite_eq_right fun h => hq (funext fun u => ?_)
      simpa using h
  have key := H N hN n hn K aK hK hk Unit (fun _ => villain a')
    (BS.compl₁₂ (pull e rt) (pull e rt)) (fun _ _ _ => 4 * d * C) (pushR cc rt) (4 * d * C * S2)
    (fun _ => villain_even a') (fun _ => villain_pos a') (fun _ => villain_summable ha')
    (fun _ => villain_self a') (fun u w => sBS _ _) (fun _ _ _ => rfl)
    (fun _ u => by
      simp only [Finset.univ_unique, Finset.sum_singleton]
      exact mul_nonneg (mul_self_nonneg _) (by linarith))
    (fun q t hqt => by
      have hu : pull e rt (q, t) ∈ neut ι := (pull_mem e rt _).2 (by rw [mem_famN, ← hsum]; exact hqt)
      obtain ⟨u, hu'⟩ : ∃ u, u = pull e rt (q, t) := ⟨_, rfl⟩
      change 0 ≤ BS (pull e rt (q, t)) (pull e rt (q, t)) ∧ BS (pull e rt (q, t)) (pull e rt (q, t)) ≤ _
      rw [← hu'] at hu ⊢
      obtain ⟨h1, h2⟩ := hBS u hu
      refine ⟨h1, ?_⟩
      have h3 := (abs_le.1 (SC (lev c N n) (lev_ge c N hN n) K aK hK (hk.trans (by norm_num)) ι cc s D u hs hD hsep)).2
      have h4 : pushR cc u = pushR (emb c N n) (fun x => ∑ y, q (x, y)) + t • pushR cc rt := by
        funext z
        rw [hu', pull_apply, ← pushR_cells]
        simp only [pushR, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
        have : ∀ k, (if cc k = z then ∑ p, (if e p = k then q p else 0) + t * rt k else 0) =
            (∑ p, if e p = k then (if cc k = z then q p else 0) else 0) + t * (if cc k = z then rt k else 0) := by
          intro k; split_ifs <;> simp
        simp only [this, Finset.sum_add_distrib, ← Finset.mul_sum]
        congr 1
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun p _ => ?_
        rw [Finset.sum_ite_eq, ite_eq_left (mem_univ _), he, hσ]
      have h5 : ∑ k, u k ^ 2 ≤ 2 * ∑ x, ∑ y, ∑ y', q (x, y) * q (x, y') + 2 * t ^ 2 * S2 := by
        have h6 : ∑ k, (pushR e q k) ^ 2 = ∑ x, ∑ y, ∑ y', q (x, y) * q (x, y') := by
          rw [sum_inj einj _ fun k hk => by rw [pushR_out q k hk]; ring, Fintype.sum_prod_type]
          refine Finset.sum_congr rfl fun x _ => ?_
          simp only [Finset.univ_unique, Finset.sum_singleton]
          rw [pushR_inj einj, pow_two]
        rw [← h6, hS2, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
        refine Finset.sum_le_sum fun k _ => ?_
        rw [hu', pull_apply]
        simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
        nlinarith [sq_nonneg (pushR e q k - t * rt k)]
      have h7 : ringB (lev c N n) d K (pushR cc u) (pushR cc u) = 2 * d * ∑ k, ∑ l, u k * u l *
          (ringK (lev c N n) (cc k) (cc l) + K ((cc k).val / (lev c N n : ℕ)) ((cc l).val / (lev c N n : ℕ))) := by
        rw [ringB_form, sum_push_form cc u fun i j => ringK (lev c N n) i j +
          K (i.val / (lev c N n : ℕ)) (j.val / (lev c N n : ℕ))]
      rw [← h4, h7, h2]
      have h8 : ∑ x, ∑ y, ∑ y', q (x, y) * q (x, y') * (4 * d * C) =
          4 * d * C * ∑ x, ∑ y, ∑ y', q (x, y) * q (x, y') := by
        simp only [Finset.mul_sum]
        exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring
      rw [h8]
      have h9 := mul_le_mul_of_nonneg_left h5 (by linarith : 0 ≤ 2 * (d * C))
      have h10 := mul_le_mul_of_nonneg_left h3 (by linarith : 0 ≤ 2 * d)
      unfold chainK
      nlinarith)
    (fun x m _ => by simp only [cF]; exact (villain_curv b m).le)
    (fun x => by
      simp only [cF]
      unfold villain; rw [← Real.exp_nat_mul, ← Real.exp_nat_mul, ← Real.exp_add]
      apply Real.exp_le_exp.2; push_cast; linarith) a ha
  rw [hsum, f1, f2] at key
  rw [← hS2]
  constructor
  · refine le_trans (le_of_eq ?_) (key.1.trans dr.1)
    congr 2; ring
  · intro hr
    refine (dr.2 (mem_neut.2 hr)).trans ((key.2 hr).trans (le_of_eq ?_)); ring

end Schmid.Scale
