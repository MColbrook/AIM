# AIM 1055 — Polynomial growth of the linearized Euler group for columnar vortices

[AIM 1055 at revision b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/1055-polynomial-growth-of-the-energy-space-group-for-columnar-vortices.md)

**Solution claimed** pending independent verification.

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/polynomial-growth-columnar-vortices/)

The paper gives an affirmative answer to the polynomial growth question raised by Gallay for the profile class of Gallay and Smets specified in AIM 1055. For every such profile $W$, the linearized Euler group satisfies $\|G_W(t)\|_{X\to X}\le C_W(1+|t|)^4$ for all real $t$ on the full real divergence-free velocity space $X\subset L^2(\mathbb R^3;\mathbb R^3)$. The proof gives a resolvent bound uniform in the angular and axial frequencies. No symmetry or additional regularity of the initial velocity is imposed.

The hypothesis $r^3W'(r)\to0$ at infinity is retained. The result leaves open the best exponent and makes no claim about nonlinear stability.

An OpenAI language model developed the proof, drafted the manuscript and checked the argument and references.

## Keywords

Columnar vortices, linearized Euler equations, energy space, polynomial growth, resolvent estimates, Richardson number.

The AI4MResearch release is at commit `9d6fadea3161d0258eeeea29ff08e878aa8cd2de`.
