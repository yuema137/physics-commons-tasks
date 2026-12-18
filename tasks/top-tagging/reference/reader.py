"""Reference reader for the Top Quark Tagging Reference Dataset (Zenodo 2603256).

The files are pandas 0.15.2 'frame_table' HDF5 stores written under Python 2, which current pandas cannot open.
This reader reads the attribute text with h5py and parses the column names with a regular expression (PyTables
would unpickle these attributes, so it is not used for them), and reads the rows with PyTables, which is needed for
the blosc filter. Nothing stored in the file is unpickled or executed.

Layout of /table/table (one row per jet):
  index           int64          row key written by the producers (not used as an id by this task)
  values_block_0  float32[804]   E_i, PX_i, PY_i, PZ_i for i = 0..199 (constituents, GeV, pT-ordered, zero-padded),
                                 followed by truthE, truthPX, truthPY, truthPZ (FORBIDDEN, see task.md section 4)
  values_block_1  int64[2]       ttv (0 train, 1 test, 2 validation in this release), is_signal_new (label)
"""
import re

import h5py
import numpy as np
import tables

SPLITS = ("train", "val", "test")


def column_names(path):
    out = {}
    with h5py.File(path, "r") as f:
        a = dict(f["table/table"].attrs)
    for blk in ("values_block_0", "values_block_1"):
        raw = a[blk + "_kind"]
        raw = raw.decode() if isinstance(raw, bytes) else str(raw)
        out[blk] = re.findall(r"S'([^']*)'", raw)
    return out


def load(path, start=0, stop=None, n_const=200, with_forbidden=False):
    """Return dict with p4 float32[N, n_const, 4] (E, px, py, pz), label int8[N], and optionally forbidden fields."""
    names = column_names(path)
    with tables.open_file(path, "r") as f:
        rows = f.root.table.table.read(start, stop)
    v0 = rows["values_block_0"]
    v1 = rows["values_block_1"]
    n0 = names["values_block_0"]
    n1 = names["values_block_1"]
    assert n0[:4] == ["E_0", "PX_0", "PY_0", "PZ_0"] and len(n0) == v0.shape[1], n0[-6:]
    p4 = v0[:, : 4 * 200].reshape(-1, 200, 4)[:, :n_const].astype(np.float32)
    out = {"p4": p4, "label": v1[:, n1.index("is_signal_new")].astype(np.int8)}
    if with_forbidden:
        out["truth_p4"] = v0[:, 4 * 200:]
        out["truth_names"] = n0[4 * 200:]
        out["ttv"] = v1[:, n1.index("ttv")]
        out["index"] = rows["index"]
    return out


def n_rows(path):
    with tables.open_file(path, "r") as f:
        return f.root.table.table.nrows
