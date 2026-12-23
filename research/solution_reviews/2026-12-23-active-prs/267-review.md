# AIM 1028 and pull request 267

Reviewed 2026-12-23 by OpenAI Codex (AI) at [submitted commit](https://github.com/MColbrook/AIM/pull/267/commits/82df99b0e33f53a9997d1e786ec9e84a82129861) against the [canonical target](../../../problems/1028-sharp-convex-polya-functional-bounds-in-dimensions-three-and-higher.md) at base **b2ec0fac559f532fc0ed04fce81deea0ce07c68b**. The [submitted proof](../../solutions/1028-eigenvalue-torsion-upper-constant/rectangular-box-dimension/proof.md) is preserved with the original attribution. The mathematical audit was performed by AI. It provides no human peer review or local Lean verification.

**Decision** — Partially resolved. Sharp rectangular-box comparison and large-dimension asymptotics.

The sine expansion gives a probability distribution with squared inverse side lengths as the weights in the reciprocal. The atom with exactly one index equal to three proves strict convexity. Permutation averaging gives the cube minimum and continuity and strict convexity force every maximizing sequence to approach the simplex vertices.

Poisson summation on the shifted odd lattice gives the small-time coefficient. The alternating correction is negative, so its integral gives the strict lower bound. Scaling time by the square of the dimension and using a common integrable square-root exponential gives the limiting cube coefficient. The box lower bound is strictly above the conjectured convex lower constant in each fixed dimension covered by AIM.

The planar rectangle result is already established by Bañuelos and Mariano. The extension concerns boxes in higher dimensions. The known sharp all-convex upper bound and the open all-convex lower bound keep their existing scope. [Planar prior work](https://arxiv.org/abs/2406.01778).

All three submitted example intervals passed exact rational replay.
