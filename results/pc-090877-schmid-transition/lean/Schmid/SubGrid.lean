import Schmid.GasLimit
import Schmid.GasTools
import Schmid.CosDominates

/-!
# Junction variance against a family on part of the circle (step 1 of Theorem 9.4)

`exists_grid` : finitely many disjoint intervals `[a σ, b σ) ⊂ [0,L]` of length `≤ δ` are cells of a grid of mesh `≤ δ`.
`drop_rest`   : keeping the cosine only in these intervals raises the variance; the result is a family `famVar` on the
index set of the intervals, with the test as the extra variable.
`form_shift`  : the free covariance does not change if all times are moved by `L/2`.
-/

namespace Schmid.Lat

open Finset Real Junction Schmid.Scale MeasureTheory

variable {α g M κ L δ : ℝ}

theorem exists_grid (hL : 0 < L) (hδ : 0 < δ) {S : Type} [Fintype S] (a b : S → ℝ) (ha : ∀ σ, 0 ≤ a σ) (hab : ∀ σ, a σ ≤ b σ)
    (hb : ∀ σ, b σ ≤ L) (hd : ∀ σ, b σ - a σ ≤ δ) (hj : ∀ σ σ', σ ≠ σ' → b σ ≤ a σ' ∨ b σ' ≤ a σ) :
    ∃ (n : ℕ) (G : Grid L δ (S ⊕ Fin (n + 1))), ∀ σ, G.τ (Sum.inl σ) = a σ ∧ G.len (Sum.inl σ) = b σ - a σ := by
  classical
  obtain ⟨n, hn⟩ : ∃ n : ℕ, L / (n + 1) ≤ δ := by
    obtain ⟨n, hn⟩ := exists_nat_ge (L / δ)
    refine ⟨n, ?_⟩
    rw [div_le_iff₀ (by positivity)]; rw [div_le_iff₀ hδ] at hn; nlinarith
  set U := unifGrid hL n
  have uq : ∀ t σ σ', t ∈ Set.Ico (a σ) (b σ) → t ∈ Set.Ico (a σ') (b σ') → σ = σ' := fun t σ σ' h h' => by
    by_contra hne
    rcases hj σ σ' hne with h1 | h1
    · linarith [h.2, h'.1]
    · linarith [h.1, h'.2]
  let cl : ℝ → S ⊕ Fin (n + 1) := fun t => if h : ∃ σ, t ∈ Set.Ico (a σ) (b σ) then Sum.inl h.choose else Sum.inr (U.cell t)
  have c1 : ∀ t σ, t ∈ Set.Ico (a σ) (b σ) → cl t = Sum.inl σ := fun t σ h => by
    have e : ∃ σ, t ∈ Set.Ico (a σ) (b σ) := ⟨σ, h⟩
    simp only [cl, dif_pos e]
    exact congrArg _ (uq t _ _ e.choose_spec h)
  have c2 : ∀ t, (¬ ∃ σ, t ∈ Set.Ico (a σ) (b σ)) → cl t = Sum.inr (U.cell t) := fun t h => by simp only [cl, dif_neg h]
  have p1 : ∀ σ, cl ⁻¹' {Sum.inl σ} = Set.Ico (a σ) (b σ) := fun σ => by
    ext t
    simp only [Set.mem_preimage, Set.mem_singleton_iff]
    constructor
    · intro h
      by_cases e : ∃ σ, t ∈ Set.Ico (a σ) (b σ)
      · obtain ⟨σ', h'⟩ := e
        rw [c1 t σ' h'] at h
        exact Sum.inl.inj h ▸ h'
      · rw [c2 t e] at h; simp at h
    · exact c1 t σ
  have p2 : ∀ i, cl ⁻¹' {Sum.inr i} = (⋃ σ, Set.Ico (a σ) (b σ))ᶜ ∩ U.cell ⁻¹' {i} := fun i => by
    ext t
    simp only [Set.mem_preimage, Set.mem_singleton_iff, Set.mem_inter_iff, Set.mem_compl_iff, Set.mem_iUnion]
    constructor
    · intro h
      by_cases e : ∃ σ, t ∈ Set.Ico (a σ) (b σ)
      · obtain ⟨σ', h'⟩ := e
        rw [c1 t σ' h'] at h; simp at h
      · rw [c2 t e] at h; exact ⟨e, Sum.inr.inj h⟩
    · rintro ⟨e, h⟩; rw [c2 t e, h]
  refine ⟨n, ⟨Sum.elim a U.τ, cl, ?_, ?_⟩, fun σ => ⟨rfl, ?_⟩⟩
  · rintro (σ | i)
    · rw [p1]; exact measurableSet_Ico
    · rw [p2]; exact (MeasurableSet.iUnion fun σ => measurableSet_Ico).compl.inter (U.meas i)
  · intro t ht
    by_cases e : ∃ σ, t ∈ Set.Ico (a σ) (b σ)
    · obtain ⟨σ, h⟩ := e
      rw [c1 t σ h, Sum.elim_inl, abs_le]
      constructor <;> linarith [h.1, h.2, hd σ]
    · rw [c2 t e, Sum.elim_inr]
      exact (U.mesh t ht).trans hn
  · unfold Grid.len
    simp only [p1]
    rw [measureReal_def, Measure.restrict_apply measurableSet_Ico]
    have : (volume (Set.Ico (a σ) (b σ) ∩ Set.Ioc 0 L)) = ENNReal.ofReal (b σ - a σ) := by
      apply le_antisymm
      · exact (measure_mono Set.inter_subset_left).trans_eq Real.volume_Ico
      · rw [← Real.volume_Ioo]
        refine measure_mono fun t ht => ⟨⟨ht.1.le, ht.2⟩, (ha σ).trans_lt ht.1, ht.2.le.trans (hb σ)⟩
    rw [this, ENNReal.toReal_ofReal (by linarith [hab σ])]

section drop
variable {V : Type*} [AddCommGroup V] [Module ℝ V] (T : Tests L V) {S : Type} [Fintype S]

/-- `(q, t) ↦ ∑ q_σ δ_{τ σ} + t v`. -/
noncomputable def place (τ : S → ℝ) (v : V) : (S → ℝ) × ℝ →ₗ[ℝ] V :=
  (Fintype.linearCombination ℝ fun σ => T.pt (τ σ)).coprod (LinearMap.toSpanSingleton ℝ V v)

lemma place_apply (τ : S → ℝ) (v : V) (q : S → ℝ) (t : ℝ) : place T τ v (q, t) = ∑ σ, q σ • T.pt (τ σ) + t • v := by
  simp [place, Fintype.linearCombination_apply]

theorem drop_rest [DecidableEq S] (h : JP α g M κ L) (hg : 0 < g) {S' : Type} [Fintype S'] [DecidableEq S'] (G : Grid L δ (S ⊕ S')) {v : V}
    (hv : v ∈ T.neutral) (τ l : S → ℝ) (hτ : ∀ σ, G.τ (Sum.inl σ) = τ σ) (hl : ∀ σ, G.len (Sum.inl σ) = l σ) :
    T.gasV G h v / T.gasN G h 0 ≤ famVar 0 ((T.form h).compl₁₂ (place T τ v) (place T τ v)) (fun σ => bes (g * l σ)) := by
  have l0 : ∀ i, 0 ≤ g * G.len i := fun i => mul_nonneg hg.le (G.len_nonneg i)
  have pos0 : ∀ i, 0 < bes (g * G.len i) 0 := fun i => by
    rcases (l0 i).eq_or_lt with e | e
    · rw [← e, bes_zero]; simp
    · exact bes_pos e 0
  have d := (avg_drop (N := T.neutral) (B := T.form h) (T.form_symm h) (fun u _ => T.form_nonneg h u) (T.chgs G)
    (f := Tests.site G g) (fun i m => bes_nonneg (l0 i) m) pos0 (fun i m => bes_neg _ m) (fun i => bes_summable _)
    (fun i => bes_dominates_self (l0 i)) (g := (Sum.inl : S → S ⊕ S')) Sum.inl_injective v).2 hv
  refine d.trans (le_of_eq ?_)
  have nn : famN S 0 = T.neutral.comap (place T τ v) := by
    ext ⟨q, t⟩
    have cv : T.chg v = 0 := hv
    rw [Submodule.mem_comap]
    change _ ↔ T.chg _ = 0
    rw [place_apply, map_add, map_smul, cv, map_sum]
    simp only [map_smul, T.chg_pt, smul_eq_mul, mul_one, mul_zero, add_zero]
    rw [mem_famN]; simp
  have jj : (place T τ v).toAddMonoidHom.comp (famJ S) = (T.chgs G).comp (ext0 (Sum.inl : S → S ⊕ S')) := by
    refine DFunLike.ext _ _ fun q => ?_
    change place T τ v (fun σ => (q σ : ℝ), 0) = T.chgs G (ext0 Sum.inl q)
    rw [place_apply, T.chgs_apply, Fintype.sum_sum_type, zero_smul, add_zero]
    have z : ∀ x : S', ext0 (Sum.inl : S → S ⊕ S') q (Sum.inr x) = 0 := fun x => ext0_of_notMem _ fun i => by simp
    simp only [z, Int.cast_zero, zero_smul, sum_const_zero, add_zero, ext0_apply Sum.inl_injective, hτ]
  have t1 : place T τ v (0, 1) = v := by
    have := place_apply T τ v 0 1; simpa using this
  have ff : (fun i => Tests.site G g (Sum.inl i)) = fun σ => bes (g * l σ) := by funext σ; rw [Tests.site, hl]
  unfold famVar var
  rw [nn, (gas_pull _ _ _ _ _ _).1, (gas_pull _ _ _ _ _ _).2, jj, map_zero, t1, ff]
end drop

/-- Moving every time by `L/2` multiplies the coefficients of mode `k` by `(-1)^k`. -/
lemma co_shift (hL : 0 < L) {ι : Type*} [Fintype ι] (τ u : ι → ℝ) (k : ℕ) (b : Bool) :
    (ptTests L).co (∑ j, u j • Finsupp.single (τ j + L / 2) 1) (k, b) =
      (-1) ^ k * (ptTests L).co (∑ j, u j • Finsupp.single (τ j) 1) (k, b) := by
  have co : ∀ (τ : ι → ℝ) p, (ptTests L).co (∑ j, u j • Finsupp.single (τ j) 1) p = ∑ j, u j * trig p.2 (freq L p.1 * τ j) := by
    intro τ p
    rw [map_sum, Finset.sum_apply]
    refine sum_congr rfl fun j _ => ?_
    rw [map_smul, Pi.smul_apply, smul_eq_mul]
    congr 1
    exact (ptTests L).co_pt (τ j) p
  have tr : ∀ (p : ℕ × Bool) t, trig p.2 (freq L p.1 * (t + L / 2)) = (-1) ^ p.1 * trig p.2 (freq L p.1 * t) := by
    rintro ⟨k, b⟩ t
    have e : freq L k * (t + L / 2) = freq L k * t + k * π := by unfold freq; field_simp
    simp only [e, trig]
    cases b
    · simp only [Bool.false_eq_true, if_false]; exact cos_add_nat_mul_pi _ _
    · simp only [if_true]; exact sin_add_nat_mul_pi _ _
  rw [co, co, mul_sum]
  exact sum_congr rfl fun j _ => by rw [tr]; ring

lemma sq_sign (k : ℕ) : ((-1:ℝ) ^ k) * (-1) ^ k = 1 := by rw [← mul_pow]; simp

lemma form_shift (h : JP α g M κ L) {ι : Type*} [Fintype ι] (τ u : ι → ℝ) :
    (ptTests L).form h (∑ j, u j • Finsupp.single (τ j + L / 2) 1) (∑ j, u j • Finsupp.single (τ j + L / 2) 1) =
      (ptTests L).form h (∑ j, u j • Finsupp.single (τ j) 1) (∑ j, u j • Finsupp.single (τ j) 1) := by
  rw [Tests.form_apply, Tests.form_apply]
  refine tsum_congr fun k => ?_
  unfold Tests.pr
  rw [co_shift h.hL, co_shift h.hL]
  linear_combination (sig α M κ L k ^ 2 * ((ptTests L).co (∑ j, u j • Finsupp.single (τ j) 1) (k, false) ^ 2 +
    (ptTests L).co (∑ j, u j • Finsupp.single (τ j) 1) (k, true) ^ 2)) * sq_sign k

end Schmid.Lat
