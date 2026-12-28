"""Integer-only proof of the degree-six cosine oscillation inequality."""
from itertools import combinations
from math import comb, gcd

R = 10000
half = (10000, 9914, 9659, 9239, 8660, 7934, 7071, 6088, 5000, 3827, 2588, 1305)
nodes = half + (0,) + tuple(-x for x in reversed(half))


def direction(roots):
    p = [1]
    for i in roots:
        a = nodes[i]
        p = [-a*p[0]] + [x-a*y for x, y in zip(p, p[1:])] + [p[-1]]
    return p


def eval_at(p, x):
    v = 0
    for a in reversed(p):
        v = v*x+a
    return v


def limits(p, d):
    # Initial control points for p(R*(2t-1)), scaled by 60.
    q = [x*R**i for i, x in enumerate(p)]
    power = [2**j*sum(q[i]*comb(i, j)*(-1)**(i-j) for i in range(j, 7))
             for j in range(7)]
    ctrl = [sum(power[j]*comb(i, j)*(60//comb(6, j)) for j in range(i+1))
            for i in range(7)]
    stack = [(ctrl, 0)]
    lower = upper = 0
    while stack:
        line, level = stack.pop()
        if level == 6:
            lower = min(lower, *line)
            upper = max(upper, *line)
            continue
        left, right = [], []
        for j in range(7):
            left.append(line[0] << (6-j))
            right.append(line[-1] << (6-j))
            line = [x+y for x, y in zip(line, line[1:])]
        stack.extend(((left, level+1), (right[::-1], level+1)))
    return upper-lower, 60*d*2**36


def certify(p, d):
    q = [x*R**i for i, x in enumerate(p)]
    sq = sum(x*y*comb(i+j, (i+j)//2)*2**(12-i-j)
             for i, x in enumerate(q) for j, y in enumerate(q) if (i+j)%2 == 0)
    loss = 4096*d*d-sq
    width, scale = limits(p, d)
    assert 400*scale*loss >= 33*width*4096*d*d


def walk():
    if not __debug__:
        raise RuntimeError("Run without -O")
    todo = [([1]+[0]*6, 1), ([-1]+[0]*6, 1)]
    seen = set()
    while todo:
        p, d = todo.pop()
        key = (*p, d)
        if key in seen:
            continue
        seen.add(key)
        vals = [eval_at(p, x) for x in nodes]
        assert max(map(abs, vals)) <= d
        active = [i for i, x in enumerate(vals) if abs(x) == d]
        assert len(active) >= 7
        if any(p[1:]):
            certify(p, d)
        for roots in combinations(active, 6):
            q = direction(roots)
            signs = {vals[i]*eval_at(q, nodes[i]) > 0 for i in active if i not in roots}
            if len(signs) != 1:
                continue
            if True in signs:
                q = [-a for a in q]
            num, den = 1, 0
            for x, v in zip(nodes, vals):
                u = eval_at(q, x)
                if not u:
                    continue
                gap = d-v if u > 0 else d+v
                if gap*den < num*abs(u):
                    num, den = gap, abs(u)
            assert num > 0 and den > 0
            z = [a*den+b*num for a, b in zip(p, q)]
            common = gcd(d*den, *z)
            todo.append(([a//common for a in z], d*den//common))
    print("vertices including both constants:", len(seen))


if __name__ == "__main__":
    walk()
