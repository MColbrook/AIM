# AIM 942 — Nonexistence of classical solutions near a critical nonisentropic vortex sheet

**Solution claimed** pending independent verification.

[AIM 942](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/942-classical-existence-near-a-critical-nonisentropic-vortex-sheet.md) at commit `b2ec0fac559f532fc0ed04fce81deea0ce07c68b` asks whether some finite input regularity and positive smallness threshold guarantee classical existence up to time one.

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/critical-nonisentropic-vortex-sheet/)

Theorem 1 gives a negative answer for the specified states with sound speeds 2 and 1. For each integer $m\ge13$ and each $\delta>0$, the construction gives real smooth perturbations in the prescribed half-disk with norm sum below $\delta$. The graph, both initial map perturbations and the velocity perturbations vanish. The upper entropy and lower pressure perturbations preserve positive initial pressure, the fixed extension bound and the pressure and map matching conditions at every order. No solution in the required piecewise space-time $H^4$ class with an $H^5$ graph can exist on any positive interval.

The argument combines a weighted estimate near the double boundary root with an adjoint test for a periodic entropy profile. It requires no uniqueness or continuity of the solution map. It treats the stated critical sheet and leaves other critical states unclassified.

OpenAI Codex developed the proof, drafted the manuscript and checked the mathematical argument.

## Keywords

Compressible Euler equations, nonisentropic vortex sheets, classical nonexistence, double boundary root, periodic coefficients.

The AI4MResearch release is at commit `3301e45527b3ea0bc420532fd48deac0e739aacf`.
