# AIM 602 — BFGS convergence for a quadratic plus an absolute value

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solved**

Every admissible infinite BFGS run on $`F(u,v)=u^2+|v|`$ converges to $`(0,0)`$ for arbitrary positive-definite initial inverse Hessian and fixed Armijo and weak Wolfe parameters.

Yuchen Xie, *BFGS on Convex Nonsmooth Functions: Convergence and Failure*, Corollary 1. [Source](https://arxiv.org/abs/2611.39599v1) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/602-bfgs-convergence-for-a-quadratic-plus-an-absolute-value.md#problem-statement)

## Proof audit

The paper's admissibility definition uses the same differentiable iterates and full inverse-BFGS update as AIM. Armijo confines iterates to a compact sublevel and makes predicted decreases summable. In dimension two, the trace estimate in Theorem 1 follows by writing the projected part of the inverse update as the projection of $`H-Hgg^TH/(g^THg)`$. This matrix has kernel $`g`$ and its nonzero eigenvalue is $`\det(H)\|g\|^2/(g^THg)`$. The rank-one trace update and the determinant identity give the two degrees of the stated hierarchy. Theorem 2 uses a positive weighted sum of those two degrees to force divergence of the average reciprocal $`(g_k^TH_kg_k)^{-1}`$.

For Corollary 1 I checked both same-sign and opposite-sign secants across $`v=0`$. The radial secant error is at most $`2F(x_{k+1})`$. The comparison energy from the direct BFGS update would give a bounded average reciprocal if the limiting objective gap were positive. The contradiction forces objective convergence to zero, which makes both coordinates converge. The [associated formalization archive](https://doi.org/10.5281/zenodo.24648859) is additional evidence.
