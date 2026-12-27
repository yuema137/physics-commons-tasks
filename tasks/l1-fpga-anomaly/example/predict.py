"""Write a submission folder with the example network, or with the HT code as score (hardware test case).
The declared hardware seed follows from the scores on the choice part (SCORING.md, section 7).

  python -I example/predict.py DATA_DIR OUT_DIR MODEL.json [MODEL.json ...]
  python -I example/predict.py DATA_DIR OUT_DIR HT
"""
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, ".."))
from check import choice_value, data_reader, declared_seed, needed
from l1data import INDEX, load, write_column
import net

data, out, ht = sys.argv[1], sys.argv[2], sys.argv[3:] == ["HT"]
if ht:
    models = {0: lambda X: X[:, INDEX["HT.Et"]].astype("<u2")}
else:
    paths = {net.load(p)["seed"]: p for p in sys.argv[3:]}
    models = {k: (lambda X, m=net.load(p): net.score(m, X)) for k, p in paths.items()}
values = []
for k, f in models.items():
    column = {}
    d = os.path.join(out, "seed%d" % k)
    os.makedirs(d, exist_ok=True)
    for part, s in needed():
        column[part, s] = f(load(data, part, s)[0])
        write_column(os.path.join(d, "%s_%s.npy" % (part, s)), column[part, s])
    values.append(choice_value(lambda part, s: column[part, s].astype("int64"), data_reader(data)))
    if not ht:
        shutil.copy(paths[k], os.path.join(d, "model.json"))
if ht:                                  # a method that is not the network of section 8 supplies a program
    os.makedirs(os.path.join(out, "model"), exist_ok=True)
    with open(os.path.join(out, "model", "predict.py"), "w") as f:
        f.write("import sys\nimport numpy as np\nX = np.load(sys.argv[2])\nnp.save(sys.argv[3], X[:, 141].astype(\"<u2\"))      # column 141 is HT.Et\n")
declared = declared_seed(list(models), values)
method = "released HT code" if ht else "example integer network 46-32-16-1"
json.dump({"method": method, "deterministic": ht, "seeds": list(models),
           "test_evaluations": len(models), "models_trained": 0 if ht else len(models), "compute": "laptop CPU, minutes",
           "public_material": "example of the task package", "hardware_seed": declared,
           "architecture": "none, one input field" if ht else "46-32-16-1, 8-bit weights, 8-bit activations, 16-bit score"},
          open(os.path.join(out, "manifest.json"), "w"), indent=1)
with open(os.path.join(out, "statement.md"), "w") as f:
    f.write("""# Signed statement
## Method
%s. %s
## Hardware seed
%d, given by the rule of SCORING.md, section 7, from the scores on the choice part.
## What was tried
%s
## Artefact checks and results
See task.md, sections 5 and 8.
## Public material
This is the example of the task package.
## Evaluations of the test part
Once for each seed.
## Signature
Package example, written by example/predict.py.
""" % (method, "Score = HT.Et. No training." if ht else "Trained on simulated signals against simulated zero bias (V = 0, fit rows).", declared,
       "Only this score." if ht else "Only this method; %d seeds." % len(models)))
print("written %s, declared seed %d" % (out, declared))
