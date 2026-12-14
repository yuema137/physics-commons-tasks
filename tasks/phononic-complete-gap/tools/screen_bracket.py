"""Untrusted screen of the modified free-cell form, not a gap certificate."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh
from numerical import Assembler, Mesh, Budget


def main():
    p = argparse.ArgumentParser()
    p.add_argument("structure", type=Path)
    p.add_argument("--shear", type=float, default=1)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    if not 0 < args.shear <= 1:
        raise ValueError("screen requires 0 < shear <= minimum material shear modulus = 1")
    raw = args.structure.read_bytes()
    mesh = Mesh(json.loads(raw), Budget())
    assembler = Assembler(mesh)
    # All vertices distinct: unrestricted/free-cell conforming functions.
    assembler.vertex_to_node = list(range(len(mesh.vertices)))
    assembler.nodes = len(mesh.vertices)
    physical, mass = assembler.assemble([0, 0, 0])
    correction = np.zeros_like(physical)
    for ids, mat, volume, gradients in mesh.tets:
        grad = np.array(gradients, dtype=float)
        g = np.zeros((12, 3, 3))
        for a in range(4):
            for c in range(3):
                g[3*a+c, c, :] = grad[a]
        e = (g+np.transpose(g, (0, 2, 1)))/2
        tr = np.trace(g, axis1=1, axis2=2)
        local = float(volume)*args.shear*(np.einsum("aij,bij->ab", g, g)
                    +np.outer(tr, tr)-2*np.einsum("aij,bij->ab", e, e))
        di = np.array([3*i+c for i in ids for c in range(3)])
        np.add.at(correction, (di[:, None], di[None, :]), local)
    modified = physical+correction
    interior = np.array([3*i+c for i, v in enumerate(mesh.vertices)
                         if all(0 < x < 1 for x in v) for c in range(3)])
    interior_block = np.ix_(interior, interior)
    dirichlet = eigh(physical[interior_block], mass[interior_block],
                      subset_by_index=[0, 9], eigvals_only=True)
    free = eigsh(csc_matrix(modified), M=csc_matrix(mass), k=14, sigma=-1e-7,
                 return_eigenvectors=False)
    output = {"status": "unverified-modified-free-cell-screen",
              "structure_sha256": hashlib.sha256(raw).hexdigest(),
              "shear": args.shear, "material_fraction": [str(z) for z in mesh.fractions],
              "free_form": "s*grad^2+(lambda+s)*div^2+2*(mu-s)*symgrad^2",
              "modified_free_frequencies": np.sqrt(np.maximum(np.sort(free), 0)).tolist(),
              "physical_dirichlet_frequencies": np.sqrt(np.maximum(dirichlet, 0)).tolist(),
              "dirichlet_form_identity_max_abs_error": float(np.max(np.abs(correction[interior_block]))),
              "continuum_lower_bound_verified": False}
    args.output.write_text(json.dumps(output, indent=2))
    print(json.dumps(output))


if __name__ == "__main__":
    main()
