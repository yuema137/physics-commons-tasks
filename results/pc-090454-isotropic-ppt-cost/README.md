# PC-90454: lower bound on the PPT entanglement cost of two-qubit isotropic states

Result: $E_{C,\mathrm{PPT}}(\iota_2(F))\ge0.2865,\ 0.388,\ 0.636$ at $F=3/4,\ 4/5,\ 9/10$. The same bounds hold for every Bell-diagonal state with largest weight $F$.
This is a partial result: the exact isotropic cost stays open.

- `proof.md`: theorem, full proof, comparison with earlier bounds, limits
- `cert_F075.json`, `cert_F080.json`, `cert_F090.json`: the dual measures (integers)
- `verify.py`: rigorous check of a certificate (ball arithmetic); `check_output.txt`: its output, with negative controls
- `make_certificates.py`: how the certificates were found (floating-point LP, not part of the proof)
- `log.md`: work log

Reproduce (Python 3.11, about 10 s per certificate):

    pip install python-flint            # numpy and scipy only for make_certificates.py
    python verify.py cert_F075.json
