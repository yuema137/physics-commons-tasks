"""Local fold certificate. Run without -O; the floating seed is not trusted."""
import numpy as np
from scipy.integrate import solve_bvp
from scipy.sparse import csr_matrix
from flint import arb, arb_poly, ctx

ctx.prec = 110
if not __debug__:
    raise RuntimeError("Assertions required")
R = 1/np.sqrt(8.)
B = .24116531
H = .25
N = 352
K = 18
D = 5e-6
A = .276838111
beta = np.sqrt(A*(R-.15)/(1+2*(R-.15)**2))
grid = np.arange(N+1)*H

def seed(b):
    def ode(t, q, a):
        x,y,u,v = q
        p = y*(1+.6*x)
        m = x+.15-.6*y*y
        f = a*y/(1+2*(p*p+m*m))
        g = 8*(x*x+y*y)-1
        return np.array([u,v,g*x+f*p,g*y-f*m])
    def bc(l,r,a):
        return np.array([l[0]-b,l[1],l[2],r[0]+R,r[1]])
    t = grid
    theta = 2*np.arcsin(np.tanh(.25*t))
    rho = R-.092/np.cosh(.45*t)**2
    x,y = rho*np.cos(theta),rho*np.sin(theta)
    sol = solve_bvp(ode,bc,t,np.array([x,y,np.gradient(x,t),np.gradient(y,t)]),
                    p=[.277],tol=2e-10,max_nodes=30000)
    assert sol.success
    return np.r_[sol.sol(t).T.ravel(),sol.p]

def series(z):
    q = np.zeros((K+1,4,N),dtype=z.dtype)
    q[0] = z[:-5].reshape(N,4).T
    x,y,u,v = q.transpose(1,0,2)
    g,p,m,d,f = np.zeros((5,K,N),dtype=z.dtype)
    for j in range(K):
        def mul(l,r):
            return (l[:j+1]*r[j::-1]).sum(axis=0)
        yy = mul(y,y)
        g[j] = 8*(mul(x,x)+yy)-(j==0)
        p[j] = y[j]+.6*mul(x,y)
        m[j] = x[j]+.15*(j==0)-.6*yy
        d[j] = (j==0)+2*(mul(p,p)+mul(m,m))
        f[j] = (z[-1]*y[j]-mul(f,d))/d[0]
        q[j+1] = H/(j+1)*np.array([u[j],v[j],mul(g,x)+mul(f,p),mul(g,y)-mul(f,m)])
    return q.transpose(2,1,0)

def lin(z):
    J = np.eye(len(z))
    J[-2:] = 0
    J[:3,:] = 0
    J[:3,:3] = np.eye(3)
    J[-2,-5], J[-2,-3] = np.sqrt(2),1
    J[-1,-4], J[-1,-2] = beta,1
    V = []
    i = np.arange(N)*4
    J[3:-2] = 0
    for j in range(5):
        w = z.astype(complex)
        w[i+j if j<4 else -1] += 1j*1e-20
        v = series(w).imag/1e-20
        V.append(v)
        for k in range(4):
            J[i+3+k,i+j if j<4 else -1] = -v[:,k].sum(axis=1)
            J[i+3+k,i+4+k] = 1
    return J,V

def defect(z,b):
    w = z[:-1].reshape(-1,4)
    return np.r_[w[0,:3]-[b,0,0],(w[1:]-series(z).sum(axis=2)).ravel(),
                 np.sqrt(2)*(w[-1,0]+R)+w[-1,2],beta*w[-1,1]+w[-1,3]]

z = seed(B)
J,V = lin(z)
S = np.linalg.inv(J)
for _ in range(2):
    z -= np.einsum('ij,j->i',S,defect(z,B))
J,V = lin(z)
S = np.linalg.inv(J)
def near(b):
    w = z+S[:,0]*(b-B)
    for _ in range(2):
        w -= np.einsum('ij,j->i',S,defect(w,b))
    return w

zp,zm = near(B+D),near(B-D)
Z = np.array([z,(zp-zm)/2,((zp-z)+(zm-z))/2])
Q = np.array([series(z), (series(zp)-series(zm))/2,
              ((series(zp)-series(z))+(series(zm)-series(z)))/2])
V = np.array(V)
assert all(np.isfinite(t).all() for t in (Z,Q,V))
print('activity coefficients',Z[:,-1])

scale = 2**25
assert np.isfinite(S).all() and np.isfinite(J).all()
assert np.max(abs(S)) < 130 and np.max(abs(J)) < 3
Si,Ji = (np.rint(m*scale).astype(np.int64) for m in (S,J))
assert np.max(abs(Si).sum(axis=1)) < 130*scale
assert np.max(abs(Ji).sum(axis=1)) < 3*scale
E = (csr_matrix(Ji.T)@Si.T).T - np.eye(len(z),dtype=np.int64)*scale**2
assert int(np.max(abs(E).sum(axis=1)))*10000 < scale**2

def norm(p):
    return sum(abs(t) for t in p.coeffs())

def poly(coeff):
    return arb_poly([arb(float(v)) for v in coeff])

def encode(blocks):
    p = arb_poly()
    for row in blocks[::-1]:
        p = p*shift+poly(row)
    return p

# A power of the auxiliary parameter is encoded by 128 time powers.
shift = arb_poly([0]*128+[1])
c = arb(3)/20
def check(blocks,activity,linear):
    x,y,u,v = [encode(col) for col in blocks.transpose(1,0,2)]
    a = encode(activity[:,None])
    p = y*(1+4*c*x)
    m = x+c-4*c*y*y
    d = 1+2*(p*p+m*m)
    g = 8*(x*x+y*y)-1
    dx,dy,du,dv = [encode_deriv(col) for col in blocks.transpose(1,0,2)]
    res = [dx-u,dy-v,d*(du-g*x)-a*y*p,d*(dv-g*y)+a*y*m]
    if linear:
        values = [sum(abs(t) for t in r.coeffs()[128:256]) for r in res]
        assert all(t<1e-12 for t in values)
    else:
        values = list(map(norm,res))
        assert all(t<4e-14 for t in values)
    return max(values)

def encode_deriv(col):
    p = arb_poly()
    for row in col[::-1]:
        p = p*shift+4*poly(row).derivative()
    return p

rr = 1/arb(8).sqrt()
bb = (arb(A)*(rr-c)/(1+2*(rr-c)**2)).sqrt()
assert abs(bb-beta)<1e-15 and abs(arb(2).sqrt()-np.sqrt(2.))<1e-15
assert abs(arb(Z[0,-1])-arb(A))+norm(poly(Z[1:,-1]))<2e-9
assert abs(Z[1,-1])<1e-12 and -4.7e-10<Z[2,-1]<-4.5e-10
assert norm(poly(Z[:,0])-poly([B,D]))<1e-15
assert norm(poly(Z[:,1]))+norm(poly(Z[:,2]))<1e-15
X,Y,U,W = [poly(col) for col in Z[:,-5:-1].T]
assert norm(X+rr)+norm(Y)<2e-9
assert norm(U+arb(2).sqrt()*(X+rr))+norm(W+bb*Y)<2e-15
assert (Q[:,:,:,0]==Z[:,:-5].reshape(3,N,4)).all()
assert (V[:,:,:,0]==np.eye(5,4)[:,None,:]).all()
err = linerr = jump = 0
for i in range(N):
    loc = Q[:,i]
    err = max(err,check(loc,Z[:,-1],False))
    for j in range(5):
        linerr = max(linerr,check(np.array([loc[0],V[j,i]]),np.array([z[-1],float(j==4)]),True))
    for k in range(4):
        gap = sum(abs(poly(loc[l,k])(1)-arb(Z[l,4*i+4+k])) for l in range(3))
        assert gap<2e-15
        jump = max(jump,gap)
        assert sum(norm(poly(row)) for row in loc[1:,k]) < 8e-6
        assert sum(norm(poly(row)) for row in V[:,i,k]) < 2
        for j in range(5):
            assert abs(poly(V[j,i,k])(1)+arb(J[3+4*i+k,4*i+j if j<4 else -1]))<1e-14
    x,y,u,v = map(poly,loc[0])
    assert norm(x*x+y*y)<arb('.16')
    if i<3:
        assert v[0]-norm(v-v[0])>arb('.01')
    elif i<112:
        assert y[0]-norm(y-y[0])>arb('.0001')
    else:
        assert norm(x+rr)+norm(y)<arb('.004')
print('PASS: defects',err,linerr,jump)
