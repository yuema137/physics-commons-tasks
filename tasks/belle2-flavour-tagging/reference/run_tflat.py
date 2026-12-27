"""Train the section 10 reference with the public TFlaT code and write its predictions in the format of this task.

  python reference/run_tflat.py --data data/full --work runs/standard --out submission/x --prefix reference --seeds 1 2 3

Steps, for each seed: fetch the public code at the pinned commit (SHA-256 checked), add the seed line, train with the public trainer,
load the weights with the best validation loss, predict the test file, write <prefix>_seed<k>.parquet with qr = 2 p - 1. The manifest
is written too (--prefix predictions), or its "reference" entry is filled in (--prefix reference).

  --networks M        average M networks per seed (matched reference of an M-network submission); also writes single_seed<k>_net<m>
  --budget B          training events per seed of the submission; networks with less than B/M events are trained again for longer
  --smoke             a few steps on a few thousand events, to test the installation. The result means nothing
  --allow-cpu         go on if TensorFlow finds no GPU; without it the script stops, also with --smoke
After an interruption run the same command again: finished networks are kept, and the current one continues after its last complete
epoch. Different seeds may run at the same time with the same --work and --out, but never the same seed twice.
"""
import argparse
import csv
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import urllib.request
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpu  # noqa: E402
sys.path.pop(0)

COMMIT = "e11fa078193fd9b695d179bbf32685bb31b8bbf9"
SOURCE = f"https://raw.githubusercontent.com/BenjaminSchwenker/tflat/{COMMIT}/"
FILES = {
    "utils.py": "595290bb6647cce6692875c97e49b61bf68246a483ba638edf4ccef33e8b4436",
    "config.yaml": "0ebe34e6b13f955f9d157cc16717fd6da12893b278557ee072a654928044af29",
    "model.py": "ef0c835a40543c0b2b54795516fb4f305cfcb20f91ae875f820be7d1a4eda45f",
    "trainer.py": "dce5a433429d9acbf3b408c2bc45a15a381b38eb4b354503c3329c2826f73436",
    "fitter.py": "cbab3dc6fb6507bd14072400e2bebed8a37806f3dd870ecb2bcbb831f3fc01ea",
    "evaluate.py": "6f6edbfd1d0e811a9dbb7868bebae1b5694147b0dbe6f419daaa2afa7d831cd6",
    "LICENSE": "daaffe0ecd676c16567810ca640e097768820bd206045665dd79d0ed198065b9",
}
# (file, text in the public code, replacement). The first is the seed of section 10; the others log each epoch
# and make an interrupted training continue (resume.py).
PATCHES = [
    ("trainer.py", "        model = get_tflat_model(", "        keras.utils.set_random_seed(int(os.environ['TFLAT_SEED']))\n        model = get_tflat_model("),
    ("fitter.py", "    callbacks.append(model_checkpoint_callback)\n",
     "    callbacks.append(model_checkpoint_callback)\n"
     "    from resume import Resume\n"
     "    state = Resume(callbacks[0], model_checkpoint_callback, config['epochs'])\n"
     "    state.restore(model)\n"
     "    callbacks += [keras.callbacks.CSVLogger('curves.csv', append=True), state]\n"),
    # the public trainer deletes the best checkpoint at the start; keep it when continuing
    ("trainer.py", "        if os.path.isfile(checkpoint_filepath):", "        if os.path.isfile(checkpoint_filepath) and not os.path.exists('state.json'):"),
    ("fitter.py", "        epochs=config['epochs'],\n", "        epochs=config['epochs'],\n        initial_epoch=state.first_epoch,\n"),
]
ROWS = {"training": 9795199, "validation": 1000001, "test": 1000000}
TRAIN, VALIDATION, TEST = (f"TFlaT_{k}_samples.parquet" for k in ("training", "validation", "test"))


def unique(path):
    """A new name next to path, for a file that then replaces path. Process numbers are not enough: in containers they are often equal."""
    return f"{path}.{uuid.uuid4().hex}.new"


def fetch(folder):
    """The public files, unchanged."""
    os.makedirs(folder, exist_ok=True)
    for name, sha in FILES.items():
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            with urllib.request.urlopen(SOURCE + name, timeout=60) as r:
                data = r.read()
            if hashlib.sha256(data).hexdigest() != sha:
                sys.exit(f"{name}: SHA-256 differs from the pinned one")
            new = unique(path)
            with open(new, "wb") as f:
                f.write(data)
            os.replace(new, path)  # safe if several runs start at once
        elif hashlib.sha256(open(path, "rb").read()).hexdigest() != sha:
            sys.exit(f"{path} was changed; delete it and run again")


def edit_config(text, changes):
    for key, value in changes.items():
        lines = text.split("\n")
        hit = [i for i, line in enumerate(lines) if line.startswith(key + ":")]
        assert len(hit) == 1, key
        lines[hit[0]] = f"{key}: {value}"
        text = "\n".join(lines)
    return text


def write_json(path, value):
    new = unique(path)
    with open(new, "w", encoding="utf-8") as f:
        json.dump(value, f, indent=1)
    os.replace(new, path)


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def rows(data):
    import pyarrow.parquet as pq
    return {k: pq.ParquetFile(os.path.join(data, f"TFlaT_{k}_samples.parquet")).metadata.num_rows for k in ROWS}


def train(public, folder, seed, data, changes):
    """One network. Continues an interrupted run; does nothing if the folder already holds a finished one. Returns a summary."""
    identity = {"commit": COMMIT, "seed": seed, "config_changes": changes, "rows": rows(data)}
    where = {"data_folder": os.path.abspath(data)}  # recorded, not compared: the data may be moved
    ident, done, state = (os.path.join(folder, k) for k in ("identity.json", "summary.json", "state.json"))
    if os.path.exists(ident):
        if {k: v for k, v in read_json(ident).items() if k in identity} != identity:
            sys.exit(f"{folder} holds a different run ({read_json(ident)}); use another --work folder")
    elif os.path.isdir(folder) and os.listdir(folder):
        sys.exit(f"{folder} is not empty and not a run of this script")
    os.makedirs(os.path.join(folder, "ckpt"), exist_ok=True)
    write_json(ident, {**identity, **where})
    if os.path.exists(done):
        return read_json(done)
    for name in FILES:
        with open(os.path.join(public, name), encoding="utf-8") as f:
            text = f.read()
        for target, old, new in PATCHES:
            if target == name:
                assert text.count(old) == 1, f"{name}: the line to change was not found"
                text = text.replace(old, new)
        if name == "config.yaml":
            text = edit_config(text, changes)
        with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
            f.write(text)
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "resume.py"), folder)
    curves = os.path.join(folder, "curves.csv")
    if not os.path.exists(state) and os.path.exists(curves):
        os.remove(curves)  # stopped before the end of the first epoch
    if not (os.path.exists(state) and read_json(state)["finished"]):
        env = dict(gpu.environment(), TFLAT_SEED=str(seed), KERAS_BACKEND="tensorflow")
        command = [sys.executable, "trainer.py", "--train_input", os.path.abspath(os.path.join(data, TRAIN)),
                   "--val_input", os.path.abspath(os.path.join(data, VALIDATION))]
        code = subprocess.run(command, cwd=folder, env=env).returncode
        if code:
            sys.exit(f"{folder}: training stopped (exit code {code}). Run the same command again to continue.")
    import yaml
    with open(os.path.join(folder, "config.yaml")) as f:
        config = yaml.full_load(f)
    steps = identity["rows"]["training"] // config["batch_size"]
    with open(curves, newline="") as f:
        epoch = {int(r["epoch"]): (float(r["loss"]), float(r["val_loss"])) for r in csv.DictReader(f)}  # the last line of an epoch counts
    curve = [epoch[i] for i in range(len(epoch))]
    best = min(range(len(curve)), key=lambda i: curve[i][1])
    out = {"seed": seed, "epochs": len(curve), "steps_per_epoch": steps, "steps": steps * len(curve),
           "events": steps * len(curve) * config["batch_size"], "stopped_early": len(curve) < config["epochs"],
           "best_epoch": best + 1, "best_step": steps * (best + 1), "best_validation_loss": curve[best][1],
           "train_loss": [c[0] for c in curve], "validation_loss": [c[1] for c in curve], "config_changes": changes, "rows": identity["rows"], **where}
    write_json(done, out)
    return out


def predict(folder, path):
    """p(B0) in float64 from the checkpoint with the best validation loss. The label and index columns are not read."""
    import keras
    import numpy as np
    import pyarrow.parquet as pq
    import yaml
    sys.path.insert(0, folder)
    import model as _public_model  # noqa: F401  registers the custom layers
    import utils
    sys.path.pop(0)
    with open(os.path.join(folder, "config.yaml")) as f:
        c = yaml.full_load(f)
    n = c["parameters"]
    names = utils.get_variables("pi+:tflat", "p", c["trk_variable_list"], n["num_trk"])
    names += utils.get_variables("gamma:tflat", "p", c["ecl_variable_list"], n["num_ecl"])
    names += utils.get_variables("pi+:tflat", "p", c["roe_variable_list"], n["num_roe"])
    net = keras.models.load_model(os.path.join(folder, "ckpt", "checkpoint.model.keras"))
    f, out = pq.ParquetFile(path), []
    for g in range(f.num_row_groups):
        t = f.read_row_group(g, columns=names)
        x = np.stack([t[k].to_numpy() for k in names], 1)
        out.append(np.asarray(net.predict(x, batch_size=4096, verbose=0)).astype(np.float64).ravel())
    return np.concatenate(out)


def in_new_process(folder, path):
    """predict() in its own process, which frees the GPU for the next training. The result is kept next to the network."""
    import numpy as np
    out = os.path.join(folder, "p_" + os.path.basename(path) + ".npy")
    if not os.path.exists(out):
        code = "import sys; sys.path.insert(0, sys.argv[1]); import numpy as np, os, run_tflat as r; " \
               "np.save(sys.argv[4] + '.new.npy', r.predict(sys.argv[2], sys.argv[3])); os.replace(sys.argv[4] + '.new.npy', sys.argv[4])"
        subprocess.run([sys.executable, "-c", code, os.path.dirname(os.path.abspath(__file__)), os.path.abspath(folder),
                        os.path.abspath(path), os.path.abspath(out)], check=True, env=gpu.environment())
    return np.load(out)


def write(path, p):
    import numpy as np
    import pyarrow as pa
    import pyarrow.parquet as pq
    new = unique(path)
    pq.write_table(pa.table({"row": pa.array(np.arange(len(p)), pa.int64()), "qr": pa.array(2 * p - 1, pa.float64())}), new)
    os.replace(new, path)


def score(path, p):
    """eps on the validation file, for the training record. The test labels are never read; only check.py scores the test file."""
    import numpy as np
    import pyarrow.parquet as pq
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import check
    sys.path.pop(0)
    y = pq.read_table(path, columns=["qrCombined"])["qrCombined"].to_numpy()
    z = np.zeros(len(y), int)
    return check.Run(2 * p - 1, y, z, z).value("eps")


def write_manifest(folder, prefix, declared):
    """predictions: a new manifest. reference: fill in the "reference" entry of the manifest in the folder, if there is one.
    The SHA-256 of all prediction files in the folder are written too."""
    path = os.path.join(folder, "manifest.json")
    if prefix == "predictions":
        old = read_json(path) if os.path.exists(path) else {}
        man = {"fit_files": [TRAIN], "choose_files": [VALIDATION], "outside_information": [], "recipe_only": False,
               "test_evaluations": 1, "submission": declared, "reference": old.get("reference"), "eps_without_id_columns": None,
               "cost": {"parameters_trainable": 2301131 * declared["networks_per_seed"],
                        "parameters_non_trainable": 1610 * declared["networks_per_seed"]}}
    elif os.path.exists(path):
        man = {**read_json(path), "reference": declared}
    else:
        print(f'no manifest.json in {folder}; add this entry to yours:\n"reference": {json.dumps(declared)}')
        return
    man["sha256"] = {}
    for name in sorted(os.listdir(folder)):
        if name.endswith(".parquet"):
            with open(os.path.join(folder, name), "rb") as f:
                man["sha256"][name] = hashlib.file_digest(f, "sha256").hexdigest()
    write_json(path, man)
    print(f"wrote {path}")


def small_files(data, folder, group=2048, groups=2):
    import pyarrow.parquet as pq
    os.makedirs(folder, exist_ok=True)
    for name in (TRAIN, VALIDATION, TEST):
        t = pq.ParquetFile(os.path.join(data, name)).read_row_group(0).slice(0, group * groups)
        new = unique(os.path.join(folder, name))
        pq.write_table(t, new, row_group_size=group)
        os.replace(new, os.path.join(folder, name))
    return folder


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--work", required=True, help="training folders")
    ap.add_argument("--out", required=True, help="folder for the prediction files")
    ap.add_argument("--prefix", choices=["predictions", "reference"], default="reference")
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3])
    ap.add_argument("--networks", type=int, default=1)
    ap.add_argument("--budget", type=int, default=0)
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--allow-cpu", action="store_true")
    a = ap.parse_args()
    if len(set(a.seeds)) != len(a.seeds) or min(a.seeds) < 1 or a.networks < 1:
        sys.exit("--seeds must be different positive integers and --networks at least 1")
    gpus = gpu.require(a.allow_cpu)
    if not a.smoke and rows(a.data) != ROWS:
        print(f"WARNING: these are not the full official files ({rows(a.data)}); the result is not a reference", flush=True)
    changes = {"epochs": 2} if a.smoke else {}
    if a.smoke:
        a.data = small_files(a.data, os.path.join(a.work, "small_data"))
    public = os.path.join(a.work, "public_code")
    fetch(public)
    os.makedirs(a.out, exist_ok=True)
    M, log = a.networks, {}
    test, val = os.path.join(a.data, TEST), os.path.join(a.data, VALIDATION)
    for k in a.seeds:
        total, used = 0, 0
        for m in range(1, M + 1):
            seed = (k - 1) * M + m
            folder = os.path.join(a.work, f"net{seed}")
            info = [train(public, folder, seed, a.data, changes)]
            pick = folder
            if info[0]["events"] * M < a.budget:
                S = math.ceil(a.budget / (512 * M))
                epochs = math.ceil(S / info[0]["steps_per_epoch"])
                more = {"epochs": epochs, "patience": epochs + 1, "decay_steps": max(2000000, S)}
                longer = folder + f"_steps{S}"
                info.append(train(public, longer, seed, a.data, more))
                if info[1]["best_validation_loss"] < info[0]["best_validation_loss"]:
                    pick = longer
            single = in_new_process(pick, test)
            if M > 1:
                write(os.path.join(a.out, f"single_seed{k}_net{m}.parquet"), single)
            used += info[-1]["events"]
            total = total + single / M
            log[f"seed{k}_net{m}"] = {"chosen": os.path.basename(pick), "runs": info,
                                       "eps_validation": score(val, in_new_process(pick, val))}
        write(os.path.join(a.out, f"{a.prefix}_seed{k}.parquet"), total)
        log[f"seed{k}_training_events"] = used
        print(f"seed {k}: wrote {a.prefix}_seed{k}.parquet, {used} training events", flush=True)
    write_json(os.path.join(a.out, f"{a.prefix}_training.json"), log)
    write_manifest(a.out, a.prefix, {"networks_per_seed": M, "training_events_per_seed": (min if a.prefix == "reference" else max)(
        log[f"seed{k}_training_events"] for k in a.seeds)})
    if a.smoke:
        print(f"SMOKE TEST: the installation works on {'the GPU' if gpus else 'the CPU only'}; the predictions mean nothing")


if __name__ == "__main__":
    main()
