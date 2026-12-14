"""Untrusted numerical proposal generation; all accepted claims need check.py.

NumPy/SciPy are used here only. They are not verifier dependencies.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"verifier"))
from fractions import Fraction as F
from itertools import permutations, product
import numpy as np
import scipy.linalg as sla
from exact import Budget
from geometry import Mesh
from elasticity import materials_at, MATERIALS


def grid_mesh(shape=(4, 4, 4), lattice=None, radius=0.49, homogeneous=False, allow_boundary_contact=False):
    lattice = lattice or [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    vertices = [[str(F(i, shape[0])), str(F(j, shape[1])), str(F(k, shape[2]))]
                for i, j, k in product(*(range(n+1) for n in shape))]
    idx = {tuple(v): i for i, v in enumerate(vertices)}
    tets = []
    for cell in product(*(range(n) for n in shape)):
        for perm in permutations(range(3)):
            v = list(cell)
            path = [v[:]]
            for axis in perm:
                v[axis] += 1
                path.append(v[:])
            coords = [[F(v[d], shape[d]) for d in range(3)] for v in path]
            ids = [idx[tuple(str(x) for x in row)] for row in coords]
            centroid = [sum(float(row[d]) for row in coords)/4 for d in range(3)]
            # Keep a genuine epoxy layer at the cell boundary. Centroid-only
            # labels can otherwise join nominally isolated inclusions through
            # coarse tetrahedra and change the physical design.
            inside_cell = allow_boundary_contact or all(0 < x < 1 for row in coords for x in row)
            mat = int(not homogeneous and inside_cell
                      and sum((x-.5)**2 for x in centroid) < radius**2)
            tets.append(ids+[mat])
    return {"lattice": lattice, "vertices": vertices, "tetrahedra": tets}


def symmetric_tensor_basis():
    result = []
    for i, j in ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)):
        s = np.zeros((3, 3)); s[i, j] = s[j, i] = 1
        result.append(s)
    return np.array(result)


class Assembler:
    def __init__(self, mesh, basis="periodic-affine", materials=MATERIALS):
        self.materials = materials
        self.mesh = mesh
        self.basis = basis
        keys = sorted(set(mesh.periodic))
        self.keyidx = {v: i for i, v in enumerate(keys)}
        self.vertex_to_node = [self.keyidx[v] for v in mesh.periodic]
        self.nodes = len(keys)
        self.stress_basis = symmetric_tensor_basis()

    def assemble(self, k, t=F(1), gamma=None):
        k = np.array(k, dtype=float)
        nd = self.nodes*3
        ns = self.nodes*6
        aa = np.zeros((nd, nd), complex)
        mm = np.zeros_like(aa)
        if gamma is not None:
            hh = np.zeros((ns, ns), complex)
            cross = np.zeros((ns, nd), complex)
        # Degree-two tetrahedral quadrature, used only in proposal generation.
        qa, qb = .5854101966249685, .1381966011250105
        bary = np.full((4, 4), qb); np.fill_diagonal(bary, qa)
        mats = [[float(v) for v in row] for row in materials_at(t, self.materials)]
        for ids, mat, volume, gradients in self.mesh.tets:
            lam, mu, density = mats[mat]
            vol = float(volume)
            grad = np.array(gradients, dtype=float)
            phases = np.exp(1j*np.array([np.dot(k, np.array(self.mesh.physical[i], dtype=float))
                                        for i in ids])) if self.basis == "phase-fitted" else np.ones(4)
            di = np.array([3*self.vertex_to_node[i]+j for i in ids for j in range(3)])
            if gamma is not None:
                si = np.array([6*self.vertex_to_node[i]+j for i in ids for j in range(6)])
            local_a = np.zeros((12, 12), complex)
            local_m = np.zeros((12, 12), complex)
            if gamma is not None:
                local_h = np.zeros((24, 24), complex)
                local_cross = np.zeros((24, 12), complex)
            for phi in bary:
                derivatives = (grad if self.basis == "phase-fitted" else grad+1j*phi[:, None]*k[None, :])
                e = np.zeros((12, 3, 3), complex)
                u = np.zeros((12, 3), complex)
                for a in range(4):
                    for c in range(3):
                        e[3*a+c, c, :] += derivatives[a]/2
                        e[3*a+c, :, c] += derivatives[a]/2
                        u[3*a+c, c] = phi[a]
                e *= np.repeat(phases, 3)[:, None, None]
                u *= np.repeat(phases, 3)[:, None]
                tr = np.trace(e, axis1=1, axis2=2)
                local_a += vol/4*(2*mu*np.einsum("aij,bij->ab", e.conj(), e)
                                 +lam*np.outer(tr.conj(), tr))
                local_m += vol/4*density*(u.conj()@u.T)
                if gamma is not None:
                    s = np.concatenate([phi[a]*self.stress_basis for a in range(4)])
                    div = np.concatenate([np.einsum("cij,j->ci", self.stress_basis, derivatives[a])
                                          for a in range(4)])
                    s = s*np.repeat(phases, 6)[:, None, None]
                    div = div*np.repeat(phases, 6)[:, None]
                    traces = np.trace(s, axis1=1, axis2=2)
                    local_h += vol/4*(np.einsum("aij,bij->ab", s.conj(), s)/(2*mu)
                                      -lam*np.outer(traces.conj(), traces)/(2*mu*(3*lam+2*mu))
                                      +(div.conj()@div.T)/(gamma*density))
                    local_cross += vol/(4*gamma)*(div.conj()@u.T)
            # np.add.at is essential for cells with repeated periodic vertex classes.
            np.add.at(aa, (di[:, None], di[None, :]), local_a)
            np.add.at(mm, (di[:, None], di[None, :]), local_m)
            if gamma is not None:
                np.add.at(hh, (si[:, None], si[None, :]), local_h)
                np.add.at(cross, (si[:, None], di[None, :]), local_cross)
        if gamma is None:
            return aa, mm
        return aa, mm, hh, cross

    def eigenpairs(self, k, t=F(1)):
        aa, mm = self.assemble(k, t)
        if len(aa) > 400:
            from scipy.sparse import csc_matrix
            from scipy.sparse.linalg import eigsh
            w, v = eigsh(csc_matrix(aa), k=min(30, len(aa)-2), M=csc_matrix(mm), sigma=-1e-7)
            order = np.argsort(w); w, v = w[order], v[:, order]
        else:
            w, v = sla.eigh(aa, mm, check_finite=False)
        return w, v

    def nodal_field(self, flat, components, digits=8):
        values = np.array(flat).reshape(self.nodes, components)
        def rat(z):
            re, im = float(np.real(z)), float(np.imag(z))
            return [format(re, f".{digits}f"), format(im, f".{digits}f")]
        return [[rat(z) for z in values[i]] for i in self.vertex_to_node]


def main():
    import argparse, json
    p = argparse.ArgumentParser()
    p.add_argument("--n", type=int, default=4)
    p.add_argument("--radius", type=float, default=.49)
    p.add_argument("--basis", choices=["periodic-affine", "phase-fitted"], default="phase-fitted")
    p.add_argument("--allow-boundary-contact", action="store_true")
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    data = grid_mesh((args.n,)*3, radius=args.radius, allow_boundary_contact=args.allow_boundary_contact)
    mesh = Mesh(data, Budget(300, 10000000))
    assembler = Assembler(mesh, basis=args.basis)
    # Interior directions are included. This scan is NOT a complete-gap proof.
    points = [(0, 0, 0), (np.pi, 0, 0), (np.pi, np.pi, 0), (np.pi, np.pi, np.pi),
              (.37*np.pi, .61*np.pi, .83*np.pi), (.2*np.pi, .4*np.pi, .6*np.pi)]
    bands = []
    for k in points:
        w, _ = assembler.eigenpairs(k)
        bands.append(np.sqrt(np.maximum(w[:24], 0)).tolist())
    low = np.max(np.array(bands), axis=0)
    high = np.min(np.array(bands), axis=0)
    gaps = [{"band_count": j+1, "sampled_edges": [float(low[j]), float(high[j+1])],
             "relative_gap": float(2*(high[j+1]-low[j])/(high[j+1]+low[j]))}
            for j in range(len(low)-1) if high[j+1] > low[j]]
    result = {"status": "unverified-numerical-search", "n": args.n,
              "basis": args.basis, "allow_boundary_contact": args.allow_boundary_contact,
              "frequency_convention": "dimensionless angular frequency",
              "material_fraction": [str(v) for v in mesh.fractions],
              "sampled_k": [list(k) for k in points], "bands": bands, "candidate_gaps": gaps}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2))
    args.output.with_name(args.output.stem+"-structure.json").write_text(json.dumps(data))
    print(json.dumps({key: value for key, value in result.items() if key not in ("bands", "sampled_k")}))


if __name__ == "__main__":
    main()
