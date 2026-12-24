# AIM 449 — Hexagonal optimality for Gaussian time-frequency sampling

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

The paper claims hexagonal optimality of the Gaussian Gabor frame condition number for every real density greater than one, covering the remaining intermediate densities.

Shengzhao Hou and Liankuo Zhao, *Optimal Lattice Sampling in the Fock Space*, §1. [Source](https://arxiv.org/abs/2612.20081v1) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/449-gaussian-gabor-hexagonal-optimality.md#problem-statement)

## Statement comparison and outstanding proof checks

The stated lattice ratio is that of the optimal Fock sampling bounds for every fundamental area $`\pi/\delta`$. The Bargmann isometry, with coordinate scaling by $`\sqrt{\pi}`$ and conjugation of the frequency coordinate, gives the AIM Gaussian Gabor ratio at area $`1/\delta`$. Scalar normalization factors cancel from the ratio. Verifying the sharp global lattice comparison requires a complete audit. The [earlier partial audit](../2026-12-23-active-prs/214-review.md) establishes a separate result in the low- and high-density regimes.
