# AIM 311 — Polynomial bounds for the graph diameter of polytopes

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

The paper claims bounded simple rational polytopes of superpolynomial edge diameter in the facet count, even with subpolynomial dimension.

OpenAI, *Superpolynomial graph diameter of simple polytopes*, Theorem 1.1. [Source](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/build/main.tex) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/311-polynomial-hirsch.md#problem-statement)

## Statement comparison and outstanding proof checks

The polytopes and ordinary edge walks are included in AIM. Since the dimension is subpolynomial in the facet count, diameter larger than every fixed facet-count power also exceeds any fixed polynomial in the two parameters. The [CSLib formalization](https://www.cslib.io/cslib-frontier/CslibFrontier/Foundations/Geometry/Polyhedra/Hirsch/Main.html) states an edge-diameter result over the same family. The formal statement and its transitive proof evidence need to be compared before accepting the claim.
