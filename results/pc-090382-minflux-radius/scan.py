"""Arb certificate for PC-90382. Notation and comparison tests from 3593."""
from flint import arb as R,ctx
from math import factorial as fac
import sys

ctx.prec = 110
zero,one,two = R(0),R(1),R(2)
rt = two.sqrt()


def square(x):
    return abs(x)*abs(x)


def norm(*args):
    return sum(square(x) for x in args).nonnegative_part().sqrt()


def mx(*args):
    a = args[0]
    for b in args[1:]:
        a = a.max(b)
    return a


def box(lo,hi,n):
    return R(lo).union(R(hi))/n


def coefficients(n):
    for j in range(10):
        l = abs(n)+2*j
        if 1<=l<=18:
            yield l,R((-1)**j)/(2**(l-1)*fac(j)*fac(abs(n)+j))


freq = {n:list(coefficients(n)) for n in range(-18,19) if n%6<=3}


def check_tail():
    a = R('1.2')
    tail = 4*a**18/fac(18)
    assert tail<R('1e-12')
    for der,lim in [(False,'.0007'),(True,'.0035')]:
        b = sum(abs(c)*(l if der else 1)*a**(l-5)
                for n in freq if n%6==1 and n!=1 for l,c in freq[n])
        assert b+tail<R(lim)


def moments(a,nr):
    X,Y = [sum(3*c*a**(l-1)*(l if der else 1)/(l+2)
               for l,c in freq[1])+R(0,'.00012') for der in [False,True]]
    r0 = X/Y
    s = 4*a*a/9
    u,v = 1-1/(1+s*X*X),1-7/(7+6*s*X*X)
    tau = 1-u-v
    lam = tau/r0
    assert X>R('.84') and Y>R('.55') and 0<lam<2 and 1<r0<2
    assert u<R('.4') and v<u
    acc = {}
    for i in range(nr):
        r = box(i,i+1,nr)
        z = a*r
        powz = [one]
        for _ in range(17):
            powz.append(powz[-1]*z)
        vals = {}
        for n,L in freq.items():
            f,g = zero,zero
            for l,c in L:
                h = powz[l-1]*c
                f += h
                g += l*h
            vals[n] = f,g
        f,g = vals[1]
        den = g+lam*f-(R('.0035')+lam*R('.0007'))*z**4-R('1e-10')
        assert den>R('.5') and R('.0035')*a**4/g<R('.02')
        w = ((Y+lam*X)/den).upper()
        assert w<9
        def add(label,val):
            acc[label] = acc.get(label,zero)+w*val.abs_upper()**2
        for n,(f,g) in vals.items():
            j = n%6
            x = (r*f+(a*R('.175') if n==0 else 0))/X
            y = (r*g+(a*R('.336') if n==0 else 0))/Y
            t = n*r*f/Y
            if j==1:
                add('x1',(x-y)/(1+tau))
                add('eps',(n-1)*r*f/Y)
                continue
            for name,b in zip('xyz',[x,y,t]):
                add(name+str(j),b)
            if j==3:
                add('s3',y+t)
                add('s3shift',y+t-R('.4')*x)
                continue
            add('yshift'+str(j),y-R('.4')*x)
            if j==2:
                add('zerr',(n-2)*r*f/Y)
                add('ymz',y-t)
                add('ymzs',y-t-R('.4')*x)
            rho = r0 if j==0 else -r0
            for e in range(2):
                tag = str(j)+str(e)
                add('A'+tag,y+(1+rho-5*e*u)*x+t)
                add('L'+tag,y+(1-rho-2*e*u)*x-t)
                if j==2:
                    for sig,key in [(1,'P'),(-1,'Q')]:
                        add(key+str(e),y+(1+sig*r0-2*e*u)*x+sig*t)
    out = {k:(3*b/nr).sqrt()+R('1e-7') for k,b in acc.items()}
    out['eps'] += R('.0001')*out['x1']
    out.update(U=u,V=v,R=r0,mu=-u,nu=-v,mr=-r0)
    return out


def table(lo,hi,nr):
    check_tail()
    cells = [moments(box(i,i+1,1000),nr) for i in range(lo,hi)]
    return {k:int((10000*mx(*(c[k] for c in cells))).upper().ceil().unique_fmpz()) for k in cells[0]}


def tester(tab):
    c = {k:R(v)/10000 for k,v in tab.items()}
    U,V,Rh = c['U'],c['V'],c['R']
    eta,gamma = -c['mu'],-c['mr']-1
    kap = (c['mu']*c['nu']).sqrt()
    x,y,z = [[c.get(s+str(j)) for j in range(4)] for s in 'xyz']
    eps = c['eps']
    y[1],z[1] = x[1],Rh*x[1]+eps
    for j in [0,2]:
        assert y[j]>c['yshift'+str(j)] and y[j]>x[j]
    XL,XO = norm(x[0],rt*x[2]),norm(rt*x[1],x[3])
    TL = mx(*(norm(y[j],z[j]) for j in [0,2]))
    def to(b):
        return mx(*(norm(y[j]+b*x[j],z[j]) for j in [1,3]))
    BL,HO = XL*TL,XO*to(U)
    Do = mx(norm((U+V)*x[1],eps),norm((U+V)*x[1],2*Rh*x[1]+eps,
            x[3]+y[3],z[3]+Rh*x[3])/rt)
    Dc = norm((U+V+2*Rh)*x[1]+eps,c['s3']+(Rh-1+U)*x[3])/2
    yp = y[2]+z[2]
    ym = mx(c['ymz'],c['ymzs'])
    def side(a,b):
        ac = (x[0]*a+x[2]*(y[0]+z[0]))/rt
        bc = x[2]*b/2
        return (bc+norm(bc,ac))/2
    Bc,B3 = side(yp,ym),side(ym,yp)
    B1 = mx(x[0]*(y[0]+z[0]),x[2]*(y[2]+c['zerr']))
    BL = norm(Bc,B3,B1)
    Fb = mx(*(x[j]*(y[j]-kap*x[j]) for j in [0,2]))
    Gb = x[3]*(y[3]-kap*x[3])
    def yz(j,sign):
        if j==0:
            return y[0]+z[0]
        if abs(j)==1:
            return eps+x[1]*((Rh-1+U+V) if j*sign>0 else (Rh+1+c['nu']))
        if abs(j)==2:
            return yp if j*sign>0 else ym
        return mx(c['s3'],c['s3shift'])
    cross = []
    for j in (1,-1,3):
        for l in (0,2,-2):
            row = [zero]*3
            for sign in (1,-1):
                f = ((1+sign*(j-l))%6)//2
                row[f] += (x[abs(l)]*yz(j,-sign)+x[abs(j)]*yz(l,sign))/2
            cross.append((*row,x[abs(j)]*x[abs(l)]))
    def interp(key,f):
        return c[key+'0']+f*(c[key+'1']-c[key+'0'])
    def spectral(gram):
        def step(v):
            a,b,c = v
            return [a*x+b*y+c*z for x,y,z in gram]
        v = [one]*3
        for _ in range(5):
            v = [x.upper()+R('1e-24') for x in step(v)]
        return mx(*(x/y for x,y in zip(step(v),v))).upper().sqrt()
    def tests(chart,b,j,h):
        r,l = (one,j) if chart==0 else (j,one)
        t,p = b*r,b*l
        d = (1-t*t).nonnegative_part()
        if d<2*p:
            return 'outside'
        w,s0,n0 = [(v.nonnegative_part()).sqrt() for v in (d+2*p,d,d-2*p)]
        k2 = (1-h*h).nonnegative_part()
        h2 = h*h
        Cbar = d/(1-U*t*t)
        Cmin = d/(1-eta*t*t)
        q = d+2*s0*x[1]*t*h+mx(*x)**2*t*t
        lam2 = mx(1-1/(R(7)/6+U*q/(1-U)),2*Cbar/5).upper()
        if not 0<lam2<1:
            return None
        lam = lam2.sqrt()
        delta = Cbar.min(one)*U*(1/lam-lam)
        cols = list(zip(*[(lam*a+delta*f,b1,b2) if a>0 else (a,b1,b2)
                           for a,b1,b2,f in cross]))
        zb = spectral([[sum(a*b for a,b in zip(i,j)).abs_upper() for i in cols] for j in cols])
        M = Do*w*h+t*(BL*k2+HO*h2)
        Mc = Dc*w*h+t*(Bc*k2+HO*h2)
        Q = 2*(Fb*k2+Gb*h2)
        floor = 1-U+eta*(n0-t*(XO*h+XL*k2.sqrt())).max(zero)**2
        def even(C0,direction):
            f = (2*C0/(5*lam2)).min(one).max(zero)
            a,e = [interp('A'+j,f) for j in ['0','2']]
            g,i = [interp('L'+j,C0) for j in ['0','2']]
            J = mx(interp('P',C0)+interp('Q',C0),c['P1']+c['Q1'])
            if direction:
                A,B = lam*(n0*a+w*z[0])/rt,lam*e/rt
                G,I,H = w*g/2,i/2,J/2
                aa,ab,bb = A*A+d*B*B,A*G+B*(d*I+2*p*H),G*G+d*(I*I+H*H)+4*p*I*H
                aa,ab,bb = [v.abs_upper() for v in (aa,ab,bb)]
                o = ((aa+bb+norm(aa-bb,2*ab))/2).sqrt()
                return k2*(o+rt*zb*t*h)**2
            A,B,G = lam*w*a,lam*e,w*g
            aa,ab,ac,bb,bc,cc = [v.abs_upper() for v in
                (A*A+d*B*B,A*G+d*B*i,2*p*B*J,G*G+d*i*i,2*p*i*J,d*J*J)]
            o = spectral([(aa,ab,ac),(ab,bb,bc),(ac,bc,cc)])/2
            return k2*(o+zb*t*h)**2
        if chart==0:
            main = norm(1-Cmin*eta,Rh)*rt
            M1 = w*h*norm((U+V)*x[1],eps)+t*(B1*k2+HO*h2)
            Ms = w*h*Do+t*(norm(Bc,B3)*k2+HO*h2)
            T = 1-V+(1-U)*Cbar-2*U*x[1]*s0*t*h-Cbar*Q-(M1**2+(j*main+Ms)**2+even(Cmin,False))/floor
            if T>0:
                return 'trace'
        C = (d-2*p).nonnegative_part()
        L = norm(mx((Rh-1)*l-C*eta*(t*r+l),C*U*(t*r+l)-gamma*l),rt*(Rh-1+C*U)*l)
        D = (4*(d-p)+2*C*gamma-U*C*C)*l-2*C*r*Mc
        D += t*r*(1-V-U*C*C+d-C*Q)-2*U*x[1]*s0*r*h*(t*t+2*p)
        D -= b*((L+rt*r*M)**2+r*r*even(C,True))/floor
        if D>0:
            return 'direction'
    return tests


def verify(tab):
    f = tester(tab)
    for chart in (0,1):
        counts = dict(outside=0,trace=0,direction=0)
        stack = [((0,0,0),(chart,0,0))]
        while stack:
            pos,depth = stack.pop()
            v = [box(i,i+1,2**d) for i,d in zip(pos,depth)]
            result = f(chart,*v)
            if result:
                counts[result]+=1
                continue
            if sum(depth)>43:
                raise ValueError(chart,[float(a) for a in v])
            axis = min(range(3),key=lambda i:depth[i]+(2 if i==2 else 0))
            for bit in [0,1]:
                p,d = list(pos),list(depth)
                p[axis] = 2*p[axis]+bit
                d[axis]+=1
                stack.append((p,d))
        print(chart,counts,flush=True)


if __name__=='__main__':
    tab = table(*map(int,sys.argv[1:]))
    print(tab,flush=True)
    verify(tab)
