"""Longest run on one branch allowed by the verified coarse cover of the Lorenz return map
(F. Immler, AFP entry Ordinary_Differential_Equations, release of 2017-10-10, Ex/Lorenz/Result_File_Coarse.thy).
Each Result has a source rectangle (gridx0..gridx1, gridy0..gridy1) and a return rectangle
(inf_retx..sup_retx, inf_rety..sup_rety); results = upper list + mirrored list; res -> res' iff
inf_retx <= gridx1' and gridx0' <= sup_retx and inf_rety <= gridy1' and gridy0' <= sup_rety (get_results)."""
import re, sys
from functools import lru_cache
txt = open(sys.argv[1]).read()
rows = []
for line in txt.splitlines():
    if not re.match(r"\s*Result (True|False)", line): continue
    nums = re.findall(r"-?\d+(?:\.\d+)?", line)
    assert len(nums) == 12, line
    rows.append([None] * 5 + nums[4:])
print("results parsed:", len(rows), "| 'Result' occurrences in file:", len(re.findall(r"\bResult (True|False)", txt)))
up = [tuple(map(int, r[5:])) for r in rows]                       # x0 x1 y0 y1 rx0 ry0 rx1 ry1
mirror = lambda r: (-r[1], -r[0], -r[3], -r[2], -r[6], -r[7], -r[4], -r[5])
res = up + [mirror(r) for r in up]
is_upper = lambda r: 5 * r[3] >= 2 * r[0]
U = [is_upper(r) for r in res]
print("upper flags: listed", sum(U[:len(up)]), "of", len(up), "; mirrored", sum(U[len(up):]), "of", len(up))
def succ(i):
    r = res[i]
    return [j for j, s in enumerate(res) if r[4] <= s[1] and s[0] <= r[6] and r[5] <= s[3] and s[2] <= r[7]]
S = [succ(i) for i in range(len(res))]
print("elements without successor:", sum(1 for s in S if not s))
# do sources of upper and lower elements overlap (with the +-1 padding of ivl_of_resultrect)?
ov = sum(1 for i in range(len(res)) for j in range(len(res)) if U[i] and not U[j]
         and res[i][0] - 1 <= res[j][1] + 1 and res[j][0] - 1 <= res[i][1] + 1 and res[i][2] - 1 <= res[j][3] + 1 and res[j][2] - 1 <= res[i][3] + 1)
print("pairs (upper, lower) with overlapping padded sources:", ov)
for side, name in ((True, "upper"), (False, "lower")):
    V = [i for i in range(len(res)) if U[i] == side]
    G = {i: [j for j in S[i] if U[j] == side] for i in V}
    # cycle detection and longest path (number of vertices) by DFS
    color = {}; order = []; cyc = False
    sys.setrecursionlimit(100000)
    def dfs(v):
        global cyc
        color[v] = 1
        for w in G[v]:
            if color.get(w) == 1: cyc = True
            elif w not in color: dfs(w)
        color[v] = 2; order.append(v)
    for v in V:
        if v not in color: dfs(v)
    if cyc: print(name, "branch: the same-branch relation has a cycle"); continue
    longest = {}
    for v in order: longest[v] = 1 + max([longest[w] for w in G[v]], default=0)
    entered = [v for v in V if any(v in S[i] for i in range(len(res)) if U[i] != side)]
    exits = {v for v in V if any(U[j] != side for j in S[v])}
    # longest path that starts at a cell reachable from the other branch and ends at a cell that can leave
    le = {}
    for v in order:
        best = 1 if v in exits else None
        for w in G[v]:
            if le.get(w) is not None: best = max(best or 0, 1 + le[w])
        le[v] = best
    print(f"{name} branch: {len(V)} cells, acyclic; longest chain of same-branch cells: {max(longest.values())}; "
          f"longest chain entered from the other branch and able to leave: {max(le[v] for v in entered if le[v] is not None)}")

# periodic words (+^k -): a closed walk with pattern (U^k L)^m must exist in the relation if the word is realized
def reach_after_k(side, k):
    """for every cell l of the other branch: set of other-branch cells reachable through exactly k cells of branch `side`"""
    V = [i for i in range(len(res)) if U[i] == side]; O = [i for i in range(len(res)) if U[i] != side]
    T = {}
    for l in O:
        cur = {j for j in S[l] if U[j] == side}
        for _ in range(k - 1):
            cur = {w for v in cur for w in S[v] if U[w] == side}
            if not cur: break
        T[l] = {w for v in cur for w in S[v] if U[w] != side}
    return T
def has_closed_walk(T):
    color = {}
    def dfs(v):
        color[v] = 1
        for w in T[v]:
            if color.get(w) == 1 or (w not in color and dfs(w)): return True
        color[v] = 2; return False
    return any(v not in color and dfs(v) for v in T)
for k in range(30, 41):
    out = []
    for side, name in ((True, "upper"), (False, "lower")):
        T = reach_after_k(side, k)
        out.append(f"{name}: closed walk of pattern (S^{k} O)^m exists: {has_closed_walk(T)}; cells with a continuation: {sum(1 for v in T if T[v])}")
    print(f"k = {k}: " + " | ".join(out))
