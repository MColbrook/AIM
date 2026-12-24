# AIM 465 and pull request 188

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/188/commits/e935d80d11de6bb1be37c56a874e65b757cdad1c) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/465-nonlocal-obstacle-minimal-smoothness.md). [Submitted proof](../../solutions/465-nonlocal-obstacle-minimal-smoothness/paper/manuscript.pdf).

**Decision** — Solved. The interior $`C^{1+s}`$ bound holds for every indicated noninteger $`\beta>1+s`$, including arbitrary bounded exterior data.

The angular Lipschitz kernel bound gives a compensated integrable tail for growth $`1+s+\tau`$ when $`\tau<s`$. A compact test bounds the otherwise undetermined forcing constant. The half-space Liouville argument applies tangential differences before using one-dimensional classification, and the resulting affine quotient expansion follows by least-squares blow-up and orthogonality.

The known positive half-ball permits Dirichlet decomposition into the thin exterior strip, separated data, oscillatory forcing, and scalar forcing times torsion. The Poisson strip estimate and the torsion lower bound at distance of order the strip width control that scalar with the needed smallness. The quotient estimate then applies uniformly after removing the strip datum.

Local compactness on finite cutoffs and compensated increment convergence produce the half-space blow-up at any actual free-boundary point in the strip. The strictly positive compensated operator difference on the negative side preserves the free-boundary point and excludes positive pockets. Matching at fixed scaled heights before sending the height to infinity determines the signed trace and validates the improved shifted value bounds.

The tail improvement uses the quotient remainder on fixed annuli and compensated growth outside them. First failure of the stronger gradient decay either activates the nondegenerate iteration or gives the endpoint gradient estimate directly. Finally the local positive-phase equation for each derivative has bounded forcing from a separated tail. Interior Hölder estimates and the free-boundary point estimate give the full $`C^{1+s}`$ norm.

The compactness and classification input was checked against [Ros-Oton, Torres-Latorre and Weidner](https://arxiv.org/pdf/2306.16751), and the one-dimensional higher Liouville input against [Abatangelo and Ros-Oton](https://arxiv.org/pdf/1909.10339).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
