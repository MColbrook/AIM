# AIM 1015 — Stability of higher Laplace eigenvalue bounds on the sphere and Conjecture 1.8 of Karpukhin, Nahon, Polterovich and Stern

**Solution claimed** pending independent verification.

[AIM 1015 at b2ec0fa](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/1015-stability-of-higher-laplace-eigenvalue-bounds-on-the-sphere.md) · [Paper](https://yuiyuiui.github.io/AI4MResearch/papers/higher-laplace-eigenvalue-stability-sphere/)

Theorem 1.1 addresses every remaining case of Conjecture 1.8 of Karpukhin, Nahon, Polterovich and Stern (Conjecture 1.7 in their 2021 preprint). The authors proved the case $k=2$. For each fixed $k\ge3$ and every admissible measure on the round two-sphere with $\lambda_k=2$, the deficit $8\pi k-\bar\lambda_k$ bounds below a positive constant times the squared $(C^1)^*$ distance, after conformal reparametrization, to round area plus point masses of size $4\pi\alpha_i$. The positive integers $\alpha_i$ sum to $k-1$. The constant may depend on $k$.

The argument uses Vinokurov's preprint on optimizing measures and compares balanced rational maps with different phases to estimate the relative scales of the concentrating components.

OpenAI Codex developed the argument, wrote the manuscript and checked the mathematical reasoning.

## Keywords

Spectral geometry, Laplace eigenvalues, two-sphere, stability, conformal measures, bubbling, rational maps.

The AI4MResearch release is at commit `a61a8ff6a226ebfb810de5677efb9f1197652715`.
