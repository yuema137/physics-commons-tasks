#!/usr/bin/env python3
"""Build-time cache preparation for additional immutable Mathlib imports."""
import os
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from verifier.check import MATHLIB_COMMIT

def main():
    lib=Path(os.environ.get('IYPT_MATHLIB_ROOT','/opt/mathlib')).resolve()
    revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=lib,text=True).strip()
    if revision!=MATHLIB_COMMIT:raise ValueError('Mathlib revision mismatch')
    modules=[m for arg in sys.argv[1:] for m in arg.split()]
    for m in modules:
        if m!='Mathlib.lean' and not re.fullmatch(r'Mathlib/(?:[A-Za-z0-9_]+/)*[A-Za-z0-9_]+\.lean',m):
            raise ValueError('expected immutable Mathlib source path: '+m)
        if not (lib/m).is_file():raise ValueError('module not in pinned Mathlib: '+m)
    if modules:
        subprocess.run(['lake','exe','cache','get',*modules],cwd=lib,check=True)
    else:
        print('No additional Mathlib modules requested.')

if __name__=='__main__':main()
