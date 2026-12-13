from pathlib import Path
import os,subprocess
library=Path('/opt/mathlib')
paths=os.pathsep.join(str(p) for p in [library/'.lake/build/lib/lean',*sorted((library/'.lake/packages').glob('*/.lake/build/lib/lean'))])
env=dict(os.environ,LEAN_PATH=paths)
raise SystemExit(subprocess.run(['/opt/lean/bin/lean','-j2','-M4096','-o','/tmp/EnergyAlgebra.olean','lean/EnergyAlgebra.lean'],cwd='/task',env=env).returncode)
