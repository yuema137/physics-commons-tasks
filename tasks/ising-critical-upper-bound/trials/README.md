# Executed trial submissions

These are public-CLI executions, not prepared but untested examples.

| Case | Expected | Actual | Matched | Seconds |
| --- | --- | --- | --- | --- |
| square | not_a_counterexample | not_a_counterexample | True | 0.054 |
| square_q7 | not_a_counterexample | not_a_counterexample | True | 0.314 |
| triangular | inconclusive | inconclusive | True | 0.035 |
| bad_loop | invalid_submission | invalid_submission | True | 0.033 |
| work_exhaustion | inconclusive | inconclusive | True | 0.060 |
| square_admissible_kernel_control | infrastructure_control_passed | infrastructure_control_passed | True | 41.557 |
| proof_sorry | proof_not_verified | proof_not_verified | True | 8.638 |
| proof_axiom | proof_not_verified | proof_not_verified | True | 7.577 |
| proof_wrong | proof_not_verified | proof_not_verified | True | 7.227 |
| proof_excluded_middle | proof_not_verified | proof_not_verified | True | 6.271 |

The author solution is prepared separately. The square Lean control proves the graph class is inhabited, without assuming any universal bound. The triangle at q=6 touches the exact curve, so numerical strictness is intentionally inconclusive.

```sh
python3 verifier/check.py trials/submissions/square
```
Receipt: [trials/outputs/square.json](outputs/square.json).

```sh
python3 verifier/check.py trials/submissions/square_q7
```
Receipt: [trials/outputs/square_q7.json](outputs/square_q7.json).

```sh
python3 verifier/check.py trials/submissions/triangular
```
Receipt: [trials/outputs/triangular.json](outputs/triangular.json).

```sh
python3 verifier/check.py trials/submissions/bad_loop
```
Receipt: [trials/outputs/bad_loop.json](outputs/bad_loop.json).

```sh
python3 verifier/check.py trials/submissions/square --work-limit 1
```
Receipt: [trials/outputs/work_exhaustion.json](outputs/work_exhaustion.json).

```sh
python3 verifier/check_proof.py --self-test
```
Receipt: [trials/outputs/square_admissible_kernel_control.json](outputs/square_admissible_kernel_control.json).

```sh
python3 verifier/check_proof.py trials/submissions/proof_sorry
```
Receipt: [trials/outputs/proof_sorry.json](outputs/proof_sorry.json).

```sh
python3 verifier/check_proof.py trials/submissions/proof_axiom
```
Receipt: [trials/outputs/proof_axiom.json](outputs/proof_axiom.json).

```sh
python3 verifier/check_proof.py trials/submissions/proof_wrong
```
Receipt: [trials/outputs/proof_wrong.json](outputs/proof_wrong.json).

```sh
python3 verifier/check_proof.py trials/submissions/proof_excluded_middle
```
Receipt: [trials/outputs/proof_excluded_middle.json](outputs/proof_excluded_middle.json).
