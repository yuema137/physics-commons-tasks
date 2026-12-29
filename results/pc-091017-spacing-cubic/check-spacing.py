from fractions import Fraction as Q
from functools import cache
import json
import sys


@cache
def M(i, j):
    if min(i, j) == 0:
        return Q(i + j)
    return (1 + M(i - 1, j) + M(i, j - 1)) / 2


def check(n, d):
    def sorted_pair(k):
        return "0" * (d-k) + "1" * k, "0" * (n-d+k) + "1" * (n-k)

    def move(a, b):
        return "1"+a[1:], b[:-1]+"0"

    def jumps(a, b):
        if a[0]+b[-1] == "01":
            yield move(a, b)
        if b[0]+a[-1] == "01":
            yield move(b, a)[::-1]

    def raw(a, b):
        return M(len(a)-len(a.lstrip("1")), len(b)-len(b.rstrip("0")))

    def G(a, b):
        k = a.count("1")
        return ((d-k)*raw(a,b)+k*raw(b,a))/(d+1)

    def L(a,b):
        return sum(G(*z)-G(a,b) for z in jumps(a,b))

    alpha = (Q(3,2)+(M(d-1,d-1) if n == d else d-1))/(d+1)

    @cache
    def integral(a,b):
        nxt = []
        for u,v,rev in ((a,b,False),(b,a,True)):
            for i in range(len(u)-1):
                if u[i:i+2] == "10":
                    w = u[:i]+"01"+u[i+2:]
                    nxt.append((v,w) if rev else (w,v))
        if not nxt:
            return Q(0)
        k = a.count("1")
        F = (d-2*k-1)*int(k<d and a[0]+b[-1]!="01")+(2*k-d-1)*int(k>0 and b[0]+a[-1]!="01")
        h = L(a,b)-L(*sorted_pair(k))+alpha*F/(d+1)
        return (h+sum(integral(*z) for z in nxt))/len(nxt)

    vals = [integral(*move(*sorted_pair(l))) for l in range(d)]
    for l in range(2,d-2):
        k=l+1
        ans=(-Q(19,16)*(d-k-1)+Q(3,2)*alpha*(d-2*k-1)+Q(7,4))/(d+1)
        assert vals[l]==ans,(n,d,l,vals[l],ans)
    if d >= 6:
        assert abs(vals[-1]) < 1 and abs(vals[-2]) < 10
        assert abs(vals[0]+vals[1]) < 410
    print(n,d, float(vals[0]+vals[1]), float(2*sum(vals)/(d+1)))
    return 2*sum(vals)/(d+1)


for d in (6,9,16,24):
    for n in (d,d+1,d+5):
        check(n,d)

if "--compare" in sys.argv:
    for n,d,u,v in json.load(sys.stdin):
        if d < 2:
            continue
        while v[0] == 0:
            assert u.pop(0) == 0
            v.pop(0)
        u += [0]*3
        v += [0]*3
        c = []
        for j in range(3):
            c.append((Q(u[j],2)-sum(c[i]*v[j-i] for i in range(j)))/v[0])
        assert -c[2] == check(n,d), (n,d,c)
