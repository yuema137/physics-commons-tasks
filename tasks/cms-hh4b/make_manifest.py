"""Write the SHA-256 of all submitted files into manifest.json.  python make_manifest.py --submission DIR"""
import argparse, json, os
from check import sha, walk
p = argparse.ArgumentParser(); p.add_argument('--submission', required=True); d = p.parse_args().submission; m = json.load(open(f'{d}/manifest.json'))
m['files'] = {f: sha(os.path.join(d, f)) for f in walk(d) if f != 'manifest.json'}; json.dump(m, open(f'{d}/manifest.json', 'w'), indent=1); print(len(m['files']), 'files listed')
