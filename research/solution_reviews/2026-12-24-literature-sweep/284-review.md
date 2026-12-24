# AIM 284 — Optimal final-iterate rate for one-dimensional SGD with bounded unbiased gradients

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

The theorem claims the requested final-iterate error of order $`T^{-1/2}`$ in dimension one with bounded conditional noise.

Guglielmo Beretta, Tommaso Cesari, Roberto Colomboni and Andrea Paudice, *Sharp Last-Iterate Bounds for the Stochastic subGradient Method*, Theorem 1. [Source](https://arxiv.org/abs/2611.27922v1) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/284-optimal-final-iterate-rate-for-one-dimensional-sgd-with-bounded-unbiased-gradients.md#problem-statement)

## Statement comparison and outstanding proof checks

The result includes the one-dimensional projected algorithm with finite domain diameter, bounded subgradients and conditionally unbiased oracle noise. The endpoint noise-moment case $`p=\infty`$ gives a bounded one-dimensional complexity factor. Substituting unit diameter and the step $`T^{-1/2}`$ yields the requested rate. The last-iterate upper bound for arbitrary predictable histories requires a full audit.
