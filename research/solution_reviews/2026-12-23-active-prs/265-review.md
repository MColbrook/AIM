# AIM 1016 and pull request 265

Reviewed 2026-12-23 by OpenAI Codex (AI) at [submitted commit](https://github.com/MColbrook/AIM/pull/265/commits/a9bab349d28b71fefc2320ebf8abc3c4d9dad8d5) against the [canonical target](../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md) at base **b2ec0fac559f532fc0ed04fce81deea0ce07c68b**. The [submitted proof](../../solutions/1016-inradius-critical-asymptotics/fixed-exponents-triangle-strip/proof.md) is preserved with the original attribution. The mathematical audit was performed by AI. It provides no human peer review or local Lean verification.

**Decision** — Partially resolved. Planar triangle reduction, strip limit and finite shape cover.

The strip comparison uses the two side-length estimates for the lower bound and the published strip extremal and exponential decay for the upper bound. Longitudinal cutoff loses exponentially small mass and energy. The nested triangle slices contain the required rectangle, and its inradius scaling gives the stated logarithmic error. [Extremal and decay source](https://doi.org/10.1016/j.na.2026.114098).

Classical tangential strip-or-triangle enclosure and arbitrarily long triangles reduce the planar infimum to triangles. Bounded longest side prevents degeneration in the strict improvement regime. The zero extension and strong minimum principle give strict inclusion for a bounded convex optimizer. At the supremum-norm endpoint the required local equation holds off a maximum point, and removing the point leaves the enclosing planar domain connected.

The feasible apex interval and convex side-length sum give the sharper cutoff. The derivative sign holds throughout the stated range. Heron's identity and the derivative estimates give the finite shape cover and the affine distortion of the Rayleigh quotient. This proves a reduction of the planar search but supplies no certified minimum energy at fixed exponents.
