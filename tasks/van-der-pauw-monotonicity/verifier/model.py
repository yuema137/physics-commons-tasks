"""Annular four-contact response, with a rigorous infinite-product enclosure."""
from fractions import Fraction
from .intervals import Interval, pi_interval, trig_interval


class Inconclusive(ArithmeticError):
    pass


def response(radius, contacts, bits=256, max_terms=4096):
    """contacts=(u1,u2,u3), angles 0,2pi*u1,2pi*u2,2pi*u3.

    G_a(t)=sin(pi*t) product[n>=1](1-2*a^(2n)*cos(2pi*t)/(1+a^(4n))).
    F=(G(u3)G(u2-u1)+G(u1)G(u3-u2))/(G(u2)G(u3-u1)).
    """
    a = Interval.exact(radius, bits)
    q = a*a
    if q.hi >= q.scale:
        raise Inconclusive('radius too close to one for this precision')
    pi = pi_interval(bits)
    u1,u2,u3 = contacts
    turns = [u3, u2-u1, u1, u3-u2, u2, u3-u1]
    # Six factors can share a value (e.g. the equal-spacing control).
    turns = sorted(set(turns))
    sine, cosine, products = {}, {}, {}
    for t in turns:
        ti = Interval.exact(t, bits)
        sine[t] = trig_interval(pi*ti, 'sin')
        # cos(2pi*t) = cos(2pi*min(t,1-t)), with argument <= pi.
        cosine[t] = trig_interval(2*pi*Interval.exact(min(t,1-t), bits), 'cos')
        products[t] = Interval.exact(1, bits)
    qn = Interval.exact(1, bits)
    tail = None
    terms = 0
    for n in range(1, max_terms+1):
        qn = qn*q
        denominator = 1+qn*qn
        for t in turns:
            factor = 1-2*qn*cosine[t]/denominator
            if factor.lo <= 0:
                raise Inconclusive('factor positivity needs more precision')
            products[t] = products[t]*factor
        # The tail's absolute perturbations sum to <= B = 2 q^(n+1)/(1-q).
        bound = 2*(qn*q)/(1-q)
        terms = n
        if bound.hi <= (1 << (bits-bits//2)):
            if bound.hi >= bound.scale:
                continue
            # product tail is in [1-B,1/(1-B)], including mixed signs.
            low = (1-bound).lo
            high = (1/(1-bound)).hi
            tail = Interval(low, high, bits)
            break
    if tail is None:
        raise Inconclusive('increase max_terms or precision_bits; tail budget exhausted')
    values = {t:sine[t]*products[t]*tail for t in turns}
    if any(x.lo <= 0 for x in values.values()):
        raise Inconclusive('positive product unresolved at this precision')
    numerator = values[u3]*values[u2-u1]+values[u1]*values[u3-u2]
    denominator = values[u2]*values[u3-u1]
    if denominator.lo <= 0:
        raise Inconclusive('product-ratio denominator needs more precision')
    result = numerator/denominator
    return result, {'terms': terms, 'tail_multiplier':tail.payload(),
                    'precision_bits':bits}
