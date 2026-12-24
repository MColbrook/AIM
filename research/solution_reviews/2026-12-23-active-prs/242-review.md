# AIM 518 and pull request 242

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/242/commits/260c77feda63e10be23c2c4cfbf5b2358c17ef55) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/518-whitney-extension-with-a-2-d-test-threshold-and-single-exponential-loss.md). [Submitted proof](../../solutions/518-whitney-extension/main.pdf).

**Decision** — Solved. The proposed Whitney finiteness principle holds with the exact test size 2^D and a loss bounded by exp(γD^p) with absolute constants.

The binary-tree procedure decomposes a relation among point evaluations while preserving its expectation. Each strict change removes an active leaf and leaves the root relation zero. In the final support there are at most D genuine branchings on each path. Ordering the larger child before the smaller one gives the two different expected-cost recurrences, and the product of factors of two is bounded by the original leaf count.

Single-linkage cluster distances are monotone along paths and give both the required separation and the diameter estimate. The support-function duality applies to a closed sum of polynomial traces and a compact set. Short relations are bounded using the jets of the given local extensions, and the tree decomposition extends the bound to every relation.

Localizing each polynomial difference at its cluster introduces inverse powers of only that merge scale. Taylor remainder estimates supply the cancelling powers, so the derivative and seminorm bound is polynomial in the finite cardinality. Applying the existing finiteness theorem at its larger single-exponential test size then gives the claimed absolute single-exponential loss for arbitrary data sets.

The final step uses the finite-test and loss bounds in [Carruth, Frei-Pearson and Israel](https://arxiv.org/abs/2109.03770v2).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
