# AIM 664 and pull request 241

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/241/commits/c3651425a8fb78aa37da832e6cdf6e958b438a14) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/664-sharp-uniform-approximation-widths-for-small-mixed-holder-smoothness.md). [Submitted proof](../../solutions/664-mixed-holder-widths/paper/main.pdf).

**Decision** — Solved. The Kolmogorov widths have order n^(-r)(log n)^(d-1+r) for every d ≥ 3 and 0 < r < 1/2 in the stated complex uniform norm.

The rectangular convolution functions attain their common maximum at all chosen points. Applying the mixed differences to the product kernels gives a product estimate. The factor from the common volume separates into geometric weights and makes the sum over all selected shapes satisfy every mixed difference inequality, including the empty-subset bound.

On each line of rectangles, a point hits a consecutive interval of shapes. The exact intersection volume yields the geometric hit-tail bound. Independence across points controls the exponential moment with the stated constants. Averaging in the spatial point and applying Markov’s inequality produces a positive-measure family whose sets above half-height have exponentially small volume in the shape parameter.

Each tuple excluded by one selected function lies in the corresponding Cartesian power of its large-value set. Greedy selection gives the required packing size. A real-volume bound in a complex approximation space uses twice its complex dimension. Taking the least admissible dyadic scale gives the extra factor of (log n)^r and the finitely many small n follow from the first scale.

The matching bounds use [Temlyakov and Ullrich, Theorem 6.2](https://arxiv.org/abs/2012.11983v2) with the index shift and smoothing explained in the manuscript.

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
