# Target comparison for AIM Problem 454

The frozen target is [Hölder continuity for parabolic SPDEs with merely bounded transport noise](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/454-rough-transport-spde-holder.md#problem-statement). Theorem 1 in the [manuscript](aim454.pdf) gives an affirmative answer.

| Requirement in the original statement | Coverage in the manuscript |
| --- | --- |
| Scalar Itô equation on the flat torus in every dimension $`d\ge 2`$, with independent Brownian motions and deterministic smooth initial data | Theorem 1 states the same equation, domain, dimension range, noise and initial data. Section 2 applies comparison in the variational formulation. |
| Progressive measurability in time and sample, measurable spatial coefficients, the uniform bound on the drift and square-summed noise coefficients, and strict stochastic parabolicity after the half-noise correction | Theorem 1 uses these assumptions. Section 2 explains representative choices and local scaling. Sections 3–5 use only the corresponding bounds and the weak equation. |
| The variational solution in $`C([0,T];L^2)\cap L^2(0,T;H^1)`$, interpreted by spatial tests and Itô integrals | Theorem 1 specifies this solution and Section 2 checks the restart and source hypotheses. Section 6 identifies the regular representative with its $`L^2`$ value at every time. |
| One modification on one probability-one event, jointly Hölder on every compact positive-time strip | Section 6 obtains a summable probability bound over space–time cylinders, extends the continuous path on each strip, and constructs one jointly measurable representative that agrees on overlaps. |
| A positive exponent with denominator $`\lvert t-s\rvert^{\gamma/2}+d_{\mathbb T^d}(x,y)^\gamma`$ | Theorem 1 gives this seminorm with a deterministic $`\gamma=\gamma(d,M,\nu)>0`$, allowed by the target. The bound on the seminorm may depend on the sample and strip. |

Sections 3–5 derive the required estimates. The source results on local supremum bounds and variational Itô formulas are due to Dareiotis and Gerencsér. The manuscript derives its stronger local weak Harnack tail, estimates the influence of distant data, and obtains an iterated conditional moment contraction of the oscillation. Agresti, Sauerbrey and Veraar supply the variational restart result; their joint Hölder theorem concerns spatially smoother transport fields.
