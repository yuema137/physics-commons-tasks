"""Convert certificate_<dV>.pkl to a plain JSON certificate (rationals as [num, den])."""
import sys, pickle, json
from setup_sos import MOMENT, PHI, UVAL, TAG
d = pickle.load(open(f"certificate_{TAG}{sys.argv[1]}.pkl", "rb"))
out = dict(system="Lorenz sigma=10 rho=28 beta=8/3", moment=str(PHI), bound=int(UVAL),
           scale=[str(s) for s in d["scale"]],
           note="V(x,y,z) = sum c * X^i Y^j Z^k with X=x/sx, Y=y/sy, Z=z/sz; "
                "bound - moment - f.grad V = sum_b (B_b^T m_b)^T W_b (B_b^T m_b), b in {even, odd}",
           V_monomials=[list(m) for m in d["Vmon"]], V_coeffs=[[str(p), str(q)] for p, q in d["c"]],
           monomials_even=[list(m) for m in d["Me"]], monomials_odd=[list(m) for m in d["Mo"]],
           B_even=[[[str(p), str(q)] for p, q in r] for r in d["Be"]],
           B_odd=[[[str(p), str(q)] for p, q in r] for r in d["Bo"]],
           W_even=[[[str(p), str(q)] for p, q in r] for r in d["We"]],
           W_odd=[[[str(p), str(q)] for p, q in r] for r in d["Wo"]])
json.dump(out, open(f"certificate_{TAG}{sys.argv[1]}.json", "w"))
print("wrote", f"certificate_{TAG}{sys.argv[1]}.json")
