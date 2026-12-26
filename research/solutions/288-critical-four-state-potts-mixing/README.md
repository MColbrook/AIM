# AIM 288 — Polynomial mixing of Glauber dynamics for the critical four-state Potts model on the square torus

**Solution claimed** pending independent verification for [AIM 288 at b2ec0fa](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/288-critical-four-state-potts-mixing.md).

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/critical-four-state-potts-mixing/)

The paper gives an affirmative answer for every integer $n\ge 3$ on the nearest-neighbor square torus $(\mathbb Z/n\mathbb Z)^2$. Each agreeing edge has weight $3$ and each other edge has weight $1$. Each vertex independently resamples its color from its conditional law at rate one. There are finite constants $C,a>0$, independent of $n$, such that the worst-case total variation mixing time at threshold $1/4$ is at most $Cn^a$.

The proof bounds expected conditional variances on overlapping rectangles. Resampling small boxes outside each rectangle allows an interior crossing estimate to control a coupling of two block updates. The bound does not determine the dynamic critical exponent.

OpenAI Codex developed the argument, drafted the manuscript and checked the proof in natural language.

## Keywords

Four-state Potts model, critical slowdown, Glauber dynamics, single-site heat bath, polynomial mixing time, square torus, spectral gap, random-cluster model, RSW.

The AI4MResearch release is at commit `96c030b02287d5081c3e89f49da4b74c719a1eaa`.
