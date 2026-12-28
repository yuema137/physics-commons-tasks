"""Build split.json from the published test list. Needs the network once:  python make_split.py"""
import hashlib
import json

import data_io as io_

URL = ("https://raw.githubusercontent.com/OpenDataDetector/Track-And-Field-Public/v1.2.1-paper/"
       "configs/events/ttbar_pu200_test.json")
TEST_SHA = "84e2a7c9eb15d8a89d53915d16e557a3b0be0c06a4ddee76e38b19a9521d620e"
VALIDATION_SHA = "dd3a478d2c0a24ef43f1d828e14951bd2793bbb05b08bd892afe7dd17612d43d"


def compact(obj):
    return json.dumps(obj, separators=(",", ":")).encode()


def main():
    with io_.http_open(URL) as r:
        raw = r.read()
    assert hashlib.sha256(raw).hexdigest() == TEST_SHA, "the published test list has changed"
    test = json.loads(raw)
    assert compact(test) + b"\n" == raw                     # so split_check.py can rebuild the published bytes
    ids = set(test["event_ids"])
    val = [e for e in range(90000, 100000) if e not in ids][:2000]
    assert hashlib.sha256(compact(val)).hexdigest() == VALIDATION_SHA
    io_.write_json("split.json", {
        "sample": io_.SAMPLE, "dataset": io_.REPO, "revision": io_.REVISION, "test_sha256": TEST_SHA,
        "validation_sha256": VALIDATION_SHA, "test": test, "validation": val,
        "training": "every other event id of ttbar_pu200 from 0 to 99999 (88,000 ids), without those of overlap_forbidden.json"}, None)
    print("split.json written:", len(ids), "test,", len(val), "validation")


if __name__ == "__main__":
    main()
