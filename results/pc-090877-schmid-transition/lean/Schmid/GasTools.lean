import Schmid.ScaleDefs

/-!
# Tools for charge gases: products of sums, integrating out cells, dropping potentials
-/

namespace Schmid.Scale

set_option linter.unusedSectionVars false

open Finset Schmid.Kernel

/-! ### Products of sums -/

lemma hasSum_pi_fin {α : Type*} : ∀ (n : ℕ) (g : Fin n → α → ℝ) (a : Fin n → ℝ), (∀ i x, 0 ≤ g i x) →
    (∀ i, HasSum (g i) (a i)) → HasSum (fun q : Fin n → α => ∏ i, g i (q i)) (∏ i, a i) := by
  intro n
  induction n with
  | zero =>
    intro g a _ _
    simp only [Finset.univ_eq_empty, Finset.prod_empty]
    exact hasSum_unique (fun _ : Fin 0 → α => (1:ℝ))
  | succ n ih =>
    intro g a h0 h
    have h1 := ih (fun i => g i.succ) (fun i => a i.succ) (fun i x => h0 _ _) (fun i => h _)
    have h2 := hasSum_mul_nonneg (h 0) h1 (h0 0) (fun q => Finset.prod_nonneg fun i _ => h0 _ _)
    rw [Fin.prod_univ_succ, ← (Fin.consEquiv (fun _ : Fin (n + 1) => α)).hasSum_iff]
    refine h2.congr_fun fun p => ?_
    simp [Fin.prod_univ_succ, Fin.consEquiv]

lemma hasSum_pi {ι α : Type*} [Fintype ι] (g : ι → α → ℝ) (a : ι → ℝ) (h0 : ∀ i x, 0 ≤ g i x)
    (h : ∀ i, HasSum (g i) (a i)) : HasSum (fun q : ι → α => ∏ i, g i (q i)) (∏ i, a i) := by
  let e := Fintype.equivFin ι
  have h1 := hasSum_pi_fin _ (fun i => g (e.symm i)) (fun i => a (e.symm i)) (fun i x => h0 _ _)
    (fun i => h _)
  rw [Equiv.prod_comp e.symm a] at h1
  rw [← (Equiv.arrowCongr e (Equiv.refl α)).symm.hasSum_iff]
  refine h1.congr_fun fun q => ?_
  simp only [Function.comp]
  rw [← Equiv.prod_comp e.symm]
  exact Finset.prod_congr rfl fun i _ => by simp [Equiv.arrowCongr]

lemma summable_prod_sites {S : Type*} [Fintype S] {f : S → ℤ → ℝ} (h0 : ∀ x m, 0 ≤ f x m)
    (h : ∀ x, Summable (f x)) : Summable fun q : S → ℤ => ∏ x, f x (q x) :=
  (hasSum_pi f (fun x => ∑' m, f x m) h0 fun x => (h x).hasSum).summable

/-- **Integrating out the cells.** -/
lemma cells_sum {P B : Type*} [Fintype P] [Fintype B] (t : P → (B → ℤ) → ℝ)
    (h0 : ∀ x p, 0 ≤ t x p) (h : ∀ x, Summable (t x)) (Φ : (P → ℤ) → ℝ) {C : ℝ} (hΦ : ∀ Q, |Φ Q| ≤ C) :
    ∑' q : P × B → ℤ, (∏ x, t x fun y => q (x, y)) * Φ (fun x => ∑ y, q (x, y)) =
      ∑' Q : P → ℤ, (∏ x, ∑' p, if ∑ y, p y = Q x then t x p else 0) * Φ Q := by
  classical
  have e1 : ∑' q : P × B → ℤ, (∏ x, t x fun y => q (x, y)) * Φ (fun x => ∑ y, q (x, y)) =
      ∑' q : P → B → ℤ, (∏ x, t x (q x)) * Φ (fun x => ∑ y, q x y) :=
    (Equiv.curry P B ℤ).tsum_eq fun q : P → B → ℤ => (∏ x, t x (q x)) * Φ (fun x => ∑ y, q x y)
  obtain ⟨H, hH⟩ : ∃ H : (P → ℤ) → (P → B → ℤ) → ℝ, ∀ Q q, H Q q =
      if Q = (fun x => ∑ y, q x y) then (∏ x, t x (q x)) * Φ Q else 0 := ⟨_, fun _ _ => rfl⟩
  have sg : Summable fun q : P → B → ℤ => ∏ x, t x (q x) :=
    (hasSum_pi t _ h0 fun x => (h x).hasSum).summable
  have sg2 : Summable fun q : P → B → ℤ => (∏ x, t x (q x)) * Φ (fun x => ∑ y, q x y) := by
    refine Summable.of_norm_bounded (sg.mul_right C) fun q => ?_
    rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (Finset.prod_nonneg fun x _ => h0 _ _)]
    exact mul_le_mul_of_nonneg_left (hΦ _) (Finset.prod_nonneg fun x _ => h0 _ _)
  have inj : Function.Injective fun q : P → B → ℤ => ((fun x => ∑ y, q x y : P → ℤ), q) :=
    fun q q' h => (Prod.mk.inj h).2
  have sH : Summable fun z : (P → ℤ) × (P → B → ℤ) => H z.1 z.2 := by
    rw [← inj.summable_iff]
    · refine sg2.congr fun q => ?_
      simp only [Function.comp, hH, ite_true]
    · rintro ⟨Q, q⟩ hz
      rw [hH, ite_eq_right]
      intro hQ
      exact hz ⟨q, Prod.ext (Eq.symm hQ) rfl⟩
  have e2 : ∑' Q : P → ℤ, ∑' q : P → B → ℤ, H Q q = ∑' q : P → B → ℤ, ∑' Q : P → ℤ, H Q q :=
    (Summable.tsum_comm (f := H) sH).symm
  rw [e1]
  have e3 : ∀ q : P → B → ℤ, ∑' Q : P → ℤ, H Q q = (∏ x, t x (q x)) * Φ (fun x => ∑ y, q x y) := by
    intro q
    simp only [hH]
    rw [tsum_eq_single (fun x => ∑ y, q x y) (fun Q hQ => ite_eq_right hQ), ite_eq_left rfl]
  rw [← tsum_congr e3, ← e2]
  refine tsum_congr fun Q => ?_
  have h1 := hasSum_pi (fun x p => if ∑ y, p y = Q x then t x p else 0) _
    (fun x p => by split_ifs; exacts [h0 _ _, le_rfl])
    (fun x => (Summable.of_nonneg_of_le (fun p => by split_ifs; exacts [h0 _ _, le_rfl])
      (fun p => by split_ifs; exacts [le_rfl, h0 _ _]) (h x)).hasSum)
  rw [← h1.tsum_eq, ← tsum_mul_right]
  refine tsum_congr fun q => ?_
  rw [hH]
  by_cases hq : Q = fun x => ∑ y, q x y
  · rw [ite_eq_left hq]; congr 1
    exact Finset.prod_congr rfl fun x _ => by rw [ite_eq_left (congrFun hq x).symm]
  · rw [ite_eq_right hq]
    obtain ⟨x, hx⟩ : ∃ x, Q x ≠ ∑ y, q x y := by
      by_contra hc; push Not at hc; exact hq (funext hc)
    rw [Finset.prod_eq_zero (Finset.mem_univ x) (ite_eq_right (Ne.symm hx)), zero_mul]

/-! ### Comparison for averages -/

section
variable {S : Type*} [Fintype S] {V : Type*} [AddCommGroup V] [Module ℝ V]
  {N : Submodule ℝ V} {B B' : V →ₗ[ℝ] V →ₗ[ℝ] ℝ}

lemma gas_pos (hB : ∀ u ∈ N, 0 ≤ B u u) (j : (S → ℤ) →+ V) {f : S → ℤ → ℝ} (h0 : ∀ x m, 0 ≤ f x m)
    (h1 : ∀ x, 0 < f x 0) (sf : Summable fun q : S → ℤ => ∏ x, f x (q x)) : 0 < gas N B j f 0 := by
  refine (summable_gas hB j sf 0).of_norm.tsum_pos
    (fun q => mul_nonneg (Finset.prod_nonneg fun x _ => h0 _ _) (boltz_nonneg _)) 0 ?_
  refine mul_pos (Finset.prod_pos fun x _ => h1 x) ?_
  simp [boltz, N.zero_mem]

variable (N) in
theorem avg_compare (sB : ∀ u w, B u w = B w u) (sB' : ∀ u w, B' u w = B' w u)
    (hB : ∀ u ∈ N, 0 ≤ B u u) (hD : ∀ u ∈ N, B u u ≤ B' u u) (j : (S → ℤ) →+ V) {f h : S → ℤ → ℝ}
    (f0 : ∀ x m, 0 ≤ f x m) (f1 : ∀ x, 0 < f x 0) (h0 : ∀ x m, 0 ≤ h x m) (h1 : ∀ x, 0 < h x 0)
    (ef : ∀ x m, f x (-m) = f x m) (eh : ∀ x m, h x (-m) = h x m)
    (sf : ∀ x, Summable (f x)) (sh : ∀ x, Summable (h x)) (dom : ∀ x, Dominates (f x) (h x)) (v : V) :
    avg N B' j h v ≤ avg N B j f v ∧ (v ∈ N → var N B j f v ≤ var N B' j h v) := by
  have hB' : ∀ u ∈ N, 0 ≤ B' u u := fun u hu => (hB u hu).trans (hD u hu)
  have sf := summable_prod_sites f0 sf
  have sh := summable_prod_sites h0 sh
  have p := gas_pos hB j f0 f1 sf
  have p' := gas_pos hB' j h0 h1 sh
  constructor
  · have := gas_compare N B B' sB sB' hB hD j f h ef eh sf sh dom v
    unfold avg
    rw [div_le_div_iff₀ p' p]; linarith
  · intro hv
    have := gas2_compare N B B' sB sB' hB hD j f h ef eh sf sh dom hv
    unfold var
    rw [div_le_div_iff₀ p p']; linarith

/-- Coefficients of the constant function `1`. -/
noncomputable def delta (m : ℤ) : ℝ := if m = 0 then 1 else 0

lemma dominates_delta {f : ℤ → ℝ} (h0 : ∀ m, 0 ≤ f m) : Dominates f delta := by
  have h1 : PSD fun p r : ℤ => ∑' m : ℤ, f m * ((if p = m then (1:ℝ) else 0) * (if r = m then 1 else 0)) := by
    refine PSD.hasSum (fun m => (PSD.rankOne fun p : ℤ => if p = m then (1:ℝ) else 0).smul (h0 m)) fun p r => ?_
    refine Summable.hasSum (summable_of_ne_finset_zero (s := {p}) fun m hm => ?_)
    rw [ite_eq_right (fun h => hm (by simp [h])), zero_mul, mul_zero]
  have e : (fun p r : ℤ => ∑' m : ℤ, f m * ((if p = m then (1:ℝ) else 0) * (if r = m then 1 else 0))) =
      dup f delta := by
    funext p r
    rw [tsum_eq_single p (fun m hm => by rw [ite_eq_right hm.symm, zero_mul, mul_zero]), ite_eq_left rfl,
      one_mul, dup, delta]
    by_cases h : r = p
    · subst h
      rw [ite_eq_left rfl, ite_eq_left (Even.add_self r), sub_self, ite_eq_left (by simp),
        show (r + r) / 2 = r by omega]
    · rw [ite_eq_right h, mul_zero]
      split_ifs with h1 h2
      · obtain ⟨k, hk⟩ := h1; omega
      · rw [mul_zero]
      · rfl
  rw [e] at h1; exact h1

variable {S' : Type*} [Fintype S'] [DecidableEq S]

/-- Extension by zero. -/
def ext0 (g : S' → S) : (S' → ℤ) →+ (S → ℤ) where
  toFun q x := ∑ i, if g i = x then q i else 0
  map_zero' := by funext x; simp
  map_add' q q' := by
    funext x
    simp only [Pi.add_apply, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by split_ifs <;> simp

omit [Fintype S] in
lemma ext0_apply {g : S' → S} (hg : Function.Injective g) (q : S' → ℤ) (i : S') : ext0 g q (g i) = q i := by
  change ∑ k, (if g k = g i then q k else 0) = q i
  rw [Finset.sum_eq_single i (fun k _ hk => ite_eq_right (hg.ne hk)) (by simp), ite_eq_left rfl]

omit [Fintype S] in
lemma ext0_of_notMem {g : S' → S} (q : S' → ℤ) {x : S} (hx : ∀ i, g i ≠ x) : ext0 g q x = 0 :=
  Finset.sum_eq_zero fun i _ => ite_eq_right (hx i)

/-- A sum with weights `delta` outside the range of `g`. -/
lemma tsum_drop {g : S' → S} (hg : Function.Injective g) (f h : S → ℤ → ℝ)
    (h1 : ∀ i, h (g i) = f (g i)) (h2 : ∀ x, (∀ i, g i ≠ x) → h x = delta) (Ψ : (S → ℤ) → ℝ) :
    ∑' q : S → ℤ, (∏ x, h x (q x)) * Ψ q = ∑' q : S' → ℤ, (∏ i, f (g i) (q i)) * Ψ (ext0 g q) := by
  classical
  have inj : Function.Injective (ext0 g : (S' → ℤ) → S → ℤ) := fun q q' hq => funext fun i => by
    rw [← ext0_apply hg q i, ← ext0_apply hg q' i, hq]
  have supp : Function.support (fun q : S → ℤ => (∏ x, h x (q x)) * Ψ q) ⊆ Set.range (ext0 g) := by
    intro q hq
    refine ⟨fun i => q (g i), funext fun x => ?_⟩
    by_cases hx : ∃ i, g i = x
    · obtain ⟨i, rfl⟩ := hx; exact ext0_apply hg _ i
    · push Not at hx
      rw [ext0_of_notMem _ hx]
      by_contra hne
      refine hq (mul_eq_zero_of_left (Finset.prod_eq_zero (Finset.mem_univ x) ?_) _)
      rw [h2 x hx, delta, ite_eq_right (Ne.symm hne)]
  rw [← inj.tsum_eq supp]
  refine tsum_congr fun q => ?_
  congr 1
  rw [← Finset.prod_subset (Finset.subset_univ (univ.image g))]
  · rw [Finset.prod_image fun i _ k _ h => hg h]
    exact Finset.prod_congr rfl fun i _ => by rw [h1, ext0_apply hg]
  · intro x _ hx
    have hx : ∀ i, g i ≠ x := fun i hi => hx (Finset.mem_image.2 ⟨i, Finset.mem_univ _, hi⟩)
    rw [h2 x hx, ext0_of_notMem _ hx, delta, ite_eq_left rfl]

/-- **Dropping potentials** outside the range of `g`. -/
theorem avg_drop (sB : ∀ u w, B u w = B w u) (hB : ∀ u ∈ N, 0 ≤ B u u) (j : (S → ℤ) →+ V)
    {f : S → ℤ → ℝ} (f0 : ∀ x m, 0 ≤ f x m) (f1 : ∀ x, 0 < f x 0) (ef : ∀ x m, f x (-m) = f x m)
    (sf : ∀ x, Summable (f x)) (df : ∀ x, Dominates (f x) (f x)) {g : S' → S}
    (hg : Function.Injective g) (v : V) :
    avg N B (j.comp (ext0 g)) (fun i => f (g i)) v ≤ avg N B j f v ∧
      (v ∈ N → var N B j f v ≤ var N B (j.comp (ext0 g)) (fun i => f (g i)) v) := by
  classical
  obtain ⟨h, hh⟩ : ∃ h : S → ℤ → ℝ, h = fun x => if ∃ i, g i = x then f x else delta := ⟨_, rfl⟩
  have h1 : ∀ i, h (g i) = f (g i) := fun i => by rw [hh]; exact ite_eq_left ⟨i, rfl⟩
  have h2 : ∀ x, (∀ i, g i ≠ x) → h x = delta := fun x hx => by
    rw [hh]; exact ite_eq_right (by push Not; exact hx)
  have cs : ∀ x, h x = f x ∨ h x = delta := fun x => by
    rw [hh]; by_cases hx : ∃ i, g i = x
    · left; exact ite_eq_left hx
    · right; exact ite_eq_right hx
  have d0 : ∀ m, 0 ≤ delta m := fun m => by unfold delta; split_ifs <;> norm_num
  have key := avg_compare N sB sB hB (fun u _ => le_rfl) j f0 f1 (h := h)
    (fun x m => by rcases cs x with c | c <;> rw [c]; exacts [f0 x m, d0 m])
    (fun x => by rcases cs x with c | c <;> rw [c]; exacts [f1 x, by simp [delta]]) ef
    (fun x m => by rcases cs x with c | c <;> rw [c]; exacts [ef x m, by simp [delta]]) sf
    (fun x => by
      rcases cs x with c | c <;> rw [c]
      exacts [sf x, summable_of_ne_finset_zero (s := {0}) fun m hm => ite_eq_right (by simpa using hm)])
    (fun x => by rcases cs x with c | c <;> rw [c]; exacts [df x, dominates_delta (f0 x)]) v
  have eg : ∀ w, gas N B j h w = gas N B (j.comp (ext0 g)) (fun i => f (g i)) w := fun w =>
    tsum_drop hg f h h1 h2 fun q => boltz N B (j q + w)
  have eg2 : gas2 N B j h v = gas2 N B (j.comp (ext0 g)) (fun i => f (g i)) v :=
    tsum_drop hg f h h1 h2 fun q => boltz N B (j q) * (B v v - (B v (j q)) ^ 2)
  unfold avg var at key ⊢
  rw [eg, eg, eg2] at key
  exact key

end

/-! ### Rings as families with a test -/

section
variable {S κ : Type*} [Fintype S] [Fintype κ] [DecidableEq κ]

/-- `(q,t) ↦ q placed at e, plus t r`. -/
noncomputable def pull (e : S → κ) (r : κ → ℝ) : (S → ℝ) × ℝ →ₗ[ℝ] (κ → ℝ) where
  toFun p := pushR e p.1 + p.2 • r
  map_add' p p' := by
    funext x
    simp only [pushR, Pi.add_apply, Prod.fst_add, Prod.snd_add, Pi.smul_apply, smul_eq_mul, add_mul]
    have : ∑ i, (if e i = x then p.1 i + p'.1 i else 0) =
        ∑ i, (if e i = x then p.1 i else 0) + ∑ i, (if e i = x then p'.1 i else 0) := by
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun i _ => by split_ifs <;> simp
    rw [this]; ring
  map_smul' a p := by
    funext x
    simp only [pushR, Pi.add_apply, Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul,
      RingHom.id_apply, mul_add, Finset.mul_sum]
    congr 1
    · exact Finset.sum_congr rfl fun i _ => by split_ifs <;> simp
    · ring

lemma pull_apply (e : S → κ) (r : κ → ℝ) (p) : pull e r p = pushR e p.1 + p.2 • r := rfl

lemma sum_pushR (e : S → κ) (q : S → ℝ) : ∑ x, pushR e q x = ∑ i, q i := by
  unfold pushR
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun i _ => by simp

lemma pull_famJ (e : S → κ) (r : κ → ℝ) (q : S → ℤ) : pull e r (famJ S q) = push e q := by
  rw [pull_apply]; funext x
  simp [famJ, push, pushR]

lemma pull_test (e : S → κ) (r : κ → ℝ) : pull e r (0, 1) = r := by
  rw [pull_apply]; funext x; simp [pushR]

lemma mem_famN {v₀ : ℝ} {p : (S → ℝ) × ℝ} : p ∈ famN S v₀ ↔ ∑ x, p.1 x + p.2 * v₀ = 0 := Iff.rfl

omit [DecidableEq κ] in
lemma mem_neut {u : κ → ℝ} : u ∈ neut κ ↔ ∑ x, u x = 0 := Iff.rfl

lemma pull_mem (e : S → κ) (r : κ → ℝ) (p) : pull e r p ∈ neut κ ↔ p ∈ famN S (∑ x, r x) := by
  rw [mem_neut, mem_famN, pull_apply]
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Finset.sum_add_distrib, sum_pushR,
    ← Finset.mul_sum]

/-- A ring (or any family on `κ`) written as a family with a test. -/
lemma fam_eq (e : S → κ) (r : κ → ℝ) (BA : (κ → ℝ) →ₗ[ℝ] (κ → ℝ) →ₗ[ℝ] ℝ) (f : S → ℤ → ℝ) :
    famAvg (∑ x, r x) (BA.compl₁₂ (pull e r) (pull e r)) f = avg (neut κ) BA (push e) f r ∧
    famVar (∑ x, r x) (BA.compl₁₂ (pull e r) (pull e r)) f = var (neut κ) BA (push e) f r := by
  have hb : ∀ p, boltz (famN S (∑ x, r x)) (BA.compl₁₂ (pull e r) (pull e r)) p =
      boltz (neut κ) BA (pull e r p) := by
    intro p
    unfold boltz
    by_cases h : p ∈ famN S (∑ x, r x)
    · rw [ite_eq_left h, ite_eq_left ((pull_mem e r p).2 h)]; rfl
    · rw [ite_eq_right h, ite_eq_right (fun h' => h ((pull_mem e r p).1 h'))]
  have g1 : gas (famN S (∑ x, r x)) (BA.compl₁₂ (pull e r) (pull e r)) (famJ S) f (0, 1) =
      gas (neut κ) BA (push e) f r :=
    tsum_congr fun q => by rw [hb, map_add, pull_famJ, pull_test]
  have g0 : gas (famN S (∑ x, r x)) (BA.compl₁₂ (pull e r) (pull e r)) (famJ S) f 0 =
      gas (neut κ) BA (push e) f 0 :=
    tsum_congr fun q => by rw [hb, map_add, pull_famJ, map_zero]
  have g2 : gas2 (famN S (∑ x, r x)) (BA.compl₁₂ (pull e r) (pull e r)) (famJ S) f (0, 1) =
      gas2 (neut κ) BA (push e) f r :=
    tsum_congr fun q => by
      rw [hb, LinearMap.compl₁₂_apply, LinearMap.compl₁₂_apply, pull_famJ, pull_test]
  unfold famAvg famVar avg var
  rw [g1, g0, g2]; exact ⟨rfl, rfl⟩

end

end Schmid.Scale
