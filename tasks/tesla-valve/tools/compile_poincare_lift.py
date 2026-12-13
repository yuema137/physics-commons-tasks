from pathlib import Path
import os,subprocess,shutil,tempfile
root=Path(__file__).resolve().parents[1]
library=Path('/tmp/iypt-batch-mathlib')
lean=Path.home()/'.elan/toolchains/leanprover--lean4---v4.34.0-rc1/bin/lean'
work=Path('/tmp/tesla-lift-build');work.mkdir(exist_ok=True)
paths=os.pathsep.join(str(p) for p in [work,library/'.lake/build/lib/lean',*sorted((library/'.lake/packages').glob('*/.lake/build/lib/lean'))])
env=dict(os.environ,LEAN_PATH=paths)
for name in ['Definitions','ChannelPoincare','ChannelPoincareLift']:
    shutil.copyfile(root/'lean'/(name+'.lean'),work/(name+'.lean'))
    print('COMPILING',name,flush=True)
    r=subprocess.run([str(lean),'-j2','-M4096','-o',name+'.olean',name+'.lean'],cwd=work,env=env)
    if r.returncode:raise SystemExit(r.returncode)
print('COMPILED',flush=True)
