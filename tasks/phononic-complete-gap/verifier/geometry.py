"""Exact oriented tetrahedral material partitions on a periodic cell."""
from collections import defaultdict
from fractions import Fraction as F
from exact import Invalid, q, det3, inverse3


def transpose(a):
    return [list(x) for x in zip(*a)]


def mv(a, v):
    return [sum((x*y for x, y in zip(row, v)), F(0)) for row in a]


def minus(a, b):
    return [x-y for x, y in zip(a, b)]


def orientation(ids):
    return (-1)**sum(ids[i] > ids[j] for i in range(len(ids)) for j in range(i+1, len(ids)))


class Mesh:
    def __init__(self, data, budget):
        lattice = data.get("lattice")
        if type(lattice) is not list or len(lattice) != 3 or any(len(v) != 3 for v in lattice):
            raise Invalid("lattice must contain three 3-vectors")
        self.A = transpose([[q(z) for z in row] for row in lattice])
        self.det = det3(self.A)
        if self.det <= 0:
            raise Invalid("lattice must have positive volume")
        self.inv = inverse3(self.A)
        self.vertices = [[q(z) for z in v] for v in data.get("vertices", [])]
        if not self.vertices or any(len(v) != 3 or any(z < 0 or z > 1 for z in v) for v in self.vertices):
            raise Invalid("vertices must be fractional 3-coordinates in [0,1]")
        if len({tuple(v) for v in self.vertices}) != len(self.vertices):
            raise Invalid("duplicate fractional vertex")
        self.periodic = [tuple(z % 1 for z in v) for v in self.vertices]
        self.physical = [mv(self.A, v) for v in self.vertices]
        facets = defaultdict(list)
        total = F(0)
        self.tets = []
        volume_fraction = [F(0), F(0)]
        for row in data.get("tetrahedra", []):
            budget.tick()
            if type(row) is not list or len(row) != 5:
                raise Invalid("tetrahedron is [v0,v1,v2,v3,material]")
            ids, mat = row[:4], row[4]
            if any(type(x) is not int or x < 0 or x >= len(self.vertices) for x in ids) or len(set(ids)) != 4:
                raise Invalid("invalid tetrahedron indices")
            if type(mat) is not int or mat not in (0, 1):
                raise Invalid("material index must be 0 or 1")
            vf = [self.vertices[i] for i in ids]
            b = transpose([minus(vf[i], vf[0]) for i in (1, 2, 3)])
            d = det3(b)
            if d == 0:
                raise Invalid("degenerate tetrahedron")
            if d < 0:
                ids = [ids[1], ids[0], ids[2], ids[3]]
                vf = [self.vertices[i] for i in ids]
                b = transpose([minus(vf[i], vf[0]) for i in (1, 2, 3)])
                d = -d
            total += d/F(6)
            volume_fraction[mat] += d/F(6)
            for i in range(4):
                face = [ids[j] for j in range(4) if j != i]
                facets[tuple(sorted(face))].append(((-1)**i)*orientation(face))
            x = [self.physical[i] for i in ids]
            bx = transpose([minus(x[i], x[0]) for i in (1, 2, 3)])
            bi = inverse3(bx)
            gradients = [[-sum((bi[j][i] for j in range(3)), F(0)) for i in range(3)]] + bi
            self.tets.append((ids, mat, d*self.det/F(6), gradients))
        if total != 1:
            raise Invalid("tetrahedron volumes do not add up to the unit cell")
        boundary = defaultdict(list)
        for face, signs in facets.items():
            budget.tick()
            if len(signs) == 2 and sum(signs) == 0:
                continue
            if len(signs) != 1:
                raise Invalid("internal faces must occur twice with opposite orientations")
            vs = [self.vertices[i] for i in face]
            sides = [(axis, side) for axis in range(3) for side in (0, 1)
                     if all(v[axis] == side for v in vs)]
            if len(sides) != 1:
                raise Invalid("unpaired face away from the boundary")
            axis, side = sides[0]
            # A fractional-coordinate outward normal fixes the boundary orientation.
            p = minus(vs[1], vs[0]); r = minus(vs[2], vs[0])
            normal = [p[1]*r[2]-p[2]*r[1], p[2]*r[0]-p[0]*r[2], p[0]*r[1]-p[1]*r[0]]
            if signs[0]*normal[axis]*(2*side-1) <= 0:
                raise Invalid("boundary orientation is not outward")
            key = (axis, tuple(sorted(tuple(v[j] for j in range(3) if j != axis) for v in vs)))
            boundary[key].append(side)
        if any(sorted(sides) != [0, 1] for sides in boundary.values()):
            raise Invalid("opposite boundary triangulations must agree periodically")
        self.fractions = volume_fraction

    def field(self, raw, components):
        from exact import cq
        if type(raw) is not list or len(raw) != len(self.vertices):
            raise Invalid("field must give values at every mesh vertex")
        values = []
        seen = {}
        for key, row in zip(self.periodic, raw):
            if type(row) is not list or len(row) != components:
                raise Invalid("wrong field component count")
            v = [cq(z) for z in row]
            if key in seen and seen[key] != v:
                raise Invalid("field values disagree across the periodic seam")
            seen[key] = v
            values.append(v)
        return values
