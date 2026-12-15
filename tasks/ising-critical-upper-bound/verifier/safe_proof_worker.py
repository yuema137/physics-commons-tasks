"""Three fresh, isolated Docker phases; candidate artifacts are data until replay."""
import base64,hashlib,json,os,pathlib,re,selectors,stat,subprocess,tempfile,time,uuid
P=pathlib.Path
HERE=P(__file__).resolve().parent
IMAGE='sha256:9e34ce468d47dff32b8d54e434f8c35dba2f07cbb804117f29fae06c86ba58d1'
MAX_STREAM=46*1024**2
MAX_ART=32*1024**2
_CACHE={}
_BLOCKED_CLEANUP=None
class Unverified(RuntimeError):pass

def digest(raw):return hashlib.sha256(raw).hexdigest()
def _unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise Unverified('duplicate carrier key')
  d[k]=v
 return d

def decode(raw):
 text=raw.decode('ascii');depth=commas=0;quoted=escape=False
 for c in text:
  if quoted:
   if escape:escape=False
   elif c=='\\':escape=True
   elif c=='"':quoted=False
  elif c=='"':quoted=True
  elif c in '[{':
   depth+=1
   if depth>8:raise Unverified('carrier nesting budget')
  elif c in ']}':depth-=1
  elif c==',':
   commas+=1
   if commas>4096:raise Unverified('carrier item budget')
 def number(s):
  if len(s)>24:raise Unverified('carrier integer budget')
  return int(s)
 def bad(s):raise Unverified('unsupported carrier numeric value')
 value=json.loads(text,object_pairs_hook=_unique,parse_int=number,parse_float=bad,parse_constant=bad)
 if not isinstance(value,dict):raise Unverified('carrier must be object')
 return value

def snapshot_sources(source,dest):
 count=total=0;found=[]
 def visit(fd,prefix):
  nonlocal count,total
  with os.scandir(fd) as entries:
   for entry in entries:
    count+=1
    if count>256:raise Unverified('source entry budget')
    name=entry.name;rel=prefix+(name,)
    if len(rel)>16:raise Unverified('source depth budget')
    child=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=fd)
    try:
     mode=os.fstat(child).st_mode
     if stat.S_ISDIR(mode):visit(child,rel)
     elif stat.S_ISREG(mode):
      if name.endswith(('.olean','.ilean','.so','.dylib')) or '.olean.' in name:raise Unverified('precompiled submission artifact forbidden')
      if not name.endswith('.lean'):continue
      if not all(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_']*",x if i<len(rel)-1 else x[:-5]) for i,x in enumerate(rel)):raise Unverified('Lean module path syntax')
      raw=b''
      while True:
       chunk=os.read(child,65536)
       if not chunk:break
       raw+=chunk;total+=len(chunk)
       if len(raw)>1024**2 or total>4*1024**2:raise Unverified('source byte budget')
      target=dest.joinpath(*rel);target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw);found.append('/'.join(rel))
     else:raise Unverified('nonregular source tree entry')
    finally:os.close(child)
 rootfd=os.open(source,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
 try:visit(rootfd,())
 finally:os.close(rootfd)
 if 'Solution.lean' not in found:raise Unverified('Solution.lean required')
 if len(found)>32:raise Unverified('Lean source count budget')
 return sorted(found)

def _cleanup(name):
 rm=subprocess.run(['docker','rm','-f',name],capture_output=True,timeout=20)
 query=subprocess.run(['docker','ps','-aq','--filter','name=^/'+name+'$'],capture_output=True,timeout=20)
 if query.returncode or query.stdout.strip():raise Unverified('container cleanup not confirmed: '+name)
 # The exact name is retained by the caller even for uncertain create failures.

def phase(config,mounts,seconds):
 global _BLOCKED_CLEANUP
 if _BLOCKED_CLEANUP:raise Unverified('unconfirmed prior create/cleanup; operator reconciliation required: '+_BLOCKED_CLEANUP)
 name='ising-proof-'+uuid.uuid4().hex;creation_uncertain=True;started=time.monotonic();stdout=bytearray();stderr=bytearray();proc=None
 with tempfile.TemporaryDirectory(prefix='ising-phase-request-') as t:
  request=P(t)/'request.json';request.write_text(json.dumps(config));request.chmod(0o644)
  command=['docker','create','--name',name,'--network','none','--read-only','--user','0:0','--cpus','1','--memory','5g','--pids-limit','64','--cap-drop','ALL','--security-opt','no-new-privileges','--log-driver','none','--tmpfs','/work:rw,nosuid,nodev,size=256m,nr_inodes=16384,mode=1777','-w','/work','--mount','type=bind,src='+str(request)+',dst=/request.json,readonly','--mount','type=bind,src='+str(HERE/'phase_runner.py')+',dst=/runner.py,readonly']
  for src,dst in mounts:command+=['--mount','type=bind,src='+str(P(src).resolve())+',dst='+dst+',readonly']
  command +=[IMAGE,'python3','/runner.py']
  failure=None;cleanup_confirmed=False
  try:
   made=subprocess.run(command,capture_output=True,timeout=30)
   if made.returncode:raise Unverified('container creation failed '+name+': '+made.stderr.decode('utf8','replace')[-1000:])
   creation_uncertain=False
   proc=subprocess.Popen(['docker','start','-a',name],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
   selector=selectors.DefaultSelector();selector.register(proc.stdout,selectors.EVENT_READ,stdout);selector.register(proc.stderr,selectors.EVENT_READ,stderr)
   while selector.get_map():
    if time.monotonic()-started>seconds:raise Unverified('container wall budget: '+name)
    for key,_ in selector.select(.2):
     raw=os.read(key.fileobj.fileno(),65536)
     if not raw:selector.unregister(key.fileobj);continue
     key.data.extend(raw)
     if len(stdout)>MAX_STREAM or len(stderr)>131072:raise Unverified('container stream budget: '+name)
   code=proc.wait(timeout=5)
   if code:raise Unverified('container phase failed '+str(code)+': '+stderr.decode('utf8','replace')[-1000:])
  except BaseException as e:failure=e
  finally:
   try:
    _cleanup(name)
    if not creation_uncertain:cleanup_confirmed=True
    if creation_uncertain:
     _BLOCKED_CLEANUP=name
     raise Unverified('creation outcome uncertain even after empty query')
   except Exception as e:
    _BLOCKED_CLEANUP=name
    failure=Unverified('unconfirmed cleanup; stop proof verification: '+name+'; '+str(e))
   if proc is not None:
    if proc.poll() is None:proc.kill()
    proc.wait(timeout=10)
  if failure:
   exc=Unverified(str(failure));exc.phase_receipt={'phase':config['phase'],'container_name':name,'terminated_and_removed':cleanup_confirmed,'wall_seconds':time.monotonic()-started};raise exc
 result=decode(bytes(stdout))
 receipt={'phase':config['phase'],'container_name':name,'terminated_and_removed':True,'wall_seconds':time.monotonic()-started,'stream_sha256':digest(bytes(stdout))}
 if result.get('ok') is not True:
  exc=Unverified(str(result.get('reason','phase rejected'))+' '+str(result.get('log',[]))[-2500:]);exc.phase_receipt=receipt;raise exc
 return result,receipt

def stage_artifacts(result,modules,dest):
 artifacts=result.get('artifacts')
 if not isinstance(artifacts,dict):raise Unverified('missing artifacts')
 allowed={m.replace('.','/')+s for m in modules for s in ['.olean','.olean.private','.olean.server']}
 if set(artifacts)-allowed:raise Unverified('nonallowlisted artifact')
 if any(m.replace('.','/')+'.olean' not in artifacts for m in modules):raise Unverified('missing module artifact')
 total=0;hashes={}
 for name,text in artifacts.items():
  if not isinstance(text,str) or len(text)>24*1024**2:raise Unverified('encoded artifact budget')
  raw=base64.b64decode(text,validate=True);total+=len(raw)
  if len(raw)>16*1024**2 or total>MAX_ART:raise Unverified('decoded artifact budget')
  target=dest/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw);target.chmod(0o444);hashes[name]=digest(raw)
 return hashes

def manifest(folder):return {str(x.relative_to(folder)):digest(x.read_bytes()) for x in sorted(folder.rglob('*')) if x.is_file()}
def make_readable(folder):
 for x in folder.rglob('*'):x.chmod(0o755 if x.is_dir() else 0o644)
 folder.chmod(0o755)

def verify_proof(submission_dir,q0,challenge_path):
 """Trusted q0/source arguments come from evaluator; saved proof receipts are never input."""
 started=time.monotonic();base={'proof_verified':False,'q0':q0,'backend':'three-phase-docker-data-only-inspector-v1','image_id':IMAGE,'runtime_profile':{'uid':0,'gid':0,'capabilities':'ALL dropped','no_new_privileges':True,'root_filesystem':'read-only','network':'none','writable':'256MiB /work tmpfs only','host_writable_mounts':False},'phases':[]}
 try:
  if type(q0) is not int or q0<6 or q0.bit_length()>32:raise Unverified('trusted q0 must be natural >=6 within resource budget')
  challenge_path=P(challenge_path);challenge=challenge_path.read_bytes()
  if len(challenge)>1024**2:raise Unverified('trusted statement byte budget')
  own={n:(HERE/n).read_bytes() for n in ['safe_proof_worker.py','phase_runner.py','Inspector.lean']}
  base['challenge_sha256']=digest(challenge);base['checker_sources_sha256']={n:digest(raw) for n,raw in own.items()}
  key=digest(challenge+b''.join(own[n] for n in sorted(own))+str(q0).encode()+IMAGE.encode())
  cached=_CACHE.get(key)
  if cached is None:
   lifetime=tempfile.TemporaryDirectory(prefix='ising-trusted-cache-');folder=P(lifetime.name);sources=folder/'source';trusted=folder/'compiled';sources.mkdir();trusted.mkdir()
   (sources/'Challenge.lean').write_bytes(challenge);(sources/'Instance.lean').write_text('def claimedDegree : Nat := '+str(q0)+'\n');make_readable(sources)
   result,receipt=phase({'phase':'trusted','q0':q0},[(sources,'/sources')],180)
   hashes=stage_artifacts(result,['Challenge','Instance'],trusted);make_readable(trusted)
   cached=(lifetime,trusted,hashes,receipt);_CACHE[key]=cached
  _,trusted,hashes,trusted_receipt=cached
  if manifest(trusted)!=hashes:raise Unverified('trusted compiled cache changed')
  base['phases'].append(trusted_receipt);base['trusted_artifacts_sha256']=hashes
  with tempfile.TemporaryDirectory(prefix='ising-proof-stage-') as t:
   folder=P(t);sources=folder/'sources';sealed=folder/'sealed';inspector=folder/'inspector';sources.mkdir();sealed.mkdir();inspector.mkdir()
   paths=snapshot_sources(P(submission_dir),sources);sourcehashes=manifest(sources);base['submission_source_sha256']=sourcehashes;make_readable(sources)
   modules=['.'.join(P(n).with_suffix('').parts) for n in paths if n!='Solution.lean']+['Solution']
   result,receipt=phase({'phase':'compile','q0':q0},[(sources,'/sources'),(trusted,'/trusted')],180);base['phases'].append(receipt)
   base['candidate_controlled_compile_diagnostics']=[str(x)[-16000:] for x in result.get('log',[])[:3]]
   artifacthashes=stage_artifacts(result,modules,sealed);base['sealed_artifacts_sha256']=artifacthashes;make_readable(sealed)
   (inspector/'Inspector.lean').write_bytes(own['Inspector.lean']);make_readable(inspector)
   result,receipt=phase({'phase':'verify','q0':q0,'modules':modules},[(trusted,'/trusted'),(sealed,'/sealed'),(inspector,'/inspector')],300);base['phases'].append(receipt)
   if manifest(sealed)!=artifacthashes or manifest(trusted)!=hashes or manifest(sources)!=sourcehashes:raise Unverified('sealed snapshot changed')
   if challenge_path.read_bytes()!=challenge or any((HERE/n).read_bytes()!=raw for n,raw in own.items()):raise Unverified('trusted source changed during proof verification')
   base.update(proof_verified=True,status='lower_degree_exclusion_proved',axioms=result['inspection']['axioms'],kernel_replay=result['kernel_replay'],inspection=result['inspection'],submission_source_sha256=sourcehashes,sealed_artifacts_sha256=artifacthashes)
 except Exception as e:
  if hasattr(e,'phase_receipt'):base['phases'].append(e.phase_receipt)
  base.update(status='proof_not_verified',reason=type(e).__name__+': '+str(e))
 base['wall_seconds']=time.monotonic()-started
 return base
