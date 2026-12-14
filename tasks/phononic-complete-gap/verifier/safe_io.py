"""Bounded regular-file input and provenance for independently checked artifacts."""
import hashlib
import json
import os
from pathlib import Path
import platform
import stat
import sys
from exact import Invalid,Unresolved


def no_duplicates(pairs):
    result={}
    for key,value in pairs:
        if key in result:raise Invalid('duplicate JSON key')
        result[key]=value
    return result


def bounded_integer(token):
    if len(token)>2500:raise Unresolved('JSON integer exceeds the input arithmetic budget')
    return int(token)


def reject_constant(token):
    raise Invalid('nonfinite JSON constants are not allowed')


def decode_json(data):
    return json.loads(data,object_pairs_hook=no_duplicates,parse_int=bounded_integer,parse_constant=reject_constant)


def read_bytes(path,limit,root=None):
    if limit<0:raise ValueError('file-byte budget must be nonnegative')
    flags=os.O_RDONLY|getattr(os,'O_CLOEXEC',0)|getattr(os,'O_NONBLOCK',0)|getattr(os,'O_NOFOLLOW',0)
    directory_fd=None
    try:
        if root is None:
            fd=os.open(path,flags)
        else:
            original=Path(root).absolute()
            relative=Path(path).absolute().relative_to(original)
            if not relative.parts or any(p in ('.','..') for p in relative.parts):
                raise Invalid('invalid path inside submitted artifact root')
            directory_flags=os.O_RDONLY|os.O_DIRECTORY|getattr(os,'O_NOFOLLOW',0)
            directory_fd=os.open(original.resolve(),directory_flags)
            for component in relative.parts[:-1]:
                next_fd=os.open(component,directory_flags,dir_fd=directory_fd)
                os.close(directory_fd);directory_fd=next_fd
            fd=os.open(relative.parts[-1],flags,dir_fd=directory_fd)
    except OSError as e:
        raise Invalid('input must be a readable regular file without a symbolic link') from e
    finally:
        if directory_fd is not None:os.close(directory_fd)
    try:
        info=os.fstat(fd)
        if not stat.S_ISREG(info.st_mode):raise Invalid('input must be a regular file')
        if info.st_size>limit:raise Unresolved('input exceeds file-size budget')
        parts=[];total=0
        while True:
            chunk=os.read(fd,min(65536,limit-total+1))
            if not chunk:break
            total+=len(chunk)
            if total>limit:raise Unresolved('input exceeds file-size budget')
            parts.append(chunk)
        return b''.join(parts)
    finally:os.close(fd)


def read_json(path,limit=16777216,root=None):
    return decode_json(read_bytes(path,limit,root))


def object_hash(data):
    return hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def environment_receipt():
    root=Path(__file__).resolve().parent
    binary=root/'inertia_native'
    rust=root.parent/'native/inertia.rs'
    return {'python':sys.version,'implementation':sys.implementation.name,
            'system':platform.system(),'machine':platform.machine(),
            'python_sources':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.glob('*.py'))},
            'native_executable_sha256':hashlib.sha256(binary.read_bytes()).hexdigest() if binary.is_file() else None,
            'native_source_sha256':hashlib.sha256(rust.read_bytes()).hexdigest() if rust.is_file() else None}
