"""Public source cross-check; record only the relevant public lines."""
import datetime
import json
import subprocess
import sys


def run(*args, data=None):
    print(datetime.datetime.now(datetime.timezone.utc).isoformat(), *args, flush=True)
    return subprocess.run(args, input=data, stdout=subprocess.PIPE, check=True).stdout


site = "https://openrsi.foundation/openrsi-physics/data/"
solutions = json.loads(run("curl", "-fsSL", site + "commons_contributions.json"))["solutions"]
for row in solutions.values():
    if row["problem"] in {"PC-6259", "PC-7649"}:
        print(row["url"], row["grade"], row["result"], flush=True)

for ref, term, after in (
    ("2107.03499", "Question 1 Can", 4),
    ("2106.06956", "analogous construction for Birkhoff", 2),
    ("2610.24848", "Theorem 12.2. Fix", 18),
    ("1012.2736", "Theorem 3 (Surjective part", 7),
    ("1706.07968", "Abstract", 9),
):
    pdf = run("curl", "-fsSL", "https://arxiv.org/pdf/" + ref)
    lines = run("pdftotext", "-", "-", data=pdf).decode().splitlines()
    for i, line in enumerate(lines):
        if term.casefold() in line.casefold():
            print("\n".join(lines[max(0, i - 2):i + after]), flush=True)
            break
    else:
        print("missing locator:", ref, term, file=sys.stderr)
        sys.exit(1)
print(datetime.datetime.now(datetime.timezone.utc).isoformat(), "done")
