# 117. Boundary contact of the second nodal set in convex domains

**Area:** Vibration interfaces and geometry

**Status:** 🟠 SOLUTION CLAIMED

**Last checked:** 2026-12-24

## Problem statement

Let $`d\ge3`$ and let $`\Omega\subset\mathbb R^d`$ be any bounded connected convex domain with $`C^\infty`$ boundary. Write $`0<\lambda_1<\lambda_2\le\cdots`$ for its Dirichlet Laplacian eigenvalues with multiplicity. For every real nonzero $`u`$ satisfying $`-\Delta u=\lambda_2u`$ in $`\Omega`$ and $`u=0`$ on $`\partial\Omega`$, prove or disprove

```math
\mathop{\mathrm{cl}}\nolimits_{\mathbb R^d}\{x\in\Omega:u(x)=0\}\cap\partial\Omega\ne\varnothing.
```

Here $`\mathop{\mathrm{cl}}\nolimits_{\mathbb R^d}`$ denotes closure in $`\mathbb R^d`$ and concerns the interior zero set, rather than the boundary zeros imposed by the Dirichlet condition.

## Application

The second acoustic or membrane mode separates two vibrating regions. The conjecture rules out a completely enclosed interior nodal interface in a convex cavity.

## References

1. P. Freitas and R. Leylekian, [Payne’s nodal line conjecture fails on doubly-connected planar domains](https://arxiv.org/abs/2510.24436), preprint (2025), introduction: explicitly identifies the higher-dimensional general convex problem as unresolved.
2. L. Damascelli, [On the nodal set of the second eigenfunction of the Laplacian in symmetric domains in $`\mathbb R^N`$](https://www.bdim.eu/item?fmt=pdf&id=RLIN_2000_9_11_3_175_0), Rendiconti Lincei, Matematica e Applicazioni 11 (2000), main theorem: reflection-symmetric, directionally convex cases.

## Status review

### Matching resolution claim (2026-12-24)

Theorem 1.1 claims that the closure of the interior zero set of every second Dirichlet eigenfunction in a bounded convex domain meets the boundary.

[Claimed proof](https://arxiv.org/abs/2611.19340v1) · [AI scope review](../research/solution_reviews/2026-12-24-literature-sweep/117-review.md)

### Earlier status review (2026-09-08)

**Literature check:** Open in cited literature; no later resolution located.

The 2025 counterexamples concern nonconvex planar domains. Higher-dimensional counterexamples without convexity also leave the displayed question untouched. The cited symmetry theorem imposes a reflection condition absent here, and planar convex results do not establish the higher-dimensional assertion.

**Search audit:** “Payne nodal conjecture convex higher dimensions 2025 2026”; “second Dirichlet eigenfunction convex domain nodal set boundary Rn”. Searches included proof, counterexample, and 2025–2026 updates. No later resolution of the stated problem was located; this is a literature review, not a proof of openness.
