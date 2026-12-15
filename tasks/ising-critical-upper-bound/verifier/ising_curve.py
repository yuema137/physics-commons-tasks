# Copyright 2026 Yue Ma. SPDX-License-Identifier: Apache-2.0
"""Certified candidate upper curve of Joseph--Walsh--Boettcher (2026).

No floating point is used.  Returned endpoints are exact fractions.  The
non-dyadic method includes an analytic infinite-iteration tail bound; increasing
iterations improves its accuracy, with no fixed tolerance claimed.  See
support/docs/curve-definition.md for the proof and original-paper definition.
"""
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
import argparse
import json


@dataclass(frozen=True)
class Interval:
    lo: Fraction
    hi: Fraction

    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError("reversed interval")

    def strings(self):
        return [str(self.lo), str(self.hi)]


class Arithmetic:
    def __init__(self, bits=192, budget=None):
        if not isinstance(bits, int) or isinstance(bits, bool) or not 64 <= bits <= 4096:
            raise ValueError("bits must be an integer between 64 and 4096")
        self.budget = budget
        self.bits = bits
        self.scale = 1 << bits

    def enclose(self, lo, hi=None):
        if self.budget is not None:
            self.budget.tick()
        lo = Fraction(lo)
        hi = lo if hi is None else Fraction(hi)
        den = self.scale
        lower = (lo.numerator * den) // lo.denominator
        upper = -((-hi.numerator * den) // hi.denominator)
        return Interval(Fraction(lower, den), Fraction(upper, den))

    def add(self, x, y):
        return self.enclose(x.lo + y.lo, x.hi + y.hi)

    def sub(self, x, y):
        return self.enclose(x.lo - y.hi, x.hi - y.lo)

    def mul(self, x, y):
        v = [a*b for a in (x.lo, x.hi) for b in (y.lo, y.hi)]
        return self.enclose(min(v), max(v))

    def div(self, x, y):
        if y.lo <= 0 <= y.hi:
            raise ValueError("interval denominator contains zero")
        return self.mul(x, self.enclose(1/y.hi, 1/y.lo))

    def sqrt(self, x):
        if x.lo < 0:
            raise ValueError("negative square root")
        den = self.scale
        low = isqrt((x.lo.numerator * den * den) // x.lo.denominator)
        high = isqrt((x.hi.numerator * den * den) // x.hi.denominator)
        if Fraction(high*high, den*den) < x.hi:
            high += 1
        return Interval(Fraction(low, den), Fraction(high, den))

    def log_point(self, value):
        """Exact atanh series after binary range reduction into [1,2]."""
        value = Fraction(value)
        if value <= 0:
            raise ValueError("log domain")
        if value == 1:
            return self.enclose(0)
        if value < 1:
            p = self.log_point(1/value)
            return Interval(-p.hi, -p.lo)
        power = value.numerator.bit_length()-value.denominator.bit_length()
        if value < (Fraction(2)**power):
            power -= 1
        reduced = value / (Fraction(2)**power)
        assert 1 <= reduced < 2
        z = (reduced-1)/(reduced+1)
        p = z
        z2 = z*z
        acc = Fraction(0)
        index = 0
        target = Fraction(1, self.scale * 8)
        while True:
            acc += p / (2*index+1)
            p *= z2
            index += 1
            # Positive tail: 2 sum_{k=index} z^(2k+1)/(2k+1)
            tail = 2*p/((2*index+1)*(1-z2))
            if tail <= target:
                break
        result = self.enclose(2*acc, 2*acc+tail)
        if power:
            # log(2) with the same series but no recursive range reduction.
            z = Fraction(1, 3)
            z2 = z*z
            p, acc, index = z, Fraction(0), 0
            while True:
                acc += p / (2*index+1)
                p *= z2
                index += 1
                tail = 2*p/((2*index+1)*(1-z2))
                if tail <= target:
                    break
            ln2 = self.enclose(2*acc, 2*acc+tail)
            result = self.add(result, self.mul(self.enclose(power), ln2))
        return result

    def log(self, x):
        if x.lo <= 0:
            raise ValueError("log interval domain")
        return Interval(self.log_point(x.lo).lo, self.log_point(x.hi).hi)

    def theta(self, reciprocal_weight):
        """1/artanh(1/y) = 2/log((y+1)/(y-1)), increasing for y>1."""
        y = reciprocal_weight
        if y.lo <= 1:
            raise ValueError("reciprocal critical weight must exceed one")
        lower_log = self.log_point((y.lo+1)/(y.lo-1))
        upper_log = self.log_point((y.hi+1)/(y.hi-1))
        return self.enclose(2/lower_log.hi, 2/upper_log.lo)


def _validate_q(q):
    if not isinstance(q, int) or isinstance(q, bool) or q < 6:
        raise ValueError("q must be an integer >= 6")
    # A real resource bound on huge rational/log computations, not a graph bound.
    if q.bit_length() > 16384:
        raise ValueError("q exceeds the 16384-bit arithmetic resource limit")


def reciprocal_curve_interval(q, iterations=4096, bits=192, budget=None):
    """Enclose 1/t*(q).  Returns (Interval, method).

    Exact Apollonian recurrence is used at q=6*2**k.  Otherwise the
    reciprocal-iteration limit has a proved tail <=4*C/(Y_n+1).
    """
    _validate_q(q)
    if not isinstance(iterations, int) or isinstance(iterations, bool) or not 1 <= iterations <= 1000000:
        raise ValueError("iterations must be an integer from 1 through 1000000")
    a = Arithmetic(bits, budget=budget)
    one, two = a.enclose(1), a.enclose(2)
    y0 = a.add(two, a.sqrt(a.enclose(3)))

    def forward(y):
        # F(y)=(y+1+sqrt((y+3)^2-16))/2 is monotone for y>=y0.
        def point(v):
            sq = a.sqrt(a.enclose((v+3)**2-16))
            return a.div(a.add(a.enclose(v+1), sq), two)
        return Interval(point(y.lo).lo, point(y.hi).hi)

    ratio, steps = q, 0
    while ratio % 2 == 0 and ratio != 6:
        ratio //= 2
        steps += 1
    if ratio == 6:
        y = y0
        for _ in range(steps):
            y = forward(y)
        return y, "exact_apollonian_recurrence"

    c = a.div(a.mul(two, a.log_point(Fraction(q, 6))), a.log_point(2))
    y = y0
    for _ in range(iterations):
        y = forward(y)
    z = a.add(y, c)
    for _ in range(iterations):
        # eta is increasing on [1,infinity); endpoint evaluation avoids
        # interval dependency in y-2+4/(y+1).
        lower = z.lo-2+4/(z.lo+1)
        upper = z.hi-2+4/(z.hi+1)
        z = a.enclose(lower, upper)
    tail = 4*c.hi/(y.lo+1)
    lo = max(y0.lo, z.lo-tail)
    return a.enclose(lo, z.hi), "reciprocal_limit_with_proved_tail"


def curve_interval(q, iterations=4096, bits=192):
    """Enclose theta*(q), not an attained construction value in general."""
    y, method = reciprocal_curve_interval(q, iterations, bits)
    return Arithmetic(bits).theta(y)


def describe_curve(q, iterations=4096, bits=192):
    y, method = reciprocal_curve_interval(q, iterations, bits)
    theta = Arithmetic(bits).theta(y)
    return {
        "q": q,
        "method": method,
        "iterations": iterations,
        "arithmetic_bits": bits,
        "reciprocal_weight_interval": y.strings(),
        "candidate_upper_temperature_interval": theta.strings(),
        "curve_is_conjectured_universal_bound": True,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("q", type=int)
    parser.add_argument("--iterations", type=int, default=4096)
    parser.add_argument("--bits", type=int, default=192)
    args = parser.parse_args()
    try:
        print(json.dumps(describe_curve(args.q, args.iterations, args.bits), indent=2))
    except (ValueError, ArithmeticError) as exc:
        print(json.dumps({"status": "inconclusive", "reason": str(exc)}))
        raise SystemExit(2)
