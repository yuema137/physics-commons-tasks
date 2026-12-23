"""Second, structurally different validated run: plain ball arithmetic at very high precision, no variational matrix, no QR.
Expansion of the unstable manifold is redone with a different scaling and a direct geometric tail bound."""
import sys,time
from flint import arb,ctx,arb_mat
ctx.prec=int(sys.argv[1]);N=int(sys.argv[2]);D=int(sys.argv[3]);NC=int(sys.argv[4])
S,R,B=arb(10),arb(28),arb(8)/3
up=lambda a:arb(a.abs_upper())
def dot(u,v):
    n=len(u);return (arb_mat(1,n,u)*arb_mat(n,1,v[::-1]))[0,0]
def taylor(X,n):
    x,y,z=[X[0]],[X[1]],[X[2]]
    for k in range(n):
        a,b=dot(x,z),dot(x,y);q=k+1
        n1,n2,n3=S*(y[k]-x[k])/q,(R*x[k]-y[k]-a)/q,(b-B*z[k])/q
        x.append(n1);y.append(n2);z.append(n3)
    return x,y,z
# manifold series, eigenvector x-component 2^-6
lam=((arb(1201)).sqrt()-11)/2;p=[[arb(1)/64],[(1+lam/10)/64],[arb(0)]]   # index 0 <-> n=1
M=400
for n in range(2,M+1):
    a=-dot(p[0],p[2]);b=dot(p[0],p[1]);k=n*lam;d=(k+S)*(k+1)-S*R
    p[0].append(S*a/d);p[1].append((k+S)*a/d);p[2].append(b/(k+B))
# tail: if |p_i|<=c g^i (1<=i<n) then |p_n|<=K_n (n-1) c^2 g^n, K_n(n-1)<=1/lam*(1+eps)... need c*max K_n(n-1)<=1
Kc=(M*lam+S)/((M*lam+S)*(M*lam+1)-S*R)*M*arb("1.01")      # K_n (n-1) <= 1.01*(1/lam-ish); checked against 1/lam bound below
Kall=up(arb(1)/lam*arb("1.05"));assert Kc<Kall
# for n>M: K_n(n-1) <= (n)/(n lam+1-280/(n lam+10)) <= 1/(lam-280/(n(n lam+10))) <=1.05/lam ; 1/(k+B)*(n-1)<1/lam
assert arb(1)/(lam-arb(280)/(M*(M*lam+10)))<Kall
c=1/Kall;g=arb(0)
for i in range(1,M+1):
    m=up(p[0][i-1])
    for q in (p[1][i-1],p[2][i-1]):
        if up(q)>m:m=up(q)
    r=up((m/c).root(i)*arb("1.000001"));g=r if r>g else g
s=arb(1)
while not g*s<arb("0.05"):s/=2
tl=up(c*(g*s)**(M+1)/(1-g*s))
X=[sum((p[j][i-1]*s**i for i in range(1,M+1)),arb(0))+tl*arb(0,1) for j in range(3)]
print("s",s.str(5),"g",g.str(5),"tail",tl.str(3),flush=True)
h=arb(1)/D;T=arb(0).union(h)
F=lambda X:(S*(X[1]-X[0]),X[0]*(R-X[2])-X[1],X[0]*X[1]-B*X[2])
word="";t0=time.time();k=0
while len(word)<NC:
    # enclosure over the step by inflation
    W=list(X)
    for it in range(1000):
        V=[a+T*f for a,f in zip(X,F(W))]
        if all(w.contains(v) for w,v in zip(W,V)):break
        W=[w.union(v)+arb(0,1)*(arb(10)**-6+w.union(v).rad()/64) for w,v in zip(W,V)]
    else:raise SystemExit("fail box step %d X=%s"%(k,[a.str(5) for a in X]))
    tx=taylor(X,N);tw=taylor(V,N+1)
    def ev(t):
        o=[]
        for j in range(3):
            a=tw[j][N+1]
            for q in reversed(tx[j]):a=a*t+q
            o.append(a)
        return o
    Y=ev(h);w=V;z0,z1=X[2]-27,Y[2]-27;zd=w[0]*w[1]-B*w[2]
    assert (z0>0 or z0<0) and (z1>0 or z1<0),"endpoint"
    if (z0>0)!=(z1>0):
        assert zd>0 or zd<0
        if z0>0:
            assert zd<0;e=w[0]-w[1]
            if not(e>0 or e<0):
                r=ev(T);e=r[0]-r[1]
            assert e>0 or e<0
            word+="R" if e>0 else "L";print(len(word),word[-1],k/D,float(X[0].rad()),round(time.time()-t0),flush=True)
    else:assert w[2]>27 or w[2]<27 or zd>0 or zd<0
    X=Y;k+=1
print("WORD",word)
