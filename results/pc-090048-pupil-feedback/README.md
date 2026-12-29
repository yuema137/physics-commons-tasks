# PC-90048: Optical feedback

Read [the proof](result.md). The `bound/` directory referred to there is the **external dependency** specified in the [reproduction instructions for 1670](https://github.com/DelicateNorman/pc-90048/blob/2b29351cbe8d7998c43433676b9f6decb363527c/README.md), not a subdirectory of that proof archive.

Use [Jinbo Zhang's fixed tree](https://github.com/powerofjinbo/defocused-pinhole-array/tree/f6553330baee78f168d3d1f82adf679c7002ed77) under its Apache-2.0 code license. Follow the upstream setup through `python3 -B bound/constants.py` before editing. In `bound/verify.cpp` change only the PACKING constant `far_target` from `657394800` to `657393900`. The resulting file has SHA-256 `f6bd9f06e9c36cb11dfa105555a723a257691422214026c1c02d337310e36ded`. It is not redistributed here.

Put [caps.cpp](caps.cpp) and [verify.py](verify.py) next to the `bound/` directory and run the commands at the end of the proof with assertions enabled.

AI-generated partial result. [Work summary](log.md).
