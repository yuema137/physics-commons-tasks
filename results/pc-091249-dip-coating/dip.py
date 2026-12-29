"""Local Taylor predictor and exact polynomial defect checks."""
from fractions import Fraction as F
from math import comb
from flint import fmpz_poly as Poly, fmpz
import sys

if not __debug__:
    raise RuntimeError("Assertions required")
N, M = 32, 25
S = fmpz(10)**75
one = Poly([S])
cut = Poly([0]*(M+1)+[1])
stride = 2*M+3


def fix(x):
    return S*x.numerator//x.denominator


def mul(p, q):
    return ((p*q) % cut)//S


def inv(p):
    q = Poly([S*S//p[0]])
    for _ in range(6):
        q = mul(q, 2*one-mul(p, q))
    return q


def start(mu):
    z = Poly([int(float(S)/(1+float(mu[0])/float(S))**.5)])
    for _ in range(10):
        v = inv(z)
        z -= mul(mul(z, z+mu)-v, inv(2*z+mu+mul(v, v)))
    return z, inv(z)


def predict(mu, a, k, z0, v0):
    h = a/k if k else F(1, 32)
    t = -h/(1+a)
    H = [fix(comb(j+2, 2)*t**j/(1+a)**3) for j in range(N+1)]
    # f' = 3/(1+u)^4 - 2/(1+u)^3
    D = [fix(3*comb(j+3,3)*t**j/(1+a)**4)-2*H[j] for j in range(N+1)]
    z, v = [z0], [v0]
    iz = inv(z0)
    for i in range(N):
        lz = [(j+1)*z[j]+k*(j+1)*z[j+1] for j in range(i)]
        lv = [(j+1)*v[j]+k*(j+1)*v[j+1] for j in range(i)]
        if k:
            p = v[i]-mul(mu, sum(D[j]*z[i-j] for j in range(i+1))//S)
            p -= (i+1)*mul(z0,z[i])+sum(z[i-j]*lz[j] for j in range(i))//S
            q = Poly([H[i]])-(i+1)*mul(z0,v[i])-sum(z[i-j]*lv[j] for j in range(i))//S
            z.append(mul(p,iz)//(k*(i+1)))
            v.append(mul(q,iz)//(k*(i+1)))
        else:
            j = i+1
            p = -mul(mu, sum(D[m]*z[j-m] for m in range(1,j+1))//S)
            p -= sum(z[j-m]*z[m]*(m+1) for m in range(1,j))//S
            q = Poly([H[j]])-sum(z[j-m]*v[m]*(m+1) for m in range(1,j))//S
            d = (j+2)*z0+mu
            e = (j+1)*z0
            det = inv(v0+mul(d,e))
            z.append(mul(mul(e,p)+q,det))
            v.append(mul(mul(d,q)-mul(v0,p),det))
    return z, v


def pack(series):
    arr = []
    for p in series:
        assert p.degree() <= M
        arr.extend(p.coeffs()+[0]*(stride-p.length()))
    return Poly(arr)


def bounds(p):
    co = p.coeffs()
    lo = 2*p[0]-sum(map(abs,co))
    hi = 2*p[0]-lo
    diff = sum((i%stride)*abs(x) for i,x in enumerate(co))
    return lo,hi,diff


def check(mu,a,k,z,v,verbose=False):
    Z,V=pack(z),pack(v)
    LZ,LV=[pack([(i+1)*p[i]+(k*(i+1)*p[i+1] if i<N else Poly([]))
                 for i in range(N+1)]) for p in (z,v)]
    h=a/k if k else F(1,32)
    ca,cb=a.numerator,a.denominator
    den=cb*(k or 32)
    U=Poly([ca*(k or 32)]+[0]*(stride-1)+[ca if k else 1])
    H=U+den
    R=(Z*LZ-S*V)*H**4+mu*(den-2*U)*Z*den**3
    T=Z*LV*H**3-S*S*den**3
    zl,zh,zt=bounds(Z)
    vl,vh,vt=bounds(V)
    bl,bh,bt=bounds(LZ)
    assert stride>2*M and H[0]>H[stride]
    hl=H[0]-H[stride]
    if min(zl,vl,bl)<=0 or max(2*zt-zl,2*vt-vl,2*bt-bl)>0:
        return False
    rn=sum(map(abs,R.coeffs()))
    tn=sum(map(abs,T.coeffs()))
    if verbose:
        print('defects',float(F(int(rn),int(zl**2*hl**4))),float(F(int(tn),int(zl*vl*hl**3))))
    if rn*10**23>zl**2*hl**4 or tn*10**23>zl*vl*hl**3:
        return False
    if k:
        if 20*(vh*S*vl*hl**3+bh*zl*vl*hl**3+den**3*S*S*zl)>200*k*zl**2*vl*hl**3:
            return False
    else:
        if not (2*bl>=zh and vh*S<=900*zl**2 and
                2*den**3*S*S>=zh*vh*(H[0]+H[stride])**3):
            return False
    return True


def run(left,right):
    mu=Poly([fix((left+right)/2),fix((right-left)/2)])
    assert 2*mu[0]*left.denominator-2*mu[1]*left.denominator==2*S*left.numerator
    assert (mu[0]+mu[1])*right.denominator==S*right.numerator
    z,v=start(mu)
    a=F(0)
    steps=0
    while a<2**46:
        k=0 if not a else max(7,int(float(v[0]*S)/float(z[0]**2)/4))
        while True:
            Z,V=predict(mu,a,k,z,v)
            if check(mu,a,k,Z,V):
                break
            if not k or k>2048:
                check(mu,a,k,Z,V,True)
                raise ArithmeticError((float(left),float(a),k))
            k*=2
        z,v=sum(Z),sum(V)
        a=a+a/k if k else F(1,32)
        steps+=1
        assert steps<=600
    zl,zh,zt=bounds(z)
    vl,vh,vt=bounds(v)
    assert 2*zt<=zl and 2*vt<=vl
    assert 4*a.numerator*zl**2>=a.denominator*S**2 and zl>0
    assert 2*a.numerator*vl>=a.denominator*S and a.numerator*vh<=5*a.denominator*S
    assert mu[0]>=mu[1]>0 and mu[0]+mu[1]<=65*mu[1] and right<=64
    dv=v.derivative()
    Q=mu[1]*v*dv+mu*(v*dv.derivative()-dv*dv)
    assert bounds(10**5*Q-mu[1]*v*v)[0]>0
    assert bounds(10**8*dv-v)[0]>0
    assert bounds(499*mu[1]*v-1000*mu*dv)[0]>0
    print(left,right,steps,'PASS',flush=True)


def cover(pair):
    a,b=pair
    try:
        run(a,b)
        return [(a,b)]
    except (AssertionError,ArithmeticError):
        if b-a<=F(1,64):
            raise
        mid=(a+b)/2
        return cover((a,mid))+cover((mid,b))


if __name__=='__main__':
    from multiprocessing import Pool
    edges=[F(0)]
    while edges[-1]<64:
        a=edges[-1]
        edges.append(min(F(64),a+max(F(1,4),F(int(8*a),64))))
    if edges[-1]-edges[-2]<1:
        edges[-2]=(edges[-1]+edges[-3])/2
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 1) as pool:
        intervals=sum(pool.map(cover,zip(edges,edges[1:]),chunksize=1),[])
    x=0
    for a,b in intervals:
        assert a==x and a<b
        x=b
    assert x==64
    print('Continuous cover [0,64] PASS',len(intervals))
