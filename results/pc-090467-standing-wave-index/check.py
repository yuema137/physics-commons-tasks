"""Check the extension arithmetic; endpoint margins are cited inputs."""
from fractions import Fraction as F
from math import ceil, factorial
from pathlib import Path

assert __debug__
L = F("1.571")
assert F(".86") * F("3.61") < F("3.14") < 2 * L < F(".88") * F("3.6")
assert max(F(".88")**2 / 2, L - 1 - F(".86")**2 / 2 + F(".86")**4 / 8) < F(".054") * F("7.2")
for p, cap in [(F("3.6"), F(".010")), (F("3.29"), F(".012"))]:
    assert (L**2 - 2) / (4*p**2) + 1 / (8*p**4) < cap
assert 13 - F("4.6")**2 / 10 > F("3.29")**2
assert 13 - F("5.75")**2 / 5 > F("2.5")**2
for a, caps in [(F("4.6"), (297, 257)), (F("5.75"), (77, 319))]:
    assert sum(c*c for c in caps) < 400**2
    for d, cap in enumerate(caps):
        for j in (17, 18):
            value = sum((-1)**i * (a/2)**(2*i+d) / (factorial(i)*factorial(i+d))
                        for i in range(j+1))
            assert abs(value) < F(cap, 1000)

rows = [line.strip("|").split("|") for line in Path(__file__).with_name("bound.md").read_text().splitlines()
        if line.startswith("|") and line[1].isdigit()]
assert [int(r[0]) for r in rows] == list(range(3, 13))
for number, end, u, v, margin, cap, loss in rows:
    b, u, v = map(F, (end, u, v))
    m = int(number) <= 4
    if m:
        assert b <= F(".1")
        c = F("5.29") * F(".012")
    else:
        c = F(cap)
        if number == "5":
            assert b <= F(".2") and (L-1)/5 < c
        else:
            w = max(0, F("5.75")**2*b - 13)
            assert w < 15 and 2*15*L**2 / (31*32) < F(1, 2)
            terms = [(i+1)*w**i*L**(2*i+4)/factorial(2*i+4) for i in range(14)]
            assert sum(terms) + terms[-1] < c
    derivative = (F(".054")*max(abs(u), abs(u+v))
                  + F(".010")*(F(".22")*m + 4*abs(v)*b) + F(".4")*c)
    cost = ceil((F("3.61")**2 - 13)*10**6*derivative)
    assert cost == int(loss) and int(margin) - cost >= 76
    print(number, cost, int(margin) - cost)
