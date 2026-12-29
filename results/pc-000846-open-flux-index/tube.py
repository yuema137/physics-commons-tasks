"""Lane-Emden / open-tube mass enclosures. Python-flint 0.9.0."""
from flint import arb as R, ctx
ctx.prec = 128


def require(test):
    if not test:
        raise ArithmeticError("interval test failed")


def density(h):
    t = h.nonnegative_part()
    return t*t.sqrt()


def enclosure(n):
    step = R(1)/n
    # h, m=-r^2 h', j=integral r^4 h_+^(3/2)
    r = R(1)/64
    h = (1-r*r/6).union(R(1))
    z = density(h)
    h = 1-z*r*r/6
    m, j = z*r**3/3, z*r**5/5
    nodes = {}
    for i in range(n//64, 4*n):
        if i >= n//4:
            nodes[i] = h, m, j
        x = r.union(r+step)
        # h decreases, m and j increase, density is at most one.
        mass = m.union(m+step*x*x)
        height = h.union(h-step*mass/(x*x))
        z = density(height)
        dh = -mass/(x*x)
        dz = 3*height.nonnegative_part().sqrt()*dh/2
        h2 = -z+2*mass/(x**3)
        m2 = 2*x*z+x*x*dz
        j2 = 4*x**3*z+x**4*dz
        f = density(h)
        h = h-step*m/(r*r)+step*step*h2/2
        m = m+step*r*r*f+step*step*m2/2
        j = j+step*r**4*f+step*step*j2/2
        r += step
    require(h < 0)
    nodes[4*n] = h, m, j
    return nodes, m/4-h


def integrate(n, nodes, tail, start):
    def flux(x, h, m, j):
        u = tail+h-m/x
        return (j/x+x*x*u)/3, (2*x*u-j/(x*x))/3

    l = R(start)/n
    level, slope = flux(l, *nodes[start])
    require(slope > 0)
    total = R(0)
    root = R(0)
    for i in range(start, 4*n):
        a, b = R(i)/n, R(i+1)/n
        x = a.union(b)
        values = [u.union(v) for u,v in zip(nodes[i],nodes[i+1])]
        p, dp = flux(x, *values)
        pa, _ = flux(a, *nodes[i])
        if i == start:
            secant = dp
        else:
            left = (pa-level)/(a-l)
            secant = left + (dp-left)*R(0).union(R(1)/(i+1-start))
        require(p > 0 and secant > 0)
        newroot = (b-l).sqrt()
        total += 2*(newroot-root)*x*x*density(values[0])/(p*secant).sqrt()
        root = newroot
    print(l, level, total.lower(), total.upper())
    return level, total


n = 16384
nodes, tail = enclosure(n)
require(nodes[2*n][0] > 0)
(a,x), (b,y), (c,z) = [integrate(n,nodes,tail,i) for i in (n//4,3*n//4,3*n//2)]
require(0 < a < b < c and x > y and z > y)
