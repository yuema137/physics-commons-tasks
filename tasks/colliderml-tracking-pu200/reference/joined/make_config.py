"""Write the artifact directory of joined.py.   make_config.py WORK knn|gnn OUT_DIR [HIT_ORDER]
WORK is the working directory of run_references.sh prepare. The public models.py checks size and SHA-256 of every file."""
import json
import os
import subprocess
import sys

work, method, out = sys.argv[1:4]
taf = os.path.abspath(os.path.join(work, "taf"))


def asset(name):
    r = subprocess.run([sys.executable, "scripts/models.py", "path", name], cwd=taf, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr)
    return r.stdout.strip().split("\t")[1]


cfg = {"method": method, "hit_order": sys.argv[4] if len(sys.argv) > 4 else "given",
       "map": asset("modulemap.newcuts.selected996-clean.triplets").removesuffix(".triplets.root")}
if method == "knn":
    cfg.update(precision="bf16", checkpoint=asset("checkpoint.maskformer.pl_eg_pu200_dynknn_ft63k84k"),
               filter=asset("checkpoint.hitfilter.pu200_edgeaware_newgraphs.step023000"),
               calibration=asset("calibration.hitfilter.pu200_edgeaware_newgraphs.r97"))
elif method == "gnn":
    cfg.update(precision="tf32", checkpoint=asset("checkpoint.acorn.9n4w1opj.step2424000"))
else:
    sys.exit("the method is knn or gnn")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "config.json"), "w") as f:
    json.dump(cfg, f, indent=1)
