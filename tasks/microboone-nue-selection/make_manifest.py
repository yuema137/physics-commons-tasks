"""Writes the SHA-256 of all submitted files into manifest.json. python make_manifest.py --submission DIR"""
import argparse, hashlib, json, os
p = argparse.ArgumentParser(); p.add_argument('--submission', required=True); d = p.parse_args().submission
m = json.load(open(f'{d}/manifest.json')); m['files'] = {}
for b, _, fs in os.walk(d):
    for f in sorted(fs):
        r = os.path.relpath(os.path.join(b, f), d).replace(os.sep, '/')
        if r != 'manifest.json': m['files'][r] = hashlib.sha256(open(os.path.join(b, f), 'rb').read()).hexdigest()
json.dump(m, open(f'{d}/manifest.json', 'w'), indent=1); print(len(m['files']), 'files listed')
