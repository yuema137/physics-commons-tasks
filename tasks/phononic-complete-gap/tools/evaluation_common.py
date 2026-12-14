"""Evaluator-owned canonical snapshots and run settings; no candidate execution."""
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'verifier'))
from safe_io import read_json,read_bytes,object_hash
from materials import parse_instance


def artifact_entries(directory,destination=None,max_bytes=1073741824,max_entries=10000):
    """Stream no-follow descriptor-checked files; bound total bytes and entries."""
    directory=Path(directory).resolve();rows=[];used=0;count=0
    flags=os.O_RDONLY|os.O_DIRECTORY|getattr(os,'O_NOFOLLOW',0)
    root_fd=os.open(directory,flags);stack=[(Path('.'),root_fd)]
    try:
        while stack:
            parent,dir_fd=stack.pop()
            try:
                with os.scandir(dir_fd) as entries:
                    for entry in entries:
                        count+=1
                        if count>max_entries:raise ValueError('method entry intake budget exceeded')
                        relative=parent/entry.name
                        used+=len(relative.as_posix().encode())
                        if used>max_bytes:raise ValueError('method path/byte intake budget exceeded')
                        if entry.name=='__pycache__' or entry.name.endswith('.pyc'):continue
                        info=entry.stat(follow_symlinks=False)
                        if stat.S_ISDIR(info.st_mode):
                            child_fd=os.open(entry.name,flags,dir_fd=dir_fd)
                            if destination is not None:(destination/relative).mkdir(parents=True,exist_ok=True)
                            rows.append([relative.as_posix(),'directory']);stack.append((relative,child_fd))
                        elif stat.S_ISREG(info.st_mode):
                            fd=os.open(entry.name,os.O_RDONLY|os.O_NONBLOCK|getattr(os,'O_NOFOLLOW',0),dir_fd=dir_fd)
                            target=None
                            try:
                                actual=os.fstat(fd)
                                if not stat.S_ISREG(actual.st_mode):raise ValueError('method input changed type')
                                if actual.st_size>max_bytes-used:raise ValueError('method byte intake budget exceeded')
                                kind='executable' if actual.st_mode&0o111 else 'file';digest=hashlib.sha256()
                                if destination is not None:
                                    output=destination/relative;output.parent.mkdir(parents=True,exist_ok=True)
                                    target=output.open('xb')
                                while True:
                                    chunk=os.read(fd,min(1048576,max_bytes-used+1))
                                    if not chunk:break
                                    used+=len(chunk)
                                    if used>max_bytes:raise ValueError('method byte intake budget exceeded')
                                    digest.update(chunk)
                                    if target is not None:target.write(chunk)
                                rows.append([relative.as_posix(),kind,digest.hexdigest()])
                            finally:
                                os.close(fd)
                                if target is not None:target.close()
                            if destination is not None:
                                output.chmod(0o555 if kind=='executable' else 0o444);os.utime(output,(0,0))
                        else:raise ValueError('method snapshot requires regular files/directories without symbolic links')
            finally:os.close(dir_fd)
    finally:
        for relative,fd in stack:os.close(fd)
    if not any(row[1]!='directory' for row in rows):raise ValueError('method artifact is empty')
    return sorted(rows)


def artifact_hash(directory,max_bytes=1073741824,max_entries=10000):
    rows=artifact_entries(directory,max_bytes=max_bytes,max_entries=max_entries)
    return object_hash({'format':'canonical-method-v2','entries':rows}),rows


def canonical_snapshot(source,destination,max_bytes=1073741824,max_entries=10000):
    destination=Path(destination);destination.mkdir(parents=True,exist_ok=False)
    rows=artifact_entries(source,destination,max_bytes,max_entries)
    # All identities above describe the exact byte stream written into staging.
    for path in destination.rglob('*'):
        if path.is_dir():path.chmod(0o555)
        os.utime(path,(0,0))
    destination.chmod(0o555);os.utime(destination,(0,0))
    return object_hash({'format':'canonical-method-v2','entries':rows}),rows


def add_run_options(p,seed_option='--seed',seed_dest='seed'):
    p.add_argument(seed_option,dest=seed_dest,type=int,default=0)
    p.add_argument('--repeats',type=int,default=2)
    p.add_argument('--generation-seconds',type=float,default=120)
    p.add_argument('--verification-seconds',type=float,default=120)
    p.add_argument('--work',type=int,default=10000000000)
    p.add_argument('--file-bytes',type=int,default=16777216)
    p.add_argument('--memory',default='2g')
    p.add_argument('--cpus',type=float,default=2)
    p.add_argument('--output-bytes',type=int,default=67108864)
    p.add_argument('--output-files',type=int,default=2048)
    p.add_argument('--artifact-bytes',type=int,default=1073741824)
    p.add_argument('--artifact-entries',type=int,default=10000)


def run_settings(args,seed_dest='seed'):
    keys=('repeats','generation_seconds','verification_seconds','work','file_bytes','memory','cpus','output_bytes','output_files','artifact_bytes','artifact_entries')
    result={key:getattr(args,key) for key in keys}
    result['seed']=getattr(args,seed_dest)
    return result


def wrapper_hash():
    return hashlib.sha256((ROOT/'tools/generation_worker.py').read_bytes()).hexdigest()


def load_suite(manifest):
    manifest=Path(manifest);data=read_json(manifest)
    seen=set();rows=[]
    for case in data['cases']:
        name=case['id']
        if type(name) is not str or re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]*',name) is None or name in seen:
            raise ValueError('case ids must be unique simple directory names')
        seen.add(name)
        instance=read_json((manifest.parent/case['instance']).resolve())
        _,receipt=parse_instance(instance);rows.append((name,instance,receipt))
    if not rows:raise ValueError('evaluation suite must not be empty')
    return data,rows
