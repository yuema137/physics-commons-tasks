"""Run reference/fit_tracks.py in several processes, each on its own data files, and join the results.
Same arguments as fit_tracks.py, plus --jobs (or FIT_JOBS). fit_tracks.py goes through the files one after another, and a trimmed test
file has only about 10 events, so more than about 10 threads do not help it."""
import argparse, json, os, re, subprocess, sys, tempfile
import pyarrow as pa, pyarrow.parquet as pq
here = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
for k in ("--taf", "--data", "--inputs", "--predictions", "--out"):
    ap.add_argument(k, required=True)
ap.add_argument("--threads", type=int, default=8)
ap.add_argument("--jobs", type=int, default=int(os.environ.get("FIT_JOBS", 1)))
ap.add_argument("--no-cleanup", action="store_true")
a = ap.parse_args()
emap = json.load(open(os.path.join(a.inputs, "event_map.json")))
files = sorted({e["event_id"] // 100 for e in emap["events"]})
with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(a.out))) as tmp:
    running = []
    for j in range(min(a.jobs, len(files))):
        mine = set(files[j::a.jobs]); d = os.path.join(tmp, str(j)); os.mkdir(d)
        json.dump({**emap, "events": [e for e in emap["events"] if e["event_id"] // 100 in mine]}, open(d + "/event_map.json", "w"))
        cmd = [sys.executable, os.path.join(here, "fit_tracks.py"), "--taf", a.taf, "--data", a.data, "--inputs", d,
               "--predictions", a.predictions, "--out", d + "/fits.parquet", "--threads", str(max(1, a.threads // a.jobs))]
        running.append((d, subprocess.Popen(cmd + ["--no-cleanup"] * a.no_cleanup, stdout=open(d + "/log", "w"), stderr=subprocess.STDOUT)))
    bad = [d for d, p in running if p.wait()]
    if bad:
        sys.exit(open(bad[0] + "/log").read()[-3000:])
    found = total = 0
    for d, _ in running:
        m = re.search(r"efficiency after the fit (\d+)/(\d+)", open(d + "/log").read()); found += int(m[1]); total += int(m[2])
    t = pa.concat_tables([pq.read_table(d + "/fits.parquet") for d, _ in running]); pq.write_table(t, a.out)
print(f"{t.num_rows} tracks, {sum(t['fitted'].to_pylist())} fitted, {sum(t['passed'].to_pylist())} passed; "
      f"efficiency after the fit {found}/{total} = {100 * found / total:.3f} %")
