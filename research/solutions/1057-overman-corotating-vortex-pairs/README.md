# AIM 1057 — The Overman conjecture for corotating vortex pairs

**Solution claimed** pending independent verification.

[Problem 1057 at the stated revision](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/1057-the-limiting-contact-geometry-of-corotating-vortex-patch-pairs.md) · [Paper](https://yuiyuiui.github.io/AI4MResearch/papers/overman-corotating-vortex-pairs/)

The paper gives a computer-assisted proof of the Overman conjecture for corotating vortex pairs on the García–Haziot branch for the two-dimensional Euler equation. For the symmetric equal-vorticity pair issuing from two point vortices, the entire branch converges as its parameter tends to infinity. The limiting closures meet only at the origin, with a right angle on each boundary there. The proof includes interval calculations and does not assume contact or a limiting graph. The result concerns this branch only. The paper page links to the source directory, including the interval checks in `inputs/` and the reproduction script `inputs/check.sh`.

OpenAI Codex developed the argument, wrote the verification programs, drafted the paper and reviewed the mathematics and exposition.

## Keywords

Vortex patches, planar Euler equation, corotating vortex pairs, Overman conjecture, global bifurcation, right-angle corners, interval arithmetic.

The AI4MResearch release is at commit `359a238d4a47a870e8b5ee2f1de3fa1425ea37d6`.
