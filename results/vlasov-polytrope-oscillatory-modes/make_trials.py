"""Generate (floating point, NOT part of the certificate) the trial-function JSONs once.
They are then frozen and only read by prove.py."""
import sys, json
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import trial as T

SPECS = [("1/10", 0.1, (0, 0.5, 1), 4), ("1/2", 0.5, (0, 0.5, 1), 4), ("1", 1.0, (0, 0.5, 1), 4),
         ("11/10", 1.1, (0, 0.5, 1), 4), ("6/5", 1.2, (0, 0.5, 1, 1.5, 2), 6),
         ("61/50", 1.22, (-0.25, 0, 0.25, 0.5, 0.75, 1, 1.5, 2), 6),
         ("611/500", 1.222, (-0.25, 0, 0.25, 0.5, 0.75, 1, 1.5, 2), 6)]
if __name__ == "__main__":
    for ks, kf, al, N in SPECS:
        out = "trial_k%s.json" % ks.replace("/", "_")
        d = T.build(kf, tuple(float(a) for a in al), N)
        json.dump(d, open(out, "w"), indent=1)
        print(out, d["lam_float"], d["gap_float"])
