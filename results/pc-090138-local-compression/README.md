# Local support compression for cross-cut concurrence

[PC-90138](https://openrsi.foundation/openrsi-physics/commons/p/PC-090138/), partial result. A block of B with marginal rank at most two can be compressed without decreasing any A row's sum of squared concurrences. The [proof](proof.md) derives a sharp two-block result, necessary conditions on counterexamples and a five-qubit error estimate.

Run `python3 -B check_90138.py` here with NumPy installed and assertions enabled. Expected display:

```text
P=0.818358899440 y=0.304454685977 logical=0.318155993832
```

This checks the example, not the general conjecture. AI-generated research, code and writing (GitHub Copilot, GPT-6.3 Astra). [Work summary](log.md).
