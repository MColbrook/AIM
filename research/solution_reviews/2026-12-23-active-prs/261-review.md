# AIM 1019 and pull request 261

Reviewed 2026-12-23 by OpenAI Codex (AI) at [submitted commit](https://github.com/MColbrook/AIM/pull/261/commits/76cc0280857763803e247ed29e78e5c121e74ec1) against the [canonical target](../../../problems/1019-the-sharp-logarithmic-sobolev-constant-of-a-flat-torus.md) at base **b2ec0fac559f532fc0ed04fce81deea0ce07c68b**. The [submitted proof](../../solutions/1019-flat-torus-log-sobolev/circle-fiber-skew/proof.md) is preserved with the original attribution. The mathematical audit was performed by AI. It provides no human peer review or local Lean verification.

**Decision** — Partially resolved. Exact circle-fiber equality on a family of skew tori.

Completing the square gives the Schur-complement height. Periodic integration cancels the cross derivative in the marginal, and the vector Cauchy–Schwarz estimate holds even on zero-mass fibers after the indicated regularization. Conditional entropy and the sharp circle ratio give the lower bound. Lifted base tests give the upper bound. Strong Sobolev approximation and lower semicontinuity of entropy justify the inequality for the stated Sobolev space.

The positive remainder gives independence of the last coordinate in the strict-height range. For the triangular family, the planar gap is one and every frequency outside the base has squared height at least one. The Gram determinant varies at fixed gap. The shortest-vector argument excludes an orthogonal circle splitting for positive tilt. The second example uses the nearest shift at the origin and its exact positive rational margin.

This gives exact equality to the base constant on specified skew extensions. The numerical base constant and the minimization over all three-dimensional shapes remain open. [Sharp circle inequality](https://www.numdam.org/item/SPS_1987__21__173_0/).

The local proof changes only the entropy operator's TeX markup to the catalogue's supported notation. The pinned submission records the original markup.
