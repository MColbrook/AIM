# AIM 941 — Maximal clamped-plate compliance under a variable bounded load

**Solution claimed.** [Proof (PDF)](main.pdf) · [Editable LaTeX](main.tex)

The target is [problem 941](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/941-maximal-clamped-plate-compliance-under-a-variable-bounded-load.md) at AIM commit b2ec0fac559f532fc0ed04fce81deea0ce07c68b.

## Statement and coverage

Theorem 1 uses $`n=N`$ and $`|B_R|=|\Omega|=m`$. For every $`n\ge3`$, any open $`\Omega\subset\mathbb R^n`$ of positive finite measure, and every real $`u\in H^2_0(\Omega)`$ it gives

```math
\left(\int_\Omega |u|\,dx\right)^2
\le \frac{|\mathbb S^{n-1}|R^{n+4}}{n^2(n+2)^2(n+4)}
\int_\Omega |\Delta u|^2\,dx .
```
* The space is the prescribed closure of compactly supported smooth functions. All changes of variables involving second derivatives are made for smooth trials. The final estimate extends by density. No regular boundary, boundedness, convexity or connectedness is required.
* For a measurable load $`|\rho|\le1`$, test the weak clamped equation at zero tension with the solution $`w`$. Then $`\mathcal C=\|\Delta w\|_2^2\le\|w\|_1`$. The inequality above gives exactly the requested upper bound. Neither sign is restricted.
* The quartic polynomial in the question attains the bound for the ball with load one. No equality classification is claimed.

## Prior work and proof

[The original article](https://doi.org/10.1007/s00220-025-05439-7) by Ashbaugh, Bucur, Laugesen and Leylekian proves constant-load maximality and the variable-load result in dimensions one and two. This claim addresses the Euclidean part of their Open Problem 1. Their questions on the signed and absolute integrals of the deflection follow immediately from the same estimate. Curved spaces are outside the target. On bounded sets the norm inequality is the $`(1,2)`$ case of [Bucur and Laugesen, Conjecture 3](https://arxiv.org/abs/2610.29840v1).

The use of both value and gradient, with a divergence term in a Hessian comparison, is motivated by the spectral work of [Suragan](https://arxiv.org/abs/2611.11250v1) and [Dai, Sun and Zhang](https://arxiv.org/abs/2611.29957v2), especially [their higher-dimensional paper, Section 3.2](https://arxiv.org/abs/2612.19965v1). No theorem on the first plate eigenvalue is used.

The contribution is the implicit transformation in Section 2, the two nonnegative squares in Lemma 2, and the exact first-order comparison with a quadratic function in Lemma 3. The sign approximation in Lemma 2 ensures that zeros of the trial function do not cost a regularity assumption. Section 3 uses classical Pólya–Szegő rearrangement and then restores the amplitude and the radius.

## Review record

OpenAI Codex developed and checked the argument and prepared the manuscript. A separate AI assistant explored an alternative level-set argument. Two additional AI readers in fresh contexts on a shared host reviewed one frozen draft, one for readability and one for mathematical objections and citations. The mathematical review reported no major objection. The final text makes the normalization at the last dilation explicit, clarifies that rearrangement need only give a non-strict inequality, and updates the disclosure. Codex rechecked those changes and the resulting paper. The AI reviews do not constitute an independent human audit. No formal proof or independent human verification is claimed.
