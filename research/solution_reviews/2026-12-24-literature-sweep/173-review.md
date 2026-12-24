# AIM 173 — Monotonicity of transport speed on Galton–Watson trees

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

The manuscript claims strict decrease of the speed with parent bias throughout the transient range for every leafless offspring law with finite mean greater than one.

Igor Kortchemski (project direction), *The speed of biased random walk on leafless Bienaymé trees is monotone*, Theorem 1.1. [Source](https://hexagonmath.org/2611.00820v1) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/173-galton-watson-speed-monotonicity.md#problem-statement)

## Statement comparison and outstanding proof checks

The theorem includes finite-support offspring distributions with mean $`m>1`$ and no leaves. Its bias convention gives parent weight $`\lambda`$ and weight one to each child. The strict result over $`0<\lambda<m`$ implies the non-strict inequality requested in AIM. The proof is accompanied by Lean code and cites a separate proof by Heng Ma. A full proof or kernel-evidence audit remains outstanding.
