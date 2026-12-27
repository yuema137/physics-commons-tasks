"""Constants and readers shared by the scripts of this package. SCORING.md is normative; this file is not."""
import ast
import hashlib
import itertools
import json
import os
import tarfile

import numpy as np

RECORD = "https://zenodo.org/api/records/21787779/files/{}/content"
ARCHIVES = {
    "train.tar": "d34fe2ff1116fa880a3e4d247c529515a1f36d84cbcae4481488386f48f850fe",
    "valid.tar": "4f06176dd17eb4f901b95a4d9fc2c89698f053dae12fafa7b3cf99ceb4fb188e",
    "test.tar": "661f6696eef655cba4945f9a8cc96cbf42543e3e75d441f68e140614438ffe5f",
}
RUNS = ["ZB_run396102", "ZB_run398183"]
SIM = "SingleNeutrino_E-10-gun"
FAMILIES = [
    ("T", ["GluGluHto2Tau_Par-MH-125", "VBFHto2Tau_Par-MH-125"]),
    ("Q", ["VBFHto2B_Par-MH-125", "VBFHTo2C_Par-MH-125"]),
    ("B", ["SUSYGluGluToBBHToBB_Par-M-120"]),
    ("M", ["WtoTauto3Mu"]),
    ("S", ["ggH-suep-decay"]),
    ("J", ["smj-case-A"]),
]
COUNTED = [s for _, members in FAMILIES for s in members]
EXCLUDED = ["haa-4b-ma15"]
# (folder, slots, [(field, bits, signed)]) in column order
OBJECTS = [
    ("muons", 8, [("muonIEt", 9, 0), ("muonIEtaAtVtx", 9, 1), ("muonIPhiAtVtx", 10, 0), ("muonQual", 4, 0)]),
    ("jets", 12, [("jetIEt", 11, 0), ("jetIEta", 8, 1), ("jetIPhi", 8, 0)]),
    ("egammas", 12, [("egIEt", 9, 0), ("egIEta", 8, 1), ("egIPhi", 8, 0)]),
    ("taus", 12, [("tauIEt", 9, 0), ("tauIEta", 8, 1), ("tauIPhi", 8, 0)]),
]
SUMS = [("ET", 0), ("HT", 0), ("MET", 1), ("MHT", 1), ("FET", 1), ("FHT", 1)]  # 1: has phi


def columns():
    """List of (name, bits, signed); its order is the column order of X and the packing order of the input word."""
    out = []
    for obj, slots, fields in OBJECTS:
        for i in range(slots):
            out += [("%s[%d].%s" % (obj, i, f), b, s) for f, b, s in fields]
    for name, has_phi in SUMS:
        out.append((name + ".Et", 12, 0))
        if has_phi:
            out.append((name + ".phi", 8, 0))
    return out


COLS = columns()
INDEX = {c[0]: i for i, c in enumerate(COLS)}
N_COL = len(COLS)
N_BITS = sum(c[1] for c in COLS)
BLOCK = 50000              # rows read at a time; does not change any result
PHI_OF = [(INDEX[n + ".Et"], INDEX[n + ".phi"]) for n, p in SUMS if p]


def canonical(X):
    """Clean-up of SCORING.md section 2: phi of a sum with Et = 0 becomes 0; so does every field of a slot with Et = 0."""
    X = np.array(X, copy=True)
    for e, p in PHI_OF:
        X[X[:, e] == 0, p] = 0
    c = 0
    for _, slots, fields in OBJECTS:
        k = len(fields)
        for _ in range(slots):
            X[X[:, c] == 0, c:c + k] = 0
            c += k
    return X


def strict_json(text):
    """JSON text (bytes or str) to an object; ValueError for invalid UTF-8, a byte order mark, a key that occurs twice in one object, NaN and Infinity."""
    def unique(pairs):
        if len({k for k, _ in pairs}) != len(pairs):
            raise ValueError("repeated key")
        return dict(pairs)

    def constant(x):
        raise ValueError("%s is not JSON" % x)
    return json.loads(text.decode("utf-8") if isinstance(text, bytes) else text, object_pairs_hook=unique, parse_constant=constant)


def read_column(raw, n):
    """Content of a score file -> n scores. NumPy format 1.0, dtype '<u2', shape (n,), nothing after the data; ValueError otherwise."""
    if raw[:8] != b"\x93NUMPY\x01\x00" or len(raw) < 10:
        raise ValueError("not a .npy file of format 1.0")
    end = 10 + int.from_bytes(raw[8:10], "little")
    try:
        text = raw[10:end].decode("ascii").strip(" \n")
        h = ast.literal_eval(text)
    except (ValueError, SyntaxError, RecursionError, MemoryError):
        raise ValueError("damaged .npy header")
    if type(h) is not dict or set(h) != {"descr", "fortran_order", "shape"}:
        raise ValueError("damaged .npy header")
    if h["descr"] != "<u2":
        raise ValueError("dtype is %r, must be '<u2' (unsigned 16-bit integers)" % (h["descr"],))
    if h["fortran_order"] is not False or type(h["shape"]) is not tuple or h["shape"] != (n,):
        raise ValueError("shape is %r, expected %r" % (h["shape"], (n,)))
    items = ["'descr':'<u2'", "'fortran_order':False", "'shape':(%d,)" % n]          # nothing else, such as a repeated key or a comment
    if text.replace(" ", "").replace('"', "'") not in {"{%s%s}" % (",".join(p), c) for p in itertools.permutations(items) for c in ("", ",")}:
        raise ValueError("unusual .npy header")
    if len(raw) != end + 2 * n:
        raise ValueError("%d bytes of data, expected %d" % (len(raw) - end, 2 * n))
    return np.frombuffer(raw, "<u2", offset=end)


def write_column(path, x):
    """A score file."""
    x = np.asarray(x)
    if x.dtype != np.dtype("<u2") or x.ndim != 1:
        raise ValueError("scores must be a one-dimensional uint16 array")
    with open(path, "wb") as f:
        np.lib.format.write_array(f, x, version=(1, 0))


def file_sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def single(table, col):
    """One value per event; the release stores such columns as lists of length 1."""
    import pyarrow as pa
    out = []
    for a in table[col].chunks:
        if a.null_count:
            raise ValueError("null in " + col)
        if pa.types.is_list(a.type) or pa.types.is_large_list(a.type):
            if not (np.diff(a.offsets.to_numpy()) == 1).all():
                raise ValueError("%s does not have one value per event" % col)
            a = a.flatten()
            if a.null_count:
                raise ValueError("null in " + col)
        out.append(a.to_numpy(zero_copy_only=False))
    return np.concatenate(out)


class Archive:
    """Reads parquet members straight from an uncompressed tar file; nothing is unpacked to disk."""

    def __init__(self, path):
        self.path, self.members, self.map = path, {}, None
        if not os.path.isfile(path):
            raise SystemExit("missing archive %s; run download.py" % path)
        with tarfile.open(path, "r:") as t:
            for m in t:
                p = m.name.split("/")
                p = p[1:] if p[0] == "." else p
                if m.isfile() and m.name.endswith(".parquet"):
                    if len(p) != 5:
                        raise ValueError("unexpected member " + m.name)
                    self.members.setdefault((p[1], p[2], p[3]), []).append((p[4], m.offset_data, m.size))
        for v in self.members.values():
            v.sort()

    def samples(self):
        return sorted({k[0] for k in self.members})

    def files(self, sample, part, obj):
        """The parquet files of one object in row order. The tar file is mapped, not read as a whole."""
        import pyarrow as pa
        import pyarrow.parquet as pq
        if self.map is None:
            self.map = pa.memory_map(self.path)
        for _, off, size in self.members[(sample, part, obj)]:
            self.map.seek(off)
            yield pq.ParquetFile(pa.BufferReader(self.map.read_buffer(size)))

    def rows(self, sample, part):
        return sum(f.metadata.num_rows for f in self.files(sample, part, "HT"))

    def blocks(self, sample, part, obj, cols=None, size=BLOCK):
        """Tables of `size` rows (the last one may be shorter), across the borders of the files."""
        import pyarrow as pa
        rest = None
        for f in self.files(sample, part, obj):
            for b in f.iter_batches(batch_size=size, columns=cols):
                t = pa.Table.from_batches([b])
                rest = t if rest is None else pa.concat_tables([rest, t])
                while rest.num_rows >= size:
                    yield rest.slice(0, size)
                    rest = rest.slice(size)
        if rest is not None and rest.num_rows:
            yield rest

    def flat(self, sample, part, obj, col):
        return np.concatenate([single(t, col) for t in self.blocks(sample, part, obj, [col])])


def read_blocks(arc, sample, part, size=BLOCK):
    """Yields (X, V) for `size` rows at a time: released codes X (int16, n x N_COL, padded with 0) and menu decision V (uint8)."""
    import pyarrow as pa
    source = [arc.blocks(sample, part, o, [f for f, _, _ in fields], size) for o, _, fields in OBJECTS]
    source += [arc.blocks(sample, part, o, ["Et"] + ["phi"] * p, size) for o, p in SUMS] + [arc.blocks(sample, part, "seeds", None, size)]
    for tabs in itertools.zip_longest(*source):
        if any(t is None for t in tabs) or len({t.num_rows for t in tabs}) != 1:
            raise ValueError("the objects of %s have different numbers of rows" % sample)
        m, c = tabs[0].num_rows, 0
        X = np.zeros((m, N_COL), np.int16)
        for (obj, slots, fields), t in zip(OBJECTS, tabs):
            k = len(fields)
            for j, (f, bits, signed) in enumerate(fields):
                a = t[f].combine_chunks()
                if isinstance(a, pa.ChunkedArray):
                    a = pa.concat_arrays(a.chunks)
                if a.null_count or a.values.null_count:
                    raise ValueError("null in " + f)
                off = a.offsets.to_numpy()
                val = a.values.to_numpy(zero_copy_only=False)[off[0]:off[-1]].astype(np.int64)
                lo, hi = (-(1 << bits - 1), (1 << bits - 1) - 1) if signed else (0, (1 << bits) - 1)
                if len(val) and (val.min() < lo or val.max() > hi):
                    raise ValueError("%s outside %d bits: %d..%d" % (f, bits, val.min(), val.max()))
                cnt = np.diff(off)
                if cnt.max(initial=0) > slots:
                    raise ValueError("too many " + obj)
                pos = np.arange(len(val)) - np.repeat(off[:-1] - off[0], cnt)
                X[np.repeat(np.arange(m), cnt), c + pos * k + j] = val
            c += slots * k
        for (name, has_phi), t in zip(SUMS, tabs[len(OBJECTS):]):
            for f in ["Et"] + ["phi"] * has_phi:
                v = single(t, f).astype(np.int64)
                if v.min() < 0 or v.max() >= 1 << COLS[c][1]:
                    raise ValueError("bad column %s.%s" % (name, f))
                X[:, c] = v
                c += 1
        yield X, menu({name: single(tabs[-1], name) for name in tabs[-1].column_names})


def read_sample(arc, sample, part):
    """All rows of read_blocks in one array."""
    b = list(read_blocks(arc, sample, part))
    return np.concatenate([x for x, _ in b]), np.concatenate([v for _, v in b])


def menu(columns):
    """Menu decision from {column name: bool array}: OR of all columns except L1bit, which must agree with it in every row."""
    L = np.asarray(columns["L1bit"], bool)
    V = np.zeros(len(L), bool)
    for name, a in columns.items():
        if name != "L1bit":
            V |= np.asarray(a, bool)
    if not np.array_equal(V, L):
        raise ValueError("L1bit is not the OR of the algorithm columns")
    return V.astype(np.uint8)


def sample_rows(n):
    """Rows kept in sample mode."""
    return np.arange(0, n, 20)


def value_hash(X, V):
    """SHA-256 of X as little-endian int16, row by row, followed by V as one byte per row."""
    h = hashlib.sha256()
    for i in range(0, len(X), 1 << 18):
        h.update(np.ascontiguousarray(X[i:i + (1 << 18)]).astype("<i2").tobytes())
    h.update(np.asarray(V, np.uint8).tobytes())
    return h.hexdigest()


class Installation(SystemExit):
    """Data or package files that are missing or damaged: no verdict."""


def read_array(path, dtype, mapped=False):
    try:
        x = np.load(path, mmap_mode="r" if mapped else None, allow_pickle=False)
    except FileNotFoundError:
        raise Installation("missing data file %s; run prepare.py" % path)
    except (OSError, ValueError, EOFError) as e:
        raise Installation("damaged data file %s (%s); run prepare.py again" % (path, e))
    if x.dtype != np.dtype(dtype) or len(x) == 0:
        raise Installation("data file %s is empty or has a wrong type; run prepare.py again" % path)
    return x


def load(root, part, sample):
    d = os.path.join(root, part, sample)
    X, V = read_array(d + ".x.npy", np.int16, True), read_array(d + ".v.npy", np.uint8)
    if X.shape != (len(V), N_COL):
        raise Installation("data files %s.x.npy and .v.npy do not match; run prepare.py again" % d)
    return X, V


def pileup_hash(pv):
    """SHA-256 of the pileup values as little-endian signed 64-bit integers."""
    return hashlib.sha256(np.asarray(pv).astype("<i8").tobytes()).hexdigest()
