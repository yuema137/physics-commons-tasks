"""PC-90670: outward integer bounds; run with assertions enabled."""
from decimal import Decimal, getcontext
from functools import lru_cache
from math import isqrt, sqrt

getcontext().prec = 40
S = 10**12
cut = 19*S//100


def up(n, d):
    return -(-n//d)


def root(x):
    return isqrt(x*S)


@lru_cache(None)
def h(p):
    assert 0 <= p <= S
    if not p:
        return 0
    return int(-p*(Decimal(p)/S).ln())-1


def H(p, t=0, w=0):
    return h(p)+h(S-p-t-w)+h(t)+h(w)


def U(r, t, upper):
    # r is a lower (upper) bound on sqrt(a) for an upper (lower) result.
    assert t < r
    n = S*S//2-r*t
    d = S*(r-t)**2
    return up(n*n, d) if upper else n*n//d


def dual(p, P, t, T, w, W, l, u, x, v, paired):
    # Floating point only proposes nonnegative multipliers and a tangent.
    s = (l+u)/(2*S)
    y = (t+T)/(2*S)
    z = (w+W)/(2*S)
    X = x/S
    for slope in (.375, .55, .2, .8):
        c = 1/sqrt(1+slope*slope)
        d = c*slope
        e = (c+d)/2
        g = (c-X*d)/2
        r = .5+g*g
        if paired or y*sqrt(max(0, r-e*e-g*g)) <= z*g:
            lam = sqrt((y*y+z*z)/max(.000001, r-e*e))
            b = 0
        else:
            lam = z/sqrt(max(.000001, r-e*e-g*g))
            b = max(0, int(S*(y-lam*g)))
        a = max(0, int(S*(s-lam*e))-b)
        n2 = (max(abs(l-a-b), abs(u-a-b))**2
              + max(abs(t-b), abs(T-b))**2 + W*W)
        if root(p) < b or 3*(root(p)-b)**2 < 2*n2:
            continue
        nu = max(1, int(S*lam))
        C, D = int(S*c), int(S*d)
        # 4 S^3 K y0
        i = S*S*C+x*S*D
        j = x*S*C+(2*S*S-x*x)*D
        # 4 S^4 (A - nu K y0), in unscaled units
        m = root(P)+1
        q = 2*S**3*(m+a+2*b)-nu*i
        r0 = 2*S*S*((m-b)*x+(a+b)*S)-nu*j
        linear = up(isqrt(q*q+r0*r0)+1, 4*S**3)
        const = up(n2, 2*nu)+up(nu*(4*S**4+C*i+D*j), 8*S**4)
        if linear+const < v:
            return True
    return False


def certify(f, F, paired):
    v = root(f)
    b = up(S-f, 3)
    r = root(S//2-b)
    R = root(S//2-(S-F)//3)+1
    samp = 19*S//1000
    goal = H(U(R, samp, False), samp*samp//S)+10
    assert goal < min(H(60*S//100), H(82*S//100, 6*S//100, 6*S//100))
    assert H(U(r, cut, True), cut*cut//S) > goal
    assert U(r, cut, True)+2*cut*cut//S < S
    stack = [(60*S//100, 82*S//100, cut, 45*S//100, 0, 45*S//100)]
    nodes = 0
    while stack:
        p, P, t, T, w, W = stack.pop()
        nodes += 1
        if paired:
            w, W = t, T
        t, W = max(t, w), min(T, W)
        if t > T or w > W:
            continue
        tt, ww = t*t//S, w*w//S
        P = min(P, U(r, T, True), S-2*tt-ww)
        if P < p or H(P, tt, ww) > goal:
            continue
        l = max(t, isqrt(max(0, S*(S-P)-T*T-W*W)))
        u = isqrt(S*(S-p)-t*t-w*w)+1
        if l > u:
            continue
        M = up((S-p)*S, p)
        k = isqrt(S*S-M*M)
        gap = max(0, S-up(2*S*(isqrt(b*S*S//p)+1), k))
        cap = M-(S-M)*gap*gap//(S*S)
        assert cap >= 0
        x = min(M, isqrt(cap*cap+up((S-k)**2, 4))+1)
        if 2*cap >= M and M <= S//2:
            x = min(x, isqrt(max(up(M*M+(S-k)**2, 4),
                                 cap*cap+up(M*M*(M-cap)**2, k*k)))+1)
        if dual(p, P, t, T, w, W, l, u, x, v, paired):
            continue
        box = [p, P, t, T, w, W]
        axis = max(range(0, 4 if paired else 6, 2),
                   key=lambda i: (box[i+1]-box[i])*(3 if i == 0 else 1))
        if box[axis+1]-box[axis] < 100:
            raise ArithmeticError(box)
        mid = (box[axis]+box[axis+1])//2
        left = box.copy()
        left[axis+1] = mid
        box[axis] = mid
        stack.extend((box, left))
    return nodes


if __name__ == '__main__':
    grid = [6822, 6823, 6824, 6825, 6827, 6830, 6840, 6850, 6860,
            6870, 6880, 6890, 6900]
    for i, j in zip(grid, grid[1:]):
        print(i, *(certify(i*S//10000, j*S//10000, paired)
                   for paired in (False, True)), flush=True)
