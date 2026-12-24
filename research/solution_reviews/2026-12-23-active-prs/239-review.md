# AIM 554 and pull request 239

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/239/commits/b22a4ae4dc2dfaa39f999ae6ac2fba477840328c) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/554-optimal-cubature-error-with-small-mixed-smoothness.md). [Submitted proof](../../solutions/554-optimal-cubature-error-with-small-mixed-smoothness/paper/main.pdf).

**Decision** — Solved. The stated deterministic cubature lower bound holds throughout the strict mixed-smoothness range, and matches the known upper bound.

The dyadic parent procedure retains density at least one half by spending the summable loss budget only once for each coordinate offset. The increase in the one-coordinate martingale difference at the stopping scale controls the number of relevant scales. The martingale square-function moment bound and the directional maximal inequality give uniform overlap bounds.

The random coarsening of grid vertices gives exactly the multilinear interpolation weights. Its mixed difference in grid levels cancels when a coordinate has no hit at the required scale. Each surviving hat lies in the tripled rectangle for the hit that controls that coordinate. The pointwise product of scale counts therefore bounds overlap at every fixed offset.

High Fourier indices use a kernel primitive and one derivative in that coordinate. Low indices give the other geometric tail. Duality with the strong maximal function and the offset bound yield the stronger summable-frequency norm estimate. The fixed bump keeps the test inside the cube and the test vanishes at each node, so its integral bounds every signed-weight rule. The layer choice gives the stated logarithmic power.

The matching upper bound and its strict parameter range are in [Ullrich and Ullrich](https://arxiv.org/abs/1503.08846).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
