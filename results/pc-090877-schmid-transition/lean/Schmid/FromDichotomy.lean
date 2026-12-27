import Schmid.FromFreeze
import Schmid.RingFreezeProof

/-!
# The Main Theorem from Lemma 8.1

`main_of_dichotomy` : `MainStatement` follows from `EnergyDichotomy d` for all `0 < d < 1`.
-/

namespace Schmid

theorem main_of_dichotomy (H : ∀ d : ℝ, 0 < d → d < 1 → Scale.EnergyDichotomy d) (α g M κ : ℝ) (hα : 0 < α) (hg : 0 < g)
    (hM : 0 < M) (hκ : 0 ≤ κ) : MainStatement α g M κ :=
  main_of_freeze (fun _ hd hd1 => Scale.ring_freeze_of_dichotomy H hd hd1) α g M κ hα hg hM hκ

end Schmid
