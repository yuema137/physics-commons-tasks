"""Exact all-sector comparison on the open 4 by 4 square."""
from itertools import product
import numpy as np


def certify():
    states = np.arange(65536, dtype=np.int64)
    diag = np.full_like(states, 2560)
    for i,j in product(range(4),repeat=2):
        k = (i in (1,2)) + (j in (1,2))
        sign = (-1)**(i+j) * (2*((states >> (4*j+i)) & 1)-1)
        diag += (-48,96,304)[k] * sign
    columns = []
    for step in (1,4):
        for i,j in product(range(3),range(2)):
            sites = [i*step+(j+k)*(5-step) for k in range(3)]
            base = states
            for p in sites:
                base = base[((base>>p)&1 == 0) & ((base>>(p+step))&1 == 1)]
            flips = [sum(bit*((1<<p)+(1<<(p+step))) for bit,p in zip(bits,sites))
                     for bits in product(range(2),repeat=3)]
            idx = base[:,None] ^ np.array(flips,dtype=np.int64)
            assert np.unique(idx).size == 8192
            columns.append((70 if i==1 else 45,idx))
    assert len(columns)==12 and diag.min()>=0 and diag.max()<=5000
    x = np.ones_like(states)
    for n in range(1,501):
        assert 1 <= x.min() and x.max() <= 10**13
        y = diag*x
        for weight,idx in columns:
            y[idx] += weight*x[idx].sum(axis=1,keepdims=True)
        if np.all(y <= 5494*x):
            print('certified at step',n)
            return
        x = 1+y//5500
        if n == 1:
            x *= 10**11
    raise AssertionError('no certificate')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    certify()
