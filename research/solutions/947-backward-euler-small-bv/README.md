# AIM 947 — Backward Euler convergence for hyperbolic systems with small total variation

[AIM 947](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/947-backward-euler-convergence-for-small-bv-hyperbolic-systems.md) at revision b2ec0fac559f532fc0ed04fce81deea0ce07c68b

**Solution claimed** pending independent verification.

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/backward-euler-small-bv/)

The paper proposes an affirmative answer for the full positive-speed formulation of Bressan's backward Euler question in AIM 947. In every system dimension $N\ge 2$, let $F(u)=2u+g(u)$ with $g$ smooth and $Dg$ globally Lipschitz of operator norm at most one. Near zero the system is strictly hyperbolic with each family genuinely nonlinear or linearly degenerate. A single $\delta(F)>0$ works for all integrable BV data with total variation at most $\delta(F)$. At every fixed $t>0$, the $m$ implicit steps of size $t/m$ converge in $L^1(\mathbb R)$ to the standard admissible solution as $m\to\infty$.

Space remains continuous. A finite upwind chain with variable inflow gives the required variation estimates, without assuming a bound on the iterates. The proof gives no rate and makes no claim for arbitrary characteristic speeds.

OpenAI Codex developed the mathematical argument, ran exploratory numerical checks, drafted the manuscript and checked the proof.

Revision of December 27, 2026. The first version inverted an exponential weight incorrectly in the estimate of the inlet error. The revised proof uses the increasing weight $e^j$, includes the factor $e$ from the preceding site, and adjusts the comparison region accordingly. The theorem and its hypotheses are unchanged.

**Keywords**

Backward Euler, hyperbolic conservation laws, small total variation, semidiscrete upwind scheme, variable inflow, Liu admissibility.

The AI4MResearch release is at commit `8fd37164e674c6683a4960f58611e1608ddbf4fe`.
