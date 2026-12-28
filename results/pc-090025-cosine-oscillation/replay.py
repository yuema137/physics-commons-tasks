"""Reweight the unmodified Zhang-Cui endpoint certificates, before maxima."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys


def replay(name, target, second):
    data = json.loads(Path(__file__).with_name(name + ".json").read_text())
    assert data["mu"] == ("0.0" if name == "load" else "0.375")
    if second:
        import audit
        from multiprocessing import Pool
        with Pool(2) as pool:
            columns = pool.map(audit.check_job, [(i, c, data)
                               for i, c in enumerate(audit.cases())])
        result = list(zip(*columns))
    else:
        import verify
        result = verify.run(data)[1]
    assert len(result) == len(data["entries"]) == 100
    total = F(0)
    for row, params in zip(result, data["entries"]):
        assert len(row) == len(params) == 13
        total += max(v-F(p[2], 25*10**7) for v, p in zip(row, params))
    print(name, total/100, float(total/100), flush=True)
    assert total/100 < target


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    for name, target in (("load", F(153174, 100000)), ("friction", -F(2082, 100000))):
        replay(name, target, "--audit" in sys.argv)
    ratio = F(3, 8)*(1+F(2082, 153174))
    print("ratio strictly above", ratio, float(ratio))
    assert ratio > F(38009, 100000)
