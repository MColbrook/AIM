# AIM 561 — Linear-size equal-weight discretization of the L1 norm

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

The theorem claims a linear-size equal-weight sample for $`L^1`$ discretization under the stated Nikolskii bound.

Feng Dai and Egor Kosov, *Linear-size simultaneous equal-weight sampling discretization in Lp for 0 < p ≤ 2*, Theorem 1.1. [Source](https://arxiv.org/abs/2612.13781v1) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/561-linear-size-equal-weight-discretization-of-the-l1-norm.md#problem-statement)

## Statement comparison and outstanding proof checks

The paper's dimension and squared norm parameter are precisely the $`N`$ and $`K`$ in the AIM condition. Set the bottom exponent to one and the relative error to a fixed constant below one-half. Its sample bound becomes $`m\le CKN`$, allows repetitions, and assigns each point weight $`1/m`$. The paired selection theorem and its simultaneous approximation estimates require a complete audit.
