#!/usr/bin/env python3
"""Prove a piecewise design guarantee on EVERY real point in a material domain."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
from exact import Budget,Invalid,Unresolved,q
from check import verify,integer,no_duplicates
from materials import parse_instance
from material_domain import parse_domain,frequency_factors
from safe_io import read_json, environment_receipt, object_hash

DEFAULT_SECONDS = 240
DEFAULT_WORK = 20000000000


def inside(root,relative):
    if type(relative) is not str:raise Invalid('reference path must be a string')
    path=root/relative
    try:parts=path.relative_to(root).parts
    except ValueError:raise Invalid('reference must remain inside the submitted family directory')
    if any(part=='..' for part in parts):raise Invalid('reference must remain inside the submitted family directory')
    # Preserve the lexical path for the anchored no-follow descriptor walk.
    return path



def verify_uniform(domain,family,root,budget,file_bytes=16777216):
    box=parse_domain(domain)
    if type(family) is not dict or set(family)!={'references','cover'}:
        raise Invalid('family requires only references and cover')
    refs=family['references']
    if type(refs) is not list:raise Invalid('references must be a list')
    root=root.resolve();cache={};leaves=[];reference_hashes={}
    stack=[(family['cover'],box)]
    while stack:
        node,current=stack.pop();budget.tick()
        if type(node) is not dict:raise Invalid('cover node must be an object')
        if 'reference' not in node:
            if set(node)!={'axis','split','left','right'}:raise Invalid('invalid parameter partition node')
            axis=integer(node['axis']);split=q(node['split'])
            if axis>=4 or not current[axis][0]<split<current[axis][1]:
                raise Invalid('parameter split must be strictly inside the selected interval')
            left,right=[r[:] for r in current],[r[:] for r in current]
            left[axis][1]=split;right[axis][0]=split
            stack.extend([(node['right'],right),(node['left'],left)])
            continue
        if set(node)!={'reference','omega_lower','omega_upper'}:raise Invalid('invalid family leaf')
        index=integer(node['reference'])
        if index>=len(refs):raise Invalid('unknown reference index')
        if index not in cache:
            directory=inside(root,refs[index])
            instance=read_json(inside(root,str(directory.relative_to(root)/'instance.json')),file_bytes,root=root)
            structure=read_json(inside(root,str(directory.relative_to(root)/'structure.json')),file_bytes,root=root)
            certificate=read_json(inside(root,str(directory.relative_to(root)/'certificate.json')),file_bytes,root=root)
            result=verify(structure,certificate,budget,instance)
            if result.get('valid') is not True or 'omega_interval' not in result:
                raise Invalid('family reference must certify a positive complete gap')
            mats,_=parse_instance(instance)
            cache[index]=(result,mats)
            reference_hashes[str(index)]={"instance":object_hash(instance),"structure":object_hash(structure),"certificate":object_hash(certificate)}
        result,mats=cache[index]
        a0,b0=map(q,result['omega_interval'])
        a,b=q(node['omega_lower']),q(node['omega_upper'])
        if not 0<a<b:raise Invalid('each family leaf must claim a positive interval')
        lower,upper=frequency_factors(current,mats)
        if upper*a0*a0>a*a or lower*b0*b0<b*b:
            raise Invalid('material-parameter transport does not guarantee the claimed gap throughout this leaf')
        leaves.append({'bounds':[[str(x) for x in row] for row in current],
                       'reference':index,'omega_interval':[str(a),str(b)],
                       'relative_gap':str(2*(b-a)/(b+a)),
                       'squared_frequency_factors':[str(lower),str(upper)]})
    if not leaves:raise Invalid('empty parameter cover')
    fingerprint=object_hash({'coordinates':domain['coordinates'],
        'bounds':[[str(v) for v in row] for row in box]})
    return {'valid':True,'claim':'uniform-certified-gap-for-every-real-parameter-in-domain',
            'domain_sha256':fingerprint,'uniform_relative_gap':str(min(q(row['relative_gap']) for row in leaves)),
            'leaves':leaves,'verified_references':{str(i):r for i,(r,m) in cache.items()},
            'selector':'at a split choose left for coordinate<=split, right otherwise',
            'work_units':budget.used,'family_sha256':object_hash(family),
            'reference_input_sha256':reference_hashes,'verifier_environment':environment_receipt(),
            'verifier_sources':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(Path(__file__).resolve().parent.glob('*.py'))}}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('family_directory',type=Path)
    p.add_argument('--domain',type=Path,required=True)
    p.add_argument('--seconds',type=float,default=DEFAULT_SECONDS)
    p.add_argument('--work',type=int,default=DEFAULT_WORK)
    p.add_argument('--file-bytes',type=int,default=16777216)
    args=p.parse_args();budget=Budget(args.seconds,args.work)
    try:
        domain=read_json(args.domain,args.file_bytes)
        family=read_json(args.family_directory/'family.json',args.file_bytes,root=args.family_directory)
        result=verify_uniform(domain,family,args.family_directory,budget,args.file_bytes)
    except (Unresolved,RecursionError,MemoryError) as e:
        result={'valid':None,'status':'inconclusive','reason':str(e)}
    except (Invalid,ValueError,KeyError,TypeError,IndexError,OSError) as e:
        result={'valid':False,'status':'invalid-certificate','reason':str(e)}
    print(json.dumps(result,sort_keys=True))
    return 0 if result.get('valid') is True else (2 if result.get('valid') is None else 1)

if __name__=='__main__':raise SystemExit(main())
