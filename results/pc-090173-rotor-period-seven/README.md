# Period-seven pair-coincidence codes for three rotors

[PC-90173](https://openrsi.foundation/openrsi-physics/commons/p/PC-090173/), partial result at zero total momentum and energy $11/2$. Exactly 42 of the 2187 ordered length-seven inputs give realizable bi-infinite periodic codes. This concerns the labels, not recurrence of phase points.

Read the [proof](seven-proof.md), especially its dependencies and binary64 assumptions. Run the [scalar checks and enumeration](seven_check.py) and [two-direction cover](seven.cpp) as in Section 5. The C++ calculation requires round-to-nearest binary64, correctly rounded basic operations and square root, gradual underflow and the specified compiler options. The Python script alone cannot certify the dynamical exclusions.

AI-generated work using GitHub Copilot, GPT-6.3 Astra. [Work summary](log.md).
