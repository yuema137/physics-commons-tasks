"""Independent floating-point quadrature of low weak forms. Not part of the proof."""
import numpy as np
from numpy.polynomial import Legendre, chebyshev
from scipy.special import roots_legendre
from scipy.linalg import block_diag
import certificate as cert


def direct(n, j, i, degree, Y):
    z, weights = roots_legendre(192)
    t = cert.times[i]/100
    g = cert.rates[i]/10000
    k = n/2
    s = ((t+6)/41)**.13
    p = np.pi*(np.arange(128 if t < 1 else 64)+.5)
    amp = .1*(1+p*p/(4*40**4*(1-1/3200)))*np.exp(-p*p*(t+5/64)/500)
    coef = chebyshev.chebinterpolate(lambda u: np.cos(np.outer(u, p))@amp, degree)
    beta = chebyshev.chebval(z, coef)
    streams = [Legendre.basis(2*l+j+2).integ(2, lbnd=-1) for l in range(24)]
    scalars = [Legendre.basis(m).integ(lbnd=-1) if m >= 0 else Legendre([1])
               for m in range(j-1, 48+j-1, 2)]
    # The odd scalar primitive of P_0 is z, not z+1.
    if j == 1:
        scalars[0] = Legendre([0, 1])
    u = np.column_stack([f.deriv()(z) for f in streams])
    w = -1j*k*np.column_stack([f(z) for f in streams])
    q = np.column_stack([f(z) for f in scalars])
    uz = np.column_stack([f.deriv(2)(z) for f in streams])
    qz = np.column_stack([f.deriv()(z) for f in scalars])
    def gram(a, b):
        return a.conj().T@((weights/2)[:, None]*b)
    M = block_diag(gram(u,u)+gram(w,w), gram(q,q))
    D = k*k*M + block_diag(gram(uz,uz)+k*k*gram(u,u), gram(qz,qz))
    adv = -1j*k*(1-z[:, None]**2)
    L = -.002*D + np.block([
        [gram(u,adv*u+2*z[:, None]*w)+gram(w,adv*w), gram(w,q/(3*s))],
        [gram(q,-3*s*beta[:, None]*w), gram(q,(adv+.13/(t+6))*q)]
    ])
    J = [*range(15), *range(24,39)]
    W = g*M-L
    F = W + M[:, J]@Y@W[J, :]
    return (F+F.T.conj())/2


def main():
    knots, _, _ = cert.schedule()
    worst = 0
    for n, i in [(1, 0), (3, 1), (11, 4), (13, 5), (26, 13),
                 (1, 21), (2, 22), (6, 27), (50, 0)]:
        for j in range(2):
            r = knots[i][0]
            Y = cert.c.propose(n/2, j)
            F = cert.pencil(cert.A(n)/2, j, cert.v.CM(Y.tolist()), knots[i])
            J = [*range(24), *range(r,r+24)]
            test = np.array(cert.c.sub(F, J, J).tolist(), complex)
            ref = direct(n, j, i, 2*(r-29), Y)
            rel = np.linalg.norm(test-ref)/np.linalg.norm(ref)
            assert rel < 1e-9, (n, i, j, rel)
            worst = max(worst, rel)
    print("18 low forms, max relative Frobenius error:", worst)


if __name__ == "__main__":
    main()
