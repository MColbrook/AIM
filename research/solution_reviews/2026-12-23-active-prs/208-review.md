# AIM 484 and pull request 208

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/208/commits/70e9d44c4698ce01cca6f36d6b561e4490b4ac2f) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/484-complex-balanced-pde-global-attractor.md). [Submitted proof](../../solutions/484-complex-balanced-pde-global-attractor/paper/main.pdf).

**Decision** — Solved. The bounded classical solution converges in L¹ to the positive equilibrium in its stoichiometric class, including classes containing boundary equilibria and for arbitrary positive diffusivities.

Bounded polynomial losses give the scalar lower Duhamel inequality. The common Neumann generator makes all heat operators in the iterated production inequality commute and gives smoothing after a positive interval. Sorting the untreated species by the final-time means lets already compared reactants be bounded by the receiving mean. This proves the uniform two-sided comparison one species at a time.

Spatial integration gives exact mean dynamics with rates bounded above and below by positive constants. Complex balance supplies a return path for every directed edge. In the affine approximation, induction raises the coordinates with sufficiently large limiting exponents, and the offset shifts glue the local families. The active slopes order the monomials at every cut. Each downward cut flux is dominated by an upward crossing from a lower source, giving a compact invariant set for the means with the stated time-varying rates.

The comparison transfers positivity from the means to the full solution. Relative entropy decreases, and along a sequence of small dissipation the diffusion term makes the state spatially constant while the reaction terms enforce equality of normalized monomials. The orthogonality condition and strict convexity identify the limit as the positive equilibrium, and entropy monotonicity upgrades the convergent subsequence to full convergence.

The prior PDE formulation and the boundary-equilibrium obstruction appear in [Desvillettes, Fellner and Tang](https://doi.org/10.1137/16M1073935).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
