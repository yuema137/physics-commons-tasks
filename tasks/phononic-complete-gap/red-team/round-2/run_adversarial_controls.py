"""Parent-executed finite Docker controls; no unbounded disk/memory experiment."""
import base64
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
GEN='iypt-phononic-gap:materials-review';TRUST='iypt-phononic-gap:round-2-final'
work=Path(tempfile.mkdtemp(prefix='phononic-round2-controls-'))
manifest=work/'suite.json'
manifest.write_text(json.dumps({'cases':[{'id':name,'instance':str(ROOT/'instances/identical.json')} for name in ('first','next')]}))
rows=[]


def evaluate(name,script='pass',image=GEN,flags=()):
    method=work/(name+'-method');method.mkdir();(method/'design.py').write_text(script)
    shutil.copyfile(ROOT/'examples/identical-materials/structure.json',method/'structure-asset.json')
    output=work/(name+'-run')
    command=[sys.executable,str(ROOT/'tools/evaluate_method.py'),str(manifest),'--method',str(method),'--image',image,
             '--verifier-image',TRUST,'--output',str(output),'--repeats','1']+list(flags)
    run=subprocess.run(command,capture_output=True,text=True,timeout=180)
    report=json.loads((output/'report.json').read_text()) if (output/'report.json').exists() else None
    row={'case':name,'returncode':run.returncode,'stderr':run.stderr[-1000:],'report':report}
    rows.append(row)
    return row,output


def image(name,body=None,volume=False):
    build=work/(name+'-build');build.mkdir()
    text=f'FROM {GEN}\n'
    if volume:text+='VOLUME /unexpected-audit-volume\n'
    else:
        (build/'python').write_text('#!/bin/sh\n'+body+'\n')
        text+='COPY --chmod=755 python /auditbin/python\nENV PATH=/auditbin:/usr/local/bin:/usr/bin:/bin\n'
    (build/'Dockerfile').write_text(text)
    tag='iypt-phononic-audit:'+name
    run=subprocess.run(['docker','build','--network=none','-t',tag,str(build)],capture_output=True,text=True)
    if run.returncode:raise RuntimeError(run.stderr)
    return tag


def all_status(row,status):
    return row['report'] is not None and len(row['report']['cases'])==2 and all(c['runs'][0]['verification']['status']==status for c in row['report']['cases'])

base='import argparse,json,os\nfrom pathlib import Path\np=argparse.ArgumentParser();p.add_argument("--instance");p.add_argument("--output",type=Path);a=p.parse_args()\n'
quota=base+'''error=None
try:
    with (a.output/'junk').open('wb') as f:f.write(b'x'*1048576)
except OSError as e:error=e.errno
(a.output/'junk').unlink(missing_ok=True)
(a.output/'outcome.json').write_text(json.dumps({'errno':error}))
'''
row,out=evaluate('byte-quota',quota,flags=['--output-bytes','65536','--output-files','32'])
assert all_status(row,'no-certificate-output')
assert all(json.loads((out/'outputs'/case/'0/outcome.json').read_text())['errno']==28 for case in ('first','next'))
row['passed']=True
inode=base+'''error=None;count=0
try:
    for i in range(500):
        (a.output/('junk'+str(i))).touch();count+=1
except OSError as e:error=e.errno
for f in a.output.iterdir():f.unlink()
(a.output/'outcome.json').write_text(json.dumps({'errno':error,'created':count}))
'''
row,out=evaluate('inode-quota',inode,flags=['--output-bytes','65536','--output-files','32'])
assert all_status(row,'no-certificate-output')
assert all(json.loads((out/'outputs'/case/'0/outcome.json').read_text())['errno']==28 for case in ('first','next'))
row['passed']=True
unreadable=base+'''for name in ('structure.json','certificate.json'):
    f=a.output/name;f.write_text('{}');f.chmod(0)
'''
row,out=evaluate('unreadable-output',unreadable)
assert all_status(row,'no-certificate-output') and all(c['runs'][0]['export_errors'] for c in row['report']['cases'])
row['passed']=True
fake={'protocol':2,'method_exitcode':0,'files':{'structure.json':base64.b64encode(b'{}').decode(),
      'certificate.json':base64.b64encode(b'{"valid":true,"relative_gap":"2"}').decode()},'file_errors':{}}
text=json.dumps(fake,separators=(',',':'))
fake_image=image('forged-verdict',"printf '%s\\n' '"+text+"'")
row,out=evaluate('forged-verdict',image=fake_image)
assert all(c['runs'][0]['verification']['valid'] is False for c in row['report']['cases'])
row['passed']=True
for name,text in [('nested-export','{"x":'+('['*1500)+'0'+(']'*1500)+'}'),
                  ('huge-integer-export','{"protocol":'+('9'*3000)+'}')]:
    tag=image(name,"printf '%s\\n' '"+text+"'")
    row,out=evaluate(name,image=tag)
    assert all_status(row,'export-error')
    row['passed']=True
stream=image('stream-limit','head -c 1048576 /dev/zero')
row,out=evaluate('stream-limit',image=stream,flags=['--file-bytes','4096'])
assert all_status(row,'generation-stream-limit');row['passed']=True
volume=image('unexpected-volume',volume=True)
row,out=evaluate('unexpected-volume',image=volume)
assert row['report'] is None and row['returncode']!=0 and 'VOLUME' in row['stderr'];row['passed']=True
exponent=base+'''import shutil
shutil.copyfile('/method/structure-asset.json',a.output/'structure.json')
(a.output/'certificate.json').write_text(json.dumps({'band_count':1,'omega_lower':'1e999999999999','omega_upper':'2e999999999999'}))
'''
row,out=evaluate('decimal-expansion',exponent)
assert all(c['runs'][0]['verification']['valid'] is None and 'decimal exponent' in c['runs'][0]['verification']['reason'] for c in row['report']['cases'])
row['passed']=True
row,out=evaluate('timeout',base+'import time;time.sleep(10)\n',flags=['--generation-seconds','.05'])
assert all_status(row,'generation-timeout') and all(c['runs'][0]['generation_cleanup']['confirmed'] for c in row['report']['cases'])
row['passed']=True
utf16=base64.b64encode(json.dumps({'protocol':2,'method_exitcode':0,'files':{},'file_errors':{}}).encode('utf-16')).decode()
tag=image('non-utf8-export',"printf '%s' '"+utf16+"' | base64 -d")
row,out=evaluate('non-utf8-export',image=tag)
assert all_status(row,'export-error');row['passed']=True
report={'results':rows,'passed':sum(x.get('passed',False) for x in rows),'total':len(rows)}
(HERE/'adversarial-controls.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'passed':report['passed'],'total':report['total']}))
