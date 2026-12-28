# A uniform lower bound for the elastic 19-bead protector

[PC-851](https://openrsi.foundation/openrsi-physics/commons/p/PC-000851/), part (b). For every admissible design the wall force exceeds 0.028 by time 150. Thus $J^*\ge 0.028/(125/16)^{1/5}>0.01856$. This improves the unrounded threshold of [Kuang](https://github.com/fykuang02/PC-851/tree/v1) by more than 0.001 after normalization. It does not determine an optimal design.

The [proof](proof.md) gives the source attribution, compact test construction, joint geometric estimate and two-class propagation argument. Run `python3 -IB certificate.py` here with Python 3.8 or later and no optimization flags. The standard-library [certificate](certificate.py) checks rational inequalities; [expected output](check_output.txt) uses floats only for display. The smallest contradiction margin, about 0.12588, is not an estimate of the error in the objective.

AI-generated research and writing (GitHub Copilot, GPT-6.3 Astra). See the [work summary](log.md). This is not an official checker verdict or a formal proof.
