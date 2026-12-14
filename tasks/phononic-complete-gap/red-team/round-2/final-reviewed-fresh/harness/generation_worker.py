"""Inside the UNTRUSTED generation container: bounded data export, never a verdict."""
import argparse
import base64
import json
import os
from pathlib import Path
import stat
import subprocess
import sys

p=argparse.ArgumentParser();p.add_argument('--file-bytes',type=int,required=True);a=p.parse_args()
run=subprocess.run([sys.executable,'/method/design.py','--instance','/input/instance.json','--output','/output'],
                   stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
files={};errors={}
for name in ('structure.json','certificate.json','outcome.json'):
    try:
        fd=os.open('/output/'+name,os.O_RDONLY|os.O_NONBLOCK|os.O_NOFOLLOW)
        try:
            info=os.fstat(fd)
            if not stat.S_ISREG(info.st_mode):raise ValueError('not a regular file')
            if info.st_size>a.file_bytes:raise ValueError('file-byte budget exceeded')
            chunks=[];size=0
            while True:
                chunk=os.read(fd,min(65536,a.file_bytes-size+1))
                if not chunk:break
                size+=len(chunk)
                if size>a.file_bytes:raise ValueError('file-byte budget exceeded')
                chunks.append(chunk)
            files[name]=base64.b64encode(b''.join(chunks)).decode('ascii')
        finally:os.close(fd)
    except FileNotFoundError:pass
    except (OSError,ValueError) as e:errors[name]=str(e)[:160]
print(json.dumps({'protocol':2,'method_exitcode':run.returncode,'files':files,'file_errors':errors},separators=(',',':')))
