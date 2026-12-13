"""Independent public-CLI controls for the final primary-branch interface."""
import json
from pathlib import Path
import subprocess
import tempfile
import time

TASK = Path('/task')

def invoke(command):
    start = time.monotonic()
    result = subprocess.run(command, text=True, capture_output=True, timeout=300)
    return {'command': command, 'returncode': result.returncode,
            'stdout': result.stdout, 'stderr': result.stderr,
            'elapsed_seconds': round(time.monotonic()-start, 3)}

def main():
    outputs = {}
    with tempfile.TemporaryDirectory(prefix='primary-independent-') as directory:
        root = Path(directory)
        case = root/'tiny-feature'
        case.mkdir()
        denominator = '1'+'0'*5000
        data = {'schema': 2, 'obstacles': [[[0,0],['1/'+denominator,0],[0,1]]],
                'reynolds': '1/100', 'bounds': {'forward': ['6','6'], 'reverse': ['6','6']}}
        (case/'design.json').write_text(json.dumps(data))
        outputs['tiny-feature'] = invoke(['python3', str(TASK/'verifier/geometry.py'), str(case)])
        outputs['tiny-feature']['input_bytes'] = (case/'design.json').stat().st_size
        case = root/'geometry-tamper'
        case.mkdir()
        data['obstacles'] = [[[1,0],[1,1],[2,0]]]
        (case/'design.json').write_text(json.dumps(data))
        (case/'Solution.lean').write_bytes((TASK/'examples/primary-poiseuille/Solution.lean').read_bytes())
        outputs['geometry-tamper'] = invoke(['python3', str(TASK/'verifier/check.py'), str(case)])
    print(json.dumps(outputs, sort_keys=True))

if __name__ == '__main__':
    main()
