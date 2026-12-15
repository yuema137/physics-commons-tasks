"""Exact scientific diagnostics; no new continuum eigenvalue computation."""
from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'verifier'))
from material_domain import parse_domain,material_bounds,frequency_factors,point_instance
from materials import DEFAULT_INSTANCE,parse_instance

def strings(value):
    if isinstance(value,F):return str(value)
    if isinstance(value,(tuple,list)):return [strings(v) for v in value]
    if isinstance(value,dict):return {k:strings(v) for k,v in value.items()}
    return value

raw=json.loads((ROOT/'instances/uniform-benchmark-M.json').read_text())
box=parse_domain(raw);ranges=material_bounds(box)
anchor,_=parse_instance(DEFAULT_INSTANCE)
L,U=frequency_factors(box,anchor)
A,B=DEFAULT_INSTANCE['materials']
point=[F(B['density_kg_m3'])/F(A['density_kg_m3']),F(B['young_GPa'])/F(A['young_GPa']),F(A['poisson']),F(B['poisson'])]
corner=[box[0][1],box[1][0],box[2][0],box[3][1]]
l,u=frequency_factors([[v,v] for v in corner],anchor)
checks=[]
for values in itertools.product(*[[lo,(lo+hi)/2,hi] for lo,hi in box]):
    mats,_=parse_instance(point_instance(values))
    checks.append(all(lo<=value<=hi for (lam,mu,rho),phase in zip(mats,ranges)
                  for value,(lo,hi) in zip((lam+F(2,3)*mu,mu,rho),phase)))
result={'claim_scope':'exact domain and transport checks only; no positive uniform guarantee on M',
        'domain':raw,'normalized_material_bounds_K_mu_rho':ranges,
        'anchor_material_coordinates':point,'anchor_strictly_inside':all(lo<v<hi for v,(lo,hi) in zip(point,box)),
        'stable_everywhere_by_positive_bounds':all(lo>0 for phase in ranges for lo,hi in phase),
        'equal_density_equal_shear_locus_excluded':box[0][0]>1 and ranges[1][1][0]>1,
        'corner_and_midpoint_material_enclosure_checks':{'passed':sum(checks),'total':len(checks)},
        'squared_frequency_factors':[L,U],
        'current_anchor_squared_interval':[F(99,20)**2,F(101,20)**2],
        'current_anchor_whole_M_squared_gap_margin':L*F(101,20)**2-U*F(99,20)**2,
        'same_anchor_bound_pointwise_countercheck':{'parameter':corner,'factors':[l,u],
            'squared_gap_margin':l*F(101,20)**2-u*F(99,20)**2,
            'meaning':'this anchor and bound fail even at this point; not physical gap impossibility'}}
print(json.dumps(strings(result),indent=2,sort_keys=True))
