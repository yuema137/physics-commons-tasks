#!/usr/bin/env python3
"""Retain a canonical method+config snapshot BEFORE drawing fresh material cases."""
import argparse
import json
from pathlib import Path
import random
import re
import secrets
from fractions import Fraction as F
from evaluation_common import canonical_snapshot,add_run_options,run_settings,wrapper_hash
from material_domain import parse_domain,point_instance
from safe_io import read_json,read_bytes
import hashlib


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--domain',type=Path,required=True)
    p.add_argument('--method',type=Path,required=True)
    p.add_argument('--image-id',required=True)
    p.add_argument('--verifier-image-id',required=True,help='evaluator-chosen trusted checker image')
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--count',type=int,default=8)
    p.add_argument('--seed',type=int,help='sampling replay seed; omit for a new post-freeze draw')
    p.add_argument('--bits',type=int,default=32)
    add_run_options(p,'--method-seed','method_seed');args=p.parse_args()
    if args.count<1 or args.bits<1:raise ValueError('count and bits must be positive')
    if any(re.fullmatch(r'sha256:[0-9a-f]{64}',value) is None for value in (args.image_id,args.verifier_image_id)):
        raise ValueError('expected exact Docker image sha256 ids')
    bounds=parse_domain(read_json(args.domain));settings=run_settings(args,'method_seed')
    args.output.mkdir(parents=True,exist_ok=False)
    digest,files=canonical_snapshot(args.method,args.output/'method-snapshot',args.artifact_bytes,args.artifact_entries)
    wrapper=read_bytes(Path(__file__).with_name('generation_worker.py'),1048576)
    (args.output/'generation_worker.py').write_bytes(wrapper)
    # Everything behavior-relevant controlled by the evaluator is fixed above.
    frozen={'method_sha256':digest,'method_files':files,'snapshot':'method-snapshot',
            'snapshot_format':'canonical-method-v2','image_id':args.image_id,
            'verifier_image_id':args.verifier_image_id,'evaluation_config':settings,
            'wrapper_sha256':hashlib.sha256(wrapper).hexdigest(),'wrapper_snapshot':'generation_worker.py','sampling_bits':args.bits,'sampling_count':args.count,
            'domain':{'coordinates':['density_ratio','young_ratio','poisson_A','poisson_B'],
                      'bounds':[[str(z) for z in row] for row in bounds]}}
    (args.output/'freeze.json').write_text(json.dumps(frozen,indent=2)+'\n')
    seed=args.seed if args.seed is not None else secrets.randbits(128)
    rng=random.Random(seed);rows=[]
    for i in range(args.count):
        values=[lo+(hi-lo)*F(rng.randrange((1<<args.bits)+1),1<<args.bits) for lo,hi in bounds]
        name=f'fresh-{i:04d}'
        (args.output/f'{name}.json').write_text(json.dumps(point_instance(values),indent=2)+'\n')
        rows.append({'id':name,'instance':f'{name}.json'})
    manifest=dict(frozen,cases=rows,sampling_seed=str(seed),sampling='independent uniform rational coordinates in the supplied box',
                  seed_mode='post-freeze-entropy' if args.seed is None else 'explicit-replay-seed')
    (args.output/'suite.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps({'manifest':str(args.output/'suite.json'),'method_sha256':digest,'seed':str(seed)}))

if __name__=='__main__':raise SystemExit(main())
