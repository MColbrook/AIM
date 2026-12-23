# AIM 156 and pull request 207

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/207/commits/001d2fcf9e02c6b97c4963951c9479dfc3e21f5e) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/156-eikonal-entropy-concentration.md). [Submitted proof](../../solutions/156-eikonal-entropy-concentration/paper/main.pdf).

**Decision** — Solved. All the stipulated $`C^{1,1}`$ entropy productions are concentrated on the approximate jump set, under the frozen hypotheses alone.

The two signed antipodal atoms of the minimal kinetic measure off the structural jump locus are detected by the sine and cosine odd entropies. Their variations and the structural vanishing theorem exclude sets of sigma-finite length there. The mean-oscillation and two antipodal one-sided density tests yield an approximate unit value and differentiability of the local stream potential at almost every remaining marginal point.

The averaged rotation estimate controls the joint corner flux measure by cubic increments. The two-endpoint flux has the prescribed jumps; subtracting the angular derivatives of the corner family and the correction with cotangent coefficient leaves a uniformly regular entropy. This produces the two oppositely oriented angular currents with the same positive longitudinal direction.

Removing cycles preserves the angular graph mass. On each spatial fiber the removed purely angular divergence-free current has zero normal component on an angular slice, by the shrinking test in the normal variable. In the arc representation the graph mass becomes continuous singular angular variation and the other endpoint derivative is singular relative to it. The conditional first endpoint law is Lebesgue on either ensemble.

The strip comparison uses the ordinary occupation measure to take the ambient mean trace on the reference graph. For separated first endpoints the chord sign gives the required ordering in forward time and its reversed form. The compensated displacement at singular turns and dyadic selection separate the first endpoints at a common scale. The countable infimum barriers therefore contain the projected angular graph mass.

The odd corner identity detects the two antipodal atoms of the remaining marginal on their Borel graphs. The resulting countable union of Lipschitz graphs has sigma-finite length, so the remaining marginal vanishes. The cubic-increment domination then applies to all of the stipulated entropies.

The structural facts and the local increment estimate were checked against [Marconi, Corollary 3.4 and Lemma 3.5](https://doi.org/10.1007/s00205-021-01704-w) and [Lamy, Lorent and Peng, Lemma 5.1](https://arxiv.org/html/2504.20933v1).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
