# PC-10665: energy resolution versus window width

On a closed hyperbolic surface even a state with purity asymptotic
to 1.45 divided by the window dimension can fail a 15% thermalization
test at every time. The preparation is centered exactly. An observable
can be coarse relative to Planck cells yet resolve the energy distribution
inside the window.

See [proof.md](proof.md) for the argument and links to the problem,
Küster's functional calculus and PCR-9123. To reproduce the constants
by hand, integrate the centered weight (1+9x²)/4 against dx/2 on
[-1,1], first multiplied by x² and then squared without the x² factor.
These give 8/15 and 29/20 respectively. No numerical input is needed.
