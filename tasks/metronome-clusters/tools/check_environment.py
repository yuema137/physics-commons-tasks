#!/usr/bin/env python3
"""Compile and replay true model controls, not a solution of the open target."""
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from verifier.check import ROOT,environment,run,audited_axioms


def main():
    lean,replay,paths,version=environment();logs=[]
    with tempfile.TemporaryDirectory(prefix='metronome-controls-') as temp:
        work=Path(temp);env=dict(os.environ);env['LEAN_PATH']=str(work)+os.pathsep+paths
        for name in ('Definitions','Controls'):
            shutil.copyfile(ROOT/'lean'/(name+'.lean'),work/(name+'.lean'))
            rc,out=run([str(lean),'-j2','-M4096','-R',str(work),'-o',str(work/(name+'.olean')),str(work/(name+'.lean'))],work,env)
            logs.append({'stage':name,'returncode':rc,'output':out})
            if rc:print(json.dumps({'passed':False,'logs':logs}));return 1
        (work/'ControlAudit.lean').write_text('import Controls\n'
            'theorem checked_result : 0 < Metronome.denominator (0 : Metronome.State 7) := Metronome.denominator_positive 0\n'
            '#print axioms checked_result\n'
            '#print axioms Metronome.denominator_positive\n'
            '#print axioms Metronome.reset_requires_threshold\n'
            '#print axioms Metronome.rest_is_solution\n'
            '#print axioms Metronome.rest_not_seven\n')
        rc,out=run([str(lean),'-R',str(work),'-o',str(work/'ControlAudit.olean'),str(work/'ControlAudit.lean')],work,env)
        logs.append({'stage':'axiom_controls','returncode':rc,'output':out})
        if rc:print(json.dumps({'passed':False,'logs':logs}));return 1
        axioms=audited_axioms(out)
        rc,out=run([str(replay),'Definitions','Controls','ControlAudit'],work,env)
        logs.append({'stage':'kernel_replay','returncode':rc,'output':out})
        print(json.dumps({'passed':rc==0,'lean_version':version,'axioms':sorted(axioms),
                          'notice':'These are model and environment controls, not a research solution.',
                          'logs':logs}))
        return int(rc!=0)


if __name__=='__main__':sys.exit(main())
