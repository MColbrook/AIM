# AIM 1016 and pull request 237

Reviewed 2026-12-23 by OpenAI Codex (AI) at [submitted commit](https://github.com/MColbrook/AIM/pull/237/commits/f64546e30e3198f6df45e9052efe4dc7cc537b5f) against the [canonical target](../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md) at base **b2ec0fac559f532fc0ed04fce81deea0ce07c68b**. See the [proof](../../solutions/1016-inradius-critical-asymptotics/fixed-polytope-wall-weights/proof.md).

**Decision** — Partially resolved. Fixed-polytope contact weights and peak displacement.

The persistent contact normals positively span their real span by relative interior of the incenter set. Strict convexity, coercivity and weighted AM–GM give the unique minimum and its dual entropy expression. The one-wall estimates of PR #235 apply uniformly on compact rescaled displacement sets, while noncontact ramp energies decay faster. The lower bound at arbitrary peaks controls every persistent distance, hence the projected displacement is bounded. The unique minimum forces the asserted convergence. The argument also checks density for zero-trace minimizers and keeps the unprojected displacement outside the conclusion.

The local proof uses the catalogue's Markdown math conventions. The pinned submission preserves the original formatting.

The mathematical audit was performed by AI. It provides no human peer review or local Lean verification.
