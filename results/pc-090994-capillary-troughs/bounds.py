"""Interval checks for the conditional-difference exclusion.

Adapted from Yohtaro Soga's Apache-2.0 check.py (see proof.txt).
Changed tail, density and finite tests; added moment and pivot checks.
"""
import hashlib
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")
path = Path(__file__).with_name("prior.py")
assert hashlib.sha256(path.read_bytes()).hexdigest() == "ea60723d6b977b33b2e78221ca05f2f6f53255834aa14cac9e2ef204db95af0a"
import prior
assert Path(prior.__file__).resolve() == path.resolve()
from prior import arb as A, acb as C, arb_series, acb_series, I, T, geometry, columns

N = 128
K = A(259)/1000

def tails():
    # Bound the two sequences separately; integrate by parts in the middle.
    J = 4800
    left, right = 1280, 4660
    sums = [A(0), A(0)]
    density = A(0)
    excess = A(0)
    for j in range(J):
        t = arb_series([T*(A(j)+A('.5','0.5'))/J,1])
        W,a,b,D,aux = geometry(t)
        g,c,sn,z = aux
        q = t[0]
        B = (4*sn[0]+q*sn[1])/(1-z[0]**2).sqrt()
        R = (2*g[0]+q*g[1])/sn[0]+q*q*B
        assert R > 0 and B > 0
        if q < A('.45'):
            jac = (A(23)/6)*(q**5/R+q**3/B)
        else:
            jac = (1-a[0]-b[0])*(1/(q*R)+1/(q**3*B))
        density = max(density, (A.pi()*W[0]*jac/4).upper())
        for weight, derivative in [((1+b[0]-a[0])/2,q*R),
                                   ((1+a[0]-b[0])/2,q**3*B),
                                   (1,-D[2][1]/2)]:
            excess += max(A(0),(W[0]*weight-22*derivative/A.pi()).upper())*T/J
        P = [(acb_series(e)*I).exp() for e in D]
        _,_,L,_,H = columns(acb_series(W),acb_series(a),acb_series(b),P)
        for idx, row in enumerate((L,H)):
            for e, f in zip(D,row):
                if left <= j < right:
                    ratio = f/acb_series(e.derivative())
                    sums[idx] += abs(ratio[1])*T/(J*N)
                    if j == left or j == right-1:
                        sums[idx] += abs(ratio[0])/N
                else:
                    sums[idx] += abs(f[0])*T/J
    print("Density and tail upper bounds:", density, *(s.upper() for s in sums),flush=True)
    print("Excess above density 11:",excess,flush=True)
    assert density < K and excess < A(".058")
    return sums

def finite():
    # The independent low-frequency calculation uses the same analytic
    # continuation bounds as Soga but retains each H_n.
    order = 32
    h = T/512
    nodes = [A.legendre_p_root(order,i,weight=True) for i in range(order)]
    L, H = [[A(0) for _ in range(N+1)] for _ in range(2)]
    R1 = err = A(0)
    for j in range(256):
        mid = h*(2*j+1)
        box = C(mid+A(0,4*h), A(0,4*h))
        W,a,b,_,_ = geometry(box)
        slope = geometry(acb_series([box,1]),True)
        M = 32*abs(W)*(1+abs(a)+abs(b))*(4*h*slope*(N+2)).exp()
        err += 4*h*M*A(4)**(-2*order)*4/3
        for x,w in nodes:
            W,a,b,D,_ = geometry(mid+h*x)
            P = [(I*e).exp() for e in D]
            base,q,ell,R,Y = columns(h*w*W,a,b,P)
            L[0] += base
            R1 += q.real
            for p, l, r, y in zip(P,ell,R,Y):
                R1 += (p*r).real
                z = p
                for n in range(1,N+1):
                    L[n] += l*z.real
                    H[n] += (z*y).real
                    z *= p
    assert err < A("1e-32")
    pad = A(0,err)
    L[0] += pad
    for n in range(1,N+1):
        L[n] += L[0]+pad
        H[n] += pad
    return L,H,R1+pad-H[1]

def test(L,H,L11,r,s,b,floor=A(".65"),deficit=A(0)):
    delta = 1-floor
    e = r*(delta+2*deficit)
    p = s*L[1]
    if b > 0:
        p += b*(2-1/r**2)
    assert p > 0
    edge = e*(L11/2+s*H[1])/2+b*r
    smallest = p.lower()
    for n in range(2,N+1):
        p = floor*L[n]-K*(delta+deficit)-edge**2/p
        if deficit > 0:
            p -= 44*deficit+A(".116")*floor
        if n == 2:
            p += b
        edge = e*(1+s)*H[n]/2
        if n == N:
            p -= abs(edge)
        assert p > 0, (n,p)
        smallest = min(smallest,p.lower())
    bound = floor*A(".4")-K*(delta+deficit)
    if deficit > 0:
        bound -= 44*deficit+A(".116")*floor
    assert bound > e*(1+s)*A(".2")
    print("r, weight, moment, min pivot:",r,s,b,smallest)

if __name__ == "__main__":
    tL,tH = tails()
    L,H,L11 = finite()
    print("lambda1, L11, H1:", L[1],L11,H[1])
    assert L[0]-tL > A('.4') and tH < A('.2')
    assert min(l.lower() for l in L[2:]) > A('.239')
    assert abs(H[N]) < A('.2')
    assert A('.65')*A('.4')-K*A('.35') > A('.35')*A('2.15')*A('.2')
    for r in (A(0), A('.83')):
        test(L,H,L11,r,A('1.15'),A(0))
    for r in (A('.83'),A(1)):
        test(L,H,L11,r,A('.7'),A('.035'))
    for m, gap in [(A(1),A('.0025')), (A('.9'),A('.0005'))]:
        for r in (A(0),A(1)):
            test(L,H,L11,r,A('1.15'),A(0),m,gap)
    print("All angular frequencies covered.")
