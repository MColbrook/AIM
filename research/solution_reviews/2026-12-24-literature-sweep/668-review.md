# AIM 668 — Harmonic-prior predictive dominance with unknown variance

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solved**

At $`k=m=3`$, with two replicated identity designs and Hellinger loss, harmonic-prior prediction has strictly greater risk at some parameters.

Zikang Deng, *A Hellinger-risk counterexample for harmonic-prior prediction with unknown normal variance*, Theorem 1.1, pp. 17–20. [Source](https://doi.org/10.5281/zenodo.24585439) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/668-harmonic-prior-predictive-dominance-with-unknown-variance.md#problem-statement)

## Proof audit

With $`\alpha=0`$, the predictive square root is the normalized posterior average of the square root of the future density. Translate the true coefficient to $`re_1`$ with variance one. The flat-coefficient posterior under $`s^{-2}`$ has an integrable coefficient marginal tail bounded by a data-dependent multiple of $`(1+|v|)^{-8}`$. Multiplying that density by $`r/|v+re_1|`$ converges to the flat-coefficient posterior in total variation. On the moving singularity ball $`|v+re_1|<r/2`$ the integral is $`O(r^{-5})`$, and off that ball dominated convergence applies. Normalization gives convergence of the predictive roots in $`L^2`$ and then of expected affinities by their unit norm.

In this translated design the flat-coefficient priors with variance weights $`s^{-1}`$ and $`s^{-2}`$ produce normalized predictive roots proportional to powers $`-9/4`$ and $`-13/4`$ of the same radial quadratic. The expected affinity kernel for repeated sampling has the first power, as follows by integrating out the independent Gaussian mean error and the residual scale. Strict Cauchy–Schwarz gives strictly better expected affinity for the reference rule, with the ratio of the two affinities equal to $`\sqrt{11/12}`$. The strict difference persists for some finite $`r`$ by the convergence above.
