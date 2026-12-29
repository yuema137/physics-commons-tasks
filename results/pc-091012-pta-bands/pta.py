"""Outward-rounded real balls for the shifted ring disks."""
from flint import arb as A, ctx

ctx.prec = 100
one = A(1)
a = (1-1/A(3).sqrt())/2
b = 1-a
budget = A("4.41")


def check(test):
    if not test:
        raise ArithmeticError("uncertified comparison")


def tail(t, k=5):
    return 7*t*t*(-k*t/7).exp()


def increasing(x, fun):
    lo, hi = x.lower(), x.upper()
    return (fun(lo) if lo > 0 else one).union(fun(hi) if hi > 0 else one)


def disk(s, x):
    # s >= 0; x is signed in the polar limit.
    if s > 30:
        return A(0), tail(s.lower(), 3)
    l = increasing(abs(x), lambda v: v.sinh()/v)
    u = increasing(abs(x), lambda v: v/v.tanh())+2*x
    h = increasing(s, lambda v: v.sinh()/v)
    amp = (2*x).exp()*(l/h)**2
    center = amp*(1-2*u*h*(-s).exp())
    radius = amp*(1+2*abs(s.cosh()-u*h))
    return center, radius


def estimate(case, p, xi, part):
    def error(i):
        return (sum((xi-v)**i for v in (a,b)[:part]))/2-xi**(i+1)/(i+1)

    d1, d2 = error(1), error(2)
    if case == 0:
        center = -8*p*d1
    else:
        y = p
        u = (1-y)**2/4+y*xi
        center = 0 if case == 1 and part == 0 else -28*(d1/u-3*y*d2/(2*u*u))
    radius = A(0)
    for k in range(1-case if 1 <= case <= 11 else -3,4):
        for v in (a,b):
            if case == 0:
                s, x = p*abs(k+v-xi), A(0)
            elif case < 12:
                j = case+k
                x = (((j-1)**2+(2*j-1)*v)/((case-1)**2+(2*case-1)*xi)).log()/2
                s = 7*(2*j-1)*abs(x)
            else:
                tau = 1+2*k*y
                H = k+(k*k-k)*y+tau*v-xi
                den = 2*u+y*H
                check(den > 0)
                t = y*H/den
                check(abs(t) < 1)
                x = t.atanh()
                s = 7*tau*abs(H)/den*increasing(abs(t), lambda r: r.atanh()/r)
            c, r = disk(s,x)
            center += c
            radius += r
    return abs(center)+radius


def prove(case, p0, p1, left, right, part, depth=0):
    val = estimate(case, p0.union(p1), left.union(right), part)
    if val < budget + (A(".9") if case else -A(".45")):
        return 1
    if depth >= 30:
        raise ArithmeticError(case, p0, p1, left, right, val)
    if case in (0,12) and (p1-p0)*(1 if case == 12 else one/70) > right-left:
        mid = (p0+p1)/2
        return sum(prove(case, l, r, left, right, part, depth+1)
                   for l,r in ((p0,mid),(mid,p1)))
    mid = (left+right)/2
    return sum(prove(case, p0, p1, l, r, part, depth+1)
               for l,r in ((left,mid),(mid,right)))


def main():
    w = A(5)/2
    allowance = 8*tail(A(21))+2*tail(7*A(11).log())+2*3087*A(".14")*(w**-13+w**-12/6)
    check(allowance < A(".044"))
    check(7*(a/A(".00011")).log()/2 > 26)
    check(8*tail(A(26),3) < budget)
    for case in range(13):
        p0,p1 = (A(14),A(17)) if not case else ((A(0),one/23) if case == 12
                                                else (one/(2*case-1),)*2)
        total = 0
        for part,(l,r) in enumerate(((A(0),a),(a,b),(b,one))):
            if case == 1 and part == 0:
                l = A(".0001")
            total += prove(case,p0,p1,l,r,part)
        print(case, total, flush=True)


if __name__ == "__main__":
    main()
