"""Grid definitions (plain floats; every script imports the same numbers)."""


def edges(h1, r1, growth, R, hmax=1.0):
    e = [0.0]
    n1 = int(round(r1/h1))
    for i in range(1, n1+1):
        e.append(i*h1)
    h = h1
    while e[-1] < R - 1e-9:
        h = min(h*growth, hmax)
        e.append(min(e[-1] + h, R))
        if R - e[-1] < 0.5*h:
            e[-1] = R
    return e


def make(h1, r1, growth, R, M1, M2, phimin=1e-3, taufac=1.0, hmax=1.0, chunk=64):
    rho = edges(h1, r1, growth, R, hmax)
    z = [-x for x in rho[:0:-1]] + rho
    return dict(rho=rho, z=z, M1=M1, M2=M2, phimin=phimin, taufac=taufac, chunk=chunk, R=R)


def pw(steps):
    """piecewise uniform edges: steps = [(h, upto), ...]"""
    e = [0.0]
    for h, upto in steps:
        n = int(round((upto - e[-1])/h))
        base = e[-1]
        for i in range(1, n+1):
            e.append(round(base + i*h, 10))
    return e


def make_pw(steps, M1, M2, phimin=1e-3, taufac=1.0, chunk=64, zsteps=None):
    rho = pw(steps)
    zp = pw(zsteps) if zsteps else rho
    z = [-x for x in zp[:0:-1]] + zp
    return dict(rho=rho, z=z, M1=M1, M2=M2, phimin=phimin, taufac=taufac, chunk=chunk, R=rho[-1])


GRIDS = {
    't0': make(0.4, 2.0, 1.3, 8.0, 12, 6),            # tiny, for tests
    'c1': make(0.2, 3.0, 1.2, 12.0, 24, 8),
    'c2': make(0.1, 3.0, 1.2, 12.0, 32, 12),
    'd1': make_pw([(0.1, 4.0), (0.2, 7.0), (0.25, 10.0)], 32, 12),
    'e1': make_pw([(0.05, 3.5), (0.1, 5.0), (0.2, 7.0), (0.25, 10.0)], 48, 12, phimin=2e-3, chunk=32,
                  zsteps=[(0.05, 1.0), (0.1, 3.0), (0.2, 7.0), (0.25, 10.0)]),
}
if __name__ == '__main__':
    for k, g in GRIDS.items():
        nr = len(g['rho'])-1; nz = len(g['z'])-1
        print(k, 'rho cells', nr, 'z cells', nz, 'y-cells', nr*nz, 'x-boxes', nr*nz//2, 'phi cells', g['M1']+g['M2'],
              'evals %.2e' % (nr*nz*nr*nz/2*(g['M1']+g['M2'])))
