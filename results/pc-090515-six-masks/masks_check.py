"""Numerical diagnostics only. Construct six masks from the three normal forms."""
import numpy as np

F = (-1j)**np.outer(np.arange(4),np.arange(4))/2
Z = np.diag([1,-1,1,-1])
I = np.eye(4)
idx = [0,2,1,3]
rng = np.random.default_rng(90515)


def unit(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]


def blocks(B,V,C):
    return np.block([[B,V],[V.conj().T,C]])[idx][:,idx]


def phase(z):
    return z/abs(z) if abs(z)>1e-10 else 1


def pair(a):
    return np.cos(a)*np.eye(2)+1j*np.sin(a)*np.eye(2)[::-1]


def compile_masks(U,B,E):
    W = E@F@B
    M = W@U.conj().T@Z@U@W.conj().T
    Q = F.conj().T@M@F
    c = np.diag([1,1,Q[0,2],Q[1,3]])
    C = F@c@F.conj().T
    K = U@W.conj().T@C.conj().T
    A = [K[j::2,j::2] for j in range(2)]
    def diff(a):
        return abs((A[0]@pair(-a))[0,0])**2-abs((A[1]@pair(-a))[0,0])**2
    a = np.arctan2(-diff(0),diff(np.pi/4))/2
    Y = [w@pair(-a) for w in A]
    b = np.arctan2(abs(Y[0][0,1]),abs(Y[0][0,0]))
    T = pair(b)
    L,D = I.astype(complex),I.astype(complex)
    for j,y in enumerate(Y):
        l = [phase(y[0,0]/T[0,0]),phase(y[1,0]/T[1,0])] if min(abs(T[0]))>1e-10 else None
        if l is None:
            h = int(abs(T[0,1])>.5)
            l = [phase(y[i,i^h]/T[i,i^h]) for i in range(2)]
            r = 1
        else:
            r = phase(y[0,1]/(T[0,1]*l[0]))
        L[j,j],L[j+2,j+2],D[j+2,j+2] = *l,r
    J = F@F
    masks = [L,np.diag(np.exp(1j*b*np.diag(Z))),J@D@J,
             J@np.diag(np.exp(1j*a*np.diag(Z)))@c@J,E,B]
    P = masks[0]
    for d in masks[1:]:
        P = P@F@d
    assert all(np.max(abs(d-np.diag(np.diag(d))))<1e-10 and
               np.max(abs(abs(np.diag(d))-1))<1e-10 for d in masks)
    return np.max(abs(P-U))


def run(A,E):
    w,V = np.linalg.eigh(A)
    assert np.max(abs(w-[-1,-1,1,1]))<1e-10
    B = np.diag(np.exp(2j*np.pi*rng.random(4)))
    K = blocks(unit(2),np.zeros((2,2)),unit(2))
    U = K@V[:,[2,0,3,1]].conj().T@B
    return compile_masks(U,B,E)


def test():
    for _ in range(100):
        p,d = rng.uniform(-1,1,2)
        def R(x):
            return np.array([[x,np.sqrt(1-x*x)],[np.sqrt(1-x*x),-x]])
        yield run(blocks(R(p),np.zeros((2,2)),R(d)),np.diag([1,1,-1,-1]))

        c,r = rng.uniform(-1,1,2)
        c,r = (c+r)/2,(c-r)/2
        H = np.array([[1,1],[1,-1]])/np.sqrt(2)
        V = H@np.array([[0,np.sqrt(1-(c+r)**2)],[np.sqrt(1-(c-r)**2),0]])@H
        A = blocks(np.array([[c,r],[r,c]]),V,np.array([[-c,r],[r,-c]]))
        M = F@A@F.conj().T
        t = np.sqrt(phase(M[0,1])/phase(M[1,2]))
        yield run(A,np.diag([1,t,-1,t]))

        v = rng.uniform(1/np.sqrt(2),1)
        k = rng.uniform(0,np.pi/2)
        V = v*np.array([[np.cos(k),1j*np.sin(k)],[-1j*np.sin(k),-np.cos(k)]])
        h = unit(2)
        G = np.sqrt(1-v*v)*h@np.diag([1,-1])@h.conj().T
        C = -V.conj().T@G@V/v**2
        P,D = (H@G@H)[0,1],(H@C@H)[0,1]
        theta = np.arcsin((P*D.conjugate()).imag/v**2)/2
        A = blocks(G,np.exp(1j*theta)*V,C)
        M = F@A@F.conj().T
        edges = [M[j,(j+1)%4] for j in range(4)]
        w = np.prod(edges)**.25
        e = [1]
        for j in range(3):
            e.append(e[-1]*edges[j]/((-1)**j*w))
        yield run(A,np.diag(e))


if __name__=='__main__':
    errors = np.array(list(test())).reshape(-1,3)
    print('maximum entry errors:',errors.max(axis=0))
    assert errors.max()<1e-9
