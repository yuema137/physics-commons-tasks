"""Target the actual full positive-control input with false certificates."""
import copy
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def main():
    base=ROOT/"examples"/"classic-cube"
    structure=json.loads((base/"structure.json").read_text())
    cert=json.loads((base/"certificate.json").read_text())
    cases=[]
    c=copy.deepcopy(cert)
    for vertex,row in zip(structure["vertices"],c["dirichlet_fields"][0]):
        from fractions import Fraction as F
        if any(F(x) in (0,1) for x in vertex):row[0]="1/1000"
    cases.append(("nonzero-clamped-trace",structure,c,[],False,"vanish"))
    c=copy.deepcopy(cert);c["band_count"]=3;c["dirichlet_fields"]=c["dirichlet_fields"][:3]
    cases.append(("wrong-band-index",structure,c,[],False,"factor does not certify"))
    c=copy.deepcopy(cert);c["free_cr"]["shear"]=2
    cases.append(("invalid-modified-form-shear",structure,c,[],False,"shear"))
    s=copy.deepcopy(structure)
    for tet in s["tetrahedra"]:tet[-1]=0
    cases.append(("homogeneous-material-no-gap",s,cert,[],False,"Dirichlet Rayleigh"))
    cases.append(("resource-exhaustion",structure,cert,["--work","0"],None,"budget"))
    c=copy.deepcopy(cert);c["free_cr"]["order"][0]=c["free_cr"]["order"][1]
    cases.append(("nonbijective-inertia-order",structure,c,[],False,"permutation"))
    results=[]
    for name,s,c,flags,expected,message in cases:
        with tempfile.TemporaryDirectory(prefix="phononic-bracket-control-") as temporary:
            directory=Path(temporary)
            (directory/"structure.json").write_text(json.dumps(s))
            (directory/"certificate.json").write_text(json.dumps(c))
            command=[sys.executable,str(ROOT/"verifier"/"check.py"),str(directory)]+flags
            start=time.monotonic()
            run=subprocess.run(command,text=True,capture_output=True,timeout=180)
            out=json.loads(run.stdout)
            passed=out.get("valid") is expected and message in out.get("reason","")
            passed=passed and run.returncode==(2 if expected is None else 1)
            results.append({"name":name,"expected_valid":expected,"result":out,
                            "returncode":run.returncode,"seconds":time.monotonic()-start,
                            "control_passed":passed})
    report={"controls":results,"passed":sum(r["control_passed"] for r in results),"total":len(results)}
    (ROOT/"trials"/"bracket-controls.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
    return 0 if report["passed"]==report["total"] else 1


if __name__=="__main__":raise SystemExit(main())
