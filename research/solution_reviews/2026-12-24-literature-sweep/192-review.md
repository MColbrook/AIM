# AIM 192 — Polynomial mixing of planar Ising dynamics with plus boundary

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

The paper claims a polynomial worst-start mixing bound for the two-dimensional Ising Glauber dynamics with plus boundary at each temperature below critical.

Shirshendu Ganguly and Reza Gheissari, *Polynomial mixing for 2D Ising with plus boundary conditions*. [Source](https://arxiv.org/abs/2611.31180v1) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/192-ising-plus-boundary-polynomial-mixing.md#problem-statement)

## Statement comparison and outstanding proof checks

The external theorem takes a square box with all-plus exterior boundary and single-site updates. Its fixed inverse-temperature range is the same as AIM's. The equivalent rate-one-per-site normalization introduces at most a polynomial factor in the side length. Verifying the interface and multiscale probabilistic estimates in the proof remains outstanding.
