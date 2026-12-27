"""One program from hits to tracks for each of the two public methods of arXiv:2612.25133, for example/time_it.py and run_finder.py.

The public code has separate tools for the stages. This program calls the same models and builders in one process.
README.md in this directory: how to install it, what was checked, and what was not.

init(artifact_dir) reads artifact_dir/config.json (make_config.py writes it):
  method      "knn" (GraphMF-kNN with its hit filter) or "gnn" (GNN + FastWalkthrough)
  precision   "bf16" for knn; "tf32" or "fp32" for gnn
  hit_order   see ORDERS; default "given". Every order uses allowed inputs only
  map, checkpoint, and for knn filter, calibration: paths in the public model directory
predict(events) takes the allowed input columns and returns, per event, a list of hit-index arrays, best first.

No truth is read. The public graph builder drops hits whose particle is missing from the truth table (1 to 16 hits in about 1%
of the events); this program keeps them, because a method cannot know them.
Stages are timed when TIMES is a list: each stage then ends with torch.cuda.synchronize().
"""
import json
import os
import sys
import time

import numpy as np

import torch
import pymmg
from numba import njit

M = {}
TIMES = None


def stage(row, name, t):
    if TIMES is not None:
        torch.cuda.synchronize()
        now = time.perf_counter()
        row[name] = row.get(name, 0.0) + 1000 * (now - t)
        return now
    return t


@njit(cache=True)
def _flatten(tracks):
    n = 0
    for t in tracks:
        n += len(t)
    flat, off = np.empty(n, np.int64), np.empty(len(tracks) + 1, np.int64)
    off[0] = k = 0
    for i in range(len(tracks)):
        for x in tracks[i]:
            flat[k] = x
            k += 1
        off[i + 1] = k
    return flat, off


def _sensor(ev, *inner):
    return np.lexsort([*inner, ev["surface_id"], ev["layer_id"], ev["volume_id"]])


def _distance2(ev):
    return sum(ev[c].astype(np.float64) ** 2 for c in "xyz")


ORDERS = {                                                      # position of the hits in the arrays that the networks see
    "given": None,                                              # as in the input file: random
    "sensor": lambda ev: _sensor(ev),                           # by volume, layer, surface
    "sensor_dist": lambda ev: _sensor(ev, _distance2(ev)),      # then by distance from the origin
    "sensor_phi": lambda ev: _sensor(ev, np.arctan2(ev["y"], ev["x"])),
    "sensor_xyz": lambda ev: _sensor(ev, ev["z"], ev["y"], ev["x"]),
    "dist": lambda ev: np.argsort(_distance2(ev), kind="stable"),
    "phi": lambda ev: np.argsort(np.arctan2(ev["y"], ev["x"]), kind="stable"),
}


def init(artifact_dir):
    cfg = json.load(open(os.path.join(artifact_dir, "config.json")))
    M["cfg"], M["order"] = cfg, ORDERS[cfg.get("hit_order", "given")]
    torch.set_num_threads(16)
    torch.set_grad_enabled(False)
    torch.set_float32_matmul_precision("highest")
    torch.backends.cuda.matmul.allow_tf32 = torch.backends.cudnn.allow_tf32 = cfg["precision"] != "fp32"
    M["dtype"] = torch.bfloat16 if cfg["precision"] == "bf16" else None
    torch._dynamo.config.cache_size_limit = 64
    torch._inductor.config.triton.max_tiles = 2
    from ml_tracking.experiments.colliderml.pilot.data import graph_build
    M["covered"] = torch.from_numpy(graph_build.covered_modules(cfg["map"] + ".triplets.root"))
    M["mmg"] = pymmg.GraphBuilder(cfg["map"], device=0, nb_blocks=512)
    (init_gnn if cfg["method"] == "gnn" else init_knn)(cfg)


def candidate_edges(ev):
    """Module-map edges, as ModuleMapEdges of the public code. Returns a CPU tensor (2, edges)."""
    module = torch.from_numpy((ev["volume_id"].astype(np.int64) << 48) | (ev["layer_id"].astype(np.int64) << 32) | ev["surface_id"].astype(np.int64))
    # torch.isin would sort all hits; the map's modules are sorted, so look each hit up
    at = torch.searchsorted(M["covered"], module).clamp_(max=len(M["covered"]) - 1)
    pos = torch.nonzero(M["covered"][at] == module, as_tuple=True)[0]
    x, y, z = (torch.from_numpy(ev[c])[pos].contiguous() for c in "xyz")
    e = M["mmg"].build_edge_index(hit_id=pos, hit_module_id=module[pos], hit_x=x, hit_y=y, hit_z=z, nb_hits=len(pos))
    return pos, e


def to_gpu(ev, pos, edges):
    x, y, z = (torch.from_numpy(ev[c]).cuda() for c in "xyz")
    return x, y, z, pos.cuda()[edges.cuda()]


# --- GNN + FastWalkthrough --------------------------------------------------------------------------------------------
def init_gnn(cfg):
    from acorn.stages.edge_classifier.models.interaction_gnn import InteractionGNN2
    from acorn.stages.track_building.models import cc_and_walk_utils, fast_walkthrough_utils
    from acorn.stages.track_building.models.fast_walkthrough import FastWalkthrough
    from acorn.utils.loading_utils import handle_edge_features, handle_node_features
    state = torch.load(cfg["checkpoint"], map_location="cpu", weights_only=True)
    h = dict(state["hyper_parameters"])
    h["checkpointing"] = False
    assert not h.get("hard_cuts")
    model = InteractionGNN2(h)
    model.load_state_dict(state["state_dict"], strict=True)
    model = model.cuda().eval()
    M["gnn"] = torch.compile(model, dynamic=True) if cfg.get("compile", True) else model
    M["h"], M["features"] = h, (handle_node_features, handle_edge_features)
    M["walk"] = FastWalkthrough(dict(use_gpu=True, cc_backend="custom_cuda", score_cut_cc=0.075, walk_mode=2, reuse_hits=False,
                                     lookback=True, score_cut_walk={"min": 0.2, "add": 0.6}))


def predict_gnn(ev, row):
    from torch_geometric.data import Data
    t = time.perf_counter()
    pos, edges = candidate_edges(ev)
    t = stage(row, "graph", t)
    x, y, z, edge_index = to_gpu(ev, pos, edges)
    n, h = len(x), M["h"]
    r = torch.sqrt(x * x + y * y)
    g = Data(edge_index=edge_index, num_nodes=n, hit_x=x, hit_z=z, hit_r=r, hit_phi=torch.atan2(y, x),
             hit_eta=-torch.log(torch.tan(torch.atan2(r, z) / 2)))
    node, edge = M["features"]
    node(g, h["node_features"])
    for name, s in zip(h["node_features"], h["node_scales"]):
        g[name] = g[name] / s
    edge(g, h["edge_features"], phi_scale=1.0)
    batch = Data(edge_index=edge_index, num_nodes=n, **{k: g[k] for k in h["node_features"] + h["edge_features"]})
    t = stage(row, "transfer and features", t)
    with torch.autocast("cuda", enabled=M["dtype"] is not None, dtype=M["dtype"] or torch.bfloat16):
        scores = M["gnn"](batch).float().sigmoid()
    t = stage(row, "network", t)
    s = Data(edge_index=edge_index, hit_id=torch.arange(n, device="cuda"), hit_x=x, hit_r=r, hit_z=z, num_nodes=n, edge_scores=scores)
    found = M["walk"].build_candidates(s)
    t = stage(row, "track building", t)
    out = []
    cc = found["cc"]
    if len(cc):
        hits, counts = cc.grouped_hit_ids.cpu().numpy(), cc.counts.cpu().numpy()
        out += np.split(hits, np.cumsum(counts)[:-1])
    if len(found["walk"]):
        flat, off = _flatten(found["walk"])
        out += np.split(flat, off[1:-1])
    out = [k for k in out if len(k) >= 7]                       # both lists are free of shared hits: no duplicate to clean up
    out.sort(key=len, reverse=True)
    stage(row, "lists", t)
    return out


# --- GraphMF-kNN with its hit filter ------------------------------------------------------------------------------------
def init_knn(cfg):
    import scoring
    from ml_tracking.experiments.colliderml.inference_benchmark import AttentionPredictions
    from ml_tracking.experiments.colliderml.paper_model import filter_from_checkpoint
    from ml_tracking.experiments.colliderml.pilot.infer.checkpoint import load_model
    M["threshold"] = json.load(open(cfg["calibration"]))["threshold"]
    f = AttentionPredictions(filter_from_checkpoint(torch.load(cfg["filter"], map_location="cpu", weights_only=False)).eval(), "filter")
    k = AttentionPredictions(load_model(cfg["checkpoint"], "cpu")[0].eval(), "edgegeo")
    for name, m in (("filter", f), ("tracker", k)):
        m.cuda().eval()
        if cfg.get("compile", True):
            m.prepare_compilation()
        M[name] = m
    M["scoring"] = scoring


def hit_inputs(x, y, z, edge_index):
    x, y, z = x * 0.01, y * 0.01, z * 0.01
    r2 = x.square() + y.square()
    r = r2.sqrt()
    f = {"x": x, "y": y, "z": z, "r": r, "s": (r2 + z.square()).sqrt(), "phi": torch.atan2(y, x), "eta": torch.asinh(z / r.clamp_min(1e-8)),
         "u": x / r2.clamp_min(1e-8), "v": y / r2.clamp_min(1e-8)}
    out = {f"sihit_{k}": v.unsqueeze(0) for k, v in f.items()}
    out["sihit_valid"] = torch.ones((1, len(x)), dtype=torch.bool, device="cuda")
    out["graph_edge_index"] = edge_index
    return out


def predict_knn(ev, row):
    from ml_tracking.experiments.colliderml.prediction_writer import CanonicalPredictionWriter as W, shared_assignments
    t = time.perf_counter()
    pos, edges = candidate_edges(ev)
    t = stage(row, "graph", t)
    x, y, z, edge_index = to_gpu(ev, pos, edges)
    inputs = hit_inputs(x, y, z, edge_index)
    t = stage(row, "transfer and features", t)
    with torch._dynamo.config.patch(specialize_float=True), torch.autocast("cuda", dtype=torch.bfloat16):
        keep = torch.where(M["filter"](inputs)[0] >= M["threshold"])[0]
        t = stage(row, "filter", t)
        new = torch.full((len(x),), -1, dtype=torch.long, device="cuda")
        new[keep] = torch.arange(len(keep), device="cuda")
        e = new[edge_index]
        inputs = hit_inputs(x[keep], y[keep], z[keep], e[:, (e >= 0).all(dim=0)])
        t = stage(row, "transfer and features", t)
        pred = M["tracker"](inputs)
    obj, mask = W._find_probabilities(W._final_predictions(pred))
    t = stage(row, "network", t)
    hit, trk, _ = shared_assignments(obj[0].float(), mask[0].float(), 0.2, 0.5)
    hit, trk = keep[hit].cpu().numpy(), trk.cpu().numpy()       # sorted by track
    labels, start, n = np.unique(trk, return_index=True, return_counts=True)
    order = np.argsort(-n, kind="stable")
    rank = np.empty(len(n), dtype=np.int64)
    rank[order] = np.arange(1, len(n) + 1)
    kept = np.zeros(len(n), dtype=bool)
    kept[M["scoring"].clean_up(hit, np.repeat(np.arange(len(n)), n), rank, len(x))] = True
    out = [hit[start[k]:start[k] + n[k]] for k in order if kept[k]]
    stage(row, "lists", t)
    return out


def predict(events):
    f = predict_gnn if M["cfg"]["method"] == "gnn" else predict_knn
    out = []
    for ev in events:
        row, t = {}, time.perf_counter()
        order = M["order"](ev) if M["order"] else None
        if order is not None:
            ev = {c: v[order] if isinstance(v, np.ndarray) and len(v) == len(order) else v for c, v in ev.items()}
            stage(row, "hit order", t)
        tracks = f(ev, row)
        out.append(tracks if order is None else [order[k] for k in tracks])
        if TIMES is not None:
            TIMES.append(row)
    return out
