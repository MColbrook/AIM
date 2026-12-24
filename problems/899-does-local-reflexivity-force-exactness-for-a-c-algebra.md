# 899. Does local reflexivity force exactness for a C*-algebra?

**Area:** Operator algebras and functional analysis
**Status:** 🟠 SOLUTION CLAIMED
**Last checked:** 2026-12-24

## Problem statement

Let $`A`$ be a $`C^*`$-algebra that is **locally reflexive** in the usual operator-space sense: finite-dimensional pieces of its bidual $`A^{**}`$ can be approximated inside $`A`$ by completely contractive maps in the point weak-$`*`$ topology. **Must $`A`$ be exact?** Here exactness means that the minimal $`C^*`$-tensor product with $`A`$ preserves every short exact sequence of $`C^*`$-algebras. Equivalently, can an ordinarily locally reflexive but nonexact $`C^*`$-algebra exist?

The question ranges over all $`C^*`$-algebras; it does not impose separability, unitality, a group-algebra form or an approximation property. The corresponding implication for arbitrary operator spaces is false, so the $`C^*`$-algebra condition is essential.

## Application

Exactness governs whether tensoring by $`A`$ preserves quotient structure. An affirmative answer would turn the more local bidual-approximation property into a test for this global tensor-product behavior. A counterexample would separate two central regularity properties of $`C^*`$-algebras.

## References

1. G. Pisier, [*Introduction to Operator Space Theory*](https://bpb-us-e1.wpmucdn.com/sites.northeastern.edu/dist/4/7815/files/2024/07/Pisier.pdf), Cambridge University Press, London Mathematical Society Lecture Note Series **294** (2003), Remark 18.20, printed p. 313. The question is stated there, alongside the operator-space distinction.
2. J. Peterson, [*Open problems in operator algebras*](https://www.math.uwaterloo.ca/~j37peter/problems.html), Problem $`C^*.2`$, page updated 15 May 2026. The list identifies this exact ordinary $`C^*`$-algebra question as still open to the author's knowledge.
3. H. Nishikawa, [*$`C^*`$-exactness and property A for group actions*](https://arxiv.org/html/2407.16130v3), *J. Functional Analysis* (2025), DOI [10.1016/j.jfa.2025.111164](https://doi.org/10.1016/j.jfa.2025.111164), Introduction and Theorem A. Its exactness result concerns a restricted family of algebras.
4. Z. Dong, [*Kirchberg's conjecture in the system of Hilbert space factorable mapping spaces*](https://link.springer.com/article/10.1007/s11425-018-9470-3), *Science China Mathematics* **63** (2020), 1125–1138. Its negative result uses modified notions in a mapping system and does not settle the ordinary question above.

- [Pingchuan Dong and Zhe Dong, Local Reflexivity and Exactness for Reduced C*-Algebras of Wreath Products (26 October 2026)](https://arxiv.org/abs/2610.34695). Added in the 2026-10-30 recheck.

## Status review

### Matching resolution claim (2026-12-24)

The paper claims a reduced group C*-algebra which is ordinarily locally reflexive and nonexact.

[Claimed proof](https://arxiv.org/abs/2612.04945v1) · [AI scope review](../research/solution_reviews/2026-12-24-literature-sweep/899-review.md)

### Earlier status review (2026-10-30)

**Known cases:** The new 26 October 2026 Dong-Dong preprint proves the implication for reduced C-star-algebras of specified wreath products and explicitly calls this partial. It provides non-locally-reflexive nonexact examples, not locally reflexive nonexact counterexamples or a theorem for every C-star-algebra.

**Remaining target:** Resolve the full Problem statement with its stated quantifiers and hypotheses; the restricted advances discussed here do not settle that target.

#### Online recheck, 2026-10-30

The new 26 October 2026 Dong-Dong preprint proves the implication for reduced C-star-algebras of specified wreath products and explicitly calls this partial. It provides non-locally-reflexive nonexact examples, not locally reflexive nonexact counterexamples or a theorem for every C-star-algebra.

Additional comparison sources: [comparison source 1](https://arxiv.org/abs/2610.34695). The primary-source formulation and earlier dated status review are retained below. Fresh query results and hypothesis comparisons are recorded in the [integration register](../research/further-integration-2026-10-30/README.md). This is a bounded literature and announcement search, not a guarantee of continued openness or certification of every cited proof.

Pisier's Remark 18.20 poses this implication for $`C^*`$-algebras, while noting that it fails for arbitrary operator spaces. Peterson's May 2026 list still asks exactly the $`C^*`$-algebra question. Searches through 23 October 2026 found no later matching proof, counterexample or announcement. The restricted property-A results and the specialized mapping-system counterexample do not supply one. No equivalent AIM or admitted FURTHER page was found. The [audit](../FURTHER_problems/_tracking/local-reflexivity-exactness-coordinator-audit-2026-10-23.json) records the exact source passage, later scope comparisons and search limits.

The 26 October 2026 preprint of P. Dong and Z. Dong establishes local reflexivity/exactness equivalence for the stated reduced wreath-product algebras. Its abstract explicitly describes this as a partial affirmative answer; it leaves arbitrary C*-algebras outside that class.

## Collection provenance

Promoted on 2026-10-30 from retained further problem **FURTHER-36423a23046500e4**, with its scores unchanged. The [integration register](../research/further-integration-2026-10-30/README.md) preserves its original path, source bytes, review evidence and current identity. Earlier AIM-number comparisons describe the collection at their original review dates.
