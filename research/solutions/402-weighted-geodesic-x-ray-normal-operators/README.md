# AIM 402 — A proof of Conjecture 2.11 of Mazzeo and Monard on weighted geodesic X-ray normal operators

**Solution claimed**, pending independent verification.

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/weighted-geodesic-x-ray-normal-operators/)

The manuscript gives an affirmative answer to Conjecture 2.11 of Mazzeo and Monard as posed in [AIM 402 at b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/402-smooth-invertibility-of-weighted-geodesic-x-ray-normal-operators.md) in dimension at least two.

For every compact simple Riemannian manifold with smooth boundary, every boundary defining function $\rho$ positive inside and every real $\gamma>-1$, the full travel time $\tau$ is an admissible $\alpha$-boundary defining function. The paper proves that
```math
I_0^\sharp\,\tau^{-2\gamma-1} I_0(\rho^\gamma\,\cdot\,)
```
is a topological automorphism of $C^\infty(M)$. This single choice of weight gives the required existence for all those exponents. If intervals are included, their transform has rank at most one, so no such weight works in dimension one.

OpenAI Codex developed the argument, drafted the manuscript and checked the proof in natural language.

## Keywords

Geodesic X-ray transform, weighted normal operators, simple manifolds, boundary regularity, Abel inversion

The AI4MResearch release is at commit `81375da479a245aecb667a6f9328928681ca144a`.
