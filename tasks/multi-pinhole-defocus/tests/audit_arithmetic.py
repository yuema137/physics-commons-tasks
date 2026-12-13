"""Standalone seeded arithmetic checks added during adversarial review.

Run: PYTHONPATH=. python tests/audit_arithmetic.py
"""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
import random
import numpy as np
from verifier import intervals as iv
from verifier.check import gauss


def main():
    rng=random.Random(4107)
    count=0
    for _ in range(1000):
        a,b,c,d=[Q(rng.randint(-100000,100000),rng.randint(1,100000)) for j in range(4)]
        a,b=sorted((a,b));c,d=sorted((c,d))
        aa=(iv.rational(a)[0],iv.rational(b)[1])
        bb=(iv.rational(c)[0],iv.rational(d)[1])
        cases=[(iv.add,[a+c,b+d]),(iv.sub,[a-d,b-c]),(iv.mul,[a*c,a*d,b*c,b*d])]
        if not c<=0<=d:
            cases.append((iv.div,[a/c,a/d,b/c,b/d]))
        for operation,values in cases:
            lo,hi=operation(aa,bb)
            assert Q.from_float(float(lo))<=min(values)<=max(values)<=Q.from_float(float(hi))
            count+=1
    print('Exact-rational interval fuzz checks passed:',count)
    for n in (12,16,20):
        r,w=gauss(n)
        power=iv.exact(np.ones(n))
        for k in range(2*n-1):
            lo,hi=iv.total(iv.mul(w,power))
            target=Q(2,k+2)
            assert Q.from_float(float(lo))<=target<=Q.from_float(float(hi))
            power=iv.mul(power,r)
        print('Gauss radial moments passed:',n,'nodes;',2*n-1,'moments')
    with localcontext() as context:
        context.prec=90
        h=Decimal('0.5')
        sh=(h.exp()-(-h).exp())/2
        ch=(h.exp()+(-h).exp())/2
        assert sh<Decimal('.522') and ch<Decimal('1.128')
        assert 4*Decimal(11).exp()<240000
        assert Decimal(5).exp()<150
        assert 4*Decimal(4).exp()<220
        assert (4*sh).exp()<9
    print('All analytic-bound numerical constants checked at 90 digits.')


if __name__=='__main__':
    main()
