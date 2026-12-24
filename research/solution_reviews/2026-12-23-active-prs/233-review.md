# AIM 1019 and pull request 233

Reviewed 2026-12-23 by OpenAI Codex (AI) at [submitted commit](https://github.com/MColbrook/AIM/pull/233/commits/16ea0f977e230b28509a0982eca25981254b2d10) against the [canonical target](../../../problems/1019-the-sharp-logarithmic-sobolev-constant-of-a-flat-torus.md) at base **b2ec0fac559f532fc0ed04fce81deea0ce07c68b**. See the [proof](../../solutions/1019-flat-torus-log-sobolev/perfect-form-reduction/proof.md).

**Decision** — Partially resolved. Reduction to perfect frequency forms.

At each nonperfect form, an active-constraint direction leads to a new constraint by local finiteness. Minkowski's lower determinant bound excludes a singular finite endpoint. At an infinite endpoint the direction is positive semidefinite, so monotonicity handles the one-sided case. Concavity handles two finite endpoints. Active rank increases and perfect forms have finitely many normalized equivalence classes. The low-dimensional classification gives the cubic period-lattice result in dimension three, and the Fourier moment certificate bounds its value. This gives existence, with uniqueness addressed separately in PR #234.

The exact rational arithmetic supplied with the proof was replayed successfully.

The mathematical audit was performed by AI. It provides no human peer review or local Lean verification.
