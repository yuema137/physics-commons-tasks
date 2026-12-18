"""Convert the public Rochester correction file RoccoR2016bUL.txt (data part, default set s=0, m=0)
into the task's correction-table format.

RoccoR::kScaleDT(Q, pt, eta, phi) = 1 / (M + Q * A * pt), with M = 1 + C[1][0][eta][phi] / 100,
A = C[1][1][eta][phi] / 100 (RoccoR.cc, TYPE DT = 1). Hence q/pt' = M * q/pt + A, i.e. a = M, b = A.
Eta bins use the signed eta edges of the CETA line; phi bins are 16 equal bins from -pi to pi.
Out-of-range values fall into the first/last bin, exactly as RoccoR::etaBin / phiBin.

Usage: python -I reference/rochester_table.py reference/rochester/RoccoR2016bUL.txt reference/rochester_2016bUL.json
"""
import json
import math
import sys


def main(src, dst):
    neta = nphi = None
    etaedges = None
    M = {}
    A = {}
    for line in open(src):
        tok = line.split()
        if not tok:
            continue
        if tok[0] == "CPHI":
            nphi = int(tok[1])
        elif tok[0] == "CETA":
            neta = int(tok[1])
            etaedges = [float(x) for x in tok[2:2 + neta + 1]]
        elif len(tok) > 3 and tok[2] == "C" and tok[0] == "0" and tok[1] == "0":
            typ, var, ebin = int(tok[3]), int(tok[4]), int(tok[5])
            if typ != 1:          # 0 = MC, 1 = data
                continue
            vals = [float(x) for x in tok[6:6 + nphi]]
            if var == 0:
                M[ebin] = [1.0 + v / 100 for v in vals]
            elif var == 1:
                A[ebin] = [v / 100 for v in vals]
    phiedges = [-math.pi + i * 2 * math.pi / nphi for i in range(nphi + 1)]
    a = [M[i][j] for i in range(neta) for j in range(nphi)]
    b = [A[i][j] for i in range(neta) for j in range(nphi)]
    doc = {"format": "cms-dimuon-resolution/correction-table/v1",
           "description": "Rochester UL2016 postVFP (RoccoR2016bUL.txt, set 0 member 0), data scale kScaleDT",
           "tables": [{"features": [{"name": "eta", "edges": etaedges}, {"name": "phi", "edges": phiedges}],
                       "a": a, "b": b}]}
    json.dump(doc, open(dst, "w"), indent=1)
    print(f"wrote {dst}: {neta} x {nphi} bins; a in [{min(a):.5f}, {max(a):.5f}], b in [{min(b):.2e}, {max(b):.2e}]")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
