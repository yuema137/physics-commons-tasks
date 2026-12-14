"""Small exact-arithmetic kernel. No numerical eigensolver is trusted."""
from fractions import Fraction as F
from dataclasses import dataclass
import time
import re


class Invalid(ValueError):
    pass


class Unresolved(RuntimeError):
    pass


class Budget:
    def __init__(self, seconds=120, work=2000000):
        self.start = time.monotonic()
        self.seconds = seconds
        self.remaining = work
        self.used = 0

    def tick(self, units=1):
        self.remaining -= units
        self.used += units
        if self.remaining < 0 or time.monotonic() - self.start > self.seconds:
            raise Unresolved("certificate verification budget exhausted")


def q(x):
    if type(x) is int:
        if x.bit_length() > 8192:
            raise Unresolved("integer exceeds arithmetic budget")
        return F(x)
    if type(x) is str:
        if len(x) > 2500:
            raise Unresolved("rational token exceeds the input arithmetic budget")
        # Fraction expands decimal powers before its result can be size-checked.
        # Reject expensive exponents before constructing that integer power.
        exponent = re.search(r"[eE]([+-]?[\d_]+)\s*$", x)
        if exponent is not None and abs(int(exponent.group(1).replace("_", ""))) > 8192:
            raise Unresolved("decimal exponent exceeds the arithmetic budget")
        try:
            z = F(x)
        except (ValueError, ZeroDivisionError):
            raise Invalid("expected an integer or rational string")
        if max(z.numerator.bit_length(), z.denominator.bit_length()) > 8192:
            raise Unresolved("rational exceeds arithmetic budget")
        return z
    raise Invalid("numbers must be integers or rational strings; floats are not accepted")


@dataclass(frozen=True)
class C:
    re: F = F(0)
    im: F = F(0)
    err: F = F(0)  # Guaranteed l1 radius for a possibly transcendental value.

    def __add__(self, other):
        z = as_c(other)
        if not self.im and not z.im and not self.err and not z.err:
            return C(self.re+z.re)
        return C(self.re + z.re, self.im + z.im, self.err+z.err)

    __radd__ = __add__

    def __neg__(self):
        return C(-self.re, -self.im, self.err)

    def __sub__(self, other):
        return self + (-as_c(other))

    def __rsub__(self, other):
        return as_c(other) + (-self)

    def __mul__(self, other):
        z = as_c(other)
        if not self.im and not z.im and not self.err and not z.err:
            return C(self.re*z.re)
        radius = (self.err*(abs(z.re)+abs(z.im))
                  + z.err*(abs(self.re)+abs(self.im))+self.err*z.err)
        return C(self.re*z.re - self.im*z.im, self.re*z.im + self.im*z.re, radius)

    __rmul__ = __mul__

    def __truediv__(self, other):
        z = as_c(other)
        if z.err:
            raise Invalid("division by an uncertain complex number is not supported")
        if not self.im and not z.im and not self.err:
            if not z.re: raise Invalid("division by zero")
            return C(self.re/z.re)
        den = z.re*z.re + z.im*z.im
        if den == 0:
            raise Invalid("division by zero")
        return C((self.re*z.re + self.im*z.im)/den,
                 (self.im*z.re - self.re*z.im)/den,
                 self.err*(abs(z.re)+abs(z.im))/den)

    def conj(self):
        if not self.im: return self
        return C(self.re, -self.im, self.err)


def as_c(z):
    return z if isinstance(z, C) else C(F(z))


def cq(z):
    if type(z) is list:
        if len(z) != 2:
            raise Invalid("complex rationals are [real, imaginary]")
        return C(q(z[0]), q(z[1]))
    return C(q(z))


I = C(F(0), F(1))


def dot(x, y):
    return sum((as_c(a).conj()*b for a, b in zip(x, y)), C())


def positive_definite(matrix, budget):
    """Hermitian interval enclosure reduced to exact LDL* via a norm bound."""
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise Invalid("matrix is not square")
    a = [[as_c(v) for v in row] for row in matrix]
    for i in range(n):
        for j in range(n):
            if a[i][j] != a[j][i].conj():
                raise Invalid("matrix is not Hermitian")
    # For every enclosed Hermitian perturbation, ||Delta||_2 is bounded by
    # the largest absolute row sum. Checking midpoint - radius*I is sufficient.
    radius = max((sum((z.err for z in row), F(0)) for row in a), default=F(0))
    a = [[C(z.re-(radius if i == j else 0), z.im) for j, z in enumerate(row)]
         for i, row in enumerate(a)]
    for k in range(n):
        budget.tick(max(1, (n-k)**2))
        d = a[k][k]
        if d.im != 0 or d.re <= 0:
            return False
        for i in range(k+1, n):
            for j in range(k+1, i+1):
                a[i][j] = a[i][j] - a[i][k]*a[j][k].conj()/d
                a[j][i] = a[i][j].conj()
    return True


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def inverse3(a):
    d = det3(a)
    if d == 0:
        raise Invalid("singular matrix")
    cof = [[a[(i+1)%3][(j+1)%3]*a[(i+2)%3][(j+2)%3]
            - a[(i+1)%3][(j+2)%3]*a[(i+2)%3][(j+1)%3]
            for j in range(3)] for i in range(3)]
    return [[cof[j][i]/d for j in range(3)] for i in range(3)]


def pi_bounds(terms=24):
    """Machin identity plus alternating-series rational remainders."""
    def atan_bounds(n):
        s = sum((F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(terms)), F(0))
        nxt = F((-1)**terms, (2*terms+1)*n**(2*terms+1))
        return min(s, s+nxt), max(s, s+nxt)
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    return 16*a-4*d, 16*b-4*c


def ceil_q(z):
    return -((-z.numerator)//z.denominator)


def ceil_sqrt(z):
    import math
    if z < 0:
        raise Invalid("negative square-root bound")
    t = math.isqrt(z.numerator//z.denominator)
    return t if F(t*t) == z else t+1


def exp_i(x, budget, digits=24):
    """Rational Taylor enclosure of exp(i*x), with a Lagrange remainder.

    No library transcendental function participates in acceptance.
    """
    if type(digits) is not int or digits < 1:
        raise Invalid("phase precision must be a positive integer")
    if digits > 2000:
        raise Unresolved("phase precision exceeds the current arithmetic budget")
    if x == 0:
        return C(F(1))
    cos_sum, sin_sum = F(0), F(0)
    cos_term, sin_term = F(1), x
    tolerance = F(1, 10**digits)
    for n in range(10000):
        budget.tick()
        cos_sum += cos_term
        sin_sum += sin_term
        # Derivatives of sin/cos are bounded by one on the real line.
        cos_next = -cos_term*x*x/((2*n+1)*(2*n+2))
        sin_next = -sin_term*x*x/((2*n+2)*(2*n+3))
        error = abs(cos_next)+abs(sin_next)
        if error < tolerance/4:
            scale = 10**(digits+6)
            re = F((cos_sum*scale+F(1, 2)).numerator//(cos_sum*scale+F(1, 2)).denominator, scale)
            im = F((sin_sum*scale+F(1, 2)).numerator//(sin_sum*scale+F(1, 2)).denominator, scale)
            error += abs(cos_sum-re)+abs(sin_sum-im)
            error_scale = 10**(digits+3)
            error = F(ceil_q(error*error_scale), error_scale)
            return C(re, im, error)
        cos_term, sin_term = cos_next, sin_next
    raise Unresolved("transcendental enclosure exceeded its iteration budget")
