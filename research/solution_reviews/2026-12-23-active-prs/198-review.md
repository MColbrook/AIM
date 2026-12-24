# AIM 483 and pull request 198

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/198/commits/68efb6bc39294bc32ee25cd3232c776f81727f23) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/483-nonlinear-diffusion-renormalization-mass-conservation.md). [Submitted proof](../../solutions/483-nonlinear-diffusion-mass-conservation/paper.pdf).

**Decision** — Solved. A five-component interval example satisfies the full truncated identity, the stated initial data and diffusion-energy bounds, yet violates conservation of a linear reaction invariant on a positive time interval.

The first two concentrations share a prescribed mass spike and diffusion potential. The scaled time derivative of the spike equals the second spatial derivative of its potential, so their residuals cancel exactly. The heat background dominates the potential corrections and keeps the affected concentrations positive.

The entropy residual has a strictly negative limiting integral after multiplication by time. A third component redistributes this integral into a pointwise entropy bound. The scaling inequalities give finite energy of all diffusion half-powers. The two bounded auxiliary components recover space and time in the autonomous reaction; the gates turn off the apparent singularity at every finite state and preserve the face conditions and the reaction invariant.

The profiles are classical away from time zero. Compact concentration support of the test derivatives gives integrability of every reaction and diffusion term, and bounded convergence gives the prescribed truncated initial trace. The mass spike still contributes its fixed excess to the untruncated invariant. The cited existence result supplies a continuation from the bounded positive-time profile, and the truncated endpoint terms cancel when the two time intervals are joined.

The continuation uses [Fellner, Fischer, Kniely and Tang, Theorem 1.3](https://doi.org/10.1007/s00332-023-09926-w).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
