"""Trusted container phase carrier. Untrusted compile output is candidate bytes."""
import base64,json,os,pathlib,resource,subprocess
P=pathlib.Path
WORK=P('/work');WORK.mkdir(exist_ok=True);os.chdir(WORK)
resource.setrlimit(resource.RLIMIT_CPU,(170,175))
# Docker memory limit bounds resident use; avoid an additional Lean virtual-address cap.
CFG=json.loads(P('/request.json').read_text())
LIB=P('/opt/mathlib');PIN='de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11'
roots=[P('/opt/lean/lib/lean'),LIB/'.lake/build/lib/lean',*sorted((LIB/'.lake/packages').glob('*/.lake/build/lib/lean'))]
if subprocess.check_output(['git','-c','safe.directory=/opt/mathlib','rev-parse','HEAD'],cwd=LIB,text=True).strip()!=PIN:raise RuntimeError('pinned mathlib revision mismatch')
ENV=dict(os.environ,LEAN_PATH=os.pathsep.join(map(str,[*roots,P('/trusted'),WORK,P('/sealed')])),TMPDIR='/work')
MAX_ART=32*1024**2;MAX_ONE=16*1024**2

def run(args,seconds=60):
 log=WORK/'command.log'
 with log.open('wb') as f:r=subprocess.run(args,env=ENV,stdout=f,stderr=subprocess.STDOUT,timeout=seconds)
 with log.open('rb') as f:
  f.seek(0,2);f.seek(max(0,f.tell()-16000));data=f.read(16000)
 return r.returncode,data.decode('utf-8','replace')

def export(names):
 out={};total=0
 for name in names:
  p=WORK/name
  if p.is_symlink() or not p.is_file():raise ValueError('nonregular artifact')
  if p.stat().st_size>MAX_ONE:raise MemoryError('artifact file budget')
  raw=p.read_bytes();total+=len(raw)
  if total>MAX_ART:raise MemoryError('artifact export budget')
  out[name]=base64.b64encode(raw).decode('ascii')
 return out

def artifact_names(modules):
 names=[]
 for m in modules:
  for suffix in ['.olean','.olean.private','.olean.server']:
   n=m.replace('.','/')+suffix
   if (WORK/n).exists():names.append(n)
 return names

def main():
 phase=CFG['phase'];logs=[]
 if phase=='trusted':
  modules=['Challenge','Instance']
  for m in modules:
   (WORK/(m+'.lean')).write_bytes((P('/sources')/(m+'.lean')).read_bytes())
   c,o=run(['lean','-j1','-M3072','-o',m+'.olean',m+'.lean'],120);logs.append(o)
   if c:return {'ok':False,'reason':'trusted source compilation failed','log':logs}
  return {'ok':True,'modules':modules,'artifacts':export(artifact_names(modules)),'log':logs}
 if phase=='compile':
  reserved={'Challenge','Instance','Inspector','TrustedInspector'}
  for root in roots:
   if root.exists():reserved.update(x.name.split('.')[0] for x in root.iterdir())
  sources=sorted(P('/sources').rglob('*.lean'))
  for source in sources:
   rel=source.relative_to('/sources')
   if rel.parts[0].split('.')[0] in reserved:raise ValueError('source shadows trusted module namespace')
   target=WORK/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(source.read_bytes())
  pending=[s.relative_to('/sources') for s in sources if s.name!='Solution.lean'];modules=[]
  while pending:
   progress=False;errors=[]
   for relative in pending[:]:
    c,o=run(['lean','-j1','-M3072','-o',str(relative.with_suffix('.olean')),str(relative)],45)
    if c:errors.append(o);continue
    modules.append('.'.join(relative.with_suffix('').parts));pending.remove(relative);progress=True
   if not progress:return {'ok':False,'reason':'helper compilation failed','log':errors[-3:]}
  c,o=run(['lean','-j1','-M3072','-o','Solution.olean','Solution.lean'],60)
  if c:return {'ok':False,'reason':'submission compilation failed','log':[o]}
  modules.append('Solution')
  return {'ok':True,'modules':modules,'artifacts':export(artifact_names(modules)),'log':[o]}
 if phase=='verify':
  c,o=run(['lean','-j1','--run','/inspector/Inspector.lean',str(CFG['q0'])],120)
  if c:return {'ok':False,'reason':'trusted target/axiom inspector rejected','log':[o]}
  inspected=json.loads(o)
  if inspected.get('target_checked') is not True or inspected.get('imported_extensions') is not False or inspected.get('q0')!=CFG['q0']:raise ValueError('bad trusted inspector output')
  replay=[]
  for module in ['Challenge','Instance',*CFG['modules']]:
   c,o=run(['leanchecker','-v',module],120);replay.append(o)
   if c:return {'ok':False,'reason':'kernel replay rejected','log':replay}
  return {'ok':True,'q0':CFG['q0'],'inspection':inspected,'kernel_replay':replay}
 raise ValueError('unknown trusted phase')

try:result=main()
except (Exception,MemoryError) as e:result={'ok':False,'reason':type(e).__name__+': '+str(e)}
print(json.dumps(result,separators=(',',':')))
