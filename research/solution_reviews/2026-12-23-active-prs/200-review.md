# AIM 493 and pull request 200

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/200/commits/f583984b7a5df2a6d597a395097fe2656e641aa0) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/493-high-smoothness-entropy-estimation.md). [Submitted proof](../../solutions/493-high-smoothness-entropy-estimation/paper/main.pdf).

**Decision** — Solved. The minimax root-mean-square rate is $`(n\log n)^{-s/(s+d)}+n^{-1/2}`$ for the full stipulated class.

The zero-extended difference condition gives the required periodized Fourier tail in $`L^2`$, including integer smoothness and the exact order in the target. The positive finite-net likelihood mixture controls both signs of the likelihood ratio in squared loss and yields the parametric rate when $`s\ge d`$.

In the remaining range the local polynomial surrogate uses the signed entropy function. The uniform polynomial sublevel estimate controls its logarithmic divided difference and transfers the projection error without a logarithmic loss. The truncated-density variation bound and the macro-cell projection bound control the count of large-amplitude cells whose normalized polynomial approaches zero.

The regional reproducing scores are bounded after normalization. The positive trigonometric selection has polynomial path probabilities, while the separate signed filter reproduces the Taylor polynomials used away from the singularity. The recursion confines the terminal bias power to the cells from the geometric count. Distinct ordered tuples give unbiased mixed monomials and the overlap bound controls second moments in both count models.

At large counts the coarse pilot isolates a small sublevel set, the interval-pilot gate bounds its mass, and the Taylor estimate on the complement has controlled variance by one-observation replacement. The marked Poisson groups supply independent mass and shape factors. Finite overlap, conditional centering and the amplitude-band sum give the global root-mean-square bound. Poisson overflow is exponentially small and averaging removes the auxiliary randomness.

The matching lower bound for the zero-extended class and the fixed large radius was checked against the final clause of Theorem 1 in [Han, Jiao, Weissman and Wu](https://arxiv.org/pdf/1711.02141).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
