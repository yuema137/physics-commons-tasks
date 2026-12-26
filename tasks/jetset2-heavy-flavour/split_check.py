"""List the event-number residues of every file, and fail if a test event is in the training files or the reverse.

  python split_check.py --index files.json --source URL_OR_DIR --state split_state.json [--only train|test] [--max-blocks N]

Reads only `jets/eventNumber`, block by block. Finished blocks are stored in the state file, so the run can be interrupted.
Several machines: --part 1/8 with its own --state on each; then --merge STATE1 STATE2 ... puts all finished blocks into --state and reports."""
import argparse
import json
import os
import sys

import numpy as np

from remote import add_options, limit, open_file, part, temporary

BLOCK = 2_000_000
HERE = os.path.dirname(os.path.abspath(__file__))


def expected(kind, name):
    """Residues allowed by task.md, section 5."""
    if kind == "test":
        return {9}
    return {8} if int(name.rsplit("_", 1)[1][:-3]) >= 176 else set(range(8))


def report(index, state, kinds):
    ok = complete = True
    for kind in kinds:
        for e in index[kind]:
            c, done = np.zeros(10, np.int64), 0
            for a in range(0, e["rows"], BLOCK):
                x = state.get(f"{e['name']}:{a}")
                if x:
                    c += x
                    done += sum(x)
            if done == 0:
                complete = False
                continue
            have = {int(i) for i in np.flatnonzero(c)}
            bad = have & {9} if kind == "train" else have - {9}
            status = "FAIL" if bad else "ok" if have <= expected(kind, e["name"]) else "FAIL (validation rows are not where task.md says)"
            ok &= status == "ok"
            complete &= done == e["rows"]
            print(f"{status:4s} {e['name']} rows {done}/{e['rows']} residues {dict((i, int(c[i])) for i in sorted(have))}")
    print("split check:", ("passed" if complete else "passed on the rows read so far") if ok else "FAILED")
    return ok, complete


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--index", default=os.path.join(HERE, "files.json"))
    add_options(ap)
    ap.add_argument("--state", default="split_state.json")
    ap.add_argument("--only", choices=["train", "test"])
    ap.add_argument("--part", help="only share I of N of the blocks, written I/N")
    ap.add_argument("--merge", nargs="+", default=[], help="state files of other machines; nothing is read from the data")
    ap.add_argument("--max-blocks", type=int)
    a = ap.parse_args(argv)
    limit(a.connections)
    index = json.load(open(a.index))
    state = json.load(open(a.state)) if os.path.exists(a.state) else {}
    kinds = [a.only] if a.only else ["train", "test"]
    for m in a.merge:
        try:
            state.update(json.load(open(m)))
        except (OSError, ValueError, TypeError) as e:
            raise SystemExit(f"{m} is not a usable state file: {e}") from None
    if a.merge:
        json.dump(state, open(a.state, "w"))
        ok, complete = report(index, state, kinds)
        if ok and not complete:
            print("split check: blocks are missing in the merged files")
        return 0 if ok and complete else 1
    share = part([(e, s) for k in kinds for e in index[k] for s in range(0, e["rows"], BLOCK)], a.part)
    todo = [(e, s) for e, s in share if f"{e['name']}:{s}" not in state]
    print(f"{len(todo)} of {len(share)} blocks to do", flush=True)
    name = None
    for e, s in todo[: a.max_blocks]:
        if e["name"] != name:
            name = e["name"]
            f, reader = open_file(a.source, name, e.get("size"))
            if f["jets"].shape[0] != e["rows"]:
                raise SystemExit(f"{name}: {f['jets'].shape[0]} rows, expected {e['rows']}")
            read = reader("jets")
        ev = read(s, min(s + BLOCK, e["rows"]), ["eventNumber"])["eventNumber"]
        state[f"{name}:{s}"] = np.bincount(ev % 10, minlength=10).tolist()
        tmp = temporary(a.state)
        with open(tmp, "w") as h:
            json.dump(state, h)
        os.replace(tmp, a.state)
    return 0 if report(index, state, kinds)[0] else 1


if __name__ == "__main__":
    sys.exit(main())
