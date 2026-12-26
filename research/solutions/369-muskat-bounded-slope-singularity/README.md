# AIM 369 — A bounded-slope singularity for the two-phase Muskat problem on the whole plane

**Solution claimed**, pending independent verification.

[AIM 369. Does a bounded interface slope prevent two-phase Muskat singularities?](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/369-muskat-bounded-slope-continuation.md)

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/muskat-bounded-slope-singularity/)

The paper gives a negative answer for the stable two-phase graph equation on the whole plane with equal viscosities and zero surface tension. Theorem 1.1 constructs a smooth, compactly supported initial height whose classical solution has finite maximal lifetime and uniformly bounded slope. Along two paths approaching the same point at the terminal time, the slopes tend to different limits. This rules out classical continuation and supplies a counterexample within the stipulated Sobolev class.

The proof uses a computer-assisted construction of a backward self-similar slope and a localization argument to obtain one admissible initial height. Appendix A gives the arithmetic assumptions and commands for the accompanying calculations. The result makes no stability claim for nearby data.

OpenAI Codex developed and checked the argument, wrote and ran the verification programs, and drafted the paper.

## Keywords

Muskat problem, two-phase Darcy flow, bounded slope, finite-time singularity, continuation criterion, backward self-similarity, computer-assisted proof

The AI4MResearch release is at commit `fb0f5b011cb6df6cb395861fed76533a4dfcfe37`.
