"""Exact checker. No solver, floating point, or third-party packages."""
from functools import lru_cache
import json
from pathlib import Path


@lru_cache(None)
def K(n, j, w):
    # Coefficients of (1-z)^w (1+z)^(n-w), via its logarithmic derivative.
    a, b = 0, 1
    for i in range(j):
        num = (n - 2*w)*b - (n - i + 1)*a
        assert num % (i+1) == 0
        a, b = b, num // (i+1)
    return b


def verify(key, left, right, points, mark=None, rank=False):
    terms = data.pop(key)
    assert terms
    for row in terms:
        assert all(type(x) is int for x in row)
        if mark is None:
            i, j, s, t, sign, mult = row
            z = 0
        else:
            i, j, z, s, t, sign, mult = row
        assert mult > 0 and sign in (-1, 1)
        if i == -1:
            assert rank and row[:-1] == [-1, 0, 0, 0, 1]
            continue
        assert 0 <= i <= left and 0 <= j <= right
        assert z in (0, 1) and s in (0, 1) and t in (0, 1)
        if sign == -1:
            assert s == t == 0
            assert i+j+z in (1, 2, 3, 5) or (mark is not None and z == 1 and i+j == 6)
    scores = []
    for u, v, c in points:
        total = 0
        for row in terms:
            if mark is None:
                i, j, s, t, sign, mult = row
                z = 0
            else:
                i, j, z, s, t, sign, mult = row
            if i == -1:
                total += mult*((1 << (left//2))*(u == 0)-1)
                continue
            x = u - (c if mark == 1 else 0)
            y = v - (c if mark == 0 else 0)
            assert 0 <= x <= left and 0 <= y <= right
            total += mult*sign*(-1)**(s*(u//2)+t*(v//2)+z*c)*K(left,i,x)*K(right,j,y)
        scores.append(total)
    assert max(scores) < 0, (key, max(scores))
    print(key, len(scores), max(scores))


def support(w):
    return [i for i in range(w+1) if i % 2 == 0 and i != 2 and w-i >= 7]


def split(n, w):
    return [(u,v,0) for u in support(w) for v in range(0,n-w+1,2)
            if u+v <= n-w and u+n-w-v <= n-w]


if not __debug__:
    raise RuntimeError("Run without -O")
data = json.loads(Path(__file__).with_name("witnesses.json").read_text())
for w in range(7,23,2):
    verify("support"+str(w), w, 0, [(u,0,0) for u in support(w)], rank=True)
for n in range(23,74,2):
    w = 23 if n <= 67 else 27
    if n >= w+2:
        verify("global"+str(n), n, 0, [(u,0,0) for u in range(0,n-w-1,2)])
    verify("split"+str(n), w, n-w, split(n,w))
for w,p in [(23,1),(25,0),(25,1)]:
    pts = [(u,v,c) for u,v,_ in split(69,w) for c in (0,1)
           if 0 <= u-p*c <= w-p and 0 <= v-(1-p)*c <= 69-w-(1-p)]
    verify(f"marked{w}{p}", w-p, 69-w-(1-p), pts, mark=p)
assert not data
print("PASS")
