import WeakVelocity
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TeslaContinuum

/-- Subtraction of actual field and derivative maps. This is a test velocity,
not a claim that the nonlinear equations are closed under subtraction. -/
noncomputable def subFlow (f h : Flow) : Flow where
  u := fun z => f.u z-h.u z
  v := fun z => f.v z-h.v z
  pressure := fun z => f.pressure z-h.pressure z
  ux := fun z => f.ux z-h.ux z
  uy := fun z => f.uy z-h.uy z
  vx := fun z => f.vx z-h.vx z
  vy := fun z => f.vy z-h.vy z
  uxx := fun z => f.uxx z-h.uxx z
  uyy := fun z => f.uyy z-h.uyy z
  vxx := fun z => f.vxx z-h.vxx z
  vyy := fun z => f.vyy z-h.vyy z
  px := fun z => f.px z-h.px z
  py := fun z => f.py z-h.py z
  gradient := f.gradient-h.gradient

theorem subFlow_partials (G : Obstacles) (f h : Flow)
    (hf : PartialDerivatives G f) (hh : PartialDerivatives G h) :
    PartialDerivatives G (subFlow f h) := by
  intro z hz
  rcases hf z hz with ⟨fux,fuy,fvx,fvy,fuxx,fuyy,fvxx,fvyy,fpx,fpy⟩
  rcases hh z hz with ⟨hux,huy,hvx,hvy,huxx,huyy,hvxx,hvyy,hpx,hpy⟩
  exact ⟨fux.sub hux, fuy.sub huy, fvx.sub hvx, fvy.sub hvy,
    fuxx.sub huxx, fuyy.sub huyy, fvxx.sub hvxx, fvyy.sub hvyy,
    fpx.sub hpx, fpy.sub hpy⟩

theorem subFlow_continuous_u (f h : Flow)
    (hf : ContinuousOn f.u ClosedStrip) (hh : ContinuousOn h.u ClosedStrip) :
    ContinuousOn (subFlow f h).u ClosedStrip := hf.sub hh

theorem subFlow_continuous_v (f h : Flow)
    (hf : ContinuousOn f.v ClosedStrip) (hh : ContinuousOn h.v ClosedStrip) :
    ContinuousOn (subFlow f h).v ClosedStrip := hf.sub hh

theorem subFlow_wall (f h : Flow)
    (hf : ∀ x : ℝ, f.u (x,0)=0 ∧ f.v (x,0)=0 ∧ f.u (x,2)=0 ∧ f.v (x,2)=0)
    (hh : ∀ x : ℝ, h.u (x,0)=0 ∧ h.v (x,0)=0 ∧ h.u (x,2)=0 ∧ h.v (x,2)=0) :
    ∀ x : ℝ, (subFlow f h).u (x,0)=0 ∧ (subFlow f h).v (x,0)=0 ∧
      (subFlow f h).u (x,2)=0 ∧ (subFlow f h).v (x,2)=0 := by
  intro x
  rcases hf x with ⟨hu0,hv0,hu2,hv2⟩
  rcases hh x with ⟨ku0,kv0,ku2,kv2⟩
  simp [subFlow,hu0,hv0,hu2,hv2,ku0,kv0,ku2,kv2]

theorem subFlow_solid (G : Obstacles) (f h : Flow)
    (hf : ∀ z, Solid G z → f.u z=0 ∧ f.v z=0)
    (hh : ∀ z, Solid G z → h.u z=0 ∧ h.v z=0) :
    ∀ z, Solid G z → (subFlow f h).u z=0 ∧ (subFlow f h).v z=0 := by
  intro z hz
  rcases hf z hz with ⟨hu,hv⟩
  rcases hh z hz with ⟨ku,kv⟩
  simp [subFlow,hu,hv,ku,kv]

theorem integrable_sub_sq {α : Type*} [MeasurableSpace α]
    {μ : MeasureTheory.Measure α} {f h : α → ℝ}
    (hf : MeasureTheory.Integrable f μ) (hh : MeasureTheory.Integrable h μ)
    (hf2 : MeasureTheory.Integrable (fun z => (f z)^2) μ)
    (hh2 : MeasureTheory.Integrable (fun z => (h z)^2) μ) :
    MeasureTheory.Integrable (fun z => (f z-h z)^2) μ := by
  apply ((hf2.add hh2).const_mul 2).mono'
    ((hf.aestronglyMeasurable.sub hh.aestronglyMeasurable).pow 2)
  filter_upwards [] with z
  rw [Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _)]
  change (f z-h z)^2 ≤ 2*((f z)^2+(h z)^2)
  nlinarith [sq_nonneg (f z+h z)]

theorem weakDerivative_sub (G : Obstacles)
    (f h df dh : Point → ℝ) (coordinate : ScalarTest → Point → ℝ)
    (hf : WeakDerivative G f df coordinate)
    (hh : WeakDerivative G h dh coordinate) :
    WeakDerivative G (fun z => f z-h z) (fun z => df z-dh z) coordinate := by
  intro φ
  rcases hf φ with ⟨hfv,hfd,hfe⟩
  rcases hh φ with ⟨hhv,hhd,hhe⟩
  have hval : (fun z => (f z-h z)*coordinate φ z) =
      (fun z => f z*coordinate φ z-h z*coordinate φ z) := by funext z; ring
  have hder : (fun z => (df z-dh z)*φ.value z) =
      (fun z => df z*φ.value z-dh z*φ.value z) := by funext z; ring
  refine ⟨?_,?_,?_⟩
  · rw [hval]
    exact hfv.sub hhv
  · rw [hder]
    exact hfd.sub hhd
  · rw [hval,hder,MeasureTheory.integral_sub hfv hhv,
      MeasureTheory.integral_sub hfd hhd,hfe,hhe]
    ring

theorem admissible_sub (G : Obstacles) (f h : Flow)
    (hf : Admissible G f) (hh : Admissible G h) : Admissible G (subFlow f h) where
  continuous_u := hf.continuous_u.sub hh.continuous_u
  continuous_v := hf.continuous_v.sub hh.continuous_v
  periodic_u := by intro z; simp only [subFlow,hf.periodic_u,hh.periodic_u]
  periodic_v := by intro z; simp only [subFlow,hf.periodic_v,hh.periodic_v]
  bottom_u := by intro x; simp only [subFlow,hf.bottom_u,hh.bottom_u,sub_self]
  bottom_v := by intro x; simp only [subFlow,hf.bottom_v,hh.bottom_v,sub_self]
  top_u := by intro x; simp only [subFlow,hf.top_u,hh.top_u,sub_self]
  top_v := by intro x; simp only [subFlow,hf.top_v,hh.top_v,sub_self]
  solid_u := by intro z hz; simp only [subFlow,hf.solid_u z hz,hh.solid_u z hz,sub_self]
  solid_v := by intro z hz; simp only [subFlow,hf.solid_v z hz,hh.solid_v z hz,sub_self]
  partial_ux := by intro z hz; exact (hf.partial_ux z hz).sub (hh.partial_ux z hz)
  partial_uy := by intro z hz; exact (hf.partial_uy z hz).sub (hh.partial_uy z hz)
  partial_vx := by intro z hz; exact (hf.partial_vx z hz).sub (hh.partial_vx z hz)
  partial_vy := by intro z hz; exact (hf.partial_vy z hz).sub (hh.partial_vy z hz)
  integrable_u := hf.integrable_u.sub hh.integrable_u
  integrable_v := hf.integrable_v.sub hh.integrable_v
  integrable_ux := hf.integrable_ux.sub hh.integrable_ux
  integrable_uy := hf.integrable_uy.sub hh.integrable_uy
  integrable_vx := hf.integrable_vx.sub hh.integrable_vx
  integrable_vy := hf.integrable_vy.sub hh.integrable_vy
  integrable_u_sq := integrable_sub_sq hf.integrable_u hh.integrable_u hf.integrable_u_sq hh.integrable_u_sq
  integrable_v_sq := integrable_sub_sq hf.integrable_v hh.integrable_v hf.integrable_v_sq hh.integrable_v_sq
  integrable_ux_sq := integrable_sub_sq hf.integrable_ux hh.integrable_ux hf.integrable_ux_sq hh.integrable_ux_sq
  integrable_uy_sq := integrable_sub_sq hf.integrable_uy hh.integrable_uy hf.integrable_uy_sq hh.integrable_uy_sq
  integrable_vx_sq := integrable_sub_sq hf.integrable_vx hh.integrable_vx hf.integrable_vx_sq hh.integrable_vx_sq
  integrable_vy_sq := integrable_sub_sq hf.integrable_vy hh.integrable_vy hf.integrable_vy_sq hh.integrable_vy_sq
  divergence := by intro z hz; dsimp [subFlow]; linarith [hf.divergence z hz,hh.divergence z hz]
  weak_ux := weakDerivative_sub G f.u h.u f.ux h.ux ScalarTest.dx hf.weak_ux hh.weak_ux
  weak_uy := weakDerivative_sub G f.u h.u f.uy h.uy ScalarTest.dy hf.weak_uy hh.weak_uy
  weak_vx := weakDerivative_sub G f.v h.v f.vx h.vx ScalarTest.dx hf.weak_vx hh.weak_vx
  weak_vy := weakDerivative_sub G f.v h.v f.vy h.vy ScalarTest.dy hf.weak_vy hh.weak_vy

end TeslaContinuum
