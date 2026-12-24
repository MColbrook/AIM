# AIM 886 — Uniform finite-ensemble accuracy under detectability

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

The paper claims a uniform mean-square error of order $`1/N`$ for the square-root ensemble Kalman–Bucy filter with positive process noise under detectability.

Zikang Deng, *Finite-ensemble Kalman–Bucy filtering error under detectability*, Theorem 1.1. [Source](https://doi.org/10.5281/zenodo.24585439) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/886-uniform-finite-ensemble-accuracy-under-detectability.md#problem-statement)

## Statement comparison and outstanding proof checks

The dynamics have independent stochastic process noises, centered sample covariance with denominator $`N-1`$, an unperturbed observation and an independent Gaussian initialization. A uniform squared-error bound would give the expectation-of-norm bound in AIM by Cauchy–Schwarz. The covariance control and subsequent mean stability estimate require a complete audit.
