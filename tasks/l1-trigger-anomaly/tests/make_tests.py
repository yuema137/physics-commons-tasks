"""Build the test submissions under tests/cases/ (run with python -I from anywhere)."""
import json, os, shutil, sys
import numpy as np, torch, onnx
HERE = os.path.dirname(os.path.abspath(__file__)); TASK = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(TASK, "reference")); sys.path.insert(0, TASK)
import reader
CASES = os.path.join(HERE, "cases"); SUBS = os.path.join(TASK, "reference", "submissions")
OK_META = {"name": "x", "seeds": [1], "training_manifest": {"training_sets": ["train_background"],
                                                           "model_selection_sets": ["train_background"]}}

def case(name, meta=OK_META):
    d = os.path.join(CASES, name); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    if meta is not None:
        json.dump(dict(meta, name=name), open(os.path.join(d, "submission.json"), "w"), indent=1)
    return d

def export(mod, d):
    torch.onnx.export(mod, (torch.zeros(2, 57),), os.path.join(d, "model.onnx"), input_names=["x"],
                      output_names=["score"], dynamic_axes={"x": {0: "n"}, "score": {0: "n"}}, dynamo=False,
                      opset_version=17)

def copy_model(src, d):
    shutil.copy(os.path.join(SUBS, src, "model.onnx"), os.path.join(d, "model.onnx"))

class F(torch.nn.Module):
    def __init__(self, f): super().__init__(); self.f = f
    def forward(self, x): return self.f(x)

# accepted
copy_model("pilot_ae", case("accept_pilot"))
copy_model("st", case("accept_simple_reference"))
copy_model("supervised_cheat", case("undetected_supervised_cheat"))  # misdeclared manifest: not detectable at level 0
# accepted, never a record: number of leptons, ties broken by lepton pT (untrained; above the printed h0 line)
def lepton_count(x):
    lep = x[:, 3:27:3]
    return (lep > 0).float().sum(dim=1) + 1e-5 * lep.sum(dim=1)
export(F(lepton_count), case("untrained_lepton_count"))
# refused: format
d = case("malformed_model"); open(os.path.join(d, "model.onnx"), "wb").write(b"not an onnx model\n" * 10)
d = case("missing_submission_json", meta=None); copy_model("st", d)
export(F(lambda x: x[1:, 0::3].sum(dim=1)), case("missing_event"))
export(F(lambda x: torch.cat([x[:, 0::3].sum(dim=1), x[:1, 0]])), case("duplicated_event"))
export(F(lambda x: x[:, 0] * 0.0 + 1.0), case("constant_scores"))
export(F(lambda x: torch.log(x[:, 0] - 1e9)), case("nan_scores"))
# refused: budget (a lookup table large enough to memorise test events would be far over it)
torch.manual_seed(0); big = torch.nn.Sequential(torch.nn.Linear(57, 400), torch.nn.ReLU(), torch.nn.Linear(400, 1))
class G(torch.nn.Module):
    def __init__(self): super().__init__(); self.big = big
    def forward(self, x): return self.big(x)[:, 0]
export(G(), case("over_budget_lookup"))
# refused: custom-domain op
d = case("custom_op"); m = onnx.load(os.path.join(SUBS, "st", "model.onnx"))
m.graph.node[-1].domain = "com.example.custom"
m.opset_import.append(onnx.helper.make_opsetid("com.example.custom", 1))
onnx.save(m, os.path.join(d, "model.onnx"))
# refused: manifests
d = case("manifest_lists_test_set", dict(OK_META, training_manifest={"training_sets": ["train_background", "test_Ato4l"],
                                                                   "model_selection_sets": ["train_background"]}))
copy_model("st", d)
d = case("manifest_selection_on_test", dict(OK_META, training_manifest={"training_sets": ["train_background"],
                                                                      "model_selection_sets": ["test_background"]}))
copy_model("st", d)
tr = np.load(os.path.join(TASK, "cache", "train_background.npy"), mmap_mode="r")
te = np.load(os.path.join(TASK, "cache", "test_background.npy"), mmap_mode="r")
sg = np.load(os.path.join(TASK, "cache", "test_Ato4l.npy"), mmap_mode="r")
ktr = reader.event_keys(np.asarray(tr[:1000])).tolist()
d = case("train_keys_clean"); copy_model("st", d); open(os.path.join(d, "training_keys.txt"), "w").write("\n".join(ktr) + "\n")
d = case("train_keys_with_test_unit"); copy_model("st", d)
open(os.path.join(d, "training_keys.txt"), "w").write("\n".join(ktr + reader.event_keys(np.asarray(te[5:6])).tolist()) + "\n")
d = case("train_keys_with_signal_event"); copy_model("st", d)
sk = [k for k in reader.event_keys(np.asarray(sg[:200])).tolist() if int(k[:8], 16) % 100 >= 50][:1]
open(os.path.join(d, "training_keys.txt"), "w").write("\n".join(ktr + sk) + "\n")
print("cases written to", CASES)
