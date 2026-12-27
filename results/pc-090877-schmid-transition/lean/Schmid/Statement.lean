import Schmid.FromDichotomy
import Schmid.EnergyDichotomy

/-!
# The Main Theorem

The assertion `Schmid.MainStatement`, with a reading guide, is in `Schmid/MainDef.lean`; the model is in `Schmid/Model.lean`.
The proof: Lemma 8.1 (`energy_dichotomy`), Theorem 8.2 and Corollary 8.3 (`ring_freeze_of_dichotomy`), Theorems 9.4 and 9.5
and the ultraviolet limit (`main_of_freeze`).
-/

namespace Schmid

/-- **Main Theorem** (Schmid transition of the resistively shunted junction, imaginary
frequency). -/
theorem main_theorem (α g M κ : ℝ) (hα : 0 < α) (hg : 0 < g) (hM : 0 < M) (hκ : 0 ≤ κ) :
    MainStatement α g M κ := by
  exact main_of_dichotomy (fun _ hd hd1 => Scale.energy_dichotomy hd hd1) α g M κ hα hg hM hκ

end Schmid
