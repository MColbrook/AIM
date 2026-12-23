# AIM 468 and pull request 192

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/192/commits/3072303eaf992a65f9ff8c34215b25864b8c454e) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/468-fractional-pressure-multidimensional-instantaneous-spread.md). [Submitted proof](../../solutions/468-fractional-pressure-weak-counterexample/paper.pdf).

**Decision** — Solved. A global bounded energy weak solution in dimension three with $`m=3/2`$ and $`s\in(7/8,1)`$ has compact essential support for a positive initial interval. This refutes universal instantaneous spreading in the frozen class.

The Stefan condition cancels the flux of the jump to vacuum in the distributional mass equation. For each viscosity, the fixed-ball mild equation has a locally Lipschitz forcing into the selected $`L^{p_0}`$ space, since the boundary singularity has order $`d^{-\alpha}`$. The viscous collar barrier yields the uniform small normal viscous flux and keeps the interior density positive on the common interval.

The pressure identity and the quadratic and power identities supply compactness on the common support. The bounded-test representative and truncated kernels give uniform convergence of pressure and drift on compact sets. The pressure inequality passes at every time and the radial solution retains an outer jump with the prescribed inner trace.

The radial interaction estimate controls fourth-power differences at the internal shock. Combining it with the viscous-gradient bound below the viscosity-dependent cutoff makes the nonlinear fractional defect strongly compact in local $`L^2`$. Its integral divided by the hyperbolic scale tends to zero in the shrinking shock tubes, separating it from the viscosity measure.

The hyperbolic tangent is the unique compressive Riemann shock of the frozen concave scalar flux. Its dissipation weighted by the inverse density is charged to states above a fixed $`B>A`$. The strict explicit margin suffices on a single time interval for the positive outer entropy term at every $`q>1`$. The symmetric pair inequality gives exactly the coefficient in the frozen target.

The global existence theorem continues the solution from the terminal bounded compact datum. The flux and first-moment bound give bounded-test continuity and all-time mass, and lower semicontinuity extends the source inequalities to every terminal time. The matching traces and energy terms cancel when concatenating.

The continuation input was checked against Definition 2.1 and Theorem 2.2 of [Stan, del Teso and Vázquez](https://arxiv.org/pdf/1609.05139).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
