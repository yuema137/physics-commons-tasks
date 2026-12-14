"""Exact enclosures over a real four-parameter isotropic material domain."""
from fractions import Fraction as F
from exact import Invalid,q

COORDINATES=('density_ratio','young_ratio','poisson_A','poisson_B')


def parse_domain(data):
    if type(data) is not dict or set(data)!={'coordinates','bounds'} or data['coordinates']!=list(COORDINATES):
        raise Invalid('domain must specify the four ordered material coordinates and bounds')
    raw=data['bounds']
    if type(raw) is not list or len(raw)!=4:
        raise Invalid('domain needs four closed parameter intervals')
    bounds=[]
    for i,row in enumerate(raw):
        if type(row) is not list or len(row)!=2:raise Invalid('each parameter interval needs two endpoints')
        lo,hi=map(q,row)
        if lo>hi:raise Invalid('domain interval endpoints are reversed')
        if i<2 and lo<=0:raise Invalid('material ratios must be positive throughout the domain')
        if i>=2 and not -1<lo<=hi<F(1,2):raise Invalid('Poisson domain must lie strictly inside (-1,1/2)')
        bounds.append([lo,hi])
    return bounds


def material_bounds(box):
    """For all REAL inputs in box, return (K,mu,rho) ranges after A normalization.

    E_A and rho_A may be chosen as units. Every factor below is positive;
    nu -> (1+nu)/(1-2nu) is increasing on the admissible interval.
    """
    (r0,r1),(e0,e1),(a0,a1),(b0,b1)=box
    return (
        ((2*(1+a0)/(3*(1-2*a0)),2*(1+a1)/(3*(1-2*a1))), (F(1),F(1)),(F(1),F(1))),
        ((2*e0*(1+a0)/(3*(1-2*b0)),2*e1*(1+a1)/(3*(1-2*b1))),
         (e0*(1+a0)/(1+b1),e1*(1+a1)/(1+b0)),(r0,r1))
    )


def frequency_factors(box,reference_materials):
    """Return L,U with L*lambda_ref <= lambda_target <= U*lambda_ref.

    Indices are ordered with multiplicity. Inequalities hold simultaneously
    for every k on the SAME geometry and every parameter point in box.
    """
    ranges=material_bounds(box)
    alpha=[];beta=[];mass_lower=[];mass_upper=[]
    for (lam,mu,rho),target in zip(reference_materials,ranges):
        bulk=lam+F(2,3)*mu
        for (lo,hi),ref in zip(target[:2],(bulk,mu)):
            alpha.append(lo/ref);beta.append(hi/ref)
        mass_lower.append(target[2][0]/rho);mass_upper.append(target[2][1]/rho)
    return min(alpha)/max(mass_upper),max(beta)/min(mass_lower)


def point_instance(values):
    r,e,a,b=values
    return {'materials':[
        {'density_kg_m3':1,'young_GPa':1,'poisson':str(a)},
        {'density_kg_m3':str(r),'young_GPa':str(e),'poisson':str(b)}]}
