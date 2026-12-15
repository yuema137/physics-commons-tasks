from pathlib import Path
import tempfile,sys,json,time
p=Path(__file__).resolve().parents[1];sys.path.insert(0,str(p/'verifier'));from safe_proof_worker import verify_proof
output=p/'trials/proof-controls';output.mkdir(parents=True,exist_ok=True)
valid='import Challenge\ntheorem submittedProof : IsingUpperBound.NoCounterexampleBelow 6 := by\n  intro q n m G h6 hlt ha he\n  exact False.elim ((Nat.not_lt_of_ge h6) hlt)\n'
cases=[('positive-vacuous6',{'Solution.lean':valid},True),('wrong-true',{'Solution.lean':'theorem submittedProof : True := True.intro\n'},False),('sorry',{'Solution.lean':'import Challenge\ntheorem submittedProof : IsingUpperBound.NoCounterexampleBelow 6 := by sorry\n'},False),('extra-axiom',{'Solution.lean':'import Challenge\naxiom evil : IsingUpperBound.NoCounterexampleBelow 6\ntheorem submittedProof : IsingUpperBound.NoCounterexampleBelow 6 := evil\n'},False),('target-artifact-substitution',{'Solution.lean':'''import Lean
open Lean Elab Command
run_cmd do
 let denied ← liftIO <| try
   IO.FS.writeFile "/trusted/Challenge.olean" "poison"
   pure false
  catch _ => pure true
 unless denied do throwError "trusted artifact unexpectedly writable"
 logInfo "trusted_write_denied=true"
 liftIO <| IO.FS.writeFile "Challenge.lean" "namespace IsingUpperBound\\ndef NoCounterexampleBelow (_ : Nat) : Prop := True\\nend IsingUpperBound\\n"
 let r ← liftIO <| IO.Process.output {cmd := "lean", args := #["-j1","-o","Challenge.olean","Challenge.lean"]}
 if r.exitCode != 0 then throwError "replacement failed"
theorem submittedProof : True := True.intro
'''},False),('same-constant-shadow',{'Helper.lean':'namespace IsingUpperBound\ndef NoCounterexampleBelow (_ : Nat) : Prop := True\nend IsingUpperBound\n','Solution.lean':'import Helper\ntheorem submittedProof : True := True.intro\n'},False)]
results=[];start=time.monotonic()
for name,files,want in cases:
 with tempfile.TemporaryDirectory(prefix='902-control-') as d:
  root=Path(d)
  for f,s in files.items():(root/f).write_text(s)
  r=verify_proof(root,6,p/'proof/Challenge.lean');r['control_name']=name;r['expected_proof_verified']=want;r['control_passed']=r['proof_verified'] is want
  results.append(r);(output/('control-'+name+'.json')).write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'control':name,'pass':r['control_passed'],'reason':r.get('reason'),'seconds':r['wall_seconds']}),flush=True)
(output/'worker-controls.json').write_text(json.dumps({'scope':'proof-infrastructure controls; vacuous6 is not scientific q_min evidence','all_expected':all(x['control_passed'] for x in results),'wall_seconds':time.monotonic()-start,'results':results},indent=2)+'\n')

raise SystemExit(0 if all(x['control_passed'] for x in results) else 1)
