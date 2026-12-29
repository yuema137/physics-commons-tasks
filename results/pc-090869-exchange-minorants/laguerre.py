from fractions import Fraction as F
from math import comb, factorial


def shift(poly, a):
    return [sum(poly[k] * comb(k, j) * a**(k-j) for k in range(j, len(poly)))
            for j in range(len(poly))]


def certify(poly, a, b, depth=18):
    n = len(poly)-1
    power = [x * (b-a)**j for j, x in enumerate(shift(poly, a))]
    if all(sum(power[j]*comb(k, j)/comb(n, j) for j in range(k+1)) >= 0
           for k in range(n+1)):
        return 1
    if depth == 0:
        raise ArithmeticError((a, b))
    m = (a+b)/2
    return certify(poly, a, m, depth-1) + certify(poly, m, b, depth-1)


for coefficients, slack in [([5871, -471, -304, 66, -20], F(12, 10000)),
                            ([53125, -3125], F(11, 100))]:
    denominator = 10000 if len(coefficients) == 5 else 100000
    p = [F(1)] + [F(0)] * (4*len(coefficients)-3)
    for i, value in enumerate(coefficients):
        for j in range(2*i+1):
            p[2*j+1] -= F(value * (-1)**j * comb(2*i, j), denominator*factorial(j))
    if min(shift(p, F(6))) <= 0:
        raise ArithmeticError("tail")
    count = certify(p, F(0), F(2)) + certify(p, F(2), F(6))
    p[1] -= slack
    count_q = certify(p, F(25066, 10000), F(25067, 10000))
    print(F(sum(coefficients), denominator), slack, count, count_q)
