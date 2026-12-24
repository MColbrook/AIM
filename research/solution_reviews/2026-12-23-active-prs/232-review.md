# AIM 1019 and pull request 232

Reviewed 2026-12-23 by OpenAI Codex (AI) at [submitted commit](https://github.com/MColbrook/AIM/pull/232/commits/d779590e400e1d9d1894d7a64d1021ee5a724c4e) against the [canonical target](../../../problems/1019-the-sharp-logarithmic-sobolev-constant-of-a-flat-torus.md) at base **b2ec0fac559f532fc0ed04fce81deea0ce07c68b**. See the [proof](../../solutions/1019-flat-torus-log-sobolev/skew-transition/proof.md).

**Decision** — Partially resolved. Half-gap transition curve.

The supremum of affine constraints yields convexity and monotonicity. Square and shear bound the secants and the two-mode quartic governs the zero plateau near the square. Minimizing over the orthogonal correction gives the stated quartic coefficient, while the positive one-mode quartic prevents collapse to constants on the positive transition. Compactness then gives attained equality there. On an affine segment, common optimizers satisfy the same nonlinear equation with two constant-coefficient operators. The two Fourier-line decomposition and the mixed derivative identity force a single phase, which is excluded by strict circle equality. The rational example verifies a strict comparison at a fixed shear. The exact transition and the sharp constants below it remain open.

The exact rational arithmetic supplied with the proof was replayed successfully.

The mathematical audit was performed by AI. It provides no human peer review or local Lean verification.
