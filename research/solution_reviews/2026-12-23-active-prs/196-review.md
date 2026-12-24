# AIM 573 and pull request 196

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/196/commits/17b01652a07f9961580a7726830fd29e2244a073) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/573-unimodal-pachner-connectivity.md). [Submitted proof](../../solutions/573-unimodal-pachner-connectivity/main.pdf).

**Decision** — Solved. The stated generalized or ideal triangulations with the same internal-vertex count and at least two tetrahedra have a common descendant by legal 2–3 moves.

The arbitrary-order path reduction removes one descending move at a time if a seed followed by an ascending tail can be joined. The relative bipyramid argument fixes the exterior face occurrences and their affine coordinates. It therefore keeps the conclusions of the local replacements after arbitrary allowed exterior identifications.

The marked paths transport in characteristic edge-link disks. The separator replacement gives distinct protected occurrences and free neighbors, and the multiplicity reduction clears repeated marks. The single-face preparation gives distinct edge labels at the marked slots with an unused third edge. The noncrossing chord condition selects a boundary interval with at most one terminal mark.

The two relative shortening words restore the seam and respect the affine attachments. The cut of the link disk preserves the order of all other incidences. The lexicographic measure decreases even when a defective mark is refreshed, and the final one-buttress comparison yields the positive join. The standard-library verifier was replayed locally and checked the separator, seed, slide, shortening, two-cell insertion and final join.

The scope matches [Burton and He’s conjecture](https://doi.org/10.1007/s00454-025-00735-4).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
