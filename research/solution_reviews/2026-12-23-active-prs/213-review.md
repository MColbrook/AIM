# AIM 265 and pull request 213

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/213/commits/72994b3b0d00338f95213bd55c693f79ce919e33) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/265-outer-length-billiard-integrability.md). [Submitted proof](../../solutions/265-outer-length-billiard-integrability/manuscript.pdf).

**Decision** — Solved. A smooth positively curved planar body with the stated invariant foliation of its entire exterior has elliptical boundary.

The ordered tangent coordinates give the cited generating function and positive twist. The local extension to a full exact twist cylinder preserves the chosen compact invariant curve, so the Birkhoff graph theorem applies to the stated continuous leaves. The positive angular Jacobi field on differentiability points gives nonnegativity on every segment by continuity, and the nonzero off-diagonal entries rule out a null vector by enlarging the segment.

The Riccati identity with inverse-radius weights cancels its coboundary on compact invariant annuli. The combined density is integrable at both endpoints of the angular strip. Subtracting the mixed logarithmic derivative and integrating the chord-angle term leaves the signed integral with the required inequality.

The two real asymptotes of the normalized projection cancel the logarithmic integration boundary term. Pairing the two branches at a common projection coordinate leaves only an odd function and the derivative of the chord length, each of integral zero. Equality makes both normalized functions affine and the graph heights integrate to the two sides of a single ellipse.

The map and its generating-function convention agree with [Bialy and Tabachnikov](https://arxiv.org/abs/2603.05998).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
