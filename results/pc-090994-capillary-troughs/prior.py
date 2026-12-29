"""Ball certificate for the one-sided exclusion in solution.md. Requires python-flint."""
from flint import arb, acb, arb_series, acb_series, ctx
ctx.prec = 96
ctx.cap = 3
T = 2**(-arb(1)/6)
I = acb(0, 1)
N = 128
C0 = arb("2.65")

def geometry(t, analytic=False):
    u = t**6
    v = 1-u
    r = v**(arb(1)/3)
    y = r*r
    g = (1 + v/(1+r+y) - t*t)/(2*y)
    c = t*t*g
    sn = (1-c*c).sqrt()
    z = t**4*sn
    if analytic:
        assert v[0].real > 0 and r[0].real > 0 and abs(c[0])<1 and abs(z[0])<1
        cp = -c[1]/sn[0]
        bp = z[1]/(1-z[0]**2).sqrt()
        return 2*max(abs(cp-bp).upper(),abs(bp).upper(),abs(cp).upper())
    C = c.acos()
    B = z.asin()
    Z = (t*t-t**4)/y + (1+r)*g - r*sn**2/(1+y+t**4*c)
    W = Z**2*r**(-arb(9)/2)/sn
    a, b = t**23, v**(arb(23)/6)
    return W,a,b,(2*(C-B), 2*B, 2*C), (g,c,sn,z)

def columns(W,a,b,P):
    X,Y,Z = P
    d = W*(1+a+b)
    h = -W*(b*(X+1/X)+a*(Y+1/Y)+Z+1/Z)
    L = [W*(b-1-a), W*(a-1-b), W*(1-a-b)]
    R = [W*(1/Y+a*Z-b+X*(Y+a/Z-b)), W*(1/X+b*Z-a+Y*(X+b/Z-a)),
         W*(a*X+b*Y-1+Z*(a/X+b/Y-1))]
    H = [W*b*(Z+1/Y-1-X), W*a*(Z+1/X-1-Y), W*(X+Y-1-Z)]
    return d,h,L,R,H

def finite():
    # Integrate both the constants and the three sequences. R[1] here
    # includes L_{1,1} + L_{1,-2}. H[1] equals L_{1,-2}.
    cells, order = 256, 32
    h = T/(2*cells)
    rule = [arb.legendre_p_root(order,k,weight=True) for k in range(order)]
    out = [[arb(0) for _ in range(N+1)] for _ in range(3)]
    error = arb(0)
    for i in range(cells):
        m = (2*i+1)*h
        r = arb(0,4*h)
        W,a,b,D,_ = geometry(acb(m+r,r))
        slope = geometry(acb_series([acb(m+r,r),1]), True)
        M = 32*abs(W)*(1+abs(a)+abs(b))*(slope*4*h*(N+2)).exp()
        assert M.is_finite()
        error += 4*h*M*arb(4)**(-2*order)*arb(4)/3
        for node,weight in rule:
            W,a,b,D,_ = geometry(m+node*h)
            P = [(I*e).exp() for e in D]
            d,q,L,R,H = columns(W*weight*h,a,b,P)
            out[0][0] += d
            out[1][0] += q.real
            for x,l,p,y in zip(P,L,R,H):
                power = x
                for n in range(1,N+1):
                    out[0][n] += power.real*l
                    out[1][n] += (power*p).real
                    out[2][n] += (power*y).real
                    power *= x
    print('Gauss error per integral <=',error.upper())
    assert error < arb('1e-7')
    for v in out:
        for i in range(len(v)):
            v[i] += arb(0,error)
            if i:
                v[i] += v[0]
    L,R,H = out
    s = -(R[1]-H[1])/(2*H[1])
    print('lambda_1, s, d, h:', L[1],s,L[0],R[0])
    assert L[1]>arb('.0043') and s>4 and s<5
    U = [arb(0),arb(0)]+[r+s*y for r,y in zip(R[2:],H[2:])]
    for n in range(2,N+1):
        assert L[n] > arb('.239'), (n,L[n])
        assert abs(U[n])+abs(U[n-1])<2*C0*L[n],(n,L[n],U[n],U[n-1])
    print('Finite rows 2 through',N,'PASS')
    return L[0],R[0],s

def densities(t,W,a,b,extras):
    g,c,sn,z = extras
    t = t[0]
    ct = 2*g[0]+t*g[1]
    bt = (4*sn[0]+t*sn[1])/(1-z[0]**2).sqrt()
    at = ct/sn[0]+t*t*bt
    assert at>0 and bt>0
    if t < arb('.45'):
        ka,kb = (arb(23)/6)*t**5, (arb(23)/6)*t**3
    else:
        ka,kb = (1-a[0]-b[0])/t, (1-a[0]-b[0])/t**3
    for K in [ka/at,kb/bt]:
        assert arb.pi()*W[0]*K/4 < arb('.14'), (t, arb.pi()*W[0]*K/4)

def tail(d,q,s):
    # L_n, C0 L_{n+j} +/- U_n, j=0,1
    J=2400
    end = 2330
    cut = 640
    edges = [arb(0) for _ in range(5)]
    variation = [arb(0) for _ in range(5)]
    for j in range(J):
        t = arb_series([T*arb(j+arb('.5'),arb('.5'))/J,1])
        W,a,b,D,extras = geometry(t)
        densities(t,W,a,b,extras)
        P = [(acb_series(e)*I).exp() for e in D]
        _,_,L,R,H = columns(acb_series(W), acb_series(a),acb_series(b),P)
        for e,x,l,r,y in zip(D,P,L,R,H):
            amps=[l]+[l*C0*shift+sign*(r+y*s) for shift in (1,x) for sign in (-1,1)]
            for k,amp in enumerate(amps):
                if j<cut or j>=end:
                    edges[k] += abs(amp[0])*T/J
                else:
                    f = amp/acb_series(e.derivative())
                    variation[k] += abs(f[1])*T/J
                    if j==cut or j==end-1:
                        variation[k] += abs(f[0])
    for k,v in enumerate([d-arb('.239'),C0*d-q,C0*d+q,C0*d-q,C0*d+q]):
        print(k,'margin, edge, variation/N:',v,edges[k].upper(),(variation[k]/N).upper())
        assert edges[k]+variation[k]/N < v
    print('All tail inequalities and pushforward bounds PASS')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled.")
    tail(*finite())
    c = 1 + arb('.28') / arb('.239')
    print("Constants:", c, 1/(3*c+C0), 1/c)
    assert arb('.109')*(3*c+C0)<1 and arb('.46')*c<1
    print("One-sided bounds PASS")
