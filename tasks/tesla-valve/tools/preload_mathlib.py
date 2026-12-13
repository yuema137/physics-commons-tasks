#!/usr/bin/env python3
"""Prepare only frozen model/control imports in pinned Mathlib at build time."""
import os,re,subprocess,sys
from pathlib import Path
from check_continuum_proof import PIN
root=Path(__file__).resolve().parents[1]
lib=Path(os.environ.get("IYPT_MATHLIB_ROOT","/opt/mathlib"))
if subprocess.check_output(["git","rev-parse","HEAD"],cwd=lib,text=True).strip()!=PIN:
    raise ValueError("Mathlib revision mismatch")
modules={"Mathlib.Tactic"}
modules.update(m for arg in sys.argv[1:] for m in arg.split())
for path in (root/"lean").glob("*.lean"):
    for line in path.read_text().splitlines():
        if line.startswith("import "):
            modules.update(m for m in line.split()[1:] if m.startswith("Mathlib."))
for module in modules:
    if not re.fullmatch(r"Mathlib(?:\.[A-Za-z_][A-Za-z_0-9]*)*",module):raise ValueError("unexpected module")
subprocess.run(["lake","exe","cache","get",*(m.replace(".","/")+".lean" for m in sorted(modules))],cwd=lib,check=True)
