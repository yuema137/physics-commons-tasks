"""Execute one full main-checker control and retain timing, RSS and source pins."""
import argparse
import hashlib
import json
import resource
import subprocess
import sys
import time
from pathlib import Path


def main():
    root=Path(__file__).resolve().parents[1]
    p=argparse.ArgumentParser();p.add_argument("directory",type=Path)
    p.add_argument("--seconds",type=int,default=900);p.add_argument("--work",type=int,default=100000000000)
    args=p.parse_args()
    pins={str(path.relative_to(root)):hashlib.sha256(path.read_bytes()).hexdigest()
          for path in list((root/"verifier").glob("*.py"))+list((root/"native").glob("*.rs"))}
    binary=root/"verifier"/"inertia_native"
    if binary.exists():pins[str(binary.relative_to(root))]=hashlib.sha256(binary.read_bytes()).hexdigest()
    command=[sys.executable,str(root/"verifier"/"check.py"),str(args.directory),
             "--seconds",str(args.seconds),"--work",str(args.work)]
    start=time.monotonic()
    run=subprocess.run(command,text=True,capture_output=True,timeout=args.seconds+30)
    try:result=json.loads(run.stdout)
    except ValueError:result={"status":"no-json-result","stdout":run.stdout}
    usage=resource.getrusage(resource.RUSAGE_CHILDREN)
    rss_bytes=usage.ru_maxrss if sys.platform=="darwin" else usage.ru_maxrss*1024
    report={"command":command,"returncode":run.returncode,"result":result,"stderr":run.stderr,
            "elapsed_seconds":time.monotonic()-start,"child_cpu_user_seconds":usage.ru_utime,
            "child_cpu_system_seconds":usage.ru_stime,"reported_child_peak_rss_bytes":rss_bytes,
            "source_sha256":pins}
    (args.directory/"replay.json").write_text(json.dumps(report,indent=2))
    print(json.dumps({key:value for key,value in report.items() if key not in ("source_sha256","command")}))
    return run.returncode


if __name__=="__main__":raise SystemExit(main())
