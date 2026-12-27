import Schmid.Resistive
import Schmid.MainDef

/-!
# The Main Theorem from Corollary 8.3

`main_of_freeze` : `MainStatement` follows from `RingFreeze d` for all `0 < d < 1`.  This is a conditional statement;
the hypothesis is `ring_freeze_of_dichotomy` (Schmid/RingFreezeProof.lean) together with `energy_dichotomy`.
-/

namespace Schmid

open Filter Topology

theorem main_of_freeze (H : ∀ d : ℝ, 0 < d → d < 1 → Scale.RingFreeze d) (α g M κ : ℝ) (hα : 0 < α) (hg : 0 < g) (hM : 0 < M)
    (hκ : 0 ≤ κ) : MainStatement α g M κ := by
  obtain ⟨r, h1, h2, -⟩ := Lat.parts_one_two hα hg.le hM hκ
  refine ⟨r, h1, h2, fun ha ε hε => ?_, fun ha ε hε => ?_⟩
  · obtain ⟨w₀, w0, h⟩ := Disc.superconducting ha hg hM hκ (H _ (by positivity) ((div_lt_one hα).2 ha)) ε hε
    exact ⟨w₀, w0, fun L hL k hk hw => h L hL k hk hw _ (h1 L hL k hk)⟩
  · obtain ⟨w₀, w0, h⟩ := Lat.resistive hα ha hg.le hM hκ (H α hα ha) ε hε
    exact ⟨w₀, w0, fun L hL k hk hw => h L hL k hk hw _ (h1 L hL k hk)⟩

end Schmid
