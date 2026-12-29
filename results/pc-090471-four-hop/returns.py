from fractions import Fraction as F
from functools import lru_cache


@lru_cache(None)
def tail(rates, targets):
    if not targets:
        return F(1)
    if not rates:
        return F(0)
    a, b = rates[0], targets[0]
    return (a * tail(rates[1:], targets) + b * tail(rates, targets[1:])) / (a + b)


def edges(state):
    word, mask = state
    for x in range(4):
        if word and word[-1] & x & 1 and x >> 1:
            continue
        w = word + (x,)
        cost = F(14142136, 10000000) if x >> 1 else F(1)
        if len(w) == 6:
            a, b, c, d, e, _ = [j & 1 for j in w]
            o, p, q, r, s, u = [j >> 1 for j in w]
            m = (b*q + d*r) * (1-c)
            h = a*o*p*(1-q) + e*s*u*(1-r)
            cost /= 1 + m + h
            next_mask = mask >> 1
            if c and not (b or d or q*r):
                rates = [1]
                targets = []
                used = 4
                if not q:
                    rates.append(1+a*p)
                    used |= 2
                if not r:
                    rates.append(1+e*s)
                    used |= 8
                if p != q:
                    targets.append(2)
                    used |= 1
                if r != s:
                    targets.append(2)
                    used |= 16
                if targets and not (mask & used):
                    cost *= tail(tuple(rates), tuple(targets))
                    next_mask = (mask | used) >> 1
            w = w[1:]
        else:
            next_mask = 0
        yield (w, next_mask), cost


def matrix():
    states = [((), 0)]
    ids = {states[0]: 0}
    rows = []
    for state in states:
        row = []
        for dest, weight in edges(state):
            if dest not in ids:
                ids[dest] = len(states)
                states.append(dest)
            row.append((ids[dest], weight))
        rows.append(row)
    return rows


if __name__ == "__main__":
    rows = matrix()
    v = [10**12] * len(rows)
    for _ in range(45):
        y = [sum(2*w*v[j] for j, w in row) for row in rows]
        v = [int(a/7) for a in y]
    if min(v) <= 0:
        raise ArithmeticError("nonpositive vector")
    bound = max(sum(2*w*v[j] for j, w in row)/v[i] for i, row in enumerate(rows))
    if bound >= F(698217, 100000):
        raise ArithmeticError("comparison failed")
    print(len(rows), bound, float(bound))
