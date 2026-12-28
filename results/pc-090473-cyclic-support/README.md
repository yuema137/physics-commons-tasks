# Generic local stability on cyclic grids

For [PC-90473](https://openrsi.foundation/openrsi-physics/commons/p/PC-090473/) the [proof](proof.md) gives a uniform failure bound for random supports throughout the admissible cyclic range. It does not prove global uniqueness or a uniform inverse estimate.

Run `python3 -IB cyclic_check.py` with Python 3.8+ and assertions enabled. The standard-library script reports modular rank successes, coefficient exceptions and skipped tests for each order from 3 to 16. Exceptions are not necessarily bad supports.

AI-generated work using GitHub Copilot, GPT-6.3 Astra. [Work summary](log.md).
