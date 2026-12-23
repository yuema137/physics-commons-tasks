"""Independent verification of PC-090541 primal & dual certificates.

Written by the Gemini Helium partner agent (not by the solver); copied here with relative paths.
Run from the package root:  python tests/independent_check_partner.py

Strictly uses its OWN CAR Wick normal-ordering & matrix-element code (never calls
v2rdm.eval_terms_*, Block.rows_value, Block.rows_label, form_terms, or normal_order).
Validates its own Wick engine by brute force against Jordan-Wigner operators on Q2
(4-site ring, N_up = N_dn = 2) with a random sector state.

Check A (primal_4x4.json): NO imports from v2rdm at all!
  A1: Rebuild full 32^4 G4 and 32^2 D1 from orbit reps; check consistency & nonzero count.
  A2: Exact contractions (same spin = 7*D1, opp spin = 8*D1, tr D1_s = 8).
  A3: Exact energy (-sum bonds & spins + 4 * sum_x dbl_occ).
  A4: Min/max eigenvalues (float64) of g1, h1, Paa, Pab, Qaa, Qab, G00(512), Gpm,
      T1aaa(560), T1aab(1920), T2a(6016), T2b(1920).
  A5: Full 6032-dim T2' with L: verify 16 null vectors n_k and min eigenvalue.

Check B (dual_4x4.json.gz): Uses ONLY Model/Block.basis, .types, .V(w).
  B1: Evaluate Q(l) = l(H) - sum_{58 blocks} <X_k, B_k(l)> at:
      (i) primal_4x4.json 2-RDM,
      (ii) maximally mixed sector state (8u, 8d),
      (iii) B4 x Z2_spin average of the checkerboard Neel occupation state!
  B2: Smallest eigenvalue of each of the 58 X_k matrices.
"""
import gzip
import itertools
import json
import sys
import time
from collections import defaultdict
from fractions import Fraction
import numpy as np

import os
# Paths made relative for the materials package (the only change to the partner's original script).
SOLVE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CERT_DIR = os.path.join(SOLVE_DIR, "cert")

def log(*args):
    print(f"[{time.time()-T0:6.1f}s]", *args, flush=True)

T0 = time.time()

# =============================================================================
# 1. INDEPENDENT CAR WICK NORMAL-ORDERING ENGINE
# =============================================================================
def my_wick_no(seq):
    """Normal-order sequence of (is_c, label) where is_c=True for a^dag, False for a.
    Uses a_x a_y^dag = delta_{xy} - a_y^dag a_x.
    Returns dict mapping (delta_pairs, c_labels_sorted, a_labels_sorted) -> int coef."""
    # Iterative DFS with canonical sorting
    stack = [(1, (), tuple(seq))]
    acc = defaultdict(int)
    while stack:
        coef, deltas, ops = stack.pop()
        # Find leftmost (a, c) inversion
        found = -1
        for i in range(len(ops) - 1):
            if (not ops[i][0]) and ops[i + 1][0]:
                found = i
                break
        if found >= 0:
            x = ops[found][1]
            y = ops[found + 1][1]
            p = (x, y) if x <= y else (y, x)
            stack.append((coef, deltas + (p,), ops[:found] + ops[found + 2:]))
            stack.append((-coef, deltas, ops[:found] + (ops[found + 1], ops[found]) + ops[found + 2:]))
        else:
            # Sort creation labels and annihilation labels with parity sign
            cl = [lbl for isc, lbl in ops if isc]
            al = [lbl for isc, lbl in ops if not isc]
            sgn = 1
            for arr in (cl, al):
                for i in range(len(arr)):
                    for j in range(i + 1, len(arr)):
                        if arr[i] > arr[j]:
                            arr[i], arr[j] = arr[j], arr[i]
                            sgn = -sgn
            key = (tuple(sorted(deltas)), tuple(cl), tuple(al))
            acc[key] += coef * sgn
    return {k: v for k, v in acc.items() if v != 0}

def my_adjoint(seq):
    return tuple((not isc, lbl) for isc, lbl in reversed(seq))

def my_form_dict(patA, patB, anticom=False):
    """Return normal-ordered terms for l(A^dag B) (anticom=False) or l(A^dag B + B A^dag).
    patA, patB: sequences of True (creator) / False (annihilator).
    Uses integer labels 0..lenA-1 (row) and 10..10+lenB-1 (col)."""
    A = tuple((isc, i) for i, isc in enumerate(patA))
    B = tuple((isc, 10 + j) for j, isc in enumerate(patB))
    d = my_wick_no(my_adjoint(A) + B)
    if anticom:
        d2 = my_wick_no(B + my_adjoint(A))
        for k, v in d2.items():
            d[k] = d.get(k, 0) + v
        d = {k: v for k, v in d.items() if v != 0}
    return d

def my_eval_submatrix(patA, patB, anticom, rows_so, cols_so, G4, D1):
    """Evaluate exact/float submatrix M[a, b] for row spin-orbital tuples rows_so (nA x lenA)
    and col spin-orbital tuples cols_so (nB x lenB) using G4[p,q,r,s] = l(a+_p a+_q a_r a_s)
    and D1[p,q] = l(a+_p a_q)."""
    terms = my_form_dict(patA, patB, anticom)
    nA = rows_so.shape[0]
    nB = cols_so.shape[0]
    # Build label -> broadcasted array
    sym = {}
    for i in range(len(patA)):
        sym[i] = rows_so[:, i:i+1]          # (nA, 1)
    for j in range(len(patB)):
        sym[10 + j] = cols_so[:, j][None, :] # (1, nB)
    out = np.zeros((nA, nB), dtype=G4.dtype)
    for (deltas, cl, al), coef in terms.items():
        if len(cl) == 0 and len(al) == 0:
            val = np.ones((nA, nB), dtype=G4.dtype)
        elif len(cl) == 1 and len(al) == 1:
            val = D1[sym[cl[0]], sym[al[0]]]
            if val.shape != (nA, nB):
                val = np.broadcast_to(val, (nA, nB))
        elif len(cl) == 2 and len(al) == 2:
            val = G4[sym[cl[0]], sym[cl[1]], sym[al[0]], sym[al[1]]]
        else:
            raise ValueError(f"Unexpected degree: {cl}, {al}")
        if deltas:
            mask = np.ones((nA, nB), dtype=bool)
            for x, y in deltas:
                mask &= (sym[x] == sym[y])
            out += coef * (val * mask)
        else:
            out += coef * val
    return out

def my_eval_rows(types, basis, row_indices, anticom_fn, G4, D1, n_sites):
    """Evaluate selected rows (row_indices) against ALL columns (basis) of a block.
    types: list of list of ('c'/'a', spin).
    basis: list of (type_id, site_tuple).
    anticom_fn(ta, tb) -> bool."""
    nb = len(basis)
    nr = len(row_indices)
    out = np.zeros((nr, nb), dtype=G4.dtype)
    # Group basis columns by type_id, and selected rows by type_id
    col_by_t = defaultdict(list)
    col_pos_by_t = defaultdict(list)
    for c_idx, (ti, stup) in enumerate(basis):
        pat = types[ti]
        so = tuple(sp * n_sites + s for (k, sp), s in zip(pat, stup))
        col_by_t[ti].append(so)
        col_pos_by_t[ti].append(c_idx)
    row_by_t = defaultdict(list)
    row_pos_by_t = defaultdict(list)
    for out_i, b_idx in enumerate(row_indices):
        ti, stup = basis[b_idx]
        pat = types[ti]
        so = tuple(sp * n_sites + s for (k, sp), s in zip(pat, stup))
        row_by_t[ti].append(so)
        row_pos_by_t[ti].append(out_i)

    for ta in row_by_t:
        r_arr = np.array(row_by_t[ta], dtype=np.int64).reshape(len(row_by_t[ta]), len(types[ta]))
        patA = [k == 'c' for k, _ in types[ta]]
        rp = np.array(row_pos_by_t[ta], dtype=np.int64)
        for tb in col_by_t:
            c_arr = np.array(col_by_t[tb], dtype=np.int64).reshape(len(col_by_t[tb]), len(types[tb]))
            patB = [k == 'c' for k, _ in types[tb]]
            cp = np.array(col_pos_by_t[tb], dtype=np.int64)
            sub = my_eval_submatrix(patA, patB, anticom_fn(ta, tb), r_arr, c_arr, G4, D1)
            out[np.ix_(rp, cp)] = sub
    return out

# =============================================================================
# 2. BRUTE-FORCE VALIDATION OF OWN WICK ENGINE ON Q2 (L=4, N_up=N_dn=2)
# =============================================================================
def validate_wick_on_q2():
    L, nu, nd = 4, 2, 2
    r = 2 * L
    bu = [sum(1 << i for i in c) for c in itertools.combinations(range(L), nu)]
    bd = [sum(1 << i for i in c) for c in itertools.combinations(range(L), nd)]
    states = [u | (d << L) for u in bu for d in bd]
    sidx = {s: i for i, s in enumerate(states)}
    dim = len(states)
    rng = np.random.default_rng(2026)
    psi = rng.normal(size=dim) + 1j * rng.normal(size=dim)
    psi /= np.linalg.norm(psi)

    def apply_ops(bits, ops):
        s = bits
        sgn = 1
        for isc, o in reversed(ops):
            occ = (s >> o) & 1
            if not isc:
                if not occ: return None
                if bin(s & ((1 << o) - 1)).count("1") % 2: sgn = -sgn
                s ^= (1 << o)
            else:
                if occ: return None
                if bin(s & ((1 << o) - 1)).count("1") % 2: sgn = -sgn
                s |= (1 << o)
        return sgn, s

    def expect_bf(ops):
        acc = 0.0j
        for idx, amp in enumerate(psi):
            res = apply_ops(states[idx], ops)
            if res is not None:
                sgn, s2 = res
                j = sidx.get(s2)
                if j is not None:
                    acc += np.conj(psi[j]) * sgn * amp
        return acc

    def expect_bf_any(ops):
        # For non-conserving intermediate sectors, compute <A psi | B psi>
        raise NotImplementedError

    def inner_bf(opsA, opsB, anticom=False):
        vA, vB = {}, {}
        for idx, amp in enumerate(psi):
            b = states[idx]
            rA = apply_ops(b, opsA)
            if rA is not None: vA[rA[1]] = vA.get(rA[1], 0j) + rA[0] * amp
            rB = apply_ops(b, opsB)
            if rB is not None: vB[rB[1]] = vB.get(rB[1], 0j) + rB[0] * amp
        val = sum(np.conj(vA[k]) * vB[k] for k in vA if k in vB)
        if anticom:
            dA, dB = my_adjoint(opsA), my_adjoint(opsB)
            wA, wB = {}, {}
            for idx, amp in enumerate(psi):
                b = states[idx]
                rA = apply_ops(b, dA)
                if rA is not None: wA[rA[1]] = wA.get(rA[1], 0j) + rA[0] * amp
                rB = apply_ops(b, dB)
                if rB is not None: wB[rB[1]] = wB.get(rB[1], 0j) + rB[0] * amp
            val += sum(np.conj(wB[k]) * wA[k] for k in wB if k in wA)
        return val

    # Build exact G4 and D1 of random state psi
    D1 = np.zeros((r, r), dtype=complex)
    for p in range(r):
        for q in range(r):
            if (p < L) == (q < L):
                D1[p, q] = expect_bf([(True, p), (False, q)])
    G4 = np.zeros((r, r, r, r), dtype=complex)
    for p in range(r):
        for q in range(p + 1, r):
            for s1 in range(r):
                for s2 in range(s1 + 1, r):
                    if ((p < L) + (q < L)) != ((s1 < L) + (s2 < L)):
                        continue
                    v = expect_bf([(True, p), (True, q), (False, s1), (False, s2)])
                    G4[p, q, s1, s2] = v
                    G4[q, p, s1, s2] = -v
                    G4[p, q, s2, s1] = -v
                    G4[q, p, s2, s1] = v

    # Check random elements of G00, T1aab, T2a (both sectors), T2' (C with L)
    tests = [
        ("Pab", [False, False], [False, False], False, [(0, 4), (1, 5), (2, 7)], [(0, 4), (3, 5), (1, 6)]),
        ("Qaa", [True, True], [True, True], False, [(0, 1), (1, 3)], [(0, 2), (2, 3)]),
        ("G00_mixed", [True, False], [True, False], False, [(0, 1), (2, 2)], [(4, 5), (6, 6), (4, 4)]),
        ("T1aab", [False, False, False], [False, False, False], True, [(0, 1, 4), (0, 2, 5), (1, 3, 7)], [(0, 1, 4), (2, 3, 5), (0, 3, 6)]),
        ("T2a_cross", [True, False, False], [True, False, False], True, [(0, 1, 2), (0, 0, 3)], [(4, 5, 0), (6, 6, 2), (4, 4, 1)]),
        ("T2p_CL", [True, False, False], [False], False, [(0, 0, 1), (4, 4, 1), (2, 1, 3)], [(1,), (3,)]),
    ]
    max_err = 0.0
    for nm, pA, pB, ac, rso, cso in tests:
        M_w = my_eval_submatrix(pA, pB, ac, np.array(rso), np.array(cso), G4, D1)
        M_b = np.zeros_like(M_w)
        for i, rt in enumerate(rso):
            oA = list(zip(pA, rt))
            for j, ct in enumerate(cso):
                oB = list(zip(pB, ct))
                M_b[i, j] = inner_bf(oA, oB, anticom=ac)
        err = np.max(np.abs(M_w - M_b))
        max_err = max(max_err, err)
        assert err < 1e-13, f"Wick validation FAIL on {nm}: {err}"
    log(f"Wick engine brute-force validated on Q2 (random complex state): max error = {max_err:.3e}")

validate_wick_on_q2()

# =============================================================================
# 3. CHECK A — PRIMAL CERTIFICATE (ZERO IMPORTS FROM v2rdm!)
# =============================================================================
print("\n==================== CHECK A: PRIMAL ====================")
pcert = json.load(open(f"{CERT_DIR}/primal_4x4.json"))
d = pcert["d"]
n = 1 << d  # 16
r = 2 * n   # 32
assert d == 4 and pcert["U"] == 4
den = int(pcert["den"])
log(f"Loaded primal_4x4.json: d={d}, U={pcert['U']}, nG={len(pcert['G4'])}, nD={len(pcert['D1'])}, den={den} ({den.bit_length()} bits)")

# Build B4 (order 384) independently: 4! bit permutations x 2^4 bit flips
def build_b4(d):
    n = 1 << d
    perms = []
    for bp in itertools.permutations(range(d)):
        for mask in range(n):
            p = [0] * n
            for b in range(n):
                nb = 0
                for j, src in enumerate(bp):
                    if (b >> src) & 1:
                        nb |= (1 << j)
                p[b] = nb ^ mask
            perms.append(tuple(p))
    return perms

B4 = build_b4(d)
assert len(B4) == 384
# Extend to 32 spin-orbitals: B4 x spin_flip (order 768)
sym_so = []
for p in B4:
    sym_so.append(p + tuple(x + n for x in p))
    sym_so.append(tuple(x + n for x in p) + p)
assert len(sym_so) == 768

# A1: Rebuild exact integer-numerator 32^4 tensor (and float64 copy)
G4_int = np.full((r, r, r, r), None, dtype=object)
G4_seen = np.zeros((r, r, r, r), dtype=bool)
D1_int = np.zeros((r, r), dtype=object)

for idx, entry in enumerate(pcert["G4"]):
    p0, q0, r0, s0, num_str = entry
    val = int(num_str)
    for g in sym_so:
        a, b, c, e = g[p0], g[q0], g[r0], g[s0]
        # 8 signed permutations: (a<->b), (c<->e), and ((a,b)<->(e,c)) [i.e. G4[s,r,q,p]=G4[p,q,r,s]]
        for (x1, x2, y1, y2, sgn) in (
            (a, b, c, e, +1), (b, a, c, e, -1), (a, b, e, c, -1), (b, a, e, c, +1),
            (e, c, b, a, +1), (c, e, b, a, -1), (e, c, a, b, -1), (c, e, a, b, +1),
        ):
            v = sgn * val
            if G4_seen[x1, x2, y1, y2]:
                assert G4_int[x1, x2, y1, y2] == v, f"Inconsistent orbit {idx}: ({x1},{x2},{y1},{y2})"
            else:
                G4_int[x1, x2, y1, y2] = v
                G4_seen[x1, x2, y1, y2] = True

# Fill unset entries with 0
for idx_flat in range(r**4):
    pass
G4_nz_count = int(np.sum(G4_seen))
G4_actually_nz = 0
G4_f = np.zeros((r, r, r, r), dtype=np.float64)
# Vectorized conversion
nz_idx = np.argwhere(G4_seen)
for a, b, c, e in nz_idx:
    v = G4_int[a, b, c, e]
    if v != 0:
        G4_actually_nz += 1
        G4_f[a, b, c, e] = float(v) / float(den)
log(f"A1 ok: orbit reconstruction 100% consistent! Entries visited by 172 orbits = {G4_nz_count}, strictly nonzero = {G4_actually_nz}")
# Check if any listed orbit had numerator 0
zero_orbs = [i for i, e in enumerate(pcert["G4"]) if int(e[4]) == 0]
log(f"   (Listed orbits with num==0: {len(zero_orbs)}; note G4_int has 0 elsewhere)")
# Replace None with 0 for exact contraction checks
for a in range(r):
    for b in range(r):
        for c in range(r):
            for e in range(r):
                if G4_int[a, b, c, e] is None:
                    G4_int[a, b, c, e] = 0

D1_vals = [int(x) for x in pcert["D1"]]
D1_f = np.zeros((r, r), dtype=np.float64)
for sp in (0, 1):
    off = sp * n
    for x in range(n):
        for y in range(n):
            hd = bin(x ^ y).count("1")
            v = D1_vals[hd]
            D1_int[off + x, off + y] = v
            D1_f[off + x, off + y] = float(v) / float(den)

# A2: Exact contractions & trace
same_bad = 0
opp_bad = 0
for s1 in (0, 1):
    o1 = s1 * n
    o2 = (1 - s1) * n
    for i in range(n):
        for k in range(n):
            ss = sum(G4_int[o1 + i, o1 + j, o1 + j, o1 + k] for j in range(n))
            so = sum(G4_int[o1 + i, o2 + j, o2 + j, o1 + k] for j in range(n))
            if ss != 7 * D1_int[o1 + i, o1 + k]:
                same_bad += 1
            if so != 8 * D1_int[o1 + i, o1 + k]:
                opp_bad += 1
tr_up = sum(D1_int[i, i] for i in range(n))
tr_dn = sum(D1_int[n + i, n + i] for i in range(n))
assert same_bad == 0 and opp_bad == 0 and tr_up == 8 * den and tr_dn == 8 * den
log(f"A2 ok: EXACT contractions verified! same_bad={same_bad}, opp_bad={opp_bad}, tr_up/den={tr_up//den}, tr_dn/den={tr_dn//den}")

# A3: Exact energy
bonds = []
for x in range(n):
    for bit in range(d):
        y = x ^ (1 << bit)
        if x < y:
            bonds.append((x, y))
assert len(bonds) == 32
hop_num = 0
for x, y in bonds:
    for sp in (0, 1):
        off = sp * n
        hop_num += D1_int[off + x, off + y] + D1_int[off + y, off + x]
dbl_num = sum(G4_int[x, n + x, n + x, x] for x in range(n))
E_num = -hop_num + 4 * dbl_num
E_frac = Fraction(E_num, den)
E_float = float(E_frac)
log(f"A3 ok: exact E = {E_frac.numerator}/{E_frac.denominator}")
log(f"       E (decimal) = {E_float:.15f}  (target: -13.771115753664365)")
log(f"       diff = {E_float - (-13.771115753664365):+.3e}")
log(f"       kinetic = {-hop_num/den:.12f}, 4*D = {4*dbl_num/den:.12f}, D/site = {dbl_num/(16*den):.12f}")

# A4: Smallest & largest eigenvalues of EVERY condition matrix in float64!
def eig_report(name, M):
    sym_err = np.max(np.abs(M - M.T))
    assert sym_err < 1e-13, f"{name} not symmetric: {sym_err}"
    evs = np.linalg.eigvalsh(0.5 * (M + M.T))
    log(f"  {name:10s} ({M.shape[0]:4d}x{M.shape[0]:4d}): min = {evs[0]:+.6e}, 2nd = {evs[1]:+.6e}, max = {evs[-1]:.6f}, sym_err = {sym_err:.1e}")
    return evs

log("A4: Eigenvalues of full condition matrices (float64):")
# g1, h1
b_g1 = np.arange(n)[:, None]
eig_report("g1", my_eval_submatrix([False], [False], False, b_g1, b_g1, G4_f, D1_f))
eig_report("h1", my_eval_submatrix([True], [True], False, b_g1, b_g1, G4_f, D1_f))

# Paa (120), Pab (256), Qaa (120), Qab (256)
b_aa = np.array([(i, j) for i in range(n) for j in range(i + 1, n)], dtype=np.int64)
b_ab = np.array([(i, n + j) for i in range(n) for j in range(n)], dtype=np.int64)
eig_report("Paa", my_eval_submatrix([False, False], [False, False], False, b_aa, b_aa, G4_f, D1_f))
eig_report("Pab", my_eval_submatrix([False, False], [False, False], False, b_ab, b_ab, G4_f, D1_f))
eig_report("Qaa", my_eval_submatrix([True, True], [True, True], False, b_aa, b_aa, G4_f, D1_f))
eig_report("Qab", my_eval_submatrix([True, True], [True, True], False, b_ab, b_ab, G4_f, D1_f))

# G00 (512): a_i_u^+ a_j_u (256) + a_i_d^+ a_j_d (256)
b_gu = np.array([(i, j) for i in range(n) for j in range(n)], dtype=np.int64)
b_gd = np.array([(n + i, n + j) for i in range(n) for j in range(n)], dtype=np.int64)
b_g00 = np.vstack([b_gu, b_gd])
eig_report("G00", my_eval_submatrix([True, False], [True, False], False, b_g00, b_g00, G4_f, D1_f))

# Gpm (256): a_i_u^+ a_j_d
b_gpm = np.array([(i, n + j) for i in range(n) for j in range(n)], dtype=np.int64)
eig_report("Gpm", my_eval_submatrix([True, False], [True, False], False, b_gpm, b_gpm, G4_f, D1_f))

# T1aaa (560): a_i_u a_j_u a_k_u (i<j<k)
b_t1a = np.array(list(itertools.combinations(range(n), 3)), dtype=np.int64)
eig_report("T1aaa", my_eval_submatrix([False]*3, [False]*3, True, b_t1a, b_t1a, G4_f, D1_f))

# T1aab (1920): a_i_u a_j_u a_k_d (i<j)
b_t1b = np.array([(i, j, n + k) for i in range(n) for j in range(i + 1, n) for k in range(n)], dtype=np.int64)
eig_report("T1aab", my_eval_submatrix([False]*3, [False]*3, True, b_t1b, b_t1b, G4_f, D1_f))

# T2b (1920): a_{i,d}^+ a_{j,u} a_{k,u} (j<k)
b_t2b = np.array([(n + i, j, k) for i in range(n) for j in range(n) for k in range(j + 1, n)], dtype=np.int64)
eig_report("T2b", my_eval_submatrix([True, False, False], [True, False, False], True, b_t2b, b_t2b, G4_f, D1_f))

# T2a (6016): a_{i,u}^+ a_{j,u} a_{k,u} (j<k, 1920) + a_{i,d}^+ a_{j,d} a_{k,u} (4096)
b_c1 = np.array([(i, j, k) for i in range(n) for j in range(n) for k in range(j + 1, n)], dtype=np.int64)
b_c2 = np.array([(n + i, n + j, k) for i in range(n) for j in range(n) for k in range(n)], dtype=np.int64)
b_t2a = np.vstack([b_c1, b_c2])
assert b_t2a.shape == (6016, 3)
# Build in chunks of 512 rows to keep peak RAM tiny (< 1 GB)
def build_chunked_sym(patA, bA, anticom, G4, D1, chunk=1024):
    N = bA.shape[0]
    M = np.empty((N, N), dtype=np.float64)
    for i0 in range(0, N, chunk):
        i1 = min(N, i0 + chunk)
        M[i0:i1, :] = my_eval_submatrix(patA, patA, anticom, bA[i0:i1], bA, G4, D1)
    return M

log("  Building T2a (6016x6016)...")
M_t2a = build_chunked_sym([True, False, False], b_t2a, True, G4_f, D1_f, chunk=512)
evs_t2a = eig_report("T2a", M_t2a)

# A5: Full 6032x6032 T2' with L = a_{k,u} (16)
log("A5: Building T2' (6032x6032) with L = a_{k,u} and checking 16 null vectors n_k...")
b_L = np.arange(n, dtype=np.int64)[:, None]
M_CL = my_eval_submatrix([True, False, False], [False], False, b_t2a, b_L, G4_f, D1_f) # (6016, 16)
M_LL = my_eval_submatrix([False], [False], False, b_L, b_L, G4_f, D1_f)               # (16, 16)
M_t2p = np.empty((6032, 6032), dtype=np.float64)
M_t2p[:6016, :6016] = M_t2a
M_t2p[:6016, 6016:] = M_CL
M_t2p[6016:, :6016] = M_CL.T
M_t2p[6016:, 6016:] = M_LL
del M_t2a

c1_map = {(int(i), int(j), int(k)): idx for idx, (i, j, k) in enumerate(b_c1)}
c2_map = {(int(i), int(j), int(k)): 1920 + idx for idx, (i, j, k) in enumerate(b_c2)}
max_null_res = 0.0
for k in range(n):
    v = np.zeros(6032, dtype=np.float64)
    # sum_{i!=k} a_{i,u}^+ a_{i,u} a_{k,u}
    for i in range(n):
        if i == k:
            continue
        if i < k:
            v[c1_map[(i, i, k)]] += 1.0
        else:
            v[c1_map[(i, k, i)]] -= 1.0
    # - sum_i a_{i,d}^+ a_{i,d} a_{k,u}
    for i in range(n):
        v[c2_map[(n + i, n + i, k)]] -= 1.0
    # + a_{k,u}
    v[6016 + k] = 1.0
    res = float(np.linalg.norm(M_t2p @ v))
    max_null_res = max(max_null_res, res)
log(f"A5: max ||M_t2p @ n_k||_2 over k=0..15 = {max_null_res:.3e}")
evs_t2p = eig_report("T2ap", M_t2p)
log(f"    (count of |eig| < 1e-11: {int(np.sum(np.abs(evs_t2p) < 1e-11))}; expect 16 null vectors!)")
del M_t2p

# =============================================================================
# 4. CHECK B — DUAL CERTIFICATE (uses ONLY Model/Block.basis, .types, .V(w))
# =============================================================================
print("\n==================== CHECK B: DUAL ====================")
sys.path.insert(0, SOLVE_DIR)
from v2rdm import Model, Block, BLOCKS

dcert = json.load(gzip.open(f"{CERT_DIR}/dual_4x4.json.gz", "rt"))
Kd = dcert["K"]
scale = 1.0 / (2.0 ** Kd)
log(f"Loaded dual_4x4.json.gz: d={dcert['d']}, U={dcert['U']}, K={Kd}, #blocks={len(dcert['blocks'])}")

# B2: Load all 58 X_k matrices and check smallest eigenvalues
Xs = {}
min_eig_all = (None, float("inf"))
neg_list = []
for b in dcert["blocks"]:
    nn = b["n"]
    key = (b["name"], b["w"])
    # Exact python ints converted to float64 scaled by 2^-K
    X = np.zeros((nn, nn), dtype=np.float64)
    X_int = np.zeros((nn, nn), dtype=object)
    for i in range(nn):
        row_tri = b["tri"][i]
        for j in range(i + 1):
            iv = int(row_tri[j])
            X_int[i, j] = X_int[j, i] = iv
            fv = float(iv) * scale
            X[i, j] = X[j, i] = fv
    evs = np.linalg.eigvalsh(X)
    if evs[0] < min_eig_all[1]:
        min_eig_all = (key, float(evs[0]))
    if evs[0] < -1e-12:
        neg_list.append((key, float(evs[0])))
    Xs[key] = (X, X_int)
log(f"B2 ok: checked {len(Xs)} blocks. Smallest eigenvalue overall: {min_eig_all[1]:+.6e} at {min_eig_all[0]}")
log(f"   Blocks with eig < -1e-12: {len(neg_list)} {neg_list}")

# Build the three test functionals l:
# (i) primal_4x4.json (G4_f, D1_f)
# (ii) maximally mixed sector state (N_up=N_dn=8)
G4_mm = np.zeros((r, r, r, r), dtype=np.float64)
D1_mm = np.zeros((r, r), dtype=np.float64)
for p in range(r):
    D1_mm[p, p] = 0.5
for p in range(r):
    for q in range(r):
        if p == q:
            continue
        val = 7.0 / 30.0 if (p < n) == (q < n) else 1.0 / 4.0
        G4_mm[p, q, q, p] = val
        G4_mm[p, q, p, q] = -val

# (iii) B4 x Z2_spin average of checkerboard Neel occupation state!
# Sites with popcount(x) even get up (spin 0), odd get down (spin 1)
occ_neel_up = np.array([1 if bin(x).count("1") % 2 == 0 else 0 for x in range(n)], dtype=np.float64)
occ_neel_dn = 1.0 - occ_neel_up
# Build raw G4, D1 for Neel product state, then average over sym_so (768)!
G4_neel_raw = np.zeros((r, r, r, r), dtype=np.float64)
D1_neel_raw = np.zeros((r, r), dtype=np.float64)
occ_neel = np.concatenate([occ_neel_up, occ_neel_dn])
for p in range(r):
    D1_neel_raw[p, p] = occ_neel[p]
# For occupation state, <a+_p a+_q a_r a_s> is nonzero iff {p,q}={r,s} and p!=q!
# So we only need pair-occupancy n_p n_q, averaged over B4 x spin_flip!
pair_avg = np.zeros((r, r), dtype=np.float64)
for p in range(r):
    for q in range(r):
        if p == q:
            continue
        same_sp = (p < n) == (q < n)
        hd = bin((p % n) ^ (q % n)).count("1")
        # Under B4 (distance-transitive!) x spin_flip, pair_avg depends only on (same_sp, hd)!
        # Compute exact average over all ordered pairs with same (same_sp, hd):
        s_val = 0.0
        cnt = 0
        for a in range(r):
            sa = a < n
            xa = a % n
            for b in range(r):
                if a == b:
                    continue
                if ((b < n) == sa) == same_sp and bin(xa ^ (b % n)).count("1") == hd:
                    s_val += occ_neel[a] * occ_neel[b]
                    cnt += 1
        pair_avg[p, q] = s_val / cnt
G4_neel = np.zeros((r, r, r, r), dtype=np.float64)
D1_neel = np.zeros((r, r), dtype=np.float64)
for p in range(r):
    D1_neel[p, p] = 0.5
for p in range(r):
    for q in range(r):
        if p == q:
            continue
        G4_neel[p, q, q, p] = pair_avg[p, q]
        G4_neel[p, q, p, q] = -pair_avg[p, q]

# Sanity-check contractions of (ii) and (iii)
for lbl, G, D in [("MM", G4_mm, D1_mm), ("Neel_avg", G4_neel, D1_neel)]:
    e1 = np.max(np.abs(np.einsum("ijjk->ik", G[:n, :n, :n, :n]) - 7 * D[:n, :n]))
    e2 = np.max(np.abs(np.einsum("ijjk->ik", G[:n, n:, n:, :n]) - 8 * D[:n, :n]))
    assert e1 < 1e-13 and e2 < 1e-13, (lbl, e1, e2)
    assert abs(np.trace(D[:n, :n]) - 8) < 1e-13

def energy_of(G, D):
    hop = 0.0
    for x, y in bonds:
        for sp in (0, 1):
            off = sp * n
            hop += D[off + x, off + y] + D[off + y, off + x]
    dbl = sum(G[x, n + x, n + x, x] for x in range(n))
    return -hop + 4.0 * dbl

# Instantiate Model ONLY to get Block(model, name).basis, .types, .V(w)
model = Model(4, U=4, use_ph=False, verbose=False)

funcs = [
    ("primal_4x4", G4_f, D1_f),
    ("max_mixed",  G4_mm, D1_mm),
    ("Neel_avg",   G4_neel, D1_neel),
]
sums = {nm: 0.0 for nm, _, _ in funcs}
sym_B_max = 0.0
# Note: use exact integer/float128-free inner product using Python Fraction/float!
# To avoid float cancellation when X_k * B_k is huge, accumulate block dot products in high-precision
# using split or check magnitude! (Actually let's check max |<X_k, B_k>| first.)
max_abs_term = 0.0
for name in BLOCKS:
    blk = Block(model, name)
    is_dbl = (blk.kind == "double")
    anticom_fn = (lambda ta, tb, d=is_dbl: d)
    # Collect union of row indices across present w for this block
    ws = [w for w in (0, 1, 3, 7, 15) if (name, w) in Xs]
    w_data = {}
    needed_rows = set()
    for w in ws:
        rows, V = blk.V(w)
        w_data[w] = (rows, V)
        needed_rows.update(int(x) for x in rows)
    needed_rows = sorted(needed_rows)
    row_pos = {a: i for i, a in enumerate(needed_rows)}
    rows_arr = np.array(needed_rows, dtype=np.int64)
    for fn_name, G, D in funcs:
        M_rows = my_eval_rows(blk.types, blk.basis, rows_arr, anticom_fn, G, D, n)
        for w in ws:
            rows, V = w_data[w]
            sel = np.array([row_pos[int(a)] for a in rows], dtype=np.int64)
            B_w = M_rows[sel, :] @ V   # scipy sparse matmul (nb x nr)
            sym_B_max = max(sym_B_max, float(np.max(np.abs(B_w - B_w.T))))
            X_f, _ = Xs[(name, w)]
            # Wait: check float64 precision of sum(X_f * B_w)
            dot = float(np.sum(X_f * B_w))
            max_abs_term = max(max_abs_term, abs(dot))
            sums[fn_name] += dot

target_Q = -13.771116210753
log(f"B1: max symmetry error of B_w across all 58*3 blocks = {sym_B_max:.3e}, max |<X_k, B_k>| = {max_abs_term:.3f}")
for fn_name, G, D in funcs:
    E = energy_of(G, D)
    Q = E - sums[fn_name]
    log(f"  {fn_name:11s}: l(H) = {E:+.12f}, sum <X,B> = {sums[fn_name]:+.12f}, Q(l) = {Q:+.12f}, Q - target = {Q - target_Q:+.3e}")
log("DONE.")
