"""Writes an l1_core in Verilog for an integer network of example/net.py.

  python -I hardware/gen_core.py MODEL.json OUT_DIR        writes OUT_DIR/l1_core.v

Latency 10 edges (9 register stages), one event every 3 clocks or slower. No DSP, no memory.
Two things keep the logic small. (1) The two hidden layers take their 8-bit inputs as two halves of 4 bits in two clocks, low half first, through
the same adders. With y = A_low + 16 A_high the result (y + b) >> s equals (((A_low + b) >> 4) + A_high) >> (s - 4) exactly, for s >= 4.
(2) Multiplications by constants are sums of shifted inputs (canonical signed digits), and sums of two terms that occur in several units are
computed once.

  edge 1      features, low half        edge 5, 6   layer 2, first adders for the two halves
  edge 2, 3   layer 1, first adders     edge 6, 7   layer 2, sum and accumulation
  edge 3, 4   layer 1, accumulation     edge 8, 9   layer 3;  edge 10 is the output register of l1_top
"""
import heapq
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from l1data import COLS

STAGES = 9
MIN_II = 3


def csd(v):
    """Signed digits of v >= 0: list of (sign, shift), no two neighbours."""
    out, k = [], 0
    while v:
        if v & 1:
            d = 2 - (v & 3)
            out.append((d, k))
            v -= d
        v >>= 1
        k += 1
    return out


def bits(lo, hi):
    """Width of a signed number that holds lo..hi."""
    n = 1
    while not (-(1 << n - 1) <= lo and hi < 1 << n - 1):
        n += 1
    return n


class Core:
    def __init__(self):
        self.decl, self.seq, self.n = [], [], 0

    def wire(self, width, expr, signed=True):
        self.n += 1
        self.decl.append("    wire %s[%d:0] w%d = %s;" % ("signed " if signed else "", width - 1, self.n, expr))
        return "w%d" % self.n

    def reg(self, width, stmt, signed=True):
        """stmt: statement with %s for the name of the register."""
        self.n += 1
        self.decl.append("    reg %s[%d:0] r%d;" % ("signed " if signed else "", width - 1, self.n))
        self.seq.append("        " + stmt.replace("%s", "r%d" % self.n))
        return "r%d" % self.n


class Sums:
    """Adder graph for all rows of W. Node: value = node u + sign * (node v << shift). Depth of any row at most `cap` adders."""

    def __init__(self, ranges, W, cap):
        self.nodes = [(None, lo, hi, 0) for lo, hi in ranges]      # (definition, lowest, highest, depth)
        self.rows = []
        for row in W:
            self.rows.append({(i, k): (g if v > 0 else -g) for i, v in enumerate(row) for g, k in csd(abs(v))})
        self.cap = cap
        self.index = {}
        self.share()
        self.out = [self.finish(r) for r in self.rows]

    @staticmethod
    def pattern(a, sa, b, sb):
        """Pattern of the terms a = (node, shift), b: lower shift first. Also returns shift and sign of the pair."""
        if (a[1], a[0]) > (b[1], b[0]):
            a, sa, b, sb = b, sb, a, sa
        return (a[0], b[0], b[1] - a[1], sa * sb), a[1], sa

    def node(self, p):
        if p not in self.index:
            u, v, k, g = p
            (_, l1, h1, d1), (_, l2, h2, d2) = self.nodes[u], self.nodes[v]
            l2, h2 = sorted((g * (l2 << k), g * (h2 << k)))
            self.nodes.append((p, l1 + l2, h1 + h2, max(d1, d2) + 1))
            self.index[p] = len(self.nodes) - 1
        return self.index[p]

    def load(self, row):
        return sum(1 << self.nodes[i][3] for i, _ in row)          # a row can be summed within cap levels if this is at most 2^cap

    def share(self):
        count, heap = {}, []

        def change(row, t, step):
            for q, s in row.items():
                if q != t:
                    p = self.pattern(t, row[t], q, s)[0]
                    count[p] = count.get(p, 0) + step
                    if step > 0 and count[p] > 1:
                        heapq.heappush(heap, (-self.gain(p, count[p]), p))
        for r in self.rows:
            done = {}
            for t, s in list(r.items()):
                done[t] = s
                change(done, t, 1)
        while heap:
            g, p = heapq.heappop(heap)
            n = count.get(p, 0)
            if n < 2:
                continue
            if -g != self.gain(p, n):
                heapq.heappush(heap, (-self.gain(p, n), p))
                continue
            u, v, k, sg = p
            deep = 2 << max(self.nodes[u][3], self.nodes[v][3])
            extra = deep - (1 << self.nodes[u][3]) - (1 << self.nodes[v][3])
            hits = []
            for r in self.rows:
                room = (1 << self.cap) - self.load(r)
                used = set()
                for (i, a), s in list(r.items()):
                    b = (v, a + k)
                    if i == u and b in r and b != (i, a) and (i, a) not in used and b not in used and r[b] == s * sg and room >= extra:
                        used |= {(i, a), b}
                        room -= extra
                        hits.append((r, (i, a), b, s))
            count[p] = 0
            if len(hits) < 2:
                continue
            w = self.node(p)
            for r, a, b, s in hits:
                if (w, a[1]) in r:
                    continue
                for t in (a, b):
                    change(r, t, -1)
                    del r[t]
                r[(w, a[1])] = s
                change(r, (w, a[1]), 1)
            count[p] = 0

    def gain(self, p, n):
        """Adder bits saved by computing the pair once."""
        u, v, k, g = p
        (_, l1, h1, _), (_, l2, h2, _) = self.nodes[u], self.nodes[v]
        return (n - 1) * max(bits(l1, h1) - k, bits(l2, h2)) + n

    def finish(self, r):
        """Adds the terms of one row, least deep first; returns (node, shift, sign) or None."""
        t = [(self.nodes[i][3], k, i, s) for (i, k), s in r.items()]
        heapq.heapify(t)
        while len(t) > 1:
            _, k1, i1, s1 = heapq.heappop(t)
            _, k2, i2, s2 = heapq.heappop(t)
            p, k, s = self.pattern((i1, k1), s1, (i2, k2), s2)
            w = self.node(p)
            heapq.heappush(t, (self.nodes[w][3], k, w, s))
        return (t[0][2], t[0][1], t[0][3]) if t else None

    def verilog(self, c, x, cut):
        """x: names of the inputs. Nodes of depth <= cut that are used deeper pass a register. Returns name of each row output."""
        used, todo = set(), [o[0] for o in self.out if o]
        while todo:
            i = todo.pop()
            if i not in used:
                used.add(i)
                if self.nodes[i][0]:
                    todo += self.nodes[i][0][:2]
        self.adders = sum(self.nodes[i][0] is not None for i in used)
        plain, late = {}, {}

        def get(i, after):
            """Name of node i before (after=False) or behind the register."""
            if not after:
                return plain[i]
            if i not in late:
                late[i] = c.reg(bits(*self.nodes[i][1:3]), "%s <= " + plain[i] + ";")
            return late[i]
        for i in sorted(used):
            p, lo, hi, d = self.nodes[i]
            if p is None:
                plain[i] = x[i]
                continue
            u, v, k, g = p
            a, b, w = get(u, d > cut), get(v, d > cut), bits(lo, hi)
            wu = bits(*self.nodes[u][1:3])
            if k and wu > k:                                       # the lowest k bits of u pass unchanged
                hb = c.wire(w - k, "$signed(%s[%d:%d]) %s %s" % (a, wu - 1, k, "+-"[g < 0], b))
                name = c.wire(w, "{%s, %s[%d:0]}" % (hb, a, k - 1))
            elif k:
                hb = c.wire(w, "$signed({%s, %d'b0})" % (b, k))
                name = c.wire(w, "%s %s %s" % (a, "+-"[g < 0], hb))
            else:
                name = c.wire(w, "%s %s %s" % (a, "+-"[g < 0], b))
            (late if d > cut else plain)[i] = name
        return [None if o is None else get(o[0], True) for o in self.out]


def clip(c, name, w, sh, tb):
    """clip(name >> sh, 0, 2^tb - 1) of a signed number of w bits."""
    if w - sh <= 1:
        return c.wire(tb, "%d'd0" % tb, False)
    q = w - sh
    body = "%s[%d:%d]" % (name, min(w - 1, sh + tb) - 1, sh)
    if q - 1 > tb:
        return c.wire(tb, "%s[%d] ? %d'd0 : (|%s[%d:%d]) ? {%d{1'b1}} : %s" % (name, w - 1, tb, name, w - 2, sh + tb, tb, body), False)
    return c.wire(tb, "%s[%d] ? %d'd0 : %s" % (name, w - 1, tb, body), False)


def halves(c, x, ranges, W, b, s, cap, cut, first, need):
    """Hidden layer. x: names of the 4-bit halves. first: index of `valid` that is 1 while the low half is accumulated. Returns 8-bit names."""
    if s < 4:
        raise SystemExit("a shift below 4 needs another design")
    g = Sums(ranges, [r if n else [0] * len(r) for r, n in zip(W, need)], cap)
    out = []
    for n, o, bias, used in zip(g.verilog(c, x, cut), g.out, b, need):
        if not used:
            out.append("8'd0")
            continue
        if o is None:
            out.append("8'd%d" % min(max(bias >> s, 0), 255))
            continue
        _, lo, hi, _ = g.nodes[o[0]]
        lo, hi = sorted((o[2] * (lo << o[1]), o[2] * (hi << o[1])))
        l0, h0 = lo + bias, hi + bias
        l1, h1 = (l0 >> 4) + lo, (h0 >> 4) + hi
        w = bits(min(l0, l1), max(h0, h1))
        t = "$signed({%s, %d'b0})" % (n, o[1]) if o[1] else n
        c.n += 1
        a = "a%d" % c.n
        c.decl.append("    reg signed [%d:0] %s;" % (w - 1, a))
        c.decl.append("    wire signed [%d:0] p%s = valid[%d] ? %s%d'sd%d : (%s >>> 4);" % (w - 1, a, first, "-" if bias < 0 else "", w + 1, abs(bias), a))
        c.seq.append("        if (valid[%d] | valid[%d]) %s <= p%s %s %s;" % (first, first + 1, a, a, "+-"[o[2] < 0], t))
        out.append(clip(c, a, w, s - 4, 8))
    return out, g


def features(c):
    """The 46 inputs of SCORING.md section 8 as 8-bit words: list of (expression, signed)."""
    pos, lo = {}, 0
    for name, b, _ in COLS:
        pos[name] = (lo, b)
        lo += b
    f = lambda name, s=0: "x[%d:%d]" % (pos[name][0] + pos[name][1] - 1, pos[name][0] + s)

    def sat(name, s):
        b, l = pos[name][1], pos[name][0]
        if b - s > 8:
            return c.wire(8, "(|x[%d:%d]) ? 8'd255 : x[%d:%d]" % (l + b - 1, l + s + 8, l + s + 7, l + s), False), False
        return c.wire(8, f(name, s), False), False

    def absdiff(a, b, signed):
        n = pos[a][1]
        e = ["$signed(%s)" % f(q) if signed else "$signed({1'b0, %s})" % f(q) for q in (a, b)]
        d = c.wire(n + 1, "%s - %s" % tuple(e))
        return c.wire(n, "%s[%d] ? -%s : %s" % (d, n, d, d), False), n

    def dphi(a, b, turn, on, s):
        d, n = absdiff(a, b, False)                                # codes above one turn cannot occur; the formula of net.py is kept for them
        t = c.wire(n + 2, "$signed({2'b00, %s}) - %d'sd%d" % (d, n + 2, turn))
        u = c.wire(n + 1, "%s[%d] ? -%s : %s" % (t, n + 1, t, t), False)
        v = c.wire(n + 1, "(%s < {1'b0, %s}) ? %s : {1'b0, %s}" % (u, d, u, d), False)
        return c.wire(8, "(|%s) ? %s[%d:%d] : 8'd0" % (f(on), v, s + 7, s), False), False
    J, E, T, U = "jets[%d].jetI", "egammas[%d].egI", "taus[%d].tauI", "muons[%d].muon"
    out = []
    for o, n, s in ((J, 6, 2), (E, 3, 1), (T, 4, 1)):
        for i in range(n):
            out += [sat(o % i + "Et", s), (c.wire(8, f(o % i + "Eta"), False), True)]
    for i in range(3):
        out += [sat(U % i + "IEt", 0), (c.wire(8, f(U % i + "IEtaAtVtx", 1), False), True), (c.wire(8, "{1'b0, %s, 3'b000}" % f(U % i + "Qual"), False), False)]
    out += [sat("HT.Et", 3), sat("MHT.Et", 2), sat("MET.Et", 2)]
    out += [dphi(J % i + "Phi", J % 0 + "Phi", 144, J % i + "Et", 0) for i in (1, 2, 3)]
    out += [dphi(U % i + "IPhiAtVtx", U % 0 + "IPhiAtVtx", 576, U % i + "IEt", 1) for i in (1, 2)]
    out += [dphi(T % 1 + "Phi", T % 0 + "Phi", 144, T % 1 + "Et", 0)]
    return out + [(absdiff(o % 0 + "Eta", o % 1 + "Eta", True)[0], False) for o in (J, T)]


def build(m):
    c = Core()
    used3 = [v != 0 for v in m["W3"][0]]
    used2 = [any(r[j] and u for r, u in zip(m["W2"], used3)) for j in range(len(m["W1"]))]
    x, rng = [], []
    for e, signed in features(c):                                  # edge 1: low half; edge 2: high half, with its sign if it has one
        hi = c.reg(4, "%s <= " + e + "[7:4];", False)
        x.append(c.reg(5, "%s <= in_valid ? {1'b0, " + e + "[3:0]} : {" + (hi + "[3]" if signed else "1'b0") + ", " + hi + "};"))
        rng.append((-8 if signed else 0, 15))
    h1, g1 = halves(c, x, rng, m["W1"], m["b1"], m["s1"], CAP[0], CUT[0], 1, used2)
    y = [c.wire(5, "{1'b0, valid[4] ? %s[7:4] : %s[3:0]}" % (n, n)) if "'" not in n else c.wire(5, "valid[4] ? 5'd%d : 5'd%d" % divmod(int(n[3:]), 16)) for n in h1]
    h2, g2 = halves(c, y, [(0, 15)] * len(y), m["W2"], m["b2"], m["s2"], CAP[1], CUT[1], 4, used3)
    z = [c.wire(9, "{1'b0, %s}" % n) for n in h2]
    g3 = Sums([(0, 255)] * len(z), m["W3"], CAP[2])
    n, o, b = g3.verilog(c, z, CUT[2])[0], g3.out[0], m["b3"][0]
    lo, hi = sorted((o[2] * (g3.nodes[o[0]][1] << o[1]), o[2] * (g3.nodes[o[0]][2] << o[1])))
    w = bits(min(lo + b, lo, b), max(hi + b, hi, b))
    t = c.wire(w, "%s%d'sd%d %s %s" % ("-" if b < 0 else "", w, abs(b), "+-"[o[2] < 0], "$signed({%s, %d'b0})" % (n, o[1]) if o[1] else n))
    y = c.reg(16, "%s <= " + clip(c, t, w, m["s3"], 16) + ";", False)
    for k, g in enumerate((g1, g2, g3)):
        print("layer %d: %d adders for %d signed digits" % (k + 1, g.adders, sum(len(csd(abs(v))) for r in m["W%d" % (k + 1)] for v in r)))
    return c, y


CAP = (8, 8, 6)          # adders in series for the sums of each layer
CUT = (4, 4, 3)          # of these, in front of the register


def write(model, out):
    with open(model) as h:
        m = json.load(h)
    c, y = build(m)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "l1_core.v"), "w") as h:
        h.write("// Written by hardware/gen_core.py from %s. %d register stages, latency %d edges, one event every %d clocks or slower.\n"
                % (os.path.basename(model), STAGES, STAGES + 1, MIN_II))
        h.write("`timescale 1ns / 1ps\nmodule l1_core (\n    input  wire          clk,\n    input  wire          in_valid,\n    input  wire [1283:0] x,\n"
                "    output wire          out_valid,\n    output wire [15:0]   score\n);\n")
        h.write("    reg [%d:0] valid = 0;\n    assign out_valid = valid[%d];\n    assign score = %s;\n" % (STAGES - 1, STAGES - 1, y))
        h.write("\n".join(c.decl) + "\n    always @(posedge clk) begin\n        valid <= {valid[%d:0], in_valid};\n" % (STAGES - 2))
        h.write("\n".join(c.seq) + "\n    end\nendmodule\n")
    print("written", os.path.join(out, "l1_core.v"))


if __name__ == "__main__":
    write(*sys.argv[1:3])
