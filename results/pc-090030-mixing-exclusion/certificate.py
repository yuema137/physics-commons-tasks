"""Time-dependent buoyancy metric for the stratified mixing exclusion."""
from pathlib import Path
from hashlib import sha256
import multiprocessing as mp
import sys

if not __debug__:
    raise RuntimeError("assertions are required")
root = Path(__file__).resolve().parent
assert sha256((root / "verify.py").read_bytes()).hexdigest() == (
    "ff9e8857228118185817342b5561389a8cc4edd7a96466eff2af098f65f78c68")
import verify as v
assert Path(v.__file__).resolve() == root / "verify.py"
v.upstream(root / "upstream")
from verify import A, C, Mat, c, th

times = [18, 25, 35, 50, 70] + th.TIMES
rates = [1510, 1410, 1300, 1180, 1065, 945, 870, 785, 710, 636,
         575, 483, 412, 325, 255, 205, 159, 121, 83, 41, 3, 0, 0, 0, 0, 4, 20, 38]
d = A(13)/100

def scale(t):
    return (((t+6)/41).log()*d).exp()

def schedule():
    # Reuse only the rigorously enclosed profile polynomials and their degrees.
    old = v.schedule()
    assert len(old) == len(times) == len(rates) == 28
    s = G = integral = A(0)
    before = [b for p, rho, b in v.modes(s, 256)]
    out = []
    for i, ((r, _, B), ti, gi) in enumerate(zip(old, times, rates, strict=True)):
        t, g = A(ti)/100, A(gi)/10000
        h = t-s
        a, b = scale(s), scale(t)
        lam = d/(t+6)
        assert h > 0 and g >= 0 and lam <= g + A.pi()**2/2000
        after = list(v.modes(t, 256))
        peak = sum(y for p, rho, y in after)
        eta = A(510 if i < 5 else 22)/10**6
        cap = max((1/(3*b)+3*b*eta).upper(), (3*b*(peak+eta)-1/(3*b)).upper())
        assert cap < A('2.6')
        assert A('.24')**2 + (cap/2)**2 < (A('1.3005')+g-lam)**2
        assert 1/(3*b)+3*b*eta < A('.5')
        assert 3*b*(A('.1')/A('.48')+eta)-1/(3*b) < A('.5')
        assert 1+A('.25')**2 < (A('1.3005')+g-lam)**2
        assert 25*(4+A('2.6'))/48**3 + lam/48**2 < A('.9')/500
        out.append((r, g, B, b, lam))

        D = s+6
        beta_error = h*b*A(510 if i <= 5 else 22)/10**6
        for x, (_, rho, y) in zip(before, after, strict=True):
            area = (x-y)/rho
            beta_error += b*((x+y)*h/2-area if i else area-h*y)
        if i:
            beta_error += h**3*d*(1-d)*a*sum(before)/(12*D**2)
            beta_error += h*(b-a)*(sum(before)-peak)/6
            inv_error = h**3*d*(1+d)/(36*a*D**2)
            lam_error = h**3*2*d/(12*D**3)
        else:
            beta_error += (b-a)*sum(before)*h
            inv_error = h*(1/a-1/b)/3
            lam_error = h*(d/D-lam)
        G += h*(g+A(rates[max(i-1, 0)])/10000)/2
        G += A('2.28')*beta_error + A('1.83')*inv_error + A('1.52')*lam_error
        integral += h*G.exp()
        before, s = [y for p, rho, y in after], t
    assert s == 100
    print("New exponential and integral bounds", G.exp(), integral, flush=True)
    return out, G.exp(), integral

def pencil(k, j, Y, knot):
    r, rate, B, b, lam = knot
    m, L, ht, f = c.form(k, j, r)
    coupling = ht*B*f
    for i in range(r):
        for l in range(r):
            L[i, r+l] = L[i, r+l]/b
            L[r+i, l] = C(0, 3*k*b*coupling[i,l])
            L[r+i, r+l] += lam*m[r+i, r+l]
    I = v.indices(r)
    W = rate*m-L
    return c.herm(W + c.sub(m, range(2*r), I)*Y*c.sub(W, I, range(2*r)))

def check(key):
    n, j = key
    for i, knot in enumerate(knots):
        try:
            c.pos(pencil(A(n)/2, j, matrices[key], knot))
        except Exception as err:
            raise ArithmeticError((key, i)) from err
    return key, len(knots)

def main(workers):
    global knots, matrices
    knots, growth, budget = schedule()
    assert growth < A('2.59') and budget < 231
    assert scale(A(100)) > A('1.13')
    a0 = (A('26.6')*A('1.17e-10')).sqrt()
    loss = 75*231*a0
    assert loss < A('.967')
    terminal = A('2.59')*a0/(1-loss)
    denominator = A('.0125')*(-A.pi()**2/20).exp()
    cap = terminal/(A('3.39')*A(3).sqrt()*denominator)
    assert cap < A('.097')
    print("Loss, terminal norm and mixing bounds", loss, terminal, cap, flush=True)
    keys = [(n, j) for n in range(1,51) for j in range(2)]
    V = Mat(2*c.N+4, 2*c.N+4)
    matrices = {}
    for key in keys:
        matrices[key], V = v.metric(*key, V)
    v.nonlinear(V)
    assert 1 <= workers <= 8
    if workers == 1:
        results = list(map(check, keys))
    else:
        with mp.get_context('fork').Pool(workers) as pool:
            results = pool.map(check, keys, chunksize=1)
    assert results == [(key, 28) for key in keys]
    print("2800 modified pencils certified. E_* >= 1.17e-10.", flush=True)

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
