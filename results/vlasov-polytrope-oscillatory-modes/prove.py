"""Certificate check (no floating-point step): reads a FROZEN trial-function JSON (G5),
lambda_up := rigorous upper bound of its Rayleigh quotient, T_up := rigorous upper bound of
sup_{D0} T.  If lambda_up < 4 pi^2 / T_up^2 (strict, Arb), L has an eigenvalue below
sigma_ess (Straub thesis Lemma 4.5.16).

usage: prove.py K TRIAL_JSON M REL      (K exact rational string, e.g. 61/50)
"""
import sys, json, time
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from flint import arb
from steady import PI
from run_period import sup_T
from ritz_rig import Trial, integrate


def prove(kstr, jf, m, rel, nsub=8):
    t1 = time.time()
    d = json.load(open(jf))
    assert abs(d["k"] - float(arb(kstr).mid())) < 1e-12, "trial file is for a different k"
    ss, pb, T_up, T00 = sup_T(kstr, rel, m, verbose=True)
    t2 = time.time()
    tr = Trial(ss, d)
    num, den = integrate(ss, tr, nsub=nsub)
    assert num.is_finite() and den.is_finite() and den > 0
    lam_up = (num / den).upper()
    t3 = time.time()
    gap_lo = (4 * PI**2 / T_up**2).lower()
    assert lam_up.is_finite() and gap_lo.is_finite()
    ok = bool(lam_up < gap_lo)
    print(f"k={kstr} [trial {jf.rsplit('/',1)[-1]}, alphas={d['alphas']}, N={d['N']}, m={m}, rel={rel}, nsub={nsub}]: "
          f"lambda_up={float(lam_up.mid()):.9f}; T_up={float(T_up.mid()):.8f}; "
          f"gap_lo=4pi^2/T_up^2={float(gap_lo.mid()):.9f}; margin gap_lo/lambda_up={float((gap_lo/lam_up).mid()):.6f}; PROVED={ok}")
    print(f"   times: supT {t2-t1:.1f}s, Rayleigh {t3-t2:.1f}s; R={ss.R}; Taylor steps={len(ss.steps)}")
    return ok


if __name__ == "__main__":
    prove(sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4])
