import Mathlib.Probability.Distributions.Gaussian.Multivariate
import Mathlib.Probability.Distributions.Gaussian.HasGaussianLaw.Independence
import Mathlib.Probability.Independence.InfinitePi
import Mathlib.Tactic

/-!
# Reflection positivity of centred Gaussian vectors

`CGauss X C P` : under `P` the vector `X` is centred Gaussian with covariance `C`.

`gaussian_rp` : if `(X₊, X₋)` is centred Gaussian, both halves have covariance `D + Q`, the cross
covariance is `Q`, and `Q`, `D` are positive semidefinite, then `E[f(X₊) f(X₋)] ≥ 0` for every
`f` with `f(X₊) ∈ L²`.  Proof: `(X₊, X₋)` has the law of `(U + Z, U + Z')` with independent
`U ~ N(0,Q)`, `Z, Z' ~ N(0,D)`, so the expectation is `E_U (E_Z f(U+Z))²`.  This replaces the
expansion of the exponential of the cross terms of the action.
-/

namespace Schmid

open MeasureTheory ProbabilityTheory Finset Matrix

/-- `X` is a centred Gaussian vector with covariance `C`. -/
structure CGauss {Ω ι : Type*} [MeasurableSpace Ω] (X : Ω → ι → ℝ) (C : ι → ι → ℝ)
    (P : Measure Ω) : Prop where
  gauss : HasGaussianLaw X P
  mean : ∀ i, ∫ ω, X ω i ∂P = 0
  cov : ∀ i j, ∫ ω, X ω i * X ω j ∂P = C i j

namespace CGauss
variable {Ω Ω' ι : Type*} [MeasurableSpace Ω] [MeasurableSpace Ω'] [Fintype ι]
  {X : Ω → ι → ℝ} {C : ι → ι → ℝ} {P : Measure Ω} {P' : Measure Ω'}

omit [Fintype ι] in
lemma memLp [Finite ι] (h : CGauss X C P) (i : ι) {p : ENNReal} (hp : p ≠ ⊤) :
    MemLp (fun ω => X ω i) p P := by
  have := Fintype.ofFinite ι
  exact (HasGaussianLaw.eval (X := fun i ω => X ω i) h.gauss i).memLp hp

omit [Fintype ι] in
lemma integrable_mul [Finite ι] (h : CGauss X C P) (i j : ι) :
    Integrable (fun ω => X ω i * X ω j) P :=
  (h.memLp i (p := 2) (by norm_num)).integrable_mul (h.memLp j (p := 2) (by norm_num))

lemma lin_mean (h : CGauss X C P) (a : ι → ℝ) : ∫ ω, ∑ i, a i * X ω i ∂P = 0 := by
  have := h.gauss.isProbabilityMeasure
  rw [integral_finsetSum _ fun i _ => ((h.memLp i (p := 1) (by norm_num)).integrable le_rfl).const_mul _]
  simp [integral_const_mul, h.mean]

lemma lin_cov (h : CGauss X C P) (a b : ι → ℝ) :
    ∫ ω, (∑ i, a i * X ω i) * (∑ j, b j * X ω j) ∂P = ∑ i, ∑ j, a i * b j * C i j := by
  have e : ∀ ω, (∑ i, a i * X ω i) * (∑ j, b j * X ω j) =
      ∑ i, ∑ j, a i * b j * (X ω i * X ω j) := fun ω => by
    rw [sum_mul_sum]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring
  simp only [e]
  rw [integral_finsetSum _ fun i _ => integrable_finsetSum _ fun j _ =>
    (h.integrable_mul i j).const_mul _]
  refine sum_congr rfl fun i _ => ?_
  rw [integral_finsetSum _ fun j _ => (h.integrable_mul i j).const_mul _]
  exact sum_congr rfl fun j _ => by rw [integral_const_mul, h.cov]

lemma charFunDual_eq [DecidableEq ι] (h : CGauss X C P) (ℓ : StrongDual ℝ (ι → ℝ)) :
    charFunDual (P.map X) ℓ = Complex.exp
      (-(∑ i, ∑ j, ℓ (Pi.single i 1) * ℓ (Pi.single j 1) * C i j : ℝ) / 2) := by
  have := h.gauss.isProbabilityMeasure
  have e : (⇑ℓ ∘ X) = fun ω => ∑ i, ℓ (Pi.single i 1) * X ω i := by
    funext ω
    have : X ω = ∑ i, X ω i • (Pi.single i 1 : ι → ℝ) := by
      ext j; simp [Finset.sum_apply, Pi.single_apply]
    simp only [Function.comp]
    conv_lhs => rw [this]
    rw [map_sum]; exact sum_congr rfl fun i _ => by rw [map_smul, smul_eq_mul, mul_comm]
  rw [h.gauss.charFunDual_map_eq, e]
  have m0 := h.lin_mean fun i => ℓ (Pi.single i 1)
  have hm : AEMeasurable (fun ω => ∑ i, ℓ (Pi.single i 1) * X ω i) P := by
    rw [← e]; exact ℓ.continuous.measurable.comp_aemeasurable h.gauss.aemeasurable
  rw [variance_of_integral_eq_zero hm m0, m0]
  simp only [sq]
  rw [h.lin_cov]
  congr 1; push_cast; ring

/-- The covariance determines the law. -/
lemma map_eq {Y : Ω' → ι → ℝ} (h : CGauss X C P) (h' : CGauss Y C P') : P.map X = P'.map Y := by
  classical
  have := h.gauss.isGaussian_map; have := h'.gauss.isGaussian_map
  apply Measure.ext_of_charFunDual
  ext ℓ
  rw [h.charFunDual_eq, h'.charFunDual_eq]

omit [Fintype ι] in
lemma reindex [Finite ι] {κ : Type*} [Fintype κ] (h : CGauss X C P) (e : κ → ι) :
    CGauss (fun ω i => X ω (e i)) (fun i j => C (e i) (e j)) P where
  gauss := by
    have := Fintype.ofFinite ι
    exact h.gauss.map_fun (ContinuousLinearMap.pi fun i => ContinuousLinearMap.proj (R := ℝ)
      (φ := fun _ : ι => ℝ) (e i))
  mean i := h.mean (e i)
  cov i j := h.cov (e i) (e j)

/-- Expectations of functions of the vector depend on the covariance only. -/
lemma integral_eq {Y : Ω' → ι → ℝ} (h : CGauss X C P) (h' : CGauss Y C P') {F : (ι → ℝ) → ℝ}
    (hF : Measurable F) : ∫ ω, F (X ω) ∂P = ∫ ω, F (Y ω) ∂P' := by
  rw [← integral_map h.gauss.aemeasurable hF.aestronglyMeasurable, h.map_eq h',
    integral_map h'.gauss.aemeasurable hF.aestronglyMeasurable]

end CGauss

/-- A family of independent standard Gaussian variables. -/
structure IIDStd {Ω κ : Type*} [MeasurableSpace Ω] (ξ : κ → Ω → ℝ) (P : Measure Ω) : Prop where
  meas : ∀ k, Measurable (ξ k)
  indep : iIndepFun ξ P
  law : ∀ k, P.map (ξ k) = gaussianReal 0 1

namespace IIDStd
variable {Ω κ : Type*} [MeasurableSpace Ω] {ξ : κ → Ω → ℝ} {P : Measure Ω}

lemma hasLaw (h : IIDStd ξ P) (k : κ) : HasGaussianLaw (ξ k) P :=
  ⟨by rw [h.law k]; infer_instance⟩

lemma prob (h : IIDStd ξ P) : IsProbabilityMeasure P := h.indep.isProbabilityMeasure

lemma mean (h : IIDStd ξ P) (k : κ) : ∫ ω, ξ k ω ∂P = 0 := by
  have : ∫ x, x ∂(P.map (ξ k)) = ∫ ω, ξ k ω ∂P :=
    integral_map (h.meas k).aemeasurable aestronglyMeasurable_id
  rw [← this, h.law k]; simp

lemma sq (h : IIDStd ξ P) (k : κ) : ∫ ω, ξ k ω * ξ k ω ∂P = 1 := by
  have := h.prob
  have v : Var[ξ k; P] = 1 := by
    have := variance_id_map (X := ξ k) (μ := P) (h.meas k).aemeasurable
    rw [← this, h.law k]; simp
  rw [variance_of_integral_eq_zero (h.meas k).aemeasurable (h.mean k)] at v
  simpa only [pow_two] using v

lemma cov (h : IIDStd ξ P) [DecidableEq κ] (k l : κ) :
    ∫ ω, ξ k ω * ξ l ω ∂P = if k = l then 1 else 0 := by
  split_ifs with hkl
  · subst hkl; exact h.sq k
  · rw [(h.indep.indepFun hkl).integral_fun_mul_eq_mul_integral
      (h.meas k).aestronglyMeasurable (h.meas l).aestronglyMeasurable, h.mean, zero_mul]

lemma memLp (h : IIDStd ξ P) (k : κ) {p : ENNReal} (hp : p ≠ ⊤) : MemLp (ξ k) p P :=
  (h.hasLaw k).memLp hp

/-- Linear forms in independent standard Gaussians. -/
lemma cgauss (h : IIDStd ξ P) {ι : Type*} [Finite ι] (S : Finset κ) (c : ι → κ → ℝ) :
    CGauss (fun ω i => ∑ p ∈ S, c i p * ξ p ω) (fun i j => ∑ p ∈ S, c i p * c j p) P := by
  classical
  have := Fintype.ofFinite ι
  refine ⟨?_, fun i => ?_, fun i j => ?_⟩
  · have h1 : iIndepFun (fun p : S => ξ p) P := h.indep.precomp Subtype.val_injective
    have h2 := iIndepFun.hasGaussianLaw (X := fun p : S => ξ p) (fun p => h.hasLaw p) h1
    have := h2.map_fun (ContinuousLinearMap.pi fun i : ι =>
      ∑ p : S, c i p • ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : S => ℝ) p)
    refine this.congr (Filter.Eventually.of_forall fun ω => ?_)
    ext i
    simp only [ContinuousLinearMap.coe_pi', ContinuousLinearMap.sum_apply,
      ContinuousLinearMap.smul_apply, ContinuousLinearMap.proj_apply, smul_eq_mul]
    exact Finset.sum_coe_sort S fun p => c i p * ξ p ω
  · have := h.prob
    rw [integral_finsetSum _ fun p _ => ((h.memLp p (p := 1) (by norm_num)).integrable le_rfl).const_mul _]
    simp [integral_const_mul, h.mean]
  · have int : ∀ p q, Integrable (fun ω => ξ p ω * ξ q ω) P := fun p q =>
      (h.memLp p (p := 2) (by norm_num)).integrable_mul (h.memLp q (p := 2) (by norm_num))
    have e : ∀ ω, (∑ p ∈ S, c i p * ξ p ω) * (∑ q ∈ S, c j q * ξ q ω) =
        ∑ p ∈ S, ∑ q ∈ S, c i p * c j q * (ξ p ω * ξ q ω) := fun ω => by
      rw [sum_mul_sum]
      exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring
    simp only [e]
    rw [integral_finsetSum _ fun p _ => integrable_finsetSum _ fun q _ => (int p q).const_mul _]
    refine sum_congr rfl fun p hp => ?_
    rw [integral_finsetSum _ fun q _ => (int p q).const_mul _]
    simp only [integral_const_mul, h.cov, mul_ite, mul_one, mul_zero]
    rw [sum_ite_eq, ite_eq_left hp]

end IIDStd

section RP
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The centred Gaussian measure with covariance `Q`, as a vector. -/
lemma cgauss_mv {Q : Matrix ι ι ℝ} (hQ : Q.PosSemidef) :
    CGauss (fun (x : EuclideanSpace ℝ ι) i => x i) (fun i j => Q i j) (multivariateGaussian 0 Q) where
  gauss := (IsGaussian.hasGaussianLaw_id (μ := multivariateGaussian (0 : EuclideanSpace ℝ ι) Q)).map_fun
    (EuclideanSpace.equiv ι ℝ).toContinuousLinearMap
  mean i := by
    have h0 : ∫ x, x ∂(multivariateGaussian (0 : EuclideanSpace ℝ ι) Q) = 0 := by simp
    have := (EuclideanSpace.proj i : EuclideanSpace ℝ ι →L[ℝ] ℝ).integral_comp_comm
      (IsGaussian.integrable_id (μ := multivariateGaussian (0 : EuclideanSpace ℝ ι) Q))
    simp only [id] at this
    rw [h0, map_zero] at this
    exact this
  cov i j := by
    have hm : ∀ i, MemLp (fun x : EuclideanSpace ℝ ι => x i) 2 (multivariateGaussian 0 Q) := fun i =>
      (IsGaussian.memLp_two_id (μ := multivariateGaussian (0 : EuclideanSpace ℝ ι) Q)).continuousLinearMap_comp
        (EuclideanSpace.proj i : EuclideanSpace ℝ ι →L[ℝ] ℝ)
    have hz : ∀ i, ∫ x, x i ∂(multivariateGaussian (0 : EuclideanSpace ℝ ι) Q) = 0 := fun i => by
      have h0 : ∫ x, x ∂(multivariateGaussian (0 : EuclideanSpace ℝ ι) Q) = 0 := by simp
      have := (EuclideanSpace.proj i : EuclideanSpace ℝ ι →L[ℝ] ℝ).integral_comp_comm
        (IsGaussian.integrable_id (μ := multivariateGaussian (0 : EuclideanSpace ℝ ι) Q))
      simp only [id] at this
      rw [h0, map_zero] at this
      exact this
    have := covariance_eval_multivariateGaussian (μ := 0) hQ i j
    rw [covariance_eq_sub (hm i) (hm j), hz, zero_mul, sub_zero] at this
    exact this

/-- The comparison vector `(U + Z, U + Z')`. -/
lemma cgauss_split {Q D : Matrix ι ι ℝ} (hQ : Q.PosSemidef) (hD : D.PosSemidef) :
    CGauss (fun (v : EuclideanSpace ℝ ι × EuclideanSpace ℝ ι × EuclideanSpace ℝ ι) =>
        Sum.elim (fun i => v.1 i + v.2.1 i) (fun i => v.1 i + v.2.2 i))
      (fun a b => Matrix.fromBlocks (Q + D) Q Q (Q + D) a b)
      ((multivariateGaussian 0 Q).prod ((multivariateGaussian 0 D).prod (multivariateGaussian 0 D))) := by
  set γ := multivariateGaussian (0 : EuclideanSpace ℝ ι) Q
  set δ := multivariateGaussian (0 : EuclideanSpace ℝ ι) D
  have gQ := cgauss_mv hQ; have gD := cgauss_mv hD
  have mpU : MeasurePreserving (fun v : EuclideanSpace ℝ ι × EuclideanSpace ℝ ι × EuclideanSpace ℝ ι
      => v.1) (γ.prod (δ.prod δ)) γ := measurePreserving_fst
  have mpZ : MeasurePreserving (fun v : EuclideanSpace ℝ ι × EuclideanSpace ℝ ι × EuclideanSpace ℝ ι
      => v.2.1) (γ.prod (δ.prod δ)) δ := measurePreserving_fst.comp measurePreserving_snd
  have mpZ' : MeasurePreserving (fun v : EuclideanSpace ℝ ι × EuclideanSpace ℝ ι × EuclideanSpace ℝ ι
      => v.2.2) (γ.prod (δ.prod δ)) δ := measurePreserving_snd.comp measurePreserving_snd
  have cm : ∀ i : ι, Measurable fun x : EuclideanSpace ℝ ι => x i := fun i => by fun_prop
  -- transfer of first and second moments
  have tr : ∀ {π : EuclideanSpace ℝ ι × EuclideanSpace ℝ ι × EuclideanSpace ℝ ι → EuclideanSpace ℝ ι}
      {μ : Measure (EuclideanSpace ℝ ι)}, MeasurePreserving π (γ.prod (δ.prod δ)) μ →
      ∀ {f : EuclideanSpace ℝ ι → ℝ}, Measurable f →
      ∫ v, f (π v) ∂(γ.prod (δ.prod δ)) = ∫ x, f x ∂μ := by
    intro π μ hπ f hf
    rw [← hπ.map_eq, integral_map hπ.measurable.aemeasurable hf.aestronglyMeasurable]
  have L2 : ∀ {π : EuclideanSpace ℝ ι × EuclideanSpace ℝ ι × EuclideanSpace ℝ ι → EuclideanSpace ℝ ι}
      {R : Matrix ι ι ℝ}, R.PosSemidef →
      MeasurePreserving π (γ.prod (δ.prod δ)) (multivariateGaussian 0 R) →
      ∀ i, MemLp (fun v => π v i) 2 (γ.prod (δ.prod δ)) := fun hR hπ i =>
    ((cgauss_mv hR).memLp i (p := 2) (by norm_num)).comp_measurePreserving hπ
  have uL := L2 hQ mpU; have zL := L2 hD mpZ; have zL' := L2 hD mpZ'
  have I1 : ∀ {f : EuclideanSpace ℝ ι × EuclideanSpace ℝ ι × EuclideanSpace ℝ ι → ℝ},
      MemLp f 2 (γ.prod (δ.prod δ)) → Integrable f (γ.prod (δ.prod δ)) := fun h =>
    h.integrable (by norm_num)
  have mU : ∀ i, ∫ v, v.1 i ∂(γ.prod (δ.prod δ)) = 0 := fun i => by
    rw [tr mpU (cm i)]; exact gQ.mean i
  have mZ : ∀ i, ∫ v, v.2.1 i ∂(γ.prod (δ.prod δ)) = 0 := fun i => by
    rw [tr mpZ (cm i)]; exact gD.mean i
  have mZ' : ∀ i, ∫ v, v.2.2 i ∂(γ.prod (δ.prod δ)) = 0 := fun i => by
    rw [tr mpZ' (cm i)]; exact gD.mean i
  have UU : ∀ i j, ∫ v, v.1 i * v.1 j ∂(γ.prod (δ.prod δ)) = Q i j := fun i j => by
    rw [tr mpU (f := fun x => x i * x j) ((cm i).mul (cm j))]; exact gQ.cov i j
  have ZZ : ∀ i j, ∫ v, v.2.1 i * v.2.1 j ∂(γ.prod (δ.prod δ)) = D i j := fun i j => by
    rw [tr mpZ (f := fun x => x i * x j) ((cm i).mul (cm j))]; exact gD.cov i j
  have ZZ' : ∀ i j, ∫ v, v.2.2 i * v.2.2 j ∂(γ.prod (δ.prod δ)) = D i j := fun i j => by
    rw [tr mpZ' (f := fun x => x i * x j) ((cm i).mul (cm j))]; exact gD.cov i j
  have UZ : ∀ i j, ∫ v, v.1 i * v.2.1 j ∂(γ.prod (δ.prod δ)) = 0 := fun i j => by
    rw [integral_prod_mul (μ := γ) (ν := δ.prod δ) (fun x : EuclideanSpace ℝ ι => x i)
      (fun y : EuclideanSpace ℝ ι × EuclideanSpace ℝ ι => y.1 j), gQ.mean i, zero_mul]
  have UZ' : ∀ i j, ∫ v, v.1 i * v.2.2 j ∂(γ.prod (δ.prod δ)) = 0 := fun i j => by
    rw [integral_prod_mul (μ := γ) (ν := δ.prod δ) (fun x : EuclideanSpace ℝ ι => x i)
      (fun y : EuclideanSpace ℝ ι × EuclideanSpace ℝ ι => y.2 j), gQ.mean i, zero_mul]
  have ZW : ∀ i j, ∫ v, v.2.1 i * v.2.2 j ∂(γ.prod (δ.prod δ)) = 0 := fun i j => by
    have h1 := integral_prod_mul (μ := γ) (ν := δ.prod δ) (fun _ : EuclideanSpace ℝ ι => (1:ℝ))
      (fun y : EuclideanSpace ℝ ι × EuclideanSpace ℝ ι => y.1 i * y.2 j)
    simp only [one_mul] at h1
    rw [h1, integral_prod_mul (μ := δ) (ν := δ) (fun x : EuclideanSpace ℝ ι => x i)
      (fun x : EuclideanSpace ℝ ι => x j), gD.mean i, zero_mul, mul_zero]
  -- second moments of sums
  have S : ∀ {a b c d : EuclideanSpace ℝ ι × EuclideanSpace ℝ ι × EuclideanSpace ℝ ι → ℝ},
      MemLp a 2 (γ.prod (δ.prod δ)) → MemLp b 2 (γ.prod (δ.prod δ)) →
      MemLp c 2 (γ.prod (δ.prod δ)) → MemLp d 2 (γ.prod (δ.prod δ)) →
      ∫ v, (a v + b v) * (c v + d v) ∂(γ.prod (δ.prod δ)) =
        ∫ v, a v * c v ∂(γ.prod (δ.prod δ)) + ∫ v, a v * d v ∂(γ.prod (δ.prod δ)) +
        (∫ v, c v * b v ∂(γ.prod (δ.prod δ)) + ∫ v, b v * d v ∂(γ.prod (δ.prod δ))) := by
    intro a b c d ha hb hc hd
    have i1 : Integrable (fun v => a v * c v) (γ.prod (δ.prod δ)) := ha.integrable_mul hc
    have i2 : Integrable (fun v => a v * d v) (γ.prod (δ.prod δ)) := ha.integrable_mul hd
    have i3 : Integrable (fun v => c v * b v) (γ.prod (δ.prod δ)) := hc.integrable_mul hb
    have i4 : Integrable (fun v => b v * d v) (γ.prod (δ.prod δ)) := hb.integrable_mul hd
    have i5 : Integrable (fun v => a v * c v + a v * d v) (γ.prod (δ.prod δ)) := i1.add i2
    have i6 : Integrable (fun v => c v * b v + b v * d v) (γ.prod (δ.prod δ)) := i3.add i4
    rw [← integral_add i1 i2, ← integral_add i3 i4, ← integral_add i5 i6]
    exact integral_congr_ae (Filter.Eventually.of_forall fun v => by simp only []; ring)
  refine ⟨?_, ?_, ?_⟩
  · let e := fun i : ι => (EuclideanSpace.proj i : EuclideanSpace ℝ ι →L[ℝ] ℝ)
    let E := EuclideanSpace ℝ ι
    let p1 : E × E × E →L[ℝ] E := ContinuousLinearMap.fst ℝ E (E × E)
    let p2 : E × E × E →L[ℝ] E × E := ContinuousLinearMap.snd ℝ E (E × E)
    let p3 : E × E × E →L[ℝ] E := (ContinuousLinearMap.fst ℝ E E).comp p2
    let p4 : E × E × E →L[ℝ] E := (ContinuousLinearMap.snd ℝ E E).comp p2
    let T : E × E × E →L[ℝ] (ι ⊕ ι → ℝ) := ContinuousLinearMap.pi (Sum.elim
        (fun i => (e i).comp p1 + (e i).comp p3) (fun i => (e i).comp p1 + (e i).comp p4))
    have := (IsGaussian.hasGaussianLaw_id (μ := γ.prod (δ.prod δ))).map_fun T
    refine this.congr (Filter.Eventually.of_forall fun v => ?_)
    ext (i | i) <;> simp [T, e, p1, p2, p3, p4]
  · rintro (i | i)
    · simp only [Sum.elim_inl]; rw [integral_add (I1 (uL i)) (I1 (zL i)), mU, mZ, add_zero]
    · simp only [Sum.elim_inr]; rw [integral_add (I1 (uL i)) (I1 (zL' i)), mU, mZ', add_zero]
  · rintro (i | i) (j | j)
    · simp only [Sum.elim_inl]
      rw [S (uL i) (zL i) (uL j) (zL j), UU, UZ, UZ, ZZ]; simp
    · simp only [Sum.elim_inl, Sum.elim_inr]
      rw [S (uL i) (zL i) (uL j) (zL' j), UU, UZ, UZ', ZW]; simp
    · simp only [Sum.elim_inl, Sum.elim_inr]
      rw [S (uL i) (zL' i) (uL j) (zL j), UU, UZ, UZ']
      have : ∫ v, v.2.2 i * v.2.1 j ∂(γ.prod (δ.prod δ)) = 0 := by
        rw [← ZW j i]; exact integral_congr_ae (Filter.Eventually.of_forall fun v => mul_comm _ _)
      rw [this]; simp
    · simp only [Sum.elim_inr]
      rw [S (uL i) (zL' i) (uL j) (zL' j), UU, UZ', UZ', ZZ']; simp

/-- **Reflection positivity of a centred Gaussian vector.** -/
theorem gaussian_rp {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} {X : Ω → ι ⊕ ι → ℝ}
    {Q D : Matrix ι ι ℝ} (hQ : Q.PosSemidef) (hD : D.PosSemidef)
    (hX : CGauss X (fun a b => Matrix.fromBlocks (Q + D) Q Q (Q + D) a b) P)
    {f : (ι → ℝ) → ℝ} (hf : Measurable f) (h2 : MemLp (fun ω => f fun i => X ω (Sum.inl i)) 2 P) :
    0 ≤ ∫ ω, f (fun i => X ω (Sum.inl i)) * f (fun i => X ω (Sum.inr i)) ∂P := by
  have hV := cgauss_split hQ hD
  set γ := multivariateGaussian (0 : EuclideanSpace ℝ ι) Q
  set δ := multivariateGaussian (0 : EuclideanSpace ℝ ι) D
  set V := (fun (v : EuclideanSpace ℝ ι × EuclideanSpace ℝ ι × EuclideanSpace ℝ ι) =>
        Sum.elim (fun i => v.1 i + v.2.1 i) (fun i => v.1 i + v.2.2 i)) with hVdef
  have m1 : Measurable fun x : ι ⊕ ι → ℝ => f fun i => x (Sum.inl i) :=
    hf.comp (measurable_pi_lambda _ fun i => measurable_pi_apply _)
  have m2 : Measurable fun x : ι ⊕ ι → ℝ => f fun i => x (Sum.inr i) :=
    hf.comp (measurable_pi_lambda _ fun i => measurable_pi_apply _)
  have tr2 : ∀ {F : (ι ⊕ ι → ℝ) → ℝ}, Measurable F → MemLp (fun ω => F (X ω)) 2 P →
      MemLp (fun v => F (V v)) 2 (γ.prod (δ.prod δ)) := fun {F} hF h => by
    have := (memLp_map_measure_iff (μ := P) (p := 2) hF.aestronglyMeasurable hX.gauss.aemeasurable).2 h
    rw [hX.map_eq hV] at this
    exact (memLp_map_measure_iff hF.aestronglyMeasurable hV.gauss.aemeasurable).1 this
  have L1 := tr2 m1 h2
  -- the other half has the same law
  have swap : MeasurePreserving (fun v : EuclideanSpace ℝ ι × EuclideanSpace ℝ ι × EuclideanSpace ℝ ι
      => (v.1, v.2.2, v.2.1)) (γ.prod (δ.prod δ)) (γ.prod (δ.prod δ)) :=
    (MeasurePreserving.id γ).prod (Measure.measurePreserving_swap (μ := δ) (ν := δ))
  have L2 : MemLp (fun v => f fun i => V v (Sum.inr i)) 2 (γ.prod (δ.prod δ)) :=
    L1.comp_measurePreserving swap
  rw [hX.integral_eq hV (F := fun x => f (fun i => x (Sum.inl i)) * f (fun i => x (Sum.inr i)))
    (m1.mul m2)]
  have int : Integrable (fun v => f (fun i => V v (Sum.inl i)) * f (fun i => V v (Sum.inr i)))
    (γ.prod (δ.prod δ)) := L1.integrable_mul L2
  rw [integral_prod _ int]
  refine integral_nonneg fun u => ?_
  simp only [hVdef, Sum.elim_inl, Sum.elim_inr]
  rw [integral_prod_mul (μ := δ) (ν := δ) (fun z : EuclideanSpace ℝ ι => f fun i => u i + z i)
    (fun z : EuclideanSpace ℝ ι => f fun i => u i + z i)]
  exact mul_self_nonneg _

end RP
end Schmid
