"""Validated itinerary of the right branch of W^u(0) of the Lorenz system (10,28,8/3) through n downward crossings of z=27.
Arb ball arithmetic (python-flint). usage: wu28.py [order] [prec bits] [step denominator] [ncross]"""
import sys,time
from flint import arb,ctx,fmpq,arb_mat
ORDER=int(sys.argv[1]) if len(sys.argv)>1 else 50
PREC=int(sys.argv[2]) if len(sys.argv)>2 else 400
HD=int(sys.argv[3]) if len(sys.argv)>3 else 64
NC=int(sys.argv[4]) if len(sys.argv)>4 else 30
ctx.prec=PREC
S=arb(10);R=arb(28);B=arb(8)/3
def ball(m,r): return arb(m,r)
def mag(a): return arb(a.abs_upper())
def hull(a,b): return a.union(b)
# ---------- local unstable manifold: P(s)=sum p_n s^n, dP/dt with s'=lam s, lam=(-11+sqrt(1201))/2
def local():
    lam=(arb(1201).sqrt()-11)/2
    # eigenvector (S, S+lam, 0) scaled
    scale=arb(1)/10
    p=[(arb(0),arb(0),arb(0)),(S*scale,(S+lam)*scale,arb(0))]
    N=60
    for n in range(2,N):
        a=-sum((p[i][0]*p[n-i][2] for i in range(n+1) if i<n and n-i<n),arb(0))   # -xz
        b=sum((p[i][0]*p[n-i][1] for i in range(1,n)),arb(0))                      # xy
        k=n*lam
        # (k+S)x - S y =0 ; -R x+(k+1) y = a ; (k+B) z=b
        det=(k+S)*(k+1)-S*R
        x=S*a/det; y=(k+S)*a/det; z=b/(k+B)
        p.append((x,y,z))
    # Tail: weighted majorant. Let q=1/2 (s-disc radius after rescale). Claim |p_n|_inf<=C q^n /n^2? we use the
    # contraction form: for n>=N: |p_n| <= K_n * sum_{i=1}^{n-1}|p_i||p_{n-i}|, K_n=max(|S|,|k+S|)/det,1/(k+B)) decreasing in n.
    # Suppose |p_i|<=M r^i/i^2 for i<n. sum 1/(i^2 (n-i)^2) <= 8*zeta(2)/n^2 -> |p_n|<=K_N M^2*(8 zeta2)* r^n/n^2.
    # so the induction closes if K_N*M*8*zeta2<=1 and the bound holds for i<N.
    kN=N*lam;K=(kN+S)/((kN+S)*(kN+1)-S*R)   # decreasing in k; also dominates 1/(k+B)
    assert K>1/(kN+B)
    z2=arb.pi()**2/6
    M=arb(1)/(K*8*z2)*arb("0.99")
    # find r with |p_i|<=M r^i/i^2 for 1<=i<N
    r=arb(0)
    for i in range(1,N):
        m=max((mag(c) for c in p[i]),key=lambda t:float(t))
        r=max(r,(m*i*i/M).root(i)*arb("1.0001"),key=lambda t:float(t.abs_upper()))
    r=arb(r.abs_upper())
    for i in range(1,N):
        for c in p[i]: assert mag(c)<=M*r**i/(i*i)
    s=arb(1)/2
    while not (r*s<arb("0.02")): s/=2
    tail=M*(r*s)**N/(1-r*s)/(N*N)
    t=arb(0,tail.abs_upper()) if False else arb(0,float(tail.abs_upper())*1.01+1e-300)
    P=[sum((p[i][c]*s**i for i in range(N)),arb(0))+t for c in range(3)]
    return P,float(s),float(tail.abs_upper()),float(r)
def series(X,n,V=None):
    """Taylor coefficients of solution (and variational matrix columns) up to order n"""
    x,y,z=[X[0]],[X[1]],[X[2]]
    if V is not None: vs=[([V[0][c]],[V[1][c]],[V[2][c]]) for c in range(3)]
    for k in range(n):
        xz=sum((x[i]*z[k-i] for i in range(k+1)),arb(0));xy=sum((x[i]*y[k-i] for i in range(k+1)),arb(0))
        if V is not None:
            for u,v,w in vs:
                a=sum((u[i]*z[k-i]+x[i]*w[k-i] for i in range(k+1)),arb(0))
                b=sum((u[i]*y[k-i]+x[i]*v[k-i] for i in range(k+1)),arb(0))
                uu=S*(v[k]-u[k]);vv=R*u[k]-v[k]-a;ww=b-B*w[k]
                u.append(uu/(k+1));v.append(vv/(k+1));w.append(ww/(k+1))
        nx=S*(y[k]-x[k]);ny=R*x[k]-y[k]-xz;nz=xy-B*z[k]
        x.append(nx/(k+1));y.append(ny/(k+1));z.append(nz/(k+1))
    return (x,y,z) if V is None else ((x,y,z),vs)
def field(X): return [S*(X[1]-X[0]),X[0]*(R-X[2])-X[1],X[0]*X[1]-B*X[2]]
def apriori(X,h):
    """box W with X+[0,h]f(W) inside W (Picard)"""
    T=arb(h/2,h/2) if False else hull(arb(0),h)
    W=[c+T*f for c,f in zip(X,field(X))]
    for _ in range(400):
        W2=[c+T*f for c,f in zip(X,field(W))]
        if all(w.contains_interior(w2) for w,w2 in zip(W,W2)) : return W2
        W=[hull(w,w2)+arb(0,float((hull(w,w2)).rad())*0.02+1e-12) for w,w2 in zip(W,W2)]
    raise RuntimeError("no a priori box")
def aprioriV(W,h):
    """bound on variational matrix entries over [0,h]: |V-I|<=exp(L h)-1 in inf-norm"""
    a=[mag(c) for c in W]
    L=max([S+S, mag(R-W[2])+1+a[0], a[1]+a[0]+B],key=lambda t:float(t.abs_upper()))
    e=float(((L*h).exp()-1).abs_upper())*1.0000001
    return [[arb(1 if i==j else 0,e) for j in range(3)] for i in range(3)]
def poly(c,h):
    r=c[-1]
    for a in reversed(c[:-1]): r=r*h+a
    return r
def main():
    t0=time.time()
    P,s,tail,r=local()
    print("start s=%g tail<=%.3g"%(s,tail),[c.str(8) for c in P])
    # state: X = xc + C*r0 , C ball matrix-with-midpoints
    xc=[arb(c.mid()) for c in P];C=arb_mat(3,3,[1,0,0,0,1,0,0,0,1]);r0=[c-m for c,m in zip(P,xc)]
    h=arb(1)/HD;T=hull(arb(0),h);t=0;word=[];log=[]
    mat=lambda M:arb_mat(3,3,[M[i][j] for i in range(3) for j in range(3)])
    vec=lambda v:arb_mat(3,1,v)
    def enc(): 
        d=C*vec(r0);return [xc[i]+d[i,0] for i in range(3)]
    X=enc();step=0
    while len(word)<NC:
        h=arb(1)/HD;hf=1/HD
        while True:
            try: W=apriori(X,h);break
            except RuntimeError:
                h/=2;hf/=2
                if hf<1e-7: raise
        T=hull(arb(0),h);VW=aprioriV(W,h)
        # point part
        cx=series(xc,ORDER);rx=series(W,ORDER+1)
        ph=[poly(cx[c],h)+rx[c][ORDER+1]*h**(ORDER+1) for c in range(3)]
        # variational over X
        I=[[arb(int(i==j)) for j in range(3)] for i in range(3)]
        nv=24
        _,vs=series(X,nv,I);_,rs=series(W,nv+1,VW)
        A=[[poly(vs[j][i],h)+rs[j][i][nv+1]*h**(nv+1) for j in range(3)] for i in range(3)]
        # range over the step for section logic
        full=series(X,ORDER)
        F=[poly(full[c],T)+rx[c][ORDER+1]*T**(ORDER+1) for c in range(3)]
        F=[f if f.rad()<w.rad() else w for f,w in zip(F,W)]
        newc=[arb(p.mid()) for p in ph];AC=mat(A)*C
        Cn=arb_mat(3,3,[arb(AC[i,j].mid()) for i in range(3) for j in range(3)])
        # orthogonalise (QR with column order by length) to avoid ill-conditioning
        cols=[[Cn[i,j] for i in range(3)] for j in range(3)]
        rad=[float(q.abs_upper()) for q in r0]
        cols=[c for _,c in sorted(zip([-(sum(float(a)**2 for a in c)**.5)*rd if True else 0 for c,rd in zip(cols,rad)],cols),key=lambda u:u[0])]
        Q=[]
        for c in cols:
            v=c
            for q in Q:
                d=sum((a*b for a,b in zip(v,q)),arb(0));v=[arb((a-d*b).mid()) for a,b in zip(v,q)]
            nrm=sum((a*a for a in v),arb(0)).sqrt();v=[arb((a/nrm).mid()) for a in v];Q.append(v)
        Qm=arb_mat(3,3,[Q[j][i] for i in range(3) for j in range(3)])
        Qi=Qm.inv()
        rr=(Qi*AC)*vec(r0)+Qi*vec([p-m for p,m in zip(ph,newc)])
        zold=X[2]-27
        xc=newc;C=Qm;r0=[rr[i,0] for i in range(3)]
        X=enc();znew=X[2]-27;step+=1;t+=hf
        def sg(a):
            if a>0:return 1
            if a<0:return -1
            raise RuntimeError("undecided sign at step end (change step)")
        so,sn=sg(zold),sg(znew)
        zd=F[0]*F[1]-B*F[2]
        if so==sn:
            assert (F[2]-27>0 or F[2]-27<0) or (zd>0 or zd<0),"possible tangency"
        else:
            assert (zd>0 or zd<0),"crossing not transversal on step"
            if so==1:
                assert zd<0
                d=F[0]-F[1]
                if d>0:sy="R"
                elif d<0:sy="L"
                else:raise RuntimeError("branch undecided")
                word.append(sy);log.append((len(word),sy,round(t,3),F[0].str(5),F[1].str(5),max(float(c.rad()) for c in X)))
                print(log[-1],flush=True)
    print("WORD","".join(word),"steps",step,"time",round(time.time()-t0,1))
main()
