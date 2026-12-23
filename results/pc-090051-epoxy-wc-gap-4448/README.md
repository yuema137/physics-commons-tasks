# PC-90051: certified complete gap of 44.48 percent for epoxy / tungsten carbide

Result: for the supplied pair `epoxy-wc`, the crystal in `submission/` satisfies $\omega_6(k)<4.30<6.76\le\omega_7(k)$ for every real Bloch vector and all polarizations, so $g\ge246/553\approx44.48\%$. The previous certified value for this pair was $3586/10187\approx35.20\%$ (#1727).

- `submission/structure.json`, `certificate.json`: geometry and certificate; `instance.json`: the supplied material pair
- `submission/receipt.json`: output of the checker

## Check

The checker is `tasks/phononic-complete-gap/verifier/check.py` of this repository, unmodified. **The default limits are too small for this case.** Build its native helper first with `python tools/build_native.py` (needs rustc). From `tasks/phononic-complete-gap`:

    python verifier/check.py <this folder>/submission --instance <this folder>/submission/instance.json --seconds 6000 --work 400000000000 --file-bytes 60000000

It uses 48.6 billion work units, about 5 times the default limit, and took about 5 to 25 minutes on a shared machine.

## Geometry

Simple cubic cell with one clipped-cube inclusion of tungsten carbide, the topology of Bo Chen's certified design (#964). The mesh and the generator are adapted from his search program. Changed here: a finer core (8 cells per half side), half side 0.79 of the half cell, two outer layers and corner cut 1. Volume fractions: 52.46% epoxy, 47.54% tungsten carbide. The parameters came from a non-rigorous screening of the same cell bounds. The generator is `propose.py` in `../pc-090061-uniform-elastic-gap`; run it with material argument `epoxy`, interval `4.30 6.76` and shift `5e-5`.

## Limits

One material pair only; the high-contrast record 37.8164% (#1727) was not attacked. No optimality. The checker's inertia step uses double precision with a one-sided backward-error bound.
