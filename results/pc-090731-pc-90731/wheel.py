from itertools import combinations
from math import prod


def positive(A):
    # Fraction-free symmetric elimination: pivots are leading minors.
    prev = 1
    for i in range(len(A)):
        pivot = A[i][i]
        assert pivot > 0
        for j in range(i + 1, len(A)):
            for k in range(i + 1, len(A)):
                v = pivot * A[j][k] - A[j][i] * A[i][k]
                assert v % prev == 0
                A[j][k] = v // prev
        prev = pivot


for n in range(8):
    basis = [x for x in range(128) if bin(x).count('1') == n]
    A = [[0] * len(basis) for x in basis]
    for r, x in enumerate(basis):
        s = [2 * ((x >> i) & 1) - 1 for i in range(7)]
        A[r][r] = 4 * 795 - 2 * (619 * s[0] + 173 * sum(s))
        for i in range(1, 7):
            for j, xy, zz in [(0, 348, 380), (i % 6 + 1, 152, 120)]:
                A[r][r] += zz * s[i] * s[j]
                if s[i] != s[j]:
                    A[r][basis.index(x ^ (1 << i) ^ (1 << j))] += 2 * xy
    assert A == list(map(list, zip(*A)))
    positive(A)
print("8 wheel sectors positive")

sites = [(0,0),(1,0),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,1),(2,-1),(2,0)]
edges = []
for i, (x,y) in enumerate(sites[:2]):
    for j, (a,b) in enumerate(sites):
        u,v = x-a,y-b
        if j > i and u*u+u*v+v*v == 1:
            edges.append((i,j))
assert len(edges) == 11


def key(points):
    images = []
    for _ in range(6):
        for a in (sorted(points), sorted((y,x) for x,y in points)):
            images.append(tuple((x-a[0][0],y-a[0][1]) for x,y in a))
        points = [(-y,x+y) for x,y in points]
    return min(images)


coef = [
    83805,82053,80392,-10338,212170,0,1295,0,8469,58679,
    189027,0,0,193077,0,-60,0,54414,20185,0,
    0,55122,-18542,16250,0,0,55082,-17196,20914,1413,
    57606,-12340,23469,4489,0,0,60341,-35109,3843,28178,
    6686,33605,-17704,4174,0,-766,0,-19929,13835,2444,
    -1290,-39391,70529,93645,-120564,46035,-40264,0,-5620,-86882,
    35391,-7079,0,21123,-12772,12513,-3438,6480,0,-4068,
    1383,-13096,-3835,-7236,-588,0,0,-7005,11782,0,
    5962,2731,7533,-8716,13342,2321,5735,4110,-9415,-13852,
    -7689,2972,4165,-3055,13531,0,56969,-31637,3184,-10273]
first = {}
rows = []
for k in (2,4):
    for I in combinations(range(10),k):
        K = key([sites[i] for i in I])
        if K in first:
            rows.append((I,first[K]))
        else:
            first[K] = I
assert len(rows) >= len(coef) == 100
worst = None
for outside in range(256):
    total = 0
    for pair in range(4):
        x = 4 * outside + pair
        s = [1 - 2 * ((x >> i) & 1) for i in range(10)]
        n = sum(s[i] == s[j] for i,j in edges)
        w = 2**(11-n)
        correction = sum(c * (prod(s[i] for i in I) - prod(s[i] for i in J))
                         for c,(I,J) in zip(coef,rows))
        total += w * (500000 + 750000*s[0]*s[1] + correction)
        if s[0] != s[1]:
            # Among ten external edges exactly 10-n agree after swapping.
            total -= 750000 * 2**6
    worst = total if worst is None else max(worst,total)
assert worst < 0
print("256 boundary tests, largest signed numerator:", worst)
