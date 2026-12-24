"""Build data_manifest.json: path, size and SHA-256 of every file, from the Hugging Face listing at the pinned revision.

  python make_manifest.py                 needs the network; about a minute
  python make_manifest.py --add-sample D  also store the value hash of the sample events that lie in D
"""
import argparse
import json
import os

import data_io as io_


def listing(table):
    url = (f"https://huggingface.co/api/datasets/{io_.REPO}/tree/{io_.REVISION}/data/{io_.SAMPLE}_{table}"
           "?limit=1000")
    out = []
    while url:
        with io_.http_open(url) as r:
            page, link = json.load(r), r.headers.get("Link") or ""
        out += [{"path": f["path"], "size": f["size"], "sha256": f["lfs"]["oid"]} for f in page if f["type"] == "file"]
        url = link.split(";")[0].strip("<> ") if 'rel="next"' in link else None
    return sorted(out, key=lambda f: f["path"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--add-sample")
    a = ap.parse_args()
    path = os.path.join(io_.HERE, "data_manifest.json")
    if a.add_sample:
        from download import sample_hash
        man = io_.read_json(path)
        man["sample"] = sample_hash(a.add_sample)
    else:
        man = {"dataset": io_.REPO, "doi": "10.57967/hf/7269", "license": "CC BY 4.0", "revision": io_.REVISION,
               "tables": {}}
        for t in io_.TABLES:
            files = listing(t)
            assert [f["path"] for f in files] == [io_.shard_path(t, k) for k in range(1000)]
            man["tables"][t] = {"bytes": sum(f["size"] for f in files), "files": files}
            print(t, len(files), "files,", f"{man['tables'][t]['bytes'] / 1e12:.3f} TB")
    io_.write_json(path, man, None)


if __name__ == "__main__":
    main()
