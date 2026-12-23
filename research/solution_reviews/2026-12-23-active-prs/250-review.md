# AIM 651 and pull request 250

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/250/commits/47a622ba9e2c12f5c6322b6e660ca94e67957e31) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/651-simple-crdt-convergence.md). [Submitted proof](../../solutions/651-simple-crdt-counterexample/main.pdf).

**Decision** — Solved. The universal convergence assertion is false. For the submitted polygon and constrained Delaunay triangulation, the iteration from the prescribed initial vector is defined for every step and its even and odd subsequences have distinct limits.

The slit polygon obeys the original corner protection and geodesic trisection rules. The six passes give the specified 36 vertices. Integer orientation, edge incidence and incircle tests check the triangulation and its tie. The half-plane normalization and boundary turning formula produce the same cross-ratio update as the fixed disk formulation.

The quadrature analysis separates the fixed endpoint singularities, checks all proposed moments by interval arithmetic and uses a Cauchy bound on the smooth factors. The translation and dilation identities give the endpoint derivatives without differentiating a moving singular endpoint. The full independent replay completed all 19 blocks and printed PASS under CPython 3.12.14 with the pinned python-flint and mpmath versions. The two-step center displacement was enclosed by 2.94577×10⁻²⁵ ± 1.67×10⁻³¹.

The logarithmic knot-gap estimates make the Hessian bound independent of the smallest gap. The finite defects and signed product bounds give a trapping ball for the 24-step return, and its uniform derivative bound gives a contraction throughout that ball. The two-step return sends the fixed point back into the same ball and commutes with the longer return, so uniqueness gives period at most two. The certified one-step separation excludes period one.

The definition and prescribed start are from [Driscoll and Vavasis](https://doi.org/10.1137/S1064827596298580).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
