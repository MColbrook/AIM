# AIM 074 and pull request 255

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/255/commits/dcb2611c67f03adb9805ce7c56015e2157b5b6f9) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/074-inhomogeneous-boltzmann-regularity.md). [Submitted proof](../../solutions/074-hard-sphere-smooth-nonuniqueness/paper/main.pdf).

**Decision** — Solved. The frozen uniqueness assertion fails for pointwise smooth solutions. The stationary Maxwellian and strictly positive global smooth solutions with prescribed increasing bounded energy share the same admissible initial datum.

The collision coordinates produce the factor $`8\pi^2`$ multiplying the minimum-of-four-speeds kernel. The tail term $`C_0F=4r^{-1}\int_r^\infty sF(s)\,ds-rF(r)`$ cancels on $`r^{-6}`$. The residual is $`O(r^{-7})`$ by the triangle and lower-order loss estimates. With mass one, differentiating $`r^4\int_r^\infty sF(s)\,ds`$ shows that the energy flux is $`4\pi^2\alpha(t)`$. The truncation applies to the profile and passes to the integrable residual.

The zero-trace weighted space admits the claimed strongly continuous semigroup by consistent compact-support solutions and the weighted maximum estimate. The $`r^{-7}`$ correction contributes $`\alpha'(t)r^{-6}`$ to the linear operator and leaves a smooth zero-trace defect. The time-translation Volterra argument gives all time derivatives, and the scalar mass identity removes the added term in the pointwise equation.

At finite negative maxima the retained gain and loss coefficient $`B_e`$ is nonnegative for large radii by mass one and the tail bound. The triangle mixed terms and compact-radius loss give the required linear estimate on the negative part. The independent positive weighted maximum estimate, with an energy bound fixed by the prescribed trace, supplies global continuation. Rewriting the equation in squared speed gives smoothness through velocity zero by successive Banach-space estimates.

An integrable smooth trace flat at zero gives a positive global solution with energy distinct from that of the stationary Maxwellian. Spatial homogeneity is admissible on the stated torus, and the frozen target applies rapid decay to the datum. The construction does not settle all-data global regularity in an energy-admissible solution class.

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
