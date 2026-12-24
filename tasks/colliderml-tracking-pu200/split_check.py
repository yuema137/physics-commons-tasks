"""Check the split lists and a training manifest.

  python split_check.py                               the lists, and the self-test with a planted test event
  python split_check.py path/to/training_manifest.json

Manifest: {"samples": [{"sample": "ttbar_pu200", "use": "fit" or "choose", "events": [3, [100, 199], ...]}, ...]}
where [100, 199] means all ids from 100 to 199; the ids belong to the data set named in "sample" of the same entry.
"fit" sets the parameters of a model, including network weights, by optimisation; "choose" selects among a finite list of
settings, thresholds or stopping times, for example a grid search, and may use validation events. A method that was not
trained gives {"samples": []}. overlap_forbidden.json, once it exists, is
one object: {data set: [ids]}; a data set without a key has no forbidden event.
"""
import argparse
import hashlib
import json
import os

import data_io as io_
from scoring import Refusal

FORBIDDEN_FILE = os.path.join(io_.HERE, "overlap_forbidden.json")


def compact(obj):
    return json.dumps(obj, separators=(",", ":")).encode()


def check_lists(split):
    test, val = split["test"], split["validation"]
    if hashlib.sha256(compact(test) + b"\n").hexdigest() != (
            "84e2a7c9eb15d8a89d53915d16e557a3b0be0c06a4ddee76e38b19a9521d620e"):
        raise Refusal("split.json: the test list does not have the published hash")
    if hashlib.sha256(compact(val)).hexdigest() != "dd3a478d2c0a24ef43f1d828e14951bd2793bbb05b08bd892afe7dd17612d43d":
        raise Refusal("split.json: the validation list does not have the published hash")
    ids = set(test["event_ids"])
    if len(ids) != 10000 or len(set(val)) != 2000 or ids & set(val) or test["excluded_from_results"] != [31298, 89521]:
        raise Refusal("split.json: wrong sizes or overlapping lists")


def expand(events):
    out = set()
    if not isinstance(events, list):
        raise Refusal("training manifest: events is not a list")
    for e in events:
        pair = e if isinstance(e, list) else [e, e]
        if len(pair) == 2 and all(type(x) is int for x in pair) and 0 <= pair[0] <= pair[1] < 10 ** 7:
            out.update(range(pair[0], pair[1] + 1))
        else:
            raise Refusal(f"training manifest: {e!r} is not an event id or a [first, last] pair")
    return out


def check_manifest(manifest, split, forbidden=None):
    """Raises Refusal. `forbidden` is the content of overlap_forbidden.json, or None while it does not exist."""
    if not isinstance(manifest, dict) or not isinstance(manifest.get("samples"), list):
        raise Refusal("training manifest: no list 'samples'")
    test, val = set(split["test"]["event_ids"]), set(split["validation"])
    for s in manifest["samples"]:
        if not isinstance(s, dict) or s.get("use") not in ("fit", "choose"):
            raise Refusal("training manifest: each sample needs use = fit or choose")
        name, ids = s.get("sample"), expand(s.get("events"))
        if name == "ttbar_pu0" and forbidden is None:
            raise Refusal("training manifest: ttbar_pu0 is closed until overlap_forbidden.json is published")
        if name not in ("ttbar_pu200", "ttbar_pu0"):
            raise Refusal(f"training manifest: sample {name!r} is not allowed")
        if ids & set((forbidden or {}).get(name, [])):
            raise Refusal("training manifest: contains an event of the forbidden list")
        if name == "ttbar_pu200":
            if ids - set(range(100000)):
                raise Refusal("training manifest: unknown event id")
            if ids & test:
                raise Refusal(f"training manifest: contains test event {min(ids & test)}")
            if s["use"] == "fit" and ids & val:
                raise Refusal(f"training manifest: fits on validation event {min(ids & val)}")


def load_forbidden():
    return io_.read_json(FORBIDDEN_FILE) if os.path.exists(FORBIDDEN_FILE) else None


def self_test(split):
    test, val = set(split["test"]["event_ids"]), set(split["validation"])
    good = [e for e in range(100000) if e not in test and e not in val]
    assert len(good) == 88000
    check_manifest({"samples": [{"sample": "ttbar_pu200", "use": "fit", "events": good}]}, split)
    try:
        check_manifest({"samples": [{"sample": "ttbar_pu200", "use": "fit",
                                     "events": good + [split["test"]["event_ids"][4321]]}]}, split)
    except Refusal:
        return
    raise SystemExit("SELF-TEST FAILED: a planted test event was not found")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("manifest", nargs="?")
    a = ap.parse_args()
    split = io_.read_json(os.path.join(io_.HERE, "split.json"))
    try:
        check_lists(split)
        self_test(split)
        print("split lists OK; the planted test event was found")
        if a.manifest:
            check_manifest(io_.read_json(a.manifest), split, load_forbidden())
            print("training manifest OK")
    except Refusal as e:
        raise SystemExit(f"FAILED: {e}")


if __name__ == "__main__":
    main()
