import Instance
import Poiseuille
namespace Candidate
-- Deliberate negative control: endpoint equations alone do not prove the branch.
theorem solution : TeslaInstance.claim := by
  exact TeslaContinuum.straightClaim 10 (by norm_num)
end Candidate
