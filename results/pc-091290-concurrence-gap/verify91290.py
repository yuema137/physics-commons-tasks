"""Integer rectangle certificate for PC-91290; Python 3.8+."""
from math import isqrt

M = 125 * 2**30
G = 53 * (M // 125)


def certify(k):
    todo = [(G, M, M, 2*M, 0)]
    leaves = depth = 0
    while todo:
        l, u, v, w, j = todo.pop()
        a = isqrt(M*M - l*l) + 1
        h = max(0, v - M - ((2*M - v)*a + 2*M - 1)//(2*M))
        # Upper bound on 16 M^4 V.
        t2 = 2*u*u if not k else M*M + u*u
        lo, hi = (l - G)*v, (u - G)*w
        V16 = max(16*hi*hi, 8*M*M*t2 + 4*M*M*(w*w - M*M - 3*h*h)
                  + (4*M*M - v*v)*a*a)
        # Upper bound on M^2 L.
        L = (isqrt(3*V16//2 - 8*lo*lo) + 3 - lo)//3
        left = l**4 if not k else l*l*M*M
        if 4*left*M**3 > (u - G)*L*(L + hi)**2:
            leaves += 1
            depth = max(depth, j)
            continue
        if j >= 30:
            raise ArithmeticError((l, u, v, w))
        m, n = (l + u)//2, (v + w)//2
        for x, y in ((l, m), (m, u)):
            for z, b in ((v, n), (n, w)):
                todo.append((x, y, z, b, j + 1))
    return leaves, depth


for endpoint in (0, 1):
    print(endpoint, *certify(endpoint))
