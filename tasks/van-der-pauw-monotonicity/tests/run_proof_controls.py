"""Executed separately: needs the pinned Mathlib/Lean environment."""
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from verifier.check_proof import proof_check

results=[]
control=proof_check(self_test=True)
assert control['valid'] and not control['conjecture_resolved']
results.append(control)
for directory,expected in [('proof_sorry','sorryAx'),
                           ('proof_axiom','inventedMonotonicity'),
                           ('proof_wrong','Type mismatch')]:
    try:
        proof_check(ROOT/'tests'/directory)
    except ValueError as exc:
        reason=str(exc)
        assert expected.lower() in reason.lower(),reason
        results.append({'control':directory,'rejected':True,'reason':reason})
    else:
        raise AssertionError('false proof accepted: '+directory)
print(json.dumps(results,ensure_ascii=False,indent=2))
