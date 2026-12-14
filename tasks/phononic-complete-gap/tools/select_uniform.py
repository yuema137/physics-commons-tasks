#!/usr/bin/env python3
"""Select a family branch; optional receipt matching is provenance, NOT proof authentication."""
import argparse
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'verifier'))
from exact import q,Invalid
from safe_io import read_json,object_hash
from materials import parse_instance
from material_domain import parse_domain
from check_uniform import inside
p=argparse.ArgumentParser();p.add_argument('family_directory',type=Path)
p.add_argument('--domain',type=Path,required=True);p.add_argument('--instance',type=Path,required=True)
p.add_argument('--receipt',type=Path);p.add_argument('--file-bytes',type=int,default=16777216)
a=p.parse_args();domain_data=read_json(a.domain,a.file_bytes);domain=parse_domain(domain_data)
instance=read_json(a.instance,a.file_bytes);parse_instance(instance)
a0,b0=instance['materials']
values=[q(b0['density_kg_m3'])/q(a0['density_kg_m3']),q(b0['young_GPa'])/q(a0['young_GPa']),q(a0['poisson']),q(b0['poisson'])]
if not all(lo<=x<=hi for x,(lo,hi) in zip(values,domain)):raise Invalid('material instance lies outside the proved domain')
root=a.family_directory.resolve();family=read_json(root/'family.json',a.file_bytes,root=root)
node=family['cover']
while 'reference' not in node:
    axis=node['axis'];node=node['left'] if values[axis]<=q(node['split']) else node['right']
matched=False
if a.receipt is not None:
    receipt=read_json(a.receipt,a.file_bytes)
    domain_hash=object_hash({'coordinates':domain_data['coordinates'],'bounds':[[str(v) for v in row] for row in domain]})
    if receipt.get('valid') is not True or receipt.get('domain_sha256')!=domain_hash or receipt.get('family_sha256')!=object_hash(family):
        raise Invalid('family or domain does not match the supplied receipt')
    reference=inside(root,family['references'][node['reference']])
    actual={name:object_hash(read_json(reference/(name+'.json'),a.file_bytes,root=root)) for name in ('instance','structure','certificate')}
    if receipt.get('reference_input_sha256',{}).get(str(node['reference']))!=actual:
        raise Invalid('selected reference does not match the supplied receipt')
    matched=True
print(json.dumps({'status':'selection-only','receipt_inputs_match':matched,
                  'reference':family['references'][node['reference']],
                  'omega_interval':[node['omega_lower'],node['omega_upper']],
                  'proof':'receipt matching alone does not authenticate a proof; use a trusted checker receipt or rerun check_uniform.py'}))
