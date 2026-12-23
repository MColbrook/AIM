# 020. Bareket's conjecture for simply connected planar domains

**Area:** Robin spectra and surface interactions

**Status:** ✅ SOLVED

**Last checked:** 2026-12-23

## Problem statement

For a bounded simply connected planar domain $`\Omega`$ with smooth boundary and $`\alpha<0`$, set

```math
\lambda_1^\alpha(\Omega)=\inf_{0\ne u\in H^1(\Omega)}\frac{\int_\Omega|\nabla u|^2dx+\alpha\int_{\partial\Omega}|u|^2ds}{\int_\Omega|u|^2dx}.
```

If $`B`$ is a disk with $`|B|=|\Omega|`$, prove or disprove $`\lambda_1^\alpha(\Omega)\le\lambda_1^\alpha(B)`$ for every $`\alpha<0`$. The area, not the perimeter, is fixed.

## Application

A negative Robin parameter models an attractive boundary interaction. The conjecture asks whether a circular quantum resonator has the largest ground-state energy at prescribed area.

## References

1. P. R. S. Antunes, P. Freitas and D. Krejčiřík, [Bounds and extremal domains for Robin eigenvalues with negative boundary parameter](https://arxiv.org/abs/1605.08161), Advances in Calculus of Variations 10 (2017), Conjecture 2.
2. D. Krejčiřík, V. Lotoreichik and T. Vu, [Reverse Isoperimetric Inequality for the Lowest Robin Eigenvalue of a Triangle](https://doi.org/10.1007/s00245-023-10033-1), Applied Mathematics & Optimization 88, 63 (2023), introduction.

## Status review

The disk gives the required upper bound at every negative Robin parameter in the stated smooth simply connected class.

[Manuscript by Kaiwen Jin](../research/020/main.pdf) · [Independent AI proof audit](../research/solution_reviews/2026-12-23-active-prs/256-review.md) · [Pull request #256](https://github.com/MColbrook/AIM/pull/256)

### Earlier status review

**Literature check:** Open in cited literature; no later resolution located.

The 2023 paper explicitly identifies simply connected planar domains at fixed area as an open remaining class. Annular counterexamples invalidate the unrestricted conjecture, while fixed-perimeter maximization is solved. Those changes of topology or constraint are excluded here. No 2025–2026 resolution of the stated class was found.

**Search audit:** “Bareket conjecture simply connected 2025 2026”; “Bareket convex area proof counterexample”. Searches included proof, counterexample, and 2025–2026 updates. This is a literature search result, not a certification that no proof exists.
