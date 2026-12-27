import Schmid.PoissonGauss
import Schmid.CosDominates
import Schmid.FiniteGas

/-!
# Pins and duality (item T2, Theorem 9.5 step 1), abstract form

A charge gas with covariance `B` and cosine sites `S` is compared with a model in which the phase is
pinned to `2πℤ` at finitely many points and follows a prescribed interpolation in between.

`pins_lower`: let `e u ∈ ℝ^J` be the linear functional by which the charge `u` acts on the pinned values
`y ∈ ℝ^J` (one more pin, with value `0`, fixes the zero mode), and let `H` be a positive definite form
with `(e(u)·y)² ≤ B(u,u) · y·Hy` for neutral `u`.  Then for every neutral test `v`
`⟨(v·X)²⟩_{B,λ} ≥ ∑_k W_k (2πk·e(v))² / ∑_k W_k`,
`W_k = e^{-(2πk)·H(2πk)/2} ∏_x e^{λ_x cos(2πk·e(s_x))}`, `k ∈ ℤ^J`.

No Brownian bridges and no `λ → ∞`: the comparison model is finite dimensional, pins are Villain sites
`e^{-t m²}` with `t → 0`, which is dominated on the charge side, and `poisson_gauss` turns the charges of the
pins into the integers `k`.
-/

namespace Schmid

open Finset Real Matrix Filter Topology

variable {V : Type*} [AddCommGroup V] [Module ℝ V] {S J : Type} [Fintype S] [Fintype J] [DecidableEq J]

/-- The charge vector of a configuration. -/
def chv {S : Type*} [Fintype S] (s : S → V) : (S → ℤ) →+ V :=
  AddMonoidHom.mk' (fun q => ∑ i, (q i : ℝ) • s i) fun q r => by
    simp only [Pi.add_apply, Int.cast_add, add_smul, sum_add_distrib]

omit [Fintype S] in
lemma chv_apply [Fintype S] (s : S → V) (q : S → ℤ) : chv s q = ∑ i, (q i : ℝ) • s i := rfl

/-- Pins: `chg` is the total charge, `s` the cosine sites, `o` the pins, `e` the interpolation. -/
structure PinSys (V : Type*) [AddCommGroup V] [Module ℝ V] (S J : Type) [Fintype J] [DecidableEq J] where
  chg : V →ₗ[ℝ] ℝ
  s : S → V
  o : Option J → V
  e : V →ₗ[ℝ] (J → ℝ)
  chg_s : ∀ x, chg (s x) = 1
  chg_o : ∀ i, chg (o i) = 1
  e_some : ∀ i, e (o (some i)) = Pi.single i 1
  e_none : e (o none) = 0

namespace PinSys
variable (D : PinSys V S J)

def N : Submodule ℝ V := LinearMap.ker D.chg

/-- Covariance of the pinned comparison model before pinning. -/
noncomputable def cov (H : Matrix J J ℝ) : V →ₗ[ℝ] V →ₗ[ℝ] ℝ :=
  LinearMap.mk₂ ℝ (fun u w => D.e u ⬝ᵥ H⁻¹ *ᵥ D.e w)
    (fun u u' w => by rw [map_add, add_dotProduct]) (fun a u w => by rw [map_smul, smul_dotProduct])
    (fun u w w' => by rw [map_add, mulVec_add, dotProduct_add])
    (fun a u w => by rw [map_smul, mulVec_smul, dotProduct_smul])

lemma cov_apply (H : Matrix J J ℝ) (u w : V) : D.cov H u w = D.e u ⬝ᵥ H⁻¹ *ᵥ D.e w := rfl

lemma cov_symm {H : Matrix J J ℝ} (hH : H.PosDef) (u w : V) : D.cov H u w = D.cov H w u := by
  have h1 : (H⁻¹)ᵀ = H⁻¹ := by
    have := hH.inv.1; rwa [IsHermitian, conjTranspose_eq_transpose_of_trivial] at this
  rw [cov_apply, cov_apply, dotProduct_mulVec, ← mulVec_transpose, h1, dotProduct_comm]

lemma cov_nonneg {H : Matrix J J ℝ} (hH : H.PosDef) (u : V) : 0 ≤ D.cov H u u := by
  have := hH.inv.posSemidef.dotProduct_mulVec_nonneg (D.e u)
  rwa [star_trivial] at this

/-- The energy bound gives the comparison of covariances. -/
lemma cov_le {H : Matrix J J ℝ} (hH : H.PosDef) {B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ}
    (hE : ∀ u ∈ D.N, ∀ y : J → ℝ, (D.e u ⬝ᵥ y) ^ 2 ≤ B u u * (y ⬝ᵥ H *ᵥ y)) (hB : ∀ u ∈ D.N, 0 ≤ B u u)
    {u : V} (hu : u ∈ D.N) : D.cov H u u ≤ B u u := by
  have h1 := hE u hu (H⁻¹ *ᵥ D.e u)
  have h2 : H *ᵥ (H⁻¹ *ᵥ D.e u) = D.e u := by
    rw [mulVec_mulVec, Matrix.mul_nonsing_inv _ ((Matrix.isUnit_iff_isUnit_det _).1 hH.isUnit), one_mulVec]
  rw [h2, dotProduct_comm (H⁻¹ *ᵥ D.e u)] at h1
  change D.cov H u u ^ 2 ≤ B u u * D.cov H u u at h1
  have h0 := D.cov_nonneg hH u
  rcases h0.eq_or_lt with h | h
  · rw [← h]; exact hB u hu
  · rw [sq] at h1; exact le_of_mul_le_mul_right h1 h

/-- All charges: cosine sites and pins. -/
noncomputable def jb [Fintype S] : (S ⊕ Option J → ℤ) →+ V := chv (Sum.elim D.s D.o)

lemma jb_apply (q : S ⊕ Option J → ℤ) : D.jb q = chv D.s (fun x => q (Sum.inl x)) +
    ((q (Sum.inr none) : ℝ) • D.o none + ∑ i, (q (Sum.inr (some i)) : ℝ) • D.o (some i)) := by
  rw [jb, chv_apply, chv_apply, Fintype.sum_sum_type, Fintype.sum_option]; rfl

variable (l : S → ℝ)

/-- Site functions of the comparison: cosine sites and Villain pins. -/
noncomputable def fb (l : S → ℝ) (g : ℤ → ℝ) : S ⊕ Option J → ℤ → ℝ := Sum.elim (fun x => bes (l x)) fun _ => g

lemma prod_fb (g : ℤ → ℝ) (q : S ⊕ Option J → ℤ) :
    ∏ x, fb (J := J) l g x (q x) = (∏ x, bes (l x) (q (Sum.inl x))) * ∏ i, g (q (Sum.inr i)) := by
  rw [Fintype.prod_sum_type]; rfl

/-- Pins without potential do not matter. -/
lemma gas_unpinned (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (w : V) :
    gas D.N B D.jb (fb l (bes 0)) w = gas D.N B (chv D.s) (fun x => bes (l x)) w := by
  classical
  have inj : Function.Injective fun q : S → ℤ => (Sum.elim q (fun _ => 0) : S ⊕ Option J → ℤ) := fun q r h => by
    funext x; exact congrFun h (Sum.inl x)
  unfold gas
  rw [← inj.tsum_eq]
  · refine tsum_congr fun q => ?_
    rw [prod_fb, jb_apply]
    simp [bes_zero]
  · intro q hq
    refine ⟨fun x => q (Sum.inl x), ?_⟩
    have : ∀ i, q (Sum.inr i) = 0 := fun i => by
      by_contra hi
      apply hq
      beta_reduce
      rw [prod_fb, prod_eq_zero (i := i) (mem_univ i) (by rw [bes_zero, ite_eq_right hi])]
      simp
    funext x
    cases x with
    | inl x => rfl
    | inr i => exact (this i).symm

/-! ### The gas with exact pins -/

variable {l}

/-- Terms of the pinned gas; `p` are the charges on the free pins. -/
noncomputable def pt (l : S → ℝ) (H : Matrix J J ℝ) (w : V) (x : (S → ℤ) × (J → ℤ)) : ℝ :=
  (∏ i, bes (l i) (x.1 i)) *
    exp (-(shv x.2 (D.e (chv D.s x.1 + w)) ⬝ᵥ H⁻¹ *ᵥ shv x.2 (D.e (chv D.s x.1 + w))) / 2)

lemma pt_mk (H : Matrix J J ℝ) (w : V) (q : S → ℤ) (p : J → ℤ) : D.pt l H w (q, p) = (∏ i, bes (l i) (q i)) *
    exp (-(shv p (D.e (chv D.s q + w)) ⬝ᵥ H⁻¹ *ᵥ shv p (D.e (chv D.s q + w))) / 2) := rfl

lemma pt_summable (hl : ∀ x, 0 ≤ l x) {H : Matrix J J ℝ} (hH : H.PosDef) (w : V) : Summable (D.pt l H w) := by
  obtain ⟨B, hB⟩ := summable_quad hH.inv
  have p0 : ∀ q : S → ℤ, 0 ≤ ∏ i, bes (l i) (q i) := fun q => prod_nonneg fun i _ => bes_nonneg (hl i) _
  have p0' : ∀ x, 0 ≤ D.pt l H w x := fun x => mul_nonneg (p0 _) (exp_pos _).le
  have fib : ∀ q, (Summable fun p => D.pt l H w (q, p)) ∧ ∑' p, D.pt l H w (q, p) ≤ (∏ i, bes (l i) (q i)) * B := by
    intro q
    obtain ⟨h1, h2⟩ := hB (D.e (chv D.s q + w))
    simp only [pt_mk]
    have p0q := p0 q
    generalize ∏ i, bes (l i) (q i) = Q at p0q ⊢
    refine ⟨h1.mul_left Q, ?_⟩
    rw [tsum_mul_left]; exact mul_le_mul_of_nonneg_left h2 p0q
  exact (summable_prod_of_nonneg p0').2 ⟨fun q => (fib q).1, Summable.of_nonneg_of_le
    (fun q => tsum_nonneg fun p => p0' _) (fun q => (fib q).2) ((summable_pi_real fun i => bes_summable (l i)).mul_right B)⟩

/-- The neutral configurations: the charge of the grounded pin is determined by the others. -/
def emb (x : (S → ℤ) × (J → ℤ)) : S ⊕ Option J → ℤ :=
  Sum.elim x.1 fun i => i.elim (-(∑ y, x.1 y + ∑ y, x.2 y)) x.2

omit [DecidableEq J] in
lemma emb_inj : Function.Injective (emb (S := S) (J := J)) := fun x y h => by
  refine Prod.ext (funext fun i => ?_) (funext fun i => ?_)
  · exact congrFun h (Sum.inl i)
  · exact congrFun h (Sum.inr (some i))

lemma chg_chv (q : S → ℤ) : D.chg (chv D.s q) = ((∑ i, q i : ℤ) : ℝ) := by
  rw [chv_apply, map_sum]; push_cast
  exact sum_congr rfl fun i _ => by rw [map_smul, D.chg_s, smul_eq_mul, mul_one]

lemma chg_jb (q : S ⊕ Option J → ℤ) : D.chg (D.jb q) =
    ((∑ i, q (Sum.inl i) + (q (Sum.inr none) + ∑ i, q (Sum.inr (some i))) : ℤ) : ℝ) := by
  rw [jb_apply, map_add, chg_chv, map_add, map_smul, D.chg_o, map_sum]; push_cast
  simp only [map_smul, D.chg_o, smul_eq_mul, mul_one]

lemma e_jb (q : S ⊕ Option J → ℤ) : D.e (D.jb q) = D.e (chv D.s fun i => q (Sum.inl i)) +
    fun i => (q (Sum.inr (some i)) : ℝ) := by
  rw [jb_apply, map_add, map_add, map_smul, D.e_none, smul_zero, zero_add, map_sum]
  congr 1
  funext i
  rw [Finset.sum_apply]
  simp only [map_smul, D.e_some, Pi.smul_apply, smul_eq_mul, Pi.single_apply, mul_ite, mul_one, mul_zero]
  rw [sum_ite_eq, ite_eq_left (mem_univ i)]

lemma boltz_emb {H : Matrix J J ℝ} {w : V} (hw : w ∈ D.N) (x : (S → ℤ) × (J → ℤ)) :
    boltz D.N (D.cov H) (D.jb (emb x) + w) =
      exp (-(shv x.2 (D.e (chv D.s x.1 + w)) ⬝ᵥ H⁻¹ *ᵥ shv x.2 (D.e (chv D.s x.1 + w))) / 2) := by
  have hw' : D.chg w = 0 := hw
  have m : D.jb (emb x) + w ∈ D.N := by
    rw [N, LinearMap.mem_ker, map_add, hw', add_zero, chg_jb]
    simp only [emb, Sum.elim_inl, Sum.elim_inr, Option.elim]; push_cast; ring
  have h1 : D.e (D.jb (emb x) + w) = shv x.2 (D.e (chv D.s x.1 + w)) := by
    rw [map_add, e_jb, map_add]
    funext i
    simp only [shv, Pi.add_apply, emb, Sum.elim_inl, Sum.elim_inr, Option.elim]; ring
  rw [boltz, ite_eq_left m, cov_apply, h1]

lemma boltz_off {H : Matrix J J ℝ} {w : V} (hw : w ∈ D.N) {q : S ⊕ Option J → ℤ} (hq : q ∉ Set.range (emb (S := S) (J := J))) :
    boltz D.N (D.cov H) (D.jb q + w) = 0 := by
  have hw' : D.chg w = 0 := hw
  refine ite_eq_right fun m => hq ⟨(fun i => q (Sum.inl i), fun i => q (Sum.inr (some i))), ?_⟩
  rw [N, LinearMap.mem_ker, map_add, hw', add_zero, chg_jb] at m
  have m' : ∑ i, q (Sum.inl i) + (q (Sum.inr none) + ∑ i, q (Sum.inr (some i))) = 0 := by exact_mod_cast m
  funext x
  rcases x with x | (_ | i)
  · rfl
  · simp only [emb, Sum.elim_inr, Option.elim]; omega
  · rfl

/-- Removing the regularisation of the pins. -/
lemma pins_lim (hl : ∀ x, 0 ≤ l x) {H : Matrix J J ℝ} (hH : H.PosDef) {w : V} (hw : w ∈ D.N) :
    Tendsto (fun t => gas D.N (D.cov H) D.jb (fb l (villain t)) w) (𝓝[>] 0) (𝓝 (∑' x, D.pt l H w x)) := by
  have e : ∀ t, gas D.N (D.cov H) D.jb (fb l (villain t)) w =
      ∑' x, D.pt l H w x * ∏ i, villain t (emb x (Sum.inr i)) := fun t => by
    unfold gas
    rw [← emb_inj.tsum_eq]
    · refine tsum_congr fun x => ?_
      rw [prod_fb, boltz_emb D hw, pt]; simp only [emb, Sum.elim_inl]; ring
    · intro q hq
      by_contra hc
      exact hq (by beta_reduce; rw [boltz_off D hw hc, mul_zero])
  simp only [e]
  have pn : ∀ x, 0 ≤ D.pt l H w x := fun x =>
    mul_nonneg (prod_nonneg fun i _ => bes_nonneg (hl i) _) (exp_pos _).le
  refine tendsto_tsum_of_dominated_convergence (D.pt_summable hl hH w) (fun x => ?_) ?_
  · have c : Continuous fun t : ℝ => D.pt l H w x * ∏ i, villain t (emb x (Sum.inr i)) := by
      unfold villain; fun_prop
    have := (c.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Set.Ioi 0))
    simpa [villain] using this
  · filter_upwards [self_mem_nhdsWithin] with t ht x
    have ht' : 0 < t := ht
    have v1 : ∀ m, 0 < villain t m ∧ villain t m ≤ 1 := fun m => ⟨exp_pos _, by
      unfold villain; rw [exp_le_one_iff]; nlinarith [mul_nonneg ht'.le (sq_nonneg (m:ℝ))]⟩
    rw [norm_mul, Real.norm_of_nonneg (pn x), Real.norm_of_nonneg (prod_nonneg fun i _ => (v1 _).1.le)]
    exact mul_le_of_le_one_right (pn x) (prod_le_one (fun i _ => (v1 _).1.le) fun i _ => (v1 _).2)

/-! ### Winding numbers -/

/-- The pinned values `2πk`. -/
noncomputable def yk (k : J → ℤ) : J → ℝ := fun i => 2 * π * (k i : ℝ)

/-- Weights of the winding numbers. -/
noncomputable def W (l : S → ℝ) (H : Matrix J J ℝ) (k : J → ℤ) : ℝ :=
  exp (-(yk k ⬝ᵥ H *ᵥ yk k) / 2) * ∏ x, exp (l x * cos (yk k ⬝ᵥ D.e (D.s x)))

omit [Fintype S] in
lemma quad_summable {H : Matrix J J ℝ} (hH : H.PosDef) :
    Summable fun k : J → ℤ => exp (-(yk k ⬝ᵥ H *ᵥ yk k) / 2) := by
  have pi0 := pi_pos
  have h4 : ((2 * π) ^ 2 • H).PosDef := hH.smul (by positivity)
  obtain ⟨_, h5⟩ := summable_quad h4
  refine (h5 0).1.congr fun k => ?_
  have : yk k = (2 * π) • shv k 0 := by funext i; simp [yk, shv]
  rw [this, mulVec_smul, smul_dotProduct, dotProduct_smul, smul_mulVec, dotProduct_smul]
  simp only [smul_eq_mul]; congr 1; ring

lemma W_pos (H : Matrix J J ℝ) (k : J → ℤ) : 0 < D.W l H k := mul_pos (exp_pos _) (prod_pos fun _ _ => exp_pos _)

lemma W_summable (hl : ∀ x, 0 ≤ l x) {H : Matrix J J ℝ} (hH : H.PosDef) : Summable (D.W l H) := by
  refine Summable.of_nonneg_of_le (fun k => (D.W_pos H k).le) (fun k => ?_) ((quad_summable hH).mul_right (∏ x, exp (l x)))
  refine mul_le_mul_of_nonneg_left (Finset.prod_le_prod (fun _ _ => (exp_pos _).le) fun x _ => ?_) (exp_pos _).le
  rw [exp_le_exp]; exact mul_le_of_le_one_right (hl x) (cos_le_one _)

/-- **Duality**: charges of the pins against winding numbers. -/
lemma duality {H : Matrix J J ℝ} (hl : ∀ x, 0 ≤ l x) (hH : H.PosDef) : ∃ C : ℝ, 0 < C ∧ ∀ w : V,
    ∑' x, D.pt l H w x = C * ∑' k, D.W l H k * cos (yk k ⬝ᵥ D.e w) := by
  obtain ⟨C, C0, hC⟩ := poisson_gauss hH
  refine ⟨C, C0, fun w => ?_⟩
  let E : (J → ℤ) → ℝ := fun k => exp (-(yk k ⬝ᵥ H *ᵥ yk k) / 2)
  let P : (S → ℤ) → ℝ := fun q => ∏ i, bes (l i) (q i)
  have sE : Summable E := quad_summable hH
  have sP : Summable P := summable_pi_real fun i => bes_summable (l i)
  have dsum : ∀ (k : J → ℤ) (q : S → ℤ), yk k ⬝ᵥ D.e (chv D.s q) = ∑ i, (q i : ℝ) * (yk k ⬝ᵥ D.e (D.s i)) := fun k q => by
    rw [chv_apply, map_sum, dotProduct_sum]
    exact sum_congr rfl fun i _ => by rw [map_smul, dotProduct_smul, smul_eq_mul]
  let G : (S → ℤ) × (J → ℤ) → ℂ := fun x => (P x.1 : ℂ) * ((E x.2 : ℂ) *
    Complex.exp ((yk x.2 ⬝ᵥ D.e (chv D.s x.1 + w) : ℝ) * Complex.I))
  have sG : Summable G := by
    refine Summable.of_norm ((sP.norm.mul_of_nonneg sE.norm (fun _ => norm_nonneg _) fun _ => norm_nonneg _).congr fun x => ?_)
    simp only [G]
    rw [norm_mul, norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, Complex.norm_real, Complex.norm_real]
  have s1 : ((∑' x, D.pt l H w x : ℝ) : ℂ) = C * ∑' x, G x := by
    rw [(D.pt_summable hl hH w).tsum_prod, sG.tsum_prod, ← tsum_mul_left, Complex.ofReal_tsum]
    refine tsum_congr fun q => ?_
    have e1 : ∑' p, D.pt l H w (q, p) = P q * ∑' p : J → ℤ,
        exp (-(shv p (D.e (chv D.s q + w)) ⬝ᵥ H⁻¹ *ᵥ shv p (D.e (chv D.s q + w))) / 2) := by
      simp only [pt_mk]; exact tsum_mul_left
    have e2 : ∑' k, G (q, k) = (P q : ℂ) * ∑' k : J → ℤ, (E k : ℂ) *
        Complex.exp ((yk k ⬝ᵥ D.e (chv D.s q + w) : ℝ) * Complex.I) := by
      simp only [G]; exact tsum_mul_left
    rw [e1, e2, Complex.ofReal_mul, hC (D.e (chv D.s q + w))]
    exact mul_left_comm _ _ _
  have s2 : ∑' x, G x = ∑' k, ((D.W l H k : ℝ) : ℂ) * Complex.exp ((yk k ⬝ᵥ D.e w : ℝ) * Complex.I) := by
    have sG' : Summable fun x : (J → ℤ) × (S → ℤ) => G x.swap := (Equiv.prodComm _ _).summable_iff.2 sG
    rw [← (Equiv.prodComm (J → ℤ) (S → ℤ)).tsum_eq G]
    change ∑' x : (J → ℤ) × (S → ℤ), G x.swap = _
    rw [sG'.tsum_prod]
    refine tsum_congr fun k => ?_
    have h1 := (pi_series (fun (i : S) (m : ℤ) => (bes (l i) m : ℂ) * Complex.exp ((m * (yk k ⬝ᵥ D.e (D.s i)) : ℝ) * Complex.I))
      fun i => (bes_summable (l i)).norm.congr fun m => by
        rw [norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, Complex.norm_real]).2
    simp only [← bes_series] at h1
    unfold W
    rw [Complex.ofReal_mul, Complex.ofReal_prod, ← h1, mul_right_comm, ← tsum_mul_left]
    refine tsum_congr fun q => ?_
    simp only [G, Prod.swap, P, E]
    rw [prod_mul_distrib, ← Complex.exp_sum, ← sum_mul, ← Complex.ofReal_sum, ← dsum, map_add, dotProduct_add,
      Complex.ofReal_add, add_mul, Complex.exp_add, Complex.ofReal_prod]
    ring
  rw [s2] at s1
  have h3 := congrArg Complex.re s1
  rw [Complex.ofReal_re, Complex.re_ofReal_mul, Complex.re_tsum] at h3
  · rw [h3]; congr 1
    exact tsum_congr fun k => by rw [Complex.re_ofReal_mul, Complex.exp_ofReal_mul_I_re]
  · refine Summable.of_norm ((D.W_summable hl hH).norm.congr fun k => ?_)
    rw [norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one, Complex.norm_real]

/-! ### The lower bound -/

lemma cos_ineq (hl : ∀ x, 0 ≤ l x) {H : Matrix J J ℝ} (hH : H.PosDef) {B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ} (sB : ∀ u w, B u w = B w u)
    (hB : ∀ u ∈ D.N, 0 ≤ B u u) (hE : ∀ u ∈ D.N, ∀ y : J → ℝ, (D.e u ⬝ᵥ y) ^ 2 ≤ B u u * (y ⬝ᵥ H *ᵥ y))
    {w : V} (hw : w ∈ D.N) :
    (∑' k, D.W l H k) * gas D.N B (chv D.s) (fun x => bes (l x)) w ≤
      (∑' k, D.W l H k * cos (yk k ⬝ᵥ D.e w)) * gas D.N B (chv D.s) (fun x => bes (l x)) 0 := by
  obtain ⟨C, C0, dual⟩ := D.duality hl hH
  have key : ∀ t : ℝ, 0 < t → gas D.N (D.cov H) D.jb (fb l (villain t)) 0 * gas D.N B D.jb (fb l (bes 0)) w ≤
      gas D.N (D.cov H) D.jb (fb l (villain t)) w * gas D.N B D.jb (fb l (bes 0)) 0 := fun t ht => by
    refine gas_compare D.N (D.cov H) B (D.cov_symm hH) sB (fun u _ => D.cov_nonneg hH u)
      (fun u hu => D.cov_le hH hE hB hu) D.jb _ _ ?_ ?_ ?_ ?_ ?_ w
    · rintro (x | i) m
      · exact bes_neg _ _
      · simp [fb, villain]
    · rintro (x | i) m <;> exact bes_neg _ _
    · refine summable_pi_real ?_
      rintro (x | i)
      · exact bes_summable _
      · refine (summable_gauss_int ht 0).congr fun m => ?_
        simp only [fb, Sum.elim_inr, villain]; congr 1; ring
    · refine summable_pi_real ?_
      rintro (x | i) <;> exact bes_summable _
    · rintro (x | i)
      · exact bes_dominates (hl x) le_rfl
      · exact dominates_none fun m => (exp_pos _).le
  simp only [gas_unpinned] at key
  have h0 := (D.pins_lim hl hH D.N.zero_mem).mul_const (gas D.N B (chv D.s) (fun x => bes (l x)) w)
  have h1 := (D.pins_lim hl hH hw).mul_const (gas D.N B (chv D.s) (fun x => bes (l x)) 0)
  have h2 := le_of_tendsto_of_tendsto h0 h1 (by filter_upwards [self_mem_nhdsWithin] with t ht using key t ht)
  rw [dual, dual, mul_assoc, mul_assoc] at h2
  have h3 := le_of_mul_le_mul_left h2 C0
  simpa using h3

/-- **T2, abstract form.** -/
theorem pins_lower (hl : ∀ x, 0 ≤ l x) {H : Matrix J J ℝ} (hH : H.PosDef) {B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ} (sB : ∀ u w, B u w = B w u)
    (hB : ∀ u ∈ D.N, 0 ≤ B u u) (hE : ∀ u ∈ D.N, ∀ y : J → ℝ, (D.e u ⬝ᵥ y) ^ 2 ≤ B u u * (y ⬝ᵥ H *ᵥ y))
    {v : V} (hv : v ∈ D.N) :
    (Summable fun k => D.W l H k * (yk k ⬝ᵥ D.e v) ^ 2) ∧
    gas D.N B (chv D.s) (fun x => bes (l x)) 0 * ∑' k, D.W l H k * (yk k ⬝ᵥ D.e v) ^ 2 ≤
      (∑' k, D.W l H k) * gas2 D.N B (chv D.s) (fun x => bes (l x)) v := by
  obtain ⟨g0, hg0⟩ : ∃ g0, g0 = gas D.N B (chv D.s) (fun x => bes (l x)) 0 := ⟨_, rfl⟩
  have sS : Summable fun q : S → ℤ => ∏ x, bes (l x) (q x) := summable_pi_real fun i => bes_summable (l i)
  have pS : ∀ q : S → ℤ, 0 ≤ ∏ x, bes (l x) (q x) := fun q => prod_nonneg fun i _ => bes_nonneg (hl i) _
  have g0p : 0 < g0 := by
    rw [hg0]
    have b0 : ∀ x, 0 < bes (l x) 0 := fun x => by
      rcases (hl x).eq_or_lt with h | h
      · rw [← h, bes_zero]; simp
      · exact bes_pos h 0
    refine ((summable_gas hB (chv D.s) sS 0).of_norm).tsum_pos (fun q => mul_nonneg (pS q) (boltz_nonneg _)) 0 ?_
    refine mul_pos (prod_pos fun i _ => b0 i) ?_
    rw [map_zero, add_zero, boltz, ite_eq_left (Submodule.zero_mem _)]; exact exp_pos _
  have sW := D.W_summable hl hH
  have Wp := fun k => (D.W_pos (l := l) H k).le
  let a : (J → ℤ) → ℝ := fun k => yk k ⬝ᵥ D.e v
  -- finite sums
  have fin : ∀ F : Finset (J → ℤ), g0 * ∑ k ∈ F, D.W l H k * a k ^ 2 ≤
      (∑' k, D.W l H k) * gas2 D.N B (chv D.s) (fun x => bes (l x)) v := by
    intro F
    have q1 : Tendsto (fun ε : ℝ => g0 * ∑ k ∈ F, D.W l H k * (1 / ε ^ 2 * (1 - cos (ε * a k)))) (𝓝[≠] 0)
        (𝓝 (g0 * ∑ k ∈ F, D.W l H k * (a k ^ 2 / 2))) := by
      refine (tendsto_finsetSum _ fun k _ => ?_).const_mul _
      refine Tendsto.const_mul _ ?_
      have c : Continuous fun ε : ℝ => a k ^ 2 / 2 * sinc (ε * a k / 2) ^ 2 := by
        have := continuous_sinc.comp ((continuous_mul_const (a k)).div_const 2)
        exact (this.pow 2).const_mul _
      have := (c.tendsto 0).mono_left (nhdsWithin_le_nhds (s := {0}ᶜ))
      simp only [zero_mul, zero_div, sinc_zero, one_pow, mul_one] at this
      refine this.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with ε hε
      rw [Lat.Tests.cos_quot _ _ hε]
    have q2 := (gas_expansion (N := D.N) sB hB (chv D.s) (f := fun x => bes (l x)) (fun x m => bes_neg _ m) sS hv).const_mul
      (∑' k, D.W l H k)
    have q3 := le_of_tendsto_of_tendsto' q1 q2 fun ε => by
      have c := D.cos_ineq hl hH sB hB hE (w := ε • v) (D.N.smul_mem ε hv)
      have ea : ∀ k, yk k ⬝ᵥ D.e (ε • v) = ε * a k := fun k => by rw [map_smul, dotProduct_smul, smul_eq_mul]
      simp only [ea] at c
      have sc : Summable fun k => D.W l H k * cos (ε * a k) := by
        refine Summable.of_norm_bounded sW fun k => ?_
        rw [norm_mul, Real.norm_of_nonneg (Wp k)]
        exact mul_le_of_le_one_right (Wp k) (abs_cos_le_one _)
      have p1 : ∑ k ∈ F, D.W l H k * (1 - cos (ε * a k)) ≤ ∑' k, D.W l H k - ∑' k, D.W l H k * cos (ε * a k) := by
        rw [← sW.tsum_sub sc]
        refine le_trans (le_of_eq (sum_congr rfl fun k _ => by ring)) ((sW.sub sc).sum_le_tsum F fun k _ => ?_)
        have := mul_le_mul_of_nonneg_left (cos_le_one (ε * a k)) (Wp k)
        linarith
      have p2 : ∑ k ∈ F, D.W l H k * (1 / ε ^ 2 * (1 - cos (ε * a k))) =
          (∑ k ∈ F, D.W l H k * (1 - cos (ε * a k))) / ε ^ 2 := by
        rw [sum_div]; exact sum_congr rfl fun k _ => by ring
      rw [p2, mul_div_assoc', mul_div_assoc']
      refine div_le_div_of_nonneg_right ?_ (sq_nonneg ε)
      rw [← hg0] at c ⊢
      have := mul_le_mul_of_nonneg_left p1 g0p.le
      linarith
    have e : ∑ k ∈ F, D.W l H k * (a k ^ 2 / 2) = (∑ k ∈ F, D.W l H k * a k ^ 2) / 2 := by
      rw [sum_div]; exact sum_congr rfl fun k _ => by ring
    rw [e] at q3; linarith
  have nn : ∀ k, 0 ≤ D.W l H k * a k ^ 2 := fun k => mul_nonneg (Wp k) (sq_nonneg _)
  have s : Summable fun k => D.W l H k * a k ^ 2 := summable_of_sum_le nn fun F => (le_div_iff₀' g0p).2 (fin F)
  refine ⟨s, ?_⟩
  rw [← hg0, ← le_div_iff₀' g0p]
  exact s.tsum_le_of_sum_le fun F => (le_div_iff₀' g0p).2 (fin F)

end PinSys

end Schmid
