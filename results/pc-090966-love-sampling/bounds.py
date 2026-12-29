"""Exact arithmetic for the two Rolle recurrences in the accompanying note."""
from fractions import Fraction
from functools import lru_cache
from math import prod


@lru_cache(None)
def count(n, forms, degrees):
    if len(forms) + len(degrees) != n:
        raise ValueError("wrong dimension")
    if not forms:
        return Fraction(prod(degrees), 2)
    weight = sum(forms) + sum(degrees) - (n + 1) - max(len(forms) - 2, 0)
    def term(degree):
        return count(n, forms[:-1], degrees + (degree,))
    result = (term(weight) + (n - 2) * term(1)
              + (Fraction(n, 2) + forms.count(6)) * term(2))
    if all(d > 2 for d in degrees):
        print(n, forms, degrees, weight, term(weight), term(1), term(2), result)
    return result


if __name__ == "__main__":
    print("pair:", count(4, (4, 4, 6, 6), ()))
    print("direction:", count(3, (4, 6), (8,)))
