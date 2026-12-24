# AIM 732 — Does the silver exponent remain optimal when gradient steps may be negative?

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

The paper claims that the silver exponent remains optimal for arbitrary prescribed real steps, including negative steps.

Yechan Jeong and Youngjoon Hong, *Silver rate is sharp for gradient descent*, Theorem 1.1. [Source](https://arxiv.org/abs/2611.30100v2) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/732-does-the-silver-exponent-remain-optimal-when-gradient-steps-may-be-negative.md#problem-statement)

## Statement comparison and outstanding proof checks

Theorem 1.1 bounds the worst-case normalized objective gap from below for every finite real schedule, with the optimal exponent $`\log_2(1+\sqrt2)`$. This applies without sign or magnitude constraints and matches the known silver-schedule upper exponent. The lower-bound construction over all schedules requires a complete audit.
