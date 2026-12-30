# AIM 084 — Solution of the three-dimensional lattice-periodic Kelvin problem

**Solution claimed** pending independent verification.

We claim a complete solution of [AIM 084](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/084-kelvin-lattice-foam.md), the three-dimensional lattice-periodic Kelvin problem. We vary both the full-rank lattice of covolume one and the bounded measurable cell of unit volume and finite perimeter whose lattice translates tile space up to null sets.

Theorem 1 gives the exact minimum of half the perimeter as an integral determined by a mixed boundary problem on a triangle. Its value lies strictly between 2.6531380097 and 2.6531380103. We also characterize all minimizing pairs. Up to orthogonal transformations, the unique optimal lattice is body-centered cubic. On this lattice the minimizing cell is unique up to translation and null sets. It has six planar faces and eight curved hexagonal faces.

Theorem 2 goes beyond AIM 084 and establishes global quantitative stability for simultaneous changes of lattice and cell, with optimal quadratic order near equality and an optimal exponential rate at large strain. The results extend to unbounded representatives. We treat a single orbit of translates. The unrestricted Kelvin problem with several inequivalent cells per period remains outside this claim.

The source directory includes the exact-arithmetic verification programs and data. See Section J and run `sh inputs/verify.sh` from that directory.

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/three-dimensional-lattice-periodic-kelvin-problem/)

OpenAI Codex developed and checked the arguments, wrote and ran the verification programs, and drafted the manuscript under the author's direction.

## Keywords

Kelvin problem, lattice-periodic foams, minimal periodic foams with equal cells, body-centered cubic (BCC) lattice, body-centred cubic lattice, sets of finite perimeter, fundamental domains, quantitative stability

The AI4MResearch release is at commit `949d5640ad25a690f209edee03bf1d2d197e36fd`.
