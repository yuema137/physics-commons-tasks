"""Ordinary numerical feasibility screen for a free-CR / Dirichlet bracket.

Not an acceptance path. The graded meshes describe the same exact cube
inclusion as the recorded 8/27 control, not newly reclassified spheres.
"""
import argparse
import hashlib
import json
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from numerical import Mesh, Budget
from elasticity import MATERIALS


def cube_mesh(core_segments):
    knots = [F(0)]+[F(1, 6)+F(2*i, 3*core_segments) for i in range(core_segments+1)]+[F(1)]
    vertices = [list(v) for v in product(knots, repeat=3)]
    lookup = {tuple(v): i for i, v in enumerate(vertices)}
    tets = []
    for cell in product(range(len(knots)-1), repeat=3):
        for axes in permutations(range(3)):
            v = list(cell); ids = [lookup[tuple(knots[x] for x in v)]]
            for axis in axes:
                v[axis] += 1; ids.append(lookup[tuple(knots[x] for x in v)])
            hard = all(F(1, 6) <= x <= F(5, 6) for i in ids for x in vertices[i])
            tets.append(ids+[int(hard)])
    return {"lattice": [[1,0,0],[0,1,0],[0,0,1]],
            "vertices": [[str(x) for x in v] for v in vertices], "tetrahedra": tets}


def prove_cube_geometry(mesh):
    if mesh.fractions[1] != F(8, 27):
        raise ValueError("unexpected hard-phase volume")
    for ids, mat, volume, gradients in mesh.tets:
        if mat == 1 and not all(F(1,6) <= x <= F(5,6) for i in ids for x in mesh.vertices[i]):
            raise ValueError("hard phase leaves the prescribed inclusion")
    # Valid partition + containment + volume equal to cube volume implies
    # equality almost everywhere. No material-interface approximation is used.


def sparse_forms(mesh, basis="cr", shear=1, materials=MATERIALS):
    faces = {}
    if basis == "cr":
        for ids, mat, volume, gradients in mesh.tets:
            for a in range(4):
                key = tuple(sorted(ids[i] for i in range(4) if i != a))
                if key not in faces:
                    faces[key] = len(faces)
        count = len(faces)
    else:
        count = len(mesh.vertices)
    rows, cols, aa, mm = [], [], [], []
    moments = ((9*np.eye(4)-np.ones((4,4))) if basis == "cr" else
               (np.eye(4)+np.ones((4,4))))/20
    mats = [[float(x) for x in row] for row in materials]
    for ids, mat, volume, gradients in mesh.tets:
        lam, mu, density = mats[mat]
        grad = np.array(gradients, dtype=float)*(-3 if basis == "cr" else 1)
        nodes = [faces[tuple(sorted(ids[i] for i in range(4) if i != a))]
                 for a in range(4)] if basis == "cr" else ids
        dofs = np.array([3*i+c for i in nodes for c in range(3)])
        g = np.zeros((12,3,3))
        for a in range(4):
            for c in range(3):
                g[3*a+c,c,:] = grad[a]
        e = (g+np.transpose(g,(0,2,1)))/2
        tr = np.trace(g,axis1=1,axis2=2)
        local_a = float(volume)*(shear*np.einsum("aij,bij->ab",g,g)
                    +(lam+shear)*np.outer(tr,tr)
                    +2*(mu-shear)*np.einsum("aij,bij->ab",e,e))
        local_m = float(volume)*density*np.kron(moments,np.eye(3))
        rows.append(np.repeat(dofs,12)); cols.append(np.tile(dofs,12))
        aa.append(local_a.ravel()); mm.append(local_m.ravel())
    ij=(np.concatenate(rows),np.concatenate(cols))
    a=coo_matrix((np.concatenate(aa),ij),shape=(3*count,3*count)).tocsc()
    m=coo_matrix((np.concatenate(mm),ij),shape=(3*count,3*count)).tocsc()
    return a,m


def interpolation_bound(mesh, shear):
    weighted = F(0)
    for ids, mat, volume, gradients in mesh.tets:
        diameter2 = max(sum((mesh.physical[i][d]-mesh.physical[j][d])**2 for d in range(3))
                        for i in ids for j in ids)
        weighted = max(weighted, MATERIALS[mat][2]*diameter2)
    return F(11,100)*weighted/shear


def main():
    import time
    p=argparse.ArgumentParser()
    p.add_argument("--core-segments",type=int,default=4)
    p.add_argument("--shear",type=str,default="1")
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    shear=F(args.shear)
    if not 0<shear<=1: raise ValueError("require 0<shear<=1")
    start=time.monotonic()
    data=cube_mesh(args.core_segments)
    mesh=Mesh(data,Budget(300,10000000)); prove_cube_geometry(mesh)
    a,m=sparse_forms(mesh,"cr",float(shear))
    w=eigsh(a,M=m,k=12,sigma=-1e-7,return_eigenvectors=False)
    w=np.sort(w)
    c2=interpolation_bound(mesh,shear)
    lower_estimate=float(w[6]/(1+float(c2)*w[6]))
    da,dm=sparse_forms(mesh,"p1",0)
    interior=np.array([3*i+c for i,v in enumerate(mesh.vertices) if all(0<x<1 for x in v) for c in range(3)])
    da=da[interior,:][:,interior];dm=dm[interior,:][:,interior]
    wd=eigsh(da,M=dm,k=6,sigma=0,return_eigenvectors=False)
    wd=np.sort(wd)
    result={"status":"unverified-free-cr-feasibility-screen",
            "core_segments":args.core_segments,"shear":str(shear),
            "tetrahedra":len(mesh.tets),"cr_dimension":a.shape[0],"cr_nonzeros":a.nnz,
            "same_exact_cube_inclusion":True,"material_fractions":[str(x) for x in mesh.fractions],
            "C_squared_rational_upper":str(c2),"cr_eigenvalues":w.tolist(),
            "dirichlet_frequencies":np.sqrt(np.maximum(wd,0)).tolist(),
            "corrected_seventh_frequency_estimate":float(np.sqrt(max(lower_estimate,0))),
            "positive_numeric_bracket":bool(lower_estimate>wd[5]),
            "seconds":time.monotonic()-start,"certified_gap":False}
    args.output.write_text(json.dumps(result,indent=2))
    args.output.with_name(args.output.stem+"-structure.json").write_text(json.dumps(data))
    print(json.dumps(result))


if __name__=="__main__": main()
