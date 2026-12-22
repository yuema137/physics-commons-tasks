"""Is Tucker's fine cover (ResultFile, 7259 cells and their mirror images) contained in Immler's coarse cover, and do
the two branches of the fine cover correspond to the upper and lower coarse cells?"""
import re, sys, math
coarse_txt = open(sys.argv[1]).read(); fine = [l.split() for l in open(sys.argv[2]) if l.strip()]
up = []
for line in coarse_txt.splitlines():
    if re.match(r"\s*Result (True|False)", line):
        n = re.findall(r"-?\d+(?:\.\d+)?", line); up.append(tuple(map(int, n[4:8])))
lo = [(-x1, -x0, -y1, -y0) for x0, x1, y0, y1 in up]
cells = [(int(r[0]), int(r[1])) for r in fine]
print("fine cells in the file:", len(cells), "distinct:", len(set(cells)))
allc = cells + [(-u, -v) for u, v in cells]
print("with mirror images:", len(set(allc)))
K2, K3 = (9 + math.sqrt(1201)) / 20, (9 - math.sqrt(1201)) / 20
def inside(c, R):   # fine cell [u-1,u+1]x[v-1,v+1] inside padded coarse source [x0-1,x1+1]x[y0-1,y1+1]
    u, v = c; x0, x1, y0, y1 = R
    return x0 - 1 <= u - 1 and u + 1 <= x1 + 1 and y0 - 1 <= v - 1 and v + 1 <= y1 + 1
stats = {}
bad = 0
for c in set(allc):
    inU = any(inside(c, R) for R in up); inL = any(inside(c, R) for R in lo)
    u, v = c
    # sign of y - x on the cell (corners), y - x = (K2-1) x1 + (K3-1) x2
    vals = [(K2 - 1) * (u + a) + (K3 - 1) * (v + b) for a in (-1, 1) for b in (-1, 1)]
    side = "y<x" if max(vals) < 0 else ("y>x" if min(vals) > 0 else "straddles")
    key = (("U" if inU else "") + ("L" if inL else "") or "none", side)
    stats[key] = stats.get(key, 0) + 1
    if not (inU or inL): bad += 1
print("fine cells not inside a single coarse source:", bad)
for k in sorted(stats): print("  coarse", k[0], "| fine side", k[1], ":", stats[k])
