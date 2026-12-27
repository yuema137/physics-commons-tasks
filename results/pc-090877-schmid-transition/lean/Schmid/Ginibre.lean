import Schmid.PSD

/-!
# The comparison theorem for charge gases (Lemmas 2.1 and 2.2 of the paper, unified)

`N_{f,B}(v) = ∑_{q : S → ℤ, j q + v neutral} ∏ₓ fₓ(qₓ) · exp(-B(jq+v, jq+v)/2)`

is the charge sum (1.1).  The paper derives its comparison lemmas from Gaussian integrals,
duplicate variables and operator square roots.  Here all are one purely algebraic statement,
`gas_compare`: only the Schur product theorem is used, no measure theory, and tests of any
charge are allowed (the "extended zero mode" is the submodule `N` of neutral vectors).
-/

namespace Schmid

open Finset

variable {S : Type*} [Fintype S] {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- The Boltzmann factor `exp(-B(u,u)/2)` restricted to the neutral vectors `N`. -/
noncomputable def boltz (N : Submodule ℝ V) (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (u : V) : ℝ :=
  open Classical in if u ∈ N then Real.exp (-(B u u) / 2) else 0

/-- The charge sum (1.1): `q` runs over integer charges, `f x m` is the `m`-th Fourier
coefficient of the potential at the site `x`, `v` is the test. -/
noncomputable def gas (N : Submodule ℝ V) (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (j : (S → ℤ) →+ V) (f : S → ℤ → ℝ) (v : V) : ℝ :=
  ∑' q : S → ℤ, (∏ x, f x (q x)) * boltz N B (j q + v)

/-- The two-sequence kernel `T_{pr} = f_{(p+r)/2} h_{(p-r)/2}` (zero unless `p ≡ r mod 2`):
the Fourier matrix of `f(X)h(X')` in the rotated variables. -/
noncomputable def dup (f h : ℤ → ℝ) (p r : ℤ) : ℝ :=
  if Even (p + r) then f ((p + r) / 2) * h ((p - r) / 2) else 0

/-- `f` dominates `h`. -/
def Dominates (f h : ℤ → ℝ) : Prop := PSD (dup f h)

lemma dup_add_sub (f h : ℤ → ℝ) (m l : ℤ) : dup f h (m + l) (m - l) = f m * h l := by
  have h1 : m + l + (m - l) = 2 * m := by ring
  have h2 : m + l - (m - l) = 2 * l := by ring
  simp [dup, h1, h2]

lemma dup_neg {f h : ℤ → ℝ} (hf : ∀ m, f (-m) = f m) (hh : ∀ m, h (-m) = h m) (p r : ℤ) :
    dup f h (-p) (-r) = dup f h p r := by
  by_cases e : Even (p + r)
  · obtain ⟨m, hm⟩ := e
    obtain ⟨l, rfl⟩ : ∃ l, p = m + l := ⟨p - m, by ring⟩
    obtain rfl : r = m - l := by omega
    have : -(m - l) = -m - -l := by ring
    rw [dup_add_sub, this, show -(m + l) = -m + -l by ring, dup_add_sub, hf, hh]
  · have e' : ¬ Even (-p + -r) := by
      rwa [show -p + -r = -(p + r) by ring, even_neg]
    simp [dup, e, e']

section
variable (N : Submodule ℝ V) (B B' : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)

/-- The two-copy Boltzmann kernel in rotated variables. -/
noncomputable def pairK (s t : V) : ℝ :=
  boltz N B ((1/2 : ℝ) • (s + t)) * boltz N B' ((1/2 : ℝ) • (s - t))

variable {N B B'}

lemma boltz_neg (u : V) : boltz N B (-u) = boltz N B u := by
  have e : B (-u) (-u) = B u u := by simp
  have m : (-u ∈ N) ↔ (u ∈ N) := neg_mem_iff
  unfold boltz; rw [e]; by_cases h : u ∈ N
  · rw [ite_eq_left h, ite_eq_left (m.2 h)]
  · rw [ite_eq_right h, ite_eq_right (fun k => h (m.1 k))]

lemma boltz_nonneg (u : V) : 0 ≤ boltz N B u := by
  unfold boltz; split_ifs <;> positivity

lemma boltz_le_one (hB : ∀ u ∈ N, 0 ≤ B u u) (u : V) : boltz N B u ≤ 1 := by
  unfold boltz; split_ifs with h
  · rw [Real.exp_le_one_iff]; have := hB u h; linarith
  · exact zero_le_one

lemma pairK_neg (s t : V) : pairK N B B' (-s) (-t) = pairK N B B' s t := by
  unfold pairK
  rw [show (1/2 : ℝ) • (-s + -t) = -((1/2 : ℝ) • (s + t)) by module,
    show (1/2 : ℝ) • (-s - -t) = -((1/2 : ℝ) • (s - t)) by module, boltz_neg, boltz_neg]

lemma norm_pairK_le_one (hB : ∀ u ∈ N, 0 ≤ B u u) (hB' : ∀ u ∈ N, 0 ≤ B' u u) (s t : V) :
    ‖pairK N B B' s t‖ ≤ 1 := by
  rw [pairK, Real.norm_of_nonneg (mul_nonneg (boltz_nonneg _) (boltz_nonneg _))]
  exact mul_le_one₀ (boltz_le_one hB _) (boltz_nonneg _) (boltz_le_one hB' _)

/-- The heart of the matter: raising the covariance on neutral vectors makes the pair kernel
the exponential of a PSD kernel. -/
lemma pairK_psd (sB : ∀ u w, B u w = B w u) (sB' : ∀ u w, B' u w = B' w u)
    (hD : ∀ u ∈ N, B u u ≤ B' u u) : PSD (pairK N B B') := by
  classical
  let π : V → V := fun s => if s ∈ N then s else 0
  have hπ : ∀ s, π s ∈ N := fun s => by by_cases h : s ∈ N <;> simp [π, h]
  have hDk : PSD fun s t : V => (1/4 : ℝ) * (B' (π s) (π t) - B (π s) (π t)) := by
    refine PSD.smul (PSD.of_sum_nonneg (fun i j => by rw [sB, sB']) fun n φ c => ?_) (by norm_num)
    have hm : ∑ i, c i • π (φ i) ∈ N := N.sum_mem fun i _ => N.smul_mem _ (hπ _)
    have := sub_nonneg.2 (hD _ hm)
    refine this.trans_eq ?_
    simp only [map_sum, map_smul, LinearMap.sum_apply, LinearMap.smul_apply, smul_eq_mul,
      ← Finset.sum_sub_distrib, Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  let g : V → ℝ := fun s => if s ∈ N then Real.exp (-(B s s + B' s s) / 8) else 0
  have key := (PSD.rankOne g).mul hDk.exp
  convert key using 3 with s t
  by_cases hs : s ∈ N
  · by_cases ht : t ∈ N
    · have h1 : (1/2 : ℝ) • (s + t) ∈ N := N.smul_mem _ (N.add_mem hs ht)
      have h2 : (1/2 : ℝ) • (s - t) ∈ N := N.smul_mem _ (N.sub_mem hs ht)
      simp only [pairK, boltz, h1, h2, ite_true, g, hs, ht, π, ← Real.exp_add]
      congr 1
      simp only [map_add, map_sub, map_smul, LinearMap.add_apply, LinearMap.sub_apply,
        LinearMap.smul_apply, smul_eq_mul]
      rw [sB t s, sB' t s]; ring
    · have : ¬ ((1/2 : ℝ) • (s + t) ∈ N) := fun h => ht (by
        have := N.sub_mem (N.smul_mem (2:ℝ) h) hs
        convert this using 1; module)
      simp only [pairK, boltz, this, g, ht, ite_false, zero_mul, mul_zero]
  · by_cases h : (1/2 : ℝ) • (s + t) ∈ N ∧ (1/2 : ℝ) • (s - t) ∈ N
    · exact absurd (by convert N.add_mem h.1 h.2 using 1; module) hs
    · rcases not_and_or.1 h with h | h <;> simp only [pairK, boltz, h, g, hs, ite_false] <;> simp

end

/-- Change of variables `(q,q') ↦ (q+q', q-q')`. -/
def rot (x : (S → ℤ) × (S → ℤ)) : (S → ℤ) × (S → ℤ) := (x.1 + x.2, x.1 - x.2)

omit [Fintype S] in
lemma rot_injective : Function.Injective (rot (S := S)) := by
  rintro ⟨a, b⟩ ⟨c, d⟩ h
  simp only [rot, Prod.mk.injEq] at h
  obtain ⟨h1, h2⟩ := h
  ext x
  · have := congrFun h1 x; have := congrFun h2 x; simp at *; omega
  · have := congrFun h1 x; have := congrFun h2 x; simp at *; omega

lemma prod_dup_rot (f h : S → ℤ → ℝ) (x : (S → ℤ) × (S → ℤ)) :
    ∏ i, dup (f i) (h i) ((rot x).1 i) ((rot x).2 i) =
      (∏ i, f i (x.1 i)) * ∏ i, h i (x.2 i) := by
  rw [← Finset.prod_mul_distrib]
  exact Finset.prod_congr rfl fun i _ => by simp [rot, dup_add_sub]

lemma prod_dup_support (f h : S → ℤ → ℝ) (y : (S → ℤ) × (S → ℤ)) (hy : y ∉ Set.range (rot (S := S))) :
    ∏ i, dup (f i) (h i) (y.1 i) (y.2 i) = 0 := by
  by_contra hne
  have he : ∀ i, Even (y.1 i + y.2 i) := fun i => by
    by_contra hc
    exact hne (Finset.prod_eq_zero (Finset.mem_univ i) (by simp [dup, hc]))
  choose m hm using he
  refine hy ⟨(m, y.1 - m), ?_⟩
  ext i
  · simp [rot]
  · simp [rot]; have := hm i; omega

/-- Tensor product of the site kernels. -/
noncomputable def tens (f h : S → ℤ → ℝ) (p r : S → ℤ) : ℝ := ∏ i, dup (f i) (h i) (p i) (r i)

lemma summable_tens {f h : S → ℤ → ℝ}
    (sf : Summable fun q : S → ℤ => ∏ x, f x (q x))
    (sh : Summable fun q : S → ℤ => ∏ x, h x (q x)) :
    Summable fun y : (S → ℤ) × (S → ℤ) => ‖tens f h y.1 y.2‖ := by
  have h0 : ∀ y ∉ Set.range (rot (S := S)), ‖tens f h y.1 y.2‖ = 0 := fun y hy => by
    rw [tens, prod_dup_support f h y hy, norm_zero]
  rw [← rot_injective.summable_iff h0]
  refine (sf.norm.mul_of_nonneg sh.norm (fun _ => norm_nonneg _) (fun _ => norm_nonneg _)).congr
    fun x => ?_
  simp only [Function.comp, tens, prod_dup_rot, norm_mul]

lemma summable_gas {N : Submodule ℝ V} {C : V →ₗ[ℝ] V →ₗ[ℝ] ℝ} (hC : ∀ u ∈ N, 0 ≤ C u u)
    (j : (S → ℤ) →+ V) {k : S → ℤ → ℝ} (sk : Summable fun q : S → ℤ => ∏ x, k x (q x)) (w : V) :
    Summable fun q : S → ℤ => ‖(∏ x, k x (q x)) * boltz N C (j q + w)‖ := by
  refine Summable.of_nonneg_of_le (fun _ => norm_nonneg _) (fun q => ?_) sk.norm
  rw [norm_mul, Real.norm_of_nonneg (boltz_nonneg _)]
  exact mul_le_of_le_one_right (norm_nonneg _) (boltz_le_one hC _)

/-- The product of two charge sums in rotated variables. -/
lemma gas_mul_gas {N : Submodule ℝ V} {B B' : V →ₗ[ℝ] V →ₗ[ℝ] ℝ}
    (hB : ∀ u ∈ N, 0 ≤ B u u) (hB' : ∀ u ∈ N, 0 ≤ B' u u)
    (j : (S → ℤ) →+ V) {f h : S → ℤ → ℝ}
    (sf : Summable fun q : S → ℤ => ∏ x, f x (q x))
    (sh : Summable fun q : S → ℤ => ∏ x, h x (q x)) (a b : V) :
    gas N B j f a * gas N B' j h b = ∑' y : (S → ℤ) × (S → ℤ),
      tens f h y.1 y.2 * pairK N B B' (j y.1 + (a + b)) (j y.2 + (a - b)) := by
  unfold gas
  rw [tsum_mul_tsum_of_summable_norm (summable_gas hB j sf a) (summable_gas hB' j sh b)]
  have hsupp : Function.support (fun y : (S → ℤ) × (S → ℤ) =>
      tens f h y.1 y.2 * pairK N B B' (j y.1 + (a + b)) (j y.2 + (a - b)))
        ⊆ Set.range (rot (S := S)) := by
    intro y hy
    by_contra hc
    exact hy (by simp only [tens, prod_dup_support f h y hc, zero_mul])
  rw [← rot_injective.tsum_eq hsupp]
  refine tsum_congr fun x => ?_
  rw [tens, prod_dup_rot, pairK]
  have e1 : (1/2 : ℝ) • (j (rot x).1 + (a + b) + (j (rot x).2 + (a - b))) = j x.1 + a := by
    simp only [rot, map_add, map_sub]; module
  have e2 : (1/2 : ℝ) • (j (rot x).1 + (a + b) - (j (rot x).2 + (a - b))) = j x.2 + b := by
    simp only [rot, map_add, map_sub]; module
  rw [e1, e2]; ring

lemma summable_tens_pairK {N : Submodule ℝ V} {B B' : V →ₗ[ℝ] V →ₗ[ℝ] ℝ}
    (hB : ∀ u ∈ N, 0 ≤ B u u) (hB' : ∀ u ∈ N, 0 ≤ B' u u) {f h : S → ℤ → ℝ}
    (sf : Summable fun q : S → ℤ => ∏ x, f x (q x))
    (sh : Summable fun q : S → ℤ => ∏ x, h x (q x)) (a b : (S → ℤ) → V) :
    Summable fun y : (S → ℤ) × (S → ℤ) => tens f h y.1 y.2 * pairK N B B' (a y.1) (b y.2) := by
  refine Summable.of_norm_bounded (summable_tens sf sh) fun y => ?_
  rw [norm_mul]
  exact mul_le_of_le_one_right (norm_nonneg _) (norm_pairK_le_one hB hB' _ _)

lemma tens_psd {f h : S → ℤ → ℝ} (dom : ∀ x, Dominates (f x) (h x)) : PSD (tens f h) := by
  have h1 : ∀ i ∈ (Finset.univ : Finset S),
      PSD (fun p r : S → ℤ => dup (f i) (h i) (p i) (r i)) := by
    intro i _
    have h2 : PSD (dup (f i) (h i)) := dom i
    exact h2.comp (fun p : S → ℤ => p i)
  exact PSD.prod Finset.univ h1

/-- Reflection of all charges. -/
lemma tsum_tens_reflect {N : Submodule ℝ V} {B B' : V →ₗ[ℝ] V →ₗ[ℝ] ℝ}
    (j : (S → ℤ) →+ V) {f h : S → ℤ → ℝ}
    (ef : ∀ x m, f x (-m) = f x m) (eh : ∀ x m, h x (-m) = h x m) (a b : V) :
    ∑' y : (S → ℤ) × (S → ℤ), tens f h y.1 y.2 * pairK N B B' (j y.1 - a) (j y.2 - b) =
      ∑' y : (S → ℤ) × (S → ℤ), tens f h y.1 y.2 * pairK N B B' (j y.1 + a) (j y.2 + b) := by
  rw [← (Equiv.neg ((S → ℤ) × (S → ℤ))).tsum_eq]
  refine tsum_congr fun y => ?_
  have hTn : tens f h (-y.1) (-y.2) = tens f h y.1 y.2 :=
    Finset.prod_congr rfl fun i _ => dup_neg (ef i) (eh i) _ _
  rw [Equiv.neg_apply, Prod.fst_neg, Prod.snd_neg, hTn, map_neg, map_neg,
    show -(j y.1) - a = -(j y.1 + a) by abel, show -(j y.2) - b = -(j y.2 + b) by abel, pairK_neg]

/-- **Comparison theorem.**  Suppose at every site `f x` dominates `h x`, and `B ≤ B'` on
neutral vectors.  Then `N_{f,B}(v) N_{h,B'}(0) ≥ N_{f,B}(0) N_{h,B'}(v)` for every test `v`,
that is `⟨cos Y⟩_{f,B} ≥ ⟨cos Y⟩_{h,B'}`. -/
theorem gas_compare (N : Submodule ℝ V) (B B' : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (sB : ∀ u w, B u w = B w u) (sB' : ∀ u w, B' u w = B' w u)
    (hB : ∀ u ∈ N, 0 ≤ B u u) (hD : ∀ u ∈ N, B u u ≤ B' u u)
    (j : (S → ℤ) →+ V) (f h : S → ℤ → ℝ)
    (ef : ∀ x m, f x (-m) = f x m) (eh : ∀ x m, h x (-m) = h x m)
    (sf : Summable fun q : S → ℤ => ∏ x, f x (q x))
    (sh : Summable fun q : S → ℤ => ∏ x, h x (q x))
    (dom : ∀ x, Dominates (f x) (h x)) (v : V) :
    gas N B j f 0 * gas N B' j h v ≤ gas N B j f v * gas N B' j h 0 := by
  have hB' : ∀ u ∈ N, 0 ≤ B' u u := fun u hu => le_trans (hB u hu) (hD u hu)
  have hT := tens_psd dom
  have sum := fun a b : (S → ℤ) → V => summable_tens_pairK hB hB' sf sh a b
  have pos := hT.tsum_diff (pairK_psd sB sB' hD) (fun p : S → ℤ => j p + v) (fun p => j p - v)
    (sum (fun p => j p + v) (fun p => j p + v)) (sum (fun p => j p + v) (fun p => j p - v))
    (sum (fun p => j p - v) (fun p => j p + v)) (sum (fun p => j p - v) (fun p => j p - v))
  have r1 := tsum_tens_reflect (N := N) (B := B) (B' := B') j ef eh v v
  have r2 := tsum_tens_reflect (N := N) (B := B) (B' := B') j ef eh v (-v)
  simp only [sub_neg_eq_add, ← sub_eq_add_neg] at r2
  have p1 := gas_mul_gas hB hB' j sf sh v 0
  have p2 := gas_mul_gas hB hB' j sf sh 0 v
  simp only [add_zero, sub_zero, zero_add, zero_sub, ← sub_eq_add_neg] at p1 p2
  rw [p1, p2]
  linarith [r1, r2, pos]

end Schmid

