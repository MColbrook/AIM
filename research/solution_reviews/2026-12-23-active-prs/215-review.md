# AIM 608 and pull request 215

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/215/commits/647c1d9ddd9c6bfebeac0af73b89bd98d5d4f40f) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/608-brownian-energy-quadratic-gap.md). [Submitted proof](../../solutions/608-brownian-energy-quadratic-gap/main.pdf).

**Decision** — Solved. The Brownian-energy spectral gap equals the minimum on degrees one and two for every connected weighted graph and every positive vector of Dirichlet parameters.

The homogeneous coefficient model identifies the degree filtration on the simplex through the adjoint relation between multiplication by the coordinate sum and coefficient annihilation. The beta-Jacobi edge eigenvalues increase with relative degree. This gives an expansion in orthogonal edge projections and permits comparison edge by edge with arbitrary nonnegative weights.

The partition representation gives the required coefficient norm and the last-draw mean-zero identity. The triple estimate comes from the beta-binomial conditional factorial moments and the three-coordinate Gram matrix. Counting the ordered intersecting edge pairs yields the complete-graph estimates. In the fixed-degree limit, vacancy contributions to the sum of squares vanish and the occupied terms give the stated marked partition operator.

The quadratic projection removes the lifted linear component and gives the factor used to bound the marked contraction. The left inverse on mean-zero partitions and the positive-semidefinite square roots give a norm-preserving map into copies of the linear and quadratic models. On each edge, freezing the other labels preserves the relative-degree kernels, including the vanishing second differences in the affine case. Summing the edge comparisons bounds all higher-degree blocks by the same gap. Orthogonal direct sum gives the claim for the polynomial closure.

The formulation agrees with the question in §1.4.6 of [Caputo, Quattropani and Sau](https://arxiv.org/abs/2609.10450).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
