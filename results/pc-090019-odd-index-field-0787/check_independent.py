"""Floating-point rebuild of defect and kernel (angular-momentum matrices); independent of verify.py.  python check_independent.py field.json"""
import json,sys,itertools,numpy as np
from scipy.linalg import expm
d=json.load(open(sys.argv[1])); L=np.array(d['links'],float).reshape(16,4,4); L/=np.linalg.norm(L,axis=-1,keepdims=True)
m=np.array([1.5,.5,-.5,-1.5]); Jz=np.diag(m).astype(complex); Jp=np.diag(np.sqrt(3.75-m[1:]*(m[1:]+1)),1).astype(complex); Jx=(Jp+Jp.T)/2; Jy=(Jp-Jp.T)/2j
def rho(q):
    n=np.linalg.norm(q[1:]); th=2*np.arctan2(n,q[0]); v=q[1:]/n if n>0 else q[1:]
    return expm(1j*th*(v[0]*Jx+v[1]*Jy+v[2]*Jz))
S=list(itertools.product(range(2),repeat=4)); ix={s:i for i,s in enumerate(S)}
up=lambda x,mu:ix[tuple((v+(k==mu))%2 for k,v in enumerate(S[x]))]
U=[[rho(L[x,k]) for k in range(4)] for x in range(16)]
df=max(np.linalg.norm(np.eye(4)-U[x][i]@U[up(x,i)][j]@U[up(x,j)][i].conj().T@U[x][j].conj().T,2) for x in range(16) for i in range(4) for j in range(i))
s0=np.eye(2);sx=np.array([[0,1],[1,0]]);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1])
g=[np.kron(sy,t) for t in(sx,sy,sz)]+[np.kron(sx,s0)]; g5=g[0]@g[1]@g[2]@g[3]
D=np.zeros((256,256),complex)      # D_W - 1 = 3 - 1/2 sum[(1-g)U T + (1+g)U^+ T^+]
for x in range(16):
    D[16*x:16*x+16,16*x:16*x+16]+=3*np.eye(16)
    for k in range(4):
        y=up(x,k)
        D[16*x:16*x+16,16*y:16*y+16]-=.5*np.kron(np.eye(4)-g[k],U[x][k]); D[16*y:16*y+16,16*x:16*x+16]-=.5*np.kron(np.eye(4)+g[k],U[x][k].conj().T)
H=np.kron(np.eye(16),np.kron(g5,np.eye(4)))@D; w=np.linalg.eigvalsh((H+H.conj().T)/2)
print('defect',df,'antiherm',abs(H-H.conj().T).max(),'neg',(w<0).sum(),'gap',abs(w).min())
