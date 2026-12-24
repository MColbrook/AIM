# AIM 143 and pull request 201

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/201/commits/de9d882f1708de76c20dd6bf9afd78a224a3e13d) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/143-positive-entropy-billiards-near-ellipse.md). [Submitted proof](../../solutions/143-positive-entropy-billiards-near-ellipse/paper.pdf).

**Decision** — Solved. The manuscript constructs the requested sequence of physical billiard tables near the ellipse with semiaxes $`2`$ and $`\sqrt{3}`$.

The focal orbit admits disjoint perturbation slots and protected saddle passages. In the mixed saddle equations the nonlinear factors vanish on both axes. The rescaled fixed-point estimates and local reflection formula give each prescribed Hénon factor with a common signed area scale and with arbitrarily small physical wall displacement.

The exact ray action at a quotient periodic orbit is its physical chord-length sum. The calibration slots change the normalized action differences independently. The support margins preserve those equalities during link restoration, which supplies the zero-mean periodic splitting equations.

The derivative of each splitting is the phase derivative of the sum over all visits to the same wall profile. Unfolding aligns the two leading visits. For the folded visits, paired source coefficient derivatives cancel and the phase derivatives have contraction factor one half. The resulting inverse has a fixed loss in the higher estimates, so the tame surjectivity argument on vanishing sequences gives exact links and smooth convergence of the repaired tables.

The comparison map agrees with the physical return on the invariant island after a compactly supported generating-function extension. The positive-area island yields positive entropy for the normalized iterate, and transfer through the finite quotient gives positive entropy for the stated collision measure.

The island stability and folded-strip model were checked against [Berger and Turaev](https://arxiv.org/abs/1704.02473). The local-surjectivity input is [Kriegl and Michor, Proposition 51.19](https://www.mat.univie.ac.at/~michor/apbookh-ams.pdf#page=569).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
