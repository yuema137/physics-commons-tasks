# Five mandatory readouts in strict two-fault color-code preparation

For both codes of [PC-90529](https://github.com/OpenRSI-Foundation/physics-commons/issues/3752), every admissible circuit has at least **three MZ and two MX** operations, regardless of CX count, discarded wires, reuse or ideal randomness. More precisely, restrict the binary acceptance matrix to the MZ columns and to the MX columns separately. Their ranks are at least 3 and 2 respectively. These ranks need not add to the rank of the original matrix.

Consequently the minimum number of measurements for color17 is **exactly five**, attained at 44 CX by the [verified witness](https://github.com/QingyunQian/OpenProblemHunter/blob/7b5639f924d9ad6c9387bf7451807e25fb13f2e1/problems/PC-090529-color-twosided-breakthrough/color17.json). For color19 the corresponding interval is 5 to 6, using [the 56-CX witness](https://github.com/QingyunQian/OpenProblemHunter/blob/7b5639f924d9ad6c9387bf7451807e25fb13f2e1/problems/PC-090529-color-twosided-breakthrough/color19.json). In searching for cheaper CX circuits **all** readout counts below five can be dropped. At five, every noiseless bit must be deterministic and one may impose all five individual checks at no CX cost. Indeed, on a CSS state the joint X/Z readout distribution on disjoint sets factors: the expectation of any mixed parity factors into the expectations of its two pure parts by the CSS stabilizer criterion. Thus each deterministic parity has deterministic pure parts, and full column rank on each side forces every bit to be fixed. Strengthening acceptance preserves the fault conditions.

[The earlier formal reduction](https://github.com/OpenRSI-Foundation/physics-commons/issues/4916) and [the improved bounds](https://github.com/OpenRSI-Foundation/physics-commons/issues/5419) give CX intervals 32–44 and 36–56. The dimension of the full premeasurement auxiliary support in that reduction does not lower-bound the number of actual readouts. Here we use observable syndromes instead, and treat Z faults separately because odd weight-five logical words invalidate the even-parity argument. This settles a resource subproblem, not either CX minimum; neither numerical CX interval changes.

## Reduction to actual syndrome colors

Write $S$ for the X row space. Work in one error sector, with degeneracy space $D=S$ for X and $D=S^\perp$ for Z. Both have distance at least four and cover all sites. Defer measurements, with fresh wires for reused lifetimes. The final ideal data are pure, hence factor from all auxiliaries before readout, since averaging all ideal records gives that same pure marginal.

Label a segment by propagating a unit error of this sector to the end, recording its data mask modulo $D$ and the resulting flip vector of the tested parities (its color). Only MZ columns contribute for X, only MX for Z. Labels add linearly. Final data labels are $(e_i+D,0)$, called units. An input error stabilizing its preparation has zero label: it preserves the ideal state, so its final data part stabilizes the target and no tested parity flips. Every nonzero segment label can therefore be realized at a fault location (use the last operation on that wire, starting at preparation). Two such insertions at one location combine to an allowed fault or identity. Zero total color guarantees acceptance since a propagated Pauli only translates the ideal records and acts on the factored data. Thus a color-zero label is zero or a unit, and labels of equal color differ by a data mask of weight at most two modulo $D$.

Use one formal binary symbol per distinct nonzero label, with $[0]=0$. CX gives $[x]+[y]+[x+y]$, using its two output labels, since one input label is unchanged and the other is their sum. **Every** word of $D$ is a formal sum of these relations with all colored symbols canceled. To see this, propagate its final data Pauli backwards. Each substitution changes the formal sum by a gate relation or zero. The input Pauli stabilizes the product preparation up to sign, so each individual input factor has zero label. This argument does not require projected input labels to be independent.

By distance, a nontrivial relation is mixed (one unit and two same-color symbols) or a line (three distinct nonzero colors summing to zero). In particular every data site must occur on a mixed edge.

## X faults require three syndrome dimensions

Suppose the color dimension is at most two. There is at most one triple of line colors. Put $T$ equal to the span of weight-four words of $S$. For a color containing labels of both data parities, every opposite-parity pair differs by a unit, so the graph of all possible unit edges is complete bipartite. Path masks between fixed vertices are well-defined modulo $T$: rectangles give weight at most four in $S$ and generate the cycle space. Thus these colors have consistent vertex potentials modulo $T$, obtained by paths from a root, with differences represented by masks of weight at most two. Mixed edges contribute precisely their potential differences. A single-parity color has no mixed edges.

If no lines occur, cancellation now gives only $T$, impossible. In any selection canceling colored symbols, the line count is even. For color17, $S/T$ has dimension one and no word of weight at most six lies outside $T$. Even a single-parity color has consistent potentials: choose light lifts from a root; the discrepancy on a triangle has weight at most six and belongs to $S$. The sum of potentials on any two lines is zero modulo $T$ by the same weight-six argument applied to the three differences. Pairing lines therefore gives only $T$.

For color19, $S/T$ has dimension three, with the nonzero images of words of weight at most six forming a basis. If all three colors have both parities, the potential sums of lines differ pairwise by zero or a basis vector modulo $T$, again by lifting the three differences. Relative to a fixed line at most one nonzero basis vector can occur, as two distinct ones sum to a weight-two coordinate vector in this basis. Even selections therefore generate at most one quotient dimension.

Otherwise pair the selected lines by identical symbol at a single-parity color; this is possible since no mixed edge touches it. At least one remaining color has mixed edges. For each such pair the other two differences have equal coset modulo $S$, hence their light lifts agree modulo $T$ by distance of the discrepancy (at most four). If both remaining colors have consistent potentials the result is zero modulo $T$. If the last color is single-parity, choose light lifts from a fixed root as potentials. The only possible remainder for each line pair is its triangle discrepancy in this last color. The following finite check shows **all nonzero discrepancies within that color coincide** modulo $T$. Thus again the image has dimension at most one, a contradiction.

## Z faults require two syndrome dimensions

With just one nonzero color there are no lines. Translate the colored data labels in $\mathbb F_2^n/S^\perp$ so the endpoints of a mixed edge for site zero become $0,u_0$, where $u_i$ is column $i$ of $H$. The set is a clique under differences in the light set $\{0,u_i,u_i+u_j\}$. Inside this clique draw all unit edges labeled by their sites. Every formal cancellation is an even subgraph, so the cycle masks must span $S^\perp$. But the maximum cycle-image ranks are 8 and 5, below the required 9 and 10 respectively.

## Reproducible finite checks

The following is standalone Python. The clique recursion only needs to cover maximal cliques, since cycle-image rank is monotone. A maximal extension must include a candidate outside the open neighborhood of the pivot (possibly the pivot itself); branch on the first such candidate. Tree-path masks plus one edge give the fundamental cycles. For X, translate the single-parity root to zero. Every other vertex then has a two-site lift. Two conflicting root triangles could coexist only if every cross difference were also light. The final count checks precisely this obstruction.

```python
from itertools import combinations

H17 = [(0,1,2,3),(0,2,4,5),(4,5,8,9),(6,7,10,11),
       (8,9,12,13),(10,11,14,15),(7,11,15,16),(2,3,5,6,9,10,13,14)]
H19 = [(0,1,2,3),(0,2,4,6),(11,12,13,14),(0,1,4,5,7,8),
       (5,8,15,18),(15,16,17,18),(9,10,11,14),
       (7,8,9,10,15,16),(4,6,7,10,11,12)]

def span(rows):
    s = {0}
    for x in rows:
        s |= {x ^ y for y in s}
    return s

def check(H):
    n = 2*len(H)+1
    S = span(sum(1<<i for i in h) for h in H)
    T = span(x for x in S if bin(x).count('1') == 4)
    short = {min(x^t for t in T) for x in S if bin(x).count('1') <= 6}
    assert len(S) == 2**len(H) and min(bin(x).count('1') for x in S if x) == 4
    assert all(any(x>>i & 1 for x in S) for i in range(n))
    assert all(bin(x&y).count('1') % 2 == 0 for x in S for y in S)
    assert len(span(T | short)) == (len(T) if n == 17 else len(S))
    print(n, len(S), len(T), len(short))
    u = [sum(1<<j for j,h in enumerate(H) if i in h) for i in range(n)]
    assert len(set(u)) == n and not set(u) & {x^y for x in u for y in u}
    light = {0,*u,*(x^y for x,y in combinations(u,2))}
    adj = {v:{v^x for x in light if x} for v in light}
    def rank(c):
        paths, piv = {}, {}
        for a in c:
            if a in paths: continue
            paths[a] = 0
            q = [a]
            for x in q:
                for i,y in enumerate(u):
                    z = x^y
                    if z not in c: continue
                    v = paths[x]^(1<<i)
                    if z not in paths:
                        paths[z] = v
                        q.append(z)
                    v ^= paths[z]
                    while v:
                        j = v.bit_length()
                        if j not in piv:
                            piv[j] = v
                            break
                        v ^= piv[j]
        return len(piv)
    def extend(c,p):
        if not p: return rank(c)
        z = max(p,key=lambda v:len(p & adj[v]))
        best = 0
        for v in p-adj[z]:
            p.remove(v)
            best = max(best,extend(c|{v},p & adj[v]))
        return best
    print(extend({0,u[0]},adj[0]&adj[u[0]]))
    if n == 19:
        def red(x): return min(x^y for y in S)
        L = {red((1<<i)|(1<<j)):(1<<i)|(1<<j) for i,j in combinations(range(n),2)}
        L[0] = 0
        edges = []
        for x,y in combinations(L,2):
            if x^y in L:
                d = min((L[x]^L[y]^L[x^y])^t for t in T)
                if d: edges.append((x,y,d))
        print(len(edges),sum(d!=e and all((i^j) in L for i in (x,y) for j in (a,b))
                             for (x,y,d),(a,b,e) in combinations(edges,2)))

check(H17)
check(H19)
```

Output: `17 256 128 1`, `8`, `19 512 64 4`, `5`, `1026 0`. Integer minima modulo a binary subspace are linear representatives by binary row reduction, so XOR of reduced masks already gives a reduced mask.
