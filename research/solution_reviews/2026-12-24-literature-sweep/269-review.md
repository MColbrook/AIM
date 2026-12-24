# AIM 269 — Rapid sampling of proper colorings at the ergodicity threshold

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

Theorem 1 claims a uniform polynomial spectral gap and worst-start mixing bound for proper-colouring heat-bath dynamics with at least two spare colours.

Shuai Shao and Ke Shi, *A Proof of Jerrum’s Conjecture on Rapid Mixing for Graph Colorings*, Theorem 1. [Source](https://hexagonmath.org/2612.00325v2) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/269-coloring-glauber-threshold.md#problem-statement)

## Statement comparison and outstanding proof checks

The update chooses a vertex uniformly and resamples a colour uniformly among colours not used by neighbors. The result includes every finite simple graph and $`q\ge\Delta+2`$. Its $`1+\log(1/\varepsilon)`$ factor is bounded by a constant times $`\log(1/\varepsilon)`$ in the required range. The [formalization](https://github.com/KeShih/proper-coloring-rapid-mixing) reports multi-kernel checks. AI Proof Watch describes the version-matched heat-bath checks and identifies their basis as the authors’ reports. Independent review of the pinned theorem, its chain conventions and its transitive evidence remains outstanding. [Verification assessment](https://aiproofwatch.com/updates/a-proof-of-jerrum-s-conjecture-on-rapid-mixing-for-graph-colorings-5f97c1f2)
