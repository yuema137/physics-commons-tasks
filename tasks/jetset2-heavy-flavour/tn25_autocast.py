"""Rerun the public TN25-86M checkpoint in the mixed bfloat16 precision of its training configuration, and compare with the released scores.

  python tn25_autocast.py get    --files tn25                                                # 344 MB and 0.2 MB, checked by SHA-256
  python tn25_autocast.py run    --files tn25 --out rerun_bf16 --rows 0:1000000 --device cuda # resumable, blocks of 10,000 jets
  python tn25_autocast.py report --out rerun_bf16

--precision float32 runs the same network without autocast. The released scores define the reference, whatever the result (task.md, section 10).
The layers come from the released package salt-ml 0.13.0 (MIT licence), the version named by ATLAS. Only its files for the encoder and the dense
layers are loaded, so its other requirements are not needed. The checkpoint is read without running code from it."""
import argparse
import hashlib
import json
import os
import sys
import time
import types
import zipfile

import numpy as np
import requests

import tn25_rerun as T
from remote import add_options, limit, open_file, temporary

FILES = {"TN25-86M.ckpt": (T.URL.replace(".onnx", ".ckpt"), "984dc8765cd0b97083a7b96c8d5596ff108564c635dac499b4278d09a7668974"),
         "salt_ml-0.13.0-py3-none-any.whl": ("https://files.pythonhosted.org/packages/03/89/7121f88eaeeefc8ef1f4dcb06a1c9f162b215256f6ae4b00546916f5bc55/"
                                             "salt_ml-0.13.0-py3-none-any.whl", "c365ad0622bb01b0c945933ef457464b586c1a77307360430e6aa7b0cdf9278c")}
BLOCK = 10_000
INPUTS = ("tracks", "flows", "electrons")


def digest(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def get(d):
    os.makedirs(d, exist_ok=True)
    for name, (url, sha) in FILES.items():
        path = os.path.join(d, name)
        if not os.path.exists(path):
            with requests.get(url, stream=True, timeout=60) as r:
                r.raise_for_status()
                with open(path + ".part", "wb") as f:
                    for b in r.iter_content(1 << 20):
                        f.write(b)
            os.replace(path + ".part", path)
        if digest(path) != sha:
            raise SystemExit(f"{path}: wrong SHA-256; delete it and repeat")
    print("files complete, SHA-256 matches")


def salt_modules(wheel):
    """Loads five files of the package from the wheel, without importing the package itself."""
    z = zipfile.ZipFile(wheel)
    for n in ("salt", "salt.models", "salt.utils"):
        m = sys.modules[n] = types.ModuleType(n)
        m.__path__ = []
    out = {}
    for n in ("salt.stypes", "salt.utils.tensor_utils", "salt.models.layernorm", "salt.models.attention", "salt.models.transformer", "salt.models.dense"):
        m = sys.modules[n] = types.ModuleType(n)
        setattr(sys.modules[n.rsplit(".", 1)[0]], n.rsplit(".", 1)[1], m)
        exec(compile(z.read(n.replace(".", "/") + ".py"), n, "exec"), m.__dict__)
        out[n.rsplit(".", 1)[1]] = m
    return out


def weights(path):
    """Tensors of the checkpoint. Every class that torch does not trust is replaced by an empty one."""
    import torch
    from torch.serialization import get_unsafe_globals_in_checkpoint, safe_globals

    def stub(name):
        return type(name.rsplit(".", 1)[1], (), {"__init__": lambda s, *a, **k: None, "__setstate__": lambda s, d: None}), name
    with safe_globals([stub(n) for n in get_unsafe_globals_in_checkpoint(path)]):
        return torch.load(path, map_location="cpu", weights_only=True)["state_dict"]


def build(d):
    import torch
    M = salt_modules(os.path.join(d, "salt_ml-0.13.0-py3-none-any.whl"))
    sd = weights(os.path.join(d, "TN25-86M.ckpt"))
    names = {k: i for i, k in enumerate(INPUTS)}

    class Net(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.init = torch.nn.ModuleList([M["dense"].Dense(len(T.VARS[k]) + 2, 1024, [512], activation="SiLU") for k in INPUTS])
            self.encoder = M["transformer"].Transformer(num_layers=8, embed_dim=1024, out_dim=256, norm="RMSNorm", attn_type="torch-meff", num_registers=8, norm_type="hybrid",
                                                        dense_kwargs={"activation": "SiLU", "gated": True}, attn_kwargs={"num_heads": 8})
            self.gate = torch.nn.Linear(256, 1)
            self.head = M["dense"].Dense(256, 6, [128, 64, 32], activation="SiLU")
            for k in ("jets",) + INPUTS:
                self.register_buffer("means_" + k, sd[f"norm.{k}_means"])
                self.register_buffer("stds_" + k, sd[f"norm.{k}_stds"])

        def forward(self, x, pad):
            x = {k: (v - getattr(self, "means_" + k)) / getattr(self, "stds_" + k) for k, v in x.items()}
            e = {k: self.init[i](torch.cat([x["jets"][:, None].expand(-1, x[k].shape[1], -1), x[k]], -1)) for k, i in names.items()}
            e, mask = self.encoder(e, pad_mask=dict(pad))
            mask = torch.cat(list(mask.values()), 1)[..., None]
            w = self.gate(e).masked_fill(mask, -torch.inf).softmax(1).masked_fill(mask, 0)
            return self.head((e * w).sum(1))
    new = {}
    for k, v in sd.items():
        p = k.split(".")
        if p[0] == "norm":
            new[f"{p[1].split('_')[1]}_{p[1].split('_')[0]}"] = v
        elif k.startswith("model.init_nets."):
            new[f"init.{p[2]}." + ".".join(p[4:])] = v
        elif k.startswith("model.encoder."):
            new[k[6:]] = v
        elif k.startswith("model.pool_net.gate_nn."):
            new["gate." + p[-1]] = v
        elif k.startswith("model.tasks.0.net."):
            new["head." + ".".join(p[4:])] = v
        elif not k.startswith("model.tasks."):
            raise SystemExit(f"unknown tensor {k}")
    net = Net()
    net.load_state_dict(new, strict=True)
    return net.eval()


def batch(x, a, b, device):
    import torch
    out, pad = {}, {}
    for k, v in T.VARS.items():
        q = x[k][a:b]
        z = np.nan_to_num(np.stack([q[c].astype(np.float32) for c in v], -1), nan=0.0, posinf=0.0, neginf=0.0)
        if k != "jets":
            miss = ~q["valid"].astype(bool)
            z[miss] = 0
            pad[k] = torch.from_numpy(miss).to(device)
        out[k] = torch.from_numpy(z).to(device)
    return out, pad


def run(a):
    import torch
    lo, hi = map(int, a.rows.split(":"))
    if lo % BLOCK or hi <= lo:
        raise SystemExit(f"--rows A:B needs A < B and A a multiple of {BLOCK}")
    if a.device.startswith("cuda") and not torch.cuda.is_available():
        raise SystemExit("PyTorch finds no CUDA device; install a CUDA build of PyTorch or use --device cpu")
    get(a.files)
    os.makedirs(a.out, exist_ok=True)
    note = {"file": a.file, "precision": a.precision, "device": a.device.split(":")[0], "batch": a.batch}
    path = os.path.join(a.out, "settings.json")
    if os.path.exists(path) and json.load(open(path)) != note:
        raise SystemExit(f"{a.out} belongs to a run with other settings; choose another --out")
    json.dump(note, open(path, "w"))
    net = build(a.files).to(a.device)
    f, reader = open_file(a.source, a.file)
    tag = os.path.basename(a.file)[:-3]
    jobs = [(s, min(s + BLOCK, hi), os.path.join(a.out, f"{tag}_{s:09d}_{min(s + BLOCK, hi):09d}.npz")) for s in range(lo, hi, BLOCK)]
    jobs = [j for j in jobs if not os.path.exists(j[2])]
    print(f"{len(jobs)} blocks to do", flush=True)
    if not jobs:
        return
    a0, b0 = jobs[0][0], jobs[-1][1]
    rel = np.stack([reader(f"TN25-86M_{c}")(a0, b0) for c in T.COLS], 1).astype(np.float32)
    for s, e, dst in jobs:
        x = {k: reader(k)(s, e, v + (["valid"] if k != "jets" else ["flavour_label", "absEta_btagJes"])) for k, v in T.VARS.items()}
        t, out = time.time(), []
        with torch.inference_mode(), torch.autocast(a.device.split(":")[0], dtype=torch.bfloat16, enabled=a.precision == "bfloat16"):
            for i in range(0, e - s, a.batch):
                q = torch.softmax(net(*batch(x, i, min(i + a.batch, e - s), a.device)).double(), -1)
                out.append(torch.stack([q[:, 0], q[:, 1], q[:, CLASS_LIGHT].sum(1), q[:, CLASS_TAU]], 1).float().cpu().numpy())
        dt, j = time.time() - t, x["jets"]
        tmp = temporary(dst, ".npz")
        np.savez(tmp, rerun=np.concatenate(out), released=rel[s - a0:e - a0], flav=j["flavour_label"], pt=j["pt_btagJes"], abseta=j["absEta_btagJes"],
                 electrons=x["electrons"]["valid"].sum(1), seconds=dt)
        os.replace(tmp, dst)
        print(f"{os.path.basename(dst)}: {dt:.1f} s", flush=True)


CLASS_LIGHT, CLASS_TAU = [2, 4, 5], 3                                     # order of the six outputs; confirmed against the ONNX file


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["get", "run", "report"])
    ap.add_argument("--files", default="tn25", help="directory for the checkpoint and the wheel")
    add_options(ap)
    ap.add_argument("--file", default="test/ttbar/pp_output_test_ttbar_0.h5")
    ap.add_argument("--rows", default="0:10000")
    ap.add_argument("--out", default="rerun_bf16")
    ap.add_argument("--batch", type=int, default=1000)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--precision", choices=["bfloat16", "float32"], default="bfloat16")
    a = ap.parse_args()
    limit(a.connections)
    {"get": lambda x: get(x.files), "run": run, "report": T.report}[a.step](a)
