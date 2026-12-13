import Instance
import PrimaryPoiseuille
namespace Candidate
theorem solution : TeslaInstance.claim := by
  simpa only [TeslaInstance.claim, TeslaInstance.obstacles, div_one] using
    TeslaContinuum.straight_primary_claim
end Candidate
