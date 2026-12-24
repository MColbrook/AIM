# 019. The polygonal Payne–Pólya–Weinberger ratio conjecture

**Area:** Spectral shape optimization

**Status:** 🟠 SOLUTION CLAIMED

**Last checked:** 2026-12-24

## Problem statement

For every integer $`n\ge4`$, let $`P`$ be any simple bounded planar $`n`$-gon and $`R_n`$ a regular $`n`$-gon. If $`\lambda_1,\lambda_2`$ are the first two Dirichlet eigenvalues, counted with multiplicity, prove or disprove

```math
\frac{\lambda_2(P)}{\lambda_1(P)}\le\frac{\lambda_2(R_n)}{\lambda_1(R_n)}.
```

There is no area constraint because the ratio is invariant under dilation. The problem is the full polygon class, not only parallelograms or small perturbations of regular polygons.

## Application

This asks which polygonal membrane maximally separates its first two resonant frequencies, a natural design objective when the number of boundary edges is constrained.

## References

1. R. Arbon, M. Mannan, M. Psenka and S. Ragavan, [A proof of the triangular Ashbaugh–Benguria–Payne–Pólya–Weinberger inequality](https://ems.press/content/serial-article-files/33874), Journal of Spectral Theory 12 (2022), 515–533, introduction, p. 516.
2. R. S. Laugesen and B. A. Siudeja, Triangles and other special domains, in A. Henrot (ed.), [Shape Optimization and Spectral Theory](https://doi.org/10.1515/9783110550887), 2017, Conjecture 6.31 (locator recorded in the 2022 paper).

## Status review

### Matching resolution claim (2026-12-24)

PR #263 claims the full eigenvalue-ratio bound for simple polygons with four or more sides. The quadrilateral case is established. The remaining analytic proof for five or more sides still needs a complete audit. [Submission review](../research/solution_reviews/2026-12-24-remaining-submissions/README.md)

### Established partial results

**Known cases:** Among simple quadrilaterals, the square maximizes the ratio of the first two Dirichlet eigenvalues. The independent AI audit checked the quadrilateral argument, including all 11,975 exterior spectral boxes.

**Remaining target:** Establish the inequality for all simple polygons with five or more sides. The audit of these cases is incomplete.

[Submitted manuscript](https://github.com/yuiyuiui/AIM/blob/fa39be406ece74d47cf38c72da3c4b5d8ac93c19/research/solutions/019-polygonal-ppw/paper/main.pdf) · [Quadrilateral audit](../research/solution_reviews/2026-12-23-active-prs/263-review.md) · [PR #263](https://github.com/MColbrook/AIM/pull/263)

### Earlier literature check (2026-09-08)

**Literature check:** Open in cited literature; no later resolution located.

The 2022 primary paper explicitly states the polygonal conjecture and resolves n=3. The update search found no general result for n≥4. The unrestricted-domain disk theorem and the recently disproved higher-index membrane ratio conjecture are different statements.

**Search audit:** “polygonal PPW conjecture quadrilaterals 2025 2026”; “regular polygon eigenvalue ratio conjecture proof”. Searches included proof, counterexample, and 2025–2026 updates. This is a literature search result, not a certification that no proof exists.
