# AIM 542 and pull request 248

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/248/commits/6f15d3bec892bf3107a6172cadd931da66753822) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/542-stable-manifold-widths-besov.md). [Submitted proof](../../solutions/542-stable-manifold-widths-besov/paper/main.pdf).

**Decision** — Solved. For every admissible Besov tuple the stable width is bounded above by Cn^(-s/d), with one stability bound independent of parameter count and a decoder defined on the full parameter space.

The local polynomial estimate uses averages of finite differences and a compactness argument on half-size cubes. Summing before taking the modulus controls the global approximation. For q ≥ p, the bounded local projection gives the full result directly.

For the uniform norm, the expander allocation reduces the number of remaining nonzero coordinates at each round. In a bucket, a single active label makes the coherence estimate summable across rounds. The phase-and-radius measurements detect a difference at its first separating refinement scale. A countable infimum construction then supplies a globally Lipschitz decoder with the required uniform error.

For finite p in the remaining range, the rank cutoff has summably small cross-coordinate change and preserves the coordinate p-energy when splitting into edges and residuals. The collision-controlled middle-average bucket decoder recovers the sparse values exactly and controls every decoder difference on the full space. The unconditional coefficient bounds and Hölder summability control the errors over levels. The parameter costs sum to the coarse dimension, and padding and small dimensions give bounds for every n.

The normalization and stability requirement agree with [Cohen, DeVore, Petrova and Wojtaszczyk](https://doi.org/10.1007/s10208-021-09494-z).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
