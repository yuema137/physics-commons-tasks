"""Evaluator-owned material instances, normalized without changing relative gaps."""
import hashlib
import json
from fractions import Fraction as F
from exact import Invalid, q

DEFAULT_INSTANCE = {
    "id": "epoxy-wc",
    "materials": [
        {"name": "Epoxy", "density_kg_m3": 1180, "young_GPa": "4.3438", "poisson": "0.3679"},
        {"name": "Tungsten carbide", "density_kg_m3": 13800, "young_GPa": "387.5559", "poisson": "0.3459"}
    ]
}


def parse_instance(data):
    """Return normalized (lambda, mu, rho) and an exact, reproducible receipt.

    The instance is supplied separately by the evaluator, never taken from
    a design's geometry or certificate. Labels do not affect the fingerprint.
    """
    if type(data) is not dict or set(data)-{"id", "materials"}:
        raise Invalid("instance must contain materials and an optional id")
    rows = data.get("materials")
    if type(rows) is not list or len(rows) != 2:
        raise Invalid("instance requires exactly two material parameter sets")
    physical = []
    elastic = []
    for row in rows:
        if type(row) is not dict or set(row)-{"name", "density_kg_m3", "young_GPa", "poisson"}:
            raise Invalid("unknown material parameter; use density_kg_m3, young_GPa and poisson")
        rho, e, nu = q(row["density_kg_m3"]), q(row["young_GPa"]), q(row["poisson"])
        if rho <= 0 or e <= 0 or not -1 < nu < F(1, 2):
            raise Invalid("materials require density>0, Young modulus>0 and -1<Poisson ratio<1/2")
        mu = e/(2*(1+nu))
        lam = e*nu/((1+nu)*(1-2*nu))
        elastic.append((lam, mu, rho))
        physical.append({"density_kg_m3": str(rho), "young_GPa": str(e), "poisson": str(nu)})
    mu0, rho0 = elastic[0][1:]
    mats = tuple((lam/mu0, mu/mu0, rho/rho0) for lam, mu, rho in elastic)
    canonical = json.dumps(physical, sort_keys=True, separators=(",", ":"))
    receipt = {"sha256": hashlib.sha256(canonical.encode()).hexdigest(),
               "materials": physical,
               "normalization": "material-A shear modulus and density equal one"}
    return mats, receipt
