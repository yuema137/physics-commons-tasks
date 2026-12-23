# PC-90061: one crystal with a complete gap of at least 34.36 percent on all of M

Result: for the single crystal in `lower/structure.json` (the same file as `upper/structure.json`), every $p=(r,e,x,y)\in M$ and every real Bloch vector satisfy
$$\omega_6<4.032\sqrt{14/r}<6.75\sqrt{10/r}\le\omega_7 ,$$
so the relative gap is at least $G=171801/500000=34.3602\%$ on all of M. The previous best was 25.762% (#1721). No optimality is claimed.

- `proof.md`: the comparison argument
- `lower/`, `upper/`: the two single-pair certificates and the checker's receipts
- `compare.py`: exact check of the inequalities and of $G$ from the two receipts; `check_output.txt`: its output
- `propose.py`, `screen.py`: how the crystal and certificates were generated, adapted from Bo Chen's program (#964)

**This is not an output of the uniform checker `check_uniform.py`.** It is two receipts of the unmodified single-pair checker plus the comparison proof, the same route as the stronger result of #1721.

## Check

The checker is `tasks/phononic-complete-gap/verifier/check.py` of this repository, unmodified. The default limits are too small. Build its native helper first with `python tools/build_native.py` (needs rustc). From `tasks/phononic-complete-gap`, for each of `lower` and `upper`:

    python verifier/check.py <this folder>/lower --instance <this folder>/lower/instance.json --seconds 6000 --work 400000000000 --file-bytes 60000000

Each run uses 48.6 billion work units. Then, in this folder: `python compare.py lower upper`.

To regenerate a certificate (numpy, scipy): `TASK=<path>/tasks/phononic-complete-gap python propose.py out 8 .79 2 1 10,72,.34,.32 4.75 6.75 5e-5`. The structure is reproduced exactly; the trial fields may differ in the last digits.
