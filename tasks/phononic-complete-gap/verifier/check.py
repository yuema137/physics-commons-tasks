#!/usr/bin/env python3
"""Certified checker for a continuous 3-D complete elastic band gap.

Point/cover and cell-bracket certificates target the same continuous model.
See docs/verification.md and docs/cell-bracket.md for the mathematical reductions.
"""
import argparse
import json
from pathlib import Path
from fractions import Fraction as F
from exact import C, Invalid, Unresolved, Budget, q, positive_definite
from geometry import Mesh
from elasticity import (gram, comparison_count, transport_factor,
                        root_box, lipschitz_speed2, MATERIALS)
from materials import DEFAULT_INSTANCE, parse_instance
from safe_io import read_json, environment_receipt, object_hash


def integer(x, minimum=0):
    if type(x) is not int or x < minimum:
        raise Invalid("invalid nonnegative integer")
    return x


def negative(matrix, budget):
    return positive_definite([[-z for z in row] for row in matrix], budget)


def lower_bound(mesh, k, data, j, budget, basis="periodic-affine", phase_digits=24, materials=MATERIALS):
    results = []
    for node in data.get("nodes", []):
        budget.tick()
        t = q(node["t"])
        target = q(node["cutoff"])
        count = integer(node["count"])
        anchor = node["anchor"]
        threshold = q(anchor["threshold"])
        if target <= 0 or threshold <= 0:
            raise Invalid("spectral cutoffs must be positive")
        if anchor["kind"] == "comparison":
            previous_count = comparison_count(mesh, k, t, threshold, budget, materials)
        elif anchor["kind"] == "previous":
            index = integer(anchor["index"])
            if index >= len(results):
                raise Invalid("anchor must reference an earlier node")
            old_t, old_cutoff, previous_count = results[index]
            if threshold > old_cutoff*transport_factor(old_t, t, materials):
                raise Invalid("homotopy anchor exceeds its proven transported bound")
        else:
            raise Invalid("unknown spectral anchor")
        if count > previous_count:
            raise Invalid("spectral count may only decrease within a node")
        r = previous_count-count
        raw = node.get("fields", [])
        if type(raw) is not list or len(raw) != r:
            raise Invalid("wrong number of complementary trial fields")
        if r == 0:
            if target > threshold:
                raise Invalid("unimproved cutoff exceeds its anchor")
        else:
            if target >= threshold:
                raise Invalid("improved cutoff must be below its anchor")
            gamma = q(node["gamma"])
            if gamma <= 0:
                raise Invalid("positive coercivity shift required")
            us = [mesh.field(v["u"], 3) for v in raw]
            ss = [mesh.field(v["stress"], 6) for v in raw]
            aa, mm, hh = gram(mesh, k, t, us, ss, gamma, budget, basis, phase_digits, materials)
            rho = threshold+gamma
            tau = -(target+gamma)/(threshold-target)
            matrix = []
            for i in range(r):
                row = []
                for h in range(r):
                    m = aa[i][h]+(gamma-rho)*mm[i][h]
                    n = aa[i][h]+(gamma-2*rho)*mm[i][h]+rho*rho*hh[i][h]
                    row.append(m-tau*n)
                matrix.append(row)
            if not negative(matrix, budget):
                raise Invalid("complementary spectral-count inequality is not strict")
        results.append((t, target, count))
    if not results:
        raise Invalid("missing lower-bound certificate")
    t, cutoff, count = results[-1]
    omega = q(data["omega"])
    if t != 1 or count != j or omega <= 0 or omega*omega > cutoff:
        raise Invalid("final lower-bound node does not certify the requested band")
    return omega


def point(mesh, data, j, budget, materials=MATERIALS):
    k = [q(z) for z in data["k"]]
    if len(k) != 3:
        raise Invalid("wave vector must have three components")
    upper = data["upper"]
    u = q(upper["omega"])
    if u <= 0 or len(upper["fields"]) != j:
        raise Invalid("wrong upper-bound trial dimension")
    fields = [mesh.field(v, 3) for v in upper["fields"]]
    basis = data.get("basis", "periodic-affine")
    phase_digits = integer(data.get("phase_digits", 24), 1)
    aa, mm, _ = gram(mesh, k, F(1), fields, None, None, budget, basis, phase_digits, materials)
    if not negative([[aa[i][h]-u*u*mm[i][h] for h in range(j)] for i in range(j)], budget):
        raise Invalid("Rayleigh upper-bound inequality is not strict")
    l = lower_bound(mesh, k, data["lower"], j, budget, basis, phase_digits, materials)
    if l <= u:
        raise Invalid("pointwise spectral bounds do not leave a gap")
    return k, u, l


def verify(mesh_data, submission, budget, instance=DEFAULT_INSTANCE):
    materials, receipt = parse_instance(instance)
    if "materials" in mesh_data or "materials" in submission:
        raise Invalid("supply material parameters as a separate evaluator-owned instance")
    mesh = Mesh(mesh_data, budget)
    if submission.get("method") == "homogeneous-no-gap":
        if materials[0] != materials[1]:
            raise Invalid("homogeneous no-gap theorem requires identical material parameters")
        # For every omega>0 a real homogeneous transverse plane wave exists.
        # Folding its wave vector into any reciprocal cell preserves that mode.
        return {"valid": True, "relative_gap": "0", "method": "homogeneous-no-gap",
                "claim": "no-positive-complete-gap-for-any-arrangement",
                "material_instance": receipt, "work_units": budget.used}
    j = integer(submission["band_count"], 1)
    a, b = q(submission["omega_lower"]), q(submission["omega_upper"])
    if not 0 < a < b:
        raise Invalid("expected a positive, nonempty frequency interval")
    method=submission.get("method","point-cover")
    if method=="cell-bracket":
        from cr_bounds import interpolation_bound, cr_pencil, verify_inertia
        raw=submission["dirichlet_fields"]
        if type(raw) is not list or len(raw)!=j:
            raise Invalid("wrong Dirichlet trial dimension")
        fields=[mesh.field(field,3) for field in raw]
        for field in fields:
            for vertex,row in zip(mesh.vertices,field):
                if any(x in (0,1) for x in vertex) and any(z!=C() for z in row):
                    raise Invalid("Dirichlet trial field must vanish on the entire cell boundary")
        aa,mm,_=gram(mesh,[F(0)]*3,F(1),fields,None,None,budget,materials=materials)
        if not negative([[aa[i][h]-a*a*mm[i][h] for h in range(j)] for i in range(j)],budget):
            raise Invalid("Dirichlet Rayleigh upper bound is not strict")
        lower=submission["free_cr"]
        shear=q(lower["shear"])
        c2=interpolation_bound(mesh,shear,materials)
        if c2*b*b>=1:
            raise Invalid("mesh interpolation bound is too large for this frequency interval")
        threshold=b*b/(1-c2*b*b)
        n,matrix=cr_pencil(mesh,shear,threshold,budget,materials)
        if n<=j:
            raise Invalid("CR space is too small for this band index")
        inertia=verify_inertia(n,matrix,lower.get("order"),j,budget,lower.get("backend","auto"),q(lower.get("shift","1/100000")))
        return {"valid":True,"relative_gap":str(2*(b-a)/(b+a)),
                "omega_interval":[str(a),str(b)],"band_count":j,
                "material_fractions":[str(z) for z in mesh.fractions],
                "material_instance":receipt,
                "method":"cell-bracket","C_squared_upper":str(c2),
                "cr_threshold":str(threshold),"inertia":inertia,
                "model":"continuous-3d-linear-elasticity-all-bloch-vectors",
                "work_units":budget.used}
    if method!="point-cover":
        raise Invalid("unknown gap certificate method")
    point_data = submission["points"]
    if type(point_data) is not list:
        raise Invalid("points must be a list")
    cache = {}
    leaves = 0
    speed2 = lipschitz_speed2(materials)
    # Explicit stack avoids a recursion limit as a hidden scientific size cap.
    stack = [(submission["cover"], root_box(mesh))]
    while stack:
        node, box = stack.pop()
        budget.tick()
        if "point" in node:
            if set(node) != {"point"}:
                raise Invalid("cover leaf must contain only point")
            index = integer(node["point"])
            if index >= len(point_data):
                raise Invalid("point index outside certificate")
            if index not in cache:
                cache[index] = point(mesh, point_data[index], j, budget, materials)
            k, u, l = cache[index]
            if u >= a or l <= b:
                raise Invalid("point bounds do not have room for full-cell coverage")
            radius2 = sum((max((lo-center)**2, (hi-center)**2)
                           for (lo, hi), center in zip(box, k)), F(0))
            if speed2*radius2 >= min((a-u)**2, (l-b)**2):
                raise Invalid("wave-vector cover margin is insufficient")
            leaves += 1
        else:
            if set(node) != {"axis", "split", "left", "right"}:
                raise Invalid("invalid cover partition node")
            axis = integer(node["axis"])
            if axis > 2:
                raise Invalid("invalid split axis")
            split = q(node["split"])
            lo, hi = box[axis]
            if not lo < split < hi:
                raise Invalid("partition split must be strictly inside its box")
            left, right = [v[:] for v in box], [v[:] for v in box]
            left[axis][1], right[axis][0] = split, split
            stack.append((node["left"], left))
            stack.append((node["right"], right))
    return {"valid": True, "relative_gap": str(2*(b-a)/(b+a)),
            "omega_interval": [str(a), str(b)], "band_count": j,
            "material_fractions": [str(z) for z in mesh.fractions],
            "material_instance": receipt,
            "verified_points": len(cache), "cover_leaves": leaves,
            "model": "continuous-3d-linear-elasticity-all-bloch-vectors",
            "work_units": budget.used}


def no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise Invalid("duplicate JSON key")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("submission_directory", type=Path)
    parser.add_argument("--instance", type=Path, help="evaluator-owned material-pair JSON; default: bundled epoxy/WC")
    parser.add_argument("--seconds", type=float, default=120)
    parser.add_argument("--work", type=int, default=10000000000)
    parser.add_argument("--file-bytes", type=int, default=16777216)
    args = parser.parse_args()
    budget = Budget(args.seconds, args.work)
    try:
        data = [read_json(args.submission_directory/name, args.file_bytes, root=args.submission_directory)
                for name in ("structure.json", "certificate.json")]
        instance = DEFAULT_INSTANCE if args.instance is None else read_json(args.instance, args.file_bytes)
        result = verify(*data, budget, instance=instance)
        result["input_sha256"] = {"structure":object_hash(data[0]), "certificate":object_hash(data[1]), "instance":object_hash(instance)}
        result["verifier_environment"] = environment_receipt()
    except Unresolved as e:
        result = {"valid": None, "status": "inconclusive", "reason": str(e)}
    except (RecursionError, MemoryError) as e:
        result = {"valid": None, "status": "inconclusive", "reason": "interpreter capacity exhausted"}
    except (Invalid, ValueError, KeyError, TypeError, IndexError, OSError) as e:
        result = {"valid": False, "status": "invalid-certificate", "reason": str(e)}
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0 if result.get("valid") is True else (2 if result.get("valid") is None else 1)


if __name__ == "__main__":
    raise SystemExit(main())
