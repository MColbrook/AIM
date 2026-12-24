# AIM 638 and pull request 211

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/211/commits/0224a2a2b9170450f30b516236014fb1857046df) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/638-random-clique-maximal-persistence-law.md). [Submitted proof](../../solutions/kaiwen-jin-638-maximal-persistence/paper/main.pdf).

**Decision** — Solved. The normalized maximum converges in probability to $`((k+1)/2)^{1/(k+1)}C_k^{-1/k}`$, so the requested limiting law is a point mass at a positive value.

The minimum coefficient norm under the tree ridge equations gives a reciprocal-energy upper bound for the finite cycle projector diagonal. The homogeneous recursion has a finite-length contraction below the stated threshold by its positive fixed-law argument and the facet-versus-ridge Poisson comparison. The graph exposure uses only decreasing failure constraints for each still outside vertex, yielding domination up to the collision and size caps.

The edge-deletion inequalities pass from expected cycle rank to expected active face support. The two-dimensional heavy-and-light closure count and vertex-link induction provide bounded witnesses. Repeated strict witness enlargements force a forbidden bounded graph density. Removing unaffected component cycles and reapplying the witness estimate then rules out any eligible cycle support outside the bounded components.

For every earlier cut, restrictions to the fixed-cut components are still cycles. The induced flag complexes on their vertices satisfy the link and density hypotheses of Newman's lemma. Within the bounded vertex range, two distinct cross-polytope graphs sharing vertices would have union density above $`k`$, since a cross-polytope graph is connected and $`2k`$-regular. Thus their surviving fundamental cycles generate the relevant top homology. Simple graph cycles supply the low-dimensional case.

Above the Betti threshold the clique face counts and the Betti law give order $`n^{(k+1)/2}`$ active maximal faces. Conditional pairwise isolation estimates yield a surviving early class for late parameter below the required constant. Conversely the low-degree deletion estimates preserve enough cofaces of every good face to apply Garland vanishing to the retained pure complex, and early generation and all-later vanishing bound all three birth ranges.

The external inputs were checked against [Kanazawa's Betti law](https://arxiv.org/pdf/2003.08066), [Newman's collapse lemma](https://arxiv.org/pdf/2108.04299), and [Roy and Yogeshwaran's all-later vanishing estimate](https://arxiv.org/pdf/2303.17535).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
