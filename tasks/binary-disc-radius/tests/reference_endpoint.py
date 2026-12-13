"""Independent exact-interval certificate of the published family's HCP crossing."""
from fractions import Fraction as Q
from verifier.check import REF_LO, REF_HI, sqrt_bounds, decimal_bound


class I:
    def __init__(self,lo,hi=None):
        self.lo=Q(lo);self.hi=Q(lo if hi is None else hi)
        assert self.lo<=self.hi
    def __add__(self,other):
        other=as_i(other);return I(self.lo+other.lo,self.hi+other.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,other):return self+-as_i(other)
    def __rsub__(self,other):return as_i(other)+-self
    def __mul__(self,other):
        other=as_i(other)
        products=[a*b for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return I(min(products),max(products))
    __rmul__=__mul__
    def __truediv__(self,other):
        other=as_i(other);assert not other.lo<=0<=other.hi
        return self*I(1/other.hi,1/other.lo)
    def __rtruediv__(self,other):return as_i(other)/self
    def sqrt(self):
        assert self.lo>=0
        return I(sqrt_bounds(self.lo)[0],sqrt_bounds(self.hi)[1])


def as_i(x):return x if isinstance(x,I) else I(x)


class D:
    def __init__(self,v,d=0):self.v=as_i(v);self.d=as_i(d)
    def __add__(self,x):
        x=as_d(x);return D(self.v+x.v,self.d+x.d)
    __radd__=__add__
    def __neg__(self):return D(-self.v,-self.d)
    def __sub__(self,x):return self+-as_d(x)
    def __rsub__(self,x):return as_d(x)+-self
    def __mul__(self,x):
        x=as_d(x);return D(self.v*x.v,self.d*x.v+self.v*x.d)
    __rmul__=__mul__
    def __truediv__(self,x):
        x=as_d(x);return D(self.v/x.v,(self.d*x.v-self.v*x.d)/(x.v*x.v))
    def __rtruediv__(self,x):return as_d(x)/self
    def sqrt(self):
        s=self.v.sqrt();return D(s,self.d/(2*s))


def as_d(x):return x if isinstance(x,D) else D(x)


def family_area_margin(r):
    """area^2 - 12*(1+r^2)^2 for the two-small/two-large primitive cell."""
    h=(1+2*r).sqrt()
    q=(r*(r+2)).sqrt()
    square=(1+r)*(1+r)
    x=2*(r+h*q)/square
    height=2*h+2*(-h+r*q)/square
    area=x*height
    s=1+r*r
    return area*area-12*s*s


def certify():
    # All operations are outward exact rational intervals. The derivative is
    # positive on this entire interval by subdivision, not merely at sample nodes.
    lo=Q('0.6456');hi=Q('0.6460');lower=None
    for j in range(128):
        box=I(lo+(hi-lo)*j/128,lo+(hi-lo)*(j+1)/128)
        derivative=family_area_margin(D(box,1)).d
        assert derivative.lo>0
        lower=derivative.lo if lower is None else min(lower,derivative.lo)
    left=family_area_margin(D(REF_LO)).v
    right=family_area_margin(D(REF_HI)).v
    assert left.hi<0<right.lo
    return {'endpoint_interval':[str(REF_LO),str(REF_HI)],
            'negative_left':[decimal_bound(left.lo,places=65),
                             decimal_bound(left.hi,True,places=65)],
            'positive_right':[decimal_bound(right.lo,places=65),
                              decimal_bound(right.hi,True,places=65)],
            'derivative_lower':decimal_bound(lower,places=20),
            'derivative_positive_on_whole_interval':True,
            'endpoint_signs_certified':True}


if __name__=='__main__':
    import json
    print(json.dumps(certify(),sort_keys=True))
