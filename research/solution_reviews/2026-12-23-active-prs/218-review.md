# AIM 322 and pull request 218

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/218/commits/e4aec6e0a078b2211ce7d2594467c0128870aa30) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/322-generalized-wright-global-attraction.md). [Submitted proof](../../solutions/322-generalized-wright-global-attraction/paper/manuscript.pdf).

**Decision** — Solved. The submission proves global attraction for every continuous history and every feedback in the frozen class with $`0<-f'(0)<\pi/2`$.

The method-of-steps construction, sign excursions and boundedness give a compact limit set of histories. The Schwarzian inequality makes the inverse square root of the nonzero increasing derivative strictly convex. Its tangent bound yields the normalized rational comparison on the relevant component, including when the feedback has an extremum.

The ordinary-sector proof uses the strict slope and the Fourier cutoff identity. For the curved comparison, the extremal positive and negative excursions of complete limit trajectories give amplitude and hitting-time constraints. The two profiled delay arcs yield the reduced gain inequalities with the correct directions of all trajectory comparisons.

The local fixed-point expansion with explicit remainders excludes positive depths up to $`1/100`$. The outer comparison and excursion bounds reduce the remaining possible depths through $`7/10`$ to overlapping closed interval tests. Their normalized rate bounds apply uniformly for the strict slope interval.

The independent arithmetic replay on Windows with Python 3.12.14 and NumPy 2.4.4 matched the local result with 4,096 cells and 26 fixed-point iterations. The five outer bands matched the submitted leaf counts and exact minimum gaps, with 355, 116, 162, 32 and 58 leaves respectively. A temporary copy of the top-level runner increased its subprocess timeout from 720 to 3,600 seconds after the initial timeout. The replay used the submitted tests, inputs and arithmetic.

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
