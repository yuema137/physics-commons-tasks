from fractions import Fraction as Q
from math import comb


def column(m, t, rho):
    d = m + 1 + 2*t
    factor = rho**m * (4 if t else 1)
    scatter = deriv = read = read_deriv = Q(0)

    def b(n):
        if t or n < 0:
            return Q(0)
        return Q((2*m+1)*comb(m+n+2, n), 2*n+5)

    for n in range(120-m):
        a = comb(d+n-1, n) + b(n-2)
        for j, value in enumerate((a, b(n))):
            q = d+n+2*j
            if not value or q == 1:
                continue
            zeta = sum(Q(1, k**q) for k in range(1, 9)) + Q(1, (q-1)*8**(q-1))
            edge = 2*zeta*factor*value/12**q
            if n == 0:
                weight = Q(j, 6)
                if m or t:
                    read += edge * (Q(5, 3) if j else 1)
                    read_deriv += q*edge * (Q(5, 3) if j else 1)
            else:
                weight = Q(10*n+13+10*j, 8)*rho**n
            scatter += weight*edge
            deriv += q*weight*edge
    return scatter, deriv, read, read_deriv


def bounds(rho):
    cols = [column(m, t, rho) for m in range(120) for t in (0, 1)]
    tail = 10**5 * 124**4 * Q(2, 3)**120 * 4
    s, ds, r, dr = [max(c[i] for c in cols[1:])+tail for i in range(4)]
    f, df = [Q(3, 2)*cols[0][i]+Q(1, 8)*cols[1][i]+2*tail for i in range(2)]
    assert s < 1
    e = r*f/(1-s)
    de = (dr*f+r*df)/(1-s)+r*f*ds/(1-s)**2
    print(rho, 'S S1 R R1 F F1 E E1', *[float(x) for x in (s,ds,r,dr,f,df,e,de)])
    return e, de


def trial():
    p = [-18,-23,18,44,19,-19,-29,-10,9,11,3,-2]
    q = [10,-25,-38,0,36,30,-2,-20,-13,1,6,2]
    m = len(p)
    N = 256
    r = [Q(1)] + [Q(1,8*k)-Q(1,1728*k**3) for k in range(1,N)]

    def velocity(u):
        return [sum(r[abs(i-j)]*y for j,y in enumerate(u)) for i in range(N)]

    x, y = velocity(p), velocity(q)
    pp = sum(a*b for a,b in zip(x,p))
    qq = sum(a*b for a,b in zip(y,q))
    lower = Q(0)
    low_v = Q(1)
    for i in range(N):
        c = Q(0)
        for j in range(m):
            k = i-j
            if k:
                t = (1 if k > 0 else -1)*(-Q(1,8*k**2)+Q(1,576*k**4))
                c += t*((x[i]-x[j])*q[j]-(y[i]-y[j])*p[j])/2
        lower += min(c, c*max(0,low_v))
        if i+1 < N:
            low_v -= r[i+1]
    xm = max(map(abs,x[:m])) + Q(sum(map(abs,p)),8*(N-m))
    ym = max(map(abs,y[:m])) + Q(sum(map(abs,q)),8*(N-m))
    tail = (xm*sum(map(abs,q))+ym*sum(map(abs,p)))/(16*(N-m))
    lower -= tail
    assert lower > 0 and lower**2 > Q(18,100)**2*pp*qq
    print("trial lower after tail (display only)",float(lower**2/(pp*qq))**.5)


def transfer(b, c, ratio):
    a, g, d = Q('0.00261'), Q('0.0109'), Q('4.6')
    i, m = Q('1.155'), Q('0.75')
    w = 1/(1-d*a)
    h = Q('2.2')+2*a*i
    p = Q('2.2')*Q('0.25')*Q('2.7')*i+2*a*Q('0.42')/m+g*h*i
    diff = d*w*w*b*p+w*(2*b*(Q('0.42')+g)/m+c*h*i)
    return (diff/Q('0.18')+ratio*b/m)/(1-a/m)


if __name__ == '__main__':
    e,g = bounds(1)
    assert e < Q('0.00261') and g < Q('0.0109')
    e4,g4 = bounds(4)
    assert e4 < Q('0.105') and g4 < Q('0.79')
    trial()
    assert transfer(Q('0.00261'), Q('0.0109'), 1) < Q('0.30')
    assert transfer(Q('0.105')/16**6, Q('0.79')/16**6, Q('1.30')) < Q('0.0000011')
