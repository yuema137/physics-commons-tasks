"""Generate a cell-bracket certificate proposal; the main checker decides it."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import eigsh, splu
from screen_cr_bracket import sparse_forms, prove_cube_geometry
from numerical import Mesh, Budget
from fractions import Fraction as F
from cr_bounds import interpolation_bound


def main():
    p=argparse.ArgumentParser()
    p.add_argument("structure",type=Path)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--lower",default="99/20")
    p.add_argument("--upper",default="101/20")
    args=p.parse_args()
    start=time.monotonic()
    data=json.loads(args.structure.read_text())
    mesh=Mesh(data,Budget(300,10000000));prove_cube_geometry(mesh)
    a,b=F(args.lower),F(args.upper)
    da,dm=sparse_forms(mesh,"p1",0)
    interior=np.array([3*i+c for i,v in enumerate(mesh.vertices) if all(0<x<1 for x in v) for c in range(3)])
    values,vectors=eigsh(da[interior,:][:,interior],M=dm[interior,:][:,interior],k=6,sigma=0)
    order=np.argsort(values);values,vectors=values[order],vectors[:,order]
    fields=[]
    for i in range(6):
        full=np.zeros(len(mesh.vertices)*3);full[interior]=vectors[:,i]
        fields.append([[format(x,".8f") for x in row] for row in full.reshape(-1,3)])
    del da,dm
    ca,cm=sparse_forms(mesh,"cr",1)
    c2=interpolation_bound(mesh,F(1))
    if c2*b*b>=1:raise ValueError("interpolation bound cannot reach this upper frequency")
    threshold=b*b/(1-c2*b*b)
    pencil=ca-float(threshold)*cm
    lu=splu(pencil,permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0,
            options={"SymmetricMode":True})
    elimination_order=np.argsort(lu.perm_c).tolist()
    cert={"method":"cell-bracket","band_count":6,"omega_lower":str(a),"omega_upper":str(b),
          "dirichlet_fields":fields,"free_cr":{"shear":1,"backend":"native","order":elimination_order}}
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/"structure.json").write_text(json.dumps(data))
    (args.output/"certificate.json").write_text(json.dumps(cert))
    report={"status":"unverified-certificate-proposal","C_squared_upper":str(c2),
            "cr_threshold":str(threshold),"dirichlet_frequencies":np.sqrt(values).tolist(),
            "matrix_dimension":ca.shape[0],"numeric_L_nonzeros":lu.L.nnz,
            "numeric_U_nonzeros":lu.U.nnz,"seconds":time.monotonic()-start,
            "relative_gap_if_verified":str(2*(b-a)/(b+a))}
    (args.output/"generation.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report))


if __name__=="__main__":main()
