# AIM 408 and pull request 199

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/199/commits/8173f08a1f9a172d660dabd7b83ff85967f0257d) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/408-polynomial-anisotropic-minimal-graphs.md). [Submitted proof](../../solutions/408-polynomial-anisotropic-minimal-graphs/paper.pdf).

**Decision** — Solved. Every polynomial solution is affine in both stipulated dimensions for the full uniformly elliptic $`C^{2,1}`$ class.

The ambient calibration gives minimizing translated dilations. Local volume convergence yields the cylindrical superlevel boundaries of the leading term, and the bounded cap cost passes minimization to the restricted horizontal integrand. The two-phase density proof gives the exact zero boundary; the two-dimensional absolute-minimizer regularity applies to the transverse Taylor cone. If the leading zero boundary is planar, regular convergence contradicts the fixed positive vertical component of the original graph normal.

On a regular cone the angular Jacobi operators at exponents $`\ell`$ and $`-(d-3)-\ell`$ are adjoints. The positive ground-state transform yields a positive paired solution, and the geometric mean of two positive solutions gives a strict supersolution at every intermediate exponent. The resulting degree restriction and local Harnack comparison of nested polynomial level graphs force a hyperplane in dimension four. In dimension five the only nonflat component is one full-rank indefinite quadratic factor with a positive cofactor. The root multiplicity and degree give $`0\le j<m`$ for the cofactor degree.

For a constant cofactor the averaged hyperbolic energy equation has regular solution proportional to $`1+v^2/2`$ on the first interval. Its second independent branch is excluded by logarithmic divergence at zero or failure of Lipschitz continuity of the second derivative at one. The remaining solution violates continuity at the other axis.

For a nonconstant cofactor the normalized vertical translations limit to a positive cylindrical Jacobi field. Harnack and algebraic normalization give the same scaling exponent at every fixed point, and inversion on a finite set of heights yields the limiting polynomial. Its large-height Jacobi limit and the paired exponent argument force degree $`m`$ and scaling $`(D-1)/m`$. Rouché's theorem identifies the relevant cluster, whose centroid is analytic. The positive limiting linear coefficient at that center would require an integer order of vanishing equal to $`D-1-(D-1)/m`$, which is impossible for $`2\le j<m`$.

The regularity input was checked against Corollary 3.2 and its following remark in [Schoen, Simon and Almgren, Part I](https://doi.org/10.1007/BF02392238).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
