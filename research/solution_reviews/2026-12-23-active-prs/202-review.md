# AIM 180 and pull request 202

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/202/commits/75b59fcce19c699981c4011afafb730b3596505c) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/180-activated-random-walk-density.md). [Submitted proof](../../solutions/180-activated-random-walk-density/manuscript.pdf).

**Decision** — Solved. For every positive sleep rate, the expected stationary sleeper density in the stated killed square converges to the iid Poisson fixation threshold on the square lattice.

The saturation sampler applies to the specified uniform drive; extra deterministic input can move on reserved occupied sites before the saturated continuation. Moving all actual local arrivals to the start keeps the corresponding instructions legal. The fixed-input count comparison uses the nonnegative killed Green inverse. The exit criterion then gives the limiting lower mean and lower tail.

The pressure limit follows by tiling and summing over the deterministic inlet rows before selection. If the negative-field slope exceeded the fixation threshold, the resulting tile lower tails would exclude approximate maxima of the Poisson-input odometer. The Green martingale identity, the boundary exit estimate and the internal aggregation cover bound control this uniformly in the outer square, giving fixation by monotone exhaustion.

The small-field comparison groups inlets by variation and uses a relative exponential top-up estimate before summing over the fine profiles. It gives a positive-probability low-density event. The limiting occupation potential has a small Hessian deviation on that event. Quantizing its coarse values and counting second differences gives the norm and entropy trade-off needed to approximate most ports. Independent deterministic tests in the fine tiles would make the low event too rare if the mean had a subsequence above the threshold.

The finite-graph sampler is from [Levine and Liang](https://arxiv.org/abs/2110.14008v3). The earlier density theorem addresses the line. [Hoffman, Johnson and Junge](https://arxiv.org/abs/2406.01731).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
