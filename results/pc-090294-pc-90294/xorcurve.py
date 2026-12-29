"""Stationary-point certificate. Python 3, python-flint 0.9.0."""
from functools import lru_cache
from flint import arb as R, ctx

ctx.prec = 320
one = R(1)


def hull(u, v):
    return tuple(x.union(y) for x, y in zip(u, v))


@lru_cache(None)
def point(d, q):
    d, q = R(d), R(q)
    t = (d/(2-d))**2
    a, b, c, h = raw(d)
    f, g, i, j = raw(t)
    if q == 0:
        return a, b, c, g, i, b, c, g, i, one, one/3, R(0), R(0)
    aa, bb, _, hh = raw(d*(1-q))
    ff, gg, _, jj = raw(t*(1-q*q))
    w = (aa-a)/q
    v = (ff-f)/(q*q)
    l = q.atanh()/q
    return (a, b, c, g, i, w, (bb/(1-q)-w)/q, v,
            (gg/(1-q*q)-v)/(q*q), l, (1/(1-q*q)-l)/(2*q*q),
            h-hh, j-jj)


def raw(t):
    if t == 1:
        return one, one/3, one/5, one
    z = (1-t).sqrt()
    a = z.atanh()/z
    b = (1-t*a)/(2*(1-t))
    return a, b, (1-3*t*b)/(4*(1-t)), a+t.log()/2


def check(d0, d1, q0, q1):
    d, q = R(d0).union(R(d1)), R(q0).union(R(q1))
    n = 2-d
    a, b, c, g, i, w, wq, v, vs, l, ls, _, _ = hull(
        point(d1, q0), point(d0, q1))
    r = v/n
    k = d*a+l-(2-d*q)*q*r
    if q0 >= 0.5:
        dh = point(d0, q0)[12].union(point(d1, q1)[12])
        k = d*a+((1+q).log()+dh-d*(1-q)*q*q*r)/q
    s = 2*a*r-w*k
    if s > 0 or s < 0:
        return 1
    # On the upper half, dot is (1-q) times the q derivative at fixed information.
    e = 1-q
    if q0 >= 0.5:
        rate = e*(a+q*w)/(q*(a-e*w))
        bd = raw(R(d0)*(1-R(q1)))[1].union(raw(R(d1)*(1-R(q0)))[1])
        gd = raw((R(d0)/(2-R(d0)))**2*(1-R(q1)**2))[1].union(
            raw((R(d1)/(2-R(d1)))**2*(1-R(q0)**2))[1])
        ad = b*rate
        wd = (bd*(1+rate)-ad-e*w)/q
        vd = (4*rate*(gd-g)/n+2*q*gd/(1+q)-2*q*e*v)/(q*q)
        rd = (vd-r*d*rate)/n
        hd = 4*rate*(g-gd)/n+2*q*(one/2-gd)/(1+q)
        kd = d*(ad-a*rate)+(e/(1+q)+hd+d*e*q*q*(r*(1+rate)-rd)
                            -2*d*e*e*q*r-e*(k-d*a))/q
    else:
        # Here the derivative is with respect to -log d at fixed information.
        qd = q*(a-e*w)/(a+q*w)
        bd, cd = raw(R(d0)*(1-R(q1)))[1:3]
        gd, id2 = raw((R(d0)/(2-R(d0)))**2*(1-R(q1)**2))[1:3]
        ad = b
        if q0 >= 0.02:
            blo = raw(R(d1)*(1-R(q0)))[1]
            glo = raw((R(d1)/(2-R(d1)))**2*(1-R(q0)**2))[1]
            wd = (bd.union(blo)-b)/q+wq*qd
            vd = 4*(gd.union(glo)-g)/(n*q*q)+2*q*qd*vs
        else:
            wd = (2*c.union(cd)-b.union(bd))*one.union(1/(1-R(q1)))+wq*qd
            vd = 4*(2*i.union(id2)-g.union(gd))*one.union(1/(1-R(q1)**2))/n+2*q*qd*vs
        rd = (vd-r*d)/n
        kd = d*(b-a)+2*q*qd*ls-d*(q-qd)*q*r-(2-d*q)*(qd*r+q*rd)
    if 2*(ad*r+a*rd)-wd*k-w*kd > 0:
        return 2
    return 0


def entropy(z):
    return 1-((1-z)*(1-z).log()+(1+z)*(1+z).log())/R(4).log()


@lru_cache(None)
def inverse(i):
    lo, hi = R(0), R(1)
    for _ in range(48):
        mid = (lo+hi)/2
        diff = entropy(mid)-R(i)/2048
        if diff > 0:
            lo = mid
        elif diff < 0:
            hi = mid
        else:
            raise ArithmeticError("ambiguous entropy comparison")
    return lo.union(hi)


def ordering():
    for i in range(32, 1024):
        if i < 800:
            x, y = inverse(i+1), inverse(2048-i)
            if not entropy(y*y)-entropy(x*x)-1+R(i)/1024 > 0:
                raise ArithmeticError(i)
        else:
            x = inverse(i).union(inverse(i+1))
            y = inverse(2048-i).union(inverse(2047-i))
            if not x*(x*x).atanh()/x.atanh()+y*(y*y).atanh()/y.atanh() > 1:
                raise ArithmeticError(i)
    print("endpoint ordering OK")


def run():
    counts = [0, 0, 0]
    stack = [(2.**-i, 2.**(1-i), 1-2.**(1-j), 1-2.**-j, 0)
             for i in range(1, 29) for j in range(1, 49)]
    while stack:
        lo, hi, left, right, depth = stack.pop()
        status = check(lo, hi, left, right)
        counts[status] += 1
        if status:
            continue
        if depth >= 48:
            raise ArithmeticError((lo, hi, left, right))
        mid, center = (lo+hi)/2, (left+right)/2
        if (hi-lo)/hi >= (right-left)/(1-left) or center in (left, right):
            stack.extend(((lo, mid, left, right, depth+1),
                          (mid, hi, left, right, depth+1)))
        else:
            stack.extend(((lo, hi, left, center, depth+1),
                          (lo, hi, center, right, depth+1)))
    print(counts)


if __name__ == "__main__":
    ordering()
    run()
