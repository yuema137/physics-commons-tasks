"""Exact P1 integrals for the continuous, complex Bloch elasticity forms."""
from fractions import Fraction as F
from itertools import product
from exact import C, I, Invalid, q, dot, pi_bounds, ceil_q, ceil_sqrt, exp_i
from geometry import transpose, mv


from materials import DEFAULT_INSTANCE, parse_instance


def physical_materials():
    # Compatibility default for the published classical reference geometry.
    return list(parse_instance(DEFAULT_INSTANCE)[0])


MATERIALS = tuple(physical_materials())


def bulk(material):
    return material[0]+F(2,3)*material[1]


def materials_at(t, materials=MATERIALS):
    if not 0 <= t <= 1:
        raise Invalid("homotopy parameter must lie in [0,1]")
    base = materials[0]
    return [tuple((1-t)*x+t*y for x, y in zip(base, mat)) for mat in materials]


def transport_factor(old_t, new_t, materials=MATERIALS):
    old, new = materials_at(old_t, materials), materials_at(new_t, materials)
    # Bulk and shear are positive even when an auxetic phase has lambda<0.
    aratio = min(min(bulk(new[i])/bulk(old[i]), new[i][1]/old[i][1]) for i in range(2))
    mratio = max(new[i][2]/old[i][2] for i in range(2))
    return aratio/mratio


def tensor(v):
    # Voigt storage has physical shear stresses, not engineering shear strains.
    xx, yy, zz, xy, xz, yz = v
    return [xx, xy, xz, xy, yy, yz, xz, yz, zz]


def strain(nodes, gradients, k):
    grad = [[sum((nodes[a][i]*gradients[a][j] for a in range(4)), C())
             for j in range(3)] for i in range(3)]
    result = []
    for u in nodes:
        result.append([(grad[i][j]+grad[j][i]+I*(u[i]*k[j]+u[j]*k[i]))/2
                       for i in range(3) for j in range(3)])
    return result


def divergence(nodes, gradients, k):
    constant = [sum((nodes[a][3*i+j]*gradients[a][j]
                     for a in range(4) for j in range(3)), C()) for i in range(3)]
    return [[constant[i]+I*sum((row[3*i+j]*k[j] for j in range(3)), C())
             for i in range(3)] for row in nodes]


def trace(row):
    return row[0]+row[4]+row[8]


def linear_inner(a, b, volume, bilinear=dot):
    sa = [sum((row[j] for row in a), C()) for j in range(len(a[0]))]
    sb = [sum((row[j] for row in b), C()) for j in range(len(b[0]))]
    return volume/F(20)*(bilinear(sa, sb)+sum((bilinear(a[i], b[i]) for i in range(4)), C()))


def gram(mesh, k, t, primals, stresses, gamma, budget, basis="periodic-affine", phase_digits=24, materials=MATERIALS):
    """Return a, m, complementary Gram; the last is optional."""
    n = len(primals)
    if stresses is not None and len(stresses) != n:
        raise Invalid("one stress field is required per primal field")
    if basis not in ("periodic-affine", "phase-fitted"):
        raise Invalid("unknown trial basis")
    if stresses is None and not any(k) and all(not z.im and not z.err for field in primals for row in field for z in row):
        return real_zero_gram(mesh,t,primals,budget,materials)
    out = [[[C() for _ in range(n)] for _ in range(n)] for _ in range(3)]
    mats = materials_at(t, materials)
    derivative_k = k
    if basis == "phase-fitted":
        phases = [exp_i(sum((x*y for x, y in zip(k, vertex)), F(0)), budget, phase_digits)
                  for vertex in mesh.physical]
        primals = [[[phase*z for z in row] for phase, row in zip(phases, field)] for field in primals]
        if stresses is not None:
            stresses = [[[phase*z for z in row] for phase, row in zip(phases, field)] for field in stresses]
        derivative_k = [F(0)]*3
    for ids, mat, volume, gradients in mesh.tets:
        budget.tick(max(1, n*n*16))
        lam, mu, density = mats[mat]
        us = [[field[i] for i in ids] for field in primals]
        es = [strain(u, gradients, derivative_k) for u in us]
        if stresses is not None:
            ss = [[tensor(field[i]) for i in ids] for field in stresses]
            ds = [divergence(s, gradients, derivative_k) for s in ss]
            rs = [[[density*us[i][a][j]+ds[i][a][j] for j in range(3)]
                   for a in range(4)] for i in range(n)]
        def stiffness(x, y):
            return lam*trace(x).conj()*trace(y)+2*mu*dot(x, y)
        def compliance(x, y):
            return dot(x, y)/(2*mu)-lam*trace(x).conj()*trace(y)/(2*mu*(3*lam+2*mu))
        for i in range(n):
            for j in range(i+1):
                a = linear_inner(es[i], es[j], volume, stiffness)
                m = density*linear_inner(us[i], us[j], volume)
                h = C()
                if stresses is not None:
                    h = (linear_inner(ss[i], ss[j], volume, compliance)
                         + linear_inner(rs[i], rs[j], volume)/(gamma*density))
                for target, z in zip(out, (a, m, h)):
                    target[i][j] += z
                    target[j][i] = target[i][j].conj()
    return out


def real_zero_gram(mesh,t,primals,budget,materials=MATERIALS):
    """Same exact integrals, avoiding duplicate constant strains at k=0."""
    n=len(primals)
    aa=[[F(0) for _ in range(n)] for _ in range(n)]
    mm=[[F(0) for _ in range(n)] for _ in range(n)]
    fields=[[[z.re for z in row] for row in field] for field in primals]
    mats=materials_at(t,materials)
    for ids,mat,volume,gradients in mesh.tets:
        budget.tick(max(1,n*n))
        lam,mu,density=mats[mat]
        us=[[field[i] for i in ids] for field in fields]
        es=[];traces=[];sums=[]
        for nodes in us:
            g=[[sum((nodes[a][i]*gradients[a][j] for a in range(4)),F(0))
                for j in range(3)] for i in range(3)]
            e=[g[0][0],g[1][1],g[2][2],(g[0][1]+g[1][0])/2,
               (g[0][2]+g[2][0])/2,(g[1][2]+g[2][1])/2]
            es.append(e);traces.append(sum(e[:3],F(0)))
            sums.append([sum((row[d] for row in nodes),F(0)) for d in range(3)])
        for i in range(n):
            for j in range(i+1):
                strain_dot=sum((es[i][d]*es[j][d]*(1 if d<3 else 2) for d in range(6)),F(0))
                aa[i][j]+=volume*(lam*traces[i]*traces[j]+2*mu*strain_dot)
                mass_dot=sum((sums[i][d]*sums[j][d] for d in range(3)),F(0))
                mass_dot+=sum((us[i][a][d]*us[j][a][d] for a in range(4) for d in range(3)),F(0))
                mm[i][j]+=volume*density/F(20)*mass_dot
                aa[j][i]=aa[i][j];mm[j][i]=mm[i][j]
    return ([[C(v) for v in row] for row in aa],[[C(v) for v in row] for row in mm],
            [[C() for _ in range(n)] for _ in range(n)])


def comparison_count(mesh, k, t, threshold, budget, materials=MATERIALS):
    """Upper bound on the number of continuum eigenvalues STRICTLY below threshold.

    Compare with constant bulk_min, mu_min, rho_max on the same torus.
    Fourier branches: two transverse and one longitudinal per integer vector.
    Every possible branch below threshold is counted, including interval ties.
    """
    if threshold <= 0:
        raise Invalid("positive comparison threshold required")
    mats = [materials_at(t, materials)[i] for i in range(2) if mesh.fractions[i] > 0]
    mu = min(v[1] for v in mats)
    lam = min(bulk(v) for v in mats)-F(2,3)*mu
    density = max(v[2] for v in mats)
    speed2 = mu/density
    radius = ceil_sqrt(threshold/speed2)+sum((abs(x) for x in k), F(0))
    # 2*pi > 6; n_i = a_i dot (xi-k)/(2*pi).
    limits = [ceil_q(sum((abs(mesh.A[i][j]) for i in range(3)), F(0))*radius/6)
              for j in range(3)]
    pi_lo, pi_hi = pi_bounds()
    reciprocal = transpose(mesh.inv)
    count = 0
    for ns in product(*(range(-v, v+1) for v in limits)):
        budget.tick()
        rs = mv(reciprocal, ns)
        lower_norm2 = F(0)
        for x, center in zip(rs, k):
            lo, hi = sorted((2*pi_lo*x+center, 2*pi_hi*x+center))
            lower_norm2 += 0 if lo <= 0 <= hi else min(lo*lo, hi*hi)
        if lower_norm2*mu/density < threshold:
            count += 2
        if lower_norm2*(lam+2*mu)/density < threshold:
            count += 1
    return count


def root_box(mesh):
    """Rational axis box containing a whole reciprocal fundamental cell."""
    _, pi_hi = pi_bounds()
    reciprocal = transpose(mesh.inv)
    half = [pi_hi*sum((abs(z) for z in row), F(0)) for row in reciprocal]
    return [[-x, x] for x in half]


def lipschitz_speed2(materials=MATERIALS):
    return max((lam+2*mu)/density for lam, mu, density in materials)
