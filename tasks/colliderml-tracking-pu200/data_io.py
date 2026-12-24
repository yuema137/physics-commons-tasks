"""Reading the ColliderML files (local, or over HTTP with range requests) and the task's own files."""
import hashlib
import http.client
import io
import json
import os
import time
import urllib.error
import urllib.request

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "CERN/ColliderML-Release-1"
REVISION = "85c02c115f661ba9d9380e157319189fb3c0167b"
BASE_URL = f"https://huggingface.co/datasets/{REPO}/resolve/{REVISION}/"
SAMPLE = "ttbar_pu200"
TABLES = ("tracker_hits", "particles", "tracks")
PER_FILE = 100
PARTICLE_COLUMNS = ["particle_id", "charge", "vx", "vy", "vz", "px", "py", "pz", "vertex_primary", "primary"]
INPUT_COLUMNS = ["x", "y", "z", "detector", "volume_id", "layer_id", "surface_id"]


def shard_path(table, shard):
    return f"data/{SAMPLE}_{table}/train-{shard:05d}-of-01000.parquet"


def local_file(root, table, shard):
    """The file of a table, whole or trimmed by download.py --trim."""
    path = os.path.join(root, shard_path(table, shard))
    return path if os.path.exists(path) or not os.path.exists(path + ".trimmed.parquet") else path + ".trimmed.parquet"


def http_open(url, headers=None, tries=6):
    for k in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=headers or {}), timeout=60)
        except urllib.error.HTTPError as e:
            if e.code not in (408, 429, 500, 502, 503, 504) or k == tries - 1:
                raise
        except (OSError, http.client.HTTPException):         # URLError is an OSError
            if k == tries - 1:
                raise
        time.sleep(2 ** k)


class RangeFile(io.RawIOBase):
    """A read-only file over HTTP; only the bytes that are read are transferred."""

    def __init__(self, url):
        self.url, self.pos, self.transferred = url, 0, 0
        with http_open(url, {"Range": "bytes=0-0"}) as r:
            self.size = int(r.headers["Content-Range"].split("/")[1])

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        self.pos = offset + (0 if whence == 0 else self.pos if whence == 1 else self.size)
        return self.pos

    def read(self, n=-1):
        end = self.size if n is None or n < 0 else min(self.size, self.pos + n)
        out = b""
        for k in range(6):
            if self.pos + len(out) >= end:
                break
            try:
                with http_open(self.url, {"Range": f"bytes={self.pos + len(out)}-{end - 1}"}) as r:
                    out += r.read()
            except (OSError, http.client.HTTPException):
                time.sleep(2 ** k)
        if self.pos + len(out) < end:
            raise OSError(f"incomplete read of {self.url}")
        self.pos += len(out)
        self.transferred += len(out)
        return out


def iter_events(source, columns, wanted=None):
    """Yield (event_id, {column: value}) of one file, one event at a time. `source` is a path or file object."""
    f = pq.ParquetFile(source, pre_buffer=False)
    left = None if wanted is None else set(wanted)
    for batch in f.iter_batches(batch_size=1, columns=["event_id"] + list(columns), use_threads=False):
        for i in range(batch.num_rows):
            ev = int(batch.column("event_id")[i].as_py())
            if left is not None and ev not in left:
                continue
            yield ev, {c: batch.column(c)[i].values for c in columns}
            if left is not None:
                left.discard(ev)
                if not left:
                    return


def to_np(values):
    return values.to_numpy(zero_copy_only=False)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path, obj, indent=1):
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=indent, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def value_hash(arrays):
    """SHA-256 over (length as uint64, values) of each array, little endian, in the given order (SCORING.md 9)."""
    h = hashlib.sha256()
    for a in arrays:
        a = np.asarray(a)
        h.update(np.uint64(len(a)).astype("<u8").tobytes())
        h.update(a.astype(a.dtype.newbyteorder("<")).tobytes())
    return h.hexdigest()


# --- input files: deterministic shuffle (SCORING.md section 8) ----------------------------------------------------
def _seed64(kind, seed, number):
    text = f"colliderml-tracking-pu200/v1.1/{kind}/{seed}/{number}".encode()
    return int.from_bytes(hashlib.sha256(text).digest()[:8], "big")


def splitmix64(state, n):
    """First n outputs of SplitMix64 started at `state` (all arithmetic modulo 2^64)."""
    with np.errstate(over="ignore"):
        z = np.uint64(state) + np.arange(1, n + 1, dtype=np.uint64) * np.uint64(0x9E3779B97F4A7C15)
        z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
        z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
        return z ^ (z >> np.uint64(31))


def event_label(seed, event_id):
    return _seed64("label", seed, event_id) >> 1


def file_order(seed, numbers):
    """Order in which the data files are written to the input files."""
    return sorted(numbers, key=lambda k: (_seed64("file", seed, k), k))


def inputs_sha256(pairs):
    """`pairs`: (label, value hash of the input event)."""
    return hashlib.sha256("".join(f"{label}:{h}\n" for label, h in sorted(pairs)).encode()).hexdigest()


def hit_order(seed, event_id, n_hits):
    """order[i] = original row of input hit i."""
    return np.argsort(splitmix64(_seed64("hits", seed, event_id), n_hits), kind="stable")


# --- predictions ------------------------------------------------------------------------------------------------------
PRED_SCHEMA = pa.schema([("event_id", pa.uint64()), ("hit_id", pa.uint64()),
                         ("predicted_track_id", pa.int64()), ("track_rank", pa.int64())])


class PredictionWriter:
    """Writes one event per row group. `tracks` is a list of hit-index arrays, best track first."""

    def __init__(self, path):
        self.w = pq.ParquetWriter(path, PRED_SCHEMA, compression="zstd")

    def add(self, label, n_hits, tracks):
        used = np.zeros(n_hits, dtype=bool)
        hit, trk = [], []
        for k, t in enumerate(tracks):
            t = np.unique(np.asarray(t, dtype=np.int64))
            used[t] = True
            hit.append(t)
            trk.append(np.full(len(t), k, dtype=np.int64))
        off = np.flatnonzero(~used)
        hit = np.concatenate(hit + [off]).astype(np.uint64)
        trk = np.concatenate(trk + [np.full(len(off), -1, dtype=np.int64)]).astype(np.int64)
        self.w.write_table(pa.table([np.full(len(hit), label, dtype=np.uint64), hit, trk,
                                     np.where(trk >= 0, trk + 1, 0)], schema=PRED_SCHEMA), row_group_size=len(hit))

    def close(self):
        self.w.close()


class PredictionFile:
    """Random access by event to one prediction file. Rows may be in any order."""

    def __init__(self, path):
        from scoring import Refusal
        self.path = path
        try:
            self.f = pq.ParquetFile(path, pre_buffer=False)
        except Exception as e:
            raise Refusal(f"prediction file {os.path.basename(str(path))} is missing or malformed: {e}")
        for c in PRED_SCHEMA.names:
            n = self.f.schema_arrow.names.count(c)
            if n != 1:
                raise Refusal(f"prediction file has {'no' if n == 0 else 'more than one'} column {c}")
            i = self.f.schema_arrow.get_field_index(c)
            if not pa.types.is_integer(self.f.schema_arrow.field(i).type):
                raise Refusal(f"column {c} is not an integer")
        self.groups = {}
        for g in range(self.f.num_row_groups):
            col = self._read(g, ["event_id"]).column(0)
            if col.null_count:
                raise Refusal("event_id has null values")
            for e in col.unique().to_pylist():
                self.groups.setdefault(e, []).append(g)
        self._cache = (None, None)

    def _read(self, group, columns):
        from scoring import Refusal
        try:
            return self.f.read_row_group(group, columns=columns, use_threads=False)
        except (OSError, pa.ArrowException) as e:
            raise Refusal(f"prediction file {os.path.basename(str(self.path))} is damaged: {e}")

    def check_events(self, need):
        """The file must hold exactly the events with the labels `need`."""
        from scoring import Refusal
        have, need, name = set(self.groups), set(need), os.path.basename(str(self.path))
        if have - need:
            raise Refusal(f"{name}: unknown event {min(have - need)}")
        if need - have:
            raise Refusal(f"{name}: {len(need - have)} events are missing, for example {min(need - have)}")

    def events(self):
        return set(self.groups)

    def get(self, label):
        """hit, track, rank, rank_is_null of one event."""
        from scoring import Refusal
        out = [[], [], [], []]
        for g in self.groups[label]:
            if self._cache[0] != g:
                t = self._read(g, PRED_SCHEMA.names)
                if t.column("hit_id").null_count or t.column("predicted_track_id").null_count:
                    raise Refusal("hit_id or predicted_track_id has null values")
                try:
                    cols = [t.column("event_id").to_numpy(),
                            t.column("hit_id").to_numpy(),
                            t.column("predicted_track_id").cast(pa.int64()).to_numpy(),
                            t.column("track_rank").cast(pa.int64()).fill_null(0).to_numpy(),
                            t.column("track_rank").is_null().to_numpy()]
                except pa.ArrowInvalid:
                    raise Refusal("a label or rank does not fit in int64")
                self._cache = (g, cols)
            cols = self._cache[1]
            w = cols[0] == label
            for o, c in zip(out, cols[1:]):
                o.append(c[w])
        return [np.concatenate(o) for o in out]
