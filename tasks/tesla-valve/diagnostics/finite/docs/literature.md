# Physical basis and comparison

1. **IYPT 2018, problem 10: Tesla Valve.**
   https://iypt.org/problems/problems-for-the-31st-iypt-2018/
   The original problem asks for investigation of a fixed-geometry passive
   directional valve. This proposed task asks for a particular computable
   shape-design improvement.

2. **Nguyen, Abouezzi & Ristroph (2021), Early turbulence and pulsatile flows
   enhance diodicity of Tesla's macrofluidic valve**, Nature Communications 12,
   2884. https://doi.org/10.1038/s41467-021-23009-y
   https://arxiv.org/abs/2103.17222
   Experiments establish direction-dependent resistance and enhanced pumping
   under pulsatile driving. The reported onset near Re=200 is for that geometry,
   not a universal lower threshold for any geometric direction dependence.
   This task does not attempt to reproduce the paper's turbulent or pulsatile
   operating regime.

3. **Guo et al. (2020), Design Applicable 3D Microfluidic Functional Units Using
   2D Topology Optimization with Length Scale Constraints**, Micromachines
   11(6), 613. https://doi.org/10.3390/mi11060613
   https://www.mdpi.com/2072-666X/11/6/613
   The paper contains shape/topology design instances and explicitly discusses
   how finite depth and no-slip walls change the performance obtained from a
   two-dimensional model. Its two-port boundary conditions, finer design space,
   Reynolds number and pressure convention differ from this task's periodic
   cell. Its reported diodicities are not used as directly comparable records.

The design mask, Reynolds parameter, pressure budget and mesh in this proposal
are task-defined. `examples/baffle` is a deliberately simple stepped island
that splits and rejoins the flow. It has not been optimized, digitized from a
published optimum, or described as a reproduction of Tesla's patent geometry.
Its role is to verify a nonzero inertial direction effect and the reflection
symmetry of the model. The only analytic comparison line is the reciprocal
straight-channel value D=1.

This research direction has substantial prior optimization work. No literature
result has been identified that determines the optimum of this exact finite
instance. That is the current proposal's narrow openness claim, pending
scientific and human review; there is no claim that passive flow rectification
or topology optimization is new.
