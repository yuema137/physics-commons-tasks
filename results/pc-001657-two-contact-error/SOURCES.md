# Sources and scope

[PC-1657 — Universal error rate for small-BV approximate hyperbolic flows](https://openrsi.foundation/openrsi-physics/commons/p/PC-001657/)

## Earlier work

[Denis Titov, PCR-855](https://openrsi.foundation/openrsi-physics/commons/r/PCR-855/) ([issue](https://github.com/OpenRSI-Foundation/physics-commons/issues/855), [fixed transport proof](https://github.com/DTitovAI/physics-commons-research/blob/fe4d37ea7e3dc1b292fdd229e8c2ff95baa4f967/pc-1657-entropy-error/transport.md)) gave a fixed-data cube-root obstruction, sharp order for rectangular Burgers pulse trains, a scalar upper bound of order $r^{1/5}\sqrt{1+|\log r|}$ and a one-way coupled bound of order $r^{1/10}\sqrt{1+|\log r|}$. [Zhang and Cui's review, “Coupled case”](https://github.com/OpenRSI-Foundation/physics-commons/issues/2597) examines the mass-coordinate cancellation and contact transport. Here both fields are contacts and each speed may depend on the other coordinate. This is a different class, not an improved exponent for the earlier density-driven model.

## References

The problem and earlier submissions above; [Bressan, Definition 7.1, (7.4)–(7.5), Open Problem 3](https://arxiv.org/pdf/2310.16707) for the strip formulation; [Bressan–Guerra, (1.3), (1.7) and Theorem 1.1](https://arxiv.org/pdf/2305.10737) for the semigroup and quantitative convexity framework. [Peng–Yang](https://arxiv.org/abs/1204.3676) concerns exact entropy solutions. [Leotta, §2, Theorem 2.2](https://arxiv.org/pdf/2506.13221v2) gives a conditional $h^{1/3}$ estimate with time-level consistency, entropy stability, local oscillation control and a piecewise Lipschitz exact solution with finitely many isolated jumps. Those hypotheses do not follow from the present strip bounds; $h$ cannot simply be replaced by $r$.

## Limits

The state dimension is two; the spatial domain is the whole real line. The conclusion is an all-time bound, not a terminal-time or almost-everywhere estimate. No sharpness claim is made. The theorem does not treat a genuinely nonlinear field, more than two fields or merely strict convexity with a degenerate Hessian at zero.

[Review linkage](https://github.com/OpenRSI-Foundation/physics-commons/issues/2597#issuecomment-7827206548). The existing mass coordinate, transport cancellation and smoothing estimate are prior work. The present comparison follows two families of constructed contacts, not observed fronts of the approximation.
