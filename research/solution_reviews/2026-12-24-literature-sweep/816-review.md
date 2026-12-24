# AIM 816 — Do nearest-point strata of finitely many convex sites have finitely many components?

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solved**

Four disjoint compact convex bodies in $`\mathbb R^3`$ can have a four-nearest-point stratum homeomorphic to the Cantor set.

Zikang Deng, *The four-nearest-point stratum of four compact convex bodies*, Theorem 1.1, pp. 47–49. [Source](https://doi.org/10.5281/zenodo.24585439) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/816-do-nearest-point-strata-of-finitely-many-convex-sites-have-finitely-many-components.md#problem-statement)

## Proof audit

I checked Deng's explicit construction. Opposite reflected cylinder pairs force equality of their distances only on their common axis, because the squared distances to corresponding points differ by $`4xu`$ for the first pair and $`4yu`$ for the second, with $`u\ge1`$. Orthogonal projection onto each convex body gives exactly one nearest point. The four bodies are disjoint by their separated coordinate ranges.

On the axis, one squared distance is minimized on the graph of $`f(s)=1+s^2`$ by minimizing $`(1+s^2)^2+(t-s)^2`$ on $`[0,1]`$. Its interior critical point is unique and satisfies $`t=3s+2s^3`$. The other body uses the convex hull of the graph over a Cantor set $`C\subset(0,1)`$. Strict Jensen equality puts the same minimizer in that hull precisely when $`s\in C`$. Compactness ensures that equality of distances is attained. The resulting stratum is exactly the strictly increasing continuous image of $`C`$ on the axis, so it has uncountably many connected components.
