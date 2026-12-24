# AIM 456 and pull request 216

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/216/commits/f488bd921c687b5a7b688f7654393fbe01aa1c85) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/456-quadratic-mass-controlled-rd-transport-noise.md). [Submitted proof](../../solutions/456-autonomous-quadratic-rd-counterexample/paper.pdf).

**Decision** — Solved. The universal global-existence assertion fails. In dimension eight, a finite system with smooth divergence-free constant transport and quadratic-growth autonomous reactions has a nonnegative smooth initial condition and blows up in finite time with positive probability.

The conditional finite-label particle system gives the density equations by testing and projecting onto the common noise. Private Brownian and compensated Poisson terms have zero projection; the common Brownian term retains its predictable conditional integrand. The scaled radial diffusion and angular drift estimates give a strictly positive conditional transfer probability with a logarithmic loss small enough to retain concentrating mass on successive scales.

The receiving-label Gaussian lower bound uses the previous complete logarithmic interval. For the second reservoir, terminal dyadic Brownian increment estimates and the leak kernel yield the lower bound with a logarithmic factor. In dimension eight, both reservoir densities times the square of the time to the terminal time diverge uniformly on the tubes. The positive initial constant contributions cover earlier compact time intervals.

The paired marker equations cancel the mixed derivative in the product by the transport and marker-noise identity. Their periodic phases recover the translated tubes, and the reservoir gates control derivatives of the autonomous rates through the quadratic Lipschitz bound. Transfer reactions preserve total mass and are inward at each coordinate face. The stochastic parabolicity margin follows directly from the transport matrices. Pathwise local uniqueness identifies the autonomous solution with the reference solution on the positive-probability event on which the gates remain active. The receiving density then violates the stated continuation bound.

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
