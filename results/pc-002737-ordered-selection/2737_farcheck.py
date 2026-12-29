from datetime import datetime, timezone
from functools import lru_cache
import importlib
from multiprocessing import Pool
import sys

m = importlib.import_module("2737_farfield")
arb = m.arb
N = 44


@lru_cache(None)
def setup():
    m.bounds()
    rule = list(m.quadrature())
    arule = list(m.gauss(56))
    mrule = list(m.gauss(32))
    if not sum(abs(l) for _,_,l in m.gauss(72,True)) < 2:
        raise ArithmeticError("log weights")
    cosines = [(arb(i)/N).cos_pi() for i in range(2*N)]
    samples = [(arb(i)/132).cos_pi() for i in range(133)]
    return rule,arule,mrule,cosines,samples


def check(j):
    rule,arule,mrule,cosines,samples = setup()
    x = (arb(j)/480).cos_pi()
    s = (1+x)/2
    c = [m.base.clenshaw(row,x)/2**46 for row in zip(*m.rows)]
    p = [m.base.clenshaw(row,x)/2**46 for row in zip(*m.base.data)]
    a = m.anchor(p,5*s/(1+4*s),arule)
    values = []
    for i in range(N+1):
        y = (1+cosines[i])/256
        dy = arb(1)/128-y
        corr = arb(0)
        for t,w,_ in mrule:
            q = y+t*dy
            z = m.horner(c,q)
            corr -= w*z*z/(1+(1+q*z)**2)
        z = m.horner(c,y)
        rem = m.local(c,y,rule)-m.pi/2+2*c[0]-z*(2+y*z)*(1+y*(a-128+dy*corr))
        values.append(rem/(4*m.pi))
    values[0] /= 2
    values[-1] /= 2
    coeff = [sum(v*cosines[i*k%(2*N)] for i,v in enumerate(values))*2/N
             for k in range(N+1)]
    coeff[0] /= 2
    coeff[-1] /= 2
    worst = arb(0)
    for t in samples:
        worst = worst.max(abs(m.base.clenshaw(coeff,t)))
    if not worst < arb(54)/10**12:
        raise ArithmeticError((j,worst))
    return j,worst.str(10),datetime.now(timezone.utc).isoformat()


if __name__ == "__main__":
    with Pool(2) as pool:
        for result in pool.imap(check,range(*map(int,sys.argv[1:]))):
            print(*result,flush=True)
