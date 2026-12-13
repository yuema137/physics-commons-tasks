"""Ordinary numerical consistency experiment, not continuum certification."""
from pathlib import Path
import json
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'verifier'))
from model import Model

mask=['........','...#....','...##...','........']
results=[]
for refine in (1,2,3):
    m=Model(mask,refine)
    for inertia in (0,5,10):
        x=m.solve(inertia,1);y=m.solve(inertia,-1)
        result={'refinement':refine,'unknowns':m.n,'inertia':inertia,
                'forward_drop':4*float(x[-1]),'reverse_drop':-4*float(y[-1]),
                'diodicity':-float(y[-1])/float(x[-1]),
                'max_residual_forward':float(abs(m.residual(x,inertia,1)).max()),
                'max_residual_reverse':float(abs(m.residual(y,inertia,-1)).max())}
        results.append(result);print(result,flush=True)
        (ROOT/'docs/refinement-results.json').write_text(json.dumps(results,indent=2)+'\n')
