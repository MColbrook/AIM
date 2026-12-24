# AIM 160 and pull request 243

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/243/commits/59e3f7d4b0de202ca795dec3bc0c2b2870aa05d2) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/160-two-dimensional-wall-transport.md). [Submitted proof](../../solutions/160-two-dimensional-wall-transport/paper/main.pdf).

**Decision** — Solved. The optimal steady planar Nusselt number has order Pe^(2/3)/(log Pe)^(4/3) for the fixed period in AIM 160. In particular, the proposed lower bound of order Pe^(2/3) fails.

The weak heat equation gives the same Nusselt flux for each test profile with the two prescribed wall values. The stream function is periodic, has zero trace and normal derivative at the bottom, and is constant under advection. Cutting off in the stream function thus creates only a diffusion cost. The primitive of the cutoff bounds the horizontal advection term after integration by parts.

The primitive of the squared cutoff derivative and the zero bottom normal derivative bound the diffusion cost by the localized Hessian integral. The height strips are disjoint and the stream-function derivative bands are disjoint. Their weighted strip overlaps are geometrically summable. Squaring the sum of the flux tests therefore gives the claimed logarithmic improvement with the prescribed enstrophy normalization.

The lower construction uses the known planar branching estimate. The integer frequency choice fits the period, the final layer has comparable thickness and wavelength, and smoothing the joins preserves the required normalization. The variational lower bound uses exactly the velocity rescaling that saturates the enstrophy budget.

The comparison uses [Doering–Tobasco’s variational formulation and planar construction](https://arxiv.org/abs/1712.08945v2) and the formulation in [Kumar’s conjectures](https://arxiv.org/abs/2205.03367).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
