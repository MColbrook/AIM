# 644. Does every closed topological four-manifold have a CW structure?

**Area:** Geometry and topology
**Status:** 🟠 SOLUTION CLAIMED
**Last checked:** 2026-12-24

## Problem statement

Is every closed topological four-dimensional manifold homeomorphic to a CW complex? Equivalently, can one give the manifold itself a CW cell structure, with its original topology?

Every compact manifold is *homotopy equivalent* to a finite CW complex. That weaker statement does not provide a CW structure on the manifold. Smooth and PL manifolds have CW structures, as do all compact manifolds of dimension at most three and all closed manifolds of dimension at least five. The closed topological four-dimensional case remains the question.

## Application

A CW structure would let cellular methods work directly on every closed topological four-manifold, including those without a smooth or PL structure. Distinguishing the manifold's own cell structure from its homotopy type matters in four-dimensional topology.

## References

1. A. Hatcher, [*Algebraic Topology*](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf), Appendix A, printed p. 529, following Corollary A.12. The author PDF asks whether all four-manifolds are CW complexes after restricting the discussion to closed manifolds.
2. S. Friedl, M. Nagel, P. Orson and M. Powell, [*The foundations of four-manifold theory in the topological category*](https://nyjm.albany.edu/m/2025/6p.pdf), *NYJM Monographs* **6** (2025), Definition 3.12, Theorems 3.13 and 3.16, and Question 3.15. This later survey explicitly says the four-dimensional CW-structure question is open even for closed manifolds.

## Status review

### Matching resolution claim (2026-12-24)

The paper claims that Freedman's closed simply connected topological $`E_8`$ manifold admits no CW structure.

[Claimed proof](https://hexagonmath.org/2612.05264v1) · [AI scope review](../research/solution_reviews/2026-12-24-literature-sweep/644-review.md)

### Earlier status review (2026-10-30)

The 2025 monograph separates an actual CW structure from the known finite CW homotopy type and explicitly repeats the question. Bounded later-result and announcement searches through 22 October 2026 found no complete resolution for closed topological four-manifolds. Local AIM and FURTHER problem searches found no admitted duplicate; a second book's problem list had already raised the same target and was reused as a source cue. The [audit](../FURTHER_problems/_tracking/b107-closed-four-manifold-cw-status-2026-10-22.json) records the source and search limits.


#### Online recheck, 2026-10-30

An actual CW structure on the given closed four-manifold is stronger than finite-CW homotopy type. The 2025 monograph and later topology discussion retain the distinction; Borel-rigidity counterexamples do not answer it.

Comparators and current-status sources: [status source 1](https://nyjm.albany.edu/m/2025/6p.pdf); [status source 2](https://doi.org/10.1112/plms.70101); [status source 3](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf). This bounded search found no matching complete proof, counterexample or complete-solution announcement; it is not a guarantee of continued openness or an independent audit of every cited proof.

## Collection provenance

Promoted from retained further problem **FURTHER-5ae025f3a95f7076** on 2026-10-30, with its editorial scores unchanged. The [replacement register](../research/catalogue-backfill-2026-10-30/README.md) preserves the former AIM identity for this reused number and the historical research path. Earlier dated AIM-number comparisons above describe the collection at that earlier date.
