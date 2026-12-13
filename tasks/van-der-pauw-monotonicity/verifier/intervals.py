"""Directed fixed-point real intervals, using integer arithmetic only."""
from dataclasses import dataclass
from fractions import Fraction


def ceildiv(a, b):
    return -((-a) // b)


@dataclass(frozen=True)
class Interval:
    lo: int
    hi: int
    bits: int

    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError('reversed interval')

    @property
    def scale(self):
        return 1 << self.bits

    @classmethod
    def exact(cls, value, bits):
        q = Fraction(value)
        scale = 1 << bits
        return cls(q.numerator * scale // q.denominator,
                   ceildiv(q.numerator * scale, q.denominator), bits)

    def cast(self, other):
        result = other if isinstance(other, Interval) else self.exact(other, self.bits)
        if result.bits != self.bits:
            raise ValueError('mixed precisions')
        return result

    def __add__(self, other):
        other = self.cast(other)
        return Interval(self.lo + other.lo, self.hi + other.hi, self.bits)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo, self.bits)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) - self

    def __mul__(self, other):
        other = self.cast(other)
        products = [self.lo*other.lo, self.lo*other.hi,
                    self.hi*other.lo, self.hi*other.hi]
        return Interval(min(products)//self.scale,
                        ceildiv(max(products), self.scale), self.bits)

    __rmul__ = __mul__

    def reciprocal(self):
        if self.lo <= 0 <= self.hi:
            raise ArithmeticError('division interval contains zero')
        # Reciprocal is decreasing on either component of R excluding zero.
        return Interval(self.scale*self.scale//self.hi,
                        ceildiv(self.scale*self.scale, self.lo), self.bits)

    def __truediv__(self, other):
        return self * self.cast(other).reciprocal()

    def __rtruediv__(self, other):
        return self.cast(other) / self

    def power(self, n):
        if n < 0:
            return self.reciprocal().power(-n)
        out = self.exact(1, self.bits)
        x = self
        while n:
            if n & 1:
                out = out*x
            x = x*x
            n >>= 1
        return out

    def widen(self, units):
        return Interval(self.lo-units, self.hi+units, self.bits)

    def payload(self):
        return {'lower_numerator': str(self.lo), 'upper_numerator': str(self.hi),
                'denominator': str(self.scale)}


def atan_reciprocal(d, bits):
    """Alternating series with exact rational terms and a first-omitted bound."""
    total = Fraction(0)
    n = 0
    term = Fraction(1, d)
    threshold = Fraction(1, 1 << (bits+16))
    while True:
        total += term if n % 2 == 0 else -term
        n += 1
        term = Fraction(1, (2*n+1)*pow(d, 2*n+1))
        if term < threshold:
            next_sum = total + (term if n % 2 == 0 else -term)
            lower, upper = sorted((total, next_sum))
            return Interval(Interval.exact(lower, bits).lo,
                            Interval.exact(upper, bits).hi, bits)


def pi_interval(bits):
    # Machin: pi = 16 atan(1/5) - 4 atan(1/239).
    return 16*atan_reciprocal(5, bits) - 4*atan_reciprocal(239, bits)


def trig_interval(x, kind):
    """Taylor polynomial with Lagrange error; valid on the whole input interval."""
    if kind not in ('sin', 'cos'):
        raise ValueError('unknown trigonometric function')
    bits = x.bits
    degree = 1 if kind == 'sin' else 0
    term = x if degree else Interval.exact(1, bits)
    out = term
    square = x*x
    # Absolute Lagrange remainder after degree d is |x|^(d+1)/(d+1)!.
    # Use a deliberately larger bound |x|^(d+2)/(d+2)! after taking both
    # vanishing coefficients into account: the next nonzero Taylor degree.
    magnitude = Interval.exact(Fraction(max(abs(x.lo), abs(x.hi)), x.scale), bits)
    error = magnitude.power(degree+2)
    factorial = 1
    for k in range(2, degree+3):
        factorial *= k
    error = error / factorial
    while error.hi > 1:
        denominator = (degree+1)*(degree+2)
        term = -(term*square/denominator)
        out = out + term
        degree += 2
        error = error*magnitude*magnitude/((degree+1)*(degree+2))
        if degree > bits+128:
            raise ArithmeticError('trigonometric budget exhausted')
    return out.widen(error.hi)
