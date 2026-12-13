#!/usr/bin/env python3
"""Fetch additional imports from the pinned Mathlib before offline checking.

Usage: python3 proof/prepare_imports.py MATHLIB_ROOT Mathlib.Module.Name ...
This changes only the compilation environment, never the frozen theorem.
"""
from pathlib import Path
import re
import subprocess
import sys

PIN='de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11'


def main():
    if len(sys.argv)<2:
        raise SystemExit(__doc__)
    library=Path(sys.argv[1]).resolve()
    revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=library,text=True).strip()
    if revision!=PIN:
        raise SystemExit('Mathlib checkout does not match the pinned revision')
    targets=[]
    for module in sys.argv[2:]:
        if not re.fullmatch(r'Mathlib(?:\.[A-Za-z_][A-Za-z_0-9]*)*',module):
            raise SystemExit('expected a Mathlib module name, got '+module)
        target=Path(*module.split('.')).with_suffix('.lean')
        if not (library/target).is_file():
            raise SystemExit('module is absent from the pinned Mathlib: '+module)
        targets.append(str(target))
    if targets:
        subprocess.run(['lake','exe','cache','get',*targets],cwd=library,check=True)
    print('Prepared additional pinned imports: '+(', '.join(sys.argv[2:]) or '(none requested)'))


if __name__=='__main__':main()
