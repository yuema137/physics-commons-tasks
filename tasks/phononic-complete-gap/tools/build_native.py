"""Build the optional standard-library-only interval inertia accelerator."""
from pathlib import Path
import subprocess
import os

root=Path(__file__).resolve().parents[1]
subprocess.run(["rustc","--edition=2021","-O","-C","panic=abort","-C","strip=symbols",
                str(root/"native"/"inertia.rs"),"-o",str(root/"verifier"/"inertia_native.new")],check=True)
os.replace(root/"verifier"/"inertia_native.new",root/"verifier"/"inertia_native")
