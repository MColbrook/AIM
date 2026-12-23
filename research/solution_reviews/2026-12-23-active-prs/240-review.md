# AIM 496 and pull request 240

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/240/commits/62ad551d079808b7ae8d7e362d0cd095feeaa5bc) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/496-semilinear-galerkin-global-uniqueness.md). [Submitted proof](../../solutions/496-galerkin-uniqueness-3d/main.pdf).

**Decision** — Solved. The submission proves the full three-dimensional case, completing the catalogue target together with the existing two-dimensional result.

The mixed tetrahedra are grouped by vertex adjacency, so a nonnegative multiplier constant on each component preserves the pointwise sign on every element. On components of large diameter, the separated mixed tetrahedra provide small means at successive radii. The squared potential-kernel estimate has the single harmonic-series factor that yields the logarithmic tube bound.

The weighted dyadic cutoff converts that logarithmic factor to a vanishing gradient cost. The component mass estimate permits a middle size band with vanishing nodal cost. Small components have sufficiently small diameter relative to the multiplier variation, so replacing the multiplier by a componentwise constant gives a vanishing interpolation error.

The normalized residual sequence has a nonzero weak limit by the elliptic energy test and drift compactness, including b in L³. The sign-preserving tests give a weak multiplier inequality by lower semicontinuity. Mollifying bounded multipliers with the translation estimate admits the two superlevel truncations. The drift on the shrinking sets where the truncation gradient is nonzero rules out a nonzero limit. Secant potentials and invariance of domain then give existence and global uniqueness for the stated locally controlled reactions.

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
