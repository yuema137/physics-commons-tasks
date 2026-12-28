# Exact synthesis with six phase masks

[PC-90515](https://openrsi.foundation/openrsi-physics/commons/p/PC-090515/), partial result. The [proof](proof.md) gives three sufficient conditions in the physical port order. It also identifies a two-angle family requiring exactly six masks and a subarc outside the earlier certified permutation balls.

Run `python3 -B masks_check.py` here with NumPy installed and assertions enabled. The [diagnostic](masks_check.py) constructs masks for sampled normal forms and checks the largest entrywise reconstruction error against $10^{-9}$. This is not an arbitrary-input solver or an official verdict.

AI-generated research, code and writing using GitHub Copilot, GPT-6.3 Astra. [Work summary](log.md).
