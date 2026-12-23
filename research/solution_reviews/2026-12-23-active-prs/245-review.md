# AIM 105 and pull request 245

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/245/commits/58c9e3365585968b822eb1a9d0140b847c6db868) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/105-baur-high-field-disk.md). [Submitted proof](../../solutions/105-baur-high-field-disk/paper/main.pdf).

**Decision** — Solved. The equal-area disk minimizes the kth magnetic Dirichlet eigenvalue for every bounded simply connected planar domain, k ≥ 2, and B|Ω| ≥ 2πk.

The Kummer-series coefficients give a disk mode at the comparison energy, and zeros for the lower angular frequencies provide the full trial subspace. The factorized operator and boundary current identities use the unshifted magnetic convention of the target.

A putative lower spectral subspace gives a negative form on its magnetic derivatives after projecting away the adjoint kernel. Smooth Fourier truncation maintains strict negativity. Zero trace would contradict the boundary identity, giving injectivity of the positive-frequency trace. The odd Blaschke parametrization and Borsuk–Ulam argument then produce unit boundary modulus and winding at least k.

For almost every modulus level, the phase circulation is fixed by the boundary winding and flux. Coarea and isoperimetry yield the stated scalar inequality. The increasing disk mode solves the Riccati identity and gives a nonnegative derivative for the monotone integration step, which allows jumps in the level area. At equality of the flux threshold the boundary identity alone gives the contradiction. Conformal exhaustion and rescaling preserve the flux and extend the bound to the unrestricted simply connected domains.

The area and field normalization matches the simply connected formulation in [Lotoreichik and Morin](https://doi.org/10.1007/s12220-026-02363-7).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
