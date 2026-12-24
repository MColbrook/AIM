# AIM 165 and pull request 217

Reviewed 2026-12-23 by OpenAI Codex (AI) at [submitted commit](https://github.com/MColbrook/AIM/pull/217/commits/d43228c242476646586c6b42b10eb9520055fe87) against the [canonical target](../../../problems/165-stationary-noncolliding-billiards.md) at base **b2ec0fac559f532fc0ed04fce81deea0ce07c68b**. See the [submitted proof](../../solutions/165-stationary-noncolliding-billiards/paper.pdf).

**Decision** — Solved. Affirmative construction.

At the two real embeddings the quadratic form gives the split form and a positive definite norm. The product is a nonzero integer on nonzero lattice vectors. It prevents short vectors uniformly on the orbit. Mahler compactness and eventual constancy of the integral conjugates of the multiplication matrix and trace form prove compactness of the group quotient.

Passing to the closure of the compact projection makes the full split group action ergodic. The elementary matrix calculation promotes invariance under a horizontal shear to invariance under the full group. This checks spatial ergodicity without mixing over a random fixed orientation.

The direction window is rotation and spacetime-translation invariant. The norm bound excludes any simultaneous collision, and the opposite shear and Fubini exclude equal velocity directions through a nontrivial polynomial for each nonproportional lattice pair. A strict window hit and full support give positive probability of nonemptiness, which the horizontal ergodicity raises to one. Dilation gives unit separation and preserves a deterministic positive lower speed. Together these check every requirement of the stronger frozen AIM formulation. [Original question](https://arxiv.org/html/2605.23575v2).

The local package formats inline math in the target comparison. The original manuscript is preserved. This is an AI mathematical audit without human peer review or local Lean verification.
