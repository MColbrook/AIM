# AIM 443 and pull request 258

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/258/commits/dfefe58a698a0232a127ffa0390fc73e9c78f61e) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/443-spherical-convex-weinstock-inequality.md). [Submitted proof](../../solutions/443-spherical-convex-weinstock-inequality/main.pdf).

**Decision** — Solved. The geodesic ball is the unique maximizer up to isometry, at fixed boundary area for every dimension $`n\ge3`$ and every domain in the stipulated hemispherical class.

The first spherical harmonic radial mode is $`g=V/A`$. The balancing pole lies inside the body and is also in its dual cone, as follows from the boundary vector identity with nonnegative weights on inward supports. Convex area monotonicity and spherical isoperimetry select the smaller comparison radius and give a strictly positive volume deficit for a nonball.

For dimensions three through six, the summed harmonic Rayleigh quotient reduces the claim to the sign of the angular area remainder. The supporting hemisphere bounds, variance inequality using the second angular eigenvalue, and Poisson estimate bound that remainder on the radii used by the integer verifier. If equality holds, the tangential part of the vector Steklov equation forces the boundary normal to be radial.

For boundary dimension at least six, the one-sided inner parallel area derivative follows from outer tubes of inner bodies, their curvature coefficient, and the spherical Alexandrov–Fenchel bounds. This includes nonsmooth inner levels. Projecting the ball mode on these levels yields the energy saving $`W(R)\mathcal D`$. The trace comparison uses a strictly smaller coefficient on the finite bands, so it gives strictness for a positive deficit. The far tangent comparison and the bulk moment estimate under contracting mean curvature flow cover all parameters when the boundary dimension is at least 200.

The middle-dimensional trace proof uses an isoperimetric comparison on a deformed radial graph and an angular Poisson comparison with the truncated-volume pole. The interval conditions bound the capacity and the pointwise remainders on closed cells. The shared endpoint checks join the angular and deformation ranges to the analytic and small-volume exclusions.

I replayed the submitted `certificate/verify.sh` in Ubuntu under WSL with Python 3.12.3 and g++ 13.3.0, retaining the supplied strict floating-point flags. All four low-dimensional integer checks passed. The final coverage checker reported `All comparison intervals match, m=6 to 199`.

The geometric inputs were checked against the [spherical Alexandrov–Fenchel theorem](https://arxiv.org/abs/2609.13829) and [spherical curvature-flow theorem](https://arxiv.org/abs/1308.1607).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
