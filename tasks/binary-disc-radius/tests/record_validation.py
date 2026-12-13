"""Execute the documented local controls and retain their real outputs."""
import datetime
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
commands=[
    [sys.executable,'--version'],
    [sys.executable,'-m','unittest','discover','-s','tests','-p','test_*.py','-v'],
    [sys.executable,'tests/reference_endpoint.py'],
]
commands += [[sys.executable,'verifier/check.py','examples/'+name] for name in
             ('square-positive','equal-density','dilute','published-06456','published-near-endpoint')]
lines=['Validation executed '+datetime.datetime.now(datetime.timezone.utc).isoformat()+'\n']
env=dict(os.environ,PYTHONPATH=str(ROOT))
for command in commands:
    result=subprocess.run(command,cwd=ROOT,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    lines += ['$ '+' '.join(command)+'\n',result.stdout,'exit_code='+str(result.returncode)+'\n\n']
    if result.returncode:
        (ROOT/'validation.txt').write_text(''.join(lines))
        raise SystemExit(result.returncode)
(ROOT/'validation.txt').write_text(''.join(lines))
print('All documented controls passed; validation.txt saved.')
