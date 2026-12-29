from fractions import Fraction as F
from math import factorial

S = 10**13


class I:
    def __init__(self, a, b=None):
        self.a = a
        self.b = a if b is None else b

    def __add__(self, x):
        return I(self.a+x.a, self.b+x.b)

    def __neg__(self):
        return I(-self.b, -self.a)

    def __mul__(self, x):
        p = (self.a*x.a, self.a*x.b, self.b*x.a, self.b*x.b)
        return I(min(p)//S, -(-max(p)//S))

    def inv(self):
        assert self.a > 0
        return I(S*S//self.b, -(-S*S//self.a))

    def meet(self, x):
        a, b = max(self.a, x.a), min(self.b, x.b)
        assert a <= b
        return I(a, b)


one = I(S)
tau2 = I(394784176043574, 394784176043575)
err = I(-1, 1)


def coeff(k):
    return I(S//k, -(-S//k))


def poly(x, cs):
    a = cs[-1]
    for c in reversed(cs[:-1]):
        a = c + a*x
    return x*a


sin = [coeff((-1)**(j+1)*factorial(2*j+1)) for j in range(1, 7)]
cos = [coeff((-1)**(j+1)*factorial(2*j)) for j in range(1, 7)]
log = [coeff(j) for j in range(1, 14)]


def words(s):
    n = 2*s+2
    cuts = sorted({F(i,j) for j in range(1,n+1) for i in range(j//2+1)})

    def weights(r):
        ph = sorted({(-k*r)%1 for k in range(n+1)} | {F(1)})
        w = {}
        for a,b in zip(ph, ph[1:]):
            m = [(k*r+a)//1 for k in range(n+1)]
            key = tuple(x-2*y+z for x,y,z in zip(m,m[1:],m[2:]))
            w[key] = w.get(key,0)+b-a
        return w

    rows = []
    for a,b in zip(cuts, cuts[1:]):
        u,v = weights(a),weights(b)
        row = {k:(v.get(k,0)-u.get(k,0))/(b-a) for k in u.keys() | v.keys()}
        assert all(x.denominator == 1 for x in row.values())
        rows.append({k:int(x) for k,x in row.items() if x})
    return rows


def bulk(rows, z, s):
    c = one + -(I(2*S)*z)
    z2 = z*z
    w = tau2*z2
    box = I(-105*S//100,105*S//100)

    def value(key):
        y = [I(0)] + [box]*len(key) + [I(0)]
        for _ in range(17):
            out = [I(0)]
            for j,b in enumerate(key,1):
                x = w*y[j]*y[j]
                assert max(-x.a,x.b) < S//3
                h = I(b*S) + z*(y[j-1]+y[j+1]) + c*y[j]*(poly(x,sin)+err)
                out.append(y[j].meet(h))
            y = out+[I(0)]
        p = I(0)
        for t in y[1:s+2]:
            x = w*t*t
            h = c*(poly(x,cos)+err) + z2*p
            p = (one + -h).inv()
        assert max(-h.a,h.b) < S//7
        return poly(h,log) + I(-20,20)

    vals = {k:value(k) for k in set().union(*rows)}
    return min(F(sum(m*(vals[k].a if m>0 else vals[k].b)
                     for k,m in row.items()), S) for row in rows)


def check(a,b,rows,s):
    z = 1/(a+2)
    l = 1/(b+2)
    Y = F(105,100)*z
    D = 2+a*(1-20*Y**2)
    R = F(101,100)/D
    assert R*(D-R) >= 1 and R < F(1,10)
    g = 1/(D-2*R)
    H = 40*b*Y
    M = 2/(D-2)
    A = D/(D**2-2)
    T = (1+M)/(D-A)
    t = A*T
    u = g*(R**2*(1+M)-l*l*(1-M))
    h = b*g
    J = h*(R*t+R**2*T)
    U = 2*g*u
    V = h*R**3*M/(1-R)
    C = (2*R**2*(2*g*t+h*R*(u+T)) +
         4*h*R**4*M/(1-R) +
         2*R**4/(1-R**2)*(2*g+2*h*R/(1-R))*M)
    direct = (40*b*g+(g*H)**2)*(2*(U+V+2*R**2*(J+V))+J*(1+M/(1+M)))
    indirect = 2*g*H**2/(D-2)*(U+(1+2*R)*(J+V))
    off = 2*(g*H)**2*C
    ends = 2*40*Y/(1-20*Y**2)*u + g*H*(u+2*R**2*t+2*R**4*M/(1-R**2))
    remote = 4*h*R**5/(1-R**5)*(g*H*(2/(1-R)+2*R**2/(1-R**2))+2*40*Y/(1-20*Y**2))
    k = s+1
    tail = 2*(k+1)*(k+2)*(R**(2*k)+R*H*Y*(1/(1-R**3)+1/(1-R))*R**k)/(1-2*R)
    low = bulk(rows, I(l*S//1,-(-z*S//1)), s)
    return low-tail-direct-indirect-off-ends-remote


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    s = 3
    rows = words(s)
    for j in range(13,17):
        n = 64 if j == 13 else 16
        vals = [check(j+F(i,n),j+F(i+1,n),rows,s) for i in range(n)]
        print(j, min(vals)*10**6//1, flush=True)
        assert min(vals) > F(7,1000)
