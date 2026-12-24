# AIM 274 — Gaussian fluctuations of the optimal Euclidean traveling-salesman tour

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

The paper claims a nondegenerate Gaussian limit for the globally optimal Euclidean tour length of uniform square samples.

Zi-Yao Su, *A Boundary Comparison Method for Gaussian Fluctuations in Planar Euclidean Optimization*, Corollary 1.1. [Source](https://arxiv.org/abs/2611.31241v1) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/274-euclidean-tsp-clt.md#problem-statement)

## Statement comparison and outstanding proof checks

Corollary 1.1 gives a joint limit and covariance convergence including the shortest tour, stated for even sample size. Passing from even to odd sizes is elementary if that result holds. Inserting one point next to its nearest old sample changes the optimum by at most twice the nearest-neighbor distance, which tends to zero in $`L^2`$ for the coupled uniform samples. This preserves the limit, variance and centering. The spatial boundary comparison proving the even-size limit remains to be audited.
