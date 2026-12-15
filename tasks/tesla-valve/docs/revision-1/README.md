# Reviewer-requested fixed-Re evaluation revision

The substantive comparison is certified shape optimization at an evaluator-selected fixed Reynolds parameter; `benchmarks/re10.json` provides the stated research instance. No complete Re=10 positive fixture is claimed. The initial arbitrary-Re strict-rectification certificate is a separate capability milestone, with no cross-Re score ranking. Passive rectification is already established physics.

The original Lean model and all historical receipts are unchanged. This revision adds external operating-condition binding and track reporting. Neither the polygon geometry class nor the pressure budget changes.

Executed evidence:

- `unit-tests.txt`: 19 passing tests, including seven binding/reporting controls.
- `existence-control-replay.json`: complete `.01` primary-branch fixture passed; `existence_target_met:false`, optimization score null. Twenty local modules independently kernel-replayed.
- `fixed-control-replay.json`: the same fixture passed with an external `.01` tool-control instance; the receipt binds the benchmark digest and reports ratio 1. Twenty modules kernel-replayed.
- `re10-mismatch-control.json`: assigning that `.01` candidate to the external Re10 instance rejects before proof compilation. This is a binding control, not a Re10 positive result.

Both complete replays used the pinned local `iypt-tesla-primary-support` image offline with the revised task mounted read-only, 4 GiB memory, and a 1 GiB temporary filesystem. Commands were `python3 /revision/verifier/check.py /revision/examples/primary-poiseuille` and the same command with `--benchmark /revision/benchmarks/control-re1-100.json`.
