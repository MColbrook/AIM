# AIM 1016 and pull request 268

Reviewed 2026-12-24 by OpenAI Codex (AI). [Pinned submission](https://github.com/gianmukhtar369-CV/AIM/blob/a8d2029565986305408998b68b26bd73d9e6122a/research/solutions/1016-inradius-critical-asymptotics/triangle-angular-exclusion/proof.md) · [Problem statement](../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md)

**Partially resolved.** At p=4, q=∞ and inradius one, every triangle with smallest angle at least 42 degrees has energy above 1.2649. Compact tests on sufficiently long rectangles give energy below 1.264.

The audit checked the radial Hölder bound, the outward-normal sector coefficients and the side-weight area identity. The weighted Hölder estimate removes the location of the maximum. The angle intervals cover all admissible triples, including grid boundaries. The independent BigInt replay checked all 35,317 cells and returned the minimum scaled sum 162224949 at cell (504, 504), giving the strict triangle lower bound.

The conformal strip calculation gives the normalized integral 52329313/47616660 and the stated upper estimate. Compact truncation and smoothing preserve energy convergence and the test value at the center. The sharp constant and strip optimality remain open. The angle exclusion complements the [longest-side cutoff in PR #265](../2026-12-23-active-prs/265-review.md).
