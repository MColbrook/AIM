# AIM 389 — Nonuniqueness of bounded potential vorticity for the three-dimensional semigeostrophic equations

**Solution claimed** pending independent verification.

The [question in AIM 389 at revision b2ec0fac](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/389-semigeostrophic-bounded-vorticity-uniqueness.md) asks whether bounded semigeostrophic potential vorticity determines a unique distributional evolution. The [Paper](https://yuiyuiui.github.io/AI4MResearch/papers/semigeostrophic-nonuniqueness-bounded-potential-vorticity/) gives a negative answer for the three-dimensional dual equation with quadratic optimal transport to a ball of volume one.

For each such ball the construction gives one compactly supported bounded initial probability density and two distinct global distributional solutions. Both are narrowly continuous nonnegative probability densities with uniform essential bounds and a common compact support on each finite interval. A fourth angular moment distinguishes them at a positive time. The datum has vacuum regions. The construction makes no claim for smooth strictly positive data.

OpenAI Codex developed the argument, ran exploratory numerical tests, drafted the paper and checked the reasoning.

**Keywords**

Semigeostrophic equations, potential vorticity, dual coordinates, optimal transport, weak solutions, nonuniqueness.

The AI4MResearch release is at commit `1f9eba003a630aef10aa6f7f691d8d60fbe3e666`.
