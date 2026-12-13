# Actual trial submissions

Each command below was executed. A matched expected result is a check of the submission interface, not a research solution.

| Case | Type | Expected | Actual | Matched | Seconds |
| --- | --- | --- | --- | --- | --- |
| symmetric | research_submission | not_a_counterexample | not_a_counterexample | True | 0.110 |
| asymmetric | research_submission | not_a_counterexample | not_a_counterexample | True | 0.294 |
| close_contacts | model_control | inconclusive | inconclusive | True | 0.222 |
| known_disk_response | model_control | known_disk_response_verified | known_disk_response_verified | True | 131.104 |
| proof_sorry | input_validation | proof_not_verified | proof_not_verified | True | 80.391 |
| proof_axiom | input_validation | proof_not_verified | proof_not_verified | True | 26.880 |
| proof_wrong | input_validation | proof_not_verified | proof_not_verified | True | 16.124 |

## Commands

```sh
python3 verifier/check.py trials/submissions/symmetric
```
Receipt: `trials/outputs/symmetric.json`.

For this trial, F(a1) ≈ 0.777783806 and F(a2) ≈ 0.336780801; exact bounds are in the receipt.

```sh
python3 verifier/check.py trials/submissions/asymmetric
```
Receipt: `trials/outputs/asymmetric.json`.

For this trial, F(a1) ≈ 0.994573938 and F(a2) ≈ 0.961769215; exact bounds are in the receipt.

```sh
python3 verifier/check.py trials/submissions/close_contacts
```
Receipt: `trials/outputs/close_contacts.json`.

```sh
python3 trials/check_disk_control.py
```
Receipt: `trials/outputs/known_disk_response.json`.

```sh
python3 verifier/check_proof.py tests/proof_sorry
```
Receipt: `trials/outputs/proof_sorry.json`.

```sh
python3 verifier/check_proof.py tests/proof_axiom
```
Receipt: `trials/outputs/proof_axiom.json`.

```sh
python3 verifier/check_proof.py tests/proof_wrong
```
Receipt: `trials/outputs/proof_wrong.json`.


## What remains untested

No successful counterexample acceptance or successful universal-monotonicity proof acceptance has been exercised. Both require an actual solution. The known no-hole Lean control proves G(0,t)=sin(pi*t) and the equally spaced disk response F(0)=1; it does not prove the conjecture for growing holes.
