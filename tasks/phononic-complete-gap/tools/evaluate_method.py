#!/usr/bin/env python3
"""Bounded offline generation and SEPARATELY trusted container verification."""
import argparse
import base64
import hashlib
import json
import math
import os
from pathlib import Path
import selectors
import subprocess
import sys
import time
import uuid
from evaluation_common import (ROOT,artifact_hash,canonical_snapshot,load_suite,
                               add_run_options,run_settings,wrapper_hash)
from safe_io import read_json,decode_json,read_bytes
from exact import Unresolved

ALLOWED=('structure.json','certificate.json','outcome.json')


def bounded_process(command,seconds,byte_limit):
    """Drain a capped stream without buffering unlimited Docker output."""
    start=time.monotonic();process=subprocess.Popen(command,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    selector=selectors.DefaultSelector();selector.register(process.stdout,selectors.EVENT_READ)
    chunks=[];size=0;status='completed'
    try:
        while True:
            remaining=seconds-(time.monotonic()-start)
            if remaining<=0:status='timeout';break
            if not selector.select(min(remaining,.1)):continue
            chunk=os.read(process.stdout.fileno(),65536)
            if not chunk:break
            size+=len(chunk)
            if size>byte_limit:status='stream-limit';break
            chunks.append(chunk)
        if status=='completed':
            try:process.wait(timeout=max(.001,seconds-(time.monotonic()-start)))
            except subprocess.TimeoutExpired:status='timeout'
    finally:
        selector.close();process.stdout.close()
        if process.poll() is None:process.kill()
        process.wait()
    return {'status':status,'returncode':process.returncode,'stdout':b''.join(chunks),
            'seconds':time.monotonic()-start}


def inspect_image(value):
    result=bounded_process(['docker','image','inspect',value],30,1048576)
    if result['status']!='completed' or result['returncode']!=0:raise ValueError('local container image could not be inspected')
    image=decode_json(result['stdout'])[0]
    if image.get('Config',{}).get('Volumes'):
        raise ValueError('evaluation images must not declare anonymous writable VOLUMEs')
    return image['Id']


def cleanup_container(name,creation_uncertain=False):
    errors=[];remove=None;query=None
    try:remove=bounded_process(['docker','rm','-f',name],15,4096)
    except OSError as e:errors.append(str(e))
    try:query=bounded_process(['docker','ps','-aq','--filter',f'name=^/{name}$'],15,4096)
    except OSError as e:errors.append(str(e))
    absent=(query is not None and query['status']=='completed' and query['returncode']==0 and not query['stdout'].strip())
    # A timed-out create request may complete later at the daemon. Do not
    # interpret an immediately empty query as proof that no create is pending.
    return {'container_name':name,'confirmed':absent and not creation_uncertain,'creation_uncertain':creation_uncertain,
            'remove_status':remove['status'] if remove else 'unavailable',
            'remove_returncode':remove['returncode'] if remove else None,'errors':errors}


def container_run(create,seconds,limit):
    name=create[create.index('--name')+1];creation_uncertain=True
    result={'status':'launch-error','returncode':None,'stdout':b'','seconds':0}
    try:
        made=bounded_process(create,30,4096)
        if made['status']!='completed':
            creation_uncertain=True;result.update(status='creation-'+made['status'])
        elif made['returncode']!=0:result.update(status='creation-failed',returncode=made['returncode'])
        else:
            creation_uncertain=False
            result=bounded_process(['docker','start','--attach',name],seconds,limit)
    except OSError as e:result['error']=str(e)
    finally:result['cleanup']=cleanup_container(name,creation_uncertain)
    return result


def decode_export(raw,file_bytes):
    # A valid envelope has only a root object, two shallow maps, and scalar
    # values. Bound nesting and item count BEFORE allocating a JSON tree.
    text=raw.decode('utf-8',errors='strict')
    depth=0;commas=0;quoted=False;escaped=False
    for character in text:
        byte=ord(character)
        if quoted:
            if escaped:escaped=False
            elif byte==92:escaped=True
            elif byte==34:quoted=False
        elif byte==34:quoted=True
        elif byte==91 or byte==93:raise ValueError('arrays are not allowed in the export envelope')
        elif byte==123:
            depth+=1
            if depth>2:raise ValueError('export envelope nesting limit exceeded')
        elif byte==125:
            depth-=1
            if depth<0:raise ValueError('invalid export object')
        elif byte==44:
            commas+=1
            if commas>32:raise ValueError('export envelope item limit exceeded')
    if quoted or depth:raise ValueError('unterminated export envelope')
    value=decode_json(text)
    if type(value) is not dict or set(value)!={'protocol','method_exitcode','files','file_errors'} or value['protocol']!=2:
        raise ValueError('invalid generation export protocol')
    code=value['method_exitcode']
    if type(code) is not int or not -255<=code<=255:raise ValueError('invalid method exit status')
    files=value['files'];errors=value['file_errors']
    if type(files) is not dict or type(errors) is not dict or set(files)-set(ALLOWED) or set(errors)-set(ALLOWED):
        raise ValueError('unexpected exported filename')
    if any(type(e) is not str or len(e)>256 for e in errors.values()):raise ValueError('invalid export diagnostic')
    decoded={}
    for name,text in files.items():
        if type(text) is not str or len(text)>4*((file_bytes+2)//3):raise ValueError('encoded output exceeds file-byte budget')
        data=base64.b64decode(text,validate=True)
        if len(data)>file_bytes:raise ValueError('decoded output exceeds file-byte budget')
        decoded[name]=data
    return code,decoded,errors


def base_container(name,settings):
    return ['docker','create','--name',name,'--network=none','--read-only','--log-driver=none',
            '--user','65534:65534','--memory',settings['memory'],'--cpus',str(settings['cpus']),
            '--pids-limit','128','--cap-drop=ALL','--security-opt=no-new-privileges',
            '--tmpfs','/tmp:rw,nosuid,nodev,size=256m,nr_inodes=8192,uid=65534,gid=65534,mode=0700']


def metrics(report):
    for case in report['cases']:
        rows=case['runs'];ready=all(r['verification'].get('valid') is True for r in rows)
        case['all_runs_certified']=ready
        pairs=[{n:r.get('output_sha256',{}).get(n) for n in ALLOWED[:2]} for r in rows]
        have_pairs=len(rows)>=2 and all(all(p.values()) for p in pairs)
        case['certificate_bytes_identical']=(len({json.dumps(p,sort_keys=True) for p in pairs})==1) if have_pairs else None
        case['certified_score_identical']=(len({r['verification']['relative_gap'] for r in rows})==1) if len(rows)>=2 and ready else None
        outcomes=[r.get('output_sha256',{}).get('outcome.json') for r in rows]
        case['outcome_bytes_identical']=(len(set(outcomes))==1) if len(rows)>=2 and all(outcomes) else None
    report['all_cases_certified']=all(c['all_runs_certified'] for c in report['cases'])


def main():
    p=argparse.ArgumentParser();p.add_argument('manifest',type=Path)
    p.add_argument('--method',type=Path,required=True);p.add_argument('--image',required=True)
    p.add_argument('--verifier-image',required=True,help='TRUSTED image selected by evaluator, not the candidate')
    p.add_argument('--output',type=Path,required=True);add_run_options(p);args=p.parse_args()
    settings=run_settings(args)
    if args.repeats<1 or any(not math.isfinite(x) or x<=0 for x in (args.generation_seconds,args.verification_seconds,args.cpus)):
        raise ValueError('repeats and time/CPU budgets must be positive and finite')
    if min(args.file_bytes,args.output_bytes,args.output_files,args.artifact_bytes,args.artifact_entries)<1:raise ValueError('file and output budgets must be positive')
    method=args.method.resolve()
    if not (method/'design.py').is_file():raise ValueError('method artifact requires design.py')
    digest,files=artifact_hash(method,args.artifact_bytes,args.artifact_entries);manifest,cases=load_suite(args.manifest)
    if manifest.get('method_sha256',digest)!=digest:raise ValueError('method differs from frozen artifact')
    if 'method_sha256' in manifest:
        required={'snapshot','snapshot_format','method_files','image_id','verifier_image_id','evaluation_config','wrapper_sha256','wrapper_snapshot','sampling_seed','seed_mode','sampling_count','sampling_bits','domain'}
        if required-set(manifest):raise ValueError('fresh manifest is incomplete; regenerate it')
        if manifest.get('snapshot_format')!='canonical-method-v2':raise ValueError('legacy fresh manifest must be regenerated')
        if manifest.get('evaluation_config')!=settings:raise ValueError('run configuration differs from the pre-draw frozen configuration')
        if manifest.get('wrapper_sha256')!=wrapper_hash():raise ValueError('generation wrapper differs from frozen wrapper')
    image_id=inspect_image(args.image);verifier_id=inspect_image(args.verifier_image)
    if manifest.get('image_id',image_id)!=image_id or manifest.get('verifier_image_id',verifier_id)!=verifier_id:
        raise ValueError('container image differs from environment frozen before fresh-case generation')
    runroot=args.output.resolve();runroot.mkdir(parents=True,exist_ok=False)
    source=method
    if 'snapshot' in manifest:
        source=(args.manifest.parent/manifest['snapshot']).resolve()
        if artifact_hash(source,args.artifact_bytes,args.artifact_entries)[0]!=digest:raise ValueError('retained pre-draw snapshot was modified')
    snapshot_identity=canonical_snapshot(source,runroot/'method',args.artifact_bytes,args.artifact_entries)[0]
    if snapshot_identity!=digest:raise ValueError('runnable snapshot differs from frozen artifact')
    wrapper_data=read_bytes(ROOT/'tools/generation_worker.py',1048576)
    mounted_wrapper_digest=hashlib.sha256(wrapper_data).hexdigest()
    if 'wrapper_snapshot' in manifest:
        frozen=read_bytes(args.manifest.parent/manifest['wrapper_snapshot'],1048576,root=args.manifest.parent)
        if hashlib.sha256(frozen).hexdigest()!=manifest['wrapper_sha256'] or mounted_wrapper_digest!=manifest['wrapper_sha256']:
            raise ValueError('retained wrapper identity mismatch')
        wrapper_data=frozen
    harness=runroot/'harness';harness.mkdir();(harness/'generation_worker.py').write_bytes(wrapper_data)
    (harness/'generation_worker.py').chmod(0o444);harness.chmod(0o555)
    inputs=runroot/'inputs';inputs.mkdir()
    for name,instance,receipt in cases:
        directory=inputs/name;directory.mkdir();(directory/'instance.json').write_text(json.dumps(instance,sort_keys=True)+'\n')
        (directory/'instance.json').chmod(0o444);directory.chmod(0o555)
    report={'scope':'listed-material-instances','method_sha256':digest,'method_files':files,
            'snapshot_format':'canonical-method-v2','image_id':image_id,'verifier_image_id':verifier_id,
            'wrapper_sha256':mounted_wrapper_digest,'sampling_seed':manifest.get('sampling_seed'),'seed_mode':manifest.get('seed_mode'),
            'seed':args.seed,'repeats':args.repeats,'reproducibility_checked':args.repeats>=2,'limits':settings,
            'evaluator_sources':{n:hashlib.sha256((ROOT/'tools'/n).read_bytes()).hexdigest() for n in ('evaluate_method.py','evaluation_common.py','sample_material_suite.py','generation_worker.py')},
            'cases':[{'case':name,'material_instance':receipt,'runs':[{'repeat':i,'generation_status':'pending','verification':{'valid':None,'status':'pending'}} for i in range(args.repeats)]} for name,instance,receipt in cases]}
    def save():
        metrics(report)
        temporary=runroot/'report.next.json';temporary.write_text(json.dumps(report,indent=2)+'\n')
        temporary.replace(runroot/'report.json')
    save();stop=False
    for case in report['cases']:
        name=case['case'];inputdir=inputs/name
        for row in case['runs']:
            if stop:
                row.update(generation_status='not-run-cleanup-unconfirmed',verification={'valid':None,'status':'not-run-cleanup-unconfirmed'});save();continue
            row['generation_status']='starting';save()
            output=runroot/'outputs'/name/str(row['repeat']);output.mkdir(parents=True)
            container='phononic-method-'+uuid.uuid4().hex
            command=base_container(container,settings)+[
                '--tmpfs',f'/output:rw,nosuid,nodev,size={args.output_bytes},nr_inodes={args.output_files},uid=65534,gid=65534,mode=0700',
                '--mount',f'type=bind,src={runroot/"method"},dst=/method,readonly',
                '--mount',f'type=bind,src={harness},dst=/harness,readonly',
                '--mount',f'type=bind,src={inputdir},dst=/input,readonly',
                '--env',f'PHONONIC_SEED={args.seed}','--env','PYTHONDONTWRITEBYTECODE=1',
                '--entrypoint','python',image_id,'/harness/generation_worker.py','--file-bytes',str(args.file_bytes)]
            start=time.monotonic();generated=container_run(command,args.generation_seconds,3*4*((args.file_bytes+2)//3)+16384)
            row.update(generation_wall_seconds=time.monotonic()-start,generation_exitcode=generated['returncode'],
                       generation_status=generated['status'],generation_cleanup=generated['cleanup'],output_sha256={})
            if not generated['cleanup']['confirmed']:
                row['verification']={'valid':None,'status':'cleanup-unconfirmed'};stop=True;save();continue
            if generated['status']!='completed' or generated['returncode']!=0:
                row['verification']={'valid':None,'status':'generation-'+generated['status']};save();continue
            try:
                method_exit,exported,errors=decode_export(generated['stdout'],args.file_bytes)
                row['method_exitcode']=method_exit;row['export_errors']=errors
                for filename,data in exported.items():
                    path=output/filename;path.write_bytes(data);path.chmod(0o444)
                    row['output_sha256'][filename]=hashlib.sha256(data).hexdigest()
                if method_exit!=0:row['generation_status']='method-failed'
                else:row['generation_status']='completed'
            except (ValueError,TypeError,KeyError,UnicodeError,OSError,Unresolved,RecursionError,MemoryError) as e:
                row['verification']={'valid':None,'status':'export-error','reason':str(e)[:300]};save();continue
            if method_exit!=0 or not all(n in exported for n in ALLOWED[:2]):
                row['verification']={'valid':None,'status':'method-failed' if method_exit else 'no-certificate-output'};save();continue
            output.chmod(0o555)
            name_v='phononic-verify-'+uuid.uuid4().hex
            verify_command=base_container(name_v,settings)+[
                '--mount',f'type=bind,src={output},dst=/submission,readonly',
                '--mount',f'type=bind,src={inputdir},dst=/input,readonly',
                '--entrypoint','python',verifier_id,'/task/verifier/check.py','/submission',
                '--instance','/input/instance.json','--seconds',str(args.verification_seconds),
                '--work',str(args.work),'--file-bytes',str(args.file_bytes)]
            start=time.monotonic();checked=container_run(verify_command,args.verification_seconds+10,max(1048576,args.file_bytes))
            row['verification_wall_seconds']=time.monotonic()-start;row['verification_cleanup']=checked['cleanup']
            if not checked['cleanup']['confirmed']:
                row['verification']={'valid':None,'status':'verification-cleanup-unconfirmed'};stop=True;save();continue
            try:
                if checked['status']!='completed':raise ValueError('verification '+checked['status'])
                result=decode_json(checked['stdout'])
                if type(result) is not dict or type(result.get('valid')) not in (bool,type(None)):
                    raise ValueError('malformed verifier verdict')
                if result['valid'] is True and (checked['returncode']!=0 or result.get('material_instance')!=case['material_instance'] or not result.get('verifier_environment')):
                    raise ValueError('trusted verifier exit/material/environment receipt mismatch')
                if result['valid'] is not True and checked['returncode'] not in (1,2):
                    raise ValueError('verifier terminated without an ordinary verdict')
                row['verification']=result
            except (ValueError,KeyError,TypeError,UnicodeError,Unresolved,RecursionError,MemoryError) as e:
                row['verification']={'valid':None,'status':'inconclusive','reason':str(e)[:300]}
            save()
    save();print(json.dumps({'report':str(runroot/'report.json'),'all_cases_certified':report['all_cases_certified']}))
    return 0 if report['all_cases_certified'] else 1

if __name__=='__main__':raise SystemExit(main())
